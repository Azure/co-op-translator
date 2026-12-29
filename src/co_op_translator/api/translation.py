import logging
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Mapping

from PIL import Image

from co_op_translator.config.base_config import Config
from co_op_translator.config.llm_config.config import LLMConfig
from co_op_translator.config.vision_config.config import VisionConfig
from co_op_translator.core.agent_translation import (
    finish_markdown_agent_translation as finish_markdown_agent_translation_job,
    finish_notebook_agent_translation as finish_notebook_agent_translation_job,
    start_markdown_agent_translation as start_markdown_agent_translation_job,
    start_notebook_agent_translation as start_notebook_agent_translation_job,
)
from co_op_translator.core.llm.jupyter_notebook_translator import (
    JupyterNotebookTranslator,
)
from co_op_translator.core.llm.markdown_models import (
    MarkdownModelOptions,
    MarkdownModelRun,
)
from co_op_translator.core.llm.markdown_translator import MarkdownTranslator
from co_op_translator.core.project.language_migrator import LanguageFolderMigrator
from co_op_translator.core.project.project_translator import ProjectTranslator
from co_op_translator.core.project.readme_translator import ReadmeTranslator
from co_op_translator.core.project.translation.memory import TranslationStateProvider
from co_op_translator.core.project.translation.request import (
    TranslationMode,
    build_translation_request,
    normalize_requested_language_codes,
    resolve_translation_types,
)
from co_op_translator.core.vision.image_translator import ImageTranslator
from co_op_translator.glossary import glossary_terms_scope
from co_op_translator.utils.common.file_utils import (
    render_updated_readme_languages_table,
    render_updated_readme_other_courses,
    update_readme_languages_table,
    update_readme_other_courses,
)
from co_op_translator.utils.common.console import configure_safe_console_output
from co_op_translator.utils.common.events import (
    TranslationEventCallback,
    emit_translation_event,
    translation_event_context,
)
from co_op_translator.utils.common.logging_utils import setup_logging
from co_op_translator.utils.common.metadata_utils import (
    calculate_string_hash,
    normalize_language_codes_in_lang_metadata,
)
from co_op_translator.utils.common.progress import get_progress_reporter
from co_op_translator.utils.common.token_estimation import estimate_translation_tokens
from co_op_translator.utils.common.word_estimation import estimate_translation_words
from co_op_translator.utils.common.context import resolve_translation_context
from co_op_translator.utils.common.lang_utils import validate_translation_language_code
from co_op_translator.utils.common.exit_codes import PartialTranslationError
from co_op_translator.utils.common.files.project_paths import ProjectPathConfig
from co_op_translator.utils.common.planning import (
    PLAN_SCHEMA,
    build_translation_plan,
    write_translation_plan,
)
from co_op_translator.utils.markdown.path_rewriter import (
    MarkdownPathRewritePolicy,
    rewrite_markdown_paths as rewrite_markdown_paths_for_project,
)
from co_op_translator.utils.markdown.notebook_path_rewriter import (
    rewrite_notebook_paths as rewrite_notebook_paths_for_project,
)

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class MarkdownTranslationOptions:
    """Options for content-only markdown translation."""

    source_path: str | Path | None = None
    context: str | None = None
    context_file: str | Path | None = None


@dataclass(frozen=True)
class ImageTranslationOptions:
    """Options for content-only image translation."""

    root_dir: str | Path = "."
    fast_mode: bool = False


@dataclass(frozen=True)
class NotebookTranslationOptions:
    """Options for content-only notebook translation."""

    source_path: str | Path | None = None
    context: str | None = None
    context_file: str | Path | None = None


def _coerce_markdown_translation_options(
    options: MarkdownTranslationOptions | Mapping[str, object] | None,
) -> MarkdownTranslationOptions:
    if options is None:
        return MarkdownTranslationOptions()
    if isinstance(options, MarkdownTranslationOptions):
        return options
    return MarkdownTranslationOptions(**dict(options))


def _coerce_image_translation_options(
    options: ImageTranslationOptions | Mapping[str, object] | None,
) -> ImageTranslationOptions:
    if options is None:
        return ImageTranslationOptions()
    if isinstance(options, ImageTranslationOptions):
        return options
    return ImageTranslationOptions(**dict(options))


def _coerce_notebook_translation_options(
    options: NotebookTranslationOptions | Mapping[str, object] | None,
) -> NotebookTranslationOptions:
    if options is None:
        return NotebookTranslationOptions()
    if isinstance(options, NotebookTranslationOptions):
        return options
    return NotebookTranslationOptions(**dict(options))


async def translate_markdown_content(
    document: str,
    language_code: str,
    options: MarkdownTranslationOptions | Mapping[str, object] | None = None,
) -> str:
    """Translate markdown content without project path rewriting or file I/O."""

    language_code = validate_translation_language_code(language_code)
    resolved_options = _coerce_markdown_translation_options(options)
    context = resolve_translation_context(
        resolved_options.context,
        resolved_options.context_file,
    )
    translator = (
        MarkdownTranslator.create(context=context)
        if context is not None
        else MarkdownTranslator.create()
    )
    return await translator.translate_markdown(
        document,
        language_code,
        source_path=resolved_options.source_path,
    )


async def translate_notebook_content(
    notebook: str | dict[str, object],
    language_code: str,
    options: NotebookTranslationOptions | Mapping[str, object] | None = None,
) -> str:
    """Translate notebook markdown cells without project path rewriting or file I/O."""

    language_code = validate_translation_language_code(language_code)
    resolved_options = _coerce_notebook_translation_options(options)
    context = resolve_translation_context(
        resolved_options.context,
        resolved_options.context_file,
    )
    translator = (
        JupyterNotebookTranslator.create(context=context)
        if context is not None
        else JupyterNotebookTranslator.create()
    )
    return await translator.translate_notebook(
        notebook,
        language_code,
        source_path=resolved_options.source_path,
    )


def start_markdown_agent_translation(
    document: str,
    language_code: str,
    source_path: str | Path | None = None,
) -> dict[str, object]:
    """Prepare provider-free Markdown chunks for host-agent translation."""

    language_code = validate_translation_language_code(language_code)
    return start_markdown_agent_translation_job(
        document,
        language_code,
        source_path=source_path,
    )


def finish_markdown_agent_translation(
    job: Mapping[str, object],
    translated_chunks: Mapping[str, object] | list[Mapping[str, object]],
) -> dict[str, object]:
    """Reconstruct Markdown from chunks translated by a host agent."""

    return finish_markdown_agent_translation_job(job, translated_chunks)


def start_notebook_agent_translation(
    notebook: str | Mapping[str, object],
    language_code: str,
    source_path: str | Path | None = None,
) -> dict[str, object]:
    """Prepare provider-free notebook Markdown chunks for host-agent translation."""

    language_code = validate_translation_language_code(language_code)
    return start_notebook_agent_translation_job(
        notebook,
        language_code,
        source_path=source_path,
    )


def finish_notebook_agent_translation(
    job: Mapping[str, object],
    translated_chunks: Mapping[str, object] | list[Mapping[str, object]],
) -> dict[str, object]:
    """Reconstruct a notebook from Markdown chunks translated by a host agent."""

    return finish_notebook_agent_translation_job(job, translated_chunks)


def translate_image_content(
    image_path: str | Path,
    language_code: str,
    options: ImageTranslationOptions | Mapping[str, object] | None = None,
) -> Image.Image:
    """Translate image text and return a rendered image without saving metadata."""

    language_code = validate_translation_language_code(language_code)
    resolved_options = _coerce_image_translation_options(options)
    translator = ImageTranslator.create(
        root_dir=resolved_options.root_dir,
    )
    return translator.translate_image(
        image_path,
        language_code,
        fast_mode=resolved_options.fast_mode,
    )


def rewrite_notebook_paths(
    content: str,
    source_path: str | Path,
    target_path: str | Path,
    policy: MarkdownPathRewritePolicy | Mapping[str, object],
) -> str:
    """Rewrite markdown-cell paths for a translated project notebook target."""

    return rewrite_notebook_paths_for_project(
        content,
        source_path=source_path,
        target_path=target_path,
        policy=policy,
    )


def rewrite_markdown_paths(
    content: str,
    source_path: str | Path,
    target_path: str | Path,
    policy: MarkdownPathRewritePolicy | Mapping[str, object],
) -> str:
    """Rewrite markdown/frontmatter paths for a translated project target."""

    return rewrite_markdown_paths_for_project(
        content,
        source_path=source_path,
        target_path=target_path,
        policy=policy,
    )


def compute_pretranslation_virtual_inputs(
    root_path: Path,
    translation_types: list[str],
    repo_url: str | None = None,
) -> dict[Path, str]:
    """Return virtual source content for deterministic pre-translation rewrites."""
    if "markdown" not in translation_types:
        return {}

    readme_path = (root_path / "README.md").resolve()
    if not readme_path.exists():
        return {}

    original = readme_path.read_text(encoding="utf-8")
    updated = render_updated_readme_languages_table(original, repo_url=repo_url)
    updated = render_updated_readme_other_courses(updated)
    if updated == original:
        return {}
    return {readme_path: updated}


def _run_translation_impl(
    language_codes: str,
    root_dir: str = ".",
    update: bool = False,
    images: bool = False,
    markdown: bool = False,
    notebook: bool = False,
    debug: bool = False,
    save_logs: bool = False,
    yes: bool = True,
    add_disclaimer: bool = False,
    translations_dir: str | None = None,
    image_dir: str | None = None,
    root_dirs: Iterable[str] | None = None,
    groups: Iterable[tuple[str, str | None]] | None = None,
    repo_url: str | None = None,
    glossaries: Iterable[str] | None = None,
    readme_only: bool = False,
    dry_run: bool = False,
    translation_state_provider=None,
    concurrency: int = 1,
    include: Iterable[str] | None = None,
    exclude: Iterable[str] | None = None,
    context: str | None = None,
    context_file: str | Path | None = None,
    plan_json_path: str | Path | None = None,
    markdown_model_run: MarkdownModelRun | None = None,
    retry_pairs: set[tuple[Path, str]] | None = None,
    source_language: str | None = None,
) -> tuple[int, int]:
    """Implementation for the programmatic translation entrypoint.

    Set ``readme_only`` to translate only the root README while keeping
    document links pointed at the source tree.
    """
    configure_safe_console_output()
    reporter = get_progress_reporter()
    translation_context = resolve_translation_context(context, context_file)

    def _split_lang_placeholder(path: str) -> tuple[str, str | None]:
        placeholder = "<lang>"
        if placeholder not in path:
            return path, None

        prefix, suffix = path.split(placeholder, 1)
        prefix = prefix.rstrip("/\\")
        suffix = suffix.lstrip("/\\")

        return prefix, (suffix or None)

    def _run_single_group(
        *,
        language_codes: str,
        root_dir: str,
        update: bool,
        images: bool,
        markdown: bool,
        notebook: bool,
        debug: bool,
        save_logs: bool,
        yes: bool,
        add_disclaimer: bool,
        translations_dir: str | None,
        image_dir: str | None,
        lang_subdir: str | None,
        repo_url: str | None,
        readme_only: bool,
        dry_run: bool,
        output_prepared: bool = False,
        translation_state_provider=None,
        include_patterns: Iterable[str] | None = None,
        exclude_patterns: Iterable[str] | None = None,
        context: str | None = None,
    ) -> tuple[int, int]:
        translation_types = list(
            resolve_translation_types(
                markdown=markdown,
                images=images,
                notebook=notebook,
                readme_only=readme_only,
            )
        )

        normalize_requested_language_codes(language_codes)

        if not dry_run:
            Config.check_configuration()

        if not dry_run and "images" in translation_types:
            cv_available = VisionConfig.check_configuration()
            if not cv_available:
                raise RuntimeError(
                    VisionConfig.missing_credentials_message()
                    + " See .env.template for required variables."
                )

        path_config = ProjectPathConfig.resolve(
            source=root_dir,
            output=translations_dir,
            include=include_patterns,
            exclude=exclude_patterns,
        )
        root_path = path_config.source_root

        if not output_prepared:
            log_file_path = setup_logging(
                root_path,
                debug=debug,
                save_logs=save_logs and not dry_run,
                command_name="translate",
            )
            if debug:
                logging.debug("Debug mode enabled.")
            reporter.header(
                command="run_translation",
                root_dir=root_path,
                languages=language_codes,
                modes=translation_types,
            )
            if not reporter.rich_enabled:
                reporter.info(f"Translation mode: {', '.join(translation_types)}")
            if save_logs and log_file_path is not None:
                reporter.info(f"Logs will be saved to: {log_file_path}")

        if not dry_run and (
            markdown_model_run is None or translation_types != ["markdown"]
        ):
            LLMConfig.validate_connectivity()
            logger.info("LLM health check passed.")
            reporter.success("LLM health check passed.")

        if not dry_run and "images" in translation_types:
            VisionConfig.validate_connectivity(on_warning=reporter.warning)
            logger.info("Vision health check passed.")
            reporter.success("Vision health check passed.")

        all_languages_selected = language_codes == "all"
        if all_languages_selected:
            reporter.warning(
                "Translating all languages at once can take a significant "
                "amount of time, especially for large projects."
            )
            if dry_run:
                reporter.info("Dry run: estimating all languages without confirmation.")
            elif yes:
                logger.info("Auto-confirming 'all' languages in non-interactive mode.")
                reporter.info("Auto-confirming translation for all languages...")

        request = build_translation_request(
            language_codes=language_codes,
            root_dir=root_dir,
            markdown=markdown,
            images=images,
            notebook=notebook,
            readme_only=readme_only,
        )
        language_codes = request.language_codes
        lang_list = request.language_list_values()
        translation_types = request.translation_types_list()

        if update:
            if request.mode == TranslationMode.README:
                reporter.warning(
                    "Update mode will delete existing translated README files "
                    f"for '{language_codes}' and re-translate them."
                )
            else:
                reporter.warning(
                    "Update mode will delete all existing translations for "
                    f"'{language_codes}' and re-translate them."
                )

        try:
            effective_translations_dir = path_config.output_root
            effective_image_dir = (
                (root_path / image_dir).resolve()
                if image_dir is not None and not Path(image_dir).is_absolute()
                else (
                    Path(image_dir).resolve()
                    if image_dir is not None
                    else (root_path / "translated_images")
                )
            )

            migrator = LanguageFolderMigrator(
                root_path,
                translations_dir=effective_translations_dir,
                image_dir=effective_image_dir,
            )
            alias_entries = migrator.detect_alias_folders()
            if retry_pairs is None and alias_entries:
                canon_set = set(lang_list)
                relevant = [e for e in alias_entries if e.canonical in canon_set]
                if relevant:
                    plan = LanguageFolderMigrator.format_plan(relevant)
                    logger.info("Language folder migration plan:\n%s", plan)
                    reporter.print(plan, markup=False)
                    if dry_run:
                        reporter.info("Dry run: no changes will be made.")
                    else:
                        renamed, msgs = migrator.execute(relevant, dry_run=False)
                        logger.info("Auto-migrated %d language folder(s).", renamed)
                        for m in msgs:
                            logger.warning(m)
        except Exception as e:  # pragma: no cover
            logger.warning(f"Language folder migration step skipped: {e}")

        if not dry_run and retry_pairs is None:
            try:
                for lang in lang_list:
                    lang_root = (
                        effective_translations_dir
                        if "effective_translations_dir" in locals()
                        else (root_path / "translations")
                    ) / lang
                    if lang_subdir:
                        lang_root = lang_root / lang_subdir

                    normalize_language_codes_in_lang_metadata(
                        lang_root,
                        lang,
                    )
                    normalize_language_codes_in_lang_metadata(
                        (
                            effective_image_dir
                            if "effective_image_dir" in locals()
                            else (root_path / "translated_images")
                        )
                        / lang,
                        lang,
                    )
                    normalize_language_codes_in_lang_metadata(
                        root_path / "translated_images_fast" / lang,
                        lang,
                    )
            except Exception as e:  # pragma: no cover
                logger.debug(f"Metadata normalization skipped: {e}")

            readme_path = root_path / "README.md"
            try:
                if update_readme_languages_table(readme_path, repo_url=repo_url):
                    reporter.success("Updated README languages table from template.")
                else:
                    reporter.info(
                        "README languages table not updated "
                        "(markers missing or template unavailable)."
                    )
            except Exception as e:  # pragma: no cover
                logger.warning(f"Failed to update README languages table: {e}")

            try:
                if update_readme_other_courses(readme_path):
                    reporter.success(
                        "Updated README 'Other courses' section from template."
                    )
            except Exception as e:  # pragma: no cover
                logger.warning(f"Failed to update README 'Other courses': {e}")

        if dry_run:
            reporter.success("Dry run complete: no changes made.")
            return 0, 0

        if request.mode == TranslationMode.README:
            readme_kwargs = {
                "translations_dir": translations_dir,
                "image_dir": image_dir,
                "add_disclaimer": add_disclaimer,
                "lang_subdir": lang_subdir,
                "concurrency": concurrency,
            }
            if context is not None:
                readme_kwargs["context"] = context
            if markdown_model_run is not None:
                readme_kwargs["markdown_translator"] = MarkdownTranslator.create(
                    root_dir=root_path, context=context, model_run=markdown_model_run
                )
            translator = ReadmeTranslator(
                language_codes,
                root_dir,
                **readme_kwargs,
            )
            results = translator.translate(update=update)
            logger.info(f"README translation completed for languages: {language_codes}")
            return sum(not result.skipped for result in results), 0

        translator_kwargs = {
            "translation_types": translation_types,
            "add_disclaimer": add_disclaimer,
            "translations_dir": translations_dir,
            "image_dir": image_dir,
            "lang_subdir": lang_subdir,
            "concurrency": concurrency,
        }
        if include_patterns:
            translator_kwargs["include_patterns"] = include_patterns
        if exclude_patterns:
            translator_kwargs["exclude_patterns"] = exclude_patterns
        if context is not None:
            translator_kwargs["context"] = context
        if translation_state_provider is not None:
            translator_kwargs["translation_state_provider"] = translation_state_provider
        if markdown_model_run is not None and "markdown" in translation_types:
            translator_kwargs["markdown_model_run"] = markdown_model_run

        translator = ProjectTranslator(
            language_codes,
            root_dir,
            **translator_kwargs,
        )

        if source_language:
            translator.translation_manager.source_language = source_language
        if retry_pairs is not None:
            translator.translation_manager.retry_pairs = scoped_retries[
                root_path.resolve()
            ]
        result = translator.translate_project(
            update=update,
        )

        logger.info(f"Project translation completed for languages: {language_codes}")
        if isinstance(result, tuple) and len(result) == 2:
            modified_count, errors = result
            return int(modified_count), len(errors)
        return 0, 0

    def _merge_estimates(
        current: dict[str, int],
        incoming: dict[str, int],
    ) -> dict[str, int]:
        merged = dict(current)
        for key in (
            "markdown",
            "notebook",
            "images",
            "outdated_markdown",
            "outdated_notebook",
            "outdated_images",
            "outdated",
            "total",
            "words",
        ):
            merged[key] = int(merged.get(key, 0)) + int(incoming.get(key, 0))
        return merged

    def _echo_estimate_summary(
        est: dict[str, int],
        translation_types: list[str],
    ) -> None:
        translation_parts: list[str] = []
        if "markdown" in translation_types:
            translation_parts.append(f"markdown: {est.get('markdown', 0):,}")
        if "notebook" in translation_types:
            translation_parts.append(f"notebook: {est.get('notebook', 0):,}")
        if "images" in translation_types:
            translation_parts.append(f"images: {est.get('images', 0):,}")

        retranslation_parts: list[str] = []
        if "markdown" in translation_types:
            retranslation_parts.append(
                f"outdated markdowns: {est.get('outdated_markdown', 0):,}"
            )
        if "notebook" in translation_types:
            retranslation_parts.append(
                f"outdated notebooks: {est.get('outdated_notebook', 0):,}"
            )
        if "images" in translation_types:
            retranslation_parts.append(
                f"outdated images: {est.get('outdated_images', 0):,}"
            )

        breakdown_sections: list[str] = []
        if translation_parts:
            breakdown_sections.append(f"translation: {'; '.join(translation_parts)}")
        if retranslation_parts:
            breakdown_sections.append(
                f"retranslation: {'; '.join(retranslation_parts)}"
            )
        breakdown = " | ".join(breakdown_sections) if breakdown_sections else "none"
        estimate_rows: list[tuple[str, int]] = []
        for part in translation_parts:
            label, value = part.rsplit(": ", 1)
            estimate_rows.append((f"Translation: {label}", int(value.replace(",", ""))))
        for part in retranslation_parts:
            label, value = part.rsplit(": ", 1)
            estimate_rows.append(
                (f"Retranslation: {label}", int(value.replace(",", "")))
            )
        reporter.estimate_summary(
            title="Estimated Translation Volume",
            total_tokens=est.get("total", 0),
            total_words=est.get("words", 0),
            rows=estimate_rows,
            fallback=(
                "Estimated translation volume before translation: "
                f"{est.get('total', 0):,} tokens ({est.get('words', 0):,} words) "
                f"(breakdown: {breakdown})"
            ),
        )

    def _compute_estimate_for_group(
        *,
        language_codes: str,
        root_dir: str,
        update: bool,
        markdown: bool,
        images: bool,
        notebook: bool,
        add_disclaimer: bool,
        translations_dir: str | None,
        image_dir: str | None,
        lang_subdir: str | None,
        repo_url: str | None,
        readme_only: bool,
        include_patterns: Iterable[str] | None,
        exclude_patterns: Iterable[str] | None,
    ) -> dict[str, int]:
        request = build_translation_request(
            language_codes=language_codes,
            root_dir=root_dir,
            markdown=markdown,
            images=images,
            notebook=notebook,
            readme_only=readme_only,
        )
        translation_types = request.translation_types_list()

        virtual_file_contents = compute_pretranslation_virtual_inputs(
            request.root_path,
            translation_types,
            repo_url=repo_url,
        )

        if request.mode == TranslationMode.README:
            translator = ReadmeTranslator(
                request.language_codes,
                root_dir,
                translations_dir=translations_dir,
                image_dir=image_dir,
                add_disclaimer=add_disclaimer,
                lang_subdir=lang_subdir,
                initialize_translator=False,
            )
            readme_path = request.root_path / "README.md"
            source_text = virtual_file_contents.get(readme_path.resolve())
            source_hash = (
                calculate_string_hash(source_text) if source_text is not None else None
            )
            total_tokens = translator.estimate_tokens(
                update=update,
                source_text=source_text,
                source_hash=source_hash,
            )
            total_words = translator.estimate_words(
                update=update,
                source_text=source_text,
                source_hash=source_hash,
            )
            return {
                "markdown": total_tokens,
                "notebook": 0,
                "images": 0,
                "outdated_markdown": 0,
                "outdated_notebook": 0,
                "outdated_images": 0,
                "outdated": 0,
                "total": total_tokens,
                "words": total_words,
            }

        translator = ProjectTranslator(
            request.language_codes,
            root_dir,
            translation_types=translation_types,
            add_disclaimer=add_disclaimer,
            translations_dir=translations_dir,
            image_dir=image_dir,
            lang_subdir=lang_subdir,
            initialize_translators=False,
            include_patterns=include_patterns,
            exclude_patterns=exclude_patterns,
        )
        est = estimate_translation_tokens(
            translator.translation_manager,
            update=update,
            virtual_file_contents=virtual_file_contents,
        )
        words_est = estimate_translation_words(
            translator.translation_manager,
            update=update,
            virtual_file_contents=virtual_file_contents,
        )

        return {
            "markdown": int(est.get("markdown", 0) or 0),
            "notebook": int(est.get("notebook", 0) or 0),
            "images": int(est.get("images", 0) or 0),
            "outdated_markdown": int(est.get("outdated_markdown", 0) or 0),
            "outdated_notebook": int(est.get("outdated_notebook", 0) or 0),
            "outdated_images": int(est.get("outdated_images", 0) or 0),
            "outdated": int(est.get("outdated", 0) or 0),
            "total": int(est.get("total", 0) or 0),
            "words": int(words_est.get("total", 0) or 0),
        }

    with glossary_terms_scope(glossaries):
        aggregate_template = {
            "markdown": 0,
            "notebook": 0,
            "images": 0,
            "outdated_markdown": 0,
            "outdated_notebook": 0,
            "outdated_images": 0,
            "outdated": 0,
            "total": 0,
            "words": 0,
        }
        translation_types_for_summary = list(
            resolve_translation_types(
                markdown=markdown,
                images=images,
                notebook=notebook,
                readme_only=readme_only,
            )
        )

        execution_targets: list[tuple[str, str | None, str | None]] = []
        if groups is not None:
            for per_root, per_translations in list(groups):
                per_translations_dir: str | None = per_translations
                per_lang_subdir: str | None = None
                if per_translations is not None:
                    base_part, suffix = _split_lang_placeholder(per_translations)
                    per_translations_dir = base_part or None
                    per_lang_subdir = suffix
                execution_targets.append(
                    (per_root, per_translations_dir, per_lang_subdir)
                )
        elif root_dirs is not None:
            for per_root in list(root_dirs):
                execution_targets.append((per_root, translations_dir, None))
        else:
            execution_targets.append((root_dir, translations_dir, None))

        scoped_retries: dict[Path, set[tuple[Path, str]]] = {}
        if retry_pairs is not None:
            if (
                not retry_pairs
                or update
                or dry_run
                or readme_only
                or plan_json_path
                or include
                or exclude
            ):
                raise ValueError(
                    "An exact retry requires a non-empty selection and normal project mode."
                )
            roots = [Path(t[0]).resolve() for t in execution_targets]
            for path, language in retry_pairs:
                if (
                    not path.is_absolute()
                    or path.resolve() != path
                    or not path.is_file()
                ):
                    raise ValueError(
                        "Retry source must be an existing absolute file without symlinks."
                    )
                matches = [base for base in roots if path.is_relative_to(base)]
                if len(matches) != 1:
                    raise ValueError(
                        "Retry source must belong to exactly one translation root."
                    )
                scoped_retries.setdefault(matches[0], set()).add((path, language))
            execution_targets = [
                t for t in execution_targets if Path(t[0]).resolve() in scoped_retries
            ]

        output_prepared = False
        if len(execution_targets) == 1:
            per_root, _, _ = execution_targets[0]
            root_path = Path(per_root).resolve()
            if not root_path.exists():
                raise ValueError(f"Root directory does not exist: {per_root}")
            if not root_path.is_dir():
                raise ValueError(f"Root path is not a directory: {per_root}")

            log_file_path = setup_logging(
                root_path,
                debug=debug,
                save_logs=save_logs and not dry_run,
                command_name="translate",
            )
            if debug:
                logging.debug("Debug mode enabled.")
            reporter.header(
                command="run_translation",
                root_dir=root_path,
                languages=language_codes,
                modes=translation_types_for_summary,
            )
            if not reporter.rich_enabled:
                reporter.info(
                    f"Translation mode: {', '.join(translation_types_for_summary)}"
                )
            if save_logs and log_file_path is not None:
                reporter.info(f"Logs will be saved to: {log_file_path}")
            output_prepared = True

        aggregated_estimate = dict(aggregate_template)
        group_estimates: list[dict[str, int]] = []
        estimate_targets = execution_targets if retry_pairs is None else []
        for per_root, per_translations_dir, per_lang_subdir in estimate_targets:
            group_estimate = _compute_estimate_for_group(
                language_codes=language_codes,
                root_dir=per_root,
                update=update,
                markdown=markdown,
                images=images,
                notebook=notebook,
                add_disclaimer=add_disclaimer,
                translations_dir=per_translations_dir,
                image_dir=image_dir,
                lang_subdir=per_lang_subdir,
                repo_url=repo_url,
                readme_only=readme_only,
                include_patterns=include,
                exclude_patterns=exclude,
            )
            group_estimates.append(group_estimate)
            aggregated_estimate = _merge_estimates(aggregated_estimate, group_estimate)

        if retry_pairs is None:
            _echo_estimate_summary(aggregated_estimate, translation_types_for_summary)
        if plan_json_path is not None:
            plans = []
            for (per_root, per_translations_dir, _), estimate in zip(
                execution_targets, group_estimates
            ):
                request = build_translation_request(
                    language_codes=language_codes,
                    root_dir=per_root,
                    markdown=markdown,
                    images=images,
                    notebook=notebook,
                    readme_only=readme_only,
                )
                path_config = ProjectPathConfig.resolve(
                    source=per_root,
                    output=per_translations_dir,
                    include=include,
                    exclude=exclude,
                )
                plans.append(
                    build_translation_plan(
                        paths=path_config,
                        languages=request.language_list_values(),
                        translation_types=request.translation_types_list(),
                        estimates=estimate,
                        update=update,
                        readme_only=readme_only,
                    )
                )
            plan_payload: dict[str, object]
            if len(plans) == 1:
                plan_payload = plans[0]
            else:
                plan_payload = {"schema": PLAN_SCHEMA, "plans": plans}
            write_translation_plan(plan_json_path, plan_payload)
            reporter.info(f"Translation plan written to: {plan_json_path}")

        group_errors = []
        total_translated = 0
        total_failed = 0
        for per_root, per_translations_dir, per_lang_subdir in execution_targets:
            try:
                translated, failed = _run_single_group(
                    language_codes=language_codes,
                    root_dir=per_root,
                    update=update,
                    images=images,
                    markdown=markdown,
                    notebook=notebook,
                    debug=debug,
                    save_logs=save_logs,
                    yes=yes,
                    add_disclaimer=add_disclaimer,
                    translations_dir=per_translations_dir,
                    image_dir=image_dir,
                    lang_subdir=per_lang_subdir,
                    repo_url=repo_url,
                    readme_only=readme_only,
                    dry_run=dry_run,
                    output_prepared=output_prepared,
                    translation_state_provider=translation_state_provider,
                    include_patterns=include,
                    exclude_patterns=exclude,
                    context=translation_context,
                )
            except PartialTranslationError as exc:
                group_errors.extend(exc.errors)
                translated, failed = exc.translated, exc.failed
            total_translated += translated
            total_failed += failed
        if group_errors:
            raise PartialTranslationError(
                total_translated, group_errors, failed=total_failed
            )
        return total_translated, total_failed


def run_translation(
    language_codes: str,
    root_dir: str = ".",
    update: bool = False,
    images: bool = False,
    markdown: bool = False,
    notebook: bool = False,
    debug: bool = False,
    save_logs: bool = False,
    yes: bool = True,
    add_disclaimer: bool = False,
    translations_dir: str | None = None,
    image_dir: str | None = None,
    root_dirs: Iterable[str] | None = None,
    groups: Iterable[tuple[str, str | None]] | None = None,
    repo_url: str | None = None,
    glossaries: Iterable[str] | None = None,
    readme_only: bool = False,
    dry_run: bool = False,
    progress_callback: TranslationEventCallback | None = None,
    json_events_path: str | Path | None = None,
    translation_state_provider: TranslationStateProvider | None = None,
    concurrency: int = 1,
    source: str | Path | None = None,
    output: str | Path | None = None,
    include: Iterable[str] | None = None,
    exclude: Iterable[str] | None = None,
    context: str | None = None,
    context_file: str | Path | None = None,
    plan_json_path: str | Path | None = None,
    markdown_models: MarkdownModelOptions | None = None,
    retry_pairs: set[tuple[Path, str]] | None = None,
    source_language: str | None = None,
) -> tuple[int, int]:
    """Programmatic translation entrypoint mirroring the translate CLI options.

    ``retry_pairs`` restricts execution to exact absolute source paths and languages.
    ``source_language`` preserves same-language prose while relocating links.
    ``progress_callback`` receives versioned ``TranslationEvent`` objects for
    integration code. ``json_events_path`` writes the same events as NDJSON except
    during a dry run, when file output is disabled.
    ``plan_json_path`` writes a versioned plan and remains enabled during dry runs.
    A dry run performs local discovery and estimation without provider credentials,
    connectivity checks, or translation output writes.
    ``translation_state_provider`` lets hosted integrations supply accepted
    source/target baselines and receive generated candidates. When omitted,
    Markdown translation keeps the existing full-file behavior.
    ``concurrency`` limits simultaneous text file/language translations within
    each stage and defaults to sequential execution. Images are unaffected.
    ``markdown_models`` optionally chooses Azure deployments for primary
    Markdown translation and bounded recovery after repeated validation failures.
    The run-wide limit is split among requested languages, with extra calls
    allocated in request order. If there are more languages than calls, each
    language may claim one call while the run still has budget.
    """
    from co_op_translator.utils.common.task_utils import validate_concurrency

    validate_concurrency(concurrency)
    if source is not None:
        root_dir = str(source)
    if output is not None:
        translations_dir = str(output)

    with translation_event_context(
        callback=progress_callback,
        json_events_path=json_events_path if not dry_run else None,
    ):
        try:
            markdown_model_run = None
            if markdown_models is not None and not dry_run:
                recovery_languages, _ = normalize_requested_language_codes(
                    language_codes
                )
                markdown_model_run = MarkdownModelRun(
                    markdown_models, recovery_languages
                )
            result = _run_translation_impl(
                language_codes=language_codes,
                root_dir=root_dir,
                update=update,
                images=images,
                markdown=markdown,
                notebook=notebook,
                debug=debug,
                save_logs=save_logs,
                yes=yes,
                add_disclaimer=add_disclaimer,
                translations_dir=translations_dir,
                image_dir=image_dir,
                root_dirs=root_dirs,
                groups=groups,
                repo_url=repo_url,
                glossaries=glossaries,
                readme_only=readme_only,
                dry_run=dry_run,
                translation_state_provider=translation_state_provider,
                concurrency=concurrency,
                include=include,
                exclude=exclude,
                context=context,
                context_file=context_file,
                plan_json_path=plan_json_path,
                markdown_model_run=markdown_model_run,
                retry_pairs=retry_pairs,
                source_language=source_language,
            )
        except PartialTranslationError as exc:
            emit_translation_event(
                "run_completed",
                translated=exc.translated,
                failed=exc.failed,
                metadata={"dry_run": dry_run, "partial": True},
            )
            raise
        except Exception as exc:
            emit_translation_event("run_failed", message=str(exc), level="error")
            raise

        emit_translation_event(
            "run_completed",
            translated=result[0],
            failed=result[1],
            metadata={
                "dry_run": dry_run,
            },
        )
        return result


def translate_project(*args, **kwargs) -> tuple[int, int]:
    """Programmatic project translation entrypoint."""

    return run_translation(*args, **kwargs)

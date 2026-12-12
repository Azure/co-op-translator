"""
Translate command implementation for Co-op Translator CLI.
"""

import asyncio
import logging
import click
from pathlib import Path

from co_op_translator.config.base_config import Config
from co_op_translator.config.vision_config.config import VisionConfig
from co_op_translator.config.llm_config.config import LLMConfig
from co_op_translator.utils.common.logging_utils import setup_logging
from co_op_translator.utils.common.file_utils import (
    update_readme_languages_table,
    update_readme_other_courses,
)
from co_op_translator.utils.common.metadata_utils import (
    normalize_language_codes_in_lang_metadata,
)
from co_op_translator.utils.common.events import (
    emit_translation_event,
    translation_event_context,
)
from co_op_translator.utils.common.progress import get_progress_reporter
from co_op_translator.utils.common.context import resolve_translation_context
from co_op_translator.utils.common.exit_codes import (
    CliExitError,
    EXIT_CONFIGURATION,
    EXIT_FATAL,
    EXIT_PARTIAL_FAILURE,
    PartialTranslationError,
)
from co_op_translator.utils.common.files.project_paths import ProjectPathConfig
from co_op_translator.utils.common.planning import (
    build_translation_plan,
    write_translation_plan,
)
from co_op_translator.utils.common.word_estimation import estimate_translation_words

logger = logging.getLogger(__name__)

# Keep these dependencies injectable for callers and tests while deferring their
# expensive imports until Click invokes the command callback.
ProjectTranslator = None
ReadmeTranslator = None


@click.command(name="translate")
@click.option(
    "--language-codes",
    "-l",
    required=True,
    help='Space-separated language codes for translation (e.g., "es fr de" or "all").',
)
@click.option(
    "--root-dir",
    "--source",
    "root_dir",
    "-r",
    default=".",
    help="Root directory of the project (default is current directory).",
)
@click.option(
    "--translations-dir",
    "--output",
    "translations_dir",
    type=click.Path(path_type=Path),
    default=None,
    help=(
        "Output directory for Markdown and notebook translations. Relative paths "
        "are resolved under --root-dir (default: translations)."
    ),
)
@click.option(
    "--include",
    "include_patterns",
    multiple=True,
    help="Include source paths matching this glob. Repeat for multiple patterns.",
)
@click.option(
    "--exclude",
    "exclude_patterns",
    multiple=True,
    help="Exclude source paths matching this glob. Repeat for multiple patterns.",
)
@click.option(
    "--context-file",
    type=click.Path(exists=True, dir_okay=False, path_type=Path),
    default=None,
    help="UTF-8 file containing terminology and style guidance for translation.",
)
@click.option(
    "--concurrency",
    type=click.IntRange(min=1),
    default=1,
    show_default=True,
    help="Maximum simultaneous file/language translations (including images).",
)
@click.option(
    "--update",
    "-u",
    is_flag=True,
    help="Update translations by deleting and recreating them (Warning: Existing translations will be lost).",
)
@click.option(
    "--images",
    "-img",
    is_flag=True,
    help="Only translate image files. Select the provider with CO_OP_TRANSLATOR_VISION_PROVIDER. "
    "Default: GPT-6.1 Terra (azure_openai). Optional: azure_document_intelligence. "
    "Deprecated: azure_computer_vision (retires September 25, 2028).",
)
@click.option("--markdown", "-md", is_flag=True, help="Only translate markdown files.")
@click.option("--notebook", "-nb", is_flag=True, help="Only translate notebook files.")
@click.option(
    "--readme-only",
    is_flag=True,
    help="Translate only the root README.md and keep links to source documents.",
)
@click.option("--debug", "-d", is_flag=True, help="Enable debug mode.")
@click.option(
    "--save-logs",
    "-s",
    is_flag=True,
    help=(
        "Save logs to the logs/ directory under --root-dir (always at DEBUG "
        "level; ignored during --dry-run)."
    ),
)
@click.option(
    "--json-events",
    type=click.Path(dir_okay=False, path_type=Path),
    default=None,
    help=(
        "Write machine-readable translation events as NDJSON to this file "
        "(ignored during --dry-run)."
    ),
)
@click.option(
    "--plan-json",
    type=click.Path(dir_okay=False, path_type=Path),
    default=None,
    help=(
        "Write a versioned translation plan as JSON. This is the only file "
        "written during --dry-run."
    ),
)
@click.option(
    "--fix",
    "-x",
    is_flag=True,
    help="Retranslate files with low confidence scores based on previous evaluation results.",
)
@click.option(
    "--min-confidence",
    "-c",
    default=0.7,
    type=float,
    help="Minimum confidence threshold (0.0-1.0) for identifying translations to fix. Only used with --fix.",
)
@click.option(
    "--add-disclaimer/--no-disclaimer",
    default=True,
    help="Add machine translation disclaimer sections to translated markdown and notebooks (default: enabled).",
)
@click.option(
    "--fast",
    "-f",
    is_flag=True,
    help=(
        "[Deprecated] Use fast mode for image translation (up to 3x faster at a slight "
        "cost to quality and alignment). This option is deprecated and may be removed in a "
        "future release."
    ),
)
@click.option(
    "--yes",
    "--non-interactive",
    "yes",
    "-y",
    is_flag=True,
    help="Automatically confirm all prompts (useful for CI/CD pipelines).",
)
@click.option(
    "--repo-url",
    default=None,
    help="Repository URL to show in the 'Prefer to Clone Locally?' advisory inside the languages table.",
)
@click.option(
    "--migrate-language-folders",
    is_flag=True,
    help=(
        "Detect and optionally rename alias-based language folders (e.g., tw, cn, br) "
        "to canonical BCP 47 (zh-TW, zh-CN, pt-BR)."
    ),
)
@click.option(
    "--dry-run",
    is_flag=True,
    help=(
        "Estimate translation work and preview language-folder migrations without "
        "requiring provider credentials or writing files."
    ),
)
def translate_command(
    language_codes,
    root_dir,
    translations_dir,
    include_patterns,
    exclude_patterns,
    context_file,
    update,
    images,
    markdown,
    notebook,
    readme_only,
    debug,
    save_logs,
    json_events,
    plan_json,
    fix,
    fast,
    yes,
    min_confidence,
    add_disclaimer,
    repo_url,
    migrate_language_folders,
    dry_run,
    concurrency,
):
    """
    CLI for translating project files.

    Usage examples:

    1. Default behavior (add new translations without deleting existing ones):
       translate -l "ko"
       translate -l "es fr de" -r "./my_project"

    2. Add only new Korean image translations (no existing translations are deleted):
       translate -l "ko" -img

    3. Add only new Korean notebook translations:
       translate -l "ko" -nb

    4. Update all Korean translations (Warning: This deletes all existing Korean translations before re-translating):
       translate -l "ko" -u

    5. Update only Korean images (Warning: This deletes all existing Korean images before re-translating):
       translate -l "ko" -img -u

    6. Add new markdown translations for Korean without affecting other translations:
       translate -l "ko" -md

    7. Fix low confidence translations based on previous evaluation results:
       translate -l "ko" --fix

    8. Fix low confidence translations with custom threshold:
       translate -l "ko" --fix -c 0.8

    9. Fix low confidence translations for specific files only:
       translate -l "ko" --fix -md

    10. Use fast mode for image translation:
       translate -l "ko" -img -f

    Debug mode example:
    - translate -l "ko" -d: Enable debug logging.
    """
    from co_op_translator.core.project.language_migrator import LanguageFolderMigrator
    from co_op_translator.core.project.project_translator import (
        ProjectTranslator as DefaultProjectTranslator,
    )
    from co_op_translator.core.project.readme_translator import (
        ReadmeTranslator as DefaultReadmeTranslator,
    )
    from co_op_translator.core.project.translation.request import (
        TranslationMode,
        build_translation_request,
        normalize_requested_language_codes,
        resolve_translation_types,
    )

    project_translator_class = ProjectTranslator or DefaultProjectTranslator
    readme_translator_class = ReadmeTranslator or DefaultReadmeTranslator
    reporter = get_progress_reporter()
    event_scope = translation_event_context(
        json_events_path=json_events if not dry_run else None
    )
    event_scope.__enter__()

    try:
        if dry_run and fix:
            raise click.UsageError(
                "--fix cannot be combined with --dry-run because low-confidence "
                "retranslation is not included in the dry-run estimate."
            )

        translation_types = list(
            resolve_translation_types(
                markdown=markdown,
                images=images,
                notebook=notebook,
                readme_only=readme_only,
            )
        )

        try:
            normalize_requested_language_codes(language_codes)
        except ValueError as exc:
            raise CliExitError(str(exc), EXIT_CONFIGURATION) from exc

        # Validate root directory and README before checking provider credentials
        try:
            path_config = ProjectPathConfig.resolve(
                source=root_dir,
                output=translations_dir,
                include=include_patterns,
                exclude=exclude_patterns,
            )
            translation_context = resolve_translation_context(context_file=context_file)
        except ValueError as exc:
            message = str(exc)
            if message.startswith("Output path is not a directory:"):
                message = message.replace(
                    "Output path is not a directory:",
                    "Not a directory for --translations-dir/--output:",
                    1,
                )
            raise CliExitError(message, EXIT_CONFIGURATION) from exc
        root_path = path_config.source_root
        translations_path = path_config.output_root

        if readme_only and not (root_path / "README.md").is_file():
            raise CliExitError(
                f"README.md not found under {root_path}", EXIT_CONFIGURATION
            )

        if not dry_run:
            try:
                Config.check_configuration()
            except Exception as exc:
                raise CliExitError(str(exc), EXIT_CONFIGURATION) from exc

        # Check Azure AI Service availability if images are included
        if not dry_run and "images" in translation_types:
            cv_available = VisionConfig.check_configuration()
            if not cv_available:
                raise CliExitError(
                    VisionConfig.missing_credentials_message()
                    + " See .env.template for required variables.",
                    EXIT_CONFIGURATION,
                )

        log_file_path = setup_logging(
            root_path,
            debug=debug,
            save_logs=save_logs and not dry_run,
            command_name="translate",
        )
        if debug:
            logging.debug("Debug mode enabled.")
        reporter.header(
            command="translate",
            root_dir=root_path,
            languages=language_codes,
            modes=translation_types,
        )
        if not reporter.rich_enabled:
            reporter.info(f"Translation mode: {', '.join(translation_types)}")
        if save_logs and log_file_path is not None:
            reporter.info(f"Logs will be saved to: {log_file_path}")

        # (Preview moved after language normalization)

        # Now run the LLM health check; raises on failure
        if not dry_run:
            try:
                LLMConfig.validate_connectivity()
            except Exception as exc:
                raise CliExitError(str(exc), EXIT_CONFIGURATION) from exc
            logger.info("LLM health check passed.")
            reporter.success("LLM health check passed.")

        # If images are selected, validate Vision connectivity as well
        if not dry_run and "images" in translation_types:
            # Vision health check; raises on failure
            VisionConfig.validate_connectivity(on_warning=reporter.warning)
            logger.info("Vision health check passed.")
            reporter.success("Vision health check passed.")

        # Normalize language codes and handle 'all'
        all_languages_selected = language_codes == "all"
        if all_languages_selected:
            reporter.warning(
                "Translating all languages at once can take a significant amount "
                "of time, especially when dealing with large markdown-based "
                "open-source projects that have many documents."
            )
            reporter.info(
                "For better efficiency, it's recommended that contributors handle individual languages and upload their translations separately."
            )
            # Option to proceed or not
            if dry_run:
                reporter.info("Dry run: estimating all languages without confirmation.")
            elif not yes:
                confirmation_all = click.prompt(
                    "Do you still want to proceed with translating all languages? Type 'yes' to continue",
                    type=str,
                )

                if confirmation_all.lower() != "yes":
                    reporter.info("Translation for 'all' languages cancelled.")
                    return
                else:
                    reporter.info("Proceeding with translation for all languages...")
            else:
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

        if readme_only and fix:
            raise click.ClickException("--readme-only cannot be used with --fix.")

        # Detect and migrate alias-based language folders for the SELECTED languages
        # This runs before any translation work to avoid redundant re-translation.
        try:
            migrator = LanguageFolderMigrator(
                root_path, translations_dir=translations_path
            )
            alias_entries = migrator.detect_alias_folders()
            if alias_entries:
                # Filter only entries relevant to selected canonical languages
                relevant = [e for e in alias_entries if e.canonical in lang_list]
                if relevant:
                    reporter.print(
                        "\n[bold cyan]Migration plan[/bold cyan] (selected languages):"
                    )
                    reporter.print(
                        LanguageFolderMigrator.format_plan(relevant),
                        markup=False,
                    )
                    if dry_run:
                        reporter.info("Dry run: no changes will be made.")
                    else:
                        do_migrate = migrate_language_folders or yes
                        if not do_migrate:
                            # Ask for confirmation when not explicitly requested and not auto-confirmed
                            confirm = click.prompt(
                                "Migrate alias folders now? Type 'yes' to continue",
                                type=str,
                                default="no",
                            )
                            do_migrate = confirm.strip().lower() == "yes"

                        if do_migrate:
                            renamed, msgs = migrator.execute(relevant, dry_run=False)
                            reporter.success(
                                f"Auto-migrate renamed {renamed} folder(s)."
                            )
                            for m in msgs:
                                reporter.print(f"- {m}", markup=False)
                        else:
                            reporter.info("Proceeding without migration.")
            else:
                if migrate_language_folders and dry_run:
                    reporter.info("No non-standard language folders detected.")
        except Exception as e:
            logger.warning(f"Language folder migration step skipped: {e}")

        # Ensure per-language metadata files store canonical language_code values.
        if not dry_run:
            try:
                for lang in lang_list:
                    # <translations-dir>/<lang>/.co-op-translator.json
                    normalize_language_codes_in_lang_metadata(
                        translations_path / lang, lang
                    )
                    # translated_images/<lang>/.co-op-translator.json
                    normalize_language_codes_in_lang_metadata(
                        root_path / "translated_images" / lang, lang
                    )
                    # translated_images_fast/<lang>/.co-op-translator.json (best-effort)
                    normalize_language_codes_in_lang_metadata(
                        root_path / "translated_images_fast" / lang, lang
                    )
            except Exception as e:
                logger.debug(f"Metadata normalization skipped: {e}")

        # Show deprecation warning when fast image mode is enabled
        if fast and "images" in translation_types:
            reporter.warning(
                "Image fast mode is deprecated and may be removed in a future "
                "release. Consider running without --fast for the recommended "
                "behavior."
            )

        # Show warning and prompt if update is selected
        if update:
            if request.mode == TranslationMode.README:
                reporter.warning(
                    "The update command will delete existing translated README "
                    f"files for '{language_codes}' and re-translate them."
                )
            else:
                reporter.warning(
                    "The update command will delete all existing translations "
                    f"for '{language_codes}' and re-translate everything."
                )
            if dry_run:
                reporter.info(
                    "Dry run: estimating update impact without deleting files."
                )
            elif not yes:
                confirmation_update = click.prompt(
                    "Do you want to continue? Type 'yes' to proceed", type=str
                )

                if confirmation_update.lower() != "yes":
                    reporter.info("Update cancelled by user.")
                    return
                else:
                    reporter.info("Proceeding with update...")
            else:
                reporter.info("Auto-confirming update operation...")

        if request.mode == TranslationMode.README:
            translator = readme_translator_class(
                language_codes,
                root_dir,
                translations_dir=translations_path,
                add_disclaimer=add_disclaimer,
                initialize_translator=not dry_run,
                concurrency=concurrency,
                context=translation_context,
            )
        else:
            translator = project_translator_class(
                language_codes,
                root_dir,
                translations_dir=translations_path,
                translation_types=translation_types,
                add_disclaimer=add_disclaimer,
                initialize_translators=not dry_run,
                concurrency=concurrency,
                include_patterns=path_config.include_patterns,
                exclude_patterns=path_config.exclude_patterns,
                context=translation_context,
            )

        # Estimate tokens before running translation and print a concise summary
        try:
            if request.mode == TranslationMode.README:
                total_tokens = translator.estimate_tokens(update=update)
                total_words = translator.estimate_words(update=update)
                est = {
                    "markdown": total_tokens,
                    "notebook": 0,
                    "images": 0,
                    "outdated_markdown": 0,
                    "outdated_notebook": 0,
                    "outdated_images": 0,
                    "total": total_tokens,
                    "words": total_words,
                }
            else:
                est = translator.translation_manager.estimate_tokens(update=update)
                word_estimate = estimate_translation_words(
                    translator.translation_manager, update=update
                )
                est["words"] = word_estimate.get("total", 0)
            translation_parts = []
            if "markdown" in translation_types:
                translation_parts.append(f"markdown: {est.get('markdown', 0):,}")
            if "notebook" in translation_types:
                translation_parts.append(f"notebook: {est.get('notebook', 0):,}")
            if "images" in translation_types:
                translation_parts.append(f"images: {est.get('images', 0):,}")

            retranslation_parts = []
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

            breakdown_sections = []
            if translation_parts:
                breakdown_sections.append(
                    f"translation: {'; '.join(translation_parts)}"
                )
            if retranslation_parts:
                breakdown_sections.append(
                    f"retranslation: {'; '.join(retranslation_parts)}"
                )
            breakdown = " | ".join(breakdown_sections) if breakdown_sections else "none"
            estimate_rows: list[tuple[str, int]] = []
            for part in translation_parts:
                label, value = part.rsplit(": ", 1)
                estimate_rows.append(
                    (f"Translation: {label}", int(value.replace(",", "")))
                )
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
                    "Estimated tokens before translation: "
                    f"{est.get('total', 0):,} (breakdown: {breakdown})"
                ),
            )
            if plan_json is not None:
                plan = build_translation_plan(
                    paths=path_config,
                    languages=lang_list,
                    translation_types=translation_types,
                    estimates=est,
                    update=update,
                    readme_only=request.mode == TranslationMode.README,
                )
                write_translation_plan(plan_json, plan)
                reporter.info(f"Translation plan written to: {plan_json}")
        except Exception as e:
            if dry_run:
                raise RuntimeError(f"Failed to estimate translation work: {e}") from e
            logger.debug(f"Failed to compute estimated tokens: {e}")

        # If dry-run, stop after estimation without making any changes
        if dry_run:
            reporter.success("Dry run complete: no changes made.")
            emit_translation_event(
                "run_completed",
                translated=0,
                failed=0,
                metadata={"dry_run": True},
            )
            return

        # Translate README sources as-is so freshness metadata matches committed content.
        if request.mode != TranslationMode.README:
            # Update README shared sections BEFORE translation
            readme_path = root_path / "README.md"
            try:
                if update_readme_languages_table(readme_path, repo_url=repo_url):
                    reporter.success("Updated README languages table from template.")
                else:
                    reporter.info(
                        "README languages table not updated "
                        "(markers missing or template unavailable)."
                    )
            except Exception as e:
                logger.warning(f"Failed to update README languages table: {e}")

            try:
                if update_readme_other_courses(readme_path):
                    reporter.success(
                        "Updated README 'Other courses' section from template."
                    )
            except Exception as e:
                logger.warning(f"Failed to update README 'Other courses': {e}")

        if fix:
            reporter.info(
                f"Fixing translations with confidence below {min_confidence}..."
            )

            # Fix is only applicable to markdown files, not images
            if images and not markdown:
                reporter.info("Note: --fix only applies to markdown files, not images.")

            # Handle language codes
            if language_codes.lower() == "all":
                lang_list = Config.get_language_codes()
            else:
                lang_list = [code.strip() for code in language_codes.split()]

            total_retranslated = 0
            total_errors = 0

            for lang_code in lang_list:
                logger.info(f"Processing language: {lang_code}")

                try:
                    retranslated_count, errors = asyncio.run(
                        translator.retranslate_low_confidence_files(
                            lang_code, min_confidence
                        )
                    )

                    total_retranslated += retranslated_count
                    total_errors += len(errors)

                    if retranslated_count > 0:
                        logger.info(
                            f"{retranslated_count} files were retranslated successfully"
                        )
                    else:
                        logger.info(
                            f"No files with confidence below {min_confidence} were found or needed retranslation"
                        )

                    if errors:
                        logger.warning(
                            f"Errors during retranslation: {len(errors)} errors"
                        )
                        for error in errors:
                            logger.error(f"Error detail: {error}")
                except Exception as e:
                    logger.error(f"Error processing {lang_code}: {str(e)}")

            reporter.print("\n[bold cyan]Summary[/bold cyan]")
            reporter.success(f"Total files retranslated: {total_retranslated}")
            if total_errors > 0:
                reporter.error(f"Total errors: {total_errors}")
                raise PartialTranslationError(
                    total_retranslated,
                    [f"{total_errors} low-confidence retranslation error(s)"],
                    failed=total_errors,
                )

            logger.info(
                f"Project translation completed for languages: {language_codes}"
            )

        else:
            if request.mode == TranslationMode.README:
                results = translator.translate(update=update)
                translated_count = (
                    sum(not result.skipped for result in results)
                    if isinstance(results, list)
                    else 0
                )
                failed_count = 0
            else:
                # Call translate_project with determined settings
                result = translator.translate_project(
                    update=update,
                    fast_mode=fast,
                )
                if isinstance(result, tuple) and len(result) == 2:
                    translated_count, errors = result
                    failed_count = len(errors)
                else:
                    translated_count = 0
                    failed_count = 0

            logger.info(
                f"Project translation completed for languages: {language_codes}"
            )

        if fix:
            translated_count = total_retranslated
            failed_count = total_errors
        emit_translation_event(
            "run_completed",
            translated=translated_count,
            failed=failed_count,
            metadata={"dry_run": dry_run},
        )

    except PartialTranslationError as e:
        emit_translation_event(
            "run_completed",
            translated=e.translated,
            failed=e.failed,
            metadata={"dry_run": dry_run, "partial": True},
        )
        raise CliExitError(str(e), EXIT_PARTIAL_FAILURE) from e
    except click.ClickException as e:
        emit_translation_event("run_failed", message=str(e), level="error")
        raise
    except Exception as e:
        if debug:
            logger.exception("An error occurred during translation")
        emit_translation_event("run_failed", message=str(e), level="error")
        raise CliExitError(str(e), EXIT_FATAL) from e
    finally:
        event_scope.__exit__(None, None, None)

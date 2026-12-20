"""Execute an explicit retry manifest without running project-wide maintenance."""

from __future__ import annotations

from functools import partial
from pathlib import Path

from co_op_translator.config.constants import SUPPORTED_MARKDOWN_EXTENSIONS


async def translate_selected(manager, pairs: set[tuple[Path, str]], fast_mode: bool):
    tasks = []
    items = []
    root = manager.root_dir.resolve()

    async def translate_image(path, language):
        result = await manager.translate_image(path, language, fast_mode=fast_mode)
        return result if result and result != str(path) else ""

    for path, language in sorted(pairs):
        relative = path.relative_to(root)
        if (
            language not in manager.language_codes
            or not path.is_file()
            or path.resolve() != path
            or path.is_relative_to(manager.translations_dir.resolve())
            or path.is_relative_to(manager.image_dir.resolve())
            or ".git" in relative.parts
        ):
            raise ValueError("Invalid retry source or language")
        suffix = path.suffix.lower()
        if suffix in SUPPORTED_MARKDOWN_EXTENSIONS:
            kind, translate = "markdown", manager.translate_markdown
        elif suffix in manager.supported_notebook_extensions:
            kind, translate = "notebook", manager.translate_notebook
        elif suffix in manager.supported_image_extensions:
            kind, translate = "images", translate_image
        else:
            raise ValueError("Unsupported retry file type")
        if kind not in manager.translation_types:
            raise ValueError("Retry file type disabled")
        target = (
            manager._get_translated_image_path(path, language)
            if kind == "images"
            else manager._get_language_root(language) / relative
        )
        if target.resolve() != target or target == path:
            raise ValueError("Invalid retry output path")
        items.append((str(path), language))
        tasks.append(partial(translate, path, language))

    results = await manager.process_text_requests(
        tasks,
        "Retrying failed translations",
        file_info=items,
        stage_key="retrying_failed_translations",
        unit="file",
    )
    errors = [
        f"Failed to retranslate file: {path} (lang: {language})"
        for (path, language), result in zip(items, results, strict=True)
        if not result
    ]
    return len(items) - len(errors), errors

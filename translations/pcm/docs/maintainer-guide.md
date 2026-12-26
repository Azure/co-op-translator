# Guide for people wey dey maintain am

Dis page dey summarize how dem connect API, CLI, and documentation site together.

## Public API boundary

Dem export the stable Python API from:

```python
co_op_translator.api
```

Dem organize the public API into helpers for content translation, path rewriting, project orchestration, and review:

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

`TranslationStateProvider` na the persistence boundary for hosted integrations.
E gats keep generated candidates separate from accepted baselines so
translation wey dem never merge no go fit become the source of truth.

When you dey add new public APIs, update:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- the API tests wey relate to am under `tests/co_op_translator/`for example `test_api.py` or `test_review_api.py`

No document lower-level `core` modules as stable API unless the project plan to support dem directly.

## CLI entry points

The package define these Poetry scripts:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` e dey choose where to send am based on the script name:

- `translate` e dey call `co_op_translator.cli.translate.translate_command`
- `evaluate` e dey call `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` e dey call `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` e dey call `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` e dey bypass `__main__.py` and e dey call `co_op_translator.mcp.server:main` directly.

When you dey add or change CLI options, update:

- the related `src/co_op_translator/cli/*.py` command
- `docs/cli.md`
- tests wey relate to CLI, if the behavior change

## MCP server

Dem implement the MCP server for:

```python
co_op_translator.mcp.server
```

The server dey intentionally wrap the public Python API instead of calling lower-level `core` modules. Keep dis boundary as e be so MCP clients, Python callers, and the CLI go share the same behavior.

When you dey add or change MCP tools, update:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` if the public API surface change

Repository translation tools fit be called by models through MCP and fit write many files. Keep `dry_run=True` as the default, and require `confirm_write=True` before project translation wey no be dry-run.

## Translation flow

The high-level flow for project translation be:

1. Parse CLI arguments or API parameters.
2. Check LLM configuration with `LLMConfig`.
3. Check the configured image provider if dem select image translation.
4. Normalize language codes.
5. Find aliases for legacy language folders.
6. Estimate the amount of translation.
7. Update the language sections for/README and course when e apply.
8. Hand over project translation to `ProjectTranslator`.
9. `ProjectTranslator` hand over file processing to `TranslationManager`.

`TranslationManager` Dem build am from mixins wey handle specific file types:

- `ProjectMarkdownTranslationMixin` E handle Markdown file reading, content translation, path rewriting, metadata, disclaimers, and writing files.
- `ProjectNotebookTranslationMixin` E handle notebook file reading, Markdown-cell translation, path rewriting, metadata, disclaimers, and writing files.
- `ProjectImageTranslationMixin` E handle image discovery and text extraction,/translation, rendered image writing, and metadata.

The lower-level content APIs no dey run the project workflow:

1. `translate_markdown_content` and `translate_notebook_content` dem dey translate content wey dey memory only.
2. `translate_image_content` E dey translate text inside one image and return a rendered image object.
3. `rewrite_markdown_paths` and `rewrite_notebook_paths` na helpers for post-processing wey dem call explicitly. Dem no dey translate or write to the project.

## Review flow

The deterministic review flow be:

1. Parse CLI arguments or API parameters.
2. Normalize the language codes wey dem request.
3. Build one or more review targets from `root_dir`, `root_dirs`, or `groups`.
4. Optionally limit the source files with `--changed-from`.
5. Run deterministic checks for structure, translation freshness, Markdown integrity, and local link/and image paths.
6. Print either text output or GitHub-flavored Markdown.
7. Exit with failure if review errors show.

The review flow no need API keys and e dey available for local checks or consumer CI wey people opt into. Dis repository no dey run `co-op-review` automatically for every pull request.

## Updating pinned dependencies

After you change one dependency for `pyproject.toml`, run `poetry lock` and generate both exports again with `poetry-plugin-export`. Keep the SHA-256 hashes.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

Keep `az-ai-healthcheck[vision]` and `pyjwt[crypto]` inside `requirements.txt` if the exporter no include the extra names. Run `python -m pytest tests/test_dependency_manifests.py` to check the versions, hashes, and extras against the lock file.

The build, docs, and Poetry bootstrap environments get separate `requirements-*.in` files. To refresh one, run the command wey dey for the matching `.txt` header with `--upgrade`. The fuzz job dey use the Linux x86-64 wheel for Python 3.12 inside `requirements-fuzz.txt`.

## Documentation site

Dem configure the docs site with:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

The `docs/` directory na the official source for documentation. No add new guides for end users outside dis directory unless the project intentionally add another published documentation surface.

Build am locally:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

Preview am locally:

```bash
python -m mkdocs serve
```

Dem write the generated site to `site/`, and git ignore am.

## GitHub Pages workflow

`.github/workflows/docs.yml` dey build the site for pull requests and deploy am when dem push to `main`.

The workflow dey install:

```bash
pip install --require-hashes -r requirements-docs.txt
```

The docs workflow dey install only the documentation toolchain. `mkdocs.yml` dey point `mkdocstrings` to `src/` so dem fit render public API pages from the source tree without installing the full runtime dependency set. If future API docs need to import optional runtime providers during the build, update both `.github/workflows/docs.yml` and dis guide together.

## Docs quality bar

Before you merge documentation changes, run:

```bash
python -m mkdocs build --strict
git diff --check
```

Use strict builds so broken links, invalid navigation entries, and API rendering problems go fail early.
# ನಿರ್ವಹಕರ ಮಾರ್ಗದರ್ಶಿ

API, CLI ಮತ್ತು ದಸ್ತಾವೇಜೀಕರಣ ತಾಣವು ಹೇಗೆ ಒಟ್ಟಿಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತವೆ ಎಂಬುದನ್ನು ಈ ಪುಟ ಸಂಕ್ಷಿಪ್ತವಾಗಿ ವಿವರಿಸುತ್ತದೆ.

## ಸಾರ್ವಜನಿಕ API ಗಡಿ

ಸ್ಥಿರವಾದ Python API ಅನ್ನು ಇಲ್ಲಿಂದ ರಫ್ತು ಮಾಡಲಾಗುತ್ತದೆ:

```python
co_op_translator.api
```

ಸಾರ್ವಜನಿಕ API ಅನ್ನು ವಿಷಯ ಅನುವಾದ ಸಹಾಯಕಗಳು, ಪಥ ಮರುಬರೆಯುವ ಸಹಾಯಕಗಳು, ಪ್ರಾಜೆಕ್ಟ್ ಸಂಯೋಜನೆ ಮತ್ತು ಪರಿಶೀಲನೆ ಎಂದು ವಿಂಗಡಿಸಲಾಗಿದೆ:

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

`TranslationStateProvider` ಹೋಸ್ಟ್ ಮಾಡಿದ ಸಂಯೋಜನೆಗಳಿಗಾಗಿ ಇದು ಸ್ಥಿರ ಸಂಗ್ರಹಣೆಯ ಗಡಿಯಾಗಿದೆ.
ರಚಿಸಲಾದ ಅಭ್ಯರ್ಥಿಗಳನ್ನು ಸ್ವೀಕರಿಸಿದ ಮೂಲ ಆವೃತ್ತಿಗಳಿಂದ ಪ್ರತ್ಯೇಕವಾಗಿಡಬೇಕು; ಇದರಿಂದ ಒಂದು
ವಿಲೀನಗೊಳ್ಳದ ಅನುವಾದವು ಸತ್ಯದ ಮೂಲವಾಗಲು ಸಾಧ್ಯವಾಗುವುದಿಲ್ಲ.

ಹೊಸ ಸಾರ್ವಜನಿಕ APIಗಳನ್ನು ಸೇರಿಸುವಾಗ, ಇವುಗಳನ್ನು ನವೀಕರಿಸಿ:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- ಸಂಬಂಧಿತ API ಪರೀಕ್ಷೆಗಳನ್ನು ಈ ಸ್ಥಳದಲ್ಲಿ `tests/co_op_translator/`; ಉದಾಹರಣೆಗೆ `test_api.py` ಅಥವಾ `test_review_api.py`

ಕೆಳಮಟ್ಟದ `core` ಮಾಡ್ಯೂಲ್‌ಗಳನ್ನು ಸ್ಥಿರ API ಎಂದು ದಾಖಲಿಸುವುದನ್ನು ತಪ್ಪಿಸಿ; ಪ್ರಾಜೆಕ್ಟ್ ಅವುಗಳಿಗೆ ನೇರ ಬೆಂಬಲ ನೀಡಲು ಉದ್ದೇಶಿಸದಿದ್ದರೆ.

## CLI ಪ್ರವೇಶ ಬಿಂದುಗಳು

ಪ್ಯಾಕೇಜ್ ಈ Poetry ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳನ್ನು ವ್ಯಾಖ್ಯಾನಿಸುತ್ತದೆ:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` ಸ್ಕ್ರಿಪ್ಟ್ ಹೆಸರಿನ ಆಧಾರದ ಮೇಲೆ ರವಾನಿಸುತ್ತದೆ:

- `translate` ಅನ್ನು ಕರೆಯುತ್ತದೆ `co_op_translator.cli.translate.translate_command`
- `evaluate` ಅನ್ನು ಕರೆಯುತ್ತದೆ `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` ಅನ್ನು ಕರೆಯುತ್ತದೆ `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` ಅನ್ನು ಕರೆಯುತ್ತದೆ `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` ಇದನ್ನು ಬದಿಗಿಟ್ಟು `__main__.py` ಮತ್ತು ಕರೆಯುತ್ತದೆ `co_op_translator.mcp.server:main` ನೇರವಾಗಿ.

CLI ಆಯ್ಕೆಗಳನ್ನು ಸೇರಿಸುವಾಗ ಅಥವಾ ಬದಲಾಯಿಸುವಾಗ, ಇವುಗಳನ್ನು ನವೀಕರಿಸಿ:

- ಸಂಬಂಧಿತ `src/co_op_translator/cli/*.py` ಆಜ್ಞೆ
- `docs/cli.md`
- ನಡವಳಿಕೆ ಬದಲಾದರೆ, CLI-ಸಂಬಂಧಿತ ಪರೀಕ್ಷೆಗಳು

## MCP ಸರ್ವರ್

MCP ಸರ್ವರ್ ಅನ್ನು ಇಲ್ಲಿ ಕಾರ್ಯಗತಗೊಳಿಸಲಾಗಿದೆ:

```python
co_op_translator.mcp.server
```

ಸರ್ವರ್ ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ಕೆಳಮಟ್ಟದ `core` ಮಾಡ್ಯೂಲ್‌ಗಳನ್ನು ಕರೆಯುವ ಬದಲು ಸಾರ್ವಜನಿಕ Python API ಅನ್ನು ಸುತ್ತುವರಿಯುತ್ತದೆ. MCP ಕ್ಲೈಂಟ್‌ಗಳು, Python ಕರೆಮಾಡುವವರು ಮತ್ತು CLI ಒಂದೇ ನಡವಳಿಕೆಯನ್ನು ಹಂಚಿಕೊಳ್ಳುವಂತೆ ಈ ಗಡಿಯನ್ನು ಹಾಗೆಯೇ ಇರಿಸಿ.

MCP ಪರಿಕರಗಳನ್ನು ಸೇರಿಸುವಾಗ ಅಥವಾ ಬದಲಾಯಿಸುವಾಗ, ಇವುಗಳನ್ನು ನವೀಕರಿಸಿ:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` ಸಾರ್ವಜನಿಕ API ವ್ಯಾಪ್ತಿ ಬದಲಾದರೆ

ರೆಪೊಸಿಟರಿಯ ಅನುವಾದ ಪರಿಕರಗಳನ್ನು MCP ಮೂಲಕ ಮಾದರಿಯಿಂದ ಕರೆಯಬಹುದು ಮತ್ತು ಅವು ಅನೇಕ ಫೈಲ್‌ಗಳನ್ನು ಬರೆಯಬಲ್ಲವು. ಇದನ್ನು `dry_run=True` ಡೀಫಾಲ್ಟ್ ಆಗಿ ಇರಿಸಿ ಮತ್ತು `confirm_write=True` ಡ್ರೈ-ರನ್ ಅಲ್ಲದ ಪ್ರಾಜೆಕ್ಟ್ ಅನುವಾದಕ್ಕೆ ಮೊದಲು ಕಡ್ಡಾಯಗೊಳಿಸಿ.

## ಅನುವಾದದ ಹರಿವು

ಪ್ರಾಜೆಕ್ಟ್ ಅನುವಾದದ ಉನ್ನತಮಟ್ಟದ ಹರಿವು ಹೀಗಿದೆ:

1. CLI ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳು ಅಥವಾ API ಪ್ಯಾರಾಮೀಟರ್‌ಗಳನ್ನು ಪಾರ್ಸ್ ಮಾಡಿ.
2. ಇದರೊಂದಿಗೆ LLM ಸಂರಚನೆಯನ್ನು ಮೌಲ್ಯೀಕರಿಸಿ `LLMConfig`.
3. ಚಿತ್ರ ಅನುವಾದವನ್ನು ಆಯ್ಕೆ ಮಾಡಿದಾಗ ಸಂರಚಿತ ಚಿತ್ರ ಪೂರೈಕೆದಾರರನ್ನು ಮೌಲ್ಯೀಕರಿಸಿ.
4. ಭಾಷಾ ಕೋಡ್‌ಗಳನ್ನು ಸಾಮಾನ್ಯೀಕರಿಸಿ.
5. ಹಳೆಯ ಭಾಷಾ ಫೋಲ್ಡರ್ ಪರ್ಯಾಯ ಹೆಸರುಗಳನ್ನು ಪತ್ತೆಹಚ್ಚಿ.
6. ಅನುವಾದದ ಪ್ರಮಾಣವನ್ನು ಅಂದಾಜಿಸಿ.
7. ಅಗತ್ಯವಿದ್ದಾಗ README ಭಾಷೆಯ/ಕೋರ್ಸ್ ವಿಭಾಗಗಳನ್ನು ನವೀಕರಿಸಿ.
8. ಪ್ರಾಜೆಕ್ಟ್ ಅನುವಾದವನ್ನು ಇದಕ್ಕೆ ವಹಿಸಿ `ProjectTranslator`.
9. `ProjectTranslator` ಫೈಲ್ ಸಂಸ್ಕರಣೆಯನ್ನು ಇದಕ್ಕೆ ವಹಿಸುತ್ತದೆ `TranslationManager`.

`TranslationManager` ಗಮನ ಕೇಂದ್ರೀಕರಿಸಿದ ಫೈಲ್-ಪ್ರಕಾರ ಮಿಕ್ಸಿನ್‌ಗಳಿಂದ ಸಂಯೋಜಿತವಾಗಿದೆ:

- `ProjectMarkdownTranslationMixin` Markdown ಫೈಲ್ ಓದು, ವಿಷಯ ಅನುವಾದ, ಪಥ ಮರುಬರೆಯುವಿಕೆ, ಮೆಟಾಡೇಟಾ, ಹಕ್ಕುತ್ಯಾಗಗಳು ಮತ್ತು ಬರವಣಿಗೆಯನ್ನು ನಿರ್ವಹಿಸುತ್ತದೆ.
- `ProjectNotebookTranslationMixin` ನೋಟ್‌ಬುಕ್ ಫೈಲ್ ಓದು, Markdown ಸೆಲ್ ಅನುವಾದ, ಪಥ ಮರುಬರೆಯುವಿಕೆ, ಮೆಟಾಡೇಟಾ, ಹಕ್ಕುತ್ಯಾಗಗಳು ಮತ್ತು ಬರವಣಿಗೆಯನ್ನು ನಿರ್ವಹಿಸುತ್ತದೆ.
- `ProjectImageTranslationMixin` ಚಿತ್ರಗಳ ಪತ್ತೆ, ಪಠ್ಯ ಹೊರತೆಗೆಯುವಿಕೆ/ಅನುವಾದ, ರೆಂಡರ್ ಮಾಡಿದ ಚಿತ್ರಗಳ ಬರವಣಿಗೆ ಮತ್ತು ಮೆಟಾಡೇಟಾವನ್ನು ನಿರ್ವಹಿಸುತ್ತದೆ.

ಕೆಳಮಟ್ಟದ ವಿಷಯ APIಗಳು ಪ್ರಾಜೆಕ್ಟ್ ಕಾರ್ಯಪ್ರವಾಹವನ್ನು ಬಿಟ್ಟುಬಿಡುತ್ತವೆ:

1. `translate_markdown_content` ಮತ್ತು `translate_notebook_content` ಮೆಮೊರಿಯಲ್ಲಿರುವ ವಿಷಯವನ್ನು ಮಾತ್ರ ಅನುವಾದಿಸುತ್ತವೆ.
2. `translate_image_content` ಒಂದೇ ಚಿತ್ರದಲ್ಲಿನ ಪಠ್ಯವನ್ನು ಅನುವಾದಿಸಿ, ರೆಂಡರ್ ಮಾಡಿದ ಚಿತ್ರ ವಸ್ತುವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ.
3. `rewrite_markdown_paths` ಮತ್ತು `rewrite_notebook_paths` ಸ್ಪಷ್ಟವಾದ ನಂತರದ-ಸಂಸ್ಕರಣಾ ಸಹಾಯಕಗಳಾಗಿವೆ. ಅವು ಯಾವುದೇ ಅನುವಾದ ಅಥವಾ ಪ್ರಾಜೆಕ್ಟ್ ಬರವಣಿಗೆಯನ್ನು ಮಾಡುವುದಿಲ್ಲ.

## ಪರಿಶೀಲನಾ ಹರಿವು

ನಿರ್ಧಾರಾತ್ಮಕ ಪರಿಶೀಲನಾ ಹರಿವು ಹೀಗಿದೆ:

1. CLI ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳು ಅಥವಾ API ಪ್ಯಾರಾಮೀಟರ್‌ಗಳನ್ನು ಪಾರ್ಸ್ ಮಾಡಿ.
2. ಕೋರಿದ ಭಾಷಾ ಕೋಡ್‌ಗಳನ್ನು ಸಾಮಾನ್ಯೀಕರಿಸಿ.
3. ಇವುಗಳಿಂದ ಒಂದು ಅಥವಾ ಹೆಚ್ಚು ಪರಿಶೀಲನಾ ಗುರಿಗಳನ್ನು ರಚಿಸಿ `root_dir`, `root_dirs`, ಅಥವಾ `groups`.
4. ಐಚ್ಛಿಕವಾಗಿ ಮೂಲ ಫೈಲ್‌ಗಳನ್ನು ಇದರಿಂದ ಮಿತಿಗೊಳಿಸಿ `--changed-from`.
5. ರಚನೆ, ಅನುವಾದದ ತಾಜಾತನ, Markdown ಸಮಗ್ರತೆ ಮತ್ತು ಸ್ಥಳೀಯ ಲಿಂಕ್‌ಗಳಿಗಾಗಿ ನಿರ್ಧಾರಾತ್ಮಕ ಪರಿಶೀಲನೆಗಳನ್ನು ನಡೆಸಿ/ಚಿತ್ರ ಪಥಗಳು.
6. ಪಠ್ಯ ಅಥವಾ GitHub-ಶೈಲಿಯ Markdown ರೂಪದಲ್ಲಿ ಫಲಿತಾಂಶವನ್ನು ಮುದ್ರಿಸಿ.
7. ಪರಿಶೀಲನೆಯಲ್ಲಿ ದೋಷಗಳು ಕಂಡುಬಂದರೆ ವೈಫಲ್ಯ ಸ್ಥಿತಿಯೊಂದಿಗೆ ನಿರ್ಗಮಿಸಿ.

ಪರಿಶೀಲನಾ ಹರಿವಿಗೆ API ಕೀಗಳ ಅಗತ್ಯವಿಲ್ಲ; ಸ್ಥಳೀಯ ಪರಿಶೀಲನೆಗಳಿಗೆ ಅಥವಾ ಆಯ್ಕೆಯ ಗ್ರಾಹಕ CI ಗಾಗಿ ಇದು ಲಭ್ಯವಿರುತ್ತದೆ. ಈ ರೆಪೊಸಿಟರಿಯು `co-op-review` ಪ್ರತಿ ಪುಲ್ ರಿಕ್ವೆಸ್ಟ್‌ನಲ್ಲಿ ಸ್ವಯಂಚಾಲಿತವಾಗಿ.

## ಪಿನ್ ಮಾಡಿದ ಅವಲಂಬನೆಗಳನ್ನು ನವೀಕರಿಸುವುದು

ಇದರಲ್ಲಿ ಅವಲಂಬನೆಯನ್ನು ಬದಲಾಯಿಸಿದ ಬಳಿಕ `pyproject.toml`, ಚಲಾಯಿಸಿ `poetry lock` ಮತ್ತು ಎರಡೂ ರಫ್ತುಗಳನ್ನು ಮರುಸೃಷ್ಟಿಸಿ `poetry-plugin-export`. SHA-256 ಹ್ಯಾಶ್‌ಗಳನ್ನು ಹಾಗೆಯೇ ಇರಿಸಿ.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

ಇರಿಸಿ `az-ai-healthcheck[vision]` ಮತ್ತು `pyjwt[crypto]` ಇದರಲ್ಲಿ `requirements.txt` ರಫ್ತುದಾರನು ಹೆಚ್ಚುವರಿ ಹೆಸರುಗಳನ್ನು ಬಿಟ್ಟರೆ. ಚಲಾಯಿಸಿ `python -m pytest tests/test_dependency_manifests.py` ಲಾಕ್ ಫೈಲ್‌ನಲ್ಲಿರುವ ಆವೃತ್ತಿಗಳು, ಹ್ಯಾಶ್‌ಗಳು ಮತ್ತು ಹೆಚ್ಚುವರಿ ಅವಲಂಬನೆಗಳನ್ನು ಪರಿಶೀಲಿಸಲು.

ಬಿಲ್ಡ್, ದಸ್ತಾವೇಜುಗಳು ಮತ್ತು Poetry ಬೂಟ್‌ಸ್ಟ್ರ್ಯಾಪ್ ಪರಿಸರಗಳಿಗೆ ಪ್ರತ್ಯೇಕ `requirements-*.in` ಫೈಲ್‌ಗಳಿವೆ. ಒಂದನ್ನು ನವೀಕರಿಸಲು, ಸಂಬಂಧಿತ ಶೀರ್ಷಿಕೆಯಲ್ಲಿರುವ ಆಜ್ಞೆಯನ್ನು `.txt` ಇದರೊಂದಿಗೆ ಚಲಾಯಿಸಿ `--upgrade`ಫಝ್ ಕೆಲಸವು Python 3.12 ಗಾಗಿ Linux x86-64 ವೀಲ್ ಅನ್ನು ಬಳಸುತ್ತದೆ; ಅದು ಇಲ್ಲಿದೆ `requirements-fuzz.txt`.

## ದಸ್ತಾವೇಜೀಕರಣ ತಾಣ

ದಸ್ತಾವೇಜುಗಳ ತಾಣವನ್ನು ಇದರಿಂದ ಸಂರಚಿಸಲಾಗಿದೆ:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

ಈ `docs/` ಡೈರೆಕ್ಟರಿಯೇ ಅಧಿಕೃತ ದಸ್ತಾವೇಜು ಮೂಲವಾಗಿದೆ. ಪ್ರಾಜೆಕ್ಟ್ ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ಮತ್ತೊಂದು ಪ್ರಕಟಿತ ದಸ್ತಾವೇಜು ಮೇಲ್ಮೈಯನ್ನು ಪರಿಚಯಿಸದ ಹೊರತು, ಈ ಡೈರೆಕ್ಟರಿಯ ಹೊರಗೆ ಅಂತಿಮ ಬಳಕೆದಾರರಿಗಾಗಿ ಹೊಸ ಮಾರ್ಗದರ್ಶಿಗಳನ್ನು ಸೇರಿಸಬೇಡಿ.

ಸ್ಥಳೀಯವಾಗಿ ನಿರ್ಮಿಸಿ:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

ಸ್ಥಳೀಯವಾಗಿ ಪೂರ್ವವೀಕ್ಷಿಸಿ:

```bash
python -m mkdocs serve
```

ರಚಿಸಿದ ತಾಣವನ್ನು ಇಲ್ಲಿ ಬರೆಯಲಾಗುತ್ತದೆ `site/`, ಇದನ್ನು git ನಿರ್ಲಕ್ಷಿಸುತ್ತದೆ.

## ಪುಲ್ ರಿಕ್ವೆಸ್ಟ್‌ಗಳಲ್ಲಿ ತಾಣವನ್ನು ನಿರ್ಮಿಸಿ, ಪುಶ್‌ಗಳಲ್ಲಿ ಇದಕ್ಕೆ ನಿಯೋಜಿಸುತ್ತದೆ

`.github/workflows/docs.yml` ತಾಣವನ್ನು ನಿರ್ಮಿಸುತ್ತದೆ `main`.

ಕಾರ್ಯಪ್ರವಾಹವು ಇವುಗಳನ್ನು ಸ್ಥಾಪಿಸುತ್ತದೆ:

```bash
pip install --require-hashes -r requirements-docs.txt
```

ದಸ್ತಾವೇಜುಗಳ ಕಾರ್ಯಪ್ರವಾಹವು ದಸ್ತಾವೇಜೀಕರಣ ಸಾಧನ ಸರಣಿಯನ್ನು ಮಾತ್ರ ಸ್ಥಾಪಿಸುತ್ತದೆ. `mkdocs.yml` ಸೂಚಿಸುತ್ತದೆ `mkdocstrings` ಇದಕ್ಕೆ `src/` ಇದರಿಂದ ಸಂಪೂರ್ಣ ರನ್‌ಟೈಮ್ ಅವಲಂಬನೆಗಳ ಗುಂಪನ್ನು ಸ್ಥಾಪಿಸದೆ, ಮೂಲ ಟ್ರೀನಿಂದಲೇ ಸಾರ್ವಜನಿಕ API ಪುಟಗಳನ್ನು ರೆಂಡರ್ ಮಾಡಬಹುದು. ಭವಿಷ್ಯದ API ದಸ್ತಾವೇಜುಗಳಿಗೆ ಬಿಲ್ಡ್ ಸಮಯದಲ್ಲಿ ಐಚ್ಛಿಕ ರನ್‌ಟೈಮ್ ಪೂರೈಕೆದಾರಗಳನ್ನು ಆಮದು ಮಾಡಿಕೊಳ್ಳಬೇಕಾದರೆ, ಇವೆರಡನ್ನೂ `.github/workflows/docs.yml` ಮತ್ತು ಈ ಮಾರ್ಗದರ್ಶಿಯನ್ನು ಒಟ್ಟಿಗೆ ನವೀಕರಿಸಿ.

## ದಸ್ತಾವೇಜುಗಳ ಗುಣಮಟ್ಟದ ಮಾನದಂಡ

ದಸ್ತಾವೇಜು ಬದಲಾವಣೆಗಳನ್ನು ವಿಲೀನಗೊಳಿಸುವ ಮೊದಲು, ಇದನ್ನು ಚಲಾಯಿಸಿ:

```bash
python -m mkdocs build --strict
git diff --check
```

ಕೊಂಡಿಗಳು ಮುರಿದಿದ್ದರೆ, ನ್ಯಾವಿಗೇಶನ್ ನಮೂದುಗಳು ಅಮಾನ್ಯವಾಗಿದ್ದರೆ ಅಥವಾ API ರೆಂಡರಿಂಗ್‌ನಲ್ಲಿ ಸಮಸ್ಯೆಗಳಿದ್ದರೆ ಬೇಗನೆ ಪತ್ತೆಯಾಗುವಂತೆ ಕಟ್ಟುನಿಟ್ಟಾದ ಬಿಲ್ಡ್‌ಗಳನ್ನು ಬಳಸಿ.
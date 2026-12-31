# ਰੱਖ-ਰਖਾਅਕਾਰ ਮਾਰਗਦਰਸ਼ਿਕਾ

ਇਹ ਪੰਨਾ ਦੱਸਦਾ ਹੈ ਕਿ API, CLI ਅਤੇ ਦਸਤਾਵੇਜ਼ੀਕਰਨ ਸਾਈਟ ਆਪਸ ਵਿੱਚ ਕਿਵੇਂ ਜੁੜੇ ਹੋਏ ਹਨ।

## ਜਨਤਕ API ਦੀ ਹੱਦ

ਸਥਿਰ Python API ਇੱਥੋਂ ਐਕਸਪੋਰਟ ਕੀਤੀ ਜਾਂਦੀ ਹੈ:

```python
co_op_translator.api
```

ਜਨਤਕ API ਨੂੰ ਸਮੱਗਰੀ ਅਨੁਵਾਦ ਸਹਾਇਕਾਂ, ਪਾਥ ਮੁੜ-ਲਿਖਣ ਸਹਾਇਕਾਂ, ਪ੍ਰੋਜੈਕਟ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਅਤੇ ਸਮੀਖਿਆ ਵਿੱਚ ਵਿਵਸਥਿਤ ਕੀਤਾ ਗਿਆ ਹੈ:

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

`TranslationStateProvider` ਹੋਸਟ ਕੀਤੀਆਂ ਇੰਟੀਗ੍ਰੇਸ਼ਨਾਂ ਲਈ ਸਥਾਈਕਰਨ ਦੀ ਹੱਦ ਹੈ।
ਇਸ ਨੂੰ ਤਿਆਰ ਕੀਤੇ ਉਮੀਦਵਾਰਾਂ ਨੂੰ ਸਵੀਕਾਰ ਕੀਤੇ ਬੇਸਲਾਈਨਾਂ ਤੋਂ ਵੱਖ ਰੱਖਣਾ ਚਾਹੀਦਾ ਹੈ, ਤਾਂ ਜੋ
ਅਣ-ਮਰਜ ਕੀਤਾ ਅਨੁਵਾਦ ਸੱਚਾਈ ਦਾ ਸਰੋਤ ਨਾ ਬਣ ਸਕੇ।

ਨਵੇਂ ਜਨਤਕ API ਜੋੜਦੇ ਸਮੇਂ, ਇਹ ਅੱਪਡੇਟ ਕਰੋ:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- ਸੰਬੰਧਿਤ API ਟੈਸਟ, ਜੋ ਇੱਥੇ ਹਨ `tests/co_op_translator/`ਜਿਵੇਂ ਕਿ `test_api.py` ਜਾਂ `test_review_api.py`

ਹੇਠਲੇ-ਪੱਧਰ ਦੇ `core` ਮੋਡੀਊਲਾਂ ਨੂੰ ਸਥਿਰ API ਵਜੋਂ ਦਰਜ ਕਰਨ ਤੋਂ ਬਚੋ, ਜਦ ਤੱਕ ਪ੍ਰੋਜੈਕਟ ਉਨ੍ਹਾਂ ਨੂੰ ਸਿੱਧੇ ਤੌਰ 'ਤੇ ਸਮਰਥਨ ਦੇਣ ਦਾ ਇਰਾਦਾ ਨਾ ਰੱਖਦਾ ਹੋਵੇ।

## CLI ਐਂਟਰੀ ਪੁਆਇੰਟ

ਪੈਕੇਜ ਇਹ Poetry ਸਕ੍ਰਿਪਟਾਂ ਪਰਿਭਾਸ਼ਿਤ ਕਰਦਾ ਹੈ:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` ਸਕ੍ਰਿਪਟ ਦੇ ਨਾਮ ਦੇ ਆਧਾਰ 'ਤੇ ਕਾਰਵਾਈ ਅੱਗੇ ਭੇਜਦਾ ਹੈ:

- `translate` ਨੂੰ ਕਾਲ ਕਰਦਾ ਹੈ `co_op_translator.cli.translate.translate_command`
- `evaluate` ਨੂੰ ਕਾਲ ਕਰਦਾ ਹੈ `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` ਨੂੰ ਕਾਲ ਕਰਦਾ ਹੈ `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` ਨੂੰ ਕਾਲ ਕਰਦਾ ਹੈ `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` ਨੂੰ ਬਾਈਪਾਸ ਕਰਦਾ ਹੈ `__main__.py` ਅਤੇ ਕਾਲ ਕਰਦਾ ਹੈ `co_op_translator.mcp.server:main` ਸਿੱਧੇ ਤੌਰ 'ਤੇ।

CLI ਵਿਕਲਪ ਜੋੜਦੇ ਜਾਂ ਬਦਲਦੇ ਸਮੇਂ, ਇਹ ਅੱਪਡੇਟ ਕਰੋ:

- ਸੰਬੰਧਿਤ `src/co_op_translator/cli/*.py` ਕਮਾਂਡ
- `docs/cli.md`
- ਜੇ ਵਰਤਾਰਾ ਬਦਲਦਾ ਹੈ ਤਾਂ CLI-ਸੰਬੰਧੀ ਟੈਸਟ

## MCP ਸਰਵਰ

MCP ਸਰਵਰ ਇੱਥੇ ਲਾਗੂ ਕੀਤਾ ਗਿਆ ਹੈ:

```python
co_op_translator.mcp.server
```

ਸਰਵਰ ਜਾਣ-ਬੁੱਝ ਕੇ ਹੇਠਲੇ-ਪੱਧਰ ਦੇ `core` ਮੋਡੀਊਲਾਂ ਨੂੰ ਕਾਲ ਕਰਨ ਦੀ ਬਜਾਏ ਜਨਤਕ Python API ਨੂੰ ਰੈਪ ਕਰਦਾ ਹੈ। ਇਸ ਹੱਦ ਨੂੰ ਕਾਇਮ ਰੱਖੋ ਤਾਂ ਜੋ MCP ਕਲਾਇੰਟਾਂ, Python ਕਾਲਰਾਂ ਅਤੇ CLI ਦਾ ਵਰਤਾਰਾ ਇੱਕੋ ਜਿਹਾ ਰਹੇ।

MCP ਟੂਲ ਜੋੜਦੇ ਜਾਂ ਬਦਲਦੇ ਸਮੇਂ, ਇਹ ਅੱਪਡੇਟ ਕਰੋ:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` ਜੇ ਜਨਤਕ API ਦੀ ਸਤ੍ਹਾ ਬਦਲਦੀ ਹੈ

ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਅਨੁਵਾਦ ਟੂਲ MCP ਰਾਹੀਂ ਮਾਡਲ ਵੱਲੋਂ ਕਾਲ ਕੀਤੇ ਜਾ ਸਕਦੇ ਹਨ ਅਤੇ ਕਈ ਫ਼ਾਈਲਾਂ ਲਿਖ ਸਕਦੇ ਹਨ। `dry_run=True` ਨੂੰ ਡਿਫ਼ਾਲਟ ਵਜੋਂ ਰੱਖੋ ਅਤੇ `confirm_write=True` ਗੈਰ-ਡਰਾਈ-ਰਨ ਪ੍ਰੋਜੈਕਟ ਅਨੁਵਾਦ ਤੋਂ ਪਹਿਲਾਂ ਲਾਜ਼ਮੀ ਕਰੋ।

## ਅਨੁਵਾਦ ਪ੍ਰਵਾਹ

ਪ੍ਰੋਜੈਕਟ ਅਨੁਵਾਦ ਦਾ ਉੱਚ-ਪੱਧਰੀ ਪ੍ਰਵਾਹ ਇਹ ਹੈ:

1. CLI ਆਰਗੂਮੈਂਟਾਂ ਜਾਂ API ਪੈਰਾਮੀਟਰਾਂ ਨੂੰ ਪਾਰਸ ਕਰੋ।
2. ਨਾਲ LLM ਸੰਰਚਨਾ ਦੀ ਜਾਂਚ ਕਰੋ `LLMConfig`.
3. ਜੇ ਚਿੱਤਰ ਅਨੁਵਾਦ ਚੁਣਿਆ ਗਿਆ ਹੈ ਤਾਂ ਸੰਰਚਿਤ ਚਿੱਤਰ ਪ੍ਰਦਾਤਾ ਦੀ ਜਾਂਚ ਕਰੋ।
4. ਭਾਸ਼ਾ ਕੋਡਾਂ ਨੂੰ ਸਧਾਰਨ ਰੂਪ ਦਿਓ।
5. ਪੁਰਾਣੇ ਭਾਸ਼ਾ ਫੋਲਡਰ ਉਪਨਾਮਾਂ ਦਾ ਪਤਾ ਲਗਾਓ।
6. ਅਨੁਵਾਦ ਦੀ ਮਾਤਰਾ ਦਾ ਅੰਦਾਜ਼ਾ ਲਗਾਓ।
7. ਜਿੱਥੇ ਲਾਗੂ ਹੋਵੇ, README ਦੇ ਭਾਸ਼ਾ/ਕੋਰਸ ਭਾਗਾਂ ਨੂੰ ਅੱਪਡੇਟ ਕਰੋ।
8. ਪ੍ਰੋਜੈਕਟ ਅਨੁਵਾਦ ਦੀ ਜ਼ਿੰਮੇਵਾਰੀ `ProjectTranslator`.
9. `ProjectTranslator` ਫ਼ਾਈਲ ਪ੍ਰੋਸੈਸਿੰਗ ਦੀ ਜ਼ਿੰਮੇਵਾਰੀ ਸੌਂਪਦਾ ਹੈ `TranslationManager`.

`TranslationManager` ਖ਼ਾਸ ਫ਼ਾਈਲ-ਕਿਸਮ ਮਿਕਸਿਨਾਂ ਤੋਂ ਬਣਿਆ ਹੈ:

- `ProjectMarkdownTranslationMixin` Markdown ਫ਼ਾਈਲਾਂ ਪੜ੍ਹਨ, ਸਮੱਗਰੀ ਦਾ ਅਨੁਵਾਦ ਕਰਨ, ਪਾਥ ਮੁੜ ਲਿਖਣ, ਮੈਟਾਡੇਟਾ ਅਤੇ ਅਸਵੀਕਰਨ-ਸੂਚਨਾਵਾਂ ਸੰਭਾਲਣ ਅਤੇ ਲਿਖਣ ਦਾ ਕੰਮ ਕਰਦਾ ਹੈ।
- `ProjectNotebookTranslationMixin` ਨੋਟਬੁੱਕ ਫ਼ਾਈਲਾਂ ਪੜ੍ਹਨ, Markdown ਸੈੱਲਾਂ ਦਾ ਅਨੁਵਾਦ ਕਰਨ, ਪਾਥ ਮੁੜ ਲਿਖਣ, ਮੈਟਾਡੇਟਾ ਅਤੇ ਅਸਵੀਕਰਨ-ਸੂਚਨਾਵਾਂ ਸੰਭਾਲਣ ਅਤੇ ਲਿਖਣ ਦਾ ਕੰਮ ਕਰਦਾ ਹੈ।
- `ProjectImageTranslationMixin` ਚਿੱਤਰ ਲੱਭਣ, ਟੈਕਸਟ ਕੱਢਣ/ਅਨੁਵਾਦ ਕਰਨ, ਰੈਂਡਰ ਕੀਤੇ ਚਿੱਤਰ ਲਿਖਣ ਅਤੇ ਮੈਟਾਡੇਟਾ ਸੰਭਾਲਣ ਦਾ ਕੰਮ ਕਰਦਾ ਹੈ।

ਹੇਠਲੇ-ਪੱਧਰ ਦੇ ਸਮੱਗਰੀ API ਪ੍ਰੋਜੈਕਟ ਵਰਕਫ਼ਲੋ ਨੂੰ ਛੱਡ ਦਿੰਦੇ ਹਨ:

1. `translate_markdown_content` ਅਤੇ `translate_notebook_content` ਸਿਰਫ਼ ਮੈਮੋਰੀ ਵਿੱਚ ਮੌਜੂਦ ਸਮੱਗਰੀ ਦਾ ਅਨੁਵਾਦ ਕਰਦੇ ਹਨ।
2. `translate_image_content` ਇੱਕ ਚਿੱਤਰ ਵਿੱਚਲੇ ਟੈਕਸਟ ਦਾ ਅਨੁਵਾਦ ਕਰਦਾ ਹੈ ਅਤੇ ਰੈਂਡਰ ਕੀਤਾ ਚਿੱਤਰ ਆਬਜੈਕਟ ਵਾਪਸ ਕਰਦਾ ਹੈ।
3. `rewrite_markdown_paths` ਅਤੇ `rewrite_notebook_paths` ਸਪਸ਼ਟ ਪੋਸਟ-ਪ੍ਰੋਸੈਸਿੰਗ ਸਹਾਇਕ ਹਨ। ਇਹ ਕੋਈ ਅਨੁਵਾਦ ਜਾਂ ਪ੍ਰੋਜੈਕਟ ਵਿੱਚ ਲਿਖਣ ਦਾ ਕੰਮ ਨਹੀਂ ਕਰਦੇ।

## ਸਮੀਖਿਆ ਪ੍ਰਵਾਹ

ਨਿਰਧਾਰਿਤ ਸਮੀਖਿਆ ਪ੍ਰਵਾਹ ਇਹ ਹੈ:

1. CLI ਆਰਗੂਮੈਂਟਾਂ ਜਾਂ API ਪੈਰਾਮੀਟਰਾਂ ਨੂੰ ਪਾਰਸ ਕਰੋ।
2. ਮੰਗੇ ਗਏ ਭਾਸ਼ਾ ਕੋਡਾਂ ਨੂੰ ਸਧਾਰਨ ਰੂਪ ਦਿਓ।
3. ਇੱਕ ਜਾਂ ਵੱਧ ਸਮੀਖਿਆ ਟੀਚੇ ਬਣਾਓ, ਇਨ੍ਹਾਂ ਵਿੱਚੋਂ `root_dir`, `root_dirs`, ਜਾਂ `groups`.
4. ਚੋਣਵਾਂ ਤੌਰ 'ਤੇ ਸਰੋਤ ਫ਼ਾਈਲਾਂ ਨੂੰ ਇਸ ਨਾਲ ਸੀਮਿਤ ਕਰੋ `--changed-from`.
5. ਢਾਂਚੇ, ਅਨੁਵਾਦ ਦੀ ਤਾਜ਼ਗੀ, Markdown ਦੀ ਅਖੰਡਤਾ ਅਤੇ ਸਥਾਨਕ ਲਿੰਕ/ਅਤੇ ਚਿੱਤਰ ਪਾਥਾਂ ਲਈ ਨਿਰਧਾਰਿਤ ਜਾਂਚਾਂ ਚਲਾਓ।
6. ਸਾਦਾ ਟੈਕਸਟ ਜਾਂ GitHub-ਫਲੇਵਰਡ Markdown ਆਉਟਪੁੱਟ ਛਾਪੋ।
7. ਸਮੀਖਿਆ ਵਿੱਚ ਗਲਤੀਆਂ ਮਿਲਣ 'ਤੇ ਅਸਫਲਤਾ ਨਾਲ ਬਾਹਰ ਨਿਕਲੋ।

ਸਮੀਖਿਆ ਪ੍ਰਵਾਹ ਲਈ API ਕੁੰਜੀਆਂ ਦੀ ਲੋੜ ਨਹੀਂ ਹੁੰਦੀ ਅਤੇ ਇਹ ਸਥਾਨਕ ਜਾਂਚਾਂ ਜਾਂ ਚੋਣਵੀਂ ਉਪਭੋਗਤਾ CI ਲਈ ਉਪਲਬਧ ਰਹਿੰਦਾ ਹੈ। ਇਹ ਰਿਪੋਜ਼ਟਰੀ ਹਰ ਪੁੱਲ ਰਿਕਵੇਸਟ 'ਤੇ ਆਪਣੇ ਆਪ `co-op-review` ਨਹੀਂ ਚਲਾਉਂਦੀ।

## ਪਿੰਨ ਕੀਤੀਆਂ ਨਿਰਭਰਤਾਵਾਂ ਨੂੰ ਅੱਪਡੇਟ ਕਰਨਾ

ਵਿੱਚ ਨਿਰਭਰਤਾ ਬਦਲਣ ਤੋਂ ਬਾਅਦ `pyproject.toml`, ਚਲਾਓ `poetry lock` ਅਤੇ ਦੋਵੇਂ ਐਕਸਪੋਰਟ ਦੁਬਾਰਾ ਤਿਆਰ ਕਰੋ `poetry-plugin-export`. SHA-256 ਹੈਸ਼ ਕਾਇਮ ਰੱਖੋ।

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

ਨੂੰ ਕਾਇਮ ਰੱਖੋ `az-ai-healthcheck[vision]` ਅਤੇ `pyjwt[crypto]` ਵਿੱਚ `requirements.txt` ਜੇ ਐਕਸਪੋਰਟਰ ਵਾਧੂ ਨਾਮ ਛੱਡ ਦੇਵੇ। ਚਲਾਓ `python -m pytest tests/test_dependency_manifests.py` ਲੌਕ ਫ਼ਾਈਲ ਨਾਲ ਵਰਜਨਾਂ, ਹੈਸ਼ਾਂ ਅਤੇ ਵਾਧੂ ਚੀਜ਼ਾਂ ਦੀ ਜਾਂਚ ਕਰਨ ਲਈ।

ਬਿਲਡ, ਦਸਤਾਵੇਜ਼ਾਂ ਅਤੇ Poetry ਬੂਟਸਟਰੈਪ ਵਾਤਾਵਰਣਾਂ ਦੀਆਂ ਵੱਖਰੀਆਂ `requirements-*.in` ਫ਼ਾਈਲਾਂ ਹਨ। ਕਿਸੇ ਇੱਕ ਨੂੰ ਤਾਜ਼ਾ ਕਰਨ ਲਈ, ਇਸ ਨਾਲ ਸੰਬੰਧਿਤ `.txt` ਸਿਰਲੇਖ ਵਿੱਚ ਦਿੱਤੀ ਕਮਾਂਡ ਚਲਾਓ `--upgrade`. ਫ਼ਜ਼ ਜੌਬ Python 3.12 ਲਈ Linux x86-64 ਵੀਲ ਵਰਤਦੀ ਹੈ `requirements-fuzz.txt`.

## ਦਸਤਾਵੇਜ਼ੀਕਰਨ ਸਾਈਟ

ਦਸਤਾਵੇਜ਼ੀਕਰਨ ਸਾਈਟ ਦੀ ਸੰਰਚਨਾ ਇਨ੍ਹਾਂ ਰਾਹੀਂ ਕੀਤੀ ਜਾਂਦੀ ਹੈ:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

ਇਹ `docs/` ਡਾਇਰੈਕਟਰੀ ਦਸਤਾਵੇਜ਼ੀਕਰਨ ਦਾ ਅਧਿਕਾਰਤ ਸਰੋਤ ਹੈ। ਇਸ ਡਾਇਰੈਕਟਰੀ ਤੋਂ ਬਾਹਰ ਨਵੇਂ ਅੰਤਿਮ-ਉਪਭੋਗਤਾ ਮਾਰਗਦਰਸ਼ਕ ਨਾ ਜੋੜੋ, ਜਦ ਤੱਕ ਪ੍ਰੋਜੈਕਟ ਜਾਣ-ਬੁੱਝ ਕੇ ਦਸਤਾਵੇਜ਼ੀਕਰਨ ਦਾ ਕੋਈ ਹੋਰ ਪ੍ਰਕਾਸ਼ਿਤ ਮਾਧਿਅਮ ਸ਼ੁਰੂ ਨਾ ਕਰੇ।

ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਬਿਲਡ ਕਰੋ:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਪ੍ਰੀਵਿਊ ਕਰੋ:

```bash
python -m mkdocs serve
```

ਤਿਆਰ ਕੀਤੀ ਸਾਈਟ ਇੱਥੇ ਲਿਖੀ ਜਾਂਦੀ ਹੈ `site/`, ਜਿਸ ਨੂੰ git ਅਣਡਿੱਠਾ ਕਰਦਾ ਹੈ।

## GitHub Pages ਵਰਕਫ਼ਲੋ

`.github/workflows/docs.yml` ਪੁੱਲ ਰਿਕਵੇਸਟਾਂ 'ਤੇ ਸਾਈਟ ਬਿਲਡ ਕਰਦਾ ਹੈ ਅਤੇ ਪੁਸ਼ ਕਰਨ 'ਤੇ ਇਸਨੂੰ ਡਿਪਲੌਇ ਕਰਦਾ ਹੈ `main`.

ਵਰਕਫ਼ਲੋ ਇਹ ਸਥਾਪਤ ਕਰਦਾ ਹੈ:

```bash
pip install --require-hashes -r requirements-docs.txt
```

ਦਸਤਾਵੇਜ਼ੀਕਰਨ ਵਰਕਫ਼ਲੋ ਸਿਰਫ਼ ਦਸਤਾਵੇਜ਼ੀਕਰਨ ਟੂਲਚੇਨ ਸਥਾਪਤ ਕਰਦਾ ਹੈ। `mkdocs.yml` ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ `mkdocstrings` ਵੱਲ `src/` ਤਾਂ ਜੋ ਪੂਰਾ ਰਨਟਾਈਮ ਨਿਰਭਰਤਾ ਸਮੂਹ ਸਥਾਪਤ ਕੀਤੇ ਬਿਨਾਂ ਸਰੋਤ ਟ੍ਰੀ ਤੋਂ ਜਨਤਕ API ਪੰਨੇ ਰੈਂਡਰ ਕੀਤੇ ਜਾ ਸਕਣ। ਜੇ ਭਵਿੱਖ ਦੇ API ਦਸਤਾਵੇਜ਼ਾਂ ਨੂੰ ਬਿਲਡ ਦੌਰਾਨ ਵਿਕਲਪਿਕ ਰਨਟਾਈਮ ਪ੍ਰਦਾਤਿਆਂ ਨੂੰ ਇੰਪੋਰਟ ਕਰਨ ਦੀ ਲੋੜ ਹੋਵੇ, ਤਾਂ ਦੋਵੇਂ `.github/workflows/docs.yml` ਅਤੇ ਇਸ ਮਾਰਗਦਰਸ਼ਿਕਾ ਨੂੰ ਇਕੱਠੇ ਅੱਪਡੇਟ ਕਰੋ।

## ਦਸਤਾਵੇਜ਼ਾਂ ਲਈ ਗੁਣਵੱਤਾ ਮਾਪਦੰਡ

ਦਸਤਾਵੇਜ਼ੀਕਰਨ ਵਿੱਚ ਤਬਦੀਲੀਆਂ ਮਰਜ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ, ਚਲਾਓ:

```bash
python -m mkdocs build --strict
git diff --check
```

ਸਖ਼ਤ ਬਿਲਡ ਵਰਤੋ ਤਾਂ ਜੋ ਟੁੱਟੇ ਲਿੰਕ, ਅਵੈਧ ਨੈਵੀਗੇਸ਼ਨ ਐਂਟਰੀਆਂ ਅਤੇ API ਰੈਂਡਰਿੰਗ ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ ਦਾ ਜਲਦੀ ਪਤਾ ਲੱਗੇ।
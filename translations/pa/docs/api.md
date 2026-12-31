# Python API

ਸਥਿਰ ਜਨਤਕ Python API ਇੱਥੋਂ ਐਕਸਪੋਰਟ ਹੁੰਦੀ ਹੈ `co_op_translator.api`। ਜ਼ਿਆਦਾਤਰ ਇੰਟੀਗ੍ਰੇਸ਼ਨ ਇਹਨਾਂ ਵਿੱਚੋਂ ਇੱਕ ਵਰਕਫਲੋ ਵਰਤਦੀਆਂ ਹਨ:

| ਸਥਿਤੀ | ਇਸਨੂੰ ਕਦੋਂ ਵਰਤਣਾ ਹੈ | ਮੁੱਖ API |
| --- | --- | --- |
| ਵਿਅਕਤੀਗਤ ਫਾਈਲਾਂ ਜਾਂ ਦਸਤਾਵੇਜ਼ਾਂ ਦਾ ਅਨੁਵਾਦ ਕਰੋ | ਤੁਹਾਡੀ ਐਪਲੀਕੇਸ਼ਨ ਸਰੋਤ ਸਮੱਗਰੀ ਪੜ੍ਹਦੀ ਹੈ, ਅਨੁਵਾਦ ਲਈ Co-op Translator ਨੂੰ ਕਾਲ ਕਰਦੀ ਹੈ ਅਤੇ ਨਤੀਜਾ ਕਿੱਥੇ ਸੰਭਾਲਣਾ ਹੈ, ਇਹ ਤੈਅ ਕਰਦੀ ਹੈ। | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| ਹੋਸਟ-ਏਜੰਟ ਅਨੁਵਾਦ ਲਈ ਸਮੱਗਰੀ ਤਿਆਰ ਕਰੋ | ਤੁਹਾਡਾ MCP ਹੋਸਟ ਜਾਂ ਐਪਲੀਕੇਸ਼ਨ ਮਾਡਲ ਹਿੱਸਿਆਂ ਦਾ ਅਨੁਵਾਦ ਕਰੇਗਾ, ਜਦਕਿ Co-op Translator ਹਿੱਸੇ ਬਣਾਉਣ ਅਤੇ ਮੁੜ ਜੋੜਨ ਦਾ ਕੰਮ ਕਰੇਗਾ। | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| ਪੂਰੀ ਰਿਪੋਜ਼ਟਰੀ ਦਾ ਅਨੁਵਾਦ ਕਰੋ | ਤੁਸੀਂ ਚਾਹੁੰਦੇ ਹੋ ਕਿ Python API CLI ਵਾਂਗ ਕੰਮ ਕਰੇ ਅਤੇ ਖੋਜ, ਆਉਟਪੁੱਟ ਪਾਥ, ਮੈਟਾਡਾਟਾ, ਸਫਾਈ ਅਤੇ ਲਿਖਣ ਦਾ ਕੰਮ ਸੰਭਾਲੇ। | `run_translation` |

ਇਹਨਾਂ ਦੇ ਅਧੀਨ ਜ਼ਿਆਦਾਤਰ ਹੇਠਲੇ ਪੱਧਰ ਦੇ ਮੋਡੀਊਲ `core`, `config`, `review`, ਅਤੇ `utils` ਅਮਲ ਦੇ ਵੇਰਵੇ ਹਨ ਜੋ ਇਹਨਾਂ API ਐਂਟਰੀ ਪੁਆਇੰਟਾਂ ਦੁਆਰਾ ਵਰਤੇ ਜਾਂਦੇ ਹਨ।

MCP ਕਲਾਇੰਟ ਉਸੇ ਜਨਤਕ API ਨੂੰ ਇਸ ਰਾਹੀਂ ਵਰਤਦੇ ਹਨ: [MCP ਸਰਵਰ](mcp.md)। Python ਨੂੰ ਸਿੱਧੀ ਕਾਲ ਕਰਨ ਵੇਲੇ ਇਹ ਪੰਨਾ ਵਰਤੋ ਅਤੇ Co-op Translator ਨੂੰ ਏਜੰਟ ਜਾਂ ਐਡੀਟਰ ਲਈ ਉਪਲਬਧ ਕਰਾਉਣ ਵੇਲੇ MCP ਗਾਈਡ ਵਰਤੋ। ਜੇ ਤੁਸੀਂ CLI, Python API ਅਤੇ MCP ਵਿੱਚੋਂ ਚੋਣ ਕਰ ਰਹੇ ਹੋ, ਤਾਂ ਇੱਥੋਂ ਸ਼ੁਰੂ ਕਰੋ: [ਆਪਣਾ ਵਰਕਫਲੋ ਚੁਣੋ](workflows.md).

## ਪਹਿਲੀ ਵਾਰ API ਵਰਤਣ ਦਾ ਪ੍ਰਵਾਹ

ਜੇ ਤੁਸੀਂ Python ਕੋਡ ਤੋਂ Co-op Translator ਨੂੰ ਕਾਲ ਕਰ ਰਹੇ ਹੋ, ਤਾਂ ਇੱਥੋਂ ਸ਼ੁਰੂ ਕਰੋ:

1. ਇੱਥੇ ਦਿੱਤੇ ਵੇਰਵੇ ਅਨੁਸਾਰ ਇੱਕ LLM ਪ੍ਰਦਾਤਾ ਕੌਂਫਿਗਰ ਕਰੋ: [ਕੌਂਫਿਗਰੇਸ਼ਨ](configuration.md), ਜਦ ਤੱਕ ਤੁਸੀਂ ਸਿਰਫ਼ ਹੋਸਟ-ਏਜੰਟ ਅਨੁਵਾਦ ਲਈ Markdown ਜਾਂ ਨੋਟਬੁੱਕ ਦੇ ਹਿੱਸੇ ਤਿਆਰ ਨਹੀਂ ਕਰ ਰਹੇ।
2. ਤੈਅ ਕਰੋ ਕਿ ਫਾਈਲ I/O ਤੁਹਾਡੀ ਐਪਲੀਕੇਸ਼ਨ ਦੇ ਜ਼ਿੰਮੇ ਹੈ ਜਾਂ ਨਹੀਂ।
3. ਜਦੋਂ ਤੁਹਾਡੀ ਐਪਲੀਕੇਸ਼ਨ ਵਿਅਕਤੀਗਤ ਫਾਈਲਾਂ ਪੜ੍ਹਦੀ ਅਤੇ ਲਿਖਦੀ ਹੈ, ਤਾਂ ਸਮੱਗਰੀ API ਵਰਤੋ।
4. ਵਰਤੋ `run_translation` ਜਦੋਂ Co-op Translator ਨੂੰ CLI ਵਾਂਗ ਰਿਪੋਜ਼ਟਰੀ ਦੀ ਪ੍ਰੋਸੈਸਿੰਗ ਕਰਨੀ ਹੋਵੇ।
5. ਵਰਤੋ `run_review` ਅਨੁਵਾਦ ਤੋਂ ਬਾਅਦ, ਜੇ ਤੁਹਾਨੂੰ ਆਟੋਮੇਸ਼ਨ ਵਿੱਚ ਨਿਰਧਾਰਤ ਜਾਂਚਾਂ ਦੀ ਲੋੜ ਹੈ।

| ਟੀਚਾ | ਸ਼ੁਰੂ ਕਰਨ ਲਈ API |
| --- | --- |
| ਇੱਕ Markdown ਸਤਰ ਜਾਂ ਫਾਈਲ ਦਾ ਅਨੁਵਾਦ ਕਰੋ | `translate_markdown_content` |
| ਇੱਕ ਨੋਟਬੁੱਕ ਪੇਲੋਡ ਦਾ ਅਨੁਵਾਦ ਕਰੋ | `translate_notebook_content` |
| ਇੱਕ ਤਸਵੀਰ ਦਾ ਅਨੁਵਾਦ ਕਰੋ | `translate_image_content` |
| ਹੋਸਟ ਏਜੰਟ ਨੂੰ Markdown ਜਾਂ ਨੋਟਬੁੱਕ ਦੇ ਹਿੱਸਿਆਂ ਦਾ ਅਨੁਵਾਦ ਕਰਨ ਦਿਓ | `start_markdown_agent_translation` ਜਾਂ `start_notebook_agent_translation` |
| ਆਉਟਪੁੱਟ ਪਾਥ ਚੁਣਨ ਤੋਂ ਬਾਅਦ ਅਨੁਵਾਦਿਤ ਲਿੰਕ ਮੁੜ ਲਿਖੋ | `rewrite_markdown_paths` ਜਾਂ `rewrite_notebook_paths` |
| ਪੂਰੀ ਰਿਪੋਜ਼ਟਰੀ ਦਾ ਅਨੁਵਾਦ ਕਰੋ | `run_translation` |
| ਅਨੁਵਾਦਿਤ ਆਉਟਪੁੱਟ ਦੀ ਸਮੀਖਿਆ ਕਰੋ | `run_review` |

## ਸਥਿਤੀ 1: ਵਿਅਕਤੀਗਤ ਫਾਈਲਾਂ ਜਾਂ ਦਸਤਾਵੇਜ਼ਾਂ ਦਾ ਅਨੁਵਾਦ

ਇਹ ਵਰਕਫਲੋ ਉਦੋਂ ਵਰਤੋ ਜਦੋਂ ਤੁਹਾਡੇ ਕੋਲ ਪਹਿਲਾਂ ਹੀ ਕੋਈ ਫਾਈਲ, ਐਡੀਟਰ ਬਫਰ, ਨੋਟਬੁੱਕ ਪੇਲੋਡ, MCP ਬੇਨਤੀ ਜਾਂ ਕਸਟਮ ਪਾਈਪਲਾਈਨ ਇਨਪੁੱਟ ਹੋਵੇ। ਫਾਈਲ I/O ਤੁਹਾਡੇ ਕੋਡ ਦੇ ਜ਼ਿੰਮੇ ਹੈ:

1. ਸਰੋਤ ਸਮੱਗਰੀ ਪੜ੍ਹੋ।
2. ਸਮੱਗਰੀ ਅਨੁਵਾਦ API ਨੂੰ ਕਾਲ ਕਰੋ।
3. ਜੇ ਅਨੁਵਾਦਿਤ ਸਮੱਗਰੀ ਕਿਸੇ ਪ੍ਰੋਜੈਕਟ ਦੇ ਅਨੁਵਾਦ ਫੋਲਡਰ ਵਿੱਚ ਲਿਖੀ ਜਾਵੇਗੀ, ਤਾਂ ਚਾਹੋ ਤਾਂ ਪਾਥ ਮੁੜ ਲਿਖਣ ਵਾਲੀ API ਨੂੰ ਕਾਲ ਕਰੋ।
4. ਆਪਣੀ ਐਪਲੀਕੇਸ਼ਨ ਤੋਂ ਨਤੀਜਾ ਸੰਭਾਲੋ ਜਾਂ ਵਾਪਸ ਕਰੋ।

ਸਮੱਗਰੀ ਅਨੁਵਾਦ API ਪ੍ਰੋਜੈਕਟ ਦੀ ਖੋਜ ਨਹੀਂ ਕਰਦੀਆਂ, ਮੈਟਾਡਾਟਾ ਨਹੀਂ ਲਿਖਦੀਆਂ, ਬੇਦਾਅਵੇ ਨਹੀਂ ਜੋੜਦੀਆਂ ਅਤੇ ਲਿੰਕ ਆਪਣੇ ਆਪ ਮੁੜ ਨਹੀਂ ਲਿਖਦੀਆਂ।

### Markdown ਫਾਈਲ

```python
import asyncio
from pathlib import Path

from co_op_translator.api import (
    rewrite_markdown_paths,
    translate_markdown_content,
)


async def main() -> None:
    source_path = Path("docs/guide.md")
    target_path = Path("translations/ko/docs/guide.md")

    translated = await translate_markdown_content(
        source_path.read_text(encoding="utf-8"),
        "ko",
        {"source_path": source_path},
    )

    rewritten = rewrite_markdown_paths(
        translated,
        source_path=source_path,
        target_path=target_path,
        policy={
            "language_code": "ko",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["markdown", "images"],
        },
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

ਜੇ ਅਨੁਵਾਦਿਤ Markdown ਕਿਸੇ Co-op Translator ਪ੍ਰੋਜੈਕਟ ਲੇਆਉਟ ਵਿੱਚ ਨਹੀਂ ਰਹੇਗੀ, ਤਾਂ ਇਹ ਛੱਡੋ: `rewrite_markdown_paths` ਅਤੇ ਅਨੁਵਾਦਿਤ ਸਤਰ ਸਿੱਧੀ ਸੰਭਾਲੋ।

### ਨੋਟਬੁੱਕ ਫਾਈਲ

```python
import asyncio
from pathlib import Path

from co_op_translator.api import (
    rewrite_notebook_paths,
    translate_notebook_content,
)


async def main() -> None:
    source_path = Path("docs/tutorial.ipynb")
    target_path = Path("translations/ja/docs/tutorial.ipynb")

    translated_json = await translate_notebook_content(
        source_path.read_text(encoding="utf-8"),
        "ja",
        {"source_path": source_path},
    )

    rewritten_json = rewrite_notebook_paths(
        translated_json,
        source_path=source_path,
        target_path=target_path,
        policy={
            "language_code": "ja",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["notebook", "images"],
        },
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten_json, encoding="utf-8")


asyncio.run(main())
```

`translate_notebook_content` Markdown ਸੈੱਲਾਂ ਦਾ ਅਨੁਵਾਦ ਕਰਦਾ ਹੈ ਅਤੇ ਗੈਰ-Markdown ਸੈੱਲਾਂ ਨੂੰ ਬਰਕਰਾਰ ਰੱਖਦਾ ਹੈ। ਪਾਥ ਮੁੜ ਲਿਖਣਾ ਸਿਰਫ਼ Markdown ਸੈੱਲਾਂ ਉੱਤੇ ਲਾਗੂ ਹੁੰਦਾ ਹੈ।

### ਤਸਵੀਰ ਫਾਈਲ

```python
from pathlib import Path

from co_op_translator.api import translate_image_content

source_path = Path("docs/images/hero.png")
target_path = Path("translated_images/fr/hero.png")

translated_image = translate_image_content(
    source_path,
    "fr",
    {
        "root_dir": ".",
        "fast_mode": False,
    },
)

target_path.parent.mkdir(parents=True, exist_ok=True)
translated_image.save(target_path)
```

`translate_image_content` ਸਰੋਤ ਤਸਵੀਰ ਪੜ੍ਹਦਾ ਹੈ ਅਤੇ ਇੱਕ ਰੈਂਡਰ ਕੀਤੀ ਹੋਈ `PIL.Image.Image`ਵਾਪਸ ਕਰਦਾ ਹੈ। ਇਹ ਅਨੁਵਾਦਿਤ ਤਸਵੀਰ ਦਾ ਮੈਟਾਡਾਟਾ ਨਹੀਂ ਲਿਖਦਾ।

## ਸਥਿਤੀ 2: ਪੂਰੀ ਰਿਪੋਜ਼ਟਰੀ ਦਾ ਅਨੁਵਾਦ

ਇਹ ਵਰਕਫਲੋ ਉਦੋਂ ਵਰਤੋ ਜਦੋਂ ਤੁਸੀਂ ਚਾਹੁੰਦੇ ਹੋ ਕਿ Python API ਇਸ ਵਾਂਗ ਕੰਮ ਕਰੇ: `translate` CLI। `run_translation` ਸਮਰਥਿਤ ਫਾਈਲਾਂ ਲੱਭਦਾ ਹੈ, ਚੁਣੀਆਂ ਸਮੱਗਰੀ ਕਿਸਮਾਂ ਦਾ ਅਨੁਵਾਦ ਕਰਦਾ ਹੈ, ਪਾਥ ਮੁੜ ਲਿਖਦਾ ਹੈ, ਆਉਟਪੁੱਟ ਫਾਈਲਾਂ ਲਿਖਦਾ ਹੈ, ਮੈਟਾਡਾਟਾ ਅੱਪਡੇਟ ਕਰਦਾ ਹੈ ਅਤੇ ਸਫਾਈ ਵਰਗੇ ਅਨੁਵਾਦ ਰੱਖ-ਰਖਾਅ ਦੇ ਕੰਮ ਕਰਦਾ ਹੈ।

`run_translation` ਪ੍ਰੋਜੈਕਟ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਲਈ ਤਰਜੀਹੀ ਐਂਟਰੀ ਪੁਆਇੰਟ ਹੈ। `translate_project` ਉਸੇ ਵਿਹਾਰ ਵਾਲੇ ਅਨੁਕੂਲਤਾ ਉਪਨਾਮ ਵਜੋਂ ਐਕਸਪੋਰਟ ਕੀਤਾ ਜਾਂਦਾ ਹੈ।

ਮੌਜੂਦਾ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ Markdown ਫਾਈਲਾਂ ਦਾ ਕੋਰੀਅਨ ਅਤੇ ਜਾਪਾਨੀ ਵਿੱਚ ਅਨੁਵਾਦ ਕਰੋ:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

ਕਿਸੇ ਖਾਸ ਪ੍ਰੋਜੈਕਟ ਰੂਟ ਤੋਂ ਸਿਰਫ਼ ਨੋਟਬੁੱਕਾਂ ਦਾ ਅਨੁਵਾਦ ਕਰੋ:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

ਫਾਈਲਾਂ ਲਿਖੇ ਬਿਨਾਂ ਅਨੁਵਾਦ ਦੀ ਮਾਤਰਾ ਦਾ ਪੂਰਵਦਰਸ਼ਨ ਕਰੋ:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

ਏਜੰਟ ਰਨ ਲਈ ਸਪਸ਼ਟ ਸਰੋਤ, ਆਉਟਪੁੱਟ, ਖੋਜ ਅਤੇ ਸੰਦਰਭ ਸੈਟਿੰਗਾਂ ਵਰਤੋ:

```python
run_translation(
    language_codes="ko ja",
    source="docs",
    output="docs/i18n",
    include=["guides/**/*.md"],
    exclude=["archive/**"],
    markdown=True,
    context_file="translation-context.md",
    dry_run=True,
    plan_json_path="artifacts/translation-plan.json",
)
```

`source` ਅਤੇ `output` ਇਹਨਾਂ ਲਈ ਉਪਨਾਮ ਹਨ: `root_dir` ਅਤੇ `translations_dir`.
ਸਾਂਝਾ ਪਾਥ ਰਿਜ਼ਾਲਵਰ ਸਰੋਤ ਦੇ ਅੰਦਰ ਨੇਸਟ ਕੀਤੀ ਆਉਟਪੁੱਟ ਡਾਇਰੈਕਟਰੀ ਨੂੰ
ਆਪਣੇ ਆਪ ਬਾਹਰ ਰੱਖਦਾ ਹੈ। ਸੰਦਰਭ ਸਤਰ ਜਾਂ UTF-8 ਸੰਦਰਭ ਫਾਈਲ ਲਾਜ਼ਮੀ
ਸੰਟੈਕਸ-ਸੰਭਾਲ ਨਿਯਮਾਂ ਤੋਂ ਬਾਅਦ ਅਤੇ ਸਰੋਤ ਸਮੱਗਰੀ ਤੋਂ ਪਹਿਲਾਂ ਪਾਈ ਜਾਂਦੀ ਹੈ।

ਹਰੇਕ ਅਨੁਵਾਦ ਪੜਾਅ ਵਿੱਚ ਟੈਕਸਟ ਫਾਈਲਾਂ ਦਾ ਇੱਕੋ ਸਮੇਂ ਅਨੁਵਾਦ ਕਰੋ:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` ਇੱਕ ਧਨਾਤਮਕ ਪੂਰਨ ਅੰਕ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ ਅਤੇ ਇਸਦਾ ਡਿਫੌਲਟ ਹੈ `1`। ਇਹ ਸਰਗਰਮ
ਫਾਈਲ/ਭਾਸ਼ਾ ਜੌਬਾਂ ਨੂੰ ਸੀਮਤ ਕਰਦਾ ਹੈ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਪੁਰਾਣੇ ਅਨੁਵਾਦ ਅਤੇ ਸਿਰਫ਼ README ਵਾਲੀਆਂ ਭਾਸ਼ਾਵਾਂ ਸ਼ਾਮਲ ਹਨ।
ਤਸਵੀਰਾਂ ਦੀ ਮੌਜੂਦਾ ਸਮਕਾਲੀ ਪ੍ਰੋਸੈਸਿੰਗ ਬਰਕਰਾਰ ਰਹਿੰਦੀ ਹੈ ਅਤੇ ਰੂਟ ਤੇ ਗਰੁੱਪ ਅਜੇ ਵੀ
ਕ੍ਰਮਵਾਰ ਚੱਲਦੇ ਹਨ। ਆਪਣੇ ਪ੍ਰਦਾਤਾ ਦੇ ਕੋਟੇ ਅਨੁਸਾਰ ਸੀਮਾ ਚੁਣੋ; ਇਹ
ਪ੍ਰਤੀ ਮਿੰਟ ਬੇਨਤੀਆਂ ਦੀ ਦਰ ਸੀਮਤ ਕਰਨ ਵਾਲਾ ਸਾਧਨ ਨਹੀਂ ਹੈ। ਜਦੋਂ ਜੌਬਾਂ ਕ੍ਰਮ ਤੋਂ ਬਾਹਰ ਪੂਰੀਆਂ ਹੁੰਦੀਆਂ ਹਨ, ਨਤੀਜੇ ਆਪਣੇ ਇਨਪੁੱਟ
ਫਾਈਲ/ਭਾਸ਼ਾ ਜੋੜੇ ਨਾਲ ਜੁੜੇ ਰਹਿੰਦੇ ਹਨ।

ਕਿਸੇ ਇੰਟੀਗ੍ਰੇਸ਼ਨ ਲਈ ਢਾਂਚਾਬੱਧ ਪ੍ਰਗਤੀ ਇਵੈਂਟ ਦਰਜ ਕਰੋ:

```python
from co_op_translator.api import TranslationEvent, run_translation


def on_event(event: TranslationEvent) -> None:
    payload = event.to_dict()
    # Store payload in your job-event table or stream it to your UI.


run_translation(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    progress_callback=on_event,
)
```

ਇਵੈਂਟ ਇਹ ਵਰਜਨ ਵਾਲੀ ਸਕੀਮਾ ਵਰਤਦੇ ਹਨ: `co-op.translation.event.v1`। ਇੰਟੀਗ੍ਰੇਸ਼ਨਾਂ ਨੂੰ
ਸਥਿਰ ਫੀਲਡਾਂ ਉੱਤੇ ਨਿਰਭਰ ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ, ਜਿਵੇਂ `type` ਅਤੇ `stage_key`, ਨਾ ਕਿ ਮਨੁੱਖਾਂ ਲਈ ਦਿਖਾਏ ਜਾਣ ਵਾਲੇ
ਕੰਸੋਲ ਟੈਕਸਟ ਜਾਂ `stage_label`ਉੱਤੇ। ਹਰ ਇਵੈਂਟ ਵਿੱਚ ਸ਼ਾਮਲ ਹੁੰਦੇ ਹਨ `schema`, `type`,
`run_id`, ਅਤੇ `timestamp`; ਕਿਸਮ-ਵਿਸ਼ੇਸ਼ ਫੀਲਡਾਂ ਵਿੱਚ ਫਾਈਲ ਅਤੇ ਭਾਸ਼ਾ,
ਮੁੜ-ਕੋਸ਼ਿਸ਼ ਬਲਾਕ ਅਤੇ ਕੋਸ਼ਿਸ਼, ਪੜਾਅ ਦੀ ਪ੍ਰਗਤੀ, ਅਨੁਮਾਨ ਅਤੇ ਅੰਤਿਮ ਅਨੁਵਾਦਿਤ ਤੇ
ਅਸਫਲ ਗਿਣਤੀਆਂ ਸ਼ਾਮਲ ਹਨ। ਇਵੈਂਟਾਂ ਵਿੱਚ ਪ੍ਰਦਾਤਾ ਦੇ ਪ੍ਰਮਾਣ ਪੱਤਰ, ਪ੍ਰੌਮਪਟ ਜਾਂ
ਅਨੁਵਾਦਿਤ ਦਸਤਾਵੇਜ਼ਾਂ ਦੀ ਸਮੱਗਰੀ ਨਹੀਂ ਹੁੰਦੀ।

ਜਦੋਂ `plan_json_path` ਸੈੱਟ ਹੁੰਦਾ ਹੈ, ਤਾਂ ਯੋਜਨਾ ਇਹ ਵਰਤਦੀ ਹੈ:
`co-op.translation.plan.v1`। ਇਹ ਰਿਜ਼ਾਲਵ ਕੀਤੇ ਪਾਥ, ਸ਼ਾਮਲ ਅਤੇ ਬਾਹਰ ਰੱਖਣ ਵਾਲੇ
ਪੈਟਰਨ, ਭਾਸ਼ਾਵਾਂ, ਨਵੇਂ/ਪੁਰਾਣੇ/ਮੌਜੂਦਾ ਫਾਈਲ-ਭਾਸ਼ਾ ਜੋੜੇ, ਅਨੁਮਾਨ ਅਤੇ
ਕੀ ਪ੍ਰਦਾਤਾ ਤੱਕ ਪਹੁੰਚ ਦੀ ਲੋੜ ਹੈ, ਦਰਜ ਕਰਦੀ ਹੈ। ਮਲਟੀ-ਰੂਟ ਯੋਜਨਾ ਵਿੱਚ `plans`
ਹਰੇਕ ਰੂਟ ਦੇ ਰਿਕਾਰਡਾਂ ਦੀ ਐਰੇ ਹੁੰਦੀ ਹੈ।

ਇੱਕ ਕਾਲ ਵਿੱਚ ਕਈ ਸਮੱਗਰੀ ਰੂਟਾਂ ਦਾ ਅਨੁਵਾਦ ਕਰੋ:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

ਅਨੁਵਾਦਾਂ ਨੂੰ ਸਪਸ਼ਟ ਆਉਟਪੁੱਟ ਗਰੁੱਪਾਂ ਵਿੱਚ ਲਿਖੋ:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ja",
    markdown=True,
    groups=[
        ("./course-a", "./localized/course-a"),
        ("./course-b", "./localized/course-b"),
    ],
)
```

ਜਦੋਂ ਹਰ ਭਾਸ਼ਾ ਵਿੱਚ ਇੱਕ ਨੇਸਟ ਕੀਤੀ ਸਬਡਾਇਰੈਕਟਰੀ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ, ਤਾਂ ਪ੍ਰਤੀ-ਭਾਸ਼ਾ ਪਲੇਸਹੋਲਡਰ ਵਰਤੋ:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    groups=[
        ("./course", "./translations/<lang>/course"),
    ],
)
```

ਜੇ ਇਹਨਾਂ ਵਿੱਚੋਂ ਕੋਈ ਵੀ `markdown`, `notebook`, ਜਾਂ `images` ਸੈੱਟ ਨਹੀਂ ਹੈ, ਤਾਂ API ਸਾਰੀਆਂ ਸਮਰਥਿਤ ਕਿਸਮਾਂ ਦਾ ਅਨੁਵਾਦ ਕਰਦੀ ਹੈ: Markdown, ਨੋਟਬੁੱਕਾਂ ਅਤੇ ਤਸਵੀਰਾਂ।

<a id="configure-markdown-recovery-models"></a>

**Markdown ਰਿਕਵਰੀ ਮਾਡਲ ਕੌਂਫਿਗਰ ਕਰੋ**

Python ਅਨੁਵਾਦ ਰਨ ਲਈ ਪ੍ਰਾਇਮਰੀ ਅਤੇ ਰਿਕਵਰੀ ਮਾਡਲ ਚੁਣਨ ਵਾਸਤੇ
ਪਹਿਲੇ ਕੌਂਫਿਗਰ ਕੀਤੇ Azure OpenAI ਸਰੋਤ ਤੋਂ ਡਿਪਲੌਇਮੈਂਟ ਨਾਂ ਦਿਓ।

```python
from co_op_translator.api import MarkdownModelOptions, run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    markdown_models=MarkdownModelOptions(
        primary_deployment="markdown-primary",
        recovery_deployment="markdown-recovery",
        max_recovery_calls=20,
    ),
)
```

ਜਦੋਂ ਪ੍ਰਾਇਮਰੀ ਡਿਪਲੌਇਮੈਂਟ ਕਿਸੇ ਹਿੱਸੇ ਦੀਆਂ ਆਉਟਪੁੱਟ ਜਾਂਚਾਂ ਵਿੱਚ ਦੋ ਵਾਰ ਅਸਫਲ ਹੁੰਦੀ ਹੈ, ਤਾਂ Co-op
Translator ਉਸ ਹਿੱਸੇ ਲਈ ਰਿਕਵਰੀ ਡਿਪਲੌਇਮੈਂਟ ਇੱਕ ਵਾਰ ਵਰਤਦਾ ਹੈ। ਜੇ ਅਨੁਵਾਦਕ ਨੇ
ਹਿੱਸੇ ਦੀ ਸ਼ੁਰੂਆਤ ਦੀ ਤਸਦੀਕ ਕਰ ਲਈ ਹੈ, ਤਾਂ ਇਹ ਸਿਰਫ਼ ਗੁੰਮ ਹਿੱਸਾ ਭੇਜਦਾ ਹੈ। ਬਜਟ
ਇਸ ਰਨ ਦੀਆਂ ਸਾਰੀਆਂ ਫਾਈਲਾਂ ਅਤੇ ਗਰੁੱਪਾਂ ਉੱਤੇ ਲਾਗੂ ਹੁੰਦਾ ਹੈ। ਜਦੋਂ ਕਈ ਭਾਸ਼ਾਵਾਂ ਦੀ
ਬੇਨਤੀ ਕੀਤੀ ਜਾਂਦੀ ਹੈ, ਤਾਂ ਬਜਟ ਬਰਾਬਰ ਵੰਡਿਆ ਜਾਂਦਾ ਹੈ ਅਤੇ ਵਾਧੂ ਕਾਲਾਂ
ਬੇਨਤੀ ਦੇ ਕ੍ਰਮ ਵਿੱਚ ਦਿੱਤੀਆਂ ਜਾਂਦੀਆਂ ਹਨ। ਜੇ ਭਾਸ਼ਾਵਾਂ ਦੀ ਗਿਣਤੀ ਬਜਟ ਤੋਂ ਵੱਧ ਹੈ, ਤਾਂ ਹਰ ਭਾਸ਼ਾ
ਇੱਕ ਕਾਲ ਵਰਤ ਸਕਦੀ ਹੈ, ਜਦ ਤੱਕ ਰਨ ਵਿੱਚ ਬਜਟ ਬਾਕੀ ਹੈ।

ਜਦੋਂ ਲਿੰਕ ਜਾਂ ਕੋਡ ਦੀ ਸਥਿਤੀ ਦੀ ਤਸਦੀਕ ਅਸਫਲ ਹੁੰਦੀ ਹੈ, ਤਾਂ ਮੁੜ-ਕੋਸ਼ਿਸ਼ ਸੰਪਾਦਨਯੋਗ
ਟੈਕਸਟ ਦੇ ਹਿੱਸਿਆਂ ਦਾ ਅਨੁਵਾਦ ਕਰਦੀ ਹੈ, ਉਹਨਾਂ ਨੂੰ ਅਸਲ Markdown ਵਿੱਚ ਮੁੜ ਜੋੜਦੀ ਹੈ ਅਤੇ
ਨਤੀਜੇ ਦੀ ਤਸਦੀਕ ਕਰਦੀ ਹੈ। ਸਪਸ਼ਟ Markdown ਮਾਡਲ ਰੂਟਿੰਗ ਨਾਲ, ਤਸਦੀਕ ਹਰ ਲਾਈਨ ਉੱਤੇ
ਸੁਰੱਖਿਅਤ ਲਿੰਕ ਅਤੇ ਕੋਡ ਮਾਰਕਰਾਂ ਦਾ ਅਸਲ ਕ੍ਰਮ ਬਰਕਰਾਰ ਰੱਖਦੀ ਹੈ ਅਤੇ ਉਹਨਾਂ ਮਾਰਕਰਾਂ ਤੋਂ ਬਾਹਰ
ਜੋੜੇ ਨਵੇਂ Markdown ਕੋਡ ਨੂੰ ਰੱਦ ਕਰਦੀ ਹੈ।

### ਅਨੁਵਾਦ ਸਥਿਤੀ ਪ੍ਰਦਾਤਾ ਨਾਲ ਸਵੀਕਾਰ ਕੀਤੇ ਮਨੁੱਖੀ ਸੰਪਾਦਨ ਬਰਕਰਾਰ ਰੱਖੋ

ਡਿਫੌਲਟ ਰੂਪ ਵਿੱਚ, Co-op Translator ਫਾਈਲ ਪੱਧਰ ਤੋਂ ਮੁੜ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ। ਮੇਲ ਖਾਂਦੇ ਸਰੋਤ ਹੈਸ਼ਾਂ
ਵਾਲੀਆਂ ਪੂਰੀਆਂ ਹੋ ਚੁੱਕੀਆਂ ਫਾਈਲਾਂ ਛੱਡ ਦਿੱਤੀਆਂ ਜਾਂਦੀਆਂ ਹਨ ਅਤੇ ਅਸਫਲ ਫਾਈਲਾਂ ਦੀ ਅਗਲੇ
ਰਨ ਵਿੱਚ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਹੁੰਦੀ ਹੈ। ਜਦੋਂ Markdown ਸਰੋਤ ਪੁਰਾਣਾ ਹੋ ਜਾਂਦਾ ਹੈ, ਪੂਰੀ ਅਨੁਵਾਦਿਤ ਫਾਈਲ ਮੁੜ ਬਣਾਈ ਜਾਂਦੀ ਹੈ।
ਸੰਭਾਲੀ ਹੋਈ ਬਲਾਕ-ਪੱਧਰੀ ਮੁੜ-ਸ਼ੁਰੂ ਸਥਿਤੀ ਇਸ ਵੇਲੇ ਉਪਲਬਧ ਨਹੀਂ ਹੈ। ਹੋਸਟ ਕੀਤੀਆਂ
ਇੰਟੀਗ੍ਰੇਸ਼ਨਾਂ ਚਾਹੁਣ ਤਾਂ ਇੱਕ `TranslationStateProvider` ਦੇ ਸਕਦੀਆਂ ਹਨ ਤਾਂ ਜੋ ਮਨੁੱਖੀ
ਸੰਪਾਦਨ ਉਹਨਾਂ ਸਰੋਤ ਬਲਾਕਾਂ ਵਿੱਚ ਬਰਕਰਾਰ ਰਹਿਣ ਜੋ ਨਹੀਂ ਬਦਲੇ।

ਪ੍ਰਦਾਤਾ ਆਖਰੀ ਸਵੀਕਾਰ ਕੀਤਾ ਸਰੋਤ/ਟੀਚਾ ਜੋੜਾ ਦਿੰਦਾ ਹੈ ਅਤੇ ਹਰ ਨਵਾਂ
ਉਮੀਦਵਾਰ ਦਰਜ ਕਰਦਾ ਹੈ। ਸਵੀਕ੍ਰਿਤੀ ਇੰਟੀਗ੍ਰੇਸ਼ਨ ਦੀ ਜ਼ਿੰਮੇਵਾਰੀ ਰਹਿੰਦੀ ਹੈ—ਉਦਾਹਰਨ ਲਈ,
ਅਨੁਵਾਦ ਪੁੱਲ ਰਿਕਵੈਸਟ ਮਰਜ ਹੋਣ ਤੋਂ ਬਾਅਦ:

```python
from pathlib import Path

from co_op_translator.api import (
    TranslationBaseline,
    TranslationUpdate,
    run_translation,
)


class DatabaseTranslationState:
    def load_baseline(
        self,
        *,
        source_path: Path,
        translation_path: Path,
        language_code: str,
    ) -> TranslationBaseline | None:
        row = load_accepted_translation(
            source_path=source_path,
            translation_path=translation_path,
            language_code=language_code,
        )
        if row is None:
            return None
        return TranslationBaseline(
            source_text=row.source_text,
            target_text=row.target_text,
            revision=row.accepted_revision,
        )

    def record_candidate(
        self,
        *,
        source_path: Path,
        translation_path: Path,
        language_code: str,
        source_text: str,
        target_text: str,
        update: TranslationUpdate,
    ) -> None:
        save_translation_candidate(
            source_path=source_path,
            translation_path=translation_path,
            language_code=language_code,
            source_text=source_text,
            target_text=target_text,
            mode=update.mode,
            fallback_reason=update.fallback_reason,
        )


run_translation(
    language_codes="ko",
    root_dir="./course",
    markdown=True,
    translation_state_provider=DatabaseTranslationState(),
)
```

ਵੈਧ ਸਵੀਕਾਰ ਕੀਤੀ ਬੇਸਲਾਈਨ ਵਾਲੀਆਂ Markdown ਫਾਈਲਾਂ ਲਈ, Co-op Translator
ਸਿਖਰਲੇ ਪੱਧਰ ਦੇ Markdown ਬਲਾਕਾਂ ਨੂੰ ਮਿਲਾਉਂਦਾ ਹੈ। ਨਾ ਬਦਲੇ ਸਰੋਤ ਬਲਾਕ ਮੌਜੂਦਾ ਅਨੁਵਾਦਿਤ
ਬਲਾਕਾਂ ਨੂੰ ਮੁੜ ਵਰਤਦੇ ਹਨ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਲੋਕਾਂ ਦੇ ਸੰਪਾਦਨ ਵੀ ਸ਼ਾਮਲ ਹਨ; ਬਦਲੇ ਜਾਂ ਜੋੜੇ ਸਰੋਤ ਬਲਾਕ
ਅਨੁਵਾਦ ਲਈ ਭੇਜੇ ਜਾਂਦੇ ਹਨ; ਮਿਟਾਏ ਸਰੋਤ ਬਲਾਕ ਹਟਾ ਦਿੱਤੇ ਜਾਂਦੇ ਹਨ। ਜੇ ਮਿਲਾਣ ਅਸਪਸ਼ਟ ਹੈ,
ਟੀਚੇ ਦਾ ਢਾਂਚਾ ਬਦਲ ਗਿਆ ਹੈ, ਬਲਾਕ ਅਨੁਵਾਦ ਅਵੈਧ ਹੈ ਜਾਂ ਕੋਈ ਬੇਸਲਾਈਨ
ਉਪਲਬਧ ਨਹੀਂ ਹੈ, ਤਾਂ Co-op Translator ਸੁਰੱਖਿਅਤ ਢੰਗ ਨਾਲ ਮੌਜੂਦਾ ਪੂਰੀ-ਫਾਈਲ
ਅਨੁਵਾਦ ਪ੍ਰਕਿਰਿਆ ਉੱਤੇ ਵਾਪਸ ਜਾਂਦਾ ਹੈ।

ਇਹ API ਦਸਤਾਵੇਜ਼ ਅਨੁਵਾਦ ਦੀ ਸਥਿਤੀ ਸੰਭਾਲਦੀ ਹੈ, ਨਾ ਕਿ ਦਸਤਾਵੇਜ਼ਾਂ ਵਿਚਕਾਰ ਵਾਕਾਂਸ਼ ਜਾਂ
ਖੰਡ ਦੀ ਅਨੁਵਾਦ ਮੈਮੋਰੀ। ਇਹ ਇਸ ਵੇਲੇ Markdown ਪ੍ਰੋਜੈਕਟ
ਅਨੁਵਾਦ ਉੱਤੇ ਲਾਗੂ ਹੁੰਦੀ ਹੈ। ਨੋਟਬੁੱਕ ਅਤੇ ਤਸਵੀਰ ਦਾ ਵਿਹਾਰ ਨਹੀਂ ਬਦਲਦਾ। ਇਹ ਦੇਣ ਨਾਲ `update=True`
ਅਜੇ ਵੀ ਪੂਰੀ ਮੁੜ-ਰਚਨਾ ਦੀ ਬੇਨਤੀ ਹੁੰਦੀ ਹੈ।

ਜੇ ਇੱਕ ਜਾਂ ਵੱਧ ਫਾਈਲਾਂ ਦਾ ਅਨੁਵਾਦ ਨਹੀਂ ਹੋ ਸਕਦਾ, ਤਾਂ `run_translation` ਇਹ ਐਕਸੈਪਸ਼ਨ ਉਠਾਉਂਦਾ ਹੈ:
`PartialTranslationError` ਪ੍ਰੋਜੈਕਟ ਵਰਕਫਲੋ ਪੂਰਾ ਹੋਣ ਤੋਂ ਬਾਅਦ,
ਗੁੰਮ ਆਉਟਪੁੱਟ ਦੇ ਬਾਵਜੂਦ ਰਨ ਨੂੰ ਸਫਲ ਦੱਸਣ ਦੀ ਬਜਾਏ। ਇਸ ਦੀਆਂ `translated`, `failed`,
ਅਤੇ `errors` ਫੀਲਡਾਂ ਅੰਸ਼ਕ ਨਤੀਜੇ ਦਾ ਵਰਣਨ ਕਰਦੀਆਂ ਹਨ। ਇੰਟੀਗ੍ਰੇਸ਼ਨਾਂ ਨੂੰ ਅਸਫਲ ਫਾਈਲਾਂ ਲਈ
ਪਿਛਲੀ ਸਵੀਕਾਰ ਕੀਤੀ ਅਨੁਵਾਦ ਸਥਿਤੀ ਬਰਕਰਾਰ ਰੱਖਣੀ ਚਾਹੀਦੀ ਹੈ।

## ਅਨੁਵਾਦਿਤ ਆਉਟਪੁੱਟ ਦੀ ਸਮੀਖਿਆ ਕਰੋ

`run_review` LLM ਜਾਂ Vision ਪ੍ਰਮਾਣ ਪੱਤਰਾਂ ਤੋਂ ਬਿਨਾਂ ਨਿਰਧਾਰਤ ਅਨੁਵਾਦ ਜਾਂਚਾਂ ਚਲਾਉਂਦਾ ਹੈ।

!!! note "ਬੀਟਾ"
    `run_review` ਇੱਕ ਬੀਟਾ ਨਿਰਧਾਰਤ ਸਮੀਖਿਆ API ਹੈ। ਇਹ ਮਾਡਲ ਪ੍ਰਦਾਤਾਵਾਂ ਨੂੰ ਕਾਲ ਨਹੀਂ ਕਰਦੀ ਜਾਂ ਫਾਈਲਾਂ ਨਹੀਂ ਲਿਖਦੀ, ਪਰ ਜਾਂਚਾਂ ਅਤੇ ਸਮੱਸਿਆ ਸਕੀਮਾਵਾਂ ਬਦਲ ਸਕਦੀਆਂ ਹਨ।

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

ਸਿਰਫ਼ README ਦੇ ਅਨੁਵਾਦ ਤੋਂ ਬਾਅਦ, ਸਮੀਖਿਆ ਲਈ ਉਹੀ ਦਾਇਰਾ ਵਰਤੋ:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` ਸਿਰਫ਼ `README.md` ਦੀ ਸਮੀਖਿਆ ਕਰਦਾ ਹੈ, ਹਰ ਕੌਂਫਿਗਰ ਕੀਤੇ ਸਰੋਤ ਰੂਟ ਦੇ ਅਧੀਨ,
ਜਿਸ ਵਿੱਚ ਕਸਟਮ `groups` ਅਤੇ ਆਉਟਪੁੱਟ ਡਾਇਰੈਕਟਰੀਆਂ ਸ਼ਾਮਲ ਹਨ। ਹੋਰ ਦਸਤਾਵੇਜ਼ ਅਤੇ ਨੇਸਟ ਕੀਤੀਆਂ
README ਫਾਈਲਾਂ ਬਾਹਰ ਰੱਖੀਆਂ ਜਾਂਦੀਆਂ ਹਨ। ਸਰੋਤ README ਗੁੰਮ ਹੋਣ ਉੱਤੇ ਇਹ ਉਠਦਾ ਹੈ: `ValueError`; ਅਸਫਲ
ਅਨੁਵਾਦ ਜਾਂਚਾਂ ਉੱਤੇ ਇਹ ਉਠਦਾ ਹੈ: `RuntimeError`.

ਸਿਰਫ਼ ਬੇਸ ਰੈਫ ਦੇ ਮੁਕਾਬਲੇ ਬਦਲੀਆਂ ਫਾਈਲਾਂ ਦੀ ਸਮੀਖਿਆ ਕਰੋ ਅਤੇ GitHub-ਸ਼ੈਲੀ ਦੀ ਆਉਟਪੁੱਟ ਛਾਪੋ:

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    changed_from="origin/main",
    output_format="github",
)
```

## ਕਾਪੀ-ਪੇਸਟ ਕਰਨ ਯੋਗ API ਉਦਾਹਰਨਾਂ

ਫਾਈਲਾਂ ਲਿਖੇ ਬਿਨਾਂ Markdown ਸਮੱਗਰੀ ਦਾ ਅਨੁਵਾਦ ਕਰੋ:

```python
import asyncio

from co_op_translator.api import translate_markdown_content


async def main() -> None:
    translated = await translate_markdown_content(
        "# Hello\n\nWelcome to the course.",
        "ko",
    )
    print(translated)


asyncio.run(main())
```

Markdown ਅਨੁਵਾਦ ਟੈਕਸਟ ਨੂੰ ਮਾਡਲ ਕੋਲ ਭੇਜਣ ਤੋਂ ਪਹਿਲਾਂ ਫੈਂਸਡ, ਇੰਡੈਂਟ ਕੀਤੇ ਅਤੇ ਇਨਲਾਈਨ ਕੋਡ, HTTP(S) URL,
GitHub ਫਰੈਗਮੈਂਟ ਡੈਸਟੀਨੇਸ਼ਨਾਂ, Markdown ਲਿੰਕ ਅਤੇ ਤਸਵੀਰ ਡੈਸਟੀਨੇਸ਼ਨਾਂ ਅਤੇ
`href`/`src` HTML ਐਟ੍ਰੀਬਿਊਟਾਂ ਨੂੰ ਸੁਰੱਖਿਅਤ ਕਰਦਾ ਹੈ। ਦਿਸਣ ਵਾਲੇ ਲਿੰਕ
ਲੇਬਲ, HTML ਟੈਕਸਟ ਅਤੇ ਆਲੇ-ਦੁਆਲੇ ਦੀ ਵਾਰਤਕ ਅਨੁਵਾਦਯੋਗ ਰਹਿੰਦੇ ਹਨ। ਐਨਵਾਇਰਨਮੈਂਟ
ਵੇਰੀਏਬਲ ਨਾਂ, ਸ਼ੈੱਲ ਕਮਾਂਡਾਂ, ਫਾਈਲ ਪਾਥ ਅਤੇ ਪ੍ਰੋਗਰਾਮਿੰਗ ਪਛਾਣਕਰਤਾ ਕੋਡ
ਸਪੈਨਾਂ ਵਿੱਚ ਰੱਖੋ, ਜਾਂ ਇਸ ਰਾਹੀਂ ਸਪਸ਼ਟ ਸੰਭਾਲ ਨਿਰਦੇਸ਼ ਦਿਓ: `context` ਜਾਂ
`context_file`.

Markdown ਲਿੰਕਾਂ ਦਾ ਅਨੁਵਾਦ ਕਰੋ ਅਤੇ ਉਹਨਾਂ ਨੂੰ ਮੁੜ ਲਿਖੋ:

```python
import asyncio

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


async def main() -> None:
    translated = await translate_markdown_content(
        "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
        "ko",
        {"source_path": "docs/guide.md"},
    )
    rewritten = rewrite_markdown_paths(
        translated,
        source_path="docs/guide.md",
        target_path="translations/ko/docs/guide.md",
        policy={
            "language_code": "ko",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["markdown", "images"],
        },
    )
    print(rewritten)


asyncio.run(main())
```

Python ਤੋਂ ਰਿਪੋਜ਼ਟਰੀ ਦਾ ਅਨੁਵਾਦ ਕਰੋ:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

ਕਈ ਰੂਟਾਂ ਦਾ ਅਨੁਵਾਦ ਕਰੋ:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=[
        "./docs",
        "./labs",
    ],
)
```

ਸ਼ਬਦਾਵਲੀ ਦੇ ਸ਼ਬਦ ਬਰਕਰਾਰ ਰੱਖੋ:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    markdown=True,
    glossaries=[
        "Co-op Translator",
        "Azure AI Foundry",
        "GitHub Actions",
    ],
)
```

## ਜਨਤਕ ਐਂਟਰੀ ਪੁਆਇੰਟ

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    finish_markdown_agent_translation,
    finish_notebook_agent_translation,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    start_markdown_agent_translation,
    start_notebook_agent_translation,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

::: co_op_translator.api.translate_markdown_content

::: co_op_translator.api.translate_notebook_content

::: co_op_translator.api.translate_image_content

::: co_op_translator.api.start_markdown_agent_translation

::: co_op_translator.api.finish_markdown_agent_translation

::: co_op_translator.api.start_notebook_agent_translation

::: co_op_translator.api.finish_notebook_agent_translation

::: co_op_translator.api.rewrite_markdown_paths

::: co_op_translator.api.rewrite_notebook_paths

::: co_op_translator.api.MarkdownTranslationOptions

::: co_op_translator.api.NotebookTranslationOptions

::: co_op_translator.api.ImageTranslationOptions

::: co_op_translator.api.TranslationBaseline

::: co_op_translator.api.TranslationStateProvider

::: co_op_translator.api.TranslationUpdate

::: co_op_translator.api.run_translation

::: co_op_translator.api.translate_project

::: co_op_translator.api.run_review

## ਸਮੱਗਰੀ ਅਨੁਵਾਦ API

ਸਮੱਗਰੀ ਅਨੁਵਾਦ API ਉਹਨਾਂ ਇੰਟੀਗ੍ਰੇਸ਼ਨਾਂ ਲਈ ਹਨ ਜਿਨ੍ਹਾਂ ਕੋਲ ਸਮੱਗਰੀ ਪਹਿਲਾਂ ਹੀ ਮੈਮੋਰੀ ਵਿੱਚ ਹੈ, ਜਿਵੇਂ ਐਡੀਟਰ ਐਕਸਟੈਂਸ਼ਨ, MCP ਟੂਲ, ਨੋਟਬੁੱਕ ਪ੍ਰੋਸੈਸਰ ਜਾਂ ਕਸਟਮ ਪਾਈਪਲਾਈਨ।

| ਫੰਕਸ਼ਨ | ਇਨਪੁੱਟ | ਆਉਟਪੁੱਟ | ਫਾਈਲ I/O | ਨੋਟਸ |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | ਨਹੀਂ | ਅਸਿੰਕ੍ਰੋਨਸ। ਸਿਰਫ਼ Markdown ਸਮੱਗਰੀ ਦਾ ਅਨੁਵਾਦ ਕਰਦਾ ਹੈ। ਇਹ ਲਿੰਕ ਮੁੜ ਨਹੀਂ ਲਿਖਦਾ, ਮੈਟਾਡਾਟਾ ਨਹੀਂ ਲਿਖਦਾ ਜਾਂ ਬੇਦਾਅਵੇ ਨਹੀਂ ਜੋੜਦਾ। |
| `translate_notebook_content` | ਨੋਟਬੁੱਕ JSON `str` ਜਾਂ `dict` | ਨੋਟਬੁੱਕ JSON `str` | ਨਹੀਂ | ਅਸਿੰਕ੍ਰੋਨਸ। Markdown ਸੈੱਲਾਂ ਦਾ ਅਨੁਵਾਦ ਕਰਦਾ ਹੈ ਅਤੇ ਗੈਰ-Markdown ਸੈੱਲਾਂ ਨੂੰ ਬਰਕਰਾਰ ਰੱਖਦਾ ਹੈ। ਇਹ ਲਿੰਕ ਮੁੜ ਨਹੀਂ ਲਿਖਦਾ, ਮੈਟਾਡਾਟਾ ਨਹੀਂ ਲਿਖਦਾ ਜਾਂ ਬੇਦਾਅਵੇ ਨਹੀਂ ਜੋੜਦਾ। |
| `translate_image_content` | ਚਿੱਤਰ ਦਾ ਮਾਰਗ | `PIL.Image.Image` | ਸਿਰਫ਼ ਸਰੋਤ ਚਿੱਤਰ ਪੜ੍ਹਦਾ ਹੈ | ਸਮਕਾਲੀ। ਚਿੱਤਰ ਵਿੱਚੋਂ ਲਿਖਤ ਕੱਢਦਾ ਅਤੇ ਅਨੁਵਾਦ ਕਰਦਾ ਹੈ, ਫਿਰ ਰੈਂਡਰ ਕੀਤਾ ਚਿੱਤਰ ਵਾਪਸ ਕਰਦਾ ਹੈ। ਇਹ ਅਨੁਵਾਦ ਕੀਤੇ ਚਿੱਤਰ ਦਾ ਮੈਟਾਡਾਟਾ ਸੁਰੱਖਿਅਤ ਨਹੀਂ ਕਰਦਾ। |

`translate_markdown_content` ਅਤੇ `translate_notebook_content` ਵਿਕਲਪਿਕ `source_path` ਆਪਣੇ ਵਿਕਲਪਾਂ ਰਾਹੀਂ ਸਵੀਕਾਰ ਕਰਦੇ ਹਨ। ਮਾਰਗ ਅਨੁਵਾਦਕ ਨੂੰ ਸੰਦਰਭ ਵਜੋਂ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ; ਅਨੁਵਾਦ ਤੋਂ ਬਾਅਦ ਪ੍ਰੋਜੈਕਟ-ਵਿਸ਼ੇਸ਼ ਮਾਰਗ ਬਦਲਾਅ ਕਰਨ ਦੀ ਜ਼ਿੰਮੇਵਾਰੀ ਕਾਲਰਾਂ ਦੀ ਰਹਿੰਦੀ ਹੈ।

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

ਇਹੀ ਵਿਕਲਪ ਡਿਕਸ਼ਨਰੀਆਂ ਵਜੋਂ ਵੀ ਦਿੱਤੇ ਜਾ ਸਕਦੇ ਹਨ:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## ਏਜੰਟ-ਸਹਾਇਤਾ ਵਾਲੀਆਂ ਅਨੁਵਾਦ API

ਏਜੰਟ-ਸਹਾਇਤਾ ਵਾਲੀਆਂ API, Co-op Translator ਤੋਂ ਸੰਰਚਿਤ LLM ਪ੍ਰਦਾਤਾ ਨੂੰ ਕਾਲ ਨਹੀਂ ਕਰਦੀਆਂ। ਇਹ ਮੇਜ਼ਬਾਨ ਏਜੰਟ ਵੱਲੋਂ ਅਨੁਵਾਦ ਲਈ Markdown ਜਾਂ ਨੋਟਬੁੱਕ ਦੇ ਹਿੱਸੇ ਤਿਆਰ ਕਰਦੀਆਂ ਹਨ, ਫਿਰ ਅਨੁਵਾਦ ਕੀਤੇ ਹਿੱਸਿਆਂ ਤੋਂ ਅੰਤਿਮ ਸਮੱਗਰੀ ਮੁੜ ਬਣਾਉਂਦੀਆਂ ਹਨ।

| ਫੰਕਸ਼ਨ | ਉਦੇਸ਼ |
| --- | --- |
| `start_markdown_agent_translation` | ਹਿੱਸਿਆਂ, ਪ੍ਰੌਂਪਟਾਂ ਅਤੇ ਮੁੜ-ਬਣਾਉਣ ਦੀ ਸਥਿਤੀ ਵਾਲਾ ਸਵੈ-ਸੰਪੂਰਨ Markdown ਕੰਮ ਵਾਪਸ ਕਰਦਾ ਹੈ। |
| `finish_markdown_agent_translation` | ਕੰਮ ਅਤੇ ਮੇਜ਼ਬਾਨ ਏਜੰਟ ਵੱਲੋਂ ਅਨੁਵਾਦ ਕੀਤੇ ਹਿੱਸਿਆਂ ਤੋਂ Markdown ਮੁੜ ਬਣਾਉਂਦਾ ਹੈ। |
| `start_notebook_agent_translation` | ਮੇਜ਼ਬਾਨ ਏਜੰਟ ਵੱਲੋਂ ਅਨੁਵਾਦ ਲਈ Markdown-ਸੈੱਲ ਹਿੱਸਿਆਂ ਵਾਲਾ ਨੋਟਬੁੱਕ ਕੰਮ ਵਾਪਸ ਕਰਦਾ ਹੈ। |
| `finish_notebook_agent_translation` | ਕੋਡ ਸੈੱਲਾਂ, ਆਉਟਪੁੱਟਾਂ ਅਤੇ ਮੈਟਾਡਾਟਾ ਨੂੰ ਸੁਰੱਖਿਅਤ ਰੱਖਦਿਆਂ ਨੋਟਬੁੱਕ JSON ਮੁੜ ਬਣਾਉਂਦਾ ਹੈ। |

ਇਹ ਵਰਕਫਲੋ ਮੁੱਖ ਤੌਰ 'ਤੇ MCP ਹੋਸਟਾਂ ਲਈ ਹੈ। ਜੇ ਤੁਹਾਨੂੰ Co-op Translator ਵੱਲੋਂ ਪ੍ਰਦਾਤਾ ਕਾਲਾਂ ਸੰਭਾਲਦੇ ਹੋਏ ਪ੍ਰੋਡਕਸ਼ਨ ਰਿਪੋਜ਼ਟਰੀ ਦਾ ਅਨੁਵਾਦ ਕਰਨਾ ਹੈ, ਤਾਂ ਵਰਤੋ `translate_markdown_content`, `translate_notebook_content`, ਜਾਂ `run_translation`.

## ਮਾਰਗ ਮੁੜ-ਲਿਖਣ ਵਾਲੀਆਂ API

ਮਾਰਗ ਮੁੜ-ਲਿਖਣ ਵਾਲੀਆਂ API ਕੋਈ ਅਨੁਵਾਦ ਨਹੀਂ ਕਰਦੀਆਂ। ਜਦੋਂ ਕਾਲਰਾਂ ਨੂੰ ਸਰੋਤ ਮਾਰਗ, ਅਨੁਵਾਦ ਕੀਤੇ ਟੀਚਾ ਮਾਰਗ ਅਤੇ ਪ੍ਰੋਜੈਕਟ ਲੇਆਉਟ ਦਾ ਪਤਾ ਹੋਵੇ, ਤਾਂ ਇਹ ਲਿੰਕਾਂ ਅਤੇ ਫਰੰਟਮੈਟਰ ਮਾਰਗਾਂ ਨੂੰ ਅੱਪਡੇਟ ਕਰਦੀਆਂ ਹਨ।

| ਫੰਕਸ਼ਨ | ਦਾਇਰਾ | ਨੋਟਸ |
| --- | --- | --- |
| `rewrite_markdown_paths` | Markdown ਬਾਡੀ ਅਤੇ ਫਰੰਟਮੈਟਰ | ਅਨੁਵਾਦ ਕੀਤੇ ਟੀਚੇ ਲਈ Markdown ਲਿੰਕਾਂ ਅਤੇ ਸਮਰਥਿਤ ਫਰੰਟਮੈਟਰ ਮਾਰਗ-ਖੇਤਰਾਂ ਨੂੰ ਮੁੜ ਲਿਖਦਾ ਹੈ। |
| `rewrite_notebook_paths` | ਨੋਟਬੁੱਕ JSON ਵਿੱਚ Markdown ਸੈੱਲ | ਹਰ Markdown ਸੈੱਲ 'ਤੇ Markdown ਮਾਰਗ ਮੁੜ-ਲਿਖਣ ਲਾਗੂ ਕਰਦਾ ਹੈ ਅਤੇ ਗੈਰ-Markdown ਸੈੱਲਾਂ ਨੂੰ ਜਿਉਂ ਦਾ ਤਿਉਂ ਰੱਖਦਾ ਹੈ। |

ਦਲੀਲ `policy` ਇਨ੍ਹਾਂ ਖੇਤਰਾਂ ਵਾਲੀ ਡਿਕਸ਼ਨਰੀ ਹੋ ਸਕਦੀ ਹੈ:

| ਖੇਤਰ | ਲਾਜ਼ਮੀ | ਉਦੇਸ਼ |
| --- | --- | --- |
| `language_code` | ਹਾਂ | ਟੀਚਾ ਭਾਸ਼ਾ ਕੋਡ, ਜਿਵੇਂ `"ko"` ਜਾਂ `"pt-BR"`. |
| `root_dir` | ਨਹੀਂ | ਸਰੋਤ ਪ੍ਰੋਜੈਕਟ ਦਾ ਰੂਟ। ਮੂਲ ਰੂਪ ਵਿੱਚ `"."`. |
| `translations_dir` | ਨਹੀਂ | ਲਿਖਤ ਅਨੁਵਾਦ ਦੀ ਆਉਟਪੁੱਟ ਡਾਇਰੈਕਟਰੀ। ਮੂਲ ਰੂਪ ਵਿੱਚ `translations` ਦੇ ਅੰਦਰ `root_dir`. |
| `translated_images_dir` | ਨਹੀਂ | ਅਨੁਵਾਦ ਕੀਤੇ ਚਿੱਤਰਾਂ ਦੀ ਆਉਟਪੁੱਟ ਡਾਇਰੈਕਟਰੀ। ਮੂਲ ਰੂਪ ਵਿੱਚ `translated_images` ਦੇ ਅੰਦਰ `root_dir`. |
| `translation_types` | ਨਹੀਂ | ਸਮਰਥਿਤ ਅਨੁਵਾਦ ਕਿਸਮਾਂ। ਮੂਲ ਰੂਪ ਵਿੱਚ Markdown, ਨੋਟਬੁੱਕਾਂ ਅਤੇ ਚਿੱਤਰ। |
| `lang_subdir` | ਨਹੀਂ | ਹਰੇਕ ਭਾਸ਼ਾ ਫੋਲਡਰ ਦੇ ਅੰਦਰ ਵਿਕਲਪਿਕ ਉਪ-ਡਾਇਰੈਕਟਰੀ। |

## ਪ੍ਰੋਜੈਕਟ ਅਨੁਵਾਦ ਪੈਰਾਮੀਟਰ

| ਪੈਰਾਮੀਟਰ | ਕਿਸਮ | ਮੂਲ ਮੁੱਲ | ਉਦੇਸ਼ |
| --- | --- | --- | --- |
| `language_codes` | `str` | ਲਾਜ਼ਮੀ | ਖਾਲੀ ਥਾਂ ਨਾਲ ਵੱਖ ਕੀਤੇ ਟੀਚਾ ਭਾਸ਼ਾ ਕੋਡ, ਜਿਵੇਂ `"ko ja fr"`, ਜਾਂ `"all"`। ਉਪਨਾਮ ਕੋਡਾਂ ਨੂੰ ਮਿਆਰੀ BCP 47 ਮੁੱਲਾਂ ਵਿੱਚ ਸਧਾਰਿਆ ਜਾਂਦਾ ਹੈ। |
| `root_dir` | `str` | `"."` | ਇੱਕ ਅਨੁਵਾਦ ਟੀਚੇ ਲਈ ਪ੍ਰੋਜੈਕਟ ਰੂਟ। ਜੇ `root_dirs` ਜਾਂ `groups` ਦਿੱਤੇ ਗਏ ਹੋਣ ਤਾਂ ਅਣਡਿੱਠਾ ਕੀਤਾ ਜਾਂਦਾ ਹੈ। |
| `source` | `str \| Path \| None` | `None` | ਇੱਕ ਅਨੁਵਾਦ ਟੀਚੇ ਲਈ `root_dir` ਦਾ ਉਪਨਾਮ। |
| `update` | `bool` | `False` | ਚੁਣੀਆਂ ਭਾਸ਼ਾਵਾਂ ਲਈ ਮੌਜੂਦਾ ਅਨੁਵਾਦ ਮਿਟਾ ਕੇ ਮੁੜ ਬਣਾਓ। |
| `images` | `bool` | `False` | ਚਿੱਤਰ ਅਨੁਵਾਦ ਸ਼ਾਮਲ ਕਰੋ, ਜਿਸ ਲਈ [ਸੰਰਚਿਤ ਪ੍ਰਦਾਤਾ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Markdown ਅਨੁਵਾਦ ਸ਼ਾਮਲ ਕਰੋ। |
| `notebook` | `bool` | `False` | Jupyter ਨੋਟਬੁੱਕ ਅਨੁਵਾਦ ਸ਼ਾਮਲ ਕਰੋ। |
| `debug` | `bool` | `False` | ਡੀਬੱਗ ਲੌਗਿੰਗ ਚਾਲੂ ਕਰੋ। |
| `save_logs` | `bool` | `False` | DEBUG-ਪੱਧਰ ਦੀਆਂ ਲੌਗ ਫਾਈਲਾਂ ਰੂਟ `logs/` ਡਾਇਰੈਕਟਰੀ ਦੇ ਅੰਦਰ ਸੁਰੱਖਿਅਤ ਕਰੋ। |
| `yes` | `bool` | `True` | ਪ੍ਰੋਗਰਾਮੈਟਿਕ ਅਤੇ CI ਵਰਤੋਂ ਲਈ ਪ੍ਰੌਂਪਟਾਂ ਦੀ ਆਪਣੇ-ਆਪ ਪੁਸ਼ਟੀ ਕਰੋ। |
| `add_disclaimer` | `bool` | `False` | ਅਨੁਵਾਦ ਕੀਤੇ Markdown ਅਤੇ ਨੋਟਬੁੱਕਾਂ ਵਿੱਚ ਮਸ਼ੀਨੀ ਅਨੁਵਾਦ ਬਾਰੇ ਬੇਦਾਅਵੇ ਸ਼ਾਮਲ ਕਰੋ। |
| `translations_dir` | `str \| None` | `None` | ਲਿਖਤ ਅਨੁਵਾਦ ਲਈ ਕਸਟਮ ਆਉਟਪੁੱਟ ਡਾਇਰੈਕਟਰੀ। ਸਾਪੇਖ ਮਾਰਗ ਹਰੇਕ ਰੂਟ ਦੇ ਮੁਕਾਬਲੇ ਹੱਲ ਕੀਤੇ ਜਾਂਦੇ ਹਨ। |
| `output` | `str \| Path \| None` | `None` | ਇਸ ਦਾ ਉਪਨਾਮ `translations_dir`. |
| `image_dir` | `str \| None` | `None` | ਅਨੁਵਾਦ ਕੀਤੇ ਚਿੱਤਰਾਂ ਲਈ ਕਸਟਮ ਆਉਟਪੁੱਟ ਡਾਇਰੈਕਟਰੀ। ਸਾਪੇਖ ਮਾਰਗ ਹਰੇਕ ਰੂਟ ਦੇ ਮੁਕਾਬਲੇ ਹੱਲ ਕੀਤੇ ਜਾਂਦੇ ਹਨ। |
| `root_dirs` | `Iterable[str] \| None` | `None` | ਇੱਕੋ ਆਉਟਪੁੱਟ ਸੈਟਿੰਗਾਂ ਸਾਂਝੀਆਂ ਕਰਨ ਵਾਲੇ ਕਈ ਰੂਟ। |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | ਸਪਸ਼ਟ `(root_dir, translations_dir)` ਜੋੜੇ। ਨੂੰ ਤਰਜੀਹ ਦਿੱਤੀ ਜਾਂਦੀ ਹੈ `root_dirs`. |
| `repo_url` | `str \| None` | `None` | README ਭਾਸ਼ਾ-ਸਾਰਣੀ ਸੰਬੰਧੀ ਹਦਾਇਤਾਂ ਰੈਂਡਰ ਕਰਦੇ ਸਮੇਂ ਵਰਤਿਆ ਜਾਣ ਵਾਲਾ ਰਿਪੋਜ਼ਟਰੀ URL। |
| `glossaries` | `Iterable[str] \| None` | `None` | ਅਨੁਵਾਦ ਦੌਰਾਨ ਜਿਉਂ ਦੇ ਤਿਉਂ ਰੱਖਣ ਲਈ ਸ਼ਬਦਾਵਲੀ ਦੇ ਸ਼ਬਦ। ਦੁਹਰਾਏ ਅਤੇ ਖਾਲੀ ਸ਼ਬਦਾਂ ਨੂੰ ਸਧਾਰਿਆ ਜਾਂਦਾ ਹੈ। |
| `dry_run` | `bool` | `False` | ਫਾਈਲਾਂ ਲਿਖੇ ਬਿਨਾਂ ਅਨੁਵਾਦ ਦੀ ਮਾਤਰਾ ਦਾ ਅੰਦਾਜ਼ਾ ਲਗਾਓ ਅਤੇ ਮਾਈਗ੍ਰੇਸ਼ਨ ਦੇ ਵਿਹਾਰ ਦੀ ਝਲਕ ਵੇਖੋ। |
| `concurrency` | `int` | `1` | ਹਰ ਪੜਾਅ ਵਿੱਚ ਇਕੱਠੇ ਚੱਲਣ ਵਾਲੀਆਂ ਲਿਖਤ ਫਾਈਲ/ਭਾਸ਼ਾ ਅਨੁਵਾਦਾਂ ਦੀ ਵੱਧ ਤੋਂ ਵੱਧ ਗਿਣਤੀ। ਇਹ ਧਨਾਤਮਕ ਪੂਰਨ ਅੰਕ ਹੋਣਾ ਲਾਜ਼ਮੀ ਹੈ; ਚਿੱਤਰਾਂ ਦੀ ਸਮਕਾਲੀ ਕਾਰਵਾਈ ਨਹੀਂ ਬਦਲਦੀ। |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Markdown ਹਿੱਸਿਆਂ ਦੀ ਮੁੜ-ਪ੍ਰਾਪਤੀ ਲਈ ਵਿਕਲਪਿਕ Azure ਡਿਪਲਾਇਮੈਂਟ ਨਾਮ ਅਤੇ ਪੂਰੇ ਰਨ ਦਾ ਬਜਟ। |
| `include` | `Iterable[str] \| None` | `None` | ਦਿੱਤੇ ਗਏ ਕਿਸੇ ਵੀ ਗਲੋਬ ਨਾਲ ਮੇਲ ਖਾਂਦੇ ਸਰੋਤ ਮਾਰਗ ਸ਼ਾਮਲ ਕਰੋ। |
| `exclude` | `Iterable[str] \| None` | `None` | ਦਿੱਤੇ ਗਏ ਕਿਸੇ ਵੀ ਗਲੋਬ ਨਾਲ ਮੇਲ ਖਾਂਦੇ ਸਰੋਤ ਮਾਰਗ ਬਾਹਰ ਰੱਖੋ। ਜਦੋਂ ਹੱਲ ਕੀਤਾ ਆਉਟਪੁੱਟ ਟ੍ਰੀ ਸਰੋਤ ਦੇ ਅੰਦਰ ਹੋਵੇ, ਤਾਂ ਇਸਨੂੰ ਹਮੇਸ਼ਾ ਬਾਹਰ ਰੱਖਿਆ ਜਾਂਦਾ ਹੈ। |
| `context` | `str \| None` | `None` | ਲਾਜ਼ਮੀ ਸੰਟੈਕਸ ਨਿਯਮਾਂ ਤੋਂ ਬਾਅਦ ਲਾਗੂ ਕੀਤੀ ਜਾਣ ਵਾਲੀ ਸ਼ਬਦਾਵਲੀ ਅਤੇ ਸ਼ੈਲੀ ਸੰਬੰਧੀ ਰਹਿਨੁਮਾਈ। |
| `context_file` | `str \| Path \| None` | `None` | ਅਨੁਵਾਦ ਸੰਦਰਭ ਵਾਲੀ UTF-8 ਫਾਈਲ। ਜੇ `context` ਵੀ ਨਿਰਧਾਰਤ ਹੋਵੇ, ਤਾਂ ਫਾਈਲ ਦੀ ਸਮੱਗਰੀ ਇਸ ਤੋਂ ਬਾਅਦ ਜੋੜੀ ਜਾਂਦੀ ਹੈ। |
| `progress_callback` | `Callable \| None` | `None` | ਪ੍ਰਾਪਤ ਕਰਦਾ ਹੈ `co-op.translation.event.v1` ਆਬਜੈਕਟ। |
| `json_events_path` | `str \| Path \| None` | `None` | ਤਰੱਕੀ ਦੇ ਇਵੈਂਟ NDJSON ਵਜੋਂ ਲਿਖਦਾ ਹੈ। ਡਰਾਈ ਰਨ ਦੌਰਾਨ ਬੰਦ ਰਹਿੰਦਾ ਹੈ। |
| `plan_json_path` | `str \| Path \| None` | `None` | ਇੱਕ `co-op.translation.plan.v1` ਯੋਜਨਾ ਲਿਖਦਾ ਹੈ, ਡਰਾਈ ਰਨ ਦੌਰਾਨ ਵੀ। |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | ਵਾਧੇਵਾਰ Markdown ਅੱਪਡੇਟਾਂ ਲਈ ਵਿਕਲਪਿਕ ਸਵੀਕਾਰ ਕੀਤੀ ਬੇਸਲਾਈਨ ਅਤੇ ਉਮੀਦਵਾਰ ਸਥਿਰਤਾ ਅਡੈਪਟਰ। ਇਸਨੂੰ ਛੱਡਣ ਨਾਲ ਮੌਜੂਦਾ ਪੂਰੀ-ਫਾਈਲ ਵਿਧੀ ਜਿਉਂ ਦੀ ਤਿਉਂ ਰਹਿੰਦੀ ਹੈ। |

## ਸਮੀਖਿਆ ਪੈਰਾਮੀਟਰ

`run_review` ਜਾਣ-ਬੁੱਝ ਕੇ ਸੰਭਵ ਹੱਦ ਤੱਕ `run_translation` ਦੇ ਦਸਤਖਤ ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਹੈ, ਤਾਂ ਜੋ ਆਟੋਮੇਸ਼ਨ ਘੱਟੋ-ਘੱਟ ਸ਼ਾਖਾਬੰਦੀ ਨਾਲ ਅਨੁਵਾਦ ਅਤੇ ਸਮੀਖਿਆ ਵਰਕਫਲੋਆਂ ਵਿਚਕਾਰ ਬਦਲ ਸਕੇ।

| ਪੈਰਾਮੀਟਰ | ਕਿਸਮ | ਮੂਲ ਮੁੱਲ | ਉਦੇਸ਼ |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | ਸਮੀਖਿਆ ਲਈ ਟੀਚਾ ਭਾਸ਼ਾ ਫੋਲਡਰ। ਖਾਲੀ ਥਾਂ ਨਾਲ ਵੱਖ ਕੀਤੀਆਂ ਸਤਰਾਂ ਅਤੇ ਦੁਹਰਾਏ ਜਾ ਸਕਣ ਵਾਲੇ ਸੰਗ੍ਰਹਿ ਸਵੀਕਾਰ ਕੀਤੇ ਜਾਂਦੇ ਹਨ। `"all"` ਸਮੀਖਿਆ ਹਰ ਲੱਭੀ ਗਈ ਅਨੁਵਾਦ ਭਾਸ਼ਾ ਦੀ ਕਰਦੀ ਹੈ। |
| `root_dir` | `str` | `"."` | ਇੱਕ ਸਮੀਖਿਆ ਟੀਚੇ ਲਈ ਪ੍ਰੋਜੈਕਟ ਰੂਟ। ਜੇ `root_dirs` ਜਾਂ `groups` ਦਿੱਤੇ ਗਏ ਹੋਣ ਤਾਂ ਅਣਡਿੱਠਾ ਕੀਤਾ ਜਾਂਦਾ ਹੈ। |
| `markdown` | `bool` | `False` | Markdown ਅਤੇ MDX ਸਰੋਤ ਫਾਈਲਾਂ ਸ਼ਾਮਲ ਕਰੋ। |
| `notebook` | `bool` | `False` | Jupyter ਨੋਟਬੁੱਕ ਸਰੋਤ ਫਾਈਲਾਂ ਸ਼ਾਮਲ ਕਰੋ। |
| `images` | `bool` | `False` | ਅਨੁਵਾਦ ਵਿਕਲਪਾਂ ਨਾਲ ਸਮਾਨਤਾ ਲਈ ਰਾਖਵਾਂ। ਚਿੱਤਰਾਂ ਦੇ ਲਿੰਕ ਸੰਦਰਭ Markdown ਵਿੱਚੋਂ ਜਾਂਚੇ ਜਾਂਦੇ ਹਨ। |
| `translations_dir` | `str \| None` | `None` | ਲਿਖਤ ਅਨੁਵਾਦ ਲਈ ਕਸਟਮ ਆਉਟਪੁੱਟ ਡਾਇਰੈਕਟਰੀ। ਸਾਪੇਖ ਮਾਰਗ ਹਰੇਕ ਰੂਟ ਦੇ ਮੁਕਾਬਲੇ ਹੱਲ ਕੀਤੇ ਜਾਂਦੇ ਹਨ। |
| `include` | `Iterable[str] \| None` | `None` | ਦਿੱਤੇ ਗਏ ਕਿਸੇ ਵੀ ਗਲੋਬ ਨਾਲ ਮੇਲ ਖਾਂਦੇ ਸਰੋਤ ਮਾਰਗ ਸ਼ਾਮਲ ਕਰੋ। |
| `exclude` | `Iterable[str] \| None` | `None` | ਦਿੱਤੇ ਗਏ ਕਿਸੇ ਵੀ ਗਲੋਬ ਨਾਲ ਮੇਲ ਖਾਂਦੇ ਸਰੋਤ ਮਾਰਗ ਬਾਹਰ ਰੱਖੋ। ਅੰਦਰਲੇ ਆਉਟਪੁੱਟ ਟ੍ਰੀ ਨੂੰ ਆਪਣੇ-ਆਪ ਬਾਹਰ ਰੱਖਿਆ ਜਾਂਦਾ ਹੈ। |
| `root_dirs` | `Iterable[str] \| None` | `None` | ਇੱਕੋ ਆਉਟਪੁੱਟ ਸੈਟਿੰਗਾਂ ਸਾਂਝੀਆਂ ਕਰਨ ਵਾਲੇ ਕਈ ਰੂਟ। |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | ਸਪਸ਼ਟ `(root_dir, translations_dir)` ਜੋੜੇ। ਨੂੰ ਤਰਜੀਹ ਦਿੱਤੀ ਜਾਂਦੀ ਹੈ `root_dirs`. |
| `changed_from` | `str \| None` | `None` | ਬਦਲੇ ਹੋਏ ਸਰੋਤ ਫਾਈਲਾਂ ਤੱਕ ਸਮੀਖਿਆ ਸੀਮਤ ਕਰਨ ਲਈ ਵਰਤਿਆ Git ਰੈਫ਼। |
| `readme_only` | `bool` | `False` | ਸਿਰਫ਼ ਸਮੀਖਿਆ ਕਰੋ `README.md` ਹਰੇਕ ਸਰੋਤ ਰੂਟ ਦੇ ਅੰਦਰ। ਸਰੋਤ README ਨਾ ਮਿਲਣ 'ਤੇ `ValueError`. |
| `output_format` | `str` | `"text"` | ਸਮੀਖਿਆ ਆਉਟਪੁੱਟ ਦਾ ਫਾਰਮੈਟ। ਸਮਰਥਿਤ ਮੁੱਲ ਹਨ `"text"`, `"github"`, ਅਤੇ `"json"`. |
| `fail_on_warnings` | `bool` | `False` | ਗਲਤੀਆਂ ਤੋਂ ਇਲਾਵਾ ਚੇਤਾਵਨੀਆਂ ਨੂੰ ਵੀ ਅਸਫਲਤਾ ਮੰਨੋ। |
| `debug` | `bool` | `False` | ਡੀਬੱਗ ਲੌਗਿੰਗ ਚਾਲੂ ਕਰੋ। |
| `save_logs` | `bool` | `False` | DEBUG-ਪੱਧਰ ਦੀਆਂ ਲੌਗ ਫਾਈਲਾਂ ਰੂਟ `logs/` ਡਾਇਰੈਕਟਰੀ ਦੇ ਅੰਦਰ ਸੁਰੱਖਿਅਤ ਕਰੋ। |

ਜੇ ਇਹਨਾਂ ਵਿੱਚੋਂ ਕੋਈ ਵੀ `markdown`, `notebook`, ਜਾਂ `images` ਨਿਰਧਾਰਤ ਨਾ ਹੋਵੇ, ਤਾਂ ਜਿੱਥੇ ਲਾਗੂ ਹੋਵੇ API Markdown, ਨੋਟਬੁੱਕਾਂ ਅਤੇ ਚਿੱਤਰ ਲਿੰਕ ਸੰਦਰਭਾਂ ਦੀ ਸਮੀਖਿਆ ਕਰਦੀ ਹੈ। ਸਮੀਖਿਆ ਕਿਸੇ LLM ਪ੍ਰਦਾਤਾ ਨੂੰ ਕਾਲ ਨਹੀਂ ਕਰਦੀ ਅਤੇ ਇਸ ਲਈ API ਕੁੰਜੀਆਂ ਦੀ ਲੋੜ ਨਹੀਂ ਹੁੰਦੀ।

JSON ਸਮੀਖਿਆ ਆਉਟਪੁੱਟ ਵਿੱਚ `co-op.translation.verification.v1`ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ। ਇਸ ਵਿੱਚ ਰਿਪੋਰਟ ਹੁੰਦੀ ਹੈ
ਹੱਲ ਕੀਤੀਆਂ ਸਰੋਤ ਫਾਈਲਾਂ ਅਤੇ ਭਾਸ਼ਾਵਾਂ, ਸਥਿਤੀ ਅਤੇ ਮੁੱਦਿਆਂ ਦੀ ਗਿਣਤੀ, ਅਤੇ ਇਹ ਦਰਸਾਉਣ ਵਾਲੇ ਬੂਲੀਅਨ ਕਿ
ਸਰੋਤ ਤਾਜ਼ਾ ਹੈ ਜਾਂ ਨਹੀਂ, Markdown ਦੀ ਬਣਤਰ, ਸਮੱਗਰੀ ਪੂਰੀ ਹੋਣ ਦੀ ਸੰਭਾਵਨਾ, ਸੁਰੱਖਿਅਤ
ਲਿਟਰਲ ਅਤੇ ਲਿੰਕ; ਇਸ ਤੋਂ ਬਾਅਦ ਢਾਂਚਾਬੱਧ ਮੁੱਦਾ ਰਿਕਾਰਡ ਹੁੰਦੇ ਹਨ। ਗੁੰਮ ਬਲਾਕ,
ਦੁਹਰਾਏ ਬਲਾਕ ਅਤੇ ਸ਼ੱਕੀ ਤੌਰ 'ਤੇ ਅਨੁਵਾਦ ਨਾ ਹੋਏ ਗੱਦ ਦੀ ਪਛਾਣ ਨਿਰਧਾਰਤ
ਹਿਊਰਿਸਟਿਕਾਂ ਨਾਲ ਹੁੰਦੀ ਹੈ। ਇਹ ਜਾਂਚਾਂ ਸੰਭਾਵਿਤ ਨੁਕਸਾਨ ਜਾਂ ਛੁੱਟ ਗਈ ਸਮੱਗਰੀ ਨੂੰ ਚਿੰਨ੍ਹਿਤ ਕਰਦੀਆਂ ਹਨ; ਇਹ
ਭਾਸ਼ਾਈ ਸ਼ੁੱਧਤਾ ਜਾਂ ਸ਼ੈਲੀ ਦੀ ਗੁਣਵੱਤਾ ਨਹੀਂ ਮਾਪਦੀਆਂ।

## ਸੰਰਚਨਾ ਦੀਆਂ ਲੋੜਾਂ

ਪ੍ਰਦਾਤਾ-ਅਧਾਰਿਤ ਅਨੁਵਾਦ API ਲਈ ਅਨੁਵਾਦ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਪ੍ਰਦਾਤਾ ਦੀ ਸੰਰਚਨਾ ਲਾਜ਼ਮੀ ਹੈ:

- Markdown ਅਤੇ ਨੋਟਬੁੱਕ ਦੇ ਅਨੁਵਾਦ ਲਈ LLM ਪ੍ਰਦਾਤਾ ਲੋੜੀਂਦਾ ਹੈ। Azure OpenAI, OpenAI ਜਾਂ Anthropic ਦੀ ਸੰਰਚਨਾ ਕਰੋ।
- ਚਿੱਤਰ ਅਨੁਵਾਦ [ਸੰਰਚਿਤ ਚਿੱਤਰ ਪ੍ਰਦਾਤਾ](configuration.md#azure-ai-vision).
- `run_translation` ਪ੍ਰੋਜੈਕਟ ਅਨੁਵਾਦ ਸ਼ੁਰੂ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ ਹਲਕੀਆਂ ਕਨੈਕਟੀਵਿਟੀ ਜਾਂਚਾਂ ਕਰਦਾ ਹੈ।
- ਏਜੰਟ-ਸਹਾਇਤਾ ਵਾਲੀਆਂ `start_*_agent_translation` ਅਤੇ `finish_*_agent_translation` API, Co-op Translator ਦੇ LLM ਪ੍ਰਦਾਤਾਵਾਂ ਨੂੰ ਕਾਲ ਨਹੀਂ ਕਰਦੀਆਂ। ਮੇਜ਼ਬਾਨ ਐਪਲੀਕੇਸ਼ਨ ਜਾਂ MCP ਏਜੰਟ ਤਿਆਰ ਕੀਤੇ ਹਿੱਸਿਆਂ ਦਾ ਅਨੁਵਾਦ ਕਰਦਾ ਹੈ।
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, ਅਤੇ `run_review` ਨਿਰਧਾਰਤ ਢੰਗ ਨਾਲ ਕੰਮ ਕਰਦੇ ਹਨ ਅਤੇ ਪ੍ਰਦਾਤਾ ਦੇ ਪ੍ਰਮਾਣ ਪੱਤਰਾਂ ਦੀ ਲੋੜ ਨਹੀਂ ਹੁੰਦੀ।

ਲੋੜੀਂਦੇ Azure OpenAI ਵੇਰੀਏਬਲ:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

ਲੋੜੀਂਦੇ OpenAI ਵੇਰੀਏਬਲ:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

ਲੋੜੀਂਦੇ Anthropic ਵੇਰੀਏਬਲ:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` ਅਤੇ `ANTHROPIC_MAX_TOKENS` ਵਿਕਲਪਿਕ ਹਨ। Co-op Translator 0.22.0 ਤੋਂ ਸ਼ੁਰੂ ਕਰਦਿਆਂ, Microsoft Agent Framework ਸਾਰੇ ਪ੍ਰਦਾਤਾਵਾਂ ਲਈ ਮੂਲ ਮਾਡਲ ਕਲਾਇੰਟ ਹੈ। Semantic Kernel ਨੂੰ ਹਾਲੇ ਵੀ ਅਸਥਾਈ ਤੌਰ 'ਤੇ `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`ਨਾਲ ਚੁਣਿਆ ਜਾ ਸਕਦਾ ਹੈ, ਪਰ ਅਜਿਹਾ ਕਰਨ ਨਾਲ ਪੁਰਾਣਾ ਹੋਣ ਦੀ ਚੇਤਾਵਨੀ ਆਉਂਦੀ ਹੈ; ਪੜਾਅਵਾਰ ਹਟਾਉਣ ਦੀ ਯੋਜਨਾ ਲਈ ਵੇਖੋ [ਸੰਰਚਨਾ](configuration.md#model-client-backend) ।

ਚਿੱਤਰਾਂ ਲਈ ਮੂਲ ਸੈਟਿੰਗ [Azure OpenAI 'ਤੇ GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)ਹੈ। ਇਸ ਦੀ ਥਾਂ ਵੱਖਰਾ OCR ਵਰਤਣ ਲਈ Document Intelligence Read ਨੂੰ ਹੇਠਾਂ ਦਿੱਤੇ ਅਨੁਸਾਰ ਸੰਰਚਿਤ ਕਰੋ।

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` ਨਿਰਧਾਰਿਤ ਹੈ ਅਤੇ ਇਸ ਲਈ LLM ਜਾਂ Azure AI Vision ਸੰਰਚਨਾ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ।

## ਵਿਹਾਰ ਸੰਬੰਧੀ ਨੋਟ

- ਸਮੱਗਰੀ ਅਨੁਵਾਦ API ਅਨੁਵਾਦ ਨੂੰ ਪ੍ਰੋਜੈਕਟ ਪਾਥ ਮੁੜ-ਲਿਖਣ ਤੋਂ ਵੱਖ ਰੱਖਦੀਆਂ ਹਨ। ਕਾਲ ਕਰੋ `rewrite_markdown_paths` ਜਾਂ `rewrite_notebook_paths` ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ, ਜਦੋਂ ਅਨੁਵਾਦਿਤ ਸਮੱਗਰੀ ਦੇ ਪ੍ਰੋਜੈਕਟ-ਸੰਬੰਧੀ ਲਿੰਕਾਂ ਨੂੰ ਕਿਸੇ ਟੀਚਾ ਸਥਾਨ ਲਈ ਢਾਲਣ ਦੀ ਲੋੜ ਹੋਵੇ।
- ਪ੍ਰੋਜੈਕਟ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ API ਸਮੱਗਰੀ ਅਨੁਵਾਦ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਪ੍ਰੋਜੈਕਟ ਵਿਹਾਰ ਜੋੜਦੀਆਂ ਹਨ, ਜਿਸ ਵਿੱਚ ਫਾਈਲਾਂ ਦੀ ਖੋਜ, ਲਿਖਣਾ, ਪਾਥ ਮੁੜ-ਲਿਖਣਾ, ਮੈਟਾਡੇਟਾ, ਸਫ਼ਾਈ ਅਤੇ ਵਿਕਲਪਿਕ ਬੇਦਾਅਵੇ ਸ਼ਾਮਲ ਹਨ।
- `run_translation` CLI ਵੱਲੋਂ ਵਰਤੇ ਜਾਂਦੇ ਉਸੇ Rich-ਆਧਾਰਿਤ ਰਿਪੋਰਟਰ ਰਾਹੀਂ ਤਰੱਕੀ ਅਤੇ ਅਨੁਮਾਨ ਦੇ ਸਾਰ ਦਿਖਾਉਂਦਾ ਹੈ। ਗੈਰ-ਇੰਟਰਐਕਟਿਵ ਆਉਟਪੁੱਟ ਸਧਾਰਨ ਟੈਕਸਟ 'ਤੇ ਆ ਜਾਂਦੀ ਹੈ।
- `dry_run=True` ਵਰਚੁਅਲ README ਅੱਪਡੇਟਾਂ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਅਨੁਮਾਨ ਗਿਣਦਾ ਹੈ, ਪਰ README ਜਾਂ ਅਨੁਵਾਦ ਫਾਈਲਾਂ ਨਹੀਂ ਲਿਖਦਾ।
- `groups` ਲੜੀਵਾਰ ਪ੍ਰਕਿਰਿਆ ਕੀਤੇ ਜਾਂਦੇ ਹਨ। ਕੰਮ ਸ਼ੁਰੂ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ ਇੱਕ ਕੁੱਲ ਅਨੁਮਾਨ ਛਾਪਿਆ ਜਾਂਦਾ ਹੈ।
- ਜਦੋਂ ਚਿੱਤਰ ਅਨੁਵਾਦ ਚੁਣਿਆ ਜਾਂਦਾ ਹੈ, ਤਾਂ Vision ਸੰਰਚਨਾ ਨਾ ਹੋਣ 'ਤੇ ਅਨੁਵਾਦ ਸ਼ੁਰੂ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ ਗਲਤੀ ਆਉਂਦੀ ਹੈ।
- ਮੌਜੂਦਾ ਉਪਨਾਮ-ਆਧਾਰਿਤ ਭਾਸ਼ਾ ਫੋਲਡਰਾਂ ਦੀ ਪਛਾਣ ਕੀਤੀ ਜਾਂਦੀ ਹੈ ਅਤੇ ਕਾਰਵਾਈ ਦੇ ਹਿੱਸੇ ਵਜੋਂ ਉਨ੍ਹਾਂ ਨੂੰ ਮਿਆਰੀ ਭਾਸ਼ਾ ਫੋਲਡਰ ਨਾਂਵਾਂ 'ਤੇ ਮਾਈਗ੍ਰੇਟ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ।
- `run_review` ਅਨੁਵਾਦਿਤ ਫਾਈਲਾਂ ਨਾ ਹੋਣ, ਅਨੁਵਾਦ ਮੈਟਾਡੇਟਾ ਗੁੰਮ ਜਾਂ ਪੁਰਾਣਾ ਹੋਣ, ਗ਼ਲਤ Markdown ਫਰੰਟਮੈਟਰ/ਕੋਡ ਫੈਂਸ, ਜਾਂ ਗ਼ਲਤ ਅਨੁਵਾਦਿਤ ਨੋਟਬੁੱਕ JSON ਹੋਣ 'ਤੇ ਅਸਫਲ ਹੁੰਦਾ ਹੈ।
- `run_review` ਮੂਲ ਰੂਪ ਵਿੱਚ ਗੁੰਮ ਸਥਾਨਕ Markdown ਅਤੇ ਚਿੱਤਰ ਲਿੰਕ ਟੀਚਿਆਂ ਬਾਰੇ ਚੇਤਾਵਨੀਆਂ ਦਿੰਦਾ ਹੈ।

## ਅੰਦਰੂਨੀ ਕਾਲ ਪਾਥ

API ਉਹੀ ਕੋਰ ਲਾਗੂਕਰਨ ਵਰਤਦੀ ਹੈ ਜੋ CLI ਵਰਤਦਾ ਹੈ:

ਅਨੁਵਾਦ:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, ਜਾਂ `translate_image_content` ਮੈਮੋਰੀ ਵਿੱਚ ਹੀ ਅਨੁਵਾਦ ਲਈ।
2. `co_op_translator.api.translation.rewrite_markdown_paths` ਜਾਂ `rewrite_notebook_paths` ਸਪਸ਼ਟ ਪਾਥ ਤੋਂ ਬਾਅਦ ਦੀ ਪ੍ਰਕਿਰਿਆ ਲਈ।
3. `co_op_translator.api.translation.run_translation` ਪੂਰੇ ਪ੍ਰੋਜੈਕਟ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਲਈ।
4. `co_op_translator.config.Config`, `LLMConfig`, ਅਤੇ `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Markdown, ਨੋਟਬੁੱਕਾਂ ਅਤੇ ਚਿੱਤਰਾਂ ਲਈ ਖ਼ਾਸ ਪ੍ਰੋਜੈਕਟ ਅਨੁਵਾਦ ਮਿਕਸਿਨ।
8. ਹੇਠਾਂ ਦਿੱਤੇ Markdown, ਨੋਟਬੁੱਕ, ਟੈਕਸਟ ਅਤੇ ਚਿੱਤਰ ਅਨੁਵਾਦਕ `co_op_translator.core`.

ਸਮੀਖਿਆ:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਨਿਰਧਾਰਿਤ ਜਾਂਚਾਂ `co_op_translator.review.checks`

ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਕਲਾਸਾਂ ਰੱਖ-ਰਖਾਅ ਕਰਨ ਵਾਲਿਆਂ ਲਈ ਲਾਭਦਾਇਕ ਹਨ, ਪਰ ਪੈਕੇਜ-ਪੱਧਰ ਦੇ ਸਥਿਰ API ਵਜੋਂ ਨਿਰਯਾਤ ਨਹੀਂ ਕੀਤੀਆਂ ਜਾਂਦੀਆਂ।

| ਕਲਾਸ | ਮੋਡੀਊਲ | ਜ਼ਿੰਮੇਵਾਰੀ |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | ਪ੍ਰੋਜੈਕਟ-ਪੱਧਰੀ ਅਨੁਵਾਦ, ਡਾਇਰੈਕਟਰੀ ਪ੍ਰਬੰਧਨ, ਹਰੇਕ ਭਾਸ਼ਾ ਲਈ ਮੈਟਾਡੇਟਾ ਸਧਾਰਨਕਰਨ, ਅਤੇ Markdown, ਨੋਟਬੁੱਕ ਤੇ ਚਿੱਤਰ ਅਨੁਵਾਦਕਾਂ ਨੂੰ ਕੰਮ ਸੌਂਪਣ ਦਾ ਤਾਲਮੇਲ ਕਰਦਾ ਹੈ। |
| `TranslationManager` | `co_op_translator.core.project.translation` | Markdown, ਨੋਟਬੁੱਕਾਂ, ਚਿੱਤਰਾਂ, ਪੁਰਾਣੇ ਅਨੁਵਾਦਾਂ ਦੀ ਪਛਾਣ ਅਤੇ ਅਨੁਵਾਦ ਮੈਟਾਡੇਟਾ ਅੱਪਡੇਟਾਂ ਲਈ ਅਸਿੰਕ੍ਰੋਨਸ ਫਾਈਲ ਪ੍ਰਕਿਰਿਆ ਦਾ ਕੰਮ ਕਰਦਾ ਹੈ। |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Markdown ਫਾਈਲਾਂ ਪੜ੍ਹਨ, ਸਮੱਗਰੀ ਅਨੁਵਾਦ, ਪਾਥ ਮੁੜ-ਲਿਖਣ, ਮੈਟਾਡੇਟਾ, ਬੇਦਾਅਵਿਆਂ ਅਤੇ ਲਿਖਣ ਦਾ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਕਰਦਾ ਹੈ। |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | ਨੋਟਬੁੱਕ ਫਾਈਲਾਂ ਪੜ੍ਹਨ, Markdown ਸੈੱਲਾਂ ਦੇ ਅਨੁਵਾਦ, ਪਾਥ ਮੁੜ-ਲਿਖਣ, ਮੈਟਾਡੇਟਾ, ਬੇਦਾਅਵਿਆਂ ਅਤੇ ਲਿਖਣ ਦਾ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਕਰਦਾ ਹੈ। |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | ਸਰੋਤ ਚਿੱਤਰਾਂ ਦੀ ਖੋਜ, ਚਿੱਤਰ ਅਨੁਵਾਦ, ਆਉਟਪੁੱਟ ਪਾਥਾਂ, ਮੈਟਾਡੇਟਾ ਅਤੇ ਲਿਖਣ ਦਾ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਕਰਦਾ ਹੈ। |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | ਅਨੁਵਾਦਿਤ Markdown ਜੋੜੇ ਲੱਭਦਾ ਹੈ, ਅਨੁਵਾਦ ਦੀ ਗੁਣਵੱਤਾ ਦਾ ਮੁਲਾਂਕਣ ਕਰਦਾ ਹੈ ਅਤੇ ਘੱਟ ਭਰੋਸੇ ਵਾਲੇ ਮੁਰੰਮਤ ਵਰਕਫਲੋ ਲਈ ਭਰੋਸੇ ਦਾ ਮੈਟਾਡੇਟਾ ਪੜ੍ਹਦਾ ਹੈ। |
| `ReviewRunner` | `co_op_translator.review.runner` | ਸਰੋਤ ਫਾਈਲਾਂ, ਟੀਚਾ ਭਾਸ਼ਾਵਾਂ ਅਤੇ ਸੰਰਚਿਤ ਅਨੁਵਾਦ ਰੂਟਾਂ ਵਿੱਚ ਨਿਰਧਾਰਿਤ ਸਮੀਖਿਆ ਜਾਂਚਾਂ ਦਾ ਤਾਲਮੇਲ ਕਰਦਾ ਹੈ। |
| `ReviewTarget` | `co_op_translator.review.targets` | ਇੱਕ ਸਰੋਤ ਰੂਟ ਅਤੇ ਉਸ ਰੂਟ ਲਈ ਸਮੀਖਿਆ ਕੀਤੀ ਜਾਣ ਵਾਲੀ ਅਨੁਵਾਦ ਆਉਟਪੁੱਟ ਡਾਇਰੈਕਟਰੀ ਦਾ ਵੇਰਵਾ ਦਿੰਦਾ ਹੈ। |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | ਪੁਰਾਣੇ ਉਪਨਾਮ ਵਾਲੇ ਭਾਸ਼ਾ ਫੋਲਡਰਾਂ ਦੀ ਪਛਾਣ ਕਰਦਾ ਹੈ ਅਤੇ ਮਿਆਰੀ BCP 47 ਫੋਲਡਰ ਮਾਈਗ੍ਰੇਸ਼ਨ ਯੋਜਨਾਵਾਂ ਤਿਆਰ ਕਰਦਾ ਹੈ। |
| `Config` | `co_op_translator.config.base_config` | ਲੋਡ ਕਰਦਾ ਹੈ `.env` ਫਾਈਲਾਂ ਅਤੇ ਜਾਂਚਦਾ ਹੈ ਕਿ ਲੋੜੀਂਦੇ LLM ਅਤੇ ਵਿਕਲਪਿਕ Vision ਪ੍ਰਦਾਤਾ ਸੰਰਚਿਤ ਹਨ ਜਾਂ ਨਹੀਂ। |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Azure OpenAI, OpenAI ਜਾਂ Anthropic ਦੀ ਆਪਣੇ ਆਪ ਪਛਾਣ ਕਰਦਾ ਹੈ, ਲੋੜੀਂਦੇ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲਾਂ ਦੀ ਪੁਸ਼ਟੀ ਕਰਦਾ ਹੈ ਅਤੇ ਪ੍ਰਦਾਤਾ ਕਨੈਕਟੀਵਿਟੀ ਜਾਂਚਾਂ ਚਲਾਉਂਦਾ ਹੈ। |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | ਚੁਣੇ ਹੋਏ ਚਿੱਤਰ ਪ੍ਰਦਾਤਾ ਦੀ ਪਛਾਣ ਕਰਦਾ ਹੈ ਅਤੇ ਚਿੱਤਰ ਅਨੁਵਾਦ ਲਈ ਕਨੈਕਟੀਵਿਟੀ ਜਾਂਚਾਂ ਚਲਾਉਂਦਾ ਹੈ। |
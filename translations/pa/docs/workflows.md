# ਆਪਣਾ ਵਰਕਫਲੋ ਚੁਣੋ

Co-op Translator ਤਿੰਨ ਤਰੀਕਿਆਂ ਨਾਲ ਵਰਤਿਆ ਜਾ ਸਕਦਾ ਹੈ: CLI, Python API, ਅਤੇ MCP ਸਰਵਰ। ਇਹਨਾਂ ਵਿੱਚ ਅਨੁਵਾਦ ਦੀਆਂ ਇੱਕੋ ਜਿਹੀਆਂ ਸਮਰੱਥਾਵਾਂ ਹਨ, ਪਰ ਹਰ ਇੱਕ ਵੱਖਰੇ ਵਰਕਫਲੋ ਲਈ ਢੁੱਕਵਾਂ ਹੈ।

ਇਹ ਪੰਨਾ ਉਸ ਵੇਲੇ ਵਰਤੋ ਜਦੋਂ ਤੁਸੀਂ ਫੈਸਲਾ ਕਰ ਰਹੇ ਹੋਵੋ ਕਿ ਕਿੱਥੋਂ ਸ਼ੁਰੂ ਕਰਨਾ ਹੈ।

**ਜੇ ਤੁਸੀਂ ਹੱਥੀਂ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਸੋਧ ਕਰਦੇ ਹੋ:** ਮੂਲ CLI ਅਤੇ Actions ਵਰਕਫਲੋ ਬਦਲੀਆਂ ਸਰੋਤ ਫ਼ਾਈਲਾਂ ਦਾ ਮੁੜ ਪੂਰਾ ਅਨੁਵਾਦ ਕਰਦੇ ਹਨ, ਇਸ ਲਈ ਉਹਨਾਂ ਫ਼ਾਈਲਾਂ ਵਿੱਚ ਤੁਹਾਡੇ ਸ਼ਬਦ ਬਦਲੇ ਜਾ ਸਕਦੇ ਹਨ। ਅੱਪਡੇਟ ਸਵੀਕਾਰ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ diff ਦੀ ਸਮੀਖਿਆ ਕਰੋ। ਸਵੀਕਾਰ ਕੀਤੀਆਂ ਸੋਧਾਂ ਨੂੰ Markdown ਦੇ ਬਲਾਕ-ਪੱਧਰ 'ਤੇ ਬਰਕਰਾਰ ਰੱਖਣ ਲਈ, ਵਿਕਲਪਿਕ [Python API ਅਨੁਵਾਦ ਸਥਿਤੀ ਪ੍ਰਦਾਤਾ](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## ਤੁਰੰਤ ਫੈਸਲਾ

| ਜੇ ਤੁਸੀਂ ਚਾਹੁੰਦੇ ਹੋ ਕਿ... | ਵਰਤੋ | ਇੱਥੋਂ ਸ਼ੁਰੂ ਕਰੋ |
| --- | --- | --- |
| ਟਰਮੀਨਲ ਤੋਂ ਕਿਸੇ ਰਿਪੋਜ਼ਟਰੀ ਦਾ ਅਨੁਵਾਦ ਜਾਂ ਸਮੀਖਿਆ ਕਰਨੀ | CLI | [CLI ਹਵਾਲਾ](cli.md) |
| Python ਸਕ੍ਰਿਪਟ, ਸੇਵਾ, ਨੋਟਬੁੱਕ, ਜਾਂ CI ਜੌਬ ਵਿੱਚ ਅਨੁਵਾਦ ਸ਼ਾਮਲ ਕਰਨਾ | Python API | [Python API](api.md) |
| ਕਿਸੇ AI ਏਜੰਟ ਤੋਂ ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਦਸਤਾਵੇਜ਼ਾਂ ਦਾ ਅਨੁਵਾਦ ਜਾਂ ਸਮਕਾਲੀਕਰਨ ਕਰਵਾਉਣਾ | ਏਜੰਟ ਹੁਨਰ | [AI ਏਜੰਟ ਵਰਕਫਲੋ](agents.md) |
| ਕਿਸੇ ਐਡੀਟਰ ਜਾਂ MCP-ਅਨੁਕੂਲ ਕਲਾਇੰਟ ਤੋਂ ਅਨੁਵਾਦ ਟੂਲ ਵਰਤਵਾਉਣੇ | MCP ਸਰਵਰ | [MCP ਸਰਵਰ](mcp.md) |
| ਇੱਕ Markdown ਦਸਤਾਵੇਜ਼, ਨੋਟਬੁੱਕ, ਜਾਂ ਚਿੱਤਰ ਦਾ ਅਨੁਵਾਦ ਕਰਨਾ ਜੋ ਤੁਹਾਡੀ ਐਪ ਪਹਿਲਾਂ ਹੀ ਲੋਡ ਕਰ ਚੁੱਕੀ ਹੈ | Python API ਜਾਂ MCP ਸਰਵਰ | [Python API](api.md) ਜਾਂ [MCP ਸਰਵਰ](mcp.md) |
| ਮਿਆਰੀ ਆਉਟਪੁੱਟ ਫੋਲਡਰਾਂ ਅਤੇ ਮੈਟਾਡੇਟਾ ਸਮੇਤ ਪੂਰੀ ਰਿਪੋਜ਼ਟਰੀ ਦਾ ਅਨੁਵਾਦ ਕਰਨਾ | CLI ਜਾਂ `run_translation` | [CLI ਹਵਾਲਾ](cli.md) ਜਾਂ [Python API](api.md) |

## CLI ਵਰਤੋ ਜਦੋਂ

CLI ਚੁਣੋ ਜਦੋਂ ਕੋਈ ਵਿਅਕਤੀ ਜਾਂ CI ਜੌਬ ਸ਼ੈੱਲ ਤੋਂ ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਅਨੁਵਾਦ ਨੂੰ ਚਲਾ ਰਹੀ ਹੋਵੇ।

CLI ਸਭ ਤੋਂ ਸਿੱਧਾ ਤਰੀਕਾ ਹੈ ਜਦੋਂ ਤੁਸੀਂ ਚਾਹੁੰਦੇ ਹੋ ਕਿ Co-op Translator ਪ੍ਰੋਜੈਕਟ ਦੀਆਂ ਫ਼ਾਈਲਾਂ ਲੱਭੇ, ਅਨੁਵਾਦ ਕੀਤੇ ਆਉਟਪੁੱਟ ਬਣਾਏ, ਪ੍ਰੋਜੈਕਟ ਦਾ ਲੇਆਉਟ ਬਰਕਰਾਰ ਰੱਖੇ, ਮੈਟਾਡੇਟਾ ਅੱਪਡੇਟ ਕਰੇ, ਅਤੇ ਸਮੀਖਿਆ ਕਮਾਂਡਾਂ ਚਲਾਏ।

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

ਇਹ ਉਦਾਹਰਨ Markdown ਅਤੇ ਨੋਟਬੁੱਕਾਂ ਦਾ ਅਨੁਵਾਦ ਕਰਦੀ ਹੈ। ਸ਼ਾਮਲ ਕਰੋ `-img` ਸਿਰਫ਼ [ਇੱਕ ਚਿੱਤਰ ਪ੍ਰਦਾਤਾ](configuration.md#azure-ai-vision)ਲਈ। ਸਿਰਫ਼ Markdown ਦਾ ਪਹਿਲਾ ਅਨੁਵਾਦ ਕਰਨ ਲਈ, ਇਹਨਾਂ ਹਦਾਇਤਾਂ ਦੀ ਪਾਲਣਾ ਕਰੋ [ਤੁਹਾਡਾ ਪਹਿਲਾ ਅਨੁਵਾਦ](first-translation.md).

ਇਹਨਾਂ ਲਈ ਢੁੱਕਵਾਂ:

- ਤੁਸੀਂ ਆਪਣੇ ਟਰਮੀਨਲ ਤੋਂ ਕਿਸੇ ਰਿਪੋਜ਼ਟਰੀ ਦਾ ਅਨੁਵਾਦ ਕਰ ਰਹੇ ਹੋ।
- ਤੁਸੀਂ CI ਜਾਂ ਰਿਲੀਜ਼ ਵਰਕਫਲੋ ਲਈ ਦੁਹਰਾਈ ਜਾ ਸਕਣ ਵਾਲੀ ਕਮਾਂਡ ਚਾਹੁੰਦੇ ਹੋ।
- ਤੁਸੀਂ ਪ੍ਰੋਜੈਕਟ ਦੀਆਂ ਬਿਲਟ-ਇਨ ਖੋਜ-ਸੁਵਿਧਾਵਾਂ, ਆਉਟਪੁੱਟ ਪਾਥਾਂ, ਮੈਟਾਡੇਟਾ, ਸਫ਼ਾਈ ਅਤੇ ਸਮੀਖਿਆ ਦੀ ਵਰਤੋਂ ਕਰਨਾ ਚਾਹੁੰਦੇ ਹੋ।
- ਤੁਸੀਂ Python ਕੋਡ ਲਿਖਣ ਦੀ ਬਜਾਏ ਕਮਾਂਡ ਇੰਟਰਫੇਸ ਪਸੰਦ ਕਰਦੇ ਹੋ।

## Python API ਵਰਤੋ ਜਦੋਂ

Python API ਚੁਣੋ ਜਦੋਂ ਤੁਸੀਂ ਚਾਹੁੰਦੇ ਹੋ ਕਿ ਵਰਕਫਲੋ ਤੁਹਾਡਾ ਆਪਣਾ ਕੋਡ ਨਿਯੰਤਰਿਤ ਕਰੇ।

API ਐਪਲੀਕੇਸ਼ਨਾਂ, ਆਟੋਮੇਸ਼ਨ ਸਕ੍ਰਿਪਟਾਂ, ਨੋਟਬੁੱਕਾਂ, ਸੇਵਾਵਾਂ ਅਤੇ ਕਸਟਮ ਪਾਈਪਲਾਈਨਾਂ ਲਈ ਲਾਭਦਾਇਕ ਹੈ। ਇਹ ਤੁਹਾਨੂੰ ਵਿਅਕਤੀਗਤ ਫ਼ਾਈਲਾਂ ਲਈ ਹੇਠਲੇ-ਪੱਧਰ ਦੇ ਸਮੱਗਰੀ ਅਨੁਵਾਦ API ਵਰਤਣ ਦਿੰਦਾ ਹੈ, ਜਾਂ CLI ਵੱਲੋਂ ਵਰਤੀ ਜਾਂਦੀ ਉਹੀ ਰਿਪੋਜ਼ਟਰੀ-ਪੱਧਰੀ ਪ੍ਰਕਿਰਿਆ ਚਲਾਉਣ ਦਿੰਦਾ ਹੈ।

ਇੱਕ Markdown ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਕਰੋ ਅਤੇ ਚੁਣੋ ਕਿ ਇਸਨੂੰ ਕਿੱਥੇ ਸੰਭਾਲਣਾ ਹੈ:

```python
import asyncio
from pathlib import Path

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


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
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

Python ਤੋਂ ਰਿਪੋਜ਼ਟਰੀ ਦਾ ਅਨੁਵਾਦ ਚਲਾਓ:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    notebook=True,
    images=False,
    dry_run=True,
)
```

ਇਹਨਾਂ ਲਈ ਢੁੱਕਵਾਂ:

- ਤੁਹਾਡੀ ਐਪਲੀਕੇਸ਼ਨ ਪਹਿਲਾਂ ਹੀ ਫ਼ਾਈਲਾਂ, ਬਫ਼ਰਾਂ, ਨੋਟਬੁੱਕਾਂ, ਜਾਂ ਚਿੱਤਰ ਦੇ ਬਾਈਟ ਪੜ੍ਹਦੀ ਹੈ।
- ਤੁਹਾਨੂੰ ਕਸਟਮ ਜਾਂਚ, ਸਟੋਰੇਜ, ਲੌਗਿੰਗ, ਮੁੜ ਕੋਸ਼ਿਸ਼ਾਂ, ਜਾਂ ਮਨਜ਼ੂਰੀ ਪ੍ਰਵਾਹਾਂ ਦੀ ਲੋੜ ਹੈ।
- ਤੁਸੀਂ ਪੂਰੀ ਰਿਪੋਜ਼ਟਰੀ ਦੀ ਪ੍ਰਕਿਰਿਆ ਕੀਤੇ ਬਿਨਾਂ ਇੱਕ ਦਸਤਾਵੇਜ਼, ਨੋਟਬੁੱਕ, ਜਾਂ ਚਿੱਤਰ ਦਾ ਅਨੁਵਾਦ ਕਰਨਾ ਚਾਹੁੰਦੇ ਹੋ।
- ਤੁਸੀਂ ਰਿਪੋਜ਼ਟਰੀ ਦਾ ਅਨੁਵਾਦ ਕਰਨਾ ਚਾਹੁੰਦੇ ਹੋ, ਪਰ ਸ਼ੈੱਲ ਕਮਾਂਡ ਦੀ ਬਜਾਏ Python ਆਟੋਮੇਸ਼ਨ ਤੋਂ।

## MCP ਸਰਵਰ ਵਰਤੋ ਜਦੋਂ

MCP ਸਰਵਰ ਚੁਣੋ ਜਦੋਂ ਤੁਸੀਂ ਚਾਹੁੰਦੇ ਹੋ ਕਿ ਕੋਈ ਏਜੰਟ, ਐਡੀਟਰ, ਜਾਂ MCP-ਅਨੁਕੂਲ ਕਲਾਇੰਟ Co-op Translator ਦੇ ਟੂਲ ਵਰਤੇ।

ਆਮ ਸਥਾਨਕ ਸੈੱਟਅੱਪ ਵਿੱਚ, ਵਰਤੋਂਕਾਰ ਨੂੰ ਸਰਵਰ ਹੱਥੀਂ ਚਾਲੂ ਰੱਖਣ ਦੀ ਲੋੜ ਨਹੀਂ ਹੁੰਦੀ। MCP ਕਲਾਇੰਟ ਲੋੜ ਪੈਣ 'ਤੇ ਟੂਲਾਂ ਲਈ `co-op-translator-mcp` ਨੂੰ ਵਰਤ ਕੇ `stdio` ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ।

ਬੇਨਤੀਆਂ ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਜਿਨ੍ਹਾਂ ਨੂੰ ਕੋਈ ਏਜੰਟ ਸੰਭਾਲ ਸਕਦਾ ਹੈ:

- "ਇਸ Markdown ਫ਼ਾਈਲ ਦਾ ਕੋਰੀਆਈ ਵਿੱਚ ਅਨੁਵਾਦ ਕਰੋ ਅਤੇ ਲਿੰਕ ਸਹੀ ਰੱਖੋ।"
- "ਇਸ Markdown ਫ਼ਾਈਲ ਦਾ ਕੋਰੀਆਈ ਵਿੱਚ ਏਜੰਟ-ਸਹਾਇਤਾ ਵਾਲੇ MCP ਵਰਕਫਲੋ ਨਾਲ ਅਨੁਵਾਦ ਕਰੋ ਅਤੇ ਅਨੁਵਾਦ ਕੀਤੇ ਹਿੱਸਿਆਂ ਲਈ ਆਪਣਾ ਮਾਡਲ ਵਰਤੋ।"
- "ਇਸ ਨੋਟਬੁੱਕ ਦਾ ਕੋਰੀਆਈ ਵਿੱਚ ਅਨੁਵਾਦ ਕਰੋ, ਕੋਡ ਸੈੱਲ ਬਰਕਰਾਰ ਰੱਖੋ, ਅਤੇ ਨੋਟਬੁੱਕ ਨੂੰ ਮੁੜ ਬਣਾਉਣ ਲਈ Co-op Translator MCP ਵਰਤੋ।"
- "ਇਸ ਚਿੱਤਰ ਵਿੱਚਲੇ ਟੈਕਸਟ ਦਾ ਜਪਾਨੀ ਵਿੱਚ ਅਨੁਵਾਦ ਕਰੋ ਅਤੇ ਨਤੀਜਾ ਸੰਭਾਲੋ।"
- "ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਸਪੈਨਿਸ਼ ਅਨੁਵਾਦ ਦੀ ਡ੍ਰਾਈ-ਰਨ ਕਰੋ ਅਤੇ ਦੱਸੋ ਕਿ ਕੀ ਬਦਲੇਗਾ।"
- "ਜਾਂਚੋ ਕਿ ਕੋਰੀਆਈ ਅਨੁਵਾਦ ਦਾ ਆਉਟਪੁੱਟ ਅੱਪ-ਟੂ-ਡੇਟ ਹੈ ਜਾਂ ਨਹੀਂ।"

Markdown ਅਤੇ ਨੋਟਬੁੱਕਾਂ ਲਈ, MCP ਦੋ ਮੋਡਾਂ ਵਿੱਚ ਕੰਮ ਕਰ ਸਕਦਾ ਹੈ:

| ਮੋਡ | ਇਸ ਵੇਲੇ ਵਰਤੋ | ਮੁੱਖ ਟੂਲ |
| --- | --- | --- |
| ਏਜੰਟ-ਸਹਾਇਤਾ ਵਾਲਾ | MCP ਹੋਸਟ ਏਜੰਟ ਨੂੰ Co-op Translator LLM ਪ੍ਰਦਾਤਾ ਦੇ ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਤੋਂ ਬਿਨਾਂ, ਆਪਣੇ ਮਾਡਲ ਨਾਲ ਹਿੱਸਿਆਂ ਦਾ ਅਨੁਵਾਦ ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ। | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| ਪ੍ਰਦਾਤਾ-ਸੰਚਾਲਿਤ | Co-op Translator ਨੂੰ ਸਿੱਧਾ Azure OpenAI, OpenAI, ਜਾਂ Anthropic ਨੂੰ ਕਾਲ ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ। | `translate_markdown_content`, `translate_notebook_content` |

MCP ਦੇ ਪ੍ਰਦਾਤਾ-ਸੰਚਾਲਿਤ Markdown ਟੂਲ ਕਾਲ ਦਾ ਰੂਪ:

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Setup\n\nInstall Co-op Translator first.",
    "language_code": "ko",
    "options": {
      "source_path": "docs/setup.md"
    }
  }
}
```

MCP ਚਿੱਤਰ ਟੂਲ ਕਾਲ ਦਾ ਰੂਪ:

```json
{
  "tool": "translate_image_content",
  "arguments": {
    "image_path": "assets/architecture.png",
    "language_code": "ko",
    "output_path": "translated_images/ko/assets/architecture.png"
  }
}
```

MCP ਰਾਹੀਂ ਰਿਪੋਜ਼ਟਰੀ ਅਨੁਵਾਦ ਮੂਲ ਰੂਪ ਵਿੱਚ ਡ੍ਰਾਈ-ਰਨ ਹੁੰਦਾ ਹੈ:

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": ["ko"],
    "translate_markdown": true,
    "translate_notebooks": true,
    "translate_images": false,
    "dry_run": true
  }
}
```

ਇਹਨਾਂ ਲਈ ਢੁੱਕਵਾਂ:

- ਤੁਸੀਂ ਕਿਸੇ ਏਜੰਟ ਜਾਂ ਐਡੀਟਰ ਦੇ ਅੰਦਰ ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਵਾਲੇ ਅਨੁਵਾਦ ਵਰਕਫਲੋ ਚਾਹੁੰਦੇ ਹੋ।
- ਤੁਸੀਂ Markdown ਜਾਂ ਨੋਟਬੁੱਕ ਦਾ ਅਨੁਵਾਦ ਚਾਹੁੰਦੇ ਹੋ, ਜਿਸ ਵਿੱਚ ਹੋਸਟ ਏਜੰਟ ਮਾਡਲ ਤਿਆਰ ਕੀਤੇ ਹਿੱਸਿਆਂ ਦਾ ਅਨੁਵਾਦ ਕਰੇ।
- ਤੁਸੀਂ ਚਾਹੁੰਦੇ ਹੋ ਕਿ ਏਜੰਟ ਪੂਰੀ ਰਿਪੋਜ਼ਟਰੀ ਦੀ ਬਜਾਏ ਚੁਣੀ ਹੋਈ ਸਮੱਗਰੀ ਦਾ ਅਨੁਵਾਦ ਕਰੇ।
- ਤੁਸੀਂ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਵਿਆਪਕ ਤਬਦੀਲੀਆਂ ਲਿਖਣ ਤੋਂ ਪਹਿਲਾਂ ਮਨਜ਼ੂਰੀ ਦਾ ਇੱਕ ਪੜਾਅ ਚਾਹੁੰਦੇ ਹੋ।
- ਤੁਸੀਂ ਇੱਕ ਅਜਿਹਾ ਇੰਟਰਫੇਸ ਚਾਹੁੰਦੇ ਹੋ ਜੋ Markdown, ਨੋਟਬੁੱਕ, ਚਿੱਤਰ, ਸਮੀਖਿਆ ਅਤੇ ਪਾਥ ਮੁੜ-ਲਿਖਣ ਵਾਲੇ ਟੂਲ ਉਪਲਬਧ ਕਰਵਾਏ।

## ਇਹ ਇਕੱਠੇ ਕਿਵੇਂ ਕੰਮ ਕਰਦੇ ਹਨ

ਰਿਪੋਜ਼ਟਰੀਆਂ ਦਾ ਅਨੁਵਾਦ ਕਰਨ ਵਾਲੇ ਲੋਕਾਂ ਲਈ CLI ਸਭ ਤੋਂ ਵਧੀਆ ਮੂਲ ਵਿਕਲਪ ਹੈ। ਜਦੋਂ ਤੁਹਾਡਾ ਕੋਡ ਵਰਕਫਲੋ ਦਾ ਮਾਲਕ ਹੋਵੇ, ਤਾਂ Python API ਸਭ ਤੋਂ ਵਧੀਆ ਹੈ। ਜਦੋਂ ਕੋਈ ਏਜੰਟ ਜਾਂ ਐਡੀਟਰ ਵਰਕਫਲੋ ਦਾ ਮਾਲਕ ਹੋਵੇ, ਤਾਂ MCP ਸਰਵਰ ਸਭ ਤੋਂ ਵਧੀਆ ਹੈ।

ਤਿੰਨੇ ਤਰੀਕੇ ਇੱਕੋ ਜਨਤਕ Co-op Translator API ਵਰਤਦੇ ਹਨ, ਇਸ ਲਈ ਤੁਸੀਂ CLI ਨਾਲ ਸ਼ੁਰੂ ਕਰ ਸਕਦੇ ਹੋ, ਬਾਅਦ ਵਿੱਚ Python ਨਾਲ ਆਟੋਮੇਟ ਕਰ ਸਕਦੇ ਹੋ, ਅਤੇ ਜਦੋਂ ਏਜੰਟ-ਚਲਿਤ ਵਰਕਫਲੋ ਦੀ ਲੋੜ ਹੋਵੇ ਤਾਂ ਉਹੀ ਸਮਰੱਥਾਵਾਂ MCP ਕਲਾਇੰਟਾਂ ਲਈ ਉਪਲਬਧ ਕਰਵਾ ਸਕਦੇ ਹੋ।
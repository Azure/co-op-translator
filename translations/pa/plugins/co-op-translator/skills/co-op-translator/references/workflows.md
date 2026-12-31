# ਵਰਕਫਲੋ ਕਮਾਂਡਾਂ

ਪ੍ਰੋਜੈਕਟ ਦੇ Python ਵਾਤਾਵਰਣ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਅਤੇ ਸਰੋਤ ਰੂਟ ਤੋਂ ਕਮਾਂਡਾਂ ਚਲਾਓ,
ਜਦੋਂ ਤੱਕ ਕੋਈ ਸਪਸ਼ਟ ਰੂਟ ਨਾ ਦਿੱਤਾ ਗਿਆ ਹੋਵੇ। ਉਦਾਹਰਨ ਵਾਲੀਆਂ ਭਾਸ਼ਾਵਾਂ ਨੂੰ
ਵਰਤੋਂਕਾਰ ਦੀ ਚੋਣ ਨਾਲ ਬਦਲੋ।

## ਰਿਪੋਜ਼ਟਰੀ ਅਨੁਵਾਦ ਅਤੇ ਸਮਕਾਲੀਕਰਨ

ਡਿਫ਼ਾਲਟ `translations/<lang>/` ਲੇਆਉਟ ਵਿੱਚ Markdown ਅਤੇ ਨੋਟਬੁੱਕਾਂ ਲਈ:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

ਸਿਰਫ਼ `-md` ਦੀ ਵਰਤੋਂ ਕਰੋ ਜਦੋਂ ਨੋਟਬੁੱਕਾਂ ਦਾਇਰੇ ਤੋਂ ਬਾਹਰ ਹੋਣ। ਸਮੱਗਰੀ-ਕਿਸਮ ਫਲੈਗ ਤੋਂ ਬਿਨਾਂ,
ਅਨੁਵਾਦ ਵਿੱਚ ਚਿੱਤਰ ਸ਼ਾਮਲ ਹੁੰਦੇ ਹਨ ਅਤੇ Vision ਦੀ ਸੰਰਚਨਾ ਲੋੜੀਂਦੀ ਹੁੰਦੀ ਹੈ।
ਸਮੀਖਿਆ CLI ਇਕੱਠੇ Markdown ਅਤੇ ਨੋਟਬੁੱਕਾਂ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ; ਵਰਤੋ `run_review` ਨਾਲ
ਜਦੋਂ ਹੋਰ ਸੀਮਿਤ ਸਮੀਖਿਆ ਦੀ ਲੋੜ ਹੋਵੇ ਤਾਂ ਸਪਸ਼ਟ ਕਿਸਮਾਂ। ਗਲਤੀਆਂ ਮਿਲਣ 'ਤੇ ਸਮੀਖਿਆ ਗੈਰ-ਜ਼ੀਰੋ ਐਗਜ਼ਿਟ
ਸਥਿਤੀ ਦਿੰਦੀ ਹੈ ਜਾਂ Python ਰਾਹੀਂ `RuntimeError` ਉਭਾਰਦੀ ਹੈ। ਦੱਸੀਆਂ ਗਈਆਂ ਸਮੱਸਿਆਵਾਂ ਦੀ ਜਾਂਚ ਕਰੋ
ਇਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿ ਇਸਨੂੰ ਕਾਰਵਾਈ ਦੀ ਅਸਫਲਤਾ ਮੰਨਿਆ ਜਾਵੇ।

ਦੂਜੀ ਕਮਾਂਡ ਪ੍ਰਦਾਤਾ ਕਾਲਾਂ ਕਰਦੀ ਹੈ ਅਤੇ ਫ਼ਾਈਲਾਂ ਲਿਖਦੀ ਹੈ। ਆਮ ਓਰਕੇਸਟ੍ਰੇਸ਼ਨ
README ਭਾਸ਼ਾ ਟੇਬਲਾਂ ਨੂੰ ਵੀ ਅੱਪਡੇਟ ਕਰ ਸਕਦੀ ਹੈ, ਪੁਰਾਣੇ ਭਾਸ਼ਾ ਫੋਲਡਰਾਂ ਨੂੰ ਮਾਈਗ੍ਰੇਟ ਕਰ ਸਕਦੀ ਹੈ, ਅਤੇ
ਬੇਸਹਾਰਾ ਅਨੁਵਾਦਾਂ ਨੂੰ ਸਾਫ਼ ਕਰ ਸਕਦੀ ਹੈ। ਅੰਤਿਮ diff ਦੀ ਜਾਂਚ ਕਰੋ। `-y` ਹਟਾਉਂਦਾ ਹੈ ਇੰਟਰਐਕਟਿਵ
ਪ੍ਰੋਂਪਟ; ਇਹ ਵਰਤੋਂਕਾਰ ਦੇ ਅਧਿਕਾਰ ਨੂੰ ਵਧਾਉਂਦਾ ਨਹੀਂ ਹੈ।

ਸੰਰਚਿਤ ਪ੍ਰਗਤੀ `co-op.translation.event.v1`ਦੀ ਵਰਤੋਂ ਕਰਦੀ ਹੈ। ਪੜ੍ਹੋ `type`, `stage_key`,
`language`, `current_path`, `completed`, ਅਤੇ `total` ਜੇ ਮੌਜੂਦ ਹੋਵੇ। ਗਿਣਤੀਆਂ
ਪੜਾਅ-ਵਿਸ਼ੇਸ਼ ਹੁੰਦੀਆਂ ਹਨ। ਸਿਰਫ਼ ਆਖ਼ਰੀ ਇਵੈਂਟ ਨਹੀਂ, ਸਗੋਂ ਗਲਤੀਆਂ ਅਤੇ ਅੰਤਿਮ ਸਮੀਖਿਆ ਦੀ ਜਾਂਚ ਕਰੋ।
`--dry-run` ਇਵੈਂਟ ਫ਼ਾਈਲ ਨਹੀਂ ਲਿਖਦਾ।

ਕਸਟਮ ਲੇਆਉਟਾਂ ਲਈ, ਪਬਲਿਕ API ਦੀ ਵਰਤੋਂ ਕਰੋ। ਇਹ ਨਵੇਂ
CLI ਆਉਟਪੁੱਟ-ਡਾਇਰੈਕਟਰੀ ਫਲੈਗਾਂ 'ਤੇ ਨਿਰਭਰ ਕੀਤੇ ਬਿਨਾਂ ਕੰਮ ਕਰਦਾ ਹੈ:

```python
from co_op_translator.api import run_review, run_translation

settings = dict(
    language_codes="ko ja",
    root_dir="./docs",
    translations_dir="i18n",
    markdown=True,
)
run_translation(**settings, dry_run=True)
# After checking the preview, run these in the same environment:
run_translation(**settings, json_events_path="translation-events.ndjson")
run_translation(**settings, dry_run=True)
run_review(**settings)
```

ਕਸਟਮ ਲੇਆਉਟਾਂ ਦੀ ਧਿਆਨ ਨਾਲ ਸਮੀਖਿਆ ਕਰੋ: ਜੇ ਕੋਈ ਡਾਇਗਨੋਸਟਿਕ ਬਣਾਏ ਗਏ ਅਨੁਵਾਦਾਂ ਨੂੰ
ਸਰੋਤ ਫ਼ਾਈਲਾਂ ਮੰਨਦਾ ਹੈ, ਤਾਂ ਗਿਣਤੀ ਨੂੰ ਸਮਝਣ ਤੋਂ ਪਹਿਲਾਂ ਖੋਜ ਅਤੇ ਬਾਹਰ ਰੱਖਣ ਵਾਲੇ ਨਿਯਮਾਂ ਦੀ ਜਾਂਚ ਕਰੋ।
ਸਮੀਖਿਆ ਪਾਸ ਕਰਵਾਉਣ ਲਈ ਅਨੁਵਾਦ ਨਾ ਮਿਟਾਓ ਅਤੇ ਨਾ ਹੀ ਚੇਤਾਵਨੀ ਦੀ ਪੂਰੀ ਸ਼੍ਰੇਣੀ ਨੂੰ ਦਬਾਓ।

ਮੌਜੂਦਾ MCP ਲਈ, ਕਾਲ ਕਰੋ `run_translation` ਉਹੀ ਸੈਟਿੰਗਾਂ ਨਾਲ ਅਤੇ
`dry_run=true`। ਪਹਿਲਾਂ ਤੋਂ ਅਧਿਕਾਰਤ ਕੰਮ ਨੂੰ ਚਲਾਉਣ ਲਈ, ਸੈੱਟ ਕਰੋ `dry_run=false` ਅਤੇ
`confirm_write=true`। ਜਾਂਚੋ `ok`, `error`, ਅਤੇ `events`। ਵਰਤੋ `run_review`
ਇਸ ਤੋਂ ਬਾਅਦ। ਟੂਲਾਂ ਦੇ ਨਾਂ ਹੋਸਟ-ਵਿਸ਼ੇਸ਼ ਨੇਮਸਪੇਸ ਵਿੱਚ ਹੋ ਸਕਦੇ ਹਨ।

## ਏਜੰਟ-ਸਹਾਇਤਾ ਵਾਲਾ Markdown

ਪਬਲਿਕ Python API ਅਤੇ MCP ਇੱਕੋ ਤਿਆਰੀ/ਅਤੇ ਸਮਾਪਤੀ ਇਕਰਾਰਨਾਮਾ ਵਰਤਦੇ ਹਨ। Python ਨਾਲ,
ਜੇ ਵੱਖਰੀਆਂ ਕਮਾਂਡਾਂ ਨੂੰ ਸਥਿਤੀ ਸਾਂਝੀ ਕਰਨੀ ਹੋਵੇ ਤਾਂ ਜੌਬ ਅਤੇ ਅਨੁਵਾਦ ਕੀਤੇ ਹਿੱਸਿਆਂ ਨੂੰ ਸਰੋਤ ਸਕੈਨ ਤੋਂ ਬਾਹਰ UTF-8 JSON ਵਜੋਂ
ਸੰਭਾਲੋ। ਜੌਬ ਦੀ ਸਥਿਤੀ ਸਿਰਫ਼ ਮੈਮੋਰੀ ਵਿੱਚ ਨਾ ਰੱਖੋ
ਸ਼ੈੱਲ ਪ੍ਰਕਿਰਿਆਵਾਂ ਦਰਮਿਆਨ।

```python
from co_op_translator.api import (
    start_markdown_agent_translation,
    finish_markdown_agent_translation,
)

job = start_markdown_agent_translation(
    document=source_text,
    language_code="ko",
    source_path="docs/guide.md",
)
# Read job["chunks"]. Translate each chunk["source"] using chunk["prompt"].
# Keep every placeholder exactly as returned. Use chunk["id"] as chunk_id.
translated_chunks = [
    {"chunk_id": chunk_id, "translated_text": translated_text}
    for chunk_id, translated_text in completed_translations
]
result = finish_markdown_agent_translation(job, translated_chunks)
# Inspect result["warnings"], then use result["content"].
```

`source_text` ਅਤੇ `completed_translations` ਉਪਰਲੇ ਹੋਸਟ ਏਜੰਟ ਵੱਲੋਂ ਦਿੱਤੇ ਸਰੋਤ ਅਤੇ ਅਸਲ ਅਨੁਵਾਦ ਹਨ। ਇਹ ਆਪਣੇ ਆਪ ਚੱਲਣ ਵਾਲਾ ਪ੍ਰਦਾਤਾ
ਲੂਪ ਨਹੀਂ ਹੈ। ਜੇ ਮੰਜ਼ਿਲ ਸਾਪੇਖ ਪਾਥ ਬਦਲਦੀ ਹੈ, ਤਾਂ
ਸੰਭਾਲਣ ਤੋਂ ਪਹਿਲਾਂ ਕਾਲ ਕਰੋ ਅਤੇ ਮੁੜ ਲਿਖੀਆਂ ਕੋਡ ਉਦਾਹਰਨਾਂ ਦੀ ਜਾਂਚ ਕਰੋ: `rewrite_markdown_paths`
ਇਸ ਤੋਂ ਪਹਿਲਾਂ

```python
from co_op_translator.api import rewrite_markdown_paths

content = rewrite_markdown_paths(
    result["content"],
    source_path="docs/guide.md",
    target_path="translations/ko/docs/guide.md",
    policy={
        "language_code": "ko",
        "root_dir": ".",
        "translations_dir": "translations",
        "translation_types": ["markdown"],
    },
)
```

MCP ਨਾਲ, ਪੂਰਾ ਮੂਲ `job` ਅਤੇ ਅਨੁਵਾਦ ਕੀਤੇ ਹਿੱਸੇ ਭੇਜੋ
`finish_markdown_agent_translation`ਨੂੰ, ਫਿਰ ਵਾਪਸ ਮਿਲਿਆ `content`.

## ਏਜੰਟ-ਸਹਾਇਤਾ ਵਾਲੀਆਂ ਨੋਟਬੁੱਕਾਂ

ਵਰਤੋ `start_notebook_agent_translation(notebook, language_code, source_path)` ਅਤੇ
`finish_notebook_agent_translation(job, translated_chunks)` ਇਸ ਦੀ ਬਜਾਏ। ਅਨੁਵਾਦ ਕਰੋ
ਵਾਪਸ ਮਿਲੇ Markdown-ਸੈੱਲ ਹਿੱਸਿਆਂ ਨੂੰ। ਸੈੱਲ ID, ਕੋਡ, ਆਉਟਪੁੱਟ, ਐਗਜ਼ਿਕਿਊਸ਼ਨ
ਗਿਣਤੀਆਂ ਅਤੇ ਨੋਟਬੁੱਕ ਮੈਟਾਡੇਟਾ ਸੁਰੱਖਿਅਤ ਰੱਖੋ। ਵਰਤੋ `rewrite_notebook_paths` ਬਦਲੇ ਹੋਏ ਪਾਥਾਂ ਲਈ।
ਸਮਾਪਤੀ ਨਤੀਜਾ JSON ਸਤਰ ਨੂੰ `result["notebook"]`ਵਿੱਚ ਸੰਭਾਲਦਾ ਹੈ; Markdown
ਵਰਤਦਾ ਹੈ `result["content"]`। ਜਾਂਚੋ `result["warnings"]`, ਨੋਟਬੁੱਕ JSON ਨੂੰ ਪਾਰਸ ਕਰੋ
ਅਤੇ ਗੈਰ-Markdown ਸੈੱਲਾਂ ਦੀ ਸਰੋਤ ਨਾਲ ਤੁਲਨਾ ਕਰੋ।

## ਸੰਰਚਨਾ ਅਤੇ ਮੌਜੂਦਾ ਹਵਾਲਾ

ਮੌਜੂਦਾ ਸੰਰਚਨਾ ਵਰਤੋ। ਰਿਪੋਜ਼ਟਰੀ ਬੈਚਾਂ ਲਈ Azure OpenAI, OpenAI ਜਾਂ
Anthropic ਦੇ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਲੋੜੀਂਦੇ ਹਨ; ਚਿੱਤਰਾਂ ਦੇ ਪਾਠ ਲਈ ਇਸ ਤੋਂ ਇਲਾਵਾ Azure AI Vision ਦੀ ਲੋੜ ਹੈ। ਉਪਰੋਕਤ ਹੋਸਟ
ਏਜੰਟ ਮੋਡ ਉਹਨਾਂ ਪ੍ਰਦਾਤਾ ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਦੀ ਵਰਤੋਂ ਨਹੀਂ ਕਰਦਾ।

- [ਪ੍ਰਦਾਤਾ ਸੰਰਚਨਾ](https://azure.github.io/co-op-translator/configuration/)
- [Python API](https://azure.github.io/co-op-translator/api/)
- [MCP ਸੈੱਟਅੱਪ ਅਤੇ ਟੂਲ](https://azure.github.io/co-op-translator/mcp/)
- [CLI ਹਵਾਲਾ](https://azure.github.io/co-op-translator/cli/)

ਜਦੋਂ ਵਿਹਾਰ ਵੱਖਰਾ ਹੋਵੇ, ਤਾਂ ਸਥਾਪਤ ਸੰਸਕਰਣ ਦੀ ਮਦਦ ਅਤੇ ਇਨ੍ਹਾਂ ਹਵਾਲਿਆਂ ਨੂੰ ਵੇਖੋ।
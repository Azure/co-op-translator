# Commands for workflow

Run commands wit the Python environment wey the project get, and from the source root,
unless dem provide an explicit root. Replace the example languages wit the
user choice.

## Repository translation and synchronization

For Markdown and notebooks for the default `translations/<lang>/` layout:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

Use only `-md` when notebooks no dey included. If no content-type flag dey,
translation go include images and need Vision configuration.
The review CLI dey check Markdown and notebooks together; use `run_review` wit
explicit types when you need a narrower review. Review go report a nonzero exit
status, or raise `RuntimeError` through Python, when e find errors. Check
the issues wey e report before you treat am as an execution failure.

The second command go make provider calls and write files. Normal orchestration
fit also update README language tables, move legacy language folders, and
clean translations wey don lose their source. Check the final diff. `-y` e remove interactive
prompts; e no increase the authorization wey the user give.

Structured progress dey use `co-op.translation.event.v1`. Read `type`, `stage_key`,
`language`, `current_path`, `completed`, and `total` when dem dey. Counts dey
depend on the stage. Check errors and the final review, no be only the last event.
`--dry-run` no dey write event file.

For custom layouts, use the public API. This one work without depending on newer
CLI output-directory flags:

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

Check custom layouts well: if one diagnostic treat generated translations
as source files, check discovery and exclusions before you interpret the count.
No delete translations or suppress one whole warning class just to make review pass.

For existing MCP, call `run_translation` wit the same settings and
`dry_run=true`. To run work wey don already get authorization, set `dry_run=false` and
`confirm_write=true`. Check `ok`, `error`, and `events`. Use `run_review`
afterwards. Tool names fit get namespace wey depend on the host.

## Markdown wey agent help with

The public Python API and MCP dey use the same prepare/finish contract. If you dey use Python,
save the job and translated chunks as UTF-8 JSON outside the source scan if
separate commands need to share state. No keep job state for memory only
between shell processes.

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

`source_text` and `completed_translations` above na the source and the actual
translations wey the host agent supply. Dem no be automatic provider
loop. If the destination change relative paths, call `rewrite_markdown_paths`
before you save, and check the rewritten code examples:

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

With MCP, send the complete original `job` and translated chunks to
`finish_markdown_agent_translation`, then write the `content`.

## Notebooks wey agent help with

Use `start_notebook_agent_translation(notebook, language_code, source_path)` and
`finish_notebook_agent_translation(job, translated_chunks)` instead. Translate
the Markdown-cell chunks wey come back. Keep cell IDs, code, outputs, execution
counts, and notebook metadata. Use `rewrite_notebook_paths` for paths wey change.
The finish result store the JSON string inside `result["notebook"]`; Markdown
dey use `result["content"]`. Check `result["warnings"]`, parse the notebook
JSON, and compare non-Markdown cells wit the source.

## Configuration and current reference

Use the configuration wey already dey. Repository batches need Azure OpenAI, OpenAI, or
Anthropic credentials; text from images also need Azure AI Vision. The host
agent mode wey dey above no dey use those provider credentials.

- [Provider configuration](https://azure.github.io/co-op-translator/configuration/)
- [Python API](https://azure.github.io/co-op-translator/api/)
- [MCP setup and tools](https://azure.github.io/co-op-translator/mcp/)
- [CLI reference](https://azure.github.io/co-op-translator/cli/)

Check the help for the installed version and these references if the behavior different.
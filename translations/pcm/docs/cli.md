# CLI Reference

Co-op Translator dey install dis command-line entry points:

- `translate`
- `evaluate`
- `migrate-links`
- `co-op-review`
- `co-op-translator-mcp`

Di `translate`, `evaluate`, `migrate-links`, and `co-op-review` commands dey route through `co_op_translator.__main__`, wey dey choose command implementation based on di script name wey dem call. Di MCP server dey use `co_op_translator.mcp.server` directly.

If you dey choose between CLI, Python API, and MCP, start with [Choose Your Workflow](workflows.md).

## Console Output

Interactive terminals dey use Rich formatting for di command header, progress, and summaries. CI and non-interactive output dey automatically switch to plain text.

Set `CO_OP_TRANSLATOR_OUTPUT_STYLE=plain` to force plain output, or `CO_OP_TRANSLATOR_OUTPUT_STYLE=rich` to force Rich output. Set `CO_OP_TRANSLATOR_NO_PROGRESS=1` to keep summaries but hide live progress bars.

Use `translate --json-events progress.ndjson` when another system need
machine-readable progress. Di CLI go still show output wey people fit read, while
di NDJSON file go receive versioned `co-op.translation.event.v1` events wey get
stable fields like `type`, `stage_key`, `completed`, `total`, and
`current_path`.

## First-Time CLI Flow

Start here if you dey use Co-op Translator from terminal:

1. Configure LLM provider as dem describe for [Configuration](configuration.md).
2. Choose di content type wey you wan translate.
3. Run one focused command first, like Markdown-only translation.
4. Use `--dry-run` before big repository changes.
5. Use `co-op-review` after translation to check structure and whether everything still dey up to date.

| Goal | Command to start with |
| --- | --- |
| Translate Markdown documents | `translate -l "ko" -md` |
| Translate notebooks | `translate -l "ko" -nb` |
| Translate image text | `translate -l "ko" -img` |
| Preview work without writing files | `translate -l "ko" -md --dry-run` |
| Review existing translations | `co-op-review -l "ko"` |
| Update notebook and Markdown links | `migrate-links -l "ko" --dry-run` |
| Expose tools to MCP client | Configure di [MCP Server](mcp.md) instead of running CLI commands directly. |

## translate

Translate Markdown files, notebooks, and image text into one or more target languages.

```bash
translate -l "ko ja fr"
```

### Common examples

Translate Markdown only:

```bash
translate -l "de" -md
```

Translate notebooks only:

```bash
translate -l "zh-CN" -nb
```

Write documentation translations to `docs/i18n/<lang>/`:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md
```

`--source` na alias for `--root-dir`, and `--output` na alias for
`--translations-dir`. If output path dey inside source already, like
`--source docs --output docs/i18n`, e go resolve correctly and automatically
stay out of source discovery. Di same path model dey apply to translation,
review, and link migration. Image output dey stay under
`<source>/translated_images/`. If no `--output`text output go default to
`<source>/translations/`.

Limit discovery and provide project terminology from UTF-8 context file:

```bash
translate --source docs --output docs/i18n -l "ko" -md \
  --include "guides/**/*.md" --exclude "archive/**" \
  --context-file translation-context.md --non-interactive
```

Context dey inserted after Co-op Translator mandatory Markdown protection
rules, so e no fit turn off code or link destination preservation.

Translate Markdown and images:

```bash
translate -l "pt-BR" -md -img
```

Update existing translations by deleting and recreating dem:

```bash
translate -l "ko" -u
```

Run am without interactive prompts:

```bash
translate -l "ko ja" -md -y
```

Save logs:

```bash
translate -l "ko" -s
```

Write structured progress events:

```bash
translate -l "ko ja" -md --json-events progress.ndjson
```

Create plan before one big run:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md \
  --include "**/*.md" --dry-run --plan-json plan.json
```

During `--dry-run`, `--plan-json` na di only requested output file wey go get
written. You no need provider credentials.

### Text concurrency

Use `--concurrency` to process plenty text file/language pairs at once:

```bash
translate -l "ko ja fr" -md -nb --concurrency 4
```

Di default na `1`, wey dey keep execution one after di other. Di value must be positive
integer. Di limit dey apply inside each text stage to new and outdated Markdown
and notebook translations, formatting retries, `--fix`, and README-only languages.
Chunks and notebook cells inside one file go keep their current processing order.
Image translation concurrency no change.

Choose value wey fit your provider request and token quotas; reduce am if
provider dey throttle requests. Dis setting dey limit active file/language jobs,
no be requests per minute. `--dry-run` remain local estimate and e no start any
translation workers.

### Options

| Option | Required | Description |
| --- | --- | --- |
| `-l`, `--language-codes` | Yes | Language codes separated by spaces, like `"es fr de"`, or `"all"`. |
| `-r`, `--root-dir`, `--source` | No | Source root. E dey default to di current directory. |
| `--translations-dir`, `--output` | No | Markdown and notebook output directory. Relative paths dey resolve under source unless dem don already include di source prefix; default na `translations`. |
| `--include` | No | Include source paths wey match dis glob. Repeat am for plenty patterns. |
| `--exclude` | No | Exclude source paths wey match dis glob. Repeat am for plenty patterns. |
| `--context-file` | No | UTF-8 terminology and style instructions wey dey apply after mandatory syntax-preservation rules. |
| `--concurrency` | No | Maximum number of text file translations wey fit run at di same time/language. E must be positive integer; default na `1`. |
| `-u`, `--update` | No | Delete existing translations for selected languages and create dem again. |
| `-img`, `--images` | No | Translate image files only. |
| `-md`, `--markdown` | No | Translate Markdown files only. |
| `-nb`, `--notebook` | No | Translate Jupyter notebook files only. |
| `-d`, `--debug` | No | Turn on debug logging for di console. |
| `-s`, `--save-logs` | No | Save DEBUG-level logs under `<root-dir>/logs/`. |
| `--json-events` | No | Write machine-readable translation progress events as NDJSON. |
| `--plan-json` | No | Write versioned JSON translation plan. Dis go remain enabled during `--dry-run`. |
| `-x`, `--fix` | No | Translate Markdown files with low confidence again, based on previous evaluation results. |
| `-c`, `--min-confidence` | No | Confidence threshold for `--fix`. Default na `0.7`. |
| `--add-disclaimer`, `--no-disclaimer` | No | Add or hide machine translation disclaimers. For CLI, e dey enabled by default. |
| `-f`, `--fast` | No | Deprecated fast image mode. |
| `-y`, `--yes`, `--non-interactive` | No | Automatically confirm prompts; e dey useful for CI and agent runs. |
| `--repo-url` | No | Repository URL wey dem dey use for sparse-checkout advice in di README languages table. |
| `--migrate-language-folders` | No | Rename old alias folders, like `cn` or `tw`, to canonical BCP 47 folders. |
| `--dry-run` | No | Preview language folder migration and translation estimates without writing files. |

If you no provide any type flag, `translate` go process Markdown, notebooks, and images. Images dey default to GPT-6.1 Terra on Azure OpenAI. [Configure Terra or choose separate OCR](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

## evaluate

Evaluate translated Markdown quality for one language.

!!! warning "Experimental"
    `evaluate` na experimental feature. E fit use rule-based and LLM-based quality checks, write evaluation results into translation metadata, and e fit change di scoring model and metadata behavior.

```bash
evaluate -l "ko"
```

### Common examples

Use stricter low-confidence threshold:

```bash
evaluate -l "es" -c 0.8
```

Run rule-based checks only:

```bash
evaluate -l "fr" -f
```

Run LLM-based checks only:

```bash
evaluate -l "ja" -D
```

### Options

| Option | Required | Description |
| --- | --- | --- |
| `-l`, `--language-code` | Yes | One language code to evaluate. Alias codes dey normalize. |
| `-r`, `--root-dir` | No | Project root. E dey default to di current directory. |
| `-c`, `--min-confidence` | No | Threshold wey dem dey use when listing low-confidence translations. Default na `0.7`. |
| `-d`, `--debug` | No | Turn on debug logging. |
| `-s`, `--save-logs` | No | Save DEBUG-level logs under `<root-dir>/logs/`. |
| `-f`, `--fast` | No | Rule-based evaluation only. |
| `-D`, `--deep` | No | LLM-based evaluation only. |

By default, `evaluate` dey use both rule-based and LLM-based evaluation. Results dey written into translation metadata and summarized for di console.

## co-op-review

Run deterministic translation maintenance checks without API credentials.

!!! note "Beta"
    `co-op-review` na beta deterministic review command. E no dey call model providers or write files, but e fit change di checks and issue output schema.

```bash
co-op-review -l "ko"
```

### Common examples

Review Korean and Japanese translations from di current directory:

```bash
co-op-review -l "ko ja"
```

Review one specific project root:

```bash
co-op-review -l "fr" -r ./my-course
```

Review README only after README-only translation:

```bash
translate -l "ko" --readme-only -y
co-op-review -l "ko" --readme-only --format github
```

`--readme-only` no dey check other documents and nested READMEs. E go fail if di root
`README.md` no dey exist. If you combine am with `--changed-from`, e go review only di README
when dat source file don change. README-only translation dey leave di source README
as e be, including any shared-section markers.

Review only source files wey don change against one base ref:

```bash
co-op-review -l "ko" --changed-from origin/main
```

Print GitHub-flavored Markdown output for CI summaries:

```bash
co-op-review -l "ko ja" --changed-from origin/main --format github
```

Output versioned verification report as JSON:

```bash
co-op-review --source docs --output docs/i18n -l "ko" --format json
```

### Options

| Option | Required | Description |
| --- | --- | --- |
| `-l`, `--language-code` | No | Language code to review. You fit pass am plenty times or as one value separated by spaces. E dey default to all translation languages wey dem discover. |
| `-r`, `--root-dir`, `--source` | No | Source root. E dey default to di current directory. |
| `--translations-dir`, `--output` | No | Translation output directory. E dey default to `translations` inside di source. |
| `--include` | No | Include source paths wey match dis glob. Repeat am for plenty patterns. |
| `--exclude` | No | Exclude source paths wey match dis glob. Repeat am for plenty patterns. |
| `--changed-from` | No | Git ref wey dem dey use to limit review to source files wey don change. |
| `--readme-only` | No | Review only di root `README.md` translation. |
| `--format` | No | Output format: `text`, `github`, or `json`. Default na `text`. |

`co-op-review` checks translations wey dey missing or stale, Markdown and notebook
structure, protected code literals, local links, prose blocks wey dey missing or repeated,
and English prose wey suspiciously remain unchanged. Completeness and untranslated
prose checks na deterministic heuristics; dem dey identify suspicious output but
dem no prove say di language quality good. Missing links and suspicious prose na warnings
by default; structure, freshness, missing blocks, and protected-literal problems
go make di command fail.

## co-op-translator-mcp

Run di Co-op Translator MCP server for agents, editors, and MCP-compatible clients.

```bash
co-op-translator-mcp
```

Di default transport na `stdio`. See di [MCP Server](mcp.md) guide for client configuration, tools, resources, and safety notes.

### Options

| Option | Required | Description |
| --- | --- | --- |
| `--transport` | No | MCP transport: `stdio`, `streamable-http`, abi `sse`. E default na `stdio`. |

## migrate-links

Reprocess translated Markdown files and update notebook links make dem point to translated notebooks wen dem dey available.

```bash
migrate-links -l "ko ja"
```

### Common examples

Preview link updates:

```bash
migrate-links -l "ko" --dry-run
```

Process all supported languages without confirmation:

```bash
migrate-links -l "all" -y
```

Only rewrite links wen translated notebooks dey:

```bash
migrate-links -l "ko" --no-fallback-to-original
```

### Options

| Option | Required | Description |
| --- | --- | --- |
| `-l`, `--language-codes` | Yes | Language codes wey space separate, or `"all"`. |
| `-r`, `--root-dir`, `--source` | No | Source root. E default na di current directory. |
| `--translations-dir`, `--output` | No | Translation output directory. E default na `translations` under di source. |
| `--include` | No | Include source paths wey match dis glob. Repeat am for plenty patterns. |
| `--exclude` | No | Exclude source paths wey match dis glob. Repeat am for plenty patterns. |
| `--image-dir` | No | Translated image directory wey dey relative to di root. E default na `translated_images`. |
| `--dry-run` | No | Show files wey go change without writing updates. |
| `--fallback-to-original`, `--no-fallback-to-original` | No | Use original notebook links wen translated notebooks no dey. E dey enabled by default. |
| `-d`, `--debug` | No | Enable debug logging. |
| `-s`, `--save-logs` | No | Save DEBUG-level logs under `<root-dir>/logs/`. |
| `-y`, `--yes`, `--non-interactive` | No | Auto-confirm prompts wen e dey process all languages. |

## Machine-readable schemas

All schema names get version. Dem fit add fields inside one
version; consumers suppose ignore fields wey dem no sabi.

- `co-op.translation.plan.v1` get `source`, `output`, `include`,
  `exclude`, `languages`, `new_files`, `outdated_files`, `current_files`,
  `estimated_words`, `estimated_tokens`, and `api_required`. Each file item
  get `file` and `language`. Multi-root API plans wrap individual plans inside
  `plans`.
- `co-op.translation.event.v1` na one JSON object for each NDJSON line. Every event
  get `schema`, `type`, `run_id`, and `timestamp`. E fit depend on `type`, e
  fit include `file`, `language`, `block`, `attempt`, stage progress, token
  and word estimates, or final `translated` and `failed` counts. Events no ever
  include credentials, provider secrets, prompts, or translated document
  contents.
- `co-op.translation.verification.v1` get di resolved root, source files,
  languages, status, issue counts, verification booleans, and issue records.
  Verification booleans check source freshness, Markdown structure,
  completeness heuristics, protected literals, and links.

## Exit codes

Commands wey automation use get dese process exit codes:

| Code | Meaning |
| ---: | --- |
| `0` | Success. |
| `1` | Validation findings, including verification report wey fail. |
| `2` | Partial translation failure after other files don complete. |
| `3` | Invalid configuration, paths, or provider setup wey dey required but miss. |
| `4` | Fatal execution failure. |

Successful files wey no change dey skipped with dia source hashes, so one
interrupted run fit resume file by file. E go try failed files again for di
next run. Persisted block-level resume state no dey available for now.

Markdown translation dey protect fenced, indented, and inline code before model
calls. E still dey protect HTTP(S) URLs, GitHub fragment destinations, Markdown
link and image destinations, and `href`/`src` HTML attributes. Human-readable
labels and prose still dey available for translation. Keep environment variable
names, commands, paths, product names, and programming identifiers inside code spans
or add explicit preservation rules with `--context-file`.

## Environment

Wen command need provider credentials, configure one of dese provider sets. `translate --dry-run` and `co-op-review` no need provider credentials:

```bash
# Azure OpenAI
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# Or OpenAI
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"

# Or Anthropic
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

Images default to [GPT-6.1 Terra on Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). To use separate OCR instead, configure Document Intelligence Read like dis.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

## Output layout

Dem dey write text translations under:

```text
translations/<language-code>/<original-path>
```

Dem dey write translated image output under:

```text
translated_images/<language-code>/<original-path>
```

For example, translating `README.md` and `docs/setup.md` into Korean go produce:

```text
translations/ko/README.md
translations/ko/docs/setup.md
```

## Copy-Paste CLI Examples

Translate Markdown into three languages:

```bash
translate -l "ko ja fr" -md
```

Translate notebooks only:

```bash
translate -l "zh-CN" -nb
```

Translate images only:

```bash
translate -l "pt-BR" -img
```

Preview Markdown translation without writing files:

```bash
translate -l "de es" -md --dry-run
```

Repair low-confidence Markdown translations:

```bash
evaluate -l "ko" -c 0.8
translate -l "ko" --fix -c 0.8 -md
```

Run CI-friendly Markdown translation:

```bash
translate -l "ko ja" -md -y -s
```

Review translated output:

```bash
co-op-review -l "ko ja"
```

Preview link migration:

```bash
migrate-links -l "ko" --dry-run
```
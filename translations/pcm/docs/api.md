# Python API

Dem export the stable public Python API from `co_op_translator.api`. Most integrations dey use one of these workflows:

| Scenario | Use am wen | Main APIs |
| --- | --- | --- |
| Translate single files or documents | Your application dey read source content, call Co-op Translator to translate am, and decide where to save the result. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Prepare content for host-agent translation | Your MCP host or application model go translate chunks, while Co-op Translator dey handle chunking and reconstruction. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Translate one whole repository | You want the Python API to work like the CLI and handle discovery, output paths, metadata, cleanup, and writes. | `run_translation` |

Most lower-level modules under `core`, `config`, `review`, and `utils` na implementation details wey these API entry points dey use.

MCP clients dey use the same public API through the [MCP Server](mcp.md). Use this page wen you dey call Python directly, and use the MCP guide wen you wan expose Co-op Translator to an agent or editor. If you dey choose between CLI, Python API, and MCP, start with [Choose Your Workflow](workflows.md).

## First-Time API Flow

Start here if you dey call Co-op Translator from Python code:

1. Set up an LLM provider as e dey described for [Configuration](configuration.md), unless na only Markdown or notebook chunks you dey prepare for host-agent translation.
2. Decide whether your application dey handle file I/O.
3. Use content APIs wen your application dey read and write single files.
4. Use `run_translation` wen Co-op Translator suppose process one repository like the CLI.
5. Use `run_review` after translation if you need deterministic checks for automation.

| Goal | API wey you go start with |
| --- | --- |
| Translate one Markdown string or file | `translate_markdown_content` |
| Translate one notebook payload | `translate_notebook_content` |
| Translate one image | `translate_image_content` |
| Make one host agent translate Markdown or notebook chunks | `start_markdown_agent_translation` or `start_notebook_agent_translation` |
| Rewrite translated links after you don choose output path | `rewrite_markdown_paths` or `rewrite_notebook_paths` |
| Translate one full repository | `run_translation` |
| Review translated output | `run_review` |

## Scenario 1: Translate Single Files or Documents

Use this workflow wen you don already get one file, editor buffer, notebook payload, MCP request, or custom pipeline input. Your code dey handle file I/O:

1. Read the source content.
2. Call one content translation API.
3. If you like, call one path rewriting API if you go write the translated content inside one project translation folder.
4. Save or return the result from your application.

The content translation APIs no dey run project discovery, write metadata, add disclaimers, or rewrite links by themselves.

### Markdown File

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

If the translated Markdown no go dey inside one Co-op Translator project layout, skip `rewrite_markdown_paths` and save the translated string directly.

### Notebook File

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

`translate_notebook_content` dey translate Markdown cells and keep non-Markdown cells as dem be. Path rewriting dey apply only to Markdown cells.

### Image File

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

`translate_image_content` dey read the source image and return one rendered `PIL.Image.Image`. E no dey write translated image metadata.

## Scenario 2: Translate One Whole Repository

Use this workflow wen you want the Python API to work like the `translate` CLI. `run_translation` e dey discover supported files, translate selected content types, rewrite paths, write output files, update metadata, and do translation maintenance tasks like cleanup.

`run_translation` na the recommended entry point to orchestrate projects. `translate_project` Dem export am as compatibility alias wey get the same behavior.

Translate Markdown files for the current repository into Korean and Japanese:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

Translate notebooks only from one specific project root:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

Preview how much translation work dey without writing files:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

Use clear source, output, discovery, and context settings for one agent run:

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

`source` and `output` na aliases for `root_dir` and `translations_dir`.
The shared path resolver dey automatically exclude any output directory wey dey inside
the source. Dem dey insert context string or UTF-8 context file after the
mandatory syntax-preservation rules and before the source content.

Translate text files at the same time within each translation stage:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` must be positive integer and e dey default to `1`. E dey limit active
file/language jobs, including outdated translations and languages wey get README only.
Images dey keep their existing concurrency, and roots and groups still dey run
one after the other. Choose one limit wey fit your provider quotas; this no be
one requests-per-minute rate limiter. Results dey remain linked to their input
file/language pair even when jobs finish out of order.

Record structured progress events for one integration:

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

Events dey use the versioned schema `co-op.translation.event.v1`. Integrations suppose
depend on stable fields like `type` and `stage_key`, no be on text wey people see for
console or `stage_label`. Every event get `schema`, `type`,
`run_id`, and `timestamp`; fields wey depend on event type include file and language,
retry block and attempt, stage progress, estimates, and final number of translated and
failed items. Events no dey contain provider credentials, prompts, or
translated document content.

Wen `plan_json_path` dey set, the plan dey use
`co-op.translation.plan.v1`. E dey record resolved paths, include and exclude
patterns, languages, new/outdated/current file-language pairs, estimates, and
whether e need provider access. One multi-root plan get one `plans`
array of records, one for each root.

Translate multiple content roots with one call:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

Write translations into output groups wey you specify:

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

Use one placeholder for each language if every language suppose get one nested subdirectory:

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

If none of `markdown`, `notebook`, or `images` dey set, the API go translate all supported types: Markdown, notebooks, and images.

<a id="configure-markdown-recovery-models"></a>

**Set Markdown recovery models**

Pass deployment names from the first Azure OpenAI resource wey you configure to choose
one primary model and one recovery model for one Python translation run.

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

If the primary deployment fail the chunk output checks two times, Co-op
Translator go use the recovery deployment once for that chunk. If the translator
don verify the beginning of the chunk, e go send only the part wey dey miss. The budget
dey apply to all files and groups for this run. Wen dem request multiple languages,
dem go share the budget equally, and dem go give any extra calls in
request order. If the number of languages pass the budget, every language
fit use one call as long as the run still get budget.

If link or code placement validation fail, the retry go translate editable
text fragments, put dem back together inside the original Markdown, then validate the
result. Wen dem set explicit Markdown model routing, validation dey keep the original
order of protected link and code markers on each line and reject any new
Markdown code wey appear outside those markers.

### Keep accepted human edits with one translation state provider

By default, Co-op Translator dey continue work one file at a time. E dey skip completed files wey get
matching source hashes, and e dey try failed files again for the next
run. Wen one Markdown source don change, e go generate the whole translated file again.
Dem no dey support saved block-level resume state for now. Hosted
integrations fit pass one `TranslationStateProvider` to keep human
edits inside source blocks wey no change.

The provider dey supply the last accepted source/and target pair, and e dey record every new
candidate. The integration dey responsible for accepting am—for example,
after dem merge one translation pull request:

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

For Markdown files wey get one valid accepted baseline, Co-op Translator dey line up
top-level Markdown blocks. Source blocks wey no change dey reuse the current translated
blocks, including edits people make; dem dey send changed or added source blocks
for translation; deleted source blocks dey remove. If alignment no clear,
the target structure don change, block translation no valid, or baseline no
dey available, Co-op Translator go safely fall back to the existing way of
translating the whole file.

This API dey store document translation state, no be translation memory for phrases or
segments across different documents. For now, e dey apply to Markdown project
translation. Notebook and image behavior no change. Passing `update=True`
still dey request full regeneration.

If e no fit translate one or more files, `run_translation` go raise one
`PartialTranslationError` after the project workflow finish instead of
saying the run succeed when output dey miss. The `translated`, `failed`,
and `errors` fields dey describe the partial result. Integrations suppose keep the
previous accepted translation state for files wey fail.

## Review Translated Output

`run_review` dey run deterministic translation checks without LLM or Vision credentials.

!!! note "Beta"
    `run_review` na beta deterministic review API. E no dey call model providers or write files, but checks and issue schemas fit change over time.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

After translation wey only cover README files, use the same scope for review:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` dey review only `README.md` under each source root wey you configure,
including custom `groups` and output directories. Other documents and nested
README files no dey included. If source README no dey, e go raise `ValueError`; if
translation checks fail, dem go raise `RuntimeError`.

Review only files wey change compared to one base ref and print GitHub-flavored output:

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

## API Examples You Fit Copy and Paste

Translate Markdown content without writing files:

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

Markdown translation dey protect fenced, indented, and inline code, HTTP(S) URLs,
GitHub fragment destinations, Markdown link and image destinations, and
`href`/`src` HTML attributes before e send text to the model. Visible link
labels, HTML text, and surrounding prose still dey translatable. Put environment
variable names, shell commands, file paths, and programming identifiers inside code
spans, or give clear instructions to preserve dem with `context` or
`context_file`.

Translate and rewrite Markdown links:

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

Translate one repository from Python:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

Translate multiple roots:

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

Keep glossary terms unchanged:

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

## Public Entry Points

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

## Content Translation APIs

Dem design content translation APIs for integrations wey don already get content for memory, like editor extension, MCP tool, notebook processor, or custom pipeline.

| Function | Input | Output | File I/O | Notes |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | No | Async. E dey translate Markdown content only. E no dey rewrite links, write metadata, or add disclaimers. |
| `translate_notebook_content` | Notebook JSON `str` or `dict` | Notebook JSON `str` | No | Async. E dey translate Markdown cells and keep non-Markdown cells as dem be. E no dey rewrite links, write metadata, or add disclaimers. |
| `translate_image_content` | Image path | `PIL.Image.Image` | E read only source image | E dey run synchronously. E dey extract and translate text for image, then return image wey don render. E no dey save translated image metadata. |

`translate_markdown_content` and `translate_notebook_content` dey accept optional `source_path` through their options. Dem dey pass the path as context give translator; callers still get responsibility to rewrite the path for their project after translation.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

You fit pass the same options as dictionaries too:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## Agent-Assisted Translation APIs

Agent-assisted APIs no dey call the configured LLM provider from Co-op Translator. Dem dey prepare Markdown or notebook chunks for host agent to translate, then rebuild the final content from translated chunks.

| Function | Wetin e do |
| --- | --- |
| `start_markdown_agent_translation` | Return Markdown job wey contain everything needed, including chunks, prompts, and reconstruction state. |
| `finish_markdown_agent_translation` | Rebuild Markdown from job and chunks wey host agent don translate. |
| `start_notebook_agent_translation` | Return notebook job wey get Markdown-cell chunks for host-agent translation. |
| `finish_notebook_agent_translation` | Rebuild notebook JSON while e dey preserve code cells, outputs, and metadata. |

Na mainly MCP hosts this workflow dey target. If you need production repository translation wey Co-op Translator dey manage provider calls, use `translate_markdown_content`, `translate_notebook_content`, or `run_translation`.

## Path Rewriting APIs

Path rewriting APIs no dey do translation. Dem dey update links and frontmatter paths after callers don know the source path, translated target path, and project layout.

| Function | Scope | Notes |
| --- | --- | --- |
| `rewrite_markdown_paths` | Markdown body and frontmatter | E dey rewrite Markdown links and supported frontmatter path fields for translated target. |
| `rewrite_notebook_paths` | Markdown cells for notebook JSON | E dey apply Markdown path rewriting to each Markdown cell and leave non-Markdown cells as dem be. |

The `policy` argument fit be dictionary wey get these fields:

| Field | Required | Wetin e do |
| --- | --- | --- |
| `language_code` | Yes | Target language code, like `"ko"` or `"pt-BR"`. |
| `root_dir` | No | Source project root. E dey use `"."`. |
| `translations_dir` | No | Text translation output directory. E dey use `translations` inside `root_dir`. |
| `translated_images_dir` | No | Translated image output directory. E dey use `translated_images` inside `root_dir`. |
| `translation_types` | No | Translation types wey dem enable. By default, na Markdown, notebooks, and images. |
| `lang_subdir` | No | Optional subdirectory wey dey inside each language folder. |

## Project Translation Parameters

| Parameter | Type | Default | Wetin e do |
| --- | --- | --- | --- |
| `language_codes` | `str` | Required | Target language codes wey space separate, like `"ko ja fr"`, or `"all"`. Dem dey change alias codes to canonical BCP 47 values. |
| `root_dir` | `str` | `"."` | Project root for one translation target. E no count when `root_dirs` or `groups` dem don provide. |
| `source` | `str \| Path \| None` | `None` | Alias for `root_dir` for one translation target. |
| `update` | `bool` | `False` | Delete and create translations again for the selected languages. |
| `images` | `bool` | `False` | Include image translation wey use the [configured provider](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Include Markdown translation. |
| `notebook` | `bool` | `False` | Include Jupyter notebook translation. |
| `debug` | `bool` | `False` | Enable debug logging. |
| `save_logs` | `bool` | `False` | Save DEBUG-level log files inside the root `logs/` directory. |
| `yes` | `bool` | `True` | Automatically confirm prompts for programmatic and CI use. |
| `add_disclaimer` | `bool` | `False` | Add machine translation disclaimers to translated Markdown and notebooks. |
| `translations_dir` | `str \| None` | `None` | Custom text translation output directory. Relative paths dey resolve based on each root. |
| `output` | `str \| Path \| None` | `None` | Alias for `translations_dir`. |
| `image_dir` | `str \| None` | `None` | Custom translated image output directory. Relative paths dey resolve based on each root. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Multiple roots wey dey share the same output settings. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Explicit `(root_dir, translations_dir)` pairs. E get priority pass `root_dirs`. |
| `repo_url` | `str \| None` | `None` | Repository URL wey dem dey use when rendering README language table guidance. |
| `glossaries` | `Iterable[str] \| None` | `None` | Glossary terms to preserve during translation. Dem dey normalize duplicates and blank terms. |
| `dry_run` | `bool` | `False` | Estimate translation volume and preview migration behaviour without writing files. |
| `concurrency` | `int` | `1` | Maximum number of simultaneous text file/language translations inside each stage. E must be positive integer; e no dey change image concurrency. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Optional Azure deployment names and budget for all run, for Markdown chunk recovery. |
| `include` | `Iterable[str] \| None` | `None` | Include source paths wey match any supplied glob. |
| `exclude` | `Iterable[str] \| None` | `None` | Exclude source paths wey match any supplied glob. Dem always dey exclude resolved output tree if e dey inside source. |
| `context` | `str \| None` | `None` | Terminology and style guidance wey dem apply after mandatory syntax rules. |
| `context_file` | `str \| Path \| None` | `None` | UTF-8 file wey get translation context. When `context` dem set am too, dem dey add the file content after am. |
| `progress_callback` | `Callable \| None` | `None` | E dey receive `co-op.translation.event.v1` objects. |
| `json_events_path` | `str \| Path \| None` | `None` | E dey write progress events as NDJSON. Dem no dey use am during dry run. |
| `plan_json_path` | `str \| Path \| None` | `None` | E dey write `co-op.translation.plan.v1` plan, even during dry run. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | Optional adapter wey dey keep accepted baseline and candidate for incremental Markdown updates. If you no include am, e go keep the existing full-file behaviour. |

## Review Parameters

`run_review` intentionally dey mirror the `run_translation` signature where e possible, so automation fit switch between translation and review workflows with small branching.

| Parameter | Type | Default | Wetin e do |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | Target language folders to review. E dey accept space-separated strings and iterables. `"all"` dey review every translation language wey e discover. |
| `root_dir` | `str` | `"."` | Project root for one review target. E no count when `root_dirs` or `groups` dem don provide. |
| `markdown` | `bool` | `False` | Include Markdown and MDX source files. |
| `notebook` | `bool` | `False` | Include Jupyter notebook source files. |
| `images` | `bool` | `False` | Dem reserve am to match translation options. Dem dey check image link references from Markdown. |
| `translations_dir` | `str \| None` | `None` | Custom text translation output directory. Relative paths dey resolve based on each root. |
| `include` | `Iterable[str] \| None` | `None` | Include source paths wey match any supplied glob. |
| `exclude` | `Iterable[str] \| None` | `None` | Exclude source paths wey match any supplied glob. Dem dey automatically exclude nested output tree. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Multiple roots wey dey share the same output settings. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Explicit `(root_dir, translations_dir)` pairs. E get priority pass `root_dirs`. |
| `changed_from` | `str \| None` | `None` | Git ref wey dem dey use to limit review to source files wey change. |
| `readme_only` | `bool` | `False` | Review only `README.md` inside each source root. If source README no dey, e go raise `ValueError`. |
| `output_format` | `str` | `"text"` | Review output format. E fit be `"text"`, `"github"`, and `"json"`. |
| `fail_on_warnings` | `bool` | `False` | Treat warnings as failures along with errors. |
| `debug` | `bool` | `False` | Enable debug logging. |
| `save_logs` | `bool` | `False` | Save DEBUG-level log files inside the root `logs/` directory. |

If dem no set any of `markdown`, `notebook`, or `images` the API go review Markdown, notebooks, and image link references where e apply. Review no dey call LLM provider and no need API keys.

JSON review output dey use `co-op.translation.verification.v1`. E dey report
resolved source files and languages, status and issue counts, plus true-or-false values for
source freshness, Markdown structure, apparent completeness, protected
literals, and links, followed by structured issue records. Detection for missing blocks,
duplicate blocks, and suspicious untranslated prose dey use deterministic
heuristics. These checks dey flag possible damage or omissions; dem no dey measure
language correctness or style quality.

## Configuration Requirements

Provider-backed translation APIs need provider configuration before dem fit translate:

- Markdown and notebook translation need LLM provider. Configure Azure OpenAI, OpenAI, or Anthropic.
- Image translation dey use the [configured image provider](configuration.md#azure-ai-vision).
- `run_translation` dey run small connectivity checks before project translation start.
- Agent-assisted `start_*_agent_translation` and `finish_*_agent_translation` APIs no dey call Co-op Translator LLM providers. The host application or MCP agent dey translate the prepared chunks.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, and `run_review` na deterministic, and dem no need provider credentials.

Required Azure OpenAI variables:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Required OpenAI variables:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

Required Anthropic variables:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` and `ANTHROPIC_MAX_TOKENS` no be required. Microsoft Agent Framework na the default model client for all providers starting from Co-op Translator 0.22.0. You still fit choose Semantic Kernel temporarily with `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, but if you do so e go show deprecation warning; see [configuration](configuration.md#model-client-backend) for the removal plan wey dem go roll out in stages.

By default, images dey use [GPT-6.1 Terra on Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). If you wan use separate OCR instead, configure Document Intelligence Read like this.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` e dey deterministic and no need LLM or Azure AI Vision configuration.

## Notes About How E Dey Work

- Content translation APIs dey keep translation separate from project path rewriting. Call `rewrite_markdown_paths` or `rewrite_notebook_paths` clearly when translated content need project-relative links adjusted for a target location.
- Project orchestration APIs dey add project behavior around content translation, including file discovery, writes, path rewriting, metadata, cleanup, and optional disclaimers.
- `run_translation` e dey print progress and estimate summaries through the same Rich-backed reporter wey CLI dey use. Non-interactive output go use plain text instead.
- `dry_run=True` e dey calculate estimates using virtual README updates, but e no dey write the README or translation files.
- `groups` dem dey process one after another. E dey print one total estimate before work start.
- When dem select image translation, missing Vision configuration go cause error before translation start.
- E dey detect existing alias-based language folders and fit migrate dem to canonical language folder names as part of the run.
- `run_review` e dey fail if translated files dey missing, translation metadata dey missing or don stale, Markdown frontmatter dey malformed/code fences, or translated notebook JSON no valid.
- `run_review` e dey report missing local Markdown and image link targets as warnings by default.

## Internal Call Path

The API dey hand over work to the same core implementation wey CLI dey use:

Translation:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, or `translate_image_content` for translation wey happen in memory.
2. `co_op_translator.api.translation.rewrite_markdown_paths` or `rewrite_notebook_paths` for path post-processing wey dem request directly.
3. `co_op_translator.api.translation.run_translation` for full project orchestration.
4. `co_op_translator.config.Config`, `LLMConfig`, and `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Project translation mixins wey focus on Markdown, notebooks, and images.
8. Markdown, notebook, text, and image translators under `co_op_translator.core`.

Review:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. Deterministic checks under `co_op_translator.review.checks`

The classes wey follow dey useful for maintainers, but dem no dey export as stable API for the package level.

| Class | Module | Wetin E Dey Do |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | E dey coordinate translation for project level, directory management, metadata normalization for each language, and handover to Markdown, notebook, and image translators. |
| `TranslationManager` | `co_op_translator.core.project.translation` | E dey do the async file processing work for Markdown, notebooks, images, stale detection, and translation metadata updates. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | E dey coordinate Markdown file reads, content translation, path rewriting, metadata, disclaimers, and writes. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | E dey coordinate notebook file reads, Markdown-cell translation, path rewriting, metadata, disclaimers, and writes. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | E dey coordinate source image discovery, image translation, output paths, metadata, and writes. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | E dey find translated Markdown pairs, check translation quality, and read confidence metadata for low-confidence repair workflows. |
| `ReviewRunner` | `co_op_translator.review.runner` | E dey coordinate deterministic review checks across source files, target languages, and configured translation roots. |
| `ReviewTarget` | `co_op_translator.review.targets` | E dey describe one source root and the translation output directory wey dem review for that root. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | E dey detect legacy alias language folders and prepare plans to migrate dem to canonical BCP 47 folders. |
| `Config` | `co_op_translator.config.base_config` | E dey load `.env` files and check whether required LLM and optional Vision providers don configure. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | E dey auto-detect Azure OpenAI, OpenAI, or Anthropic, validate required environment variables, and run provider connectivity checks. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | E dey detect the selected image provider and run connectivity checks for image translation. |
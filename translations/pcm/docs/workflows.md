# Choose how you wan work

You fit use Co-op Translator for three ways: CLI, Python API, and MCP server. Dem all get the same translation abilities, but each one fit different kind work.

Use dis page when you dey decide where to start.

**If you dey edit translations by hand:** the default CLI and Actions workflows go translate changed source files all over again, so dem fit overwrite the wording wey you put for those files. Check the diff before you accept any update. If you want Markdown block-level preservation for edits wey you don accept, use the optional [Python API translation state provider](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Quick Decision

| If you wan... | Use | Start here |
| --- | --- | --- |
| Translate or review repository from terminal | CLI | [CLI Reference](cli.md) |
| Add translation to Python script, service, notebook, or CI job | Python API | [Python API](api.md) |
| Make AI agent translate or sync repository documentation | Agent skill | [AI agent workflow](agents.md) |
| Make editor or MCP-compatible client call translation tools | MCP Server | [MCP Server](mcp.md) |
| Translate one Markdown document, notebook, or image wey your app don already load | Python API or MCP Server | [Python API](api.md) or [MCP Server](mcp.md) |
| Translate whole repository with standard output folders and metadata | CLI or `run_translation` | [CLI Reference](cli.md) or [Python API](api.md) |

## Use CLI when

Choose CLI when person or CI job dey control repository translation from shell.

CLI na the most direct way if you want Co-op Translator find project files, create translated outputs, keep the project layout, update metadata, and run review commands.

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

Dis example dey translate Markdown and notebooks. Add `-img` only after you don set up [an image provider](configuration.md#azure-ai-vision). If na your first run and you only dey translate Markdown, follow [Your first translation](first-translation.md).

E good for:

- You dey translate repository from your terminal.
- You want command wey you fit repeat for CI or release workflows.
- You want built-in project discovery, output paths, metadata, cleanup, and review.
- You prefer command interface instead of writing Python code.

## Use Python API when

Choose Python API when your own code suppose control the workflow.

API dey useful for applications, automation scripts, notebooks, services, and custom pipelines. E allow you call low-level content translation APIs for individual files, or run the same repository-level orchestration wey CLI dey use.

Translate one Markdown document and choose where to save am:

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

Run repository translation from Python:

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

E good for:

- Your application don already read files, buffers, notebooks, or image bytes.
- You need custom validation, storage, logging, retries, or approval flows.
- You want translate one document, notebook, or image without processing the whole repository.
- You want repository translation, but from Python automation instead of shell command.

## Use MCP Server when

Choose MCP server when agent, editor, or MCP-compatible client suppose call Co-op Translator tools.

For normal local setup, user no need to keep server dey run by hand. The MCP client go start `co-op-translator-mcp` through `stdio` when e need the tools.

Examples of user requests wey agent fit handle:

- "Translate dis Markdown file to Korean and make sure the links remain correct."
- "Translate dis Markdown file to Korean with agent-assisted MCP workflow, using your own model for the translated chunks."
- "Translate dis notebook to Korean, keep code cells as dem be, and use Co-op Translator MCP to rebuild the notebook."
- "Translate the text inside dis image to Japanese and save the result."
- "Dry-run repository translation to Spanish and tell me wetin go change."
- "Check whether the Korean translation output dey up to date."

For Markdown and notebooks, MCP fit work for two modes:

| Mode | Use am when | Main tools |
| --- | --- | --- |
| Agent-assisted | MCP host agent suppose translate chunks with its own model, without Co-op Translator LLM provider credentials. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Provider-backed | Co-op Translator suppose call Azure OpenAI, OpenAI, or Anthropic directly. | `translate_markdown_content`, `translate_notebook_content` |

MCP provider-backed Markdown tool call format:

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

MCP image tool call format:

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

By default, repository translation through MCP na dry-run:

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

E good for:

- You want translation workflows with everyday language inside agent or editor.
- You want Markdown or notebook translation where host agent model dey translate prepared chunks.
- You want the agent translate selected content instead of the whole repository.
- You want approval step before writes across the whole repository.
- You want one interface wey get tools for Markdown, notebook, image, review, and path rewriting.

## How Dem Work Together

CLI na the best default for people wey dey translate repositories. Python API dey best when your code dey control the workflow. MCP server dey best when agent or editor dey control the workflow.

All three ways use the same public Co-op Translator API, so you fit start with CLI, automate with Python later, and make the same abilities available to MCP clients when you need agent-driven workflows.
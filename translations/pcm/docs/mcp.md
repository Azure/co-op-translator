# MCP Server

Co-op Translator get one Model Context Protocol server wey agents, editors, and MCP-compatible clients fit use.

For default local setup, users no need make separate server dey run by hand. Dem go configure their MCP client, and the client go start `co-op-translator-mcp` automatically ova `stdio` wen e need Co-op Translator tools.

If you dey choose between CLI, Python API, and MCP, start with [Choose Your Workflow](workflows.md).

Use MCP wen agent or editor suppose call Co-op Translator direct:

| Wetín user wan do | MCP tools |
| --- | --- |
| Translate one Markdown document, notebook, or image | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| Translate Markdown or notebook content wit host agent model | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Change translated Markdown or notebook links after you don choose output path | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Translate complete repository like CLI | `run_translation`, `translate_project` |
| Check translated output witout LLM credentials | `run_review` |
| Check available capabilities and environment status | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

MCP server dey use the same public Python API wey dem document for [Python API](api.md). Tools wey use providers dey use the same configured providers as CLI and Python API. Agent-assisted tools dey prepare chunks make MCP host agent translate, then dem dey use Co-op Translator rebuild the final Markdown or notebook.

## Step 1: Install and Configure Co-op Translator

Install Co-op Translator for the Python environment wey your MCP client go use:

```bash
pip install co-op-translator
```

For local development from this repository, install the package for editable mode:

```bash
pip install -e .
```

Choose the translation mode wey your MCP client go use:

| Mode | Wetin to use am for | Credentials |
| --- | --- | --- |
| Provider-backed | Co-op Translator dey call `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, or `run_translation`. | Translation need Azure OpenAI, OpenAI, or Anthropic. Image translation still need image provider. |
| Agent-assisted | MCP host agent dey translate chunks wey `start_markdown_agent_translation` or `start_notebook_agent_translation`. | No Co-op Translator LLM provider credentials dey required for Markdown or notebook chunks. Agent-assisted mode never cover image translation yet. |

If na Markdown or notebook translation inside agent like Codex or Claude Code you dey start with, start with agent-assisted mode. Use provider-backed mode if you want make Co-op Translator call your configured providers, if you dey translate images, or if you dey run repository-level translation like CLI.

Configure one provider for provider-backed workflows:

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

Images dey use [GPT-6.1 Terra on Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai)by default. If you wan use separate OCR instead, configure Document Intelligence Read as follows.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! note
    Agent-assisted mode dey cover Markdown and notebook Markdown cells for now. Image translation still dey use provider-backed image pipeline wit the image provider wey you select.

## Step 2: Configure Your MCP Client

For normal local `stdio` setup, add Co-op Translator to your MCP client configuration. The client go start and stop the process automatically.

Configuration for installed package:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "co-op-translator-mcp",
      "args": []
    }
  }
}
```

Configuration for source checkout on Windows:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "C:\\Users\\you\\dev\\co-op-translator\\.venv\\Scripts\\python.exe",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "C:\\Users\\you\\dev\\co-op-translator"
    }
  }
}
```

Configuration for source checkout on macOS or Linux:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "/Users/you/dev/co-op-translator/.venv/bin/python",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "/Users/you/dev/co-op-translator"
    }
  }
}
```

After you change MCP client configuration, restart or reload the client make e fit discover the new server.

## Step 3: Verify the Server in the Client

Ask MCP client make e list available tools, or call one of the read-only helpers first:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

Useful first checks:

| Tool | Wetin to check |
| --- | --- |
| `get_api_overview` | E confirm say server dey reachable and show available workflows. |
| `list_supported_languages` | E confirm say dem fit load packaged language data. |
| `get_configuration_status` | E confirm say LLM and Vision providers dey available witout showing secret values. |

## Step 4: Choose a Workflow

### Translate Individual Files or Documents

Use provider-backed content tools wen MCP client already get document content or image path and Co-op Translator suppose call the configured translation providers.

For Markdown:

1. Call `translate_markdown_content` wit `document`, `language_code`, and optionally `source_path`.
2. If dem go write the translated result inside Co-op Translator output layout, call `rewrite_markdown_paths`.
3. Make the client write or return the final `content`.

For notebooks:

1. Call `translate_notebook_content` wit notebook JSON and `language_code`.
2. Call `rewrite_notebook_paths` if dem need adjust translated notebook links to fit target path.
3. Write or return the final notebook JSON.

For images:

1. Call `translate_image_content` wit `image_path`, `language_code`, and optional `root_dir` or `fast_mode`.
2. Read the returned `data_base64` and `mime_type`.
3. If dem provide `output_path` , dem go still save the translated image to that path.

The content tools no dey do project discovery, metadata updates, disclaimers, or automatic path rewriting. If you want the host agent to translate Markdown or notebook chunks witout Co-op Translator LLM provider credentials, use the agent-assisted workflow wey dey below.

### Translate with the Host Agent Model

Use agent-assisted tools if you want MCP host agent, like coding assistant, to produce the translated text instead of configuring LLM provider for Co-op Translator.

For chat-based MCP client, normally you no need write tool JSON by yourself. Ask the agent to use agent-assisted workflow:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

For notebooks, use the same pattern:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

If your MCP client support server prompts, use `agent_assisted_markdown_translation_prompt` make the client load the same workflow instructions.

For Markdown:

1. Call `start_markdown_agent_translation` wit `document`, `language_code`, and optionally `source_path`.
2. Translate each returned chunk with the host agent by following the chunk `prompt`.
3. Call `finish_markdown_agent_translation` wit the original `job` and translated chunks using `chunk_id` and `translated_text`.
4. If dem go write the content to translated target path, call `rewrite_markdown_paths`.

For notebooks:

1. Call `start_notebook_agent_translation` wit notebook JSON and `language_code`.
2. Translate each returned chunk with the host agent.
3. Call `finish_notebook_agent_translation` wit the original `job` and translated chunks.
4. Call `rewrite_notebook_paths` if dem need adjust translated notebook links to target path.

Agent-assisted tools no dey call the configured LLM provider from Co-op Translator. Na the host agent dey responsible to translate the returned chunks. Co-op Translator dey handle Markdown chunking, placeholder preservation, frontmatter reconstruction, notebook cell replacement, and post-translation normalization.

### Translate an Entire Repository

Use `run_translation` wen user want make Co-op Translator work like `translate` CLI.

Repository translation dey use `dry_run=true` by default, so agent fit check the scope before file changes:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

The `run_translation` result get one `events` array wit versioned
`co-op.translation.event.v1` progress events. MCP clients suppose use fields like
such `type`, `stage_key`, `completed`, `total`, and `current_path` instead of
parsing captured console text. Pass `json_events_path` to write those events
to an NDJSON file too.

To allow writes, caller must set both `dry_run=false` and `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` dey available as compatibility alias for `run_translation`.

### Review Translated Output

Use `run_review` for checks wey dey give the same result every time and no need LLM or Vision credentials:

!!! note "Beta"
    MCP get the beta `run_review` API. E safe for read-only review workflows, but review checks and issue schemas fit change over time.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

The result get captured text output and structured review summary wen e dey available.

## Manual Server Runs

Manual runs na mostly for debugging or transports wey dey behave like long-running servers.

Debug the default stdio server:

```bash
co-op-translator-mcp
```

Run am from source checkout:

```bash
python -m co_op_translator.mcp.server
```

Run long-lived HTTP or SSE server:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

For local editor and agent integrations, e better make you use the client-managed `stdio` configuration for Step 2.

## Tools

| Tool | Wetin e do | E dey write files |
| --- | --- | --- |
| `translate_markdown_content` | Translate one Markdown string. | No |
| `translate_notebook_content` | Translate Markdown cells inside notebook JSON. | No |
| `translate_image_content` | Translate text inside one image and return base64 image data. | Optional; na only if `output_path` dem provide |
| `start_markdown_agent_translation` | Prepare Markdown chunks for host agent to translate witout Co-op Translator LLM credentials. | No |
| `finish_markdown_agent_translation` | Rebuild Markdown from chunks wey host agent don translate. | No |
| `start_notebook_agent_translation` | Prepare notebook Markdown-cell chunks for host agent to translate. | No |
| `finish_notebook_agent_translation` | Rebuild notebook JSON from chunks wey host agent don translate. | No |
| `rewrite_markdown_paths` | Rewrite paths inside Markdown body and frontmatter to fit translated target. | No |
| `rewrite_notebook_paths` | Rewrite paths inside notebook Markdown cells. | No |
| `run_translation` | Run translation for the whole project like CLI. | Yes if `dry_run=false` and `confirm_write=true` |
| `translate_project` | Compatibility alias for `run_translation`. | Yes if `dry_run=false` and `confirm_write=true` |
| `run_review` | Run review checks wey dey give the same result every time. | No |
| `get_configuration_status` | Show configured LLM and Vision providers without showing secrets. | No |
| `list_supported_languages` | List supported target language codes. | No |
| `get_api_overview` | Describe available MCP workflows and tools. | No |

## Resources

| Resource URI | Wetin e do |
| --- | --- |
| `co-op://api` | JSON overview of workflows and tools. |
| `co-op://supported-languages` | JSON list of supported language codes. |
| `co-op://configuration` | JSON summary of available providers witout secrets. |

## Prompts

| Prompt | Wetin e do |
| --- | --- |
| `translate_markdown_document_prompt` | Guide MCP client through content translation plus optional path rewriting. |
| `agent_assisted_markdown_translation_prompt` | Guide MCP client through Markdown translation by host agent witout Co-op Translator LLM provider credentials. |
| `translate_repository_prompt` | Guide MCP client through repository translation wey start with dry-run. |

## Copy-Paste Examples

Translate Markdown content:

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Hello\n\nWelcome to the course.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

Rewrite translated Markdown links:

```json
{
  "tool": "rewrite_markdown_paths",
  "arguments": {
    "content": "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
    "source_path": "docs/guide.md",
    "target_path": "translations/ko/docs/guide.md",
    "policy": {
      "language_code": "ko",
      "root_dir": ".",
      "translations_dir": "translations",
      "translated_images_dir": "translated_images",
      "translation_types": ["markdown", "images"]
    }
  }
}
```

Translate Markdown wit host agent model:

```json
{
  "tool": "start_markdown_agent_translation",
  "arguments": {
    "document": "# Hello\n\nUse `pip install` to get started.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

After host agent don translate each returned chunk, finish the work wit the full `job` object wey `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

Preview repository translation:

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": "ko",
    "root_dir": ".",
    "markdown": true,
    "dry_run": true
  }
}
```

## Troubleshooting

| Problem | Wetin to try |
| --- | --- |
| MCP client no fit find `co-op-translator-mcp`. | Use the absolute Python executable path and `["-m", "co_op_translator.mcp.server"]` source checkout configuration. |
| Server dey listed but translation dey fail. | Call `get_configuration_status` and confirm say LLM provider dey available. |
| You want translate Markdown or notebook witout provider credentials. | Use `start_markdown_agent_translation` / `finish_markdown_agent_translation` or the notebook equivalents so host agent go translate the chunks. |
| Image translation dey fail. | Check the selected image provider credentials and call `get_configuration_status`. |
| Repository translation no dey write files. | Set `dry_run=false` and `confirm_write=true` only after user don clearly approve. |
| Changes to client config no dey show. | Restart or reload the MCP client. |

## Safety Notes

- MCP tool calls dey controlled by the host application model, so repository translation dey use dry-run by default.
- Translating the whole repository fit create, update, or remove plenty files. Require clear approval from the user before setting `confirm_write=true`.
- The configuration status tool no dey ever return API keys, endpoints, or other secret values.
- Image translation dey return base64 image data. Big images fit produce big tool responses.
- Tools wey agent assist dey return source chunks and prompts to the MCP host. Use dem only with content wey the user no mind sending to that host agent model.
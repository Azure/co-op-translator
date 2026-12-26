# MCP 服务器

Co-op Translator 为代理、编辑器和兼容 MCP 的客户端提供了一个模型上下文协议服务器。

对于默认的本地设置，用户无需手动单独运行服务器。他们只需配置 MCP 客户端，客户端便会在需要使用 Co-op Translator 工具时 `co-op-translator-mcp` 自动通过 `stdio` 启动。

如果你正在 CLI、Python API 和 MCP 之间做选择，请先从 [选择你的工作流](workflows.md).

当代理或编辑器需要直接调用 Co-op Translator 时，请使用 MCP：

| 用户目标 | MCP 工具 |
| --- | --- |
| 翻译一份 Markdown 文档、笔记本或图像 | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| 使用宿主代理模型翻译 Markdown 或笔记本内容 | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| 选择输出路径后，重写已翻译的 Markdown 或笔记本链接 | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| 像使用 CLI 一样翻译整个代码仓库 | `run_translation`, `translate_project` |
| 在没有 LLM 凭据的情况下审阅已翻译的输出 | `run_review` |
| 检查功能和环境状态 | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

MCP 服务器封装了在以下文档中介绍的同一公开 Python API： [Python API](api.md)。由提供商支持的工具使用与 CLI 和 Python API 相同的已配置提供商。代理辅助工具会准备分块，供 MCP 宿主代理翻译，然后使用 Co-op Translator 重建最终的 Markdown 或笔记本。

## 第 1 步：安装并配置 Co-op Translator

在 MCP 客户端将使用的 Python 环境中安装 Co-op Translator：

```bash
pip install co-op-translator
```

若要在此代码仓库中进行本地开发，请以可编辑模式安装软件包：

```bash
pip install -e .
```

选择 MCP 客户端将使用的翻译模式：

| 模式 | 适用场景 | 凭据 |
| --- | --- | --- |
| 由提供商支持 | Co-op Translator 调用 `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`或 `run_translation`. | 翻译需要 Azure OpenAI、OpenAI 或 Anthropic。图像翻译还需要图像提供商。 |
| 代理辅助 | MCP 宿主代理负责翻译由 `start_markdown_agent_translation` 或 `start_notebook_agent_translation`. | 返回的分块。Markdown 或笔记本分块无需 Co-op Translator 的 LLM 提供商凭据。代理辅助模式目前尚不支持图像翻译。 |

如果你要从在 Codex 或 Claude Code 等代理中翻译 Markdown 或笔记本开始，请先使用代理辅助模式。当你希望 Co-op Translator 自行调用已配置的提供商、翻译图像或像 CLI 一样进行代码仓库级翻译时，请使用由提供商支持的模式。

为由提供商支持的工作流配置一个提供商：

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

图像默认使用 [Azure OpenAI 上的 GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)。若要改用单独的 OCR，请按如下方式配置 Document Intelligence Read。

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! 注意
    代理辅助模式目前支持 Markdown 和笔记本 Markdown 单元格。图像翻译仍使用由提供商支持的图像处理流程，并采用所选的图像提供商。

## 第 2 步：配置 MCP 客户端

对于常规的本地 `stdio` 设置，请在 MCP 客户端配置中添加 Co-op Translator。客户端会自动启动和停止该进程。

已安装软件包的配置：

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

Windows 上源代码检出的配置：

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

macOS 或 Linux 上源代码检出的配置：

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

更改 MCP 客户端配置后，请重启或重新加载客户端，以便发现新服务器。

## 第 3 步：在客户端中验证服务器

让 MCP 客户端列出可用工具，或先调用一个只读辅助工具：

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

推荐的初步检查：

| 工具 | 检查内容 |
| --- | --- |
| `get_api_overview` | 确认服务器可访问并显示可用工作流。 |
| `list_supported_languages` | 确认可以加载打包的语言数据。 |
| `get_configuration_status` | 确认 LLM 和 Vision 提供商是否可用，且不会泄露机密值。 |

## 第 4 步：选择工作流

### 翻译单个文件或文档

当 MCP 客户端已有文档内容或图像路径，并且需要 Co-op Translator 调用已配置的翻译提供商时，请使用由提供商支持的内容工具。

对于 Markdown：

1. 调用 `translate_markdown_content` 并提供 `document`, `language_code`，还可选择提供 `source_path`.
2. 如果要将翻译结果写入 Co-op Translator 输出布局，请调用 `rewrite_markdown_paths`.
3. 让客户端写入或返回最终的 `content`.

对于笔记本：

1. 调用 `translate_notebook_content` 并提供笔记本 JSON 和 `language_code`.
2. 如果需要根据目标路径调整已翻译笔记本中的链接，请调用 `rewrite_notebook_paths` 。
3. 写入或返回最终的笔记本 JSON。

对于图像：

1. 调用 `translate_image_content` 并提供 `image_path`, `language_code`，还可选择提供 `root_dir` 或 `fast_mode`.
2. 读取返回的 `data_base64` 和 `mime_type`.
3. 如果提供了 `output_path` ，已翻译的图像也会保存到该路径。

内容工具不会执行项目发现、元数据更新、免责声明添加或自动路径重写。如果你希望宿主代理在没有 Co-op Translator 的 LLM 提供商凭据时翻译 Markdown 或笔记本分块，请使用下面的代理辅助工作流。

### 使用宿主代理模型进行翻译

如果你希望 MCP 宿主代理（例如编程助手）生成译文，而不是为 Co-op Translator 配置 LLM 提供商，请使用代理辅助工具。

在基于聊天的 MCP 客户端中，通常无需自行编写工具 JSON。请让代理使用代理辅助工作流：

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

笔记本也可采用相同方式：

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

如果 MCP 客户端支持服务器提示，请使用 `agent_assisted_markdown_translation_prompt` 让客户端加载相同的工作流说明。

对于 Markdown：

1. 调用 `start_markdown_agent_translation` 并提供 `document`, `language_code`，还可选择提供 `source_path`.
2. 由宿主代理按照分块 `prompt`.
3. 逐一翻译返回的分块。调用 `finish_markdown_agent_translation` 并提供原始的 `job` 以及使用 `chunk_id` 翻译后的分块。 `translated_text`.
4. 如果要将内容写入翻译后的目标路径，请调用 `rewrite_markdown_paths`.

对于笔记本：

1. 调用 `start_notebook_agent_translation` 并提供笔记本 JSON 和 `language_code`.
2. 由宿主代理翻译返回的每个分块。
3. 调用 `finish_notebook_agent_translation` 并提供原始的 `job` 以及翻译后的分块。
4. 如果需要根据目标路径调整已翻译笔记本中的链接，请调用 `rewrite_notebook_paths` 。

代理辅助工具不会通过 Co-op Translator 调用已配置的 LLM 提供商。宿主代理负责翻译返回的分块。Co-op Translator 负责 Markdown 分块、占位符保留、frontmatter 重建、笔记本单元格替换和翻译后规范化。

### 翻译整个代码仓库

当用户希望 Co-op Translator 的行为与 `run_translation` CLI 类似时，请使用 `translate` 。

代码仓库翻译默认采用 `dry_run=true` 模式，以便代理在修改文件前检查范围：

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

返回结果 `run_translation` 包含一个 `events` 数组，其中包含带版本号的
`co-op.translation.event.v1` 进度事件。MCP 客户端应使用诸如
、 `type`, `stage_key`, `completed`, `total`和 `current_path` 等字段，而不是
解析捕获的控制台文本。传入 `json_events_path` 还会将这些事件写入
NDJSON 文件。

如需允许写入，调用方必须同时设置 `dry_run=false` 和 `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` 是 `run_translation`.

### 的兼容性别名

。 `run_review` 审阅已翻译的输出

!!! 对于无需 LLM 或 Vision 凭据的确定性检查，请使用
    。MCP 提供 beta `run_review` API。它适用于只读审阅工作流，但审阅检查和问题架构可能会发生变化。

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

如果可用，结果会包含捕获的文本输出和结构化的审阅摘要。

## 手动运行服务器

手动运行主要用于调试，或用于表现为长期运行服务器的传输方式。

调试默认的 stdio 服务器：

```bash
co-op-translator-mcp
```

从源代码检出目录运行：

```bash
python -m co_op_translator.mcp.server
```

运行长期运行的 HTTP 或 SSE 服务器：

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

对于本地编辑器和代理集成，优先采用客户端管理的 `stdio` 配置（见第 2 步）。

## 工具

| 工具 | 用途 | 写入文件 |
| --- | --- | --- |
| `translate_markdown_content` | 翻译 Markdown 字符串。 | 否 |
| `translate_notebook_content` | 翻译笔记本 JSON 中的 Markdown 单元格。 | 否 |
| `translate_image_content` | 翻译单张图像中的文本并返回 base64 图像数据。 | 可选，仅当提供 `output_path` 时 |
| `start_markdown_agent_translation` | 准备 Markdown 分块，供宿主代理在无需 Co-op Translator 的 LLM 凭据时翻译。 | 否 |
| `finish_markdown_agent_translation` | 根据宿主代理翻译的分块重建 Markdown。 | 否 |
| `start_notebook_agent_translation` | 准备笔记本 Markdown 单元格分块，供宿主代理翻译。 | 否 |
| `finish_notebook_agent_translation` | 根据宿主代理翻译的分块重建笔记本 JSON。 | 否 |
| `rewrite_markdown_paths` | 重写翻译后目标的 Markdown 正文和 frontmatter 路径。 | 否 |
| `rewrite_notebook_paths` | 重写笔记本 Markdown 单元格中的路径。 | 否 |
| `run_translation` | 像 CLI 一样执行项目级翻译。 | 当 `dry_run=false` 和 `confirm_write=true` |
| `translate_project` | 的兼容性别名 `run_translation`. | 当 `dry_run=false` 和 `confirm_write=true` |
| `run_review` | 运行确定性审阅检查。 | 否 |
| `get_configuration_status` | 报告已配置的 LLM 和 Vision 提供商，但不会泄露机密。 | 否 |
| `list_supported_languages` | 列出支持的目标语言代码。 | 否 |
| `get_api_overview` | 说明可用的 MCP 工作流和工具。 | 否 |

## 资源

| 资源 URI | 用途 |
| --- | --- |
| `co-op://api` | 工作流和工具的 JSON 概览。 |
| `co-op://supported-languages` | 支持的语言代码 JSON 列表。 |
| `co-op://configuration` | 不含机密的提供商可用性 JSON 摘要。 |

## 提示

| 提示 | 用途 |
| --- | --- |
| `translate_markdown_document_prompt` | 指导 MCP 客户端完成内容翻译，并可选择重写路径。 |
| `agent_assisted_markdown_translation_prompt` | 指导 MCP 客户端在没有 Co-op Translator 的 LLM 提供商凭据时使用宿主代理翻译 Markdown。 |
| `translate_repository_prompt` | 指导 MCP 客户端先进行试运行，再翻译代码仓库。 |

## 复制粘贴示例

翻译 Markdown 内容：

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

重写已翻译的 Markdown 链接：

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

使用宿主代理模型翻译 Markdown：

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

宿主代理翻译完返回的每个分块后，使用完整的 `job` 由 `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

返回的对象完成任务。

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

## 预览代码仓库翻译：

| 问题 | 尝试方法 |
| --- | --- |
| MCP 客户端找不到 `co-op-translator-mcp`. | 。使用 Python 可执行文件的绝对路径，并采用 `["-m", "co_op_translator.mcp.server"]` 源代码检出配置。 |
| 服务器已列出，但翻译失败。 | 调用 `get_configuration_status` 并确认有可用的 LLM 提供商。 |
| 你希望在没有提供商凭据的情况下翻译 Markdown 或笔记本。 | 使用 `start_markdown_agent_translation` / `finish_markdown_agent_translation` 或笔记本对应工具，让宿主代理翻译这些分块。 |
| 图像翻译失败。 | 检查所选图像提供商的凭据，并调用 `get_configuration_status`. |
| 。 | 代码仓库翻译没有写入文件。 `dry_run=false` 设置 `confirm_write=true` 和 |
| ，仅在获得用户明确批准后设置。 | 客户端配置更改没有生效。 |

## 重启或重新加载 MCP 客户端。

- 安全说明
- 完整翻译整个代码库可能会创建、更新或删除许多文件。必须先获得用户的明确批准，才能设置 `confirm_write=true`.
- 配置状态工具绝不会返回 API 密钥、端点或其他机密值。
- 图像翻译会返回 base64 图像数据。大型图像可能导致工具响应很大。
- 代理辅助工具会将源文本块和提示发送给 MCP 主机。仅对用户愿意发送给该主机代理模型的内容使用这些工具。
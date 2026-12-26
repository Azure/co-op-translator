# CLI 参考

Co-op Translator 安装以下命令行入口：

- `translate`
- `evaluate`
- `migrate-links`
- `co-op-review`
- `co-op-translator-mcp`

这些 `translate`, `evaluate`, `migrate-links`和 `co-op-review` 命令会通过 `co_op_translator.__main__`进行分发；它会根据被调用的脚本名称选择命令实现。MCP 服务器直接使用 `co_op_translator.mcp.server` 。

如果你正在考虑使用 CLI、Python API 还是 MCP，请从 [选择工作流](workflows.md).

## 控制台输出

交互式终端会使用 Rich 格式显示命令标题、进度和摘要。CI 和非交互式输出会自动回退为纯文本。

设置 `CO_OP_TRANSLATOR_OUTPUT_STYLE=plain` 可强制使用纯文本输出，设置 `CO_OP_TRANSLATOR_OUTPUT_STYLE=rich` 可强制使用 Rich 输出。设置 `CO_OP_TRANSLATOR_NO_PROGRESS=1` 可在隐藏实时进度条的同时保留摘要。

使用 `translate --json-events progress.ndjson` 的场景是其他系统需要
机器可读的进度信息。CLI 仍会输出面向用户的内容，而
NDJSON 文件则会接收带版本的 `co-op.translation.event.v1` 事件，其中包含
等稳定字段 `type`, `stage_key`, `completed`, `total`和
`current_path`.

## 首次使用 CLI

如果要在终端中使用 Co-op Translator，请从这里开始：

1. 按照 [配置](configuration.md).
2. 选择要翻译的内容类型。
3. 先运行一个范围较小的命令，例如仅翻译 Markdown。
4. 在大型仓库变更前使用 `--dry-run` 。
5. 翻译后使用 `co-op-review` 检查结构和时效性。

| 目标 | 起始命令 |
| --- | --- |
| 翻译 Markdown 文档 | `translate -l "ko" -md` |
| 翻译笔记本 | `translate -l "ko" -nb` |
| 翻译图像文本 | `translate -l "ko" -img` |
| 预览操作而不写入文件 | `translate -l "ko" -md --dry-run` |
| 检查现有翻译 | `co-op-review -l "ko"` |
| 更新笔记本和 Markdown 链接 | `migrate-links -l "ko" --dry-run` |
| 向 MCP 客户端提供工具 | 配置 [MCP 服务器](mcp.md) 而不是直接运行 CLI 命令。 |

## translate

将 Markdown 文件、笔记本和图像文本翻译成一种或多种目标语言。

```bash
translate -l "ko ja fr"
```

### 常见示例

仅翻译 Markdown：

```bash
translate -l "de" -md
```

仅翻译笔记本：

```bash
translate -l "zh-CN" -nb
```

将文档翻译写入 `docs/i18n/<lang>/`:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md
```

`--source` 是 `--root-dir`的别名，而 `--output` 是
`--translations-dir`的别名。位于源目录下的输出路径（例如
`--source docs --output docs/i18n`）会被正确解析，并自动
从源文件发现范围中排除。翻译、检查和链接迁移使用相同的路径模型。图像输出会保留在
下。未指定
`<source>/translated_images/`时，文本输出默认为 `--output`。
`<source>/translations/`.

限制文件发现范围，并从 UTF-8 上下文文件提供项目术语：

```bash
translate --source docs --output docs/i18n -l "ko" -md \
  --include "guides/**/*.md" --exclude "archive/**" \
  --context-file translation-context.md --non-interactive
```

上下文会插入到 Co-op Translator 的强制 Markdown 保护
规则之后，因此不能禁用对代码或链接目标的保留。

翻译 Markdown 和图像：

```bash
translate -l "pt-BR" -md -img
```

通过删除并重新创建现有翻译来更新它们：

```bash
translate -l "ko" -u
```

在不显示交互式提示的情况下运行：

```bash
translate -l "ko ja" -md -y
```

保存日志：

```bash
translate -l "ko" -s
```

写入结构化进度事件：

```bash
translate -l "ko ja" -md --json-events progress.ndjson
```

在大型任务开始前创建计划：

```bash
translate --source docs --output docs/i18n -l "ko ja" -md \
  --include "**/*.md" --dry-run --plan-json plan.json
```

执行期间， `--dry-run`, `--plan-json` 是唯一会被请求写入的输出文件。
无需提供服务提供商凭据。

### 文本并发

使用 `--concurrency` 同时处理多个文本文件/语言对：

```bash
translate -l "ko ja fr" -md -nb --concurrency 4
```

默认值为 `1`，即按顺序执行。此值必须为正
整数。该限制适用于每个文本阶段中的新建和过期 Markdown
及笔记本翻译、格式重试、 `--fix`以及仅 README 的语言。
同一文件中的分块和笔记本单元格仍按现有顺序处理。
图像翻译并发设置保持不变。

选择适合服务提供商请求和令牌配额的值；如果
服务提供商限制请求速率，请降低此值。此设置限制活跃的文件/语言任务数量，
而非每分钟请求数。 `--dry-run` 仍是本地估算，不会启动任何
翻译工作线程。

### 选项

| 选项 | 必需 | 说明 |
| --- | --- | --- |
| `-l`, `--language-codes` | 是 | 以空格分隔的语言代码，例如 `"es fr de"`或 `"all"`. |
| `-r`, `--root-dir`, `--source` | 否 | 源目录。默认为当前目录。 |
| `--translations-dir`, `--output` | 否 | Markdown 和笔记本的输出目录。相对路径会解析到源目录下，除非路径已包含源目录前缀；默认为 `translations`. |
| `--include` | 否 | 包含与此 glob 模式匹配的源路径。多个模式可重复指定。 |
| `--exclude` | 否 | 排除与此 glob 模式匹配的源路径。多个模式可重复指定。 |
| `--context-file` | 否 | 在强制语法保留规则之后应用的 UTF-8 术语和风格说明。 |
| `--concurrency` | 否 | 同时处理的文本文件/语言翻译数量。必须为正整数；默认为 `1`. |
| `-u`, `--update` | 否 | 删除所选语言的现有翻译并重新创建。 |
| `-img`, `--images` | 否 | 仅翻译图像文件。 |
| `-md`, `--markdown` | 否 | 仅翻译 Markdown 文件。 |
| `-nb`, `--notebook` | 否 | 仅翻译 Jupyter 笔记本文件。 |
| `-d`, `--debug` | 否 | 在控制台中启用调试日志记录。 |
| `-s`, `--save-logs` | 否 | 将 DEBUG 级别日志保存到 `<root-dir>/logs/`. |
| `--json-events` | 否 | 将机器可读的翻译进度事件写为 NDJSON。 |
| `--plan-json` | 否 | 写入带版本的 JSON 翻译计划。在 `--dry-run`. |
| `-x`, `--fix` | 期间，此选项仍保持启用。 | 根据先前的评估结果重新翻译置信度较低的 Markdown 文件。 |
| `-c`, `--min-confidence` | 否 | 的置信度阈值。默认为 `--fix`。 `0.7`. |
| `--add-disclaimer`, `--no-disclaimer` | 否 | 添加或隐藏机器翻译免责声明。CLI 中默认启用。 |
| `-f`, `--fast` | 否 | 已弃用的快速图像模式。 |
| `-y`, `--yes`, `--non-interactive` | 否 | 自动确认提示，适用于 CI 和代理运行。 |
| `--repo-url` | 否 | 用于 README 语言表稀疏检出提示的仓库 URL。 |
| `--migrate-language-folders` | 否 | 重命名旧版别名文件夹，例如 `cn` 或 `tw`，将其改为规范的 BCP 47 文件夹。 |
| `--dry-run` | 否 | 预览语言文件夹迁移和翻译估算，不写入文件。 |

如果未提供类型标志， `translate` 会处理 Markdown、笔记本和图像。图像默认使用 Azure OpenAI 上的 GPT-6.1 Terra。 [配置 Terra 或选择单独的 OCR](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

## evaluate

评估某种语言的 Markdown 翻译质量。

!!! warning "实验性"
    `evaluate` 为实验性功能。它可以使用基于规则和基于 LLM 的质量检查，将评估结果写入翻译元数据；其评分模型和元数据行为可能会发生变化。

```bash
evaluate -l "ko"
```

### 常见示例

使用更严格的低置信度阈值：

```bash
evaluate -l "es" -c 0.8
```

仅运行基于规则的检查：

```bash
evaluate -l "fr" -f
```

仅运行基于 LLM 的检查：

```bash
evaluate -l "ja" -D
```

### 选项

| 选项 | 必需 | 说明 |
| --- | --- | --- |
| `-l`, `--language-code` | 是 | 要评估的单个语言代码。别名代码会被规范化。 |
| `-r`, `--root-dir` | 否 | 项目根目录。默认为当前目录。 |
| `-c`, `--min-confidence` | 否 | 列出低置信度翻译时使用的阈值。默认为 `0.7`. |
| `-d`, `--debug` | 否 | 启用调试日志记录。 |
| `-s`, `--save-logs` | 否 | 将 DEBUG 级别日志保存到 `<root-dir>/logs/`. |
| `-f`, `--fast` | 否 | 仅进行基于规则的评估。 |
| `-D`, `--deep` | 否 | 仅进行基于 LLM 的评估。 |

默认情况下， `evaluate` 同时使用基于规则和基于 LLM 的评估。结果会写入翻译元数据，并在控制台中汇总。

## co-op-review

运行确定性的翻译维护检查，无需 API 凭据。

!!! note "Beta 版"
    `co-op-review` 是一个 Beta 版确定性检查命令。它不会调用模型提供商或写入文件，但其检查项和问题输出架构可能会变化。

```bash
co-op-review -l "ko"
```

### 常见示例

检查当前目录中的韩语和日语翻译：

```bash
co-op-review -l "ko ja"
```

检查指定项目根目录：

```bash
co-op-review -l "fr" -r ./my-course
```

在仅翻译 README 后只检查 README：

```bash
translate -l "ko" --readme-only -y
co-op-review -l "ko" --readme-only --format github
```

`--readme-only` 会忽略其他文档和嵌套的 README。如果根目录
`README.md` 不存在，则命令会失败。与 `--changed-from`结合使用时，它只会在 README 源文件发生更改
时检查 README。仅翻译 README 不会更改源 README，
包括其中的任何共享部分标记。

仅检查相对于基准 ref 已更改的源文件：

```bash
co-op-review -l "ko" --changed-from origin/main
```

为 CI 摘要输出 GitHub 风格的 Markdown：

```bash
co-op-review -l "ko ja" --changed-from origin/main --format github
```

输出带版本的 JSON 验证报告：

```bash
co-op-review --source docs --output docs/i18n -l "ko" --format json
```

### 选项

| 选项 | 必需 | 说明 |
| --- | --- | --- |
| `-l`, `--language-code` | 否 | 要检查的语言代码。可多次传入，也可用空格分隔传入。默认为所有发现的翻译语言。 |
| `-r`, `--root-dir`, `--source` | 否 | 源目录。默认为当前目录。 |
| `--translations-dir`, `--output` | 否 | 翻译输出目录。默认为源目录下的 `translations` 。 |
| `--include` | 否 | 包含与此 glob 模式匹配的源路径。多个模式可重复指定。 |
| `--exclude` | 否 | 排除与此 glob 模式匹配的源路径。多个模式可重复指定。 |
| `--changed-from` | 否 | 用于将检查范围限制为已更改源文件的 Git ref。 |
| `--readme-only` | 否 | 仅检查根目录中的 `README.md` 翻译。 |
| `--format` | 否 | 输出格式： `text`, `github`、 `json`或 `text`. |

`co-op-review` 。默认为
。
检查翻译缺失或过期、Markdown 和笔记本结构、受保护的代码字面量、本地链接、缺失或重复的文本块，以及可疑的未变更英文文本。完整性和未翻译文本检查采用确定性启发式方法；这些检查能识别可疑输出，
但不能证明语言质量。默认情况下，缺失链接和可疑文本会产生警告；结构、时效性、文本块缺失以及受保护字面量问题
会导致命令失败。
结构、时效性、文本块缺失以及受保护字面量问题
会导致命令失败。

## co-op-translator-mcp

运行 Co-op Translator MCP 服务器，供代理、编辑器和兼容 MCP 的客户端使用。

```bash
co-op-translator-mcp
```

默认传输方式为 `stdio`。请参阅 [MCP 服务器](mcp.md) 指南，了解客户端配置、工具、资源和安全说明。

### 选项

| 选项 | 必需 | 说明 |
| --- | --- | --- |
| `--transport` | 否 | MCP 传输： `stdio`, `streamable-http`，或 `sse`。默认值为 `stdio`. |

## 迁移链接

重新处理已翻译的 Markdown 文件，并更新笔记本链接，使其在有可用译本时指向已翻译的笔记本。

```bash
migrate-links -l "ko ja"
```

### 常见示例

预览链接更新：

```bash
migrate-links -l "ko" --dry-run
```

不经确认处理所有受支持的语言：

```bash
migrate-links -l "all" -y
```

仅在存在已翻译笔记本时重写链接：

```bash
migrate-links -l "ko" --no-fallback-to-original
```

### 选项

| 选项 | 必填 | 说明 |
| --- | --- | --- |
| `-l`, `--language-codes` | 是 | 以空格分隔的语言代码，或 `"all"`. |
| `-r`, `--root-dir`, `--source` | 否 | 源目录。默认为当前目录。 |
| `--translations-dir`, `--output` | 否 | 翻译输出目录。默认为 `translations` （位于源目录下） |
| `--include` | 否 | 包含匹配此 glob 模式的源路径。多个模式可重复指定。 |
| `--exclude` | 否 | 排除匹配此 glob 模式的源路径。多个模式可重复指定。 |
| `--image-dir` | 否 | 相对于根目录的已翻译图像目录。默认为 `translated_images`. |
| `--dry-run` | 否 | 显示将要更改的文件，但不写入更新。 |
| `--fallback-to-original`, `--no-fallback-to-original` | 否 | 缺少已翻译笔记本时使用原始笔记本链接。默认启用。 |
| `-d`, `--debug` | 否 | 启用调试日志记录。 |
| `-s`, `--save-logs` | 否 | 将 DEBUG 级别的日志保存到 `<root-dir>/logs/`. |
| `-y`, `--yes`, `--non-interactive` | 否 | 处理所有语言时自动确认提示。 |

## 机器可读架构

所有架构名称均带有版本号。可以在一个
版本中添加字段；使用方应忽略无法识别的字段。

- `co-op.translation.plan.v1` 包含 `source`, `output`, `include`,
  `exclude`, `languages`, `new_files`, `outdated_files`, `current_files`,
  `estimated_words`, `estimated_tokens`以及 `api_required`。每个文件项
  包含 `file` 和 `language`。多根目录 API 计划会将各个计划封装在
  `plans`.
- `co-op.translation.event.v1` 每行包含一个 JSON 对象。每个事件
  包含 `schema`, `type`, `run_id`以及 `timestamp`。根据 `type`，它
  可能包含 `file`, `language`, `block`, `attempt`、阶段进度、令牌
  和字数估算，或最终 `translated` 和 `failed` 计数。事件绝不会
  包含凭据、提供商机密、提示词或已翻译文档
  内容。
- `co-op.translation.verification.v1` 包含解析后的根目录、源文件、
  语言、状态、问题计数、验证布尔值和问题记录。
  验证布尔值涵盖源文件新鲜度、Markdown 结构、
  完整性启发式检查、受保护字面内容和链接。

## 退出代码

面向自动化的命令使用以下进程退出代码：

| 代码 | 含义 |
| ---: | --- |
| `0` | 成功。 |
| `1` | 验证发现的问题，包括验证报告失败。 |
| `2` | 其他文件处理完成后发生部分翻译失败。 |
| `3` | 配置或路径无效，或缺少必需的提供商设置。 |
| `4` | 致命执行失败。 |

成功且未更改的文件会根据其源文件哈希值跳过，因此中断的运行会按文件粒度恢复。
失败的文件会在
下一次运行时重试。目前不支持持久化的块级恢复状态。

Markdown 翻译会在调用模型之前保护围栏代码、缩进代码和行内代码。它还会保护 HTTP
HTTP(S) URL、GitHub 片段目标、Markdown
链接和图像目标，以及 `href`/`src` HTML 属性。人类可读的
标签和正文仍可供翻译。请将环境变量
名称、命令、路径、产品名称和编程标识符放在代码跨度中，
或通过 `--context-file`.

## 环境

当命令需要提供商凭据时，请配置以下其中一组提供商设置。 `translate --dry-run` 以及 `co-op-review` 无需提供商凭据：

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

图像默认使用 [GPT-6.1 Terra on Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai)。若要改用单独的 OCR，请按如下方式配置 Document Intelligence Read。

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

## 输出布局

文本翻译会写入：

```text
translations/<language-code>/<original-path>
```

已翻译图像会写入：

```text
translated_images/<language-code>/<original-path>
```

例如，将 `README.md` 和 `docs/setup.md` 翻译成韩语后会生成：

```text
translations/ko/README.md
translations/ko/docs/setup.md
```

## CLI 复制粘贴示例

将 Markdown 翻译成三种语言：

```bash
translate -l "ko ja fr" -md
```

仅翻译笔记本：

```bash
translate -l "zh-CN" -nb
```

仅翻译图像：

```bash
translate -l "pt-BR" -img
```

预览 Markdown 翻译，但不写入文件：

```bash
translate -l "de es" -md --dry-run
```

修复低置信度的 Markdown 翻译：

```bash
evaluate -l "ko" -c 0.8
translate -l "ko" --fix -c 0.8 -md
```

运行适用于 CI 的 Markdown 翻译：

```bash
translate -l "ko ja" -md -y -s
```

检查已翻译的输出：

```bash
co-op-review -l "ko ja"
```

预览链接迁移：

```bash
migrate-links -l "ko" --dry-run
```
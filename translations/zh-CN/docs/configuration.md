# 配置

Co-op Translator 需要一个语言模型提供商。图像翻译还需要一个 [图像提供商](#azure-ai-vision).

配置从环境变量中读取。对于本地项目，请将这些变量放在项目根目录下的 `.env` 文件中。

有关 Azure 资源设置，请参阅 [Azure AI 设置](azure-ai-setup.md).

## 本地运行时设置

在本地运行 CLI 之前，请使用虚拟环境。Co-op Translator 支持 Python 3.11 至 3.14。

对于常规 CLI 使用，请在虚拟环境中安装已发布的软件包：

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install co-op-translator
translate --help
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install co-op-translator
translate --help
```

### 仓库开发

对于仓库开发，请改为从项目根目录安装依赖项：

```bash
poetry install
poetry run translate --help
```

CLI 可用后，请在 `.env`.

## 提供商选择

中配置一个语言模型提供商。工具按以下顺序自动检测提供商：

1. Azure OpenAI
2. OpenAI
3. Anthropic

除预览等操作（例如 `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`和 `run_review` ）外，翻译需要提供商凭据；这些确定性的维护操作不需要提供商凭据。

## 模型客户端后端

从 Co-op Translator 0.22.0 开始，Azure OpenAI、OpenAI 和 Anthropic 默认使用 Microsoft Agent Framework。常规使用无需设置后端。

Semantic Kernel 仍暂时可用，以保持兼容性。若要显式选择它，请设置：

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

使用 Semantic Kernel 会发出弃用警告。计划在 0.23.0 中将 Semantic Kernel 移为可选依赖项，并在 0.24.0 中移除该集成，具体取决于兼容性测试结果和用户反馈。Anthropic 需要 `agent-framework`；显式选择 `semantic-kernel` 并搭配 Anthropic 使用会导致配置错误。无效值会在基于提供商的翻译器初始化期间报错，而不会静默回退。请关注迁移进展，并在 [GitHub 问题 #543](https://github.com/Azure/co-op-translator/issues/543).

## 中报告阻碍因素。

当模型部署在 Azure AI Foundry 或 Azure OpenAI Service 中时，请使用 Azure OpenAI。

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

开始翻译前，连接检查会使用终结点、API 密钥、API 版本和部署名称。

## OpenAI

直接调用 OpenAI API 时，请使用 OpenAI。

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` 是必需的，因为翻译器需要指定聊天模型来调用 API。

将 `OPENAI_ORG_ID` 和 `OPENAI_BASE_URL` 留空以使用默认设置。只有当你的账户需要组织 ID 时才添加它；只有使用自定义终结点时才添加基础 URL。不要复制可选设置的占位值。

## Anthropic Claude

直接调用 Claude API 时，请使用 Anthropic。创建一个 [Anthropic API 密钥](https://platform.claude.com/docs/en/get-started) 并选择一个受支持的 [Claude 模型 ID](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` 和 `ANTHROPIC_MODEL` 均为必需项。无需设置 `CO_OP_TRANSLATOR_MODEL_CLIENT`；Agent Framework 是默认后端。

对于 Anthropic API，请将 `ANTHROPIC_BASE_URL` 留空。仅在使用自定义终结点时设置它。

`ANTHROPIC_MAX_TOKENS` 默认值为 `8192`，这样可以为 Meitei Mayek 等令牌密度较高的脚本留出空间。如果你的模型或兼容 Anthropic 的终结点限制的输出量低于该值，请调低它。

## Azure AI Vision

图像翻译默认使用 [Azure OpenAI 上的 GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)。它使用 Terra 聊天部署；如果使用其他文本模型，则使用名为 `gpt-6.1-terra`的部署。自定义部署时，请设置 `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` 。单独的 OCR 密钥不会更改默认设置。

如需单独使用 OCR，请在现有文本提供商之外配置 Document Intelligence Read (Azure OpenAI、OpenAI 或 Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

旧版提供商需要 `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`。Microsoft 将于 **2028 年 9 月 25 日**. [停用 Image Analysis 4.0。请查看迁移步骤](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

。如果选择图像翻译时使用 `-img`, `images=True`，或未设置内容类型筛选器，该工具会在开始翻译前验证 Vision 配置。

## 多组凭据

配置层支持多组凭据：为变量添加相同的索引后缀即可：

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"

AZURE_OPENAI_API_KEY_2="..."
AZURE_OPENAI_ENDPOINT_2="https://<resource-2>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_2="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_2="<deployment-2>"
AZURE_OPENAI_API_VERSION_2="2024-12-01-preview"
```

每组凭据都必须完整。健康检查会在继续翻译前选择一组可用凭据。

OpenAI 和 Anthropic 支持相同的后缀约定。凭据组中的所有变量都应使用相同的后缀，包括 `OPENAI_BASE_URL_1` 或 `ANTHROPIC_BASE_URL_1`.

## 等可选值。

| 命令或 API | 需要 LLM | 需要 Vision | 备注 |
| --- | --- | --- | --- |
| `translate -md` | 是 | 否 | 仅翻译 Markdown。 |
| `translate -nb` | 是 | 否 | 仅翻译笔记本。 |
| `translate -img` | 是 | 是 | 仅翻译图像。 |
| `translate` 不带类型标志 | 是 | 是 | 默认模式包括 Markdown、笔记本和图像。 |
| `evaluate` | 是 | 否 | 使用 LLM 评估，除非选择了 `--fast` 。 |
| `migrate-links` | 否 | 否 | 执行本地链接迁移，不调用提供商。 |
| `co-op-review` | 否 | 否 | 运行确定性的翻译结构、新鲜度、Markdown、笔记本和本地链接检查。 |
| `run_translation(markdown=True)` | 是 | 否 | 以编程方式翻译 Markdown。 |
| `run_translation(images=True)` | 是 | 是 | 以编程方式翻译图像。 |
| `run_review(...)` | 否 | 否 | 以编程方式进行确定性审查。 |

## 输出目录

默认文本翻译输出：

```text
translations/<language-code>/<source-relative-path>
```

默认翻译图像输出：

```text
translated_images/<language-code>/<source-relative-path>
```

Python API 可以使用 `translations_dir` 和 `image_dir`.
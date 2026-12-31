# AGENTS.md

## 项目概览

Co‑op Translator 是一个 Python 命令行工具和 GitHub Actions 工作流，可将 Markdown 文件、Jupyter 笔记本和图像文本翻译成多种语言。它将输出整理到按语言划分的文件夹中，并使翻译内容与源内容保持同步。该项目采用 Poetry 管理的库结构，并提供 CLI 入口点。

### 架构概览

- CLI 入口点 (`translate`, `migrate-links`, `evaluate`) 调用统一的 CLI，分发到翻译、链接迁移和评估流程。
- 配置加载器读取 `.env` 并自动检测 LLM 提供商 (Azure OpenAI 或 OpenAI) 如果需要，还会检测已配置的图像翻译提供商。
- 翻译核心处理 Markdown 和笔记本；当使用 `-img` 时，视觉处理流水线会从图像中提取文本。
- 输出整理到 `translations/<lang>/` （文本）和 `translated_images/` （图像）目录中，同时保留原始结构。

### 主要技术和框架

- Python 3.11–3.14，使用 Poetry 进行打包
- CLI： `click`
- LLM/AI SDK：Azure OpenAI、OpenAI、Semantic Kernel、Microsoft Agent Framework
- 视觉：Azure AI Vision、Document Intelligence Read 或 Azure OpenAI
- HTTP 和数据： `httpx`, `pydantic`
- 图像处理： `pillow`, `opencv-python`, `matplotlib`
- 工具： `pytest`, `black`, `ruff`

## 安装命令

### 先决条件

- Python 3.11–3.14
- Azure 订阅 (可选，用于 Azure AI 服务)
- 可访问互联网，以使用 LLM/和视觉 API (例如 Azure OpenAI/OpenAI、Azure AI Vision)

### 选项 A：Poetry (推荐)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### 选项 B：pip/虚拟环境

```bash
# Create & activate virtual environment
python -m venv .venv
# Windows
.venv\\Scripts\\activate
# Linux/macOS
# source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# (Optional) Editable install for local development
pip install -e .
```

## 终端用户使用指南

### Docker (已发布的映像)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

注意：
- 默认入口点为 `translate`。使用以下命令进行覆盖： `--entrypoint migrate-links` 以执行链接迁移。
- 确保 GHCR 软件包可见性设为 Public，以便匿名拉取。

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### 环境配置

在仓库根目录创建一个 `.env` 文件，并提供凭据/以及所选语言模型和 (（可选）) 视觉服务的端点。提供商特定的设置说明请参阅 `docs/azure-ai-setup.md`.

### 必需的环境变量

必须配置至少一个 LLM 提供商。若要进行图像翻译，还需配置视觉提供商。

- Azure OpenAI (文本翻译):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (文本翻译替代方案):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (可选)
  - `OPENAI_CHAT_MODEL_ID` (使用 OpenAI 提供商时必需)
  - `OPENAI_BASE_URL` (可选；默认值为 `https://api.openai.com/v1`)

- 使用时选择图像翻译提供商： `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (默认值) 使用 Azure OpenAI 上的 GPT-6.1 Terra 进行识别和翻译。它需要图像输入、JSON 模式和较低的推理强度。在此模式下，请勿配置单独的 OCR 凭据。
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` 选择 Document Intelligence Read (`2024-11-30`)。只有显式配置 `azure_computer_vision` 时才会使用已弃用的 Image Analysis。
  - `AZURE_AI_SERVICE_API_KEY` (首选) 或旧版 `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

示例 `.env` 代码片段：

```bash
# Custom Terra deployment for image translation
AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME="<your-terra-deployment>"

# Azure OpenAI (primary option)
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<your-azure-openai>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# OpenAI (alternative option)
OPENAI_API_KEY="..."
OPENAI_ORG_ID="..."            # optional
OPENAI_CHAT_MODEL_ID="gpt-4o"   # required when using OpenAI
OPENAI_BASE_URL="https://api.openai.com/v1" # optional
```

注意：

- 该工具会自动检测可用的 LLM 提供商；请配置 Azure OpenAI 或 OpenAI。
- 单独使用 OCR 时，必须同时配置 `AZURE_AI_SERVICE_API_KEY` 和 `AZURE_AI_SERVICE_ENDPOINT`.
- 如果缺少必需变量，CLI 会给出明确的错误提示。

## 开发工作流

- 源代码位于 `src/co_op_translator`；测试位于 `tests/`.
- 主要 CLI (通过入口点安装):

```bash
# Translate content to one or more languages (space‑separated codes)
translate -l "fr es de"

# Restrict by content type
translate -l "ja" -md            # only Markdown
translate -l "ko" -nb            # only notebooks
translate -l "zh" -md -img       # Markdown + images

# Update links in previously translated notebooks/Markdown
migrate-links -l "all" -y
```

更多使用文档请参阅 `docs/`.

## 测试说明

在仓库根目录运行测试。部分测试可能需要 API 凭据；必要时可跳过这些测试。

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

可选覆盖率 (需要 `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## 代码风格指南

- 格式化工具：Black (配置位于 `pyproject.toml`，行宽为 88)
- 代码检查工具：Ruff (配置位于 `pyproject.toml`，行宽为 120)
- 类型检查：mypy (配置已提供；如已安装，可启用)

命令：

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

将 Python 源文件放在 `src/`，将测试放在 `tests/`，并优先在包命名空间内使用显式导入 (`co_op_translator.*`).

## 构建与部署

构建产物发布到 `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

支持通过 GitHub Actions 自动化；请参阅：

- `docs/github-actions.md`

### 容器映像 (GHCR)

- 官方映像： `ghcr.io/azure/co-op-translator:<tag>`
- 标签： `latest` (针对 main 分支)、语义化标签（如 `vX.Y.Z`）以及 `sha` 标签
- 多架构： `linux/amd64, linux/arm64` 通过 Buildx 支持
- Dockerfile 模式：在构建阶段构建依赖 wheel (使用 `build-essential` 和 `python3-dev`) ，并在运行阶段从本地 wheelhouse 安装 (`pip install --no-index --find-links=/wheels`)
- 工作流： `.github/workflows/docker-publish.yml` 构建映像并推送到 GHCR

## 安全注意事项

- 将 API 密钥和端点保存在 `.env` 或 CI 密钥存储中；切勿提交密钥。
- 进行图像翻译时，请使用所选视觉提供商的凭据。
- 验证提供商配额/在运行大型翻译批次时检查速率限制。

## 拉取请求指南

### 提交前

1. **测试你的更改:**
   - 完整运行受影响的笔记本
   - 确认所有单元格均可无错误运行
   - 检查输出是否合适

2. **更新文档:**
   - 更新 `README.md` （如有新增概念）
   - 为笔记本中的复杂代码添加注释
   - 确保 Markdown 单元格说明其用途

3. **文件更改:**
   - 避免提交 `.env` 文件 (使用 `.env.example`)
   - 不要提交 `venv/` 或 `__pycache__/` 目录
   - 保留能够展示概念的笔记本输出
   - 删除临时文件和备份笔记本 (`*-backup.ipynb`)

4. **风格与格式:**
   - 遵循风格与格式指南
   - 运行 `poetry run black .` 和 `poetry run ruff check .` 以检查风格与格式问题

5. **添加/更新测试和 CLI 帮助:**
   - 更改行为时添加或更新测试
   - 确保 CLI 帮助与更改保持一致


### 提交信息与合并策略

我们默认使用 Squash and Merge。最终的 squash 提交信息应遵循以下格式：

```bash
<type>: <description> (#<PR number>)
```

允许的类型：
- `Docs` — 文档更新
- `Build` — 构建系统、依赖项、配置/CI
- `Core` — 核心功能与特性 (例如， `src/co_op_translator/core`)

示例：
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

注意：
- PR 标题通常会根据标签自动添加前缀；请确认生成的前缀正确。

### PR 标题格式

标题应清晰简洁。优先采用与最终 squash 提交信息相同的结构：
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## 调试与故障排除

- 常见问题及解决方法： `docs/troubleshooting.md`
- 支持的语言及说明 (包括字体/已知问题): `docs/supported-languages.md`
- 如果笔记本中的链接有问题，请重新运行： `migrate-links -l "all" -y`

## 给 Agent 的说明

- 为确保环境可复现，优先使用 Poetry；否则使用 `requirements.txt`.
- 在 CI 中调用 CLI 时，通过环境变量或 `.env` 注入所需密钥。
- 对于使用此仓库的单体仓库项目，本仓库作为独立软件包使用；无需协调子包。

- 多架构指南：在 ARM 用户 `linux/arm64` 使用 (Apple Silicon/或 ARM 服务器) 作为目标平台时保留；否则 `linux/amd64` 仅使用该架构即可简化配置。
- 如果用户倾向于使用容器，请引导他们参阅 `README.md` 中的 Docker 快速入门；由于引号处理方式不同，请同时提供 Bash 和 PowerShell 版本。
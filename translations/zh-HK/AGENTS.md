# AGENTS.md

## 專案概覽

Co‑op Translator 是一款 Python 命令列工具及 GitHub Actions 工作流程，可將 Markdown 檔案、Jupyter notebooks 和圖片文字翻譯成多種語言。它會按語言將輸出整理到專屬資料夾，並讓譯文與來源內容保持同步。本專案以 Poetry 管理的程式庫形式構建，並提供 CLI 入口點。

### 架構概覽

- CLI 入口點 (`translate`, `migrate-links`, `evaluate`) 呼叫統一的 CLI，分派至翻譯、連結遷移和評估流程。
- 設定載入器會讀取 `.env` 並自動偵測 LLM 供應商 (Azure OpenAI 或 OpenAI) 並在有要求時使用已設定的圖像翻譯供應商。
- 翻譯核心負責處理 Markdown 和 notebooks；使用 `-img` 時，視覺管線會從圖片擷取文字。
- 輸出會整理至 `translations/<lang>/` （文字）及 `translated_images/` （圖片）目錄，並保留原有結構。

### 主要技術及框架

- Python 3.11–3.14；使用 Poetry 管理套件
- CLI： `click`
- LLM/AI SDK：Azure OpenAI、OpenAI、Semantic Kernel、Microsoft Agent Framework
- 視覺：Azure AI Vision、Document Intelligence Read 或 Azure OpenAI
- HTTP 和資料： `httpx`, `pydantic`
- 圖像處理： `pillow`, `opencv-python`, `matplotlib`
- 工具： `pytest`, `black`, `ruff`

## 設定指令

### 先決條件

- Python 3.11–3.14
- Azure 訂用帳戶 (（使用 Azure AI 服務時選用）)
- 可連接互聯網，以使用 LLM/和視覺 API (例如 Azure OpenAI/OpenAI、Azure AI Vision)

### 選項 A：Poetry (（建議）)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### 選項 B：pip/venv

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

## 終端使用者用法

### Docker (已發佈的映像)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

注意：
- 預設入口點為 `translate`。使用以下項目覆寫： `--entrypoint migrate-links` 用於連結遷移。
- 請確保 GHCR 套件的可見度設為 Public，讓匿名使用者可以提取映像。

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### 環境設定

在存放庫根目錄建立 `.env` 檔案，並提供憑證/所選語言模型的端點，以及 (（可選的）) 視覺服務。如需供應商專屬的設定指引，請參閱 `docs/azure-ai-setup.md`.

### 必要環境變數

必須設定至少一個 LLM 供應商。如需翻譯圖片，請設定視覺供應商。

- Azure OpenAI (文字翻譯):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (文字翻譯的替代選項):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (選用)
  - `OPENAI_CHAT_MODEL_ID` (使用 OpenAI 供應商時必須設定)
  - `OPENAI_BASE_URL` (選用；預設為 `https://api.openai.com/v1`)

- 使用 `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (時選擇圖像翻譯供應商) 使用 Azure OpenAI 上的 GPT-6.1 Terra 執行辨識和翻譯。它需要圖片輸入、JSON 模式和低推理力度。使用此模式時，請省略獨立的 OCR 憑證。
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` 選取 Document Intelligence Read (`2024-11-30`)。只有明確指定 `azure_computer_vision` 才會使用已棄用的 Image Analysis。
  - `AZURE_AI_SERVICE_API_KEY` (較建議) 或舊版 `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

範例 `.env` 片段：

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

- 此工具會自動偵測可用的 LLM 供應商；請設定 Azure OpenAI 或 OpenAI。
- 獨立 OCR 需要同時設定 `AZURE_AI_SERVICE_API_KEY` 和 `AZURE_AI_SERVICE_ENDPOINT`.
- 如缺少必要變數，CLI 會顯示清晰的錯誤訊息。

## 開發工作流程

- 原始程式碼位於 `src/co_op_translator`；測試位於 `tests/`.
- 主要 CLI (透過入口點安裝):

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

其他用法文件請參閱 `docs/`.

## 測試指引

請在存放庫根目錄執行測試。部分測試可能需要 API 憑證；有需要時可略過這些測試。

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

選用的覆蓋率 (需要 `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## 程式碼風格指引

- 格式化工具：Black (在 `pyproject.toml`中設定；行長度為 88)
- 程式碼檢查工具：Ruff (在 `pyproject.toml`中設定；行長度為 120)
- 型別檢查：mypy (已提供設定；如已安裝，可啟用)

指令：

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

將 Python 原始碼整理在 `src/`、測試整理在 `tests/`，並優先在套件命名空間內使用明確匯入 (`co_op_translator.*`).

## 建置和部署

建置成品會發佈至 `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

支援透過 GitHub Actions 自動化；詳情請參閱：

- `docs/github-actions.md`

### 容器映像 (GHCR)

- 官方映像： `ghcr.io/azure/co-op-translator:<tag>`
- 標籤： `latest` (在 main 分支上)語義化標籤，例如 `vX.Y.Z`，以及 `sha` 標籤
- 多架構： `linux/amd64, linux/arm64` 透過 Buildx 支援
- Dockerfile 模式：在 builder 中建置相依套件 wheel (使用 `build-essential` 和 `python3-dev`) 並在 runtime 中從本機 wheelhouse 安裝 (`pip install --no-index --find-links=/wheels`)
- 工作流程： `.github/workflows/docker-publish.yml` 負責建置並推送至 GHCR

## 安全注意事項

- 將 API 金鑰和端點存放在 `.env` 或 CI 密碼儲存區；切勿提交機密資料。
- 翻譯圖片時，請使用所選視覺供應商的憑證。
- 執行大量翻譯批次時，請留意供應商配額/和速率限制。

## Pull Request 指引

### 提交前

1. **測試你的變更:**
   - 完整執行受影響的 notebooks
   - 確認所有儲存格均能執行而不出錯
   - 檢查輸出是否合適

2. **更新文件:**
   - 更新 `README.md` （如加入新概念）
   - 在 notebooks 中為複雜程式碼加入註解
   - 確保 Markdown 儲存格有說明其用途

3. **檔案變更:**
   - 避免提交 `.env` 檔案 (請使用 `.env.example`)
   - 不要提交 `venv/` 或 `__pycache__/` 目錄
   - 如 notebook 輸出能展示概念，請予以保留
   - 移除暫存檔案和備份 notebooks (`*-backup.ipynb`)

4. **風格和格式:**
   - 遵循風格和格式指引
   - 執行 `poetry run black .` 和 `poetry run ruff check .` 以檢查風格和格式問題

5. **新增/或更新測試及 CLI 說明:**
   - 變更行為時，新增或更新測試
   - 確保 CLI 說明與變更保持一致


### 提交訊息和合併策略

我們預設使用 Squash and Merge。最終的 squash 提交訊息應遵循以下格式：

```bash
<type>: <description> (#<PR number>)
```

允許的類型：
- `Docs` — 文件更新
- `Build` — 建置系統、相依套件、設定/CI
- `Core` — 核心功能和新功能 (例如 `src/co_op_translator/core`)

範例：
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

注意：
- PR 標題通常會根據標籤自動加上前綴；請確認產生的前綴正確。

### PR 標題格式

標題應清晰簡潔。建議採用與最終 squash 提交相同的結構：
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## 偵錯和疑難排解

- 常見問題及解決方法： `docs/troubleshooting.md`
- 支援的語言和注意事項 (包括字型/已知問題): `docs/supported-languages.md`
- 如 notebooks 中的連結出現問題，請重新執行： `migrate-links -l "all" -y`

## 給代理程式的注意事項

- 為確保環境可重現，建議使用 Poetry；否則請使用 `requirements.txt`.
- 在 CI 中呼叫 CLI 時，請透過環境變數或 `.env` 注入方式提供所需的密碼。
- 對於 monorepo 使用者，本存放庫會作為獨立套件使用；不需要協調子套件。

- 多架構指引：當 ARM 使用者 `linux/arm64` 使用時，請保留 (Apple Silicon/和 ARM 伺服器) 為目標平台；否則 `linux/amd64` 為求簡便，只支援該平台亦可。
- 如使用者偏好以容器方式使用，請引導他們參閱 `README.md` 中的 Docker Quick Start；由於引號處理方式不同，請提供 Bash 和 PowerShell 版本。
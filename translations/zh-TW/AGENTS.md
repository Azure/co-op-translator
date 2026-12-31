# AGENTS.md

## 專案概覽

Co‑op Translator 是一個 Python 命令列工具和 GitHub Actions 工作流程，可將 Markdown 檔案、Jupyter 筆記本和圖片文字翻譯成多種語言。它會將輸出整理到各語言專屬的資料夾，並讓翻譯內容與來源保持同步。本專案採用 Poetry 管理的程式庫架構，並提供 CLI 進入點。

### 架構概覽

- CLI 進入點 (`translate`, `migrate-links`, `evaluate`) 會呼叫統一的 CLI，並分派至翻譯、連結遷移和評估流程。
- 設定載入器會讀取 `.env` 並自動偵測 LLM 提供者 (Azure OpenAI 或 OpenAI) 若有要求，也會偵測已設定的圖片翻譯提供者。
- 翻譯核心會處理 Markdown 和筆記本；當使用 `-img` 時，視覺處理管線會從圖片擷取文字。
- 輸出會整理到 `translations/<lang>/` 文字檔的資料夾，以及 `translated_images/` 圖片的資料夾，同時保留原始結構。

### 主要技術與架構

- Python 3.11–3.14，使用 Poetry 封裝
- CLI： `click`
- LLM/AI SDK：Azure OpenAI、OpenAI、Semantic Kernel、Microsoft Agent Framework
- 視覺處理：Azure AI Vision、Document Intelligence Read 或 Azure OpenAI
- HTTP 與資料： `httpx`, `pydantic`
- 影像處理： `pillow`, `opencv-python`, `matplotlib`
- 工具： `pytest`, `black`, `ruff`

## 設定指令

### 先決條件

- Python 3.11–3.14
- Azure 訂用帳戶 (使用 Azure AI 服務時為選用)
- 使用 LLM 需要網際網路連線/視覺 API (例如 Azure OpenAI/OpenAI、Azure AI Vision)

### 選項 A：Poetry (建議)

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

## 終端使用者使用方式

### Docker (已發布的映像)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

注意：
- 預設進入點為 `translate`。使用 `--entrypoint migrate-links` 可覆寫為連結遷移指令。
- 請確保 GHCR 套件的可見度設為 Public，才能匿名下載。

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### 環境設定

在儲存庫根目錄建立 `.env` 檔案，並提供憑證/您選用的語言模型端點，以及 (選用的) 視覺服務。如需特定提供者的設定方式，請參閱 `docs/azure-ai-setup.md`.

### 必要環境變數

至少必須設定一個 LLM 提供者。若要翻譯圖片，請設定視覺提供者。

- Azure OpenAI (文字翻譯):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (文字翻譯替代方案):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (選用)
  - `OPENAI_CHAT_MODEL_ID` (使用 OpenAI 提供者時必須設定)
  - `OPENAI_BASE_URL` (選用；預設為 `https://api.openai.com/v1`)

- 使用 `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (預設值) 會在 Azure OpenAI 上使用 GPT-6.1 Terra 同時進行辨識與翻譯。此模式需要圖片輸入、JSON 模式和低推理力度。使用此模式時，請勿提供個別的 OCR 憑證。
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` 會選用 Document Intelligence Read (`2024-11-30`)。只有明確設定 `azure_computer_vision` 才會使用已棄用的 Image Analysis。
  - `AZURE_AI_SERVICE_API_KEY` (建議) 或舊版 `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

範例 `.env` 程式碼片段：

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

- 此工具會自動偵測可用的 LLM 提供者；請設定 Azure OpenAI 或 OpenAI。
- 個別 OCR 需要同時設定 `AZURE_AI_SERVICE_API_KEY` 和 `AZURE_AI_SERVICE_ENDPOINT`.
- 若缺少必要變數，CLI 會顯示清楚的錯誤訊息。

## 開發工作流程

- 原始碼位於 `src/co_op_translator`；測試位於 `tests/`.
- 主要 CLI (透過進入點安裝):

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

其他使用說明請參閱 `docs/`.

## 測試說明

請在儲存庫根目錄執行測試。部分測試可能需要 API 憑證；必要時可略過這些測試。

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

選用的程式碼涵蓋率 (需要 `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## 程式碼風格指南

- 格式化工具：Black (設定於 `pyproject.toml`，行長度為 88)
- Linter：Ruff (設定於 `pyproject.toml`，行長度為 120)
- 型別檢查：mypy (已有設定；若已安裝則啟用)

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

Python 原始碼請放在 `src/`，測試請放在 `tests/`，並優先在套件命名空間內使用明確匯入 (`co_op_translator.*`).

## 建置與部署

建置成品會發布至 `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

支援透過 GitHub Actions 自動化；請參閱：

- `docs/github-actions.md`

### 容器映像 (GHCR)

- 官方映像： `ghcr.io/azure/co-op-translator:<tag>`
- 標籤： `latest` (main 分支上的)語意化標籤，例如 `vX.Y.Z`，以及 `sha` 標籤
- 多架構： `linux/amd64, linux/arm64` 透過 Buildx 支援
- Dockerfile 模式：在建置階段建置相依套件輪子 (搭配 `build-essential` 和 `python3-dev`) 並在執行階段從本機輪子目錄安裝 (`pip install --no-index --find-links=/wheels`)
- 工作流程： `.github/workflows/docker-publish.yml` 會建置並推送至 GHCR

## 安全性考量

- 請將 API 金鑰和端點存放在 `.env` 或 CI 密鑰儲存區；切勿提交密鑰。
- 翻譯圖片時，請使用所選視覺提供者的憑證。
- 大量執行翻譯時，請確認提供者的配額/和速率限制。

## Pull Request 指南

### 提交前

1. **測試您的變更:**
   - 完整執行受影響的筆記本
   - 確認所有儲存格都能無錯誤地執行
   - 確認輸出內容恰當

2. **更新文件:**
   - 更新 `README.md` 若新增概念
   - 為複雜程式碼在筆記本中新增註解
   - 確保 Markdown 儲存格說明其用途

3. **檔案變更:**
   - 避免提交 `.env` 檔案 (請使用 `.env.example`)
   - 請勿提交 `venv/` 或 `__pycache__/` 目錄
   - 若筆記本輸出有助於展示概念，請予以保留
   - 移除暫存檔案和筆記本備份 (`*-backup.ipynb`)

4. **風格與格式:**
   - 遵循風格與格式指南
   - 執行 `poetry run black .` 和 `poetry run ruff check .` 以檢查風格與格式問題

5. **新增/更新測試和 CLI 說明:**
   - 變更行為時，請新增或更新測試
   - 確保 CLI 說明與變更一致


### 提交訊息與合併策略

我們預設使用 Squash and Merge。最終的 squash 提交訊息應遵循以下格式：

```bash
<type>: <description> (#<PR number>)
```

允許的類型：
- `Docs` — 文件更新
- `Build` — 建置系統、相依套件、設定/CI
- `Core` — 核心功能與特性 (例如， `src/co_op_translator/core`)

範例：
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

注意：
- PR 標題通常會根據標籤自動加上前綴；請確認產生的前綴正確。

### PR 標題格式

標題請清楚簡潔。建議採用與最終 squash 提交相同的結構：
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## 偵錯與疑難排解

- 常見問題與解決方式： `docs/troubleshooting.md`
- 支援的語言與注意事項 (包括字型/已知問題): `docs/supported-languages.md`
- 若筆記本中的連結有問題，請重新執行： `migrate-links -l "all" -y`

## 給代理程式的注意事項

- 為確保環境可重現，建議使用 Poetry；否則請使用 `requirements.txt`.
- 在 CI 中呼叫 CLI 時，請透過環境變數或 `.env` 注入方式提供必要密鑰。
- 對於 monorepo 使用者，此儲存庫作為獨立套件使用；不需要協調子套件。

- 多架構建議：保留 `linux/arm64` 當 ARM 使用者 (Apple Silicon/ARM 伺服器) 是目標平台時；否則 `linux/amd64` 即可，讓設定更簡單。
- 若使用者偏好以容器執行，請引導他們參閱 `README.md` 中的 Docker Quick Start；由於引號處理方式不同，請同時提供 Bash 和 PowerShell 版本。
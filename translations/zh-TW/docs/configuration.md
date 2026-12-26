# 設定

Co-op Translator 需要一個語言模型提供者。影像翻譯還需要一個 [影像提供者](#azure-ai-vision).

設定會從環境變數讀取。對於本機專案，請將它們放在 `.env` 專案根目錄的檔案中。

如需 Azure 資源設定，請參閱 [Azure AI 設定](azure-ai-setup.md).

## 本機執行環境設定

在本機執行 CLI 前，請先使用虛擬環境。Co-op Translator 支援 Python 3.11 至 3.14。

一般使用 CLI 時，請在虛擬環境中安裝已發布的套件：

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

### 儲存庫開發

進行儲存庫開發時，請改為從專案根目錄安裝相依項目：

```bash
poetry install
poetry run translate --help
```

CLI 就緒後，請在以下位置設定一個語言模型提供者： `.env`.

## 提供者選擇

工具會依照以下順序自動偵測提供者：

1. Azure OpenAI
2. OpenAI
3. Anthropic

翻譯需要提供者憑證，但以下列預覽為例的功能除外： `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`，以及 `run_review` 則是確定性的維護作業，不需要提供者憑證。

## 模型用戶端後端

從 Co-op Translator 0.22.0 開始，Azure OpenAI、OpenAI 和 Anthropic 預設會使用 Microsoft Agent Framework。一般使用時不需要設定後端。

Semantic Kernel 暫時仍可供相容性使用。若要明確選用，請設定：

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

使用 Semantic Kernel 會發出棄用警告。計畫在 0.23.0 將 Semantic Kernel 移至選用相依項目，並在 0.24.0 移除整合，實際安排視相容性測試結果和使用者意見回饋而定。Anthropic 需要 `agent-framework`；明確選取 `semantic-kernel` 搭配 Anthropic 時會發生設定錯誤。無效值會在提供者支援的翻譯器初始化期間失敗，而不會靜默地改用其他設定。請追蹤推出進度，並在 [GitHub 議題 #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

如果模型部署在 Azure AI Foundry 或 Azure OpenAI Service，請使用 Azure OpenAI。

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

翻譯開始前，連線檢查會使用端點、API 金鑰、API 版本和部署名稱。

## OpenAI

如果要直接呼叫 OpenAI API，請使用 OpenAI。

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` 為必要項目，因為翻譯器需要明確指定聊天模型來呼叫 API。

將 `OPENAI_ORG_ID` 和 `OPENAI_BASE_URL` 留空即可使用預設設定。只有在帳戶需要時才新增組織 ID；只有在使用自訂端點時才設定基底 URL。選用設定請勿照抄佔位值。

## Anthropic Claude

如果要直接呼叫 Claude API，請使用 Anthropic。請建立 [Anthropic API 金鑰](https://platform.claude.com/docs/en/get-started) 並選擇受支援的 [Claude 模型 ID](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` 及 `ANTHROPIC_MODEL` 為必要項目。您不需要設定 `CO_OP_TRANSLATOR_MODEL_CLIENT`；Agent Framework 是預設後端。

將 `ANTHROPIC_BASE_URL` 留空即可使用 Anthropic API。只有在使用自訂端點時才設定。

`ANTHROPIC_MAX_TOKENS` 預設為 `8192`，可為 Meitei Mayek 等含有大量 token 的指令碼保留足夠空間。如果您的模型或相容 Anthropic 的端點限制了較低的輸出上限，請調低此值。

## Azure AI Vision

影像翻譯預設使用 [Azure OpenAI 上的 GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)。它會使用 Terra 聊天部署；若使用其他文字模型，則會使用名為 `gpt-6.1-terra`的部署。設定 `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` 即可使用自訂部署。分開的 OCR 金鑰不會改變預設值。

若要使用分開的 OCR，請在現有文字提供者旁設定 Document Intelligence Read (Azure OpenAI、OpenAI 或 Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

舊版提供者需要 `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`。Microsoft 將於 **2028 年 9 月 25 日**. [查看遷移步驟](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

如果選取影像翻譯並搭配 `-img`, `images=True`，或未設定內容類型篩選條件，工具會在翻譯開始前驗證 Vision 設定。

## 多組憑證

設定層支援多組憑證，方法是為變數加上相同索引的後綴：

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

每一組都必須完整。健康狀態檢查會在繼續翻譯前選取一組可用的憑證。

OpenAI 和 Anthropic 支援相同的後綴慣例。憑證組中的每個變數都必須使用相同的後綴，包括 `OPENAI_BASE_URL_1` 或 `ANTHROPIC_BASE_URL_1`.

## 命令需求

| 命令或 API | 需要 LLM | 需要 Vision | 備註 |
| --- | --- | --- | --- |
| `translate -md` | 是 | 否 | 只翻譯 Markdown。 |
| `translate -nb` | 是 | 否 | 只翻譯筆記本。 |
| `translate -img` | 是 | 是 | 只翻譯影像。 |
| `translate` 未指定類型旗標 | 是 | 是 | 預設模式包含 Markdown、筆記本和影像。 |
| `evaluate` | 是 | 否 | 除非選取 `--fast` ，否則會使用 LLM 評估。 |
| `migrate-links` | 否 | 否 | 執行本機連結遷移，不會呼叫提供者。 |
| `co-op-review` | 否 | 否 | 執行確定性的翻譯結構、新鮮度、Markdown、筆記本和本機連結檢查。 |
| `run_translation(markdown=True)` | 是 | 否 | 以程式方式翻譯 Markdown。 |
| `run_translation(images=True)` | 是 | 是 | 以程式方式翻譯影像。 |
| `run_review(...)` | 否 | 否 | 以程式方式執行確定性審查。 |

## 輸出目錄

預設文字翻譯輸出：

```text
translations/<language-code>/<source-relative-path>
```

預設翻譯影像輸出：

```text
translated_images/<language-code>/<source-relative-path>
```

Python API 可透過以下設定覆寫這些目錄： `translations_dir` 和 `image_dir`.
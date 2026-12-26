# 設定

Co-op Translator 需要一個語言模型提供者。圖像翻譯亦需要一個 [圖像提供者](#azure-ai-vision).

設定會從環境變數讀取。對於本機專案，請將它們放在專案根目錄的 `.env` 檔案中。

如需設定 Azure 資源，請參閱 [Azure AI 設定](azure-ai-setup.md).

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

如要進行儲存庫開發，請改為在專案根目錄安裝相依套件：

```bash
poetry install
poetry run translate --help
```

CLI 可用後，請在 `.env`.

## 提供者選擇

工具會按以下次序自動偵測提供者：

1. Azure OpenAI
2. OpenAI
3. Anthropic

翻譯需要提供者憑證，預覽等操作除外，例如 `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`，以及 `run_review` 是確定性的維護操作，不需要提供者憑證。

## 模型用戶端後端

自 Co-op Translator 0.22.0 起，Azure OpenAI、OpenAI 及 Anthropic 預設使用 Microsoft Agent Framework。一般使用時無需設定後端。

Semantic Kernel 暫時仍可用，以維持相容性。如要明確選用，請設定：

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

使用 Semantic Kernel 會發出棄用警告。計劃在 0.23.0 將 Semantic Kernel 移至選用相依套件，並在 0.24.0 移除相關整合，具體安排視乎相容性測試結果及用戶意見。Anthropic 需要 `agent-framework`；若明確選擇 `semantic-kernel` 並配合 Anthropic 使用，會因設定錯誤而失敗。無效值會在以提供者為後端的翻譯器初始化時導致失敗，而不會靜默地改用其他設定。請關注推出進度，並在 [GitHub 問題 #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

如模型部署在 Azure AI Foundry 或 Azure OpenAI Service，請使用 Azure OpenAI。

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

翻譯開始前，連線檢查會使用端點、API 金鑰、API 版本及部署名稱。

## OpenAI

如需直接呼叫 OpenAI API，請使用 OpenAI。

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` 為必填項目，因為翻譯器需要指定聊天模型以進行 API 呼叫。

將 `OPENAI_ORG_ID` 及 `OPENAI_BASE_URL` 留空以使用預設設定。只有在帳戶需要時才加入組織 ID；只有在使用自訂端點時才設定基本 URL。請勿為選用設定複製佔位值。

## Anthropic Claude

如需直接呼叫 Claude API，請使用 Anthropic。請建立 [Anthropic API 金鑰](https://platform.claude.com/docs/en/get-started) 並選擇支援的 [Claude 模型 ID](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` 及 `ANTHROPIC_MODEL` 均為必填項目。無需設定 `CO_OP_TRANSLATOR_MODEL_CLIENT`；Agent Framework 是預設後端。

將 `ANTHROPIC_BASE_URL` 留空以使用 Anthropic API。只有在使用自訂端點時才設定此項。

`ANTHROPIC_MAX_TOKENS` 預設為 `8192`，為緬甸字母等每個 Token 可承載大量文字的指令碼預留空間。如果你的模型或相容 Anthropic 的端點限制了較低的輸出量，請調低此值。

## Azure AI Vision

圖像翻譯預設使用 [Azure OpenAI 上的 GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)。它會使用 Terra 聊天部署；如使用其他文字模型，則會使用名為 `gpt-6.1-terra`的部署。設定 `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` 以使用自訂部署。分開的 OCR 金鑰不會改變預設設定。

如要使用獨立的 OCR，請在現有文字提供者旁設定 Document Intelligence Read (Azure OpenAI、OpenAI 或 Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

舊版提供者需要 `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`。Microsoft 將於 **2028 年 9 月 25 日**. [檢視遷移步驟](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

如果選擇圖像翻譯時使用 `-img`, `images=True`，或沒有內容類型篩選條件，工具會在翻譯開始前驗證 Vision 設定。

## 多組憑證

設定層支援多組憑證，可在變數名稱後加上相同索引作為後綴：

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

每組憑證都必須完整。健康狀態檢查會在翻譯繼續前選取可用的一組。

OpenAI 和 Anthropic 支援相同的後綴慣例。憑證組中的所有變數都須使用相同後綴，包括 `OPENAI_BASE_URL_1` 或 `ANTHROPIC_BASE_URL_1`.

## 等選用值。

| 指令或 API | 需要 LLM | 需要 Vision | 備註 |
| --- | --- | --- | --- |
| `translate -md` | 是 | 否 | 只翻譯 Markdown。 |
| `translate -nb` | 是 | 否 | 只翻譯筆記本。 |
| `translate -img` | 是 | 是 | 只翻譯圖像。 |
| `translate` 未指定類型旗標 | 是 | 是 | 預設模式包含 Markdown、筆記本及圖像。 |
| `evaluate` | 是 | 否 | 使用 LLM 評估，除非選取 `--fast` 。 |
| `migrate-links` | 否 | 否 | 在本機執行連結遷移，不會呼叫提供者。 |
| `co-op-review` | 否 | 否 | 執行確定性的翻譯結構、新鮮度、Markdown、筆記本及本機連結檢查。 |
| `run_translation(markdown=True)` | 是 | 否 | 以程式方式翻譯 Markdown。 |
| `run_translation(images=True)` | 是 | 是 | 以程式方式翻譯圖像。 |
| `run_review(...)` | 否 | 否 | 以程式方式進行確定性審查。 |

## 輸出目錄

預設文字翻譯輸出：

```text
translations/<language-code>/<source-relative-path>
```

預設已翻譯圖像輸出：

```text
translated_images/<language-code>/<source-relative-path>
```

Python API 可使用 `translations_dir` 及 `image_dir`.
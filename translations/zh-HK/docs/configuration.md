# 設定

Co-op Translator 需要一個語言模型供應商。圖片翻譯亦需要一個 [圖片供應商](#azure-ai-vision).

設定會從環境變數讀取。對於本機專案，請將它們放在專案根目錄的 `.env` 檔案中。

如需設定 Azure 資源，請參閱 [Azure AI 設定](azure-ai-setup.md).

## 本機執行環境設定

在本機執行 CLI 前，請先使用虛擬環境。Co-op Translator 支援 Python 3.11 至 3.14。

如要正常使用 CLI，請在虛擬環境中安裝已發布的套件：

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

## 供應商選擇

工具會按以下次序自動偵測供應商：

1. Azure OpenAI
2. OpenAI
3. Anthropic

翻譯需要供應商憑證，預覽等操作除外，例如 `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`，以及 `run_review` 是確定性的維護操作，不需要供應商憑證。

## 模型用戶端後端

由 Co-op Translator 0.22.0 起，Azure OpenAI、OpenAI 和 Anthropic 預設使用 Microsoft Agent Framework。一般使用時無須設定後端。

Semantic Kernel 暫時仍可用，以維持相容性。如要明確選用，請設定：

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

使用 Semantic Kernel 會發出棄用警告。計劃在 0.23.0 中將 Semantic Kernel 移至選用相依套件，並在 0.24.0 中移除整合，惟須視乎相容性測試結果及用戶意見而定。Anthropic 需要 `agent-framework`；若明確選用 `semantic-kernel` 配合 Anthropic 使用會因設定錯誤而失敗。無效值會在初始化使用供應商的翻譯器時報錯，而非靜默地改用其他設定。請留意推出進度，並在 [GitHub 問題 #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

如果你的模型部署在 Azure AI Foundry 或 Azure OpenAI Service，請使用 Azure OpenAI。

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

開始翻譯前，連線檢查會使用端點、API 金鑰、API 版本和部署名稱。

## OpenAI

如要直接呼叫 OpenAI API，請使用 OpenAI。

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` 為必填項目，因為翻譯器需要明確指定聊天模型以進行 API 呼叫。

將 `OPENAI_ORG_ID` 和 `OPENAI_BASE_URL` 留空以使用預設設定。只有在帳戶需要時才加入組織 ID；只有在使用自訂端點時才加入基底 URL。請勿複製選用設定的佔位值。

## Anthropic Claude

如要直接呼叫 Claude API，請使用 Anthropic。請建立 [Anthropic API 金鑰](https://platform.claude.com/docs/en/get-started) 並選擇支援的 [Claude 模型 ID](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` 和 `ANTHROPIC_MODEL` 為必填項目。你無須設定 `CO_OP_TRANSLATOR_MODEL_CLIENT`；Agent Framework 是預設後端。

將 `ANTHROPIC_BASE_URL` 留空以使用 Anthropic API。只有在使用自訂端點時才設定。

`ANTHROPIC_MAX_TOKENS` 預設為 `8192`，為 Meitei Mayek 等令牌密集的指令碼預留空間。如果你的模型或相容 Anthropic 的端點限制輸出低於此值，請調低設定。

## Azure AI Vision

圖片翻譯預設使用 [Azure OpenAI 上的 GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)。它會使用 Terra 聊天部署；如要使用其他文字模型，則使用名為 `gpt-6.1-terra`的部署。設定 `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` 以使用自訂部署。分開設定 OCR 金鑰不會改變預設值。

如要使用獨立 OCR，請在現有文字供應商旁設定 Document Intelligence Read (Azure OpenAI、OpenAI 或 Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

舊版供應商需要 `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`。Microsoft 將於 **2028 年 9 月 25 日**. [查看遷移步驟](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

如果選用圖片翻譯時設定了 `-img`, `images=True`，或沒有內容類型篩選器，工具會在開始翻譯前驗證 Vision 設定。

## 多組憑證

設定層支援多組憑證，只要在變數名稱後加上相同的索引後綴即可：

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

每組憑證都必須完整。健康檢查會在繼續翻譯前選出一組可用的憑證。

OpenAI 和 Anthropic 支援相同的後綴慣例。憑證組中的所有變數都要使用相同後綴，包括 `OPENAI_BASE_URL_1` 或 `ANTHROPIC_BASE_URL_1`.

## 命令需求

| 命令或 API | 需要 LLM | 需要 Vision | 備註 |
| --- | --- | --- | --- |
| `translate -md` | 是 | 否 | 只翻譯 Markdown。 |
| `translate -nb` | 是 | 否 | 只翻譯筆記本。 |
| `translate -img` | 是 | 是 | 只翻譯圖片。 |
| `translate` 不帶類型旗標 | 是 | 是 | 預設模式包括 Markdown、筆記本和圖片。 |
| `evaluate` | 是 | 否 | 使用 LLM 評估，除非 `--fast` 已選用。 |
| `migrate-links` | 否 | 否 | 執行本機連結遷移，不會呼叫供應商。 |
| `co-op-review` | 否 | 否 | 執行確定性的翻譯結構、新鮮度、Markdown、筆記本和本機連結檢查。 |
| `run_translation(markdown=True)` | 是 | 否 | 以程式方式翻譯 Markdown。 |
| `run_translation(images=True)` | 是 | 是 | 以程式方式翻譯圖片。 |
| `run_review(...)` | 否 | 否 | 以程式方式進行確定性審查。 |

## 輸出目錄

預設文字翻譯輸出：

```text
translations/<language-code>/<source-relative-path>
```

預設已翻譯圖片輸出：

```text
translated_images/<language-code>/<source-relative-path>
```

Python API 可使用 `translations_dir` 和 `image_dir`.
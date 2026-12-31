# Azure AI 設定

使用本指南設定 Azure OpenAI 進行文字及圖像翻譯，或新增獨立的 OCR 服務。

## 從 Azure Vision Image Analysis 遷移

!!! warning "Azure Vision Image Analysis 4.0 將於 2028 年 9 月 25 日停止服務"
    Microsoft 已 [淘汰 Image Analysis 4.0](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis)。服務停止後，要求將會失敗。如要暫時繼續使用此提供者，請明確設定 `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` 並保留 Azure AI Service 憑證。

自 0.25.0 起，若未設定提供者或其值為空，系統會選用 **Azure OpenAI 上的 GPT-6.1 Terra**. 即使已提供獨立 OCR 金鑰，這也會將完整圖像傳送至您設定的 Azure OpenAI 資源。升級前，請確認您的資料處理要求及部署設定。這會影響 `translate -img`、未設定內容類型旗標的執行，以及翻譯圖像的 API 工作流程。僅文字的執行不受影響。

請在專案的 `.env` 檔案或翻譯步驟的 `env` 中選擇以下其中一項。

| 提供者 | 將 `CO_OP_TRANSLATOR_VISION_PROVIDER` 設定為 | 需確認事項 |
| --- | --- | --- |
| [Azure OpenAI 上的 GPT-6.1 Terra](#translate-images-with-azure-openai) | `azure_openai` (預設值) | 設定您的 Terra 部署。無需獨立的 OCR 金鑰或端點。 |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | 保留您的文字模型。請確認 `AZURE_AI_SERVICE_ENDPOINT` 背後的資源支援 Read，且金鑰屬於該資源。 |


Microsoft 的 [OCR 遷移指南](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) 將 Document Intelligence 列為替代方案。切換整個工作流程前，請使用新的提供者測試一張新圖像。現有翻譯可從快取重用。

## 先決條件

- Azure 訂用帳戶。
- 建立或使用 Azure AI 資源及模型部署的權限。
- 存取所選提供者所需的 Azure 資源。

## 建立 Azure AI 專案

1. 開啟 [Azure AI Foundry](https://ai.azure.com).
2. 建立或選取一個專案。
3. 為該專案建立或選取一個 AI 中樞。
4. 建立後開啟專案概覽。

## 部署 Azure OpenAI 模型

1. 在專案中，開啟 <strong>模型及端點</strong>.
2. 選取 <strong>部署模型</strong>.
3. 選擇 `gpt-6.1-terra` 作為預設圖像工作流程的模型，或選擇您偏好的文字模型。
4. 部署模型。
5. 記下端點、部署名稱、模型名稱、API 金鑰及 API 版本。

!!! note
    Azure OpenAI API 版本與 Azure AI Foundry 中顯示的模型版本不同。請為您的部署選擇受支援的 API 版本。

## 使用 Azure OpenAI 翻譯圖像

當 `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`時，圖像會使用您的聊天部署。若使用其他文字模型，圖像預設會使用同一 Azure 資源上名為 `gpt-6.1-terra` 的部署。設定 `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` 可覆寫其中任一名稱。對於編號的憑證組，請使用相符的後綴，例如 `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`。此設定不會改變文字翻譯。Co-op Translator 不會佈建部署或自動切換提供者。

請使用支援圖像輸入、JSON 物件回應，並可在 Azure OpenAI v1 Chat Completions 端點上使用低推理力度的部署。以下範例使用 GPT-6.1 Terra。請將部署名稱替換為您在 Foundry 中選擇的名稱。

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

在一個包含新圖像的小型資料夾上執行 `translate -l ko -img --root-dir ./sample-images --concurrency 1` 。系統會按來源快取現有翻譯，因此單是切換提供者並不會重新處理它們。

- 此模式會將第一個畫格的完整圖像傳送至您設定的 Azure OpenAI 部署。您可以略過獨立 OCR 設定，並省略 `AZURE_AI_SERVICE_*`。標準 Azure OpenAI 設定及健康檢查請保留 API 版本。
- 完成啟動檢查（包括小型圖像測試）後，每張圖像及每種目標語言會傳送一個要求，並傳回來源文字、翻譯及矩形框。回退至編號憑證組可能會增加要求數量。每個部署都必須支援相同的功能。
- 算繪器會保留未變更的文字。矩形框缺失、無效或重疊，以及回應不完整，都會令該圖像在儲存前失敗。明確的空清單則會保留原圖。
- 發佈前請檢查結果。即使文字正確，細小標籤、旋轉文字、換行句子及附近圖示仍可能出現位置錯誤。

## 設定獨立的圖像 OCR

圖像翻譯會擷取文字及像素多邊形、翻譯文字，然後將譯文行重新繪製到來源圖像中。它不會重新生成整張圖像。

如要使用可選的獨立 OCR，請使用 **Document Intelligence Read** 及 API 版本 `2024-11-30`。請使用 Document Intelligence 資源，或支援此 API 的 Foundry/Azure AI Services 資源。使用 `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`選取該資源。OCR 憑證使用下方相同的 `AZURE_AI_SERVICE_*` 變數，包括編號的回退組。

來源 PNG、JPEG 及 WebP 圖像會正規化為 PNG 以供 OCR 使用，且不會改變算繪器的像素格線。與現有算繪器一樣，動畫圖像只會翻譯第一個畫格。

選取 Document Intelligence 時，系統會直接檢查 Read 的連線。

在 Azure AI 專案中，尋找 Azure AI Services 金鑰及端點。

![尋找 Azure AI 服務資訊](../../../docs/assets/find-azure-ai-info.png)

記下：

- Azure AI Service 端點
- Azure AI Service API 金鑰

## 環境變數

將憑證加入您的 `.env` 檔案或 CI 密鑰。

```bash
# Separate OCR with Document Intelligence Read
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"

# Example text provider for translating extracted lines
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

文字模型仍可設定：Terra 只是一個範例，並非硬性要求。如要使用 Luna，請將模型及部署變數設為您可用的 Luna 部署。所選部署必須支援結構化翻譯輸出，並為每個 OCR 文字行保留一項輸出。

您亦可保留已選取的 `azure_openai` ，並將相同的 `AZURE_AI_SERVICE_*` 憑證設為回退選項。如果 Azure OpenAI 傳回無效或遭截斷的圖像回應，Co-op Translator 只會針對該圖像及語言重試，改用 Document Intelligence Read，並以小批次翻譯擷取的文字行。若沒有 OCR 憑證，系統會回報原始回應錯誤。

先執行小型的純圖像翻譯測試：

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

失敗的圖像會列為失敗，並令 CLI 以非零的部分失敗代碼結束。系統不會以看似成功的原圖副本取代它們，並會在下次執行時重試。成功處理但未識別到文字的圖像仍可保留原圖。在記錄明確成功狀態之前建立的圖像中繼資料會重新處理一次，因為舊版中繼資料可能記錄的是失敗後回退至原圖的情況。

Co-op Translator 亦支援可選的回退憑證組。請複製完整的提供者設定組，並加上例如 `_1` 或 `_2`等後綴；回退組中的所有變數必須使用相同後綴。

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## 後續步驟

- 返回 [設定](configuration.md) 以設定本機或 CI 環境變數。
- 使用 [CLI 參考](cli.md) 以執行翻譯命令。
- 使用 [GitHub Actions](github-actions.md) 以自動建立翻譯拉取要求。
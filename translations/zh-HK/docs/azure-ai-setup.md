# Azure AI 設定

使用本指南設定 Azure OpenAI，以進行文字和圖片翻譯，或加入獨立的 OCR 服務。

## 從 Azure Vision Image Analysis 遷移

!!! warning "Azure Vision Image Analysis 4.0 將於 2028 年 9 月 25 日停止服務"
    Microsoft 已 [棄用 Image Analysis 4.0](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis)。服務停止後，要求將會失敗。若要暫時繼續使用此提供者，請明確設定 `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` ，並保留 Azure AI Service 認證。

由 0.25.0 開始，若未設定提供者或提供者為空，系統會選用 **Azure OpenAI 上的 GPT-6.1 Terra**. 即使已提供獨立 OCR 金鑰，這也會將整張圖片傳送至你設定的 Azure OpenAI 資源。升級前，請檢查你的資料處理要求和部署設定。此變更會影響 `translate -img`、未設定內容類型旗標而執行的工作，以及會翻譯圖片的 API 工作流程。純文字工作不受影響。

請在專案的 `.env` 檔案或翻譯步驟的 `env` 中選擇以下其中一個選項。

| 提供者 | 設定 `CO_OP_TRANSLATOR_VISION_PROVIDER` 為 | 檢查事項 |
| --- | --- | --- |
| [Azure OpenAI 上的 GPT-6.1 Terra](#translate-images-with-azure-openai) | `azure_openai` (預設值) | 設定你的 Terra 部署。毋須另設 OCR 金鑰或端點。 |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | 保留你的文字模型。請確認 `AZURE_AI_SERVICE_ENDPOINT` 背後的資源支援 Read，而且金鑰屬於該資源。 |


Microsoft 的 [OCR 遷移指南](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) 列出 Document Intelligence 作為替代方案。切換整個工作流程前，請先使用新提供者測試一張新圖片。現有翻譯可從快取重用。

## 先決條件

- Azure 訂閱。
- 具備建立或使用 Azure AI 資源及模型部署的權限。
- 可存取所選提供者所需的 Azure 資源。

## 建立 Azure AI 專案

1. 開啟 [Azure AI Foundry](https://ai.azure.com).
2. 建立或選取專案。
3. 為專案建立或選取 AI hub。
4. 建立後開啟專案概覽。

## 部署 Azure OpenAI 模型

1. 在專案中開啟 **Models + endpoints**.
2. 選取 **Deploy model**.
3. 選擇 `gpt-6.1-terra` 作為預設圖片工作流程的模型，或選擇你偏好的文字模型。
4. 部署模型。
5. 記下端點、部署名稱、模型名稱、API 金鑰和 API 版本。

!!! note
    Azure OpenAI API 版本與 Azure AI Foundry 顯示的模型版本是分開的。請為你的部署選擇受支援的 API 版本。

## 使用 Azure OpenAI 翻譯圖片

當 `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`時，圖片會使用你的聊天部署。使用其他文字模型時，圖片預設會使用同一 Azure 資源上名為 `gpt-6.1-terra` 的部署。設定 `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` 即可覆寫其中一個名稱。對於編號的認證組，請使用相符的後綴，例如 `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`。此設定絕不會改變文字翻譯。Co-op Translator 不會佈建部署或自動切換提供者。

請使用支援 Azure OpenAI v1 Chat Completions 端點圖片輸入、JSON 物件回應及低推理力度的部署。以下範例使用 GPT-6.1 Terra。請將部署名稱換成你在 Foundry 中選擇的名稱。

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

在小型資料夾上執行 `translate -l ko -img --root-dir ./sample-images --concurrency 1` 並使用新圖片。現有翻譯會按來源快取，因此單純切換提供者不會重新整理翻譯。

- 此模式會將第一個影格的完整內容傳送至你設定的 Azure OpenAI 部署。你可以略過獨立 OCR 設定，並省略 `AZURE_AI_SERVICE_*`。標準 Azure OpenAI 設定和健康檢查請保留 API 版本。
- 完成啟動檢查（包括小型圖片探測）後，每張圖片及每種目標語言會傳送一個要求，並傳回來源文字、翻譯和矩形區域。切換至編號認證組的備用設定可能會增加要求數目。每個部署都必須支援相同功能。
- 轉譯器會讓未變更的文字保持原位。若矩形區域缺失、無效或塌縮，或回應不完整，系統便會在儲存前判定圖片處理失敗。明確傳回空清單則會保留原圖。
- 發佈前請檢查結果。即使字詞正確，小標籤、旋轉文字、換行句子及附近圖示仍可能放錯位置。

## 設定獨立圖片 OCR

圖片翻譯會擷取文字和像素多邊形、翻譯文字，然後將翻譯後的文字行繪製回來源圖片。它不會重新生成整張圖片。

如要選用獨立 OCR，請使用 **Document Intelligence Read** ，並使用 API 版本 `2024-11-30`。請使用 Document Intelligence 資源，或支援此 API 的 Foundry/Azure AI Services 資源。使用 `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`選取該資源。OCR 認證會使用以下相同的 `AZURE_AI_SERVICE_*` 變數，包括編號的備用認證組。

來源 PNG、JPEG 和 WebP 圖片會轉換為 PNG，以供 OCR 使用，而不會改變轉譯器的像素網格。與現有轉譯器一樣，動畫圖片只會翻譯第一個影格。

選取 Document Intelligence 會直接檢查 Read 的連線狀態。

在 Azure AI 專案中找出 Azure AI Services 金鑰和端點。

![尋找 Azure AI 服務資訊](../../../docs/assets/find-azure-ai-info.png)

記下：

- Azure AI Service 端點
- Azure AI Service API 金鑰

## 環境變數

將認證加入你的 `.env` 檔案或 CI 密碼。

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

文字模型仍可設定：Terra 只是範例，並非硬性規定。若要使用 Luna，請將模型和部署變數設定為你可用的 Luna 部署。所選部署必須支援結構化翻譯輸出，並為每個 OCR 文字行保留一項輸出。

你亦可保留已選取的 `azure_openai` ，並將相同的 `AZURE_AI_SERVICE_*` 認證設定為備用選項。如果 Azure OpenAI 傳回無效或遭截斷的圖片回應，Co-op Translator 只會針對該圖片和語言重試，改用 Document Intelligence Read，並分小批次翻譯擷取出的文字行。若沒有 OCR 認證，系統會回報原始回應錯誤。

先執行一次僅翻譯少量圖片的測試：

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

失敗的圖片會列為失敗項目，並以非零的部分失敗 CLI 結束碼退出。系統不會以看似成功的原圖副本取代它們，並會在下次執行時重試。若成功處理的圖片沒有辨識到文字，仍可保留原圖。由於較舊的中繼資料可能記錄了失敗後退回原圖的情況，因此在明確記錄成功狀態前建立的圖片中繼資料會重新處理一次。

Co-op Translator 亦支援選用的備用認證組。複製一組完整的提供者設定，並使用後綴，例如 `_1` 或 `_2`；備用認證組中的所有變數都必須使用相同後綴。

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## 下一步

- 返回 [設定](configuration.md) 以設定本機或 CI 環境變數。
- 使用 [CLI 參考](cli.md) 查閱翻譯指令。
- 使用 [GitHub Actions](github-actions.md) 自動化翻譯拉取要求。
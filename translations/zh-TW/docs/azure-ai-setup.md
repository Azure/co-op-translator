# Azure AI 設定

使用本指南設定 Azure OpenAI 以進行文字與影像翻譯，或新增獨立的 OCR 服務。

## 從 Azure Vision Image Analysis 遷移

!!! warning "Azure Vision Image Analysis 4.0 將於 2028 年 9 月 25 日退役"
    Microsoft 已 [將 Image Analysis 4.0 標示為已淘汰](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis)。服務退役後，要求將會失敗。若要暫時保留此提供者，請明確設定 `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` 並保留 Azure AI Service 認證。

從 0.25.0 開始，若未設定提供者或其值為空，系統會選用 **Azure OpenAI 上的 GPT-6.1 Terra**. 這會將整張影像傳送至您設定的 Azure OpenAI 資源，即使您已提供獨立的 OCR 金鑰也一樣。升級前，請確認您的資料處理需求與部署設定。這會影響 `translate -img`未指定內容類型旗標的執行，以及翻譯影像的 API 工作流程。僅處理文字的執行不受影響。

請在專案的 `.env` 檔案或翻譯步驟的 `env` 中選擇下列其中一個選項。

| 提供者 | 設定 `CO_OP_TRANSLATOR_VISION_PROVIDER` 設為 | 檢查項目 |
| --- | --- | --- |
| [Azure OpenAI 上的 GPT-6.1 Terra](#translate-images-with-azure-openai) | `azure_openai` (預設) | 設定您的 Terra 部署。不需要獨立的 OCR 金鑰或端點。 |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | 保留您的文字模型。請確認 `AZURE_AI_SERVICE_ENDPOINT` 背後的資源支援 Read，且金鑰屬於該資源。 |


Microsoft 的 [OCR 遷移指南](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) 將 Document Intelligence 列為替代方案。切換整個工作流程前，請先使用新的提供者測試一張新影像。您可以從快取重複使用現有的翻譯。

## 必要條件

- Azure 訂用帳戶。
- 具備建立或使用 Azure AI 資源與模型部署的權限。
- 可存取所選提供者所需的 Azure 資源。

## 建立 Azure AI 專案

1. 開啟 [Azure AI Foundry](https://ai.azure.com).
2. 建立或選取專案。
3. 為專案建立或選取 AI 中樞。
4. 建立後開啟專案概觀。

## 部署 Azure OpenAI 模型

1. 在專案中，開啟 **模型 + 端點**.
2. 選取 <strong>部署模型</strong>.
3. 選擇 `gpt-6.1-terra` 作為預設影像工作流程的模型，或選擇您偏好的文字模型。
4. 部署模型。
5. 記下端點、部署名稱、模型名稱、API 金鑰和 API 版本。

!!! note
    Azure OpenAI API 版本與 Azure AI Foundry 中顯示的模型版本不同。請為您的部署選擇受支援的 API 版本。

## 使用 Azure OpenAI 翻譯影像

當 `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`時，影像會使用您的聊天部署。若使用其他文字模型，影像預設會使用同一個 Azure 資源上名為 `gpt-6.1-terra` 的部署。設定 `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` 即可覆寫其中任一名稱。若使用編號的認證組，請使用相符的尾碼，例如 `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`。此設定不會變更文字翻譯。Co-op Translator 不會佈建部署或自動切換提供者。

請使用支援影像輸入、JSON 物件回應，且在 Azure OpenAI v1 Chat Completions 端點上支援低推理程度的部署。以下範例使用 GPT-6.1 Terra。請將部署名稱替換為您在 Foundry 中選擇的名稱。

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

在含有新影像的小型資料夾上執行 `translate -l ko -img --root-dir ./sample-images --concurrency 1` 。系統會依來源快取現有翻譯，因此僅切換提供者不會重新整理這些翻譯。

- 此模式會將第一個畫格的完整影像傳送至您設定的 Azure OpenAI 部署。您可以略過獨立 OCR 的設定，並省略 `AZURE_AI_SERVICE_*`。標準 Azure OpenAI 設定與健康檢查請保留 API 版本。
- 完成包括小型影像探測在內的啟動檢查後，每張影像和每種目標語言會發出一個要求，並傳回來源文字、翻譯和矩形區域。改用編號認證組作為後備時，可能會增加要求數量。每個部署都必須支援相同的功能。
- 轉譯器會將未變更的文字保留原位。若矩形區域遺失、無效或重疊，或回應不完整，系統會在儲存前將該影像判定為失敗。明確提供空清單則會保留原始影像。
- 發布前請檢查結果。即使文字正確，小型標籤、旋轉文字、換行句子和附近的圖示仍可能放置錯誤。

## 設定獨立的影像 OCR

影像翻譯會擷取文字與像素多邊形、翻譯文字，然後將翻譯後的文字行轉回來源影像。它不會重新產生整張影像。

若要選用獨立 OCR，請使用 **Document Intelligence Read** 以及 API 版本 `2024-11-30`。請使用 Document Intelligence 資源，或使用 Foundry/中支援此 API 的 Azure AI Services 資源。使用 `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`選取該資源。OCR 認證使用下方相同的 `AZURE_AI_SERVICE_*` 變數，包括編號的後備組。

來源 PNG、JPEG 和 WebP 影像會正規化為 PNG 以供 OCR 使用，但不會變更轉譯器的像素格線。與現有轉譯器相同，動畫影像只會翻譯第一個畫格。

選取 Document Intelligence 時，系統會直接檢查 Read 的連線。

在您的 Azure AI 專案中，找出 Azure AI Services 金鑰和端點。

![尋找 Azure AI 服務資訊](../../../docs/assets/find-azure-ai-info.png)

請記下：

- Azure AI Service 端點
- Azure AI Service API 金鑰

## 環境變數

將認證新增至您的 `.env` 檔案或 CI 密鑰。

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

文字模型仍可設定：Terra 只是範例，並非硬編碼的必要選項。若要使用 Luna，請將模型和部署變數設為您可用的 Luna 部署。所選部署必須支援結構化翻譯輸出，並為每個 OCR 文字行保留一筆輸出。

您也可以保留 `azure_openai` 為選取狀態，並將相同的 `AZURE_AI_SERVICE_*` 認證設為後備。如果 Azure OpenAI 傳回無效或遭截斷的影像回應，Co-op Translator 只會針對該影像和語言重試，改用 Document Intelligence Read，並以小批次翻譯擷取出的文字行。若未提供 OCR 認證，系統會回報原始回應錯誤。

先執行小型的純影像翻譯：

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

失敗的影像會回報為失敗，CLI 也會以非零的部分失敗代碼結束。系統不會以看似成功的原始影像副本取代失敗影像，並會在下次執行時重試。成功處理但未辨識出文字的影像仍可保留原始影像。由於舊有中繼資料可能記錄的是原始影像後備處理失敗的情況，因此在明確記錄成功狀態前建立的影像中繼資料會重新處理一次。

Co-op Translator 也支援選用的後備認證組。請複製一組完整的提供者設定，並加上尾碼，例如 `_1` 或 `_2`；後備組中的所有變數都必須使用相同的尾碼。

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## 後續步驟

- 返回 [設定](configuration.md) 以設定本機或 CI 環境變數。
- 使用 [CLI 參考](cli.md) 查看翻譯命令。
- 使用 [GitHub Actions](github-actions.md) 自動建立翻譯的提取要求。
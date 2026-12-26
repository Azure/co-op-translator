# 疑難排解

當翻譯作業意外成功、在設定期間失敗，或產生需要審查的輸出時，請參閱此頁面。

## 從這裡開始

1. 先執行範圍明確的命令，例如 `translate -l "ko" -md`.
2. 加入 `-d` 以輸出主控台偵錯記錄。
3. 加入 `-s` 將偵錯記錄儲存至 `<root-dir>/logs/`.
4. 翻譯後執行 `co-op-review` 以檢查新鮮度、結構和本機連結。

```bash
translate -l "ko" -md -d -s
co-op-review -l "ko"
```

## 設定錯誤

### 沒有語言模型提供者

錯誤：

```text
No language model configuration found.
```

修正方式：

- 設定 Azure OpenAI、OpenAI 或 Anthropic。
- 確認變數已設定在執行命令的環境中。
- 若要在本機使用，請將它們放在 `.env` 專案根目錄的檔案中。

請參閱 [設定](configuration.md).

### 影像分析服務退役警告

此警告表示影像翻譯使用的是 Azure Vision Image Analysis 4.0。Microsoft 將於 2028 年 9 月 25 日將其退役。現有呼叫可持續使用至退役為止。 [在本機環境和 CI 工作流程中](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) 選擇替代方案。

### 缺少影像提供者憑證

- 若要使用 Document Intelligence Read，請設定 `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`, `AZURE_AI_SERVICE_API_KEY` 和 `AZURE_AI_SERVICE_ENDPOINT`.
- 若要使用預設的 GPT-6.1 Terra 提供者，請檢查 Azure OpenAI 憑證和部署。若缺少部署，請確認 `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` 已在設定的資源上完成設定。
- 若只要翻譯文字，請使用 `-md`, `-nb` 或同時使用兩者。

### 金鑰或端點無效

可能的症狀包括 `401`、經遮蔽的權限錯誤，或端點存取錯誤。

修正方式：

- 確認金鑰和端點屬於同一個 Azure 資源。
- 使用 `-img`.
- 時，確認資源支援所選的影像提供者。
- 確認 Azure OpenAI 部署名稱和 API 版本與您的部署相符。 `translate -l "ko" -md -d -s`.

## 使用偵錯記錄執行：

沒有檔案經過翻譯

- 常見原因：
- 所選旗標與您的檔案不相符。
- 已存在翻譯後的檔案。
- 來源檔案位於排除的目錄中。

命令是在錯誤的專案根目錄中執行。

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -nb --dry-run
translate -l "ko" -img --dry-run
```

檢查項目： `--root-dir` 若命令是在專案根目錄以外的位置執行，請使用

## 連結行為與預期不同

連結重寫取決於所選的內容類型：

- `-nb` 已納入：筆記本連結可以指向翻譯後的筆記本。
- `-nb` 已排除：筆記本連結可能仍指向來源筆記本。
- `-img` 已納入：影像連結可以指向翻譯後的影像。
- `-img` 已排除：影像連結可能仍指向來源影像。

若所有內部連結都應優先指向翻譯後的輸出，請執行完整的內容翻譯：

```bash
translate -l "ko" -md -nb -img
```

翻譯後執行連結審查：

```bash
co-op-review -l "ko"
```

## Markdown 呈現問題

若翻譯後的 Markdown 呈現不正確：

- 確認 frontmatter 的開頭和結尾都是 `---`.
- 確認來源檔案和翻譯後檔案的程式碼圍欄數量相符。
- 執行 `co-op-review` 以找出常見的結構問題。
- 若輸出已損毀，請重新翻譯特定檔案。

```bash
co-op-review -l "ko" --format github
```

## GitHub Action 已執行，但沒有建立提取要求

若 `peter-evans/create-pull-request` 回報分支沒有領先基底分支，表示工作流程找不到可提交的檔案。

可能原因：

- 翻譯作業沒有產生任何變更。
- `.gitignore` 會排除 `translations/`, `translated_images/`，或翻譯後的筆記本。
- `add-paths` 與產生的輸出目錄不相符。
- 翻譯步驟提前結束。

修正方式：

1. 確認產生的檔案位於 `translations/` 或 `translated_images/`.
2. 確認 `.gitignore` 不會忽略產生的輸出。
3. 使用相符的 `add-paths`:

   ```yaml
   with:
     add-paths: |
       translations/
       translated_images/
   ```

4. 暫時將偵錯旗標加入翻譯命令：

   ```bash
   translate -l "ko" -md -d -s
   ```

5. 確認工作流程權限包含：

   ```yaml
   permissions:
     contents: write
     pull-requests: write
   ```

## 翻譯品質

機器翻譯可能需要人工審查。只有在您需要實驗性的品質評分和低信心內容修復工作流程時，才使用 `evaluate` 。

!!! 警告 "實驗性"
    `evaluate` 可使用規則式和 LLM 式檢查，其評分模型和中繼資料行為也可能變更。除非您的工作流程已準備好因應變更，否則請勿將其納入必要的 CI 閘門。

若要執行確定性的 CI 檢查，請改用 `co-op-review` 。
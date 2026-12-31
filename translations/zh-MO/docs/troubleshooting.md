# 疑難排解

當翻譯工作意外成功、在設定期間失敗，或產生需要檢查的輸出時，請使用此頁面。

## 由此開始

1. 先執行一個範圍較小的指令，例如 `translate -l "ko" -md`.
2. 加上 `-d` 以取得控制台除錯記錄。
3. 加上 `-s` 以將除錯記錄儲存至 `<root-dir>/logs/`.
4. 翻譯後執行 `co-op-review` 以檢查檔案是否最新、結構及本地連結。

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

修正方法：

- 設定 Azure OpenAI、OpenAI 或 Anthropic。
- 確認變數存在於執行指令的環境中。
- 如在本機使用，請將它們放入 `.env` （位於專案根目錄）。

請參閱 [設定](configuration.md).

### 圖像分析即將退役警告

此警告表示圖像翻譯正在使用 Azure Vision Image Analysis 4.0。Microsoft 將於 2028 年 9 月 25 日將其退役。現有呼叫可繼續使用，直至退役為止。 [選擇替代方案](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) 並在本機環境及 CI 工作流程中設定。

### 缺少圖像提供者憑證

- 如使用 Document Intelligence Read，請設定 `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`, `AZURE_AI_SERVICE_API_KEY` 以及 `AZURE_AI_SERVICE_ENDPOINT`.
- 如使用預設的 GPT-6.1 Terra 提供者，請檢查 Azure OpenAI 憑證及部署。如果找不到部署，請確認 `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` 是否已在已設定的資源上部署。
- 若只翻譯文字，請使用 `-md`, `-nb` 或兩者皆用。

### 金鑰或端點無效

可能出現的症狀包括 `401`、經遮蔽的權限錯誤或端點存取錯誤。

修正方法：

- 確認金鑰與端點屬於同一個 Azure 資源。
- 確認資源是否支援所選的圖像提供者（使用 `-img`.
- 確認 Azure OpenAI 部署名稱及 API 版本與您的部署相符。
- 啟用除錯記錄執行： `translate -l "ko" -md -d -s`.

## 沒有檔案獲得翻譯

常見原因：

- 所選旗標與檔案不相符。
- 已有翻譯後的檔案。
- 來源檔案位於排除的目錄內。
- 指令並非在正確的專案根目錄中執行。

檢查項目：

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -nb --dry-run
translate -l "ko" -img --dry-run
```

在專案根目錄以外執行指令時，請使用 `--root-dir` 。

## 連結行為異常

連結重寫取決於所選的內容類型：

- `-nb` 已納入：筆記本連結可指向已翻譯的筆記本。
- `-nb` 未納入：筆記本連結可能仍指向來源筆記本。
- `-img` 已納入：圖像連結可指向已翻譯的圖像。
- `-img` 未納入：圖像連結可能仍指向來源圖像。

如需所有內部連結優先指向已翻譯的輸出，請執行完整內容翻譯：

```bash
translate -l "ko" -md -nb -img
```

翻譯後執行連結檢查：

```bash
co-op-review -l "ko"
```

## Markdown 呈現問題

如果翻譯後的 Markdown 呈現不正確：

- 確認 frontmatter 的起始與結尾均為 `---`.
- 確認來源檔案與翻譯檔案中的程式碼圍欄數量相同。
- 執行 `co-op-review` 以找出常見的結構問題。
- 如果輸出遭到破壞，請重新翻譯該檔案。

```bash
co-op-review -l "ko" --format github
```

## GitHub Action 已執行，但未建立提取要求

如果 `peter-evans/create-pull-request` 回報分支並未領先基底分支，表示工作流程沒有找到可提交的檔案。

可能原因：

- 翻譯工作沒有產生任何變更。
- `.gitignore` 會排除 `translations/`, `translated_images/`，或已翻譯的筆記本。
- `add-paths` 與產生的輸出目錄不相符。
- 翻譯步驟提早結束。

修正方法：

1. 確認產生的檔案存在於 `translations/` 或 `translated_images/`.
2. 確認 `.gitignore` 不會忽略產生的輸出。
3. 使用相符的 `add-paths`:

   ```yaml
   with:
     add-paths: |
       translations/
       translated_images/
   ```

4. 暫時將除錯旗標加入翻譯指令：

   ```bash
   translate -l "ko" -md -d -s
   ```

5. 確認工作流程權限包括：

   ```yaml
   permissions:
     contents: write
     pull-requests: write
   ```

## 翻譯品質

機器翻譯可能需要人工審閱。使用 `evaluate` 時，僅限於您需要實驗性品質評分及低信心修復工作流程的情況。

!!! 警告「實驗性」
    `evaluate` 可使用規則式及以 LLM 為基礎的檢查，其評分模型及中繼資料行為可能會有所變更。除非您的工作流程已準備好應對變更，否則不要將其納入必要的 CI 閘門。

如需確定性的 CI 檢查，請改用 `co-op-review` 即可。
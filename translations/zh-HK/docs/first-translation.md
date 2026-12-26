# 翻譯、編輯及審閱一個小型專案

由兩個簡短的 Markdown 檔案和一種目標語言開始。你會看到翻譯寫在哪裏、來源內容變更後會發生甚麼事，以及如何檢查結果。

## 記錄結果

此範例於 2026 年 9 月 19 日使用 Co-op Translator 0.21.0 和 Azure OpenAI 執行 (`gpt-5-mini`)。未修改的 CLI 指令透過 Click 的 `CliRunner` 執行，使用已建置的 wheel 和現有的 Python 相依套件。

| 步驟 | 結果 |
| --- | --- |
| 預覽 | 結束代碼 0；未要求模型翻譯 |
| 初始翻譯 | 結束代碼 0；27.36 秒 |
| 初次審閱 | 結束代碼 0 |
| 編輯 README 並審閱 | 結束代碼 1；偵測到翻譯已過時 |
| 更新翻譯 | 結束代碼 0；22.17 秒 |
| 更新後審閱 | 結束代碼 0；沒有錯誤或警告 |
| 未變更的指南 | README 更新前後的位元組完全相同 |
| 再次執行 | 所有翻譯檔案的雜湊值均相同 |

這些是個別執行的測量結果，並非效能保證。未計算設定所需時間；亦未測量供應商收費。即使內容沒有變更，執行時仍可能進行供應商健康狀態檢查。

查看 [初始翻譯](../../../docs/assets/demo/before.txt), [更新後的翻譯](../../../docs/assets/demo/after.txt), [完整翻譯差異](../../../docs/assets/demo/update.diff), [過時的審閱結果](../../../docs/assets/demo/review-stale.txt), [最終審閱結果](../../../docs/assets/demo/review-after.txt)，以及 [執行詳情](../../../docs/assets/demo/results.json)。如擷取的差異所示，翻譯整個檔案可能會改動其他措辭。兩份文字產物均保留了自動產生的免責聲明。

人工審閱仍然重要：擷取的更新使用了 `[사용 가이드](guide.md)을`；韓語助詞應為 `[사용 가이드](guide.md)를`。文字產物會保留此輸出原貌，而不會將經編輯的翻譯冒充為模型輸出。儘管措辭有此問題，結構審閱仍然通過。

## 1. 準備一個小型資料夾

使用 Python 3.11–3.14 和 [虛擬環境設定](configuration.md#local-runtime-setup)。以下固定版本可重現記錄中的 0.21.0 範例；但這並非新專案建議使用的版本。若要進行新設定，請依照設定指南。 [代理工作流程](agents.md) 需要 0.22.0 或更新版本。

如要重現此範例，請安裝記錄中使用的版本：

```bash
python -m pip install co-op-translator==0.21.0
mkdir translation-demo
cd translation-demo
git init
```

下載 [README.txt](../../../docs/assets/demo/README.txt) 和 [guide.txt](../../../docs/assets/demo/guide.txt) 到此資料夾，並分別儲存為 `README.md` 和 `guide.md`。這些是虛構的小型專案文件；毋須安裝任何應用程式。

README 包含一個程式碼區塊，以及一個連往 `guide.md`的連結。其最後一句是：

```text
Notes are saved locally.
```

此資料夾只保留這兩份來源文件。以下所有指令均在 `translation-demo` 中執行，並適用於 Bash 和 PowerShell。

## 2. 無需憑證即可預覽

```bash
translate -l "ko" -md --dry-run
```

預覽會估算翻譯工作量，不會呼叫模型或寫入翻譯。Token 估算並非收費報價。首次執行應會將兩個 Markdown 檔案識別為新工作。

## 3. 選擇供應商並翻譯

使用 [設定指南](configuration.md)設定其中一個供應商：Azure OpenAI、OpenAI 或 Anthropic。使用 OpenAI 和 Anthropic 進行文字翻譯毋須 Azure 帳戶。此範例不需要圖像服務。

如果你使用本機 `.env` 檔案，請將 `.env` 加入此資料夾的 `.gitignore`。翻譯呼叫會使用你的供應商帳戶，並可能產生費用。

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

開啟 `translations/ko/README.md` 和 `translations/ko/guide.md`。檢查韓語措辭、程式碼區塊，以及翻譯後的 README 中連往翻譯後指南的連結。輸出措辭會因模型而異。

`co-op-review` 會檢查內容是否為最新、結構是否正確，以及本機連結。檢查通過並不代表語言準確無誤。繼續之前，請先處理所有回報的錯誤。

使用 Git 記錄成功的基準狀態 (如有需要，請先設定你的 Git 身分):

```bash
git add README.md guide.md translations
git commit -m "Record initial Korean translation"
```

## 4. 變更來源內容

在 `README.md`中，將 `Notes are saved locally.` 替換為：

```text
Notes are saved locally as Markdown files.
```

保持 `guide.md` 不變。然後執行：

```bash
co-op-review -l "ko"
translate -l "ko" -md --dry-run
```

審閱應會回報 README 翻譯已過時，並以失敗狀態結束。這是預期的中間狀態。預覽應會指出已變更的 README 需要處理。

## 5. 更新並檢查差異

```bash
translate -l "ko" -md
git diff -- README.md translations/ko/README.md
git diff -- translations/ko/guide.md
co-op-review -l "ko"
```

檢查實際差異：預設 CLI 會重新翻譯已變更的檔案，因此模型亦可能修改該檔案中的其他措辭。未變更的指南不應有差異。審閱不應再回報 README 已過時；如有其他發現，請調查，而非置之不理。

如要保留人工編輯的 Markdown 區塊，必須在 [Python API](api.md)中使用可選的翻譯狀態供應商。這些 CLI 指令不會啟用此功能。

## 6. 在沒有變更的情況下再次執行

提交更新後的來源檔案和翻譯：

```bash
git add README.md translations
git commit -m "Update Korean translation after source edit"
translate -l "ko" -md
git diff --exit-code -- translations
```

如果翻譯已是最新而設定亦沒有變更，翻譯器便會略過這些檔案。最後的 Git 指令應不會產生差異，並會成功結束。

## 後續步驟

- [只翻譯 README，並開啟一個 pull request](github-actions.md#your-first-readme-translation-pr).
- [選擇 CLI、Python API 或 MCP](workflows.md).
- [無需編碼即可回報翻譯問題](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml).
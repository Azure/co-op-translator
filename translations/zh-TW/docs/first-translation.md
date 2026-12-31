# 翻譯、編輯及審閱小型專案

從兩個簡短的 Markdown 檔案和一種目標語言開始。您將了解翻譯內容的存放位置、來源變更後會發生什麼事，以及如何檢查結果。

## 記錄的結果

此範例於 2026 年 9 月 19 日使用 Co-op Translator 0.21.0 和 Azure OpenAI 執行 (`gpt-5-mini`)。未修改的 CLI 命令是透過 Click 的 `CliRunner` ，使用建置好的 wheel 和現有的 Python 相依套件執行。

| 步驟 | 結果 |
| --- | --- |
| 預覽 | 結束碼 0；未要求模型翻譯 |
| 初次翻譯 | 結束碼 0；27.36 秒 |
| 初次審閱 | 結束碼 0 |
| 編輯 README 並審閱 | 結束碼 1；偵測到翻譯已過時 |
| 更新翻譯 | 結束碼 0；22.17 秒 |
| 更新後審閱 | 結束碼 0；沒有錯誤或警告 |
| 未變更的指南 | README 更新前後的位元組完全相同 |
| 再次執行 | 所有翻譯檔案的雜湊值相同，結束碼 0 |

這些是個別執行的測量結果，並非效能保證。未計入設定時間；未測量服務提供者的費用。即使內容未變更，再次執行時仍可能進行服務提供者健康檢查。

檢視 [初次翻譯](../../../docs/assets/demo/before.txt), [更新後的翻譯](../../../docs/assets/demo/after.txt), [完整翻譯差異](../../../docs/assets/demo/update.diff), [過時審閱結果](../../../docs/assets/demo/review-stale.txt), [最終審閱結果](../../../docs/assets/demo/review-after.txt)，以及 [執行詳細資訊](../../../docs/assets/demo/results.json)。如擷取的差異所示，整份檔案翻譯可能會變更其他措辭。兩份文字產出都保留了產生的免責聲明。

人工審閱仍然重要：擷取的更新使用了 `[사용 가이드](guide.md)을`；韓文助詞應該是 `[사용 가이드](guide.md)를`。文字產出會原樣保留此輸出，而不會將編輯過的翻譯呈現為模型輸出。即使有此措辭問題，結構審閱仍然通過。

## 1. 準備一個小型資料夾

使用 Python 3.11–3.14，並參照 [虛擬環境設定說明](configuration.md#local-runtime-setup)。以下固定的版本可重現記錄中的 0.21.0 範例；這不是新專案建議使用的版本。若要進行新的設定，請依照設定指南操作。 [代理程式工作流程](agents.md) 需要 0.22.0 或更新版本。

若要重現此範例，請安裝記錄中使用的版本：

```bash
python -m pip install co-op-translator==0.21.0
mkdir translation-demo
cd translation-demo
git init
```

下載 [README.txt](../../../docs/assets/demo/README.txt) 和 [guide.txt](../../../docs/assets/demo/guide.txt) 放入此資料夾，並分別另存為 `README.md` 和 `guide.md`。這是虛構的小型專案文件；不需要安裝任何應用程式。

README 包含一個程式碼區塊，以及一個連結至 `guide.md`的連結。最後一句是：

```text
Notes are saved locally.
```

此資料夾中只保留這兩份來源文件。接下來的所有命令都在 `translation-demo` 內執行，且適用於 Bash 和 PowerShell。

## 2. 不使用認證資訊進行預覽

```bash
translate -l "ko" -md --dry-run
```

預覽會估算翻譯工作量，不會呼叫模型或寫入翻譯內容。Token 數量估算並非費用報價。首次執行應會將這兩個 Markdown 檔案都列為新工作。

## 3. 選擇服務提供者並翻譯

使用 [設定指南](configuration.md)設定其中一個服務提供者：Azure OpenAI、OpenAI 或 Anthropic。OpenAI 和 Anthropic 的文字翻譯不需要 Azure 帳戶。此範例不需要影像服務。

如果使用本機的 `.env` 檔案，請將 `.env` 加入此資料夾的 `.gitignore`。翻譯呼叫會使用您的服務提供者帳戶，並可能產生費用。

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

開啟 `translations/ko/README.md` 和 `translations/ko/guide.md`。檢查韓文措辭、程式碼區塊，以及從翻譯後的 README 連結至翻譯後指南的連結。輸出措辭會因模型而異。

`co-op-review` 會檢查內容是否為最新、結構是否正確，以及本機連結是否有效。審閱通過並不代表語言準確無誤。請先解決回報的任何錯誤，再繼續操作。

使用 Git 記錄成功的基準狀態 (如有需要，請先設定 Git 身分):

```bash
git add README.md guide.md translations
git commit -m "Record initial Korean translation"
```

## 4. 變更來源

在 `README.md`中，將 `Notes are saved locally.` 替換為：

```text
Notes are saved locally as Markdown files.
```

保持 `guide.md` 不變。接著執行：

```bash
co-op-review -l "ko"
translate -l "ko" -md --dry-run
```

審閱結果應會指出 README 翻譯已過時，並以失敗狀態結束。這是預期的中間狀態。預覽應會指出變更後的 README 有待處理的翻譯工作。

## 5. 更新並檢查差異

```bash
translate -l "ko" -md
git diff -- README.md translations/ko/README.md
git diff -- translations/ko/guide.md
co-op-review -l "ko"
```

檢查實際差異：預設 CLI 會重新翻譯已變更的檔案，因此模型也可能修改該檔案中的其他措辭。未變更的指南不應有差異。審閱結果不應再指出 README 已過時；若有其他發現，請查明原因，而不要忽略。

若要保留人工編輯的 Markdown 區塊，必須在 [Python API](api.md)中使用選用的翻譯狀態提供者。這些 CLI 命令不會啟用此功能。

## 6. 在沒有變更的情況下再次執行

提交更新後的來源檔案和翻譯：

```bash
git add README.md translations
git commit -m "Update Korean translation after source edit"
translate -l "ko" -md
git diff --exit-code -- translations
```

若翻譯已是最新，且設定未變更，翻譯器就會略過這些檔案。最後的 Git 命令應不會產生差異，並會成功結束。

## 接下來的步驟

- [只翻譯 README 並開啟提取要求](github-actions.md#your-first-readme-translation-pr).
- [選擇 CLI、Python API 或 MCP](workflows.md).
- [不需編寫程式碼即可回報翻譯問題](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml).
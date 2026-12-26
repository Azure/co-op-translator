# CLI 參考

Co-op Translator 會安裝以下命令列進入點：

- `translate`
- `evaluate`
- `migrate-links`
- `co-op-review`
- `co-op-translator-mcp`

「 `translate`, `evaluate`, `migrate-links`」及 `co-op-review` 會透過 `co_op_translator.__main__`分派命令，並根據呼叫的指令碼名稱選取命令實作。MCP 伺服器直接使用 `co_op_translator.mcp.server` 。

如果你正在 CLI、Python API 和 MCP 之間作選擇，請先參閱 [選擇工作流程](workflows.md).

## 主控台輸出

互動式終端機會使用 Rich 格式顯示命令標題、進度和摘要。CI 和非互動式輸出會自動改用純文字。

設定 `CO_OP_TRANSLATOR_OUTPUT_STYLE=plain` 以強制使用純文字輸出，或設定 `CO_OP_TRANSLATOR_OUTPUT_STYLE=rich` 以強制使用 Rich 輸出。設定 `CO_OP_TRANSLATOR_NO_PROGRESS=1` 可保留摘要，同時停用即時進度列。

使用 `translate --json-events progress.ndjson` 讓其他系統取得
機器可讀的進度。CLI 仍會輸出面向使用者的內容，而
NDJSON 檔案則會收到具版本資訊的 `co-op.translation.event.v1` 事件，包含
等穩定欄位 `type`, `stage_key`, `completed`, `total`及
`current_path`.

## 首次使用 CLI 的流程

如果你要在終端機使用 Co-op Translator，請從這裡開始：

1. 按照 [設定](configuration.md).
2. 選擇你要翻譯的內容類型。
3. 先執行範圍較小的命令，例如只翻譯 Markdown。
4. 在大型儲存庫變更前使用 `--dry-run` 。
5. 翻譯後使用 `co-op-review` 檢查結構和內容是否最新。

| 目標 | 建議使用的起始命令 |
| --- | --- |
| 翻譯 Markdown 文件 | `translate -l "ko" -md` |
| 翻譯筆記本 | `translate -l "ko" -nb` |
| 翻譯圖片文字 | `translate -l "ko" -img` |
| 預覽變更而不寫入檔案 | `translate -l "ko" -md --dry-run` |
| 檢視現有翻譯 | `co-op-review -l "ko"` |
| 更新筆記本和 Markdown 連結 | `migrate-links -l "ko" --dry-run` |
| 向 MCP 用戶端提供工具 | 設定 [MCP 伺服器](mcp.md) 而非直接執行 CLI 命令。 |

## translate

將 Markdown 檔案、筆記本和圖片文字翻譯成一種或多種目標語言。

```bash
translate -l "ko ja fr"
```

### 常見範例

只翻譯 Markdown：

```bash
translate -l "de" -md
```

只翻譯筆記本：

```bash
translate -l "zh-CN" -nb
```

將文件翻譯寫入 `docs/i18n/<lang>/`:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md
```

`--source` 是 `--root-dir`的別名，而 `--output` 是
`--translations-dir`的別名。位於來源目錄內的輸出路徑（例如
`--source docs --output docs/i18n`）會正確解析，並自動從來源搜尋中
排除。翻譯、檢視和連結遷移均採用相同的路徑模型。圖片輸出會保留在
之下。若沒有
`<source>/translated_images/`，文字輸出預設為 `--output`。
`<source>/translations/`.

限制搜尋範圍，並從 UTF-8 格式的上下文檔案載入專案術語：

```bash
translate --source docs --output docs/i18n -l "ko" -md \
  --include "guides/**/*.md" --exclude "archive/**" \
  --context-file translation-context.md --non-interactive
```

上下文會在 Co-op Translator 強制執行的 Markdown 保護
規則之後插入，因此無法停用對程式碼或連結目的地的保留。

翻譯 Markdown 和圖片：

```bash
translate -l "pt-BR" -md -img
```

刪除並重新建立現有翻譯，以更新內容：

```bash
translate -l "ko" -u
```

以非互動模式執行：

```bash
translate -l "ko ja" -md -y
```

儲存記錄：

```bash
translate -l "ko" -s
```

寫入結構化進度事件：

```bash
translate -l "ko ja" -md --json-events progress.ndjson
```

在大型執行前建立計劃：

```bash
translate --source docs --output docs/i18n -l "ko ja" -md \
  --include "**/*.md" --dry-run --plan-json plan.json
```

執行期間， `--dry-run`, `--plan-json` 是唯一會寫入的指定輸出檔案。
無須提供服務供應商憑證。

### 文字並行處理

使用 `--concurrency` 同時處理多組文字檔案/語言配對：

```bash
translate -l "ko ja fr" -md -nb --concurrency 4
```

預設值為 `1`，以循序方式執行。值必須是正整數。此限制適用於每個文字階段中新舊 Markdown
和筆記本翻譯、格式重試、
以及僅包含 README 的語言。 `--fix`同一檔案中的區塊和筆記本儲存格會維持原有處理次序。
圖片翻譯的並行處理方式不變。
選擇符合服務供應商請求和 Token 配額的值；如果

服務供應商對請求進行限流，請降低此值。此設定限制同時執行的檔案
語言工作，/而非每分鐘請求數。
仍是本機估算值，不會啟動任何 `--dry-run` 翻譯工作程序。
選項

### 選項

| 必須提供 | 說明 | 是 |
| --- | --- | --- |
| `-l`, `--language-codes` | 以空格分隔的語言代碼，例如 | 或 `"es fr de"`否 `"all"`. |
| `-r`, `--root-dir`, `--source` | 來源根目錄。預設為目前目錄。 | 否 |
| `--translations-dir`, `--output` | Markdown 和筆記本的輸出目錄。相對路徑會解析至來源目錄之下，除非路徑已包含來源前綴；預設為 | 否 `translations`. |
| `--include` | 納入符合此 glob 模式的來源路徑。可重複指定多個模式。 | 否 |
| `--exclude` | 排除符合此 glob 模式的來源路徑。可重複指定多個模式。 | 否 |
| `--context-file` | 在強制執行語法保留規則後套用的 UTF-8 術語和風格指示。 | 否 |
| `--concurrency` | 同時進行的文字檔案 | 語言翻譯上限。必須為正整數；預設為/。 `1`. |
| `-u`, `--update` | 否 | 刪除所選語言的現有翻譯並重新建立。 |
| `-img`, `--images` | 否 | 只翻譯圖片檔案。 |
| `-md`, `--markdown` | 否 | 只翻譯 Markdown 檔案。 |
| `-nb`, `--notebook` | 否 | 只翻譯 Jupyter 筆記本檔案。 |
| `-d`, `--debug` | 否 | 在主控台啟用偵錯記錄。 |
| `-s`, `--save-logs` | 否 | 將 DEBUG 級別的記錄儲存至 `<root-dir>/logs/`. |
| `--json-events` | 否 | 以 NDJSON 格式寫入機器可讀的翻譯進度事件。 |
| `--plan-json` | 否 | 寫入具版本資訊的 JSON 翻譯計劃。在執行 `--dry-run`. |
| `-x`, `--fix` | 期間，此功能仍會啟用。 | 根據先前的評估結果，重新翻譯信心度較低的 Markdown 檔案。 |
| `-c`, `--min-confidence` | 否 | 「信心度」的門檻 `--fix`。預設為 `0.7`. |
| `--add-disclaimer`, `--no-disclaimer` | 否 | 新增或停用機器翻譯免責聲明。CLI 預設會啟用此功能。 |
| `-f`, `--fast` | 否 | 已棄用的快速圖片模式。 |
| `-y`, `--yes`, `--non-interactive` | 否 | 自動確認提示，適用於 CI 和代理程式執行。 |
| `--repo-url` | 否 | README 語言表格稀疏檢出提示所使用的儲存庫 URL。 |
| `--migrate-language-folders` | 否 | 將舊版別名資料夾（例如 `cn` 或 `tw`）重新命名為標準 BCP 47 資料夾。 |
| `--dry-run` | 否 | 預覽語言資料夾遷移和翻譯估算，而不寫入檔案。 |

如果沒有提供類型旗標， `translate` 會處理 Markdown、筆記本和圖片。圖片預設使用 Azure OpenAI 上的 GPT-6.1 Terra。 [設定 Terra 或選擇其他 OCR](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

## evaluate

評估某一語言的 Markdown 翻譯品質。

!!! 警告「實驗性」
    `evaluate` 此功能屬實驗性質。它可使用規則式和 LLM 式品質檢查，將評估結果寫入翻譯中繼資料；其評分模型和中繼資料處理方式可能會改變。

```bash
evaluate -l "ko"
```

### 常見範例

使用更嚴格的低信心度門檻：

```bash
evaluate -l "es" -c 0.8
```

只執行規則式檢查：

```bash
evaluate -l "fr" -f
```

只執行 LLM 式檢查：

```bash
evaluate -l "ja" -D
```

### 選項

| 選項 | 必須提供 | 說明 |
| --- | --- | --- |
| `-l`, `--language-code` | 是 | 要評估的單一語言代碼。別名代碼會轉換為標準形式。 |
| `-r`, `--root-dir` | 否 | 專案根目錄。預設為目前目錄。 |
| `-c`, `--min-confidence` | 否 | 列出低信心度翻譯時使用的門檻。預設為 `0.7`. |
| `-d`, `--debug` | 否 | 啟用偵錯記錄。 |
| `-s`, `--save-logs` | 否 | 將 DEBUG 級別的記錄儲存至 `<root-dir>/logs/`. |
| `-f`, `--fast` | 否 | 只執行規則式評估。 |
| `-D`, `--deep` | 否 | 只執行 LLM 式評估。 |

預設情況下， `evaluate` 會同時使用規則式和 LLM 式評估。結果會寫入翻譯中繼資料，並在主控台中摘要顯示。

## co-op-review

執行確定性的翻譯維護檢查，無須 API 憑證。

!!! 註「Beta」
    `co-op-review` 這是 beta 版的確定性檢視命令。它不會呼叫模型服務供應商或寫入檔案，但其檢查項目和問題輸出結構可能會有所變動。

```bash
co-op-review -l "ko"
```

### 常見範例

檢視目前目錄中的韓語和日語翻譯：

```bash
co-op-review -l "ko ja"
```

檢視指定的專案根目錄：

```bash
co-op-review -l "fr" -r ./my-course
```

在僅翻譯 README 後，只檢視 README：

```bash
translate -l "ko" --readme-only -y
co-op-review -l "ko" --readme-only --format github
```

`--readme-only` 會忽略其他文件和巢狀 README。如果根目錄
`README.md` 不存在，命令便會失敗。若與 `--changed-from`一併使用，則只會在來源檔案有變更時檢視 README。僅翻譯 README 不會
變更來源 README，亦會保留任何共用區段標記。
只檢視相對於基準參照已變更的來源檔案：

為 CI 摘要輸出 GitHub Flavored Markdown 格式：

```bash
co-op-review -l "ko" --changed-from origin/main
```

以 JSON 格式輸出具版本資訊的驗證報告：

```bash
co-op-review -l "ko ja" --changed-from origin/main --format github
```

選項

```bash
co-op-review --source docs --output docs/i18n -l "ko" --format json
```

### 選項

| 必須提供 | 說明 | 否 |
| --- | --- | --- |
| `-l`, `--language-code` | 要檢視的語言代碼。可多次指定，或以空格分隔的值傳入。預設為所有找到的翻譯語言。 | 否 |
| `-r`, `--root-dir`, `--source` | 來源根目錄。預設為目前目錄。 | 否 |
| `--translations-dir`, `--output` | 翻譯輸出目錄。預設為來源目錄之下的 | 。 `translations` 否 |
| `--include` | 納入符合此 glob 模式的來源路徑。可重複指定多個模式。 | 否 |
| `--exclude` | 排除符合此 glob 模式的來源路徑。可重複指定多個模式。 | 否 |
| `--changed-from` | 用來將檢視範圍限制在已變更來源檔案的 Git 參照。 | 否 |
| `--readme-only` | 只檢視根目錄中的 | 翻譯。 `README.md` 否 |
| `--format` | 輸出格式： | 、或 `text`, `github`。預設為 `json`。 `text`. |

`co-op-review` 會檢查翻譯是否缺漏或過時、Markdown 和筆記本結構、受保護的程式碼字面值、本機連結、缺漏或重複的文字區塊，以及可疑的未變更英文文字。完整度和未翻譯文字檢查採用確定性的啟發式方法；它們會指出可疑的輸出，但
不能證明語言品質。連結缺漏和可疑文字預設只會發出警告；結構、時效性、區塊缺漏和受保護字面值問題則
會令命令失敗。
翻譯
文字
內容
無法

## 完成

為代理程式、編輯器和相容 MCP 的用戶端執行 Co-op Translator MCP 伺服器。

```bash
co-op-translator-mcp
```

預設傳輸方式為 `stdio`。如需用戶端設定、工具、資源和安全注意事項，請參閱 [MCP 伺服器](mcp.md) 指南。

### 選項

| 選項 | 必須提供 | 說明 |
| --- | --- | --- |
| `--transport` | 否 | MCP 傳輸方式： `stdio`, `streamable-http`，或 `sse`。預設為 `stdio`. |

## migrate-links

重新處理已翻譯的 Markdown 檔案，並更新筆記本連結，讓它們在有已翻譯筆記本時指向該筆記本。

```bash
migrate-links -l "ko ja"
```

### 常見範例

預覽連結更新：

```bash
migrate-links -l "ko" --dry-run
```

處理所有支援的語言，不作確認：

```bash
migrate-links -l "all" -y
```

只在有已翻譯筆記本時才改寫連結：

```bash
migrate-links -l "ko" --no-fallback-to-original
```

### 選項

| 選項 | 必要 | 說明 |
| --- | --- | --- |
| `-l`, `--language-codes` | 是 | 以空格分隔的語言代碼，或 `"all"`. |
| `-r`, `--root-dir`, `--source` | 否 | 來源根目錄。預設為目前目錄。 |
| `--translations-dir`, `--output` | 否 | 翻譯輸出目錄。預設為 `translations` （位於來源目錄之下）。 |
| `--include` | 否 | 納入符合此 glob 模式的來源路徑。可重複使用以指定多個模式。 |
| `--exclude` | 否 | 排除符合此 glob 模式的來源路徑。可重複使用以指定多個模式。 |
| `--image-dir` | 否 | 相對於根目錄的已翻譯圖片目錄。預設為 `translated_images`. |
| `--dry-run` | 否 | 顯示將會變更的檔案，但不寫入更新。 |
| `--fallback-to-original`, `--no-fallback-to-original` | 否 | 找不到已翻譯筆記本時，使用原始筆記本連結。預設為啟用。 |
| `-d`, `--debug` | 否 | 啟用除錯記錄。 |
| `-s`, `--save-logs` | 否 | 將 DEBUG 級別的記錄儲存至 `<root-dir>/logs/`. |
| `-y`, `--yes`, `--non-interactive` | 否 | 處理所有語言時自動確認提示。 |

## 機器可讀取的結構描述

所有結構描述名稱均有版本標記。可在同一
版本內新增欄位；使用者應忽略不認識的欄位。

- `co-op.translation.plan.v1` 包含 `source`, `output`, `include`,
  `exclude`, `languages`, `new_files`, `outdated_files`, `current_files`,
  `estimated_words`, `estimated_tokens`，以及 `api_required`。每個檔案項目
  具有 `file` 及 `language`。多根目錄 API 計劃會將個別計劃包裝在
  `plans`.
- `co-op.translation.event.v1` 每行一個 JSON 物件。每個事件
  具有 `schema`, `type`, `run_id`，以及 `timestamp`。視乎 `type`而定，它
  可能包含 `file`, `language`, `block`, `attempt`、階段進度、Token
  及字數估算，或最終 `translated` 及 `failed` 計數。事件絕不
  包含憑證、供應商機密資料、提示或已翻譯文件
  內容。
- `co-op.translation.verification.v1` 包含已解析的根目錄、來源檔案、
  語言、狀態、問題數量、驗證布林值及問題記錄。
  驗證布林值涵蓋來源是否為最新、Markdown 結構、
  完整性啟發式檢查、受保護的字面值及連結。

## 結束代碼

面向自動化的命令會使用以下程序結束代碼：

| 代碼 | 含義 |
| ---: | --- |
| `0` | 成功。 |
| `1` | 驗證結果，包括驗證報告未通過。 |
| `2` | 其他檔案完成後發生部分翻譯失敗。 |
| `3` | 設定或路徑無效，或缺少必要的供應商設定。 |
| `4` | 執行時發生致命錯誤。 |

成功且未變更的檔案會根據其來源雜湊值略過，因此
中斷的執行可按檔案為單位恢復。失敗的檔案會在
下次執行時重試。目前不支援保存區塊層級的恢復狀態。

在呼叫模型之前，Markdown 翻譯會保護圍欄式、縮排式及行內程式碼。
此外，也會保護 HTTP(S) URL、GitHub 片段目的地、Markdown
連結和圖片目的地，以及 `href`/`src` HTML 屬性。人類可讀的
標籤和正文仍可供翻譯。請將環境變數
名稱、命令、路徑、產品名稱及程式識別碼放在程式碼區段中，
或使用 `--context-file`.

## 環境

命令需要供應商憑證時，請設定以下其中一組供應商設定。 `translate --dry-run` 及 `co-op-review` 無需供應商憑證：

```bash
# Azure OpenAI
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# Or OpenAI
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"

# Or Anthropic
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

圖片預設使用 [Azure OpenAI 上的 GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)。如要改用獨立的 OCR，請按以下方式設定 Document Intelligence Read。

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

## 輸出配置

文字翻譯會寫入以下位置：

```text
translations/<language-code>/<original-path>
```

已翻譯圖片的輸出會寫入以下位置：

```text
translated_images/<language-code>/<original-path>
```

例如，將 `README.md` 及 `docs/setup.md` 翻譯成韓文後會產生：

```text
translations/ko/README.md
translations/ko/docs/setup.md
```

## 可複製貼上的 CLI 範例

將 Markdown 翻譯成三種語言：

```bash
translate -l "ko ja fr" -md
```

只翻譯筆記本：

```bash
translate -l "zh-CN" -nb
```

只翻譯圖片：

```bash
translate -l "pt-BR" -img
```

預覽 Markdown 翻譯，但不寫入檔案：

```bash
translate -l "de es" -md --dry-run
```

修正低信心度的 Markdown 翻譯：

```bash
evaluate -l "ko" -c 0.8
translate -l "ko" --fix -c 0.8 -md
```

執行適用於 CI 的 Markdown 翻譯：

```bash
translate -l "ko ja" -md -y -s
```

檢視已翻譯的輸出：

```bash
co-op-review -l "ko ja"
```

預覽連結遷移：

```bash
migrate-links -l "ko" --dry-run
```
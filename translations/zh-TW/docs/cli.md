# 命令列參考

Co-op Translator 會安裝以下命令列進入點：

- `translate`
- `evaluate`
- `migrate-links`
- `co-op-review`
- `co-op-translator-mcp`

這些 `translate`, `evaluate`, `migrate-links`，以及 `co-op-review` 命令會透過 `co_op_translator.__main__`，它會根據呼叫的指令碼名稱選擇命令實作。MCP 伺服器則直接使用 `co_op_translator.mcp.server` 直接。

如果你正在考慮使用 CLI、Python API 或 MCP，請先從 [選擇你的工作流程](workflows.md).

## 主控台輸出

互動式終端機會使用 Rich 格式呈現命令標頭、進度和摘要。CI 和非互動式輸出則會自動改用純文字。

設定 `CO_OP_TRANSLATOR_OUTPUT_STYLE=plain` 以強制使用純文字輸出，或設定 `CO_OP_TRANSLATOR_OUTPUT_STYLE=rich` 以強制使用 Rich 輸出。設定 `CO_OP_TRANSLATOR_NO_PROGRESS=1` 可保留摘要並停用即時進度列。

使用 `translate --json-events progress.ndjson` 可讓其他系統取得
機器可讀的進度。CLI 仍會呈現供使用者閱讀的輸出，而
NDJSON 檔案則會收到版本化的 `co-op.translation.event.v1` 事件，其中包含
等穩定欄位 `type`, `stage_key`, `completed`, `total`和
`current_path`.

## 首次使用 CLI 的流程

如果你要在終端機中使用 Co-op Translator，請從這裡開始：

1. 依照 [設定](configuration.md).
2. 選擇要翻譯的內容類型。
3. 先執行範圍明確的命令，例如只翻譯 Markdown。
4. 在大型儲存庫變更前使用 `--dry-run` 。
5. 翻譯後使用 `co-op-review` 檢查結構與內容是否為最新。

| 目標 | 建議使用的起始命令 |
| --- | --- |
| 翻譯 Markdown 文件 | `translate -l "ko" -md` |
| 翻譯筆記本 | `translate -l "ko" -nb` |
| 翻譯圖片文字 | `translate -l "ko" -img` |
| 預覽作業但不寫入檔案 | `translate -l "ko" -md --dry-run` |
| 檢查現有翻譯 | `co-op-review -l "ko"` |
| 更新筆記本和 Markdown 連結 | `migrate-links -l "ko" --dry-run` |
| 向 MCP 用戶端提供工具 | 設定 [MCP 伺服器](mcp.md) 而不是直接執行 CLI 命令。 |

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
`--translations-dir`的別名。如果輸出路徑已位於來源目錄下，例如
`--source docs --output docs/i18n`，系統會正確解析此路徑，並自動將其
排除在來源探索之外。翻譯、
檢查和連結移轉也使用相同的路徑模型。圖片輸出會保留在
`<source>/translated_images/`之下。若未指定 `--output`，文字輸出預設為
`<source>/translations/`.

限制探索範圍，並從 UTF-8 內容檔案提供專案術語：

```bash
translate --source docs --output docs/i18n -l "ko" -md \
  --include "guides/**/*.md" --exclude "archive/**" \
  --context-file translation-context.md --non-interactive
```

內容會在套用 Co-op Translator 強制執行的 Markdown 保護
規則後插入，因此無法停用對程式碼或連結目的地的保留。

翻譯 Markdown 和圖片：

```bash
translate -l "pt-BR" -md -img
```

刪除並重新建立現有翻譯，以更新翻譯：

```bash
translate -l "ko" -u
```

以非互動式提示模式執行：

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

在大型作業前建立計畫：

```bash
translate --source docs --output docs/i18n -l "ko ja" -md \
  --include "**/*.md" --dry-run --plan-json plan.json
```

執行期間， `--dry-run`, `--plan-json` 是唯一會依要求
寫入的輸出檔案。不需要提供者憑證。

### 文字並行處理

使用 `--concurrency` 一次處理多個文字檔案的/語言配對：

```bash
translate -l "ko ja fr" -md -nb --concurrency 4
```

預設值為 `1`，維持循序執行。此值必須是正整數。
此上限適用於各文字階段中新的及過期的 Markdown
和筆記本翻譯、格式重試、 `--fix`以及僅限 README 的語言。
單一檔案中的區塊和筆記本儲存格仍會依照原有的處理順序執行。
圖片翻譯的並行處理方式不變。

請選擇符合提供者請求數和 Token 配額的值；若
提供者限制請求，請調低此值。此設定會限制作用中的檔案/語言工作，
而非每分鐘請求數。 `--dry-run` 仍是本機估算值，不會啟動任何
翻譯工作執行緒。

### 選項

| 選項 | 必填 | 說明 |
| --- | --- | --- |
| `-l`, `--language-codes` | 是 | 以空格分隔的語言代碼，例如 `"es fr de"`或 `"all"`. |
| `-r`, `--root-dir`, `--source` | 否 | 來源根目錄。預設為目前目錄。 |
| `--translations-dir`, `--output` | 否 | Markdown 和筆記本的輸出目錄。相對路徑會解析至來源目錄下，除非路徑已包含來源目錄前綴；預設為 `translations`. |
| `--include` | 否 | 納入符合此 glob 模式的來源路徑。可重複指定多個模式。 |
| `--exclude` | 否 | 排除符合此 glob 模式的來源路徑。可重複指定多個模式。 |
| `--context-file` | 否 | UTF-8 格式的術語與風格指示，會在強制執行的語法保留規則後套用。 |
| `--concurrency` | 否 | 同時處理的文字檔案數上限/語言翻譯數量。必須為正整數；預設為 `1`. |
| `-u`, `--update` | 否 | 刪除所選語言的現有翻譯並重新建立。 |
| `-img`, `--images` | 否 | 只翻譯圖片檔案。 |
| `-md`, `--markdown` | 否 | 只翻譯 Markdown 檔案。 |
| `-nb`, `--notebook` | 否 | 只翻譯 Jupyter 筆記本檔案。 |
| `-d`, `--debug` | 否 | 在主控台啟用偵錯記錄。 |
| `-s`, `--save-logs` | 否 | 將 DEBUG 層級的記錄儲存在 `<root-dir>/logs/`. |
| `--json-events` | 否 | 以 NDJSON 格式寫入機器可讀的翻譯進度事件。 |
| `--plan-json` | 否 | 寫入版本化的 JSON 翻譯計畫。在 `--dry-run`. |
| `-x`, `--fix` | 期間仍會啟用此選項。 | 根據先前的評估結果，重新翻譯信心度偏低的 Markdown 檔案。 |
| `-c`, `--min-confidence` | 否 | 的信心度門檻 `--fix`。預設為 `0.7`. |
| `--add-disclaimer`, `--no-disclaimer` | 否 | 新增或停用機器翻譯免責聲明。CLI 預設為啟用。 |
| `-f`, `--fast` | 否 | 已棄用的快速圖片模式。 |
| `-y`, `--yes`, `--non-interactive` | 否 | 自動確認提示，適用於 CI 和代理程式執行。 |
| `--repo-url` | 否 | 用於 README 語言表格稀疏檢出提示的儲存庫 URL。 |
| `--migrate-language-folders` | 否 | 重新命名舊版別名資料夾，例如 `cn` 或 `tw`，將其改為標準 BCP 47 資料夾。 |
| `--dry-run` | 否 | 預覽語言資料夾移轉和翻譯估算，不寫入檔案。 |

如果未提供類型旗標， `translate` 會處理 Markdown、筆記本和圖片。圖片預設使用 Azure OpenAI 上的 GPT-6.1 Terra。 [設定 Terra 或選擇不同的 OCR](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

## evaluate

評估單一語言的 Markdown 翻譯品質。

!!! 警告「實驗性」
    `evaluate` 目前為實驗性功能。此功能可使用規則式和 LLM 式品質檢查，將評估結果寫入翻譯中繼資料；其評分模型和中繼資料行為可能會變更。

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

| 選項 | 必填 | 說明 |
| --- | --- | --- |
| `-l`, `--language-code` | 是 | 要評估的單一語言代碼。別名代碼會正規化。 |
| `-r`, `--root-dir` | 否 | 專案根目錄。預設為目前目錄。 |
| `-c`, `--min-confidence` | 否 | 列出低信心度翻譯時使用的門檻。預設為 `0.7`. |
| `-d`, `--debug` | 否 | 啟用偵錯記錄。 |
| `-s`, `--save-logs` | 否 | 將 DEBUG 層級的記錄儲存在 `<root-dir>/logs/`. |
| `-f`, `--fast` | 否 | 僅進行規則式評估。 |
| `-D`, `--deep` | 否 | 僅進行 LLM 式評估。 |

預設情況下， `evaluate` 會同時使用規則式和 LLM 式評估。結果會寫入翻譯中繼資料，並在主控台摘要顯示。

## co-op-review

執行確定性的翻譯維護檢查，不需要 API 憑證。

!!! 注意「Beta」
    `co-op-review` 是 beta 版的確定性檢查命令。此命令不會呼叫模型提供者或寫入檔案，但其檢查項目和問題輸出結構描述可能會有所調整。

```bash
co-op-review -l "ko"
```

### 常見範例

檢查目前目錄中的韓文和日文翻譯：

```bash
co-op-review -l "ko ja"
```

檢查指定的專案根目錄：

```bash
co-op-review -l "fr" -r ./my-course
```

README 專用翻譯後，只檢查 README：

```bash
translate -l "ko" --readme-only -y
co-op-review -l "ko" --readme-only --format github
```

`--readme-only` 會忽略其他文件和巢狀 README。如果根目錄
`README.md` 不存在，命令便會失敗。搭配 `--changed-from`使用時，只會在來源檔案變更時檢查 README。README 專用翻譯不會
變更來源 README，包含任何共用區段標記。
只檢查相較於基底參照有變更的來源檔案：

輸出 GitHub Flavored Markdown 格式，以供 CI 摘要使用：

```bash
co-op-review -l "ko" --changed-from origin/main
```

以 JSON 格式輸出版本化的驗證報告：

```bash
co-op-review -l "ko ja" --changed-from origin/main --format github
```

選項

```bash
co-op-review --source docs --output docs/i18n -l "ko" --format json
```

### 選項

| 選項 | 必填 | 說明 |
| --- | --- | --- |
| `-l`, `--language-code` | 否 | 要檢查的語言代碼。可多次指定，或以空格分隔指定多個值。預設為所有探索到的翻譯語言。 |
| `-r`, `--root-dir`, `--source` | 否 | 來源根目錄。預設為目前目錄。 |
| `--translations-dir`, `--output` | 否 | 翻譯輸出目錄。預設為來源目錄下的 `translations` 。 |
| `--include` | 否 | 納入符合此 glob 模式的來源路徑。可重複指定多個模式。 |
| `--exclude` | 否 | 排除符合此 glob 模式的來源路徑。可重複指定多個模式。 |
| `--changed-from` | 否 | 用來將檢查範圍限縮至已變更來源檔案的 Git 參照。 |
| `--readme-only` | 否 | 只檢查根目錄的 `README.md` 翻譯。 |
| `--format` | 否 | 輸出格式： `text`, `github`、或 `json`。預設為 `text`. |

`co-op-review` 檢查是否有缺漏或過期的翻譯、Markdown 和筆記本
結構、受保護的程式碼常值、本機連結、缺漏或重複的文字
區塊，以及可疑的未變更英文文字。完整性和未翻譯文字
檢查採用確定性的啟發式方法；這些檢查會指出可疑輸出，但
無法證明語言品質。缺漏連結和可疑文字預設會列為警告；結構、時效性、缺漏區塊和受保護常值方面的問題
會導致命令失敗。
會使命令失敗。

## co-op-translator-mcp

執行 Co-op Translator MCP 伺服器，供代理程式、編輯器和相容 MCP 的用戶端使用。

```bash
co-op-translator-mcp
```

預設傳輸方式為 `stdio`。用戶端設定、工具、資源和安全注意事項請參閱 [MCP 伺服器](mcp.md) 指南。

### 選項

| 選項 | 必填 | 說明 |
| --- | --- | --- |
| `--transport` | 否 | MCP 傳輸方式： `stdio`, `streamable-http`，或 `sse`。預設為 `stdio`. |

## migrate-links

重新處理已翻譯的 Markdown 檔案，並更新筆記本連結，讓它們在有對應的已翻譯筆記本時指向該筆記本。

```bash
migrate-links -l "ko ja"
```

### 常見範例

預覽連結更新：

```bash
migrate-links -l "ko" --dry-run
```

不經確認處理所有支援的語言：

```bash
migrate-links -l "all" -y
```

僅在存在已翻譯筆記本時才改寫連結：

```bash
migrate-links -l "ko" --no-fallback-to-original
```

### 選項

| 選項 | 必填 | 說明 |
| --- | --- | --- |
| `-l`, `--language-codes` | 是 | 以空格分隔的語言代碼，或 `"all"`. |
| `-r`, `--root-dir`, `--source` | 否 | 來源根目錄。預設為目前目錄。 |
| `--translations-dir`, `--output` | 否 | 翻譯輸出目錄。預設為 `translations` （位於來源目錄下）。 |
| `--include` | 否 | 包含符合此 glob 模式的來源路徑。可重複指定多個模式。 |
| `--exclude` | 否 | 排除符合此 glob 模式的來源路徑。可重複指定多個模式。 |
| `--image-dir` | 否 | 相對於根目錄的已翻譯圖片目錄。預設為 `translated_images`. |
| `--dry-run` | 否 | 顯示將會變更的檔案，但不寫入更新。 |
| `--fallback-to-original`, `--no-fallback-to-original` | 否 | 找不到已翻譯筆記本時，使用原始筆記本連結。預設為啟用。 |
| `-d`, `--debug` | 否 | 啟用偵錯記錄。 |
| `-s`, `--save-logs` | 否 | 將 DEBUG 等級的記錄儲存於 `<root-dir>/logs/`. |
| `-y`, `--yes`, `--non-interactive` | 否 | 處理所有語言時自動確認提示。 |

## 機器可讀取的結構描述

所有結構描述名稱都有版本標記。可在某個
版本中加入新增欄位；使用者應忽略不認識的欄位。

- `co-op.translation.plan.v1` 包含 `source`, `output`, `include`,
  `exclude`, `languages`, `new_files`, `outdated_files`, `current_files`,
  `estimated_words`, `estimated_tokens`，以及 `api_required`。每個檔案項目
  具有 `file` 和 `language`。多根目錄 API 計畫會將個別計畫包裝在
  `plans`.
- `co-op.translation.event.v1` 每行一個 JSON 物件。每個事件
  具有 `schema`, `type`, `run_id`，以及 `timestamp`。視 `type`而定，它
  可能包含 `file`, `language`, `block`, `attempt`、階段進度、權杖
  與字數估計，或最終 `translated` 及 `failed` 計數。事件絕不會
  包含憑證、提供者密鑰、提示詞或已翻譯文件
  內容。
- `co-op.translation.verification.v1` 包含解析後的根目錄、來源檔案、
  語言、狀態、問題數量、驗證布林值及問題記錄。
  驗證布林值涵蓋來源新鮮度、Markdown 結構、
  完整性啟發式檢查、受保護的字面內容及連結。

## 結束代碼

供自動化使用的命令會使用以下程序結束代碼：

| 代碼 | 意義 |
| ---: | --- |
| `0` | 成功。 |
| `1` | 驗證發現，包括驗證報告未通過。 |
| `2` | 其他檔案完成後發生部分翻譯失敗。 |
| `3` | 設定或路徑無效，或缺少必要的提供者設定。 |
| `4` | 致命執行錯誤。 |

系統會使用來源雜湊值略過未變更且成功的檔案，因此
中斷的執行會從檔案粒度繼續。失敗的檔案會在
下次執行時重試。目前不提供已保存的區塊層級續傳狀態。

Markdown 翻譯會在呼叫模型前保護圍欄式、縮排式及行內程式碼。
此外也會保護 HTTP(S) URL、GitHub 片段目的地、Markdown
連結與圖片目的地，以及 `href`/`src` HTML 屬性。人類可讀的
標籤和內文仍可供翻譯。請將環境變數
名稱、命令、路徑、產品名稱及程式設計識別碼放在程式碼區段中，
或使用 `--context-file`.

## 環境

命令需要提供者憑證時，請設定以下其中一組提供者設定。 `translate --dry-run` 以及 `co-op-review` 不需要提供者憑證：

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

圖片預設使用 [Azure OpenAI 上的 GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)。若要改用獨立的 OCR，請依照以下方式設定 Document Intelligence Read。

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

## 輸出配置

文字翻譯會寫入：

```text
translations/<language-code>/<original-path>
```

已翻譯的圖片輸出會寫入：

```text
translated_images/<language-code>/<original-path>
```

例如，將 `README.md` 和 `docs/setup.md` 翻譯成韓文會產生：

```text
translations/ko/README.md
translations/ko/docs/setup.md
```

## CLI 複製貼上範例

將 Markdown 翻譯成三種語言：

```bash
translate -l "ko ja fr" -md
```

僅翻譯筆記本：

```bash
translate -l "zh-CN" -nb
```

僅翻譯圖片：

```bash
translate -l "pt-BR" -img
```

預覽 Markdown 翻譯，不寫入檔案：

```bash
translate -l "de es" -md --dry-run
```

修復低信心度的 Markdown 翻譯：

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
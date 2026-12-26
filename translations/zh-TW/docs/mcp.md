# MCP 伺服器

Co-op Translator 提供 Model Context Protocol 伺服器，供代理程式、編輯器及相容 MCP 的用戶端使用。

在預設的本機設定中，使用者不需要手動維持另一個伺服器執行。只要設定 MCP 用戶端，用戶端就會在需要 Co-op Translator 工具時 `co-op-translator-mcp` 自動透過 `stdio` 啟動。

如果你正在 CLI、Python API 和 MCP 之間做選擇，請先參閱 [選擇工作流程](workflows.md).

當代理程式或編輯器需要直接呼叫 Co-op Translator 時，請使用 MCP：

| 使用者目標 | MCP 工具 |
| --- | --- |
| 翻譯一份 Markdown 文件、筆記本或影像 | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| 使用宿主代理程式模型翻譯 Markdown 或筆記本內容 | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| 選擇輸出路徑後，重寫已翻譯 Markdown 或筆記本中的連結 | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| 像 CLI 一樣翻譯整個儲存庫 | `run_translation`, `translate_project` |
| 不使用 LLM 認證資料，檢視翻譯輸出 | `run_review` |
| 檢查功能與環境狀態 | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

MCP 伺服器包裝了相同的公開 Python API，其說明文件位於 [Python API](api.md)。以提供者為基礎的工具會使用與 CLI 和 Python API 相同的已設定提供者。代理程式輔助工具會準備區塊，交由 MCP 宿主代理程式翻譯，接著使用 Co-op Translator 重建最終的 Markdown 或筆記本。

## 步驟 1：安裝並設定 Co-op Translator

在 MCP 用戶端將使用的 Python 環境中安裝 Co-op Translator：

```bash
pip install co-op-translator
```

若要在此存放庫中進行本機開發，請以可編輯模式安裝套件：

```bash
pip install -e .
```

選擇 MCP 用戶端將使用的翻譯模式：

| 模式 | 適用情境 | 認證資料 |
| --- | --- | --- |
| 以提供者為基礎 | Co-op Translator 會呼叫 `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`或 `run_translation`. | 翻譯需要 Azure OpenAI、OpenAI 或 Anthropic。影像翻譯也需要影像提供者。 |
| 代理程式輔助 | MCP 宿主代理程式會翻譯由 `start_markdown_agent_translation` 或 `start_notebook_agent_translation`. | 傳回的區塊。Markdown 或筆記本區塊不需要 Co-op Translator 的 LLM 提供者認證資料。目前代理程式輔助模式尚未涵蓋影像翻譯。 |

如果你要在 Codex 或 Claude Code 等代理程式中開始翻譯 Markdown 或筆記本，請先使用代理程式輔助模式。若要讓 Co-op Translator 自行呼叫已設定的提供者、翻譯影像，或像 CLI 一樣進行存放庫層級的翻譯，請使用以提供者為基礎的模式。

若要使用以提供者為基礎的工作流程，請設定一個提供者：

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

影像預設使用 [Azure OpenAI 上的 GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)。若要改用獨立 OCR，請依照下列方式設定 Document Intelligence Read。

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! 注意
    代理程式輔助模式目前涵蓋 Markdown 和筆記本的 Markdown 儲存格。影像翻譯仍會使用所選影像提供者，以提供者為基礎的影像處理流程。

## 步驟 2：設定 MCP 用戶端

對於一般的本機 `stdio` 設定，請將 Co-op Translator 加入 MCP 用戶端設定。用戶端會自動啟動並停止程序。

已安裝套件的設定：

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "co-op-translator-mcp",
      "args": []
    }
  }
}
```

Windows 上來源檢出版本的設定：

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "C:\\Users\\you\\dev\\co-op-translator\\.venv\\Scripts\\python.exe",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "C:\\Users\\you\\dev\\co-op-translator"
    }
  }
}
```

macOS 或 Linux 上來源檢出版本的設定：

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "/Users/you/dev/co-op-translator/.venv/bin/python",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "/Users/you/dev/co-op-translator"
    }
  }
}
```

變更 MCP 用戶端設定後，請重新啟動或重新載入用戶端，讓它能探索新的伺服器。

## 步驟 3：在用戶端中驗證伺服器

請 MCP 用戶端列出可用工具，或先呼叫其中一個唯讀輔助工具：

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

建議先進行的檢查：

| 工具 | 檢查內容 |
| --- | --- |
| `get_api_overview` | 確認伺服器可連線，並顯示可用的工作流程。 |
| `list_supported_languages` | 確認可以載入套件中的語言資料。 |
| `get_configuration_status` | 確認 LLM 和 Vision 提供者是否可用，不會洩露機密值。 |

## 步驟 4：選擇工作流程

### 翻譯個別檔案或文件

當 MCP 用戶端已取得文件內容或影像路徑，且希望 Co-op Translator 呼叫已設定的翻譯提供者時，請使用以提供者為基礎的內容工具。

對於 Markdown：

1. 呼叫 `translate_markdown_content` 並提供 `document`, `language_code`，也可選擇提供 `source_path`.
2. 如果翻譯結果要寫入 Co-op Translator 的輸出配置，請呼叫 `rewrite_markdown_paths`.
3. 讓用戶端寫入或傳回最終的 `content`.

對於筆記本：

1. 呼叫 `translate_notebook_content` 並提供筆記本 JSON 和 `language_code`.
2. 如果需要調整已翻譯筆記本連結的目標路徑，請呼叫 `rewrite_notebook_paths` 。
3. 寫入或傳回最終的筆記本 JSON。

對於影像：

1. 呼叫 `translate_image_content` 並提供 `image_path`, `language_code`，也可選擇提供 `root_dir` 或 `fast_mode`.
2. 讀取傳回的 `data_base64` 以及 `mime_type`.
3. 如果有提供 `output_path` ，已翻譯的影像也會儲存到該路徑。

內容工具不會執行專案探索、更新中繼資料、加入免責聲明或自動重寫路徑。如果希望宿主代理程式在不使用 Co-op Translator 的 LLM 提供者認證資料下翻譯 Markdown 或筆記本區塊，請使用下方的代理程式輔助工作流程。

### 使用宿主代理程式模型翻譯

如果你希望由 MCP 宿主代理程式（例如程式碼助理）產生翻譯文字，而不是為 Co-op Translator 設定 LLM 提供者，請使用代理程式輔助工具。

在對話式 MCP 用戶端中，通常不需要自行撰寫工具 JSON。請要求代理程式使用代理程式輔助工作流程：

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

對於筆記本，請使用相同模式：

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

如果 MCP 用戶端支援伺服器提示，請使用 `agent_assisted_markdown_translation_prompt` 讓用戶端載入相同的工作流程指示。

對於 Markdown：

1. 呼叫 `start_markdown_agent_translation` 並提供 `document`, `language_code`，也可選擇提供 `source_path`.
2. 依照區塊 `prompt`.
3. 的指示，由宿主代理程式翻譯每個傳回的區塊。呼叫 `finish_markdown_agent_translation` 並提供原始 `job` 以及使用 `chunk_id` 的已翻譯區塊。 `translated_text`.
4. 如果內容將寫入翻譯後的目標路徑，請呼叫 `rewrite_markdown_paths`.

對於筆記本：

1. 呼叫 `start_notebook_agent_translation` 並提供筆記本 JSON 和 `language_code`.
2. 由宿主代理程式翻譯每個傳回的區塊。
3. 呼叫 `finish_notebook_agent_translation` 並提供原始 `job` 以及已翻譯的區塊。
4. 如果需要調整已翻譯筆記本連結的目標路徑，請呼叫 `rewrite_notebook_paths` 。

代理程式輔助工具不會透過 Co-op Translator 呼叫已設定的 LLM 提供者。宿主代理程式負責翻譯傳回的區塊。Co-op Translator 負責 Markdown 分塊、保留預留位置、重建 frontmatter、替換筆記本儲存格，以及翻譯後的正規化處理。

### 翻譯整個存放庫

當使用者希望 Co-op Translator 的行為比照 `run_translation` CLI 時，請使用 `translate` 。

存放庫翻譯預設為 `dry_run=true` ，讓代理程式能在變更檔案前檢查處理範圍：

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

傳回的 `run_translation` 結果包含一個 `events` 陣列，其中有具版本資訊的
`co-op.translation.event.v1` 進度事件。MCP 用戶端應使用例如
等欄位， `type`, `stage_key`, `completed`, `total`而非 `current_path` 解析擷取的主控台文字。傳入
也會將這些事件 `json_events_path` 寫入
NDJSON 檔案。

若要允許寫入，呼叫端必須同時設定 `dry_run=false` 和 `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` 是為了相容性而提供的別名，對應 `run_translation`.

### 檢視翻譯輸出

請使用 `run_review` 進行不需要 LLM 或 Vision 認證資料的確定性檢查：

!!! 注意：「Beta」
    MCP 提供 Beta `run_review` API。此 API 適用於唯讀檢視工作流程，但檢查項目和問題結構描述可能會有所變更。

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

結果包含擷取的文字輸出，以及可用時提供的結構化檢視摘要。

## 手動執行伺服器

手動執行主要用於偵錯，或用於行為類似長時間執行伺服器的傳輸方式。

偵錯預設的 stdio 伺服器：

```bash
co-op-translator-mcp
```

從來源檢出版本執行：

```bash
python -m co_op_translator.mcp.server
```

執行持續運作的 HTTP 或 SSE 伺服器：

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

對於本機編輯器和代理程式整合，建議使用步驟 2 中由用戶端管理的 `stdio` 設定。

## 工具

| 工具 | 用途 | 會寫入檔案 |
| --- | --- | --- |
| `translate_markdown_content` | 翻譯 Markdown 字串。 | 否 |
| `translate_notebook_content` | 翻譯筆記本 JSON 中的 Markdown 儲存格。 | 否 |
| `translate_image_content` | 翻譯單張影像中的文字，並傳回 base64 影像資料。 | 選用，只有在提供 `output_path` 時才會使用 |
| `start_markdown_agent_translation` | 準備 Markdown 區塊，供宿主代理程式在不使用 Co-op Translator 的 LLM 認證資料下翻譯。 | 否 |
| `finish_markdown_agent_translation` | 使用宿主代理程式翻譯的區塊重建 Markdown。 | 否 |
| `start_notebook_agent_translation` | 準備筆記本 Markdown 儲存格區塊，供宿主代理程式翻譯。 | 否 |
| `finish_notebook_agent_translation` | 使用宿主代理程式翻譯的區塊重建筆記本 JSON。 | 否 |
| `rewrite_markdown_paths` | 為翻譯後的目標路徑重寫 Markdown 內文和 frontmatter 路徑。 | 否 |
| `rewrite_notebook_paths` | 重寫筆記本 Markdown 儲存格中的路徑。 | 否 |
| `run_translation` | 像 CLI 一樣執行專案層級的翻譯。 | 在設定 `dry_run=false` 和 `confirm_write=true` |
| `translate_project` | 時會寫入檔案 `run_translation`. | 設定 `dry_run=false` 和 `confirm_write=true` |
| `run_review` | 後會執行確定性檢查。 | 否 |
| `get_configuration_status` | 回報已設定的 LLM 和 Vision 提供者，不會洩露機密。 | 否 |
| `list_supported_languages` | 列出支援的目標語言代碼。 | 否 |
| `get_api_overview` | 說明可用的 MCP 工作流程和工具。 | 否 |

## 資源

| 資源 URI | 用途 |
| --- | --- |
| `co-op://api` | 工作流程和工具的 JSON 概覽。 |
| `co-op://supported-languages` | 支援語言代碼的 JSON 清單。 |
| `co-op://configuration` | 不含機密資訊的 JSON 提供者可用性摘要。 |

## 提示

| 提示 | 用途 |
| --- | --- |
| `translate_markdown_document_prompt` | 引導 MCP 用戶端完成內容翻譯，以及選擇性的路徑重寫。 |
| `agent_assisted_markdown_translation_prompt` | 引導 MCP 用戶端在不使用 Co-op Translator 的 LLM 提供者認證資料下，透過宿主代理程式翻譯 Markdown。 |
| `translate_repository_prompt` | 引導 MCP 用戶端先以試跑方式翻譯存放庫。 |

## 複製貼上範例

翻譯 Markdown 內容：

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Hello\n\nWelcome to the course.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

重寫已翻譯的 Markdown 連結：

```json
{
  "tool": "rewrite_markdown_paths",
  "arguments": {
    "content": "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
    "source_path": "docs/guide.md",
    "target_path": "translations/ko/docs/guide.md",
    "policy": {
      "language_code": "ko",
      "root_dir": ".",
      "translations_dir": "translations",
      "translated_images_dir": "translated_images",
      "translation_types": ["markdown", "images"]
    }
  }
}
```

使用宿主代理程式模型翻譯 Markdown：

```json
{
  "tool": "start_markdown_agent_translation",
  "arguments": {
    "document": "# Hello\n\nUse `pip install` to get started.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

宿主代理程式翻譯完每個傳回的區塊後，使用完整的 `job` 物件完成作業，該物件由 `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

傳回。

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": "ko",
    "root_dir": ".",
    "markdown": true,
    "dry_run": true
  }
}
```

## 預覽存放庫翻譯：

| 問題 | 建議處理方式 |
| --- | --- |
| MCP 用戶端找不到 `co-op-translator-mcp`. | 請使用 Python 可執行檔的絕對路徑，以及 `["-m", "co_op_translator.mcp.server"]` 來源檢出版本的設定。 |
| 伺服器已列出，但翻譯失敗。 | 呼叫 `get_configuration_status` 並確認有可用的 LLM 提供者。 |
| 你希望在不使用提供者認證資料的情況下翻譯 Markdown 或筆記本。 | 請使用 `start_markdown_agent_translation` / `finish_markdown_agent_translation` 或筆記本對應工具，讓宿主代理程式翻譯區塊。 |
| 影像翻譯失敗。 | 請檢查所選影像提供者的認證資料，並呼叫 `get_configuration_status`. |
| 存放庫翻譯沒有寫入檔案。 | 設定 `dry_run=false` 和 `confirm_write=true` ，且只在使用者明確核准後才進行。 |
| 用戶端設定的變更沒有生效。 | 重新啟動或重新載入 MCP 用戶端。 |

## 安全性注意事項

- MCP 工具呼叫由宿主應用程式的模型控制，因此存放庫翻譯預設為試跑模式。
- 完整翻譯整個儲存庫可能會建立、更新或移除許多檔案。設定前須先取得使用者明確核准 `confirm_write=true`.
- 設定狀態工具絕不會傳回 API 金鑰、端點或其他機密值。
- 圖片翻譯會傳回 base64 圖片資料。大型圖片可能會產生很大的工具回應。
- 代理程式輔助工具會將來源片段和提示傳送至 MCP 主機。僅在使用者願意將內容傳送給該主機的代理程式模型時使用。
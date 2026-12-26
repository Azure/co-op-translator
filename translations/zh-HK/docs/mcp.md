# MCP 伺服器

Co-op Translator 內置 Model Context Protocol 伺服器，供代理程式、編輯器及兼容 MCP 的用戶端使用。

在預設的本機設定中，使用者毋須手動讓個別伺服器持續執行。他們只需設定 MCP 用戶端，而用戶端會在需要 Co-op Translator 工具時 `co-op-translator-mcp` 透過 `stdio` 自動啟動伺服器。

如果你正在 CLI、Python API 和 MCP 之間作選擇，請先參閱 [選擇你的工作流程](workflows.md).

如果你希望代理程式或編輯器直接呼叫 Co-op Translator，請使用 MCP：

| 使用者目標 | MCP 工具 |
| --- | --- |
| 翻譯一份 Markdown 文件、筆記本或圖像 | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| 使用主機代理程式模型翻譯 Markdown 或筆記本內容 | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| 選擇輸出路徑後，重寫已翻譯 Markdown 或筆記本中的連結 | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| 像使用 CLI 一樣翻譯整個程式碼庫 | `run_translation`, `translate_project` |
| 無需 LLM 憑證即可檢視翻譯輸出 | `run_review` |
| 檢查功能及環境狀態 | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

MCP 伺服器封裝了同一個公開 Python API，文件載於 [Python API](api.md)。由供應商支援的工具會使用與 CLI 和 Python API 相同的已設定供應商。代理程式輔助工具會準備分塊，供 MCP 主機代理程式翻譯，然後使用 Co-op Translator 重建最終 Markdown 或筆記本。

## 步驟 1：安裝及設定 Co-op Translator

在 MCP 用戶端將會使用的 Python 環境中安裝 Co-op Translator：

```bash
pip install co-op-translator
```

如要在此程式碼庫中進行本機開發，請以可編輯模式安裝套件：

```bash
pip install -e .
```

選擇 MCP 用戶端將使用的翻譯模式：

| 模式 | 適用情況 | 憑證 |
| --- | --- | --- |
| 供應商支援模式 | Co-op Translator 會呼叫 `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`或 `run_translation`. | 翻譯需要 Azure OpenAI、OpenAI 或 Anthropic。圖像翻譯亦需要圖像供應商。 |
| 代理程式輔助模式 | MCP 主機代理程式會翻譯由 `start_markdown_agent_translation` 或 `start_notebook_agent_translation`. | Markdown 或筆記本分塊不需要 Co-op Translator 的 LLM 供應商憑證。代理程式輔助模式目前尚未支援圖像翻譯。 |

如果你打算在 Codex 或 Claude Code 等代理程式中翻譯 Markdown 或筆記本，請先使用代理程式輔助模式。如要讓 Co-op Translator 使用你設定的供應商進行翻譯、翻譯圖像，或像 CLI 一樣進行程式碼庫層級的翻譯，請使用供應商支援模式。

如要使用供應商支援工作流程，請設定一個供應商：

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

圖像預設使用 [Azure OpenAI 上的 GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)。如要改用獨立 OCR，請按以下方式設定 Document Intelligence Read。

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! 注意
    代理程式輔助模式目前支援 Markdown 和筆記本 Markdown 儲存格。圖像翻譯仍會使用所選圖像供應商支援的圖像處理流程。

## 步驟 2：設定 MCP 用戶端

對於一般本機 `stdio` 設定，請將 Co-op Translator 加入 MCP 用戶端設定。用戶端會自動啟動及停止程序。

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

Windows 上的原始碼檢出設定：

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

macOS 或 Linux 上的原始碼檢出設定：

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

更改 MCP 用戶端設定後，請重新啟動或重新載入用戶端，讓它識別新的伺服器。

## 步驟 3：在用戶端驗證伺服器

請 MCP 用戶端列出可用工具，或先呼叫其中一個唯讀輔助工具：

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

建議先進行以下檢查：

| 工具 | 檢查內容 |
| --- | --- |
| `get_api_overview` | 確認伺服器可連線，並顯示可用的工作流程。 |
| `list_supported_languages` | 確認可以載入套件中的語言資料。 |
| `get_configuration_status` | 確認 LLM 和 Vision 供應商可用，且不會洩露機密值。 |

## 步驟 4：選擇工作流程

### 翻譯個別檔案或文件

如果 MCP 用戶端已取得文件內容或圖像路徑，而你希望 Co-op Translator 呼叫已設定的翻譯供應商，請使用供應商支援的內容工具。

對於 Markdown：

1. 呼叫 `translate_markdown_content` 並提供 `document`, `language_code`，亦可選擇提供 `source_path`.
2. 如果會將翻譯結果寫入 Co-op Translator 輸出配置，請呼叫 `rewrite_markdown_paths`.
3. 讓用戶端寫入或傳回最終的 `content`.

對於筆記本：

1. 呼叫 `translate_notebook_content` 並提供筆記本 JSON 及 `language_code`.
2. 如果需要按目標路徑調整已翻譯筆記本中的連結，請呼叫 `rewrite_notebook_paths` 。
3. 寫入或傳回最終筆記本 JSON。

對於圖像：

1. 呼叫 `translate_image_content` 並提供 `image_path`, `language_code`，亦可選擇提供 `root_dir` 或 `fast_mode`.
2. 讀取傳回的 `data_base64` 及 `mime_type`.
3. 如果有提供 `output_path` ，已翻譯的圖像亦會儲存至該路徑。

內容工具不會執行專案探索、更新中繼資料、加入免責聲明或自動重寫路徑。如果你希望主機代理程式翻譯 Markdown 或筆記本分塊，而無需 Co-op Translator 的 LLM 供應商憑證，請使用下方的代理程式輔助工作流程。

### 使用主機代理程式模型翻譯

如果你希望 MCP 主機代理程式（例如程式碼助理）產生翻譯文字，而不是為 Co-op Translator 設定 LLM 供應商，請使用代理程式輔助工具。

在以聊天為主的 MCP 用戶端中，通常毋須自行編寫工具 JSON。請要求代理程式使用代理程式輔助工作流程：

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

筆記本可使用相同模式：

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

如果你的 MCP 用戶端支援伺服器提示，請使用 `agent_assisted_markdown_translation_prompt` 讓用戶端載入相同的工作流程指示。

對於 Markdown：

1. 呼叫 `start_markdown_agent_translation` 並提供 `document`, `language_code`，亦可選擇提供 `source_path`.
2. 按照分塊 `prompt`.
3. 呼叫 `finish_markdown_agent_translation` 並提供原始 `job` 及使用 `chunk_id` 翻譯後的分塊。 `translated_text`.
4. 如果內容將寫入翻譯後的目標路徑，請呼叫 `rewrite_markdown_paths`.

對於筆記本：

1. 呼叫 `start_notebook_agent_translation` 並提供筆記本 JSON 及 `language_code`.
2. 在主機代理程式中翻譯每個傳回的分塊。
3. 呼叫 `finish_notebook_agent_translation` 並提供原始 `job` 及翻譯後的分塊。
4. 如果需要按目標路徑調整已翻譯筆記本中的連結，請呼叫 `rewrite_notebook_paths` 。

代理程式輔助工具不會透過 Co-op Translator 呼叫已設定的 LLM 供應商。主機代理程式負責翻譯傳回的分塊。Co-op Translator 則負責 Markdown 分塊、保留佔位符、重建 frontmatter、替換筆記本儲存格，以及翻譯後的正規化處理。

### 翻譯整個程式碼庫

如要 `run_translation` 讓 Co-op Translator 的運作方式與 `translate` CLI 相同，請使用此功能。

程式碼庫翻譯預設為 `dry_run=true` ，讓代理程式可在更改檔案前檢查範圍：

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

此 `run_translation` 結果包含一個 `events` 陣列，其中有具版本資訊的
`co-op.translation.event.v1` 進度事件。MCP 用戶端應使用例如以下欄位：
例如 `type`, `stage_key`, `completed`, `total`及 `current_path` 而非
剖析擷取的主控台文字。傳入 `json_events_path` 亦會將這些事件寫入
NDJSON 檔案。

如要允許寫入，呼叫端必須同時設定 `dry_run=false` 及 `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` 是為了兼容性而提供的別名，對應於 `run_translation`.

### 檢視已翻譯輸出

使用 `run_review` 進行無需 LLM 或 Vision 憑證的確定性檢查：

!!! 注意：「Beta」
    MCP 提供 Beta 版 `run_review` API。此 API 適用於唯讀檢視工作流程，但檢視檢查項目和問題結構描述日後可能會有所變動。

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

如有可用資料，結果會包含擷取的文字輸出及結構化檢視摘要。

## 手動啟動伺服器

手動啟動主要用於偵錯，或用於類似長時間執行伺服器的傳輸方式。

偵錯預設的 stdio 伺服器：

```bash
co-op-translator-mcp
```

從原始碼檢出版本執行：

```bash
python -m co_op_translator.mcp.server
```

啟動長時間執行的 HTTP 或 SSE 伺服器：

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

對於本機編輯器和代理程式整合，建議使用用戶端管理的 `stdio` 設定（見步驟 2）。

## 工具

| 工具 | 用途 | 會寫入檔案 |
| --- | --- | --- |
| `translate_markdown_content` | 翻譯 Markdown 字串。 | 否 |
| `translate_notebook_content` | 翻譯筆記本 JSON 中的 Markdown 儲存格。 | 否 |
| `translate_image_content` | 翻譯單一圖像中的文字，並傳回 base64 圖像資料。 | 僅在提供 `output_path` 時才會執行 |
| `start_markdown_agent_translation` | 準備 Markdown 分塊，供主機代理程式翻譯，無需 Co-op Translator 的 LLM 憑證。 | 否 |
| `finish_markdown_agent_translation` | 根據主機代理程式翻譯的分塊重建 Markdown。 | 否 |
| `start_notebook_agent_translation` | 準備筆記本 Markdown 儲存格分塊，供主機代理程式翻譯。 | 否 |
| `finish_notebook_agent_translation` | 根據主機代理程式翻譯的分塊重建筆記本 JSON。 | 否 |
| `rewrite_markdown_paths` | 重寫 Markdown 正文和 frontmatter 中的路徑，以符合翻譯後的目標路徑。 | 否 |
| `rewrite_notebook_paths` | 重寫筆記本 Markdown 儲存格中的路徑。 | 否 |
| `run_translation` | 像 CLI 一樣執行專案層級的翻譯。 | 在設定 `dry_run=false` 和 `confirm_write=true` |
| `translate_project` | 的情況下 `run_translation`. | 在設定 `dry_run=false` 和 `confirm_write=true` |
| `run_review` | 執行確定性檢視檢查。 | 否 |
| `get_configuration_status` | 報告已設定的 LLM 和 Vision 供應商，不會洩露機密。 | 否 |
| `list_supported_languages` | 列出支援的目標語言代碼。 | 否 |
| `get_api_overview` | 說明可用的 MCP 工作流程和工具。 | 否 |

## 資源

| 資源 URI | 用途 |
| --- | --- |
| `co-op://api` | 工作流程和工具的 JSON 概覽。 |
| `co-op://supported-languages` | 支援語言代碼的 JSON 清單。 |
| `co-op://configuration` | 不含機密資料的 JSON 供應商可用狀態摘要。 |

## 提示

| 提示 | 用途 |
| --- | --- |
| `translate_markdown_document_prompt` | 引導 MCP 用戶端翻譯內容，並可選擇重寫路徑。 |
| `agent_assisted_markdown_translation_prompt` | 引導 MCP 用戶端使用主機代理程式翻譯 Markdown，無需 Co-op Translator 的 LLM 供應商憑證。 |
| `translate_repository_prompt` | 引導 MCP 用戶端先以試執行方式翻譯程式碼庫。 |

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

重寫已翻譯 Markdown 中的連結：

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

使用主機代理程式模型翻譯 Markdown：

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

主機代理程式翻譯每個傳回的分塊後，使用完整的 `job` 由 `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

傳回的物件完成工作。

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

## 預覽程式碼庫翻譯：

| 疑難排解 | 問題 |
| --- | --- |
| 可嘗試的做法 `co-op-translator-mcp`. | MCP 用戶端找不到 `["-m", "co_op_translator.mcp.server"]` 使用 Python 可執行檔的絕對路徑，以及 |
| 原始碼檢出設定。 | 伺服器已列出，但翻譯失敗。 `get_configuration_status` 呼叫 |
| 並確認有可用的 LLM 供應商。 | 你希望無需供應商憑證即可翻譯 Markdown 或筆記本。 `start_markdown_agent_translation` / `finish_markdown_agent_translation` 使用 |
| 或筆記本對應工具，讓主機代理程式翻譯分塊。 | 圖像翻譯失敗。 `get_configuration_status`. |
| 檢查所選圖像供應商的憑證，並呼叫 | 程式碼庫翻譯沒有寫入檔案。 `dry_run=false` 設定 `confirm_write=true` 及 |
| ，並只在使用者明確批准後才執行。 | 用戶端設定的更改沒有生效。 |

## 重新啟動或重新載入 MCP 用戶端。

- 安全注意事項
- 完整翻譯存放庫可能會建立、更新或移除多個檔案。設定前必須先取得使用者明確批准 `confirm_write=true`.
- 設定狀態工具絕不會傳回 API 金鑰、端點或其他機密值。
- 圖片翻譯會傳回 base64 圖片資料。大型圖片可能會產生龐大的工具回應。
- 代理程式輔助工具會將來源區塊和提示傳送至 MCP 主機。只應將使用者不介意傳送至該主機代理程式模型的內容交給這些工具處理。
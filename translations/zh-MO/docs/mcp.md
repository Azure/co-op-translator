# MCP 伺服器

Co-op Translator 提供 Model Context Protocol 伺服器，供代理、編輯器及相容 MCP 的用戶端使用。

而用戶端會啟動 `co-op-translator-mcp` 自動透過 `stdio` ，以便在需要使用 Co-op Translator 工具時使用。

如果你正在 CLI、Python API 和 MCP 之間作選擇，請先參閱 [選擇你的工作流程](workflows.md).

當你希望代理或編輯器直接呼叫 Co-op Translator 時，請使用 MCP：

| 使用者目標 | MCP 工具 |
| --- | --- |
| 翻譯一份 Markdown 文件、筆記本或圖像 | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| 使用主機代理模型翻譯 Markdown 或筆記本內容 | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| 選擇輸出路徑後，改寫已翻譯 Markdown 或筆記本中的連結 | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| 像使用 CLI 一樣翻譯整個儲存庫 | `run_translation`, `translate_project` |
| 無需 LLM 認證資料即可檢視已翻譯的輸出 | `run_review` |
| 檢查功能及環境狀態 | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

MCP 伺服器包裝了在以下文件中說明的相同公開 Python API： [Python API](api.md)。以供應商為後端的工具會使用與 CLI 和 Python API 相同的已設定供應商。由代理協助的工具會準備區塊，供 MCP 主機代理翻譯，然後使用 Co-op Translator 重建最終的 Markdown 或筆記本。

## 步驟 1：安裝及設定 Co-op Translator

在 MCP 用戶端將使用的 Python 環境中安裝 Co-op Translator：

```bash
pip install co-op-translator
```

如要在此儲存庫進行本機開發，請以可編輯模式安裝套件：

```bash
pip install -e .
```

選擇 MCP 用戶端將使用的翻譯模式：

| 模式 | 適用情況 | 認證資料 |
| --- | --- | --- |
| 以供應商為後端 | Co-op Translator 呼叫 `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`或 `run_translation`. | 翻譯需要 Azure OpenAI、OpenAI 或 Anthropic。圖像翻譯亦需要圖像供應商。 |
| 由代理協助 | MCP 主機代理會翻譯由 `start_markdown_agent_translation` 或 `start_notebook_agent_translation`. | 傳回的區塊。Markdown 或筆記本區塊不需要 Co-op Translator LLM 供應商認證資料。由代理協助的模式目前尚未支援圖像翻譯。 |

如果你要在 Codex 或 Claude Code 等代理中開始翻譯 Markdown 或筆記本，請先使用由代理協助的模式。當你希望 Co-op Translator 本身呼叫已設定的供應商、翻譯圖像，或像 CLI 一樣進行儲存庫層級的翻譯時，請使用以供應商為後端的模式。

為以供應商為後端的工作流程設定一個供應商：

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

圖像預設使用 [Azure OpenAI 上的 GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)。如要改用獨立的 OCR，請按以下方式設定 Document Intelligence Read。

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! 注意
    由代理協助的模式目前涵蓋 Markdown 和筆記本 Markdown 儲存格。圖像翻譯仍會使用所選圖像供應商，以供應商為後端的圖像處理流程。

## 步驟 2：設定 MCP 用戶端

對於一般本機 `stdio` 設定，請將 Co-op Translator 加入 MCP 用戶端設定。用戶端會自動啟動和停止程序。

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

更改 MCP 用戶端設定後，請重新啟動或重新載入用戶端，讓它能識別新伺服器。

## 步驟 3：在用戶端驗證伺服器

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
| `list_supported_languages` | 確認可載入套件中的語言資料。 |
| `get_configuration_status` | 確認 LLM 和 Vision 供應商是否可用，而不會洩露機密值。 |

## 步驟 4：選擇工作流程

### 翻譯個別檔案或文件

當 MCP 用戶端已有文件內容或圖像路徑，而你希望 Co-op Translator 呼叫已設定的翻譯供應商時，請使用以供應商為後端的內容工具。

對於 Markdown：

1. 呼叫 `translate_markdown_content` 並提供 `document`, `language_code`，亦可選擇提供 `source_path`.
2. 如果已翻譯的結果將寫入 Co-op Translator 輸出配置，請呼叫 `rewrite_markdown_paths`.
3. 讓用戶端寫入或傳回最終的 `content`.

對於筆記本：

1. 呼叫 `translate_notebook_content` 並提供筆記本 JSON 及 `language_code`.
2. 如果需要按目標路徑調整已翻譯筆記本中的連結，請呼叫 `rewrite_notebook_paths` 。
3. 寫入或傳回最終的筆記本 JSON。

對於圖像：

1. 呼叫 `translate_image_content` 並提供 `image_path`, `language_code`，亦可選擇提供 `root_dir` 或 `fast_mode`.
2. 讀取傳回的 `data_base64` 和 `mime_type`.
3. 如果有提供 `output_path` ，已翻譯的圖像亦會儲存至該路徑。

內容工具不會執行專案探索、更新中繼資料、加入免責聲明或自動改寫路徑。如果你希望主機代理在無需 Co-op Translator LLM 供應商認證資料的情況下翻譯 Markdown 或筆記本區塊，請使用以下由代理協助的工作流程。

### 使用主機代理模型進行翻譯

如果你希望 MCP 主機代理（例如編碼助理）產生已翻譯文字，而不是為 Co-op Translator 設定 LLM 供應商，請使用由代理協助的工具。

在以聊天為主的 MCP 用戶端中，通常無需自行編寫工具 JSON。請要求代理使用由代理協助的工作流程：

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

筆記本也可使用相同方式：

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

如果 MCP 用戶端支援伺服器提示，請使用 `agent_assisted_markdown_translation_prompt` 讓用戶端載入相同的工作流程指示。

對於 Markdown：

1. 呼叫 `start_markdown_agent_translation` 並提供 `document`, `language_code`，亦可選擇提供 `source_path`.
2. 在主機代理中，按照區塊 `prompt`.
3. 逐一翻譯傳回的區塊。呼叫 `finish_markdown_agent_translation` 並提供原始 `job` 及已翻譯區塊，並使用 `chunk_id` 和 `translated_text`.
4. 如果內容將寫入已翻譯的目標路徑，請呼叫 `rewrite_markdown_paths`.

對於筆記本：

1. 呼叫 `start_notebook_agent_translation` 並提供筆記本 JSON 及 `language_code`.
2. 在主機代理中逐一翻譯傳回的區塊。
3. 呼叫 `finish_notebook_agent_translation` 並提供原始 `job` 及已翻譯區塊。
4. 如果需要按目標路徑調整已翻譯筆記本中的連結，請呼叫 `rewrite_notebook_paths` 。

由代理協助的工具不會透過 Co-op Translator 呼叫已設定的 LLM 供應商。主機代理負責翻譯傳回的區塊。Co-op Translator 負責 Markdown 分塊、保留佔位符、重建 frontmatter、替換筆記本儲存格，以及翻譯後的標準化處理。

### 翻譯整個儲存庫

當使用者希望 Co-op Translator 的運作方式如同 `run_translation` CLI 時，請使用 `translate` 。

儲存庫翻譯預設為 `dry_run=true` ，讓代理在更改檔案前先檢視範圍：

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

此 `run_translation` 結果包含一個 `events` 陣列，其中有具版本資訊的
`co-op.translation.event.v1` 進度事件。MCP 用戶端應使用
等欄位， `type`, `stage_key`, `completed`, `total`以及 `current_path` 而非
解析擷取的主控台文字。傳入 `json_events_path` 亦會將這些事件寫入
NDJSON 檔案。

如要允許寫入，呼叫者必須同時設定 `dry_run=false` 及 `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` 是為相容性而提供的別名，對應 `run_translation`.

### 檢視已翻譯的輸出

如需不依賴 LLM 或 Vision 認證資料的確定性檢查，請使用 `run_review` ：

!!! 注意：「Beta」
    MCP 提供 Beta `run_review` API。此 API 適用於唯讀檢視工作流程，但檢視檢查項目和問題結構描述可能會有所變更。

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

結果包含擷取的文字輸出，以及在可用時提供的結構化檢視摘要。

## 手動執行伺服器

手動執行主要用於除錯，或用於表現類似長時間執行伺服器的傳輸方式。

除錯預設的 stdio 伺服器：

```bash
co-op-translator-mcp
```

從原始碼檢出執行：

```bash
python -m co_op_translator.mcp.server
```

執行長時間運作的 HTTP 或 SSE 伺服器：

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

對於本機編輯器和代理整合，建議使用步驟 2 中由用戶端管理的 `stdio` 設定。

## 工具

| 工具 | 用途 | 寫入檔案 |
| --- | --- | --- |
| `translate_markdown_content` | 翻譯 Markdown 字串。 | 否 |
| `translate_notebook_content` | 翻譯筆記本 JSON 中的 Markdown 儲存格。 | 否 |
| `translate_image_content` | 翻譯單一圖像中的文字，並傳回 base64 圖像資料。 | 僅在提供 `output_path` 時為可選 |
| `start_markdown_agent_translation` | 準備 Markdown 區塊，供主機代理在無需 Co-op Translator LLM 認證資料的情況下翻譯。 | 否 |
| `finish_markdown_agent_translation` | 根據主機代理翻譯的區塊重建 Markdown。 | 否 |
| `start_notebook_agent_translation` | 準備筆記本 Markdown 儲存格區塊，供主機代理翻譯。 | 否 |
| `finish_notebook_agent_translation` | 根據主機代理翻譯的區塊重建筆記本 JSON。 | 否 |
| `rewrite_markdown_paths` | 改寫已翻譯目標的 Markdown 內文及 frontmatter 路徑。 | 否 |
| `rewrite_notebook_paths` | 改寫筆記本 Markdown 儲存格中的路徑。 | 否 |
| `run_translation` | 像 CLI 一樣執行專案層級的翻譯。 | 當 `dry_run=false` 及 `confirm_write=true` |
| `translate_project` | 的相容性別名 `run_translation`. | 當 `dry_run=false` 及 `confirm_write=true` |
| `run_review` | 執行確定性檢視檢查。 | 否 |
| `get_configuration_status` | 報告已設定的 LLM 和 Vision 供應商，而不會洩露機密。 | 否 |
| `list_supported_languages` | 列出支援的目標語言代碼。 | 否 |
| `get_api_overview` | 說明可用的 MCP 工作流程和工具。 | 否 |

## 資源

| 資源 URI | 用途 |
| --- | --- |
| `co-op://api` | 工作流程和工具的 JSON 概覽。 |
| `co-op://supported-languages` | 支援語言代碼的 JSON 清單。 |
| `co-op://configuration` | 不含機密的 JSON 供應商可用狀態摘要。 |

## 提示

| 提示 | 用途 |
| --- | --- |
| `translate_markdown_document_prompt` | 引導 MCP 用戶端進行內容翻譯，並可選擇改寫路徑。 |
| `agent_assisted_markdown_translation_prompt` | 引導 MCP 用戶端在無需 Co-op Translator LLM 供應商認證資料的情況下，使用主機代理翻譯 Markdown。 |
| `translate_repository_prompt` | 引導 MCP 用戶端以先進行試執行的方式翻譯儲存庫。 |

## 可直接複製貼上的範例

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

改寫已翻譯的 Markdown 連結：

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

使用主機代理模型翻譯 Markdown：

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

主機代理翻譯每個傳回的區塊後，使用完整的 `job` 物件完成工作，該物件由 `start_markdown_agent_translation`:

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

## 預覽儲存庫翻譯：

| 問題 | 建議嘗試的方法 |
| --- | --- |
| MCP 用戶端找不到 `co-op-translator-mcp`. | 請使用 Python 可執行檔的絕對路徑，並使用 `["-m", "co_op_translator.mcp.server"]` 原始碼檢出設定。 |
| 伺服器已列出，但翻譯失敗。 | 呼叫 `get_configuration_status` 並確認有可用的 LLM 供應商。 |
| 你希望無需供應商認證資料即可翻譯 Markdown 或筆記本。 | 請使用 `start_markdown_agent_translation` / `finish_markdown_agent_translation` 或筆記本的對應工具，讓主機代理翻譯這些區塊。 |
| 圖像翻譯失敗。 | 檢查所選圖像供應商的認證資料，並呼叫 `get_configuration_status`. |
| 儲存庫翻譯沒有寫入檔案。 | 設定 `dry_run=false` 及 `confirm_write=true` 僅在使用者明確批准後才設定。 |
| 用戶端設定的更改沒有顯示。 | 重新啟動或重新載入 MCP 用戶端。 |

## 安全注意事項

- MCP 工具呼叫由主機應用程式控制的模型決定，因此儲存庫翻譯預設為試執行。
- 完整儲存庫翻譯可能會建立、更新或移除多個檔案。設定前必須先取得使用者明確批准 `confirm_write=true`.
- 設定狀態工具絕不會傳回 API 金鑰、端點或其他機密值。
- 圖片翻譯會傳回 base64 圖片資料。大型圖片可能會產生很大的工具回應。
- 代理輔助工具會將來源區塊和提示傳送至 MCP 主機。只應將使用者願意傳送給該主機代理模型的內容交由這些工具處理。
# 選擇您的工作流程

Co-op Translator 可透過三種方式使用：CLI、Python API 和 MCP 伺服器。三者具備相同的翻譯功能，但各自適合不同的工作流程。

在決定從哪裡開始時，請參閱本頁。

**如果您手動編輯翻譯:** 預設的 CLI 和 Actions 工作流程會重新翻譯已變更的來源檔案，因此這些檔案中的措辭可能會被覆蓋。接受更新前，請先檢閱差異。若要在 Markdown 區塊層級保留已接受的編輯，請使用可選用的 [Python API 翻譯狀態提供者](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## 快速決策

| 如果您想要…… | 請使用 | 從這裡開始 |
| --- | --- | --- |
| 透過終端機翻譯或檢閱存放庫 | CLI | [CLI 參考](cli.md) |
| 將翻譯功能加入 Python 指令碼、服務、筆記本或 CI 工作 | Python API | [Python API](api.md) |
| 讓 AI 代理程式翻譯或同步存放庫文件 | 代理程式技能 | [AI 代理程式工作流程](agents.md) |
| 讓編輯器或相容 MCP 的用戶端呼叫翻譯工具 | MCP 伺服器 | [MCP 伺服器](mcp.md) |
| 翻譯應用程式已載入的單一 Markdown 文件、筆記本或圖像 | Python API 或 MCP 伺服器 | [Python API](api.md) 或 [MCP 伺服器](mcp.md) |
| 使用標準輸出資料夾和中繼資料翻譯整個存放庫 | CLI 或 `run_translation` | [CLI 參考](cli.md) 或 [Python API](api.md) |

## 使用 CLI 的情況

如果由人員或 CI 工作透過 Shell 操控存放庫翻譯，請選擇 CLI。

如果您希望 Co-op Translator 探索專案檔案、建立翻譯輸出、保留專案配置、更新中繼資料及執行檢閱指令，CLI 是最直接的選擇。

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

此範例會翻譯 Markdown 和筆記本。只有在設定了 `-img` 之後才加入 [圖像提供者](configuration.md#azure-ai-vision)。若要首次只翻譯 Markdown，請按照 [您的首次翻譯](first-translation.md).

適合的情況：

- 您要透過終端機翻譯存放庫。
- 您需要適用於 CI 或發佈工作流程的可重複指令。
- 您希望使用內置的專案探索、輸出路徑、中繼資料、清理和檢閱功能。
- 相比編寫 Python 程式碼，您更喜歡使用指令介面。

## 使用 Python API 的情況

如果您希望由自己的程式碼控制工作流程，請選擇 Python API。

此 API 適用於應用程式、自動化指令碼、筆記本、服務和自訂管線。您可以呼叫低階內容翻譯 API 來翻譯個別檔案，也可以執行與 CLI 相同的存放庫層級流程編排。

翻譯單一 Markdown 文件，並決定儲存位置：

```python
import asyncio
from pathlib import Path

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


async def main() -> None:
    source_path = Path("docs/guide.md")
    target_path = Path("translations/ko/docs/guide.md")

    translated = await translate_markdown_content(
        source_path.read_text(encoding="utf-8"),
        "ko",
        {"source_path": source_path},
    )

    rewritten = rewrite_markdown_paths(
        translated,
        source_path=source_path,
        target_path=target_path,
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

從 Python 執行存放庫翻譯：

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    notebook=True,
    images=False,
    dry_run=True,
)
```

適合的情況：

- 您的應用程式已會讀取檔案、緩衝區、筆記本或圖像位元組。
- 您需要自訂驗證、儲存、記錄、重試或審批流程。
- 您想翻譯單一文件、筆記本或圖像，而非處理整個存放庫。
- 您想翻譯存放庫，但希望透過 Python 自動化，而非 Shell 指令。

## 使用 MCP 伺服器的情況

如果代理程式、編輯器或相容 MCP 的用戶端需要呼叫 Co-op Translator 工具，請選擇 MCP 伺服器。

在一般的本機設定中，使用者無須手動讓伺服器持續運行。MCP 用戶端會在需要工具時啟動 `co-op-translator-mcp` 它 `stdio` 。

代理程式可處理的使用者要求範例：

- 「將此 Markdown 檔案翻譯成韓文，並確保連結正確。」
- 「使用代理程式輔助的 MCP 工作流程將此 Markdown 檔案翻譯成韓文，並使用您自己的模型翻譯各個片段。」
- 「將此筆記本翻譯成韓文、保留程式碼儲存格，並使用 Co-op Translator MCP 重建筆記本。」
- 「將此圖像中的文字翻譯成日文，並儲存結果。」
- 以試執行方式將存放庫翻譯成西班牙文，並告訴我會有哪些變更。」
- 「檢查韓文翻譯輸出是否為最新版本。」

對於 Markdown 和筆記本，MCP 可採用兩種模式：

| 模式 | 適用情況 | 主要工具 |
| --- | --- | --- |
| 代理程式輔助 | MCP 主機代理程式應使用自己的模型翻譯各個片段，無須 Co-op Translator LLM 提供者的認證資料。 | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| 由提供者支援 | Co-op Translator 應直接呼叫 Azure OpenAI、OpenAI 或 Anthropic。 | `translate_markdown_content`, `translate_notebook_content` |

MCP 由提供者支援的 Markdown 工具呼叫格式：

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Setup\n\nInstall Co-op Translator first.",
    "language_code": "ko",
    "options": {
      "source_path": "docs/setup.md"
    }
  }
}
```

MCP 圖像工具呼叫格式：

```json
{
  "tool": "translate_image_content",
  "arguments": {
    "image_path": "assets/architecture.png",
    "language_code": "ko",
    "output_path": "translated_images/ko/assets/architecture.png"
  }
}
```

透過 MCP 進行存放庫翻譯時，預設採用試執行模式：

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": ["ko"],
    "translate_markdown": true,
    "translate_notebooks": true,
    "translate_images": false,
    "dry_run": true
  }
}
```

適合的情況：

- 您想在代理程式或編輯器中使用自然語言翻譯工作流程。
- 您想翻譯 Markdown 或筆記本，並由主機代理程式模型翻譯預先準備的片段。
- 您希望代理程式翻譯選定內容，而非整個存放庫。
- 您希望在寫入整個存放庫前加入審批步驟。
- 您希望透過單一介面使用 Markdown、筆記本、圖像、檢閱和路徑重寫工具。

## 三者如何配合

對於要翻譯存放庫的人員而言，CLI 是最佳預設選擇。若由您的程式碼負責工作流程，Python API 最為合適。若由代理程式或編輯器負責工作流程，MCP 伺服器最為合適。

三種方式都使用相同的公開 Co-op Translator API，因此您可以先使用 CLI，日後再以 Python 實現自動化，並在需要由代理程式驅動的工作流程時，向 MCP 用戶端提供相同功能。
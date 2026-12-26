# 選擇你的工作流程

Co-op Translator 可透過三種方式使用：CLI、Python API 和 MCP 伺服器。它們具備相同的翻譯功能，但各自適合不同的工作流程。

當你在考慮從哪裏開始時，請參閱此頁面。

**如果你手動編輯翻譯:** 預設的 CLI 和 Actions 工作流程會完整重新翻譯有變更的來源檔案，因此這些檔案中的措辭可能會被覆寫。接受更新前請先檢視差異。如要保留已接受的 Markdown 區塊層級編輯，請使用可選的 [Python API 翻譯狀態提供者](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## 快速決策

| 如果你想要…… | 使用 | 從這裏開始 |
| --- | --- | --- |
| 在終端機翻譯或檢視儲存庫 | CLI | [CLI 參考](cli.md) |
| 在 Python 指令碼、服務、筆記簿或 CI 工作中加入翻譯功能 | Python API | [Python API](api.md) |
| 讓 AI 代理翻譯或同步儲存庫文件 | 代理技能 | [AI 代理工作流程](agents.md) |
| 讓編輯器或相容 MCP 的用戶端呼叫翻譯工具 | MCP 伺服器 | [MCP 伺服器](mcp.md) |
| 翻譯應用程式已載入的一份 Markdown 文件、筆記簿或圖片 | Python API 或 MCP 伺服器 | [Python API](api.md) 或 [MCP 伺服器](mcp.md) |
| 使用標準輸出資料夾和中繼資料翻譯整個儲存庫 | CLI 或 `run_translation` | [CLI 參考](cli.md) 或 [Python API](api.md) |

## 適合使用 CLI 的情況

如果由使用者或 CI 工作透過 shell 操作儲存庫翻譯，請選擇 CLI。

如果你想讓 Co-op Translator 探索專案檔案、建立翻譯後的輸出、保留專案版面配置、更新中繼資料，以及執行檢視命令，CLI 是最直接的選擇。

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

此範例會翻譯 Markdown 和筆記簿。只有在設定好 `-img` 之後才加入 [圖片供應商](configuration.md#azure-ai-vision)。如要首次只翻譯 Markdown，請按照 [你的首次翻譯](first-translation.md).

適用情況：

- 你要在終端機翻譯儲存庫。
- 你想為 CI 或發布工作流程使用可重複執行的命令。
- 你想使用內置的專案探索、輸出路徑、中繼資料、清理和檢視功能。
- 你偏好使用命令介面，而非編寫 Python 程式碼。

## 適合使用 Python API 的情況

如果你希望由自己的程式碼控制工作流程，請選擇 Python API。

此 API 適用於應用程式、自動化指令碼、筆記簿、服務和自訂管道。你可以呼叫低階內容翻譯 API 來翻譯個別檔案，亦可以執行與 CLI 相同的儲存庫層級協調流程。

翻譯一份 Markdown 文件，並決定儲存位置：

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

使用 Python 執行儲存庫翻譯：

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

適用情況：

- 你的應用程式已能讀取檔案、緩衝區、筆記簿或圖片位元組。
- 你需要自訂驗證、儲存、記錄、重試或審批流程。
- 你想翻譯一份文件、筆記簿或圖片，而非處理整個儲存庫。
- 你想翻譯儲存庫，但想透過 Python 自動化而非 shell 命令執行。

## 適合使用 MCP 伺服器的情況

如果你希望由代理、編輯器或相容 MCP 的用戶端呼叫 Co-op Translator 工具，請選擇 MCP 伺服器。

在一般的本機設定中，使用者無須手動讓伺服器持續執行。MCP 用戶端會在需要使用工具時啟動 `co-op-translator-mcp` ， `stdio` 。

代理可以處理的使用者要求範例：

- 「將這份 Markdown 檔案翻譯成韓文，並確保連結正確。」
- 「使用代理輔助的 MCP 工作流程，將這份 Markdown 檔案翻譯成韓文，並使用你自己的模型翻譯各個片段。」
- 「將這份筆記簿翻譯成韓文，保留程式碼儲存格，並使用 Co-op Translator MCP 重建筆記簿。」
- 「將這張圖片中的文字翻譯成日文，並儲存結果。」
- 「試行西班牙文的儲存庫翻譯，並告訴我會有哪些變更。」
- 「檢查韓文翻譯輸出是否為最新版本。」

對於 Markdown 和筆記簿，MCP 可使用兩種模式：

| 模式 | 適用情況 | 主要工具 |
| --- | --- | --- |
| 代理輔助 | MCP 主機代理應使用自己的模型翻譯各個片段，而無須提供 Co-op Translator LLM 供應商憑證。 | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| 由供應商支援 | Co-op Translator 應直接呼叫 Azure OpenAI、OpenAI 或 Anthropic。 | `translate_markdown_content`, `translate_notebook_content` |

MCP 由供應商支援的 Markdown 工具呼叫格式：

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

MCP 圖片工具呼叫格式：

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

透過 MCP 進行儲存庫翻譯時，預設會以試行模式執行：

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

適用情況：

- 你想在代理或編輯器中使用自然語言翻譯工作流程。
- 你想翻譯 Markdown 或筆記簿，並由主機代理模型翻譯預先整理好的片段。
- 你想讓代理翻譯選定內容，而非整個儲存庫。
- 你想在寫入整個儲存庫之前加入審批步驟。
- 你想使用一個介面，提供 Markdown、筆記簿、圖片、檢視和路徑重寫工具。

## 它們如何配合使用

CLI 是最適合人手翻譯儲存庫的預設選擇。當工作流程由你的程式碼控制時，Python API 最合適。當工作流程由代理或編輯器控制時，MCP 伺服器最合適。

這三種方式都使用相同的公開 Co-op Translator API，因此你可以先使用 CLI，之後再透過 Python 自動化，並在需要由代理驅動的工作流程時，向 MCP 用戶端提供相同功能。
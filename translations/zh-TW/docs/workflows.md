# 選擇您的工作流程

Co-op Translator 可透過三種方式使用：CLI、Python API 和 MCP 伺服器。它們具備相同的翻譯功能，但各自適合不同的工作流程。

在決定從何處開始時，請參考本頁。

**如果您手動編輯翻譯:** 預設的 CLI 和 Actions 工作流程會重新翻譯有變更的來源檔案，因此您在這些檔案中的措辭可能會被覆蓋。接受更新前請先檢閱差異。若要保留 Markdown 區塊層級中已接受的編輯，請使用選用的 [Python API 翻譯狀態提供者](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## 快速決策

| 如果您想要…… | 請使用 | 從這裡開始 |
| --- | --- | --- |
| 在終端機中翻譯或檢閱儲存庫 | CLI | [CLI 參考](cli.md) |
| 在 Python 指令碼、服務、筆記本或 CI 工作中加入翻譯功能 | Python API | [Python API](api.md) |
| 讓 AI 代理程式翻譯或同步儲存庫文件 | 代理程式技能 | [AI 代理程式工作流程](agents.md) |
| 讓編輯器或相容 MCP 的用戶端呼叫翻譯工具 | MCP 伺服器 | [MCP 伺服器](mcp.md) |
| 翻譯應用程式已載入的單一 Markdown 文件、筆記本或圖片 | Python API 或 MCP 伺服器 | [Python API](api.md) 或 [MCP 伺服器](mcp.md) |
| 使用標準輸出資料夾和中繼資料翻譯整個儲存庫 | CLI 或 `run_translation` | [CLI 參考](cli.md) 或 [Python API](api.md) |

## 使用 CLI 的時機

當人員或 CI 工作要透過 shell 執行儲存庫翻譯時，請選擇 CLI。

若您希望 Co-op Translator 探索專案檔案、建立翻譯後的輸出、保留專案版面配置、更新中繼資料並執行檢閱命令，CLI 是最直接的選擇。

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

此範例會翻譯 Markdown 和筆記本。請在設定 `-img` 之後才加入 [圖片提供者](configuration.md#azure-ai-vision)。若要首次只翻譯 Markdown，請參閱 [您的首次翻譯](first-translation.md).

適用情境：

- 您要在終端機中翻譯儲存庫。
- 您需要用於 CI 或發行工作流程的可重複命令。
- 您想使用內建的專案探索、輸出路徑、中繼資料、清理和檢閱功能。
- 您偏好使用命令介面，而不是撰寫 Python 程式碼。

## 使用 Python API 的時機

當您希望由自己的程式碼控制工作流程時，請選擇 Python API。

此 API 適用於應用程式、自動化指令碼、筆記本、服務和自訂管線。您可以呼叫低階內容翻譯 API 來翻譯個別檔案，也可以執行與 CLI 相同的儲存庫層級協調流程。

翻譯單一 Markdown 文件，並決定要儲存的位置：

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

適用情境：

- 您的應用程式已讀取檔案、緩衝區、筆記本或圖片位元組。
- 您需要自訂驗證、儲存、記錄、重試或核准流程。
- 您想翻譯單一文件、筆記本或圖片，而不處理整個儲存庫。
- 您想翻譯儲存庫，但希望透過 Python 自動化，而非 shell 命令。

## 使用 MCP 伺服器的時機

當代理程式、編輯器或相容 MCP 的用戶端需要呼叫 Co-op Translator 工具時，請選擇 MCP 伺服器。

在一般的本機設定中，使用者不需要手動讓伺服器持續執行。MCP 用戶端會在需要使用工具時啟動 `co-op-translator-mcp` ，並在 `stdio` 不再需要時停止。

代理程式可處理的使用者請求範例：

- 「將這個 Markdown 檔案翻譯成韓文，並保持連結正確。」
- 「使用代理程式輔助的 MCP 工作流程，將這個 Markdown 檔案翻譯成韓文，並使用您自己的模型翻譯各個片段。」
- 「將這個筆記本翻譯成韓文，保留程式碼儲存格，並使用 Co-op Translator MCP 重建筆記本。」
- 「將這張圖片中的文字翻譯成日文，並儲存結果。」
- 「試執行將儲存庫翻譯成西班牙文，並告訴我會有哪些變更。」
- 「檢查韓文翻譯輸出是否為最新版本。」

對於 Markdown 和筆記本，MCP 有兩種運作模式：

| 模式 | 適用時機 | 主要工具 |
| --- | --- | --- |
| 代理程式輔助 | MCP 主機代理程式應使用自己的模型翻譯各個片段，而不使用 Co-op Translator 的 LLM 提供者憑證。 | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| 使用提供者 | Co-op Translator 應直接呼叫 Azure OpenAI、OpenAI 或 Anthropic。 | `translate_markdown_content`, `translate_notebook_content` |

使用 MCP 提供者的 Markdown 工具呼叫格式：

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

透過 MCP 執行儲存庫翻譯時，預設為試執行：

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

適用情境：

- 您想在代理程式或編輯器中使用自然語言翻譯工作流程。
- 您想翻譯 Markdown 或筆記本，並由主機代理程式模型翻譯預先準備好的片段。
- 您希望代理程式翻譯選定的內容，而非整個儲存庫。
- 您希望在寫入整個儲存庫之前先經過核准。
- 您希望透過單一介面使用 Markdown、筆記本、圖片、檢閱和路徑改寫工具。

## 如何搭配使用

對人員而言，CLI 是翻譯儲存庫的最佳預設選擇。若由您的程式碼掌控工作流程，Python API 最合適。若由代理程式或編輯器掌控工作流程，MCP 伺服器最合適。

這三種方式都使用相同的公開 Co-op Translator API，因此您可以先從 CLI 開始，之後再使用 Python 自動化，並在需要由代理程式驅動的工作流程時，將相同的功能提供給 MCP 用戶端。
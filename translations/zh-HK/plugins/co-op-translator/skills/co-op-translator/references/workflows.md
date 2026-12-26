# 工作流程指令

使用專案的 Python 環境，並在原始碼根目錄中執行指令，
除非明確指定根目錄。將範例中的語言替換為
使用者所選的語言。

## 儲存庫翻譯與同步

對於預設版面配置中的 Markdown 和筆記本 `translations/<lang>/` ：

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

只使用 `-md` （筆記本不在範圍內時）。如果沒有內容類型旗標，
翻譯會包含圖片，並需要設定 Vision。
審核 CLI 會一併檢查 Markdown 和筆記本；如需範圍較窄的 `run_review` 審核，請使用
明確指定類型。發現錯誤時，審核會回報非零結束狀態，
或在透過 Python 呼叫時引發 `RuntimeError` 。請先檢查
回報的問題，再判斷是否屬於執行失敗。

第二個指令會呼叫提供者並寫入檔案。一般協調流程
亦可更新 README 語言表格、遷移舊版語言資料夾，以及
清理孤立的翻譯。請檢查最終差異。 `-y` 會移除互動式
提示；但不會擴大使用者的授權範圍。

結構化進度使用 `co-op.translation.event.v1`。請讀取 `type`, `stage_key`,
`language`, `current_path`, `completed`，以及（如有） `total` 。計數會按階段
而異。請檢查錯誤和最終審核結果，而不只是最後一個事件。
`--dry-run` 不會寫入事件檔案。

如需使用自訂版面配置，請使用公開 API。此方法不依賴較新的
CLI 輸出目錄旗標：

```python
from co_op_translator.api import run_review, run_translation

settings = dict(
    language_codes="ko ja",
    root_dir="./docs",
    translations_dir="i18n",
    markdown=True,
)
run_translation(**settings, dry_run=True)
# After checking the preview, run these in the same environment:
run_translation(**settings, json_events_path="translation-events.ndjson")
run_translation(**settings, dry_run=True)
run_review(**settings)
```

請仔細審核自訂版面配置：如果診斷工具將生成的翻譯視為
來源檔案，請先檢查檔案探索和排除設定，再解讀計數。
請勿刪除翻譯或停用整類警告來通過審核。

對於現有的 MCP，請使用相同設定呼叫 `run_translation` ，並使用
`dry_run=true`。如要執行已獲授權的工作，請設定 `dry_run=false` 和
`confirm_write=true`。請檢查 `ok`, `error`和 `events`。之後請使用 `run_review`
。工具名稱可能會因主機而使用不同的命名空間。

## 代理程式輔助的 Markdown

公開 Python API 和 MCP 使用相同的 prepare/finish 合約。使用 Python 時，
如果不同指令需要共用狀態，請將工作和已翻譯的區塊儲存為 UTF-8 JSON，並放在來源掃描範圍以外
的位置。請勿只在記憶體中保留工作狀態，讓它跨越多個殼層程序。
。

```python
from co_op_translator.api import (
    start_markdown_agent_translation,
    finish_markdown_agent_translation,
)

job = start_markdown_agent_translation(
    document=source_text,
    language_code="ko",
    source_path="docs/guide.md",
)
# Read job["chunks"]. Translate each chunk["source"] using chunk["prompt"].
# Keep every placeholder exactly as returned. Use chunk["id"] as chunk_id.
translated_chunks = [
    {"chunk_id": chunk_id, "translated_text": translated_text}
    for chunk_id, translated_text in completed_translations
]
result = finish_markdown_agent_translation(job, translated_chunks)
# Inspect result["warnings"], then use result["content"].
```

`source_text` 以及 `completed_translations` 以上是由主機代理程式提供的來源內容和實際
翻譯。這些內容不會自動形成提供者呼叫迴圈。如果目的地會改變相對路徑，請在儲存前呼叫
，並檢查重寫後的程式碼範例： `rewrite_markdown_paths`
。

```python
from co_op_translator.api import rewrite_markdown_paths

content = rewrite_markdown_paths(
    result["content"],
    source_path="docs/guide.md",
    target_path="translations/ko/docs/guide.md",
    policy={
        "language_code": "ko",
        "root_dir": ".",
        "translations_dir": "translations",
        "translation_types": ["markdown"],
    },
)
```

使用 MCP 時，請將完整的原始 `job` 內容及已翻譯區塊傳送至
`finish_markdown_agent_translation`，然後寫入傳回的 `content`.

## 代理程式輔助的筆記本

請使用 `start_notebook_agent_translation(notebook, language_code, source_path)` 和
`finish_notebook_agent_translation(job, translated_chunks)` 代替。翻譯傳回的 Markdown 儲存格區塊。保留儲存格 ID、程式碼、輸出、執行
次數和筆記本中繼資料。如有路徑變更，請使用
。 `rewrite_notebook_paths` 。
finish 結果會將 JSON 字串儲存在 `result["notebook"]`；Markdown
則使用 `result["content"]`。請檢查 `result["warnings"]`，解析筆記本
JSON，並將非 Markdown 儲存格與來源進行比較。

## 設定和最新參考資料

使用現有設定。儲存庫批次需要 Azure OpenAI、OpenAI 或
Anthropic 認證；圖片文字另外需要 Azure AI Vision。上文所述的主機
代理程式模式不會使用這些提供者認證。

- [提供者設定](https://azure.github.io/co-op-translator/configuration/)
- [Python API](https://azure.github.io/co-op-translator/api/)
- [MCP 設定和工具](https://azure.github.io/co-op-translator/mcp/)
- [CLI 參考](https://azure.github.io/co-op-translator/cli/)

如果行為有所不同，請參閱已安裝版本的說明和以下參考資料。
# 工作流程指令

使用專案的 Python 環境，並從原始碼根目錄執行指令，
除非明確指定根目錄。將範例語言替換為
使用者所選的語言。

## 儲存庫翻譯與同步

對於預設的 Markdown 和 notebooks，使用 `translations/<lang>/` 版面配置：

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

僅在 `-md` notebooks 不在處理範圍內時使用。若沒有內容類型旗標，
翻譯會包括圖片，並需要設定 Vision。
審核 CLI 會一併檢查 Markdown 和 notebooks；如需 `run_review` 較
明確指定類型。若發現錯誤，審核會回報非零結束狀態，或透過 Python 引發
異常 `RuntimeError` 。在將其視為執行失敗之前，請先檢視
所回報的問題。

第二個指令會呼叫供應商並寫入檔案。一般的協調流程
亦可能更新 README 語言表、遷移舊版語言資料夾，以及
清理孤立的翻譯。請檢視最終差異。 `-y` 會移除互動式
提示；但不會擴大使用者的授權範圍。

結構化進度使用 `co-op.translation.event.v1`。請讀取 `type`, `stage_key`,
`language`, `current_path`, `completed`，並在有提供時讀取 `total` 。計數會按
階段計算。請檢視錯誤和最終審核結果，而不只是最後一個事件。
`--dry-run` 不會寫入事件檔案。

對於自訂版面配置，請使用公開 API。此做法不必依賴較新版本的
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

請仔細審核自訂版面配置：如果診斷結果將產生的翻譯視為來源檔案，
在解讀計數之前，請先檢視檔案探索和排除設定。
請勿刪除翻譯，或隱藏整類警告以令審核通過。

對於現有的 MCP，請使用 `run_translation` 並採用相同設定，以及
`dry_run=true`。若要執行已獲授權的工作，請設定 `dry_run=false` 和
`confirm_write=true`。請檢視 `ok`, `error`和 `events`。之後使用 `run_review`
。工具名稱可能會因主機而採用不同的命名空間。

## 代理程式輔助的 Markdown

公開 Python API 和 MCP 使用相同的 prepare/／finish 合約。使用 Python 時，
請將工作和已翻譯的區塊儲存為 UTF-8 JSON，並放在來源掃描範圍以外，
以便不同指令共用狀態。請勿只在記憶體中保留工作狀態，
讓它跨越不同的 shell 程序。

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

`source_text` 和 `completed_translations` 以上是主機代理程式提供的來源及實際
翻譯內容。這些並非自動呼叫供應商的迴圈。如果目的地變更了相對路徑，請先呼叫
，再儲存並檢視經改寫的程式碼範例： `rewrite_markdown_paths`
在 MCP 中，請將完整的原始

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

內容及已翻譯區塊傳送至 `job` ，然後寫入傳回的
`finish_markdown_agent_translation`。 `content`.

## 代理程式輔助的 notebooks

請改用 `start_notebook_agent_translation(notebook, language_code, source_path)` 和
`finish_notebook_agent_translation(job, translated_chunks)` 。翻譯
傳回的 Markdown 儲存格區塊。請保留儲存格 ID、程式碼、輸出、執行
次數和 notebook 中繼資料。對於已變更的路徑，請使用 `rewrite_notebook_paths` 。
finish 結果會將 JSON 字串儲存在 `result["notebook"]`；Markdown
則使用 `result["content"]`。請檢視 `result["warnings"]`，解析 notebook
JSON，並將非 Markdown 儲存格與來源進行比較。

## 設定與現行參考資料

請使用現有設定。儲存庫批次作業需要 Azure OpenAI、OpenAI 或
Anthropic 憑證；圖片文字亦需要 Azure AI Vision。上述主機
代理程式模式不會使用這些供應商憑證。

- [供應商設定](https://azure.github.io/co-op-translator/configuration/)
- [Python API](https://azure.github.io/co-op-translator/api/)
- [MCP 設定與工具](https://azure.github.io/co-op-translator/mcp/)
- [CLI 參考資料](https://azure.github.io/co-op-translator/cli/)

如行為有所不同，請參閱已安裝版本的說明及以下參考資料。
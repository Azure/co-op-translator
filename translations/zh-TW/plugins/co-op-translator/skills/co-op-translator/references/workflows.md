# 工作流程命令

使用專案的 Python 環境，並從原始碼根目錄執行命令；
除非明確指定根目錄。將範例中的語言替換為
使用者選擇的語言。

## 儲存庫翻譯與同步

對於 Markdown 和筆記本，若使用預設的 `translations/<lang>/` 版面配置：

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

僅使用 `-md` （筆記本不在處理範圍內時）。若未指定內容類型旗標，
翻譯會包含圖片，且需要設定 Vision。
審查 CLI 會一併檢查 Markdown 和筆記本；若需要縮小 `run_review` 審查範圍，請搭配
明確指定類型。若發現錯誤，審查會回報非零結束
狀態，或透過 Python 呼叫時引發 `RuntimeError` 例外。請檢查
回報的問題，再判定這是否為執行失敗。

第二個命令會呼叫提供者並寫入檔案。一般的協調流程
也可能更新 README 語言表格、遷移舊版語言資料夾，以及
清除孤立的翻譯。請檢查最後的差異。 `-y` 會移除互動式
提示；但不會擴大使用者授予的授權範圍。

結構化進度使用 `co-op.translation.event.v1`。請讀取 `type`, `stage_key`,
`language`, `current_path`, `completed`，以及 `total` （若有提供）。計數會依
階段而異。請檢查錯誤和最後的審查結果，而不只看最後一個事件。
`--dry-run` 不會寫入事件檔案。

自訂版面配置請使用公開 API。此做法不必依賴較新版本的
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

請仔細審查自訂版面配置：如果診斷結果將產生的翻譯
視為原始碼檔案，請先檢查檔案探索和排除設定，再解讀計數。
不要為了讓審查通過而刪除翻譯，或抑制整類警告。

對於既有的 MCP，請在相同設定下呼叫 `run_translation` ，並使用
`dry_run=true`。若要執行已獲授權的工作，請設定 `dry_run=false` 和
`confirm_write=true`。請檢查 `ok`, `error`，以及 `events`。之後請使用 `run_review`
。工具名稱可能會依主機使用不同的命名空間。

## 代理輔助的 Markdown

公開 Python API 與 MCP 使用相同的 prepare/／finish 契約。使用 Python 時，
若不同命令需要共用狀態，請將工作和翻譯片段以 UTF-8 JSON
儲存在原始碼掃描範圍之外。請勿只在記憶體中保留工作狀態，
以供不同的 Shell 程序共用。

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

`source_text` 和 `completed_translations` （上方所述）是主機代理程式提供的原始內容與實際
翻譯內容。它們不會自動觸發提供者
迴圈。若目的地變更了相對路徑，請在儲存前呼叫 `rewrite_markdown_paths`
，並檢查改寫後的程式碼範例：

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

使用 MCP 時，請傳送完整的原始內容 `job` 和翻譯片段至
`finish_markdown_agent_translation`，然後寫入回傳的 `content`.

## 代理輔助的筆記本

請改用 `start_notebook_agent_translation(notebook, language_code, source_path)` 和
`finish_notebook_agent_translation(job, translated_chunks)` 。請翻譯
回傳的 Markdown 儲存格片段。保留儲存格 ID、程式碼、輸出、執行
計數和筆記本中繼資料。路徑變更時請使用 `rewrite_notebook_paths` 。
finish 結果會將 JSON 字串儲存在 `result["notebook"]`；Markdown
使用 `result["content"]`。請檢查 `result["warnings"]`，解析筆記本
JSON，並將非 Markdown 儲存格與來源進行比較。

## 設定與目前參考資料

請使用現有設定。儲存庫批次作業需要 Azure OpenAI、OpenAI 或
Anthropic 憑證；圖片文字另外需要 Azure AI Vision。上方的主機
代理程式模式不會使用這些提供者憑證。

- [提供者設定](https://azure.github.io/co-op-translator/configuration/)
- [Python API](https://azure.github.io/co-op-translator/api/)
- [MCP 設定與工具](https://azure.github.io/co-op-translator/mcp/)
- [CLI 參考資料](https://azure.github.io/co-op-translator/cli/)

若行為有所不同，請參閱已安裝版本的說明及以下參考資料。
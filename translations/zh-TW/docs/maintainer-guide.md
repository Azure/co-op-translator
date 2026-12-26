# 維護者指南

本頁概述 API、CLI 與文件網站如何串接。

## 公開 API 邊界

穩定的 Python API 匯出自：

```python
co_op_translator.api
```

公開 API 分為內容翻譯輔助工具、路徑改寫輔助工具、專案協調與審查：

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

`TranslationStateProvider` 是託管整合的持久化邊界。
它必須將產生的候選版本與已接受的基準版本分開，以免
尚未合併的翻譯成為事實來源。

新增公開 API 時，請更新：

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- 相關 API 測試（位於 `tests/co_op_translator/`，例如 `test_api.py` 或 `test_review_api.py`

避免將較低階的 `core` 模組文件化為穩定 API，除非專案打算直接支援它們。

## CLI 進入點

套件定義了以下 Poetry 指令碼：

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` 依指令碼名稱分派：

- `translate` 呼叫 `co_op_translator.cli.translate.translate_command`
- `evaluate` 呼叫 `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` 呼叫 `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` 呼叫 `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` 略過 `__main__.py` 並呼叫 `co_op_translator.mcp.server:main` 。

新增或變更 CLI 選項時，請更新：

- 相關的 `src/co_op_translator/cli/*.py` 指令
- `docs/cli.md`
- CLI 相關測試（若行為有所變更）

## MCP 伺服器

MCP 伺服器實作於：

```python
co_op_translator.mcp.server
```

伺服器刻意包裝公開 Python API，而非呼叫較低階的 `core` 模組。請維持此邊界，讓 MCP 用戶端、Python 呼叫端與 CLI 共用相同的行為。

新增或變更 MCP 工具時，請更新：

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` 若公開 API 範圍有所變更

儲存庫翻譯工具可透過 MCP 由模型呼叫，且可能寫入許多檔案。請將 `dry_run=True` 設為預設值，並要求 `confirm_write=True` 才能執行非試執行的專案翻譯。

## 翻譯流程

專案翻譯的高階流程如下：

1. 剖析 CLI 引數或 API 參數。
2. 驗證 LLM 設定 `LLMConfig`.
3. 選取影像翻譯時，驗證設定的影像提供者。
4. 正規化語言代碼。
5. 偵測舊版語言資料夾別名。
6. 預估翻譯量。
7. 更新 README 的語言/／課程章節（適用時）。
8. 將專案翻譯委派給 `ProjectTranslator`.
9. `ProjectTranslator` 將檔案處理委派給 `TranslationManager`.

`TranslationManager` 由專門處理各種檔案類型的 mixin 組成：

- `ProjectMarkdownTranslationMixin` 負責讀取 Markdown 檔案、翻譯內容、改寫路徑、處理中繼資料與免責聲明，以及寫入檔案。
- `ProjectNotebookTranslationMixin` 負責讀取 Notebook 檔案、翻譯 Markdown 儲存格、改寫路徑、處理中繼資料與免責聲明，以及寫入檔案。
- `ProjectImageTranslationMixin` 負責探索影像、擷取文字/與翻譯、寫入算繪後的影像，以及處理中繼資料。

較低階的內容 API 會略過專案工作流程：

1. `translate_markdown_content` 和 `translate_notebook_content` 僅翻譯記憶體中的內容。
2. `translate_image_content` 翻譯單張影像中的文字，並回傳算繪後的影像物件。
3. `rewrite_markdown_paths` 和 `rewrite_notebook_paths` 是明確的後處理輔助工具。它們不會執行翻譯，也不會寫入專案檔案。

## 審查流程

確定性的審查流程如下：

1. 剖析 CLI 引數或 API 參數。
2. 正規化要求的語言代碼。
3. 建立一個或多個審查目標，來源為 `root_dir`, `root_dirs`或 `groups`.
4. 可選擇使用 `--changed-from`.
5. 限制來源檔案。/對結構、翻譯是否為最新、Markdown 完整性、本機連結及影像路徑執行確定性檢查。
6. 輸出純文字或 GitHub Flavored Markdown。
7. 找到審查錯誤時以失敗狀態結束。

審查流程不需要 API 金鑰，仍可用於本機檢查或選擇加入的使用者 CI。此儲存庫不會 `co-op-review` 在每個 pull request 上自動執行。

## 更新釘選的相依性

變更 `pyproject.toml`中的相依性後，請執行 `poetry lock` 並使用 `poetry-plugin-export`重新產生兩份匯出檔。請保留 SHA-256 雜湊值。

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

保留 `az-ai-healthcheck[vision]` 和 `pyjwt[crypto]` 於 `requirements.txt` 中（若匯出工具省略額外名稱）。請執行 `python -m pytest tests/test_dependency_manifests.py` 以依照 lock 檔案檢查版本、雜湊值和額外項目。

建置、文件與 Poetry 啟動環境各自有獨立的 `requirements-*.in` 檔案。若要更新其中一個，請執行對應 `.txt` 標頭中的命令。模糊測試工作使用位於 `--upgrade`的 Python 3.12 Linux x86-64 wheel。 `requirements-fuzz.txt`.

## 文件網站

文件網站的設定由以下項目控制：

```text
mkdocs.yml
requirements-docs.txt
docs/
```

此 `docs/` 目錄是文件的正式來源。除非專案刻意新增另一個已發布的文件入口，否則請勿在此目錄之外新增面向終端使用者的指南。

在本機建置：

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

在本機預覽：

```bash
python -m mkdocs serve
```

產生的網站會寫入 `site/`，該目錄已加入 git 忽略清單。

## GitHub Pages 工作流程

`.github/workflows/docs.yml` 會在 pull request 上建置網站，並在推送至 `main`.

時部署。

```bash
pip install --require-hashes -r requirements-docs.txt
```

文件工作流程只會安裝文件工具鏈。 `mkdocs.yml` 指向 `mkdocstrings` 以便 `src/` 不必安裝完整的執行階段相依性套件，即可從原始碼樹呈現公開 API 頁面。如果未來的 API 文件需要在建置期間匯入選用的執行階段提供者，請一併更新 `.github/workflows/docs.yml` 與本指南。

## 文件品質標準

合併文件變更前，請執行：

```bash
python -m mkdocs build --strict
git diff --check
```

使用嚴格建置，讓失效連結、無效導覽項目和 API 呈現問題能及早導致失敗。
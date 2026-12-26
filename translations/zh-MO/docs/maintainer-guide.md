# 維護者指南

本頁概述 API、CLI 與文件網站如何連結在一起。

## 公開 API 界線

穩定的 Python API 由以下位置匯出：

```python
co_op_translator.api
```

公開 API 分為內容翻譯輔助工具、路徑重寫輔助工具、專案協調及審核：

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

`TranslationStateProvider` 是託管整合的持久化界線。
必須將產生的候選內容與已接受的基準內容分開，確保
尚未合併的翻譯不會成為可信來源。

新增公開 API 時，請更新：

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- 位於以下位置的相關 API 測試 `tests/co_op_translator/`，例如 `test_api.py` 或 `test_review_api.py`

避免將較低層級的 `core` 模組記錄為穩定 API，除非專案打算直接支援這些模組。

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

`src/co_op_translator/__main__.py` 會按指令碼名稱進行分派：

- `translate` 會呼叫 `co_op_translator.cli.translate.translate_command`
- `evaluate` 會呼叫 `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` 會呼叫 `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` 會呼叫 `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` 會繞過 `__main__.py` 並直接呼叫 `co_op_translator.mcp.server:main` 。

新增或變更 CLI 選項時，請更新：

- 相關的 `src/co_op_translator/cli/*.py` 指令
- `docs/cli.md`
- 如行為有所變更，請更新與 CLI 相關的測試

## MCP 伺服器

MCP 伺服器的實作位於：

```python
co_op_translator.mcp.server
```

伺服器刻意包裝公開 Python API，而非呼叫較低層級的 `core` 模組。請維持此界線，讓 MCP 用戶端、Python 呼叫方及 CLI 共用相同行為。

新增或變更 MCP 工具時，請更新：

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` 如公開 API 介面有所變更

可透過 MCP 呼叫的儲存庫翻譯工具能寫入許多檔案。請將 `dry_run=True` 設為預設值，並要求在非試執行的專案翻譯前 `confirm_write=True` 。

## 翻譯流程

高層級的專案翻譯流程如下：

1. 解析 CLI 引數或 API 參數。
2. 使用以下設定驗證 LLM 設定 `LLMConfig`.
3. 選取圖片翻譯時，驗證已設定的圖片供應者。
4. 正規化語言代碼。
5. 偵測舊版語言資料夾別名。
6. 估算翻譯量。
7. 在適用情況下，更新 README 的語言/課程部分。
8. 將專案翻譯交由 `ProjectTranslator`.
9. `ProjectTranslator` 將檔案處理交由 `TranslationManager`.

`TranslationManager` 由專責的檔案類型混入類別組成：

- `ProjectMarkdownTranslationMixin` 負責 Markdown 檔案讀取、內容翻譯、路徑重寫、元資料、免責聲明及寫入。
- `ProjectNotebookTranslationMixin` 負責筆記本檔案讀取、Markdown 儲存格翻譯、路徑重寫、元資料、免責聲明及寫入。
- `ProjectImageTranslationMixin` 負責圖片探索、文字擷取/翻譯、已渲染圖片寫入及元資料。

較低層級的內容 API 會略過專案工作流程：

1. `translate_markdown_content` 及 `translate_notebook_content` 只會翻譯記憶體中的內容。
2. `translate_image_content` 會翻譯單張圖片中的文字，並傳回已渲染的圖片物件。
3. `rewrite_markdown_paths` 及 `rewrite_notebook_paths` 是明確的後處理輔助工具。它們不會進行翻譯，也不會寫入專案。

## 審核流程

確定性的審核流程如下：

1. 解析 CLI 引數或 API 參數。
2. 正規化要求的語言代碼。
3. 根據以下內容建立一個或多個審核目標 `root_dir`, `root_dirs`，或 `groups`.
4. 可選擇使用以下項目限制來源檔案 `--changed-from`.
5. 執行確定性檢查，檢查結構、翻譯新舊狀態、Markdown 完整性，以及本地連結/圖片路徑。
6. 輸出純文字或 GitHub 風格的 Markdown。
7. 如發現審核錯誤，則以失敗狀態結束。

審核流程無需 API 金鑰，仍可用於本地檢查或選擇性啟用的消費者 CI。本儲存庫不會在每個拉取請求上自動執行 `co-op-review` 。

## 更新固定版本的依賴項

在變更 `pyproject.toml`中的依賴項後，執行 `poetry lock` 並使用 `poetry-plugin-export`重新產生兩個匯出檔。保留 SHA-256 雜湊值。

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

若匯出工具省略額外名稱，請保留 `az-ai-healthcheck[vision]` 及 `pyjwt[crypto]` 於 `requirements.txt` 中。執行 `python -m pytest tests/test_dependency_manifests.py` 以對照鎖定檔檢查版本、雜湊值及額外依賴項。

建置、文件及 Poetry 啟動環境各自有獨立的 `requirements-*.in` 檔案。若要更新其中一個，請執行相應 `.txt` 標題中的指令，並加上 `--upgrade`。模糊測試工作會在 `requirements-fuzz.txt`.

## 文件網站

文件網站的設定由以下項目管理：

```text
mkdocs.yml
requirements-docs.txt
docs/
```

目錄是正式的文件來源。除非專案有意新增另一個已發布的文件介面，否則請勿在此目錄以外新增面向終端使用者的指南。 `docs/` 目錄是正式的文件來源。除非專案有意新增另一個已發布的文件介面，否則請勿在此目錄以外新增面向終端使用者的指南。

在本機建置：

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

在本機預覽：

```bash
python -m mkdocs serve
```

產生的網站會寫入 `site/`，此路徑已加入 git 忽略清單。

## GitHub Pages 工作流程

`.github/workflows/docs.yml` 會在拉取請求上建置網站，並在推送至 `main`.

時部署網站。

```bash
pip install --require-hashes -r requirements-docs.txt
```

文件工作流程只會安裝文件工具鏈。 `mkdocs.yml` 指向 `mkdocstrings` 中的 `src/` ，因此無需安裝完整的執行階段依賴項，就能從原始碼樹渲染公開 API 頁面。如果未來的 API 文件需要在建置期間匯入選用的執行階段供應者，請一併更新 `.github/workflows/docs.yml` 及本指南。

## 文件品質要求

合併文件變更前，請執行：

```bash
python -m mkdocs build --strict
git diff --check
```

使用嚴格建置，讓失效連結、無效導覽項目及 API 渲染問題能及早導致建置失敗。
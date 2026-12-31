# 維護者指南

本頁概述 API、CLI 與文件網站如何連接在一起。

## 公開 API 界線

穩定的 Python API 由以下位置匯出：

```python
co_op_translator.api
```

公開 API 分為內容翻譯輔助工具、路徑改寫輔助工具、專案協調及審閱：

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
它必須將產生的候選內容與已接受的基準分開，確保
未合併的翻譯不會成為真實資料來源。

新增公開 API 時，請更新：

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- 位於以下位置的相關 API 測試 `tests/co_op_translator/`例如 `test_api.py` 或 `test_review_api.py`

除非專案有意直接支援，否則避免將較低層級的 `core` 模組記錄為穩定 API。

## CLI 進入點

此套件定義了以下 Poetry 指令碼：

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` 會按指令碼名稱分派：

- `translate` 會呼叫 `co_op_translator.cli.translate.translate_command`
- `evaluate` 會呼叫 `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` 會呼叫 `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` 會呼叫 `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` 會繞過 `__main__.py` 並呼叫 `co_op_translator.mcp.server:main` 直接呼叫。

新增或修改 CLI 選項時，請更新：

- 相關的 `src/co_op_translator/cli/*.py` 指令
- `docs/cli.md`
- 如行為有所變更，請更新 CLI 相關測試

## MCP 伺服器

MCP 伺服器的實作位置：

```python
co_op_translator.mcp.server
```

伺服器刻意包裝公開 Python API，而非呼叫較低層級的 `core` 模組。請維持此界線，確保 MCP 用戶端、Python 呼叫端與 CLI 的行為一致。

新增或修改 MCP 工具時，請更新：

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` 如公開 API 範圍有所變更

儲存庫翻譯工具可透過 MCP 由模型呼叫，並能寫入大量檔案。請將 `dry_run=True` 設為預設值，並要求先 `confirm_write=True` 才可進行非試執行的專案翻譯。

## 翻譯流程

專案翻譯的大致流程如下：

1. 剖析 CLI 引數或 API 參數。
2. 使用以下項目驗證 LLM 設定 `LLMConfig`.
3. 選擇圖像翻譯時，驗證已設定的圖像供應商。
4. 正規化語言代碼。
5. 偵測舊版語言資料夾別名。
6. 估算翻譯量。
7. 在適用情況下，更新 README 的語言/課程部分。
8. 將專案翻譯委派給 `ProjectTranslator`.
9. `ProjectTranslator` 將檔案處理委派給 `TranslationManager`.

`TranslationManager` 由多個專責檔案類型的 mixin 組成：

- `ProjectMarkdownTranslationMixin` 負責 Markdown 檔案讀取、內容翻譯、路徑改寫、metadata、免責聲明及寫入。
- `ProjectNotebookTranslationMixin` 負責 notebook 檔案讀取、Markdown 儲存格翻譯、路徑改寫、metadata、免責聲明及寫入。
- `ProjectImageTranslationMixin` 負責圖像探索、文字擷取/翻譯、已轉譯圖像寫入及 metadata。

較低層級的內容 API 會略過專案工作流程：

1. `translate_markdown_content` 及 `translate_notebook_content` 只翻譯記憶體中的內容。
2. `translate_image_content` 翻譯單一圖像中的文字，並傳回已轉譯的圖像物件。
3. `rewrite_markdown_paths` 及 `rewrite_notebook_paths` 是明確的後處理輔助工具。它們不會執行翻譯，也不會寫入任何專案檔案。

## 審閱流程

確定性的審閱流程如下：

1. 剖析 CLI 引數或 API 參數。
2. 正規化要求的語言代碼。
3. 根據以下項目建立一個或多個審閱目標 `root_dir`, `root_dirs`或 `groups`.
4. 可選擇使用以下項目限制來源檔案 `--changed-from`.
5. 執行確定性檢查，檢查結構、翻譯是否過時、Markdown 完整性，以及本機連結/和圖像路徑。
6. 以文字或 GitHub Flavored Markdown 輸出。
7. 發現審閱錯誤時以失敗狀態結束。

審閱流程不需要 API 金鑰，可用於本機檢查或選擇性啟用的使用者 CI。此儲存庫不會在每個 pull request 上 `co-op-review` 自動執行。

## 更新已固定的相依項目

在 `pyproject.toml`中的相依項目變更後，執行 `poetry lock` 並使用以下項目重新產生兩個匯出檔案 `poetry-plugin-export`。保留 SHA-256 雜湊值。

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

如匯出工具省略額外名稱，請保留 `az-ai-healthcheck[vision]` 及 `pyjwt[crypto]` 於 `requirements.txt` 。執行 `python -m pytest tests/test_dependency_manifests.py` 以檢查版本、雜湊值及額外項目是否與鎖定檔相符。

建置、文件及 Poetry 引導環境各自使用獨立的 `requirements-*.in` 檔案。若要更新其中一個環境，請執行相應 `.txt` 標題中的指令，並加上 `--upgrade`。模糊測試工作會使用位於 `requirements-fuzz.txt`.

## 的 Python 3.12 Linux x86-64 wheel。

文件網站

```text
mkdocs.yml
requirements-docs.txt
docs/
```

文件網站的設定由以下檔案負責： `docs/` 目錄是文件的正式來源。除非專案刻意新增另一個已發布的文件區域，否則不要在此目錄以外新增面向終端使用者的指南。

在本機建置：

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

在本機預覽：

```bash
python -m mkdocs serve
```

產生的網站會寫入 `site/`，此目錄已在 git 中忽略。

## GitHub Pages 工作流程

`.github/workflows/docs.yml` 會在 pull request 上建置網站，並在推送至 `main`.

時部署網站。

```bash
pip install --require-hashes -r requirements-docs.txt
```

文件工作流程只會安裝文件工具鏈。 `mkdocs.yml` 會指向 `mkdocstrings` 中的 `src/` ，讓系統無需安裝完整的執行階段相依項目，就能從來源樹狀目錄產生公開 API 頁面。若日後 API 文件需要在建置期間匯入選用的執行階段供應商，請一併更新 `.github/workflows/docs.yml` 及本指南。

## 文件品質標準

合併文件變更前，請執行：

```bash
python -m mkdocs build --strict
git diff --check
```

使用嚴格建置，及早發現失效連結、無效導覽項目及 API 呈現問題。
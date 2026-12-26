# 為 Co-op Translator 作出貢獻

## 你的首次貢獻：無需編寫程式碼

你懂一種語言，並留意到翻譯有問題？你無需安裝 Python、設定 API 或撰寫提示詞，也可以提供協助。

提交一份 [翻譯意見回報](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml) 並分享以下資料：

1. 你正在審閱哪種語言？
2. 你在哪裏發現問題？請附上文件連結和章節。
3. 原文和目前的譯文分別是甚麼？
4. 你會如何修改，原因是甚麼？如果不確定，請描述令人困惑之處。

你也可以審閱其他人的建議：說明建議是否保留原意、提供背景資料，並指出地區用語或術語上的差異。簡單舉例即可開始。請使用公開摘錄，切勿加入憑證或私人文件。

如要修正特定課程的措辭，請使用該課程的貢獻流程。如要回報反覆出現的翻譯問題、結構損壞或可重用的語言規則，請在此處回報，並連結任何相關的課程問題，而非複製整段討論。如果不確定，請直說；維護人員可以協助判斷範圍。

請參閱 [貢獻語言改進](docs/language-contributions.md) 了解日文社群的回報和現有語言規則範例。即使你沒有提交程式碼變更，回報和審閱範例仍是很有價值的貢獻。維護人員在說明由此產生的修正時，應向回報者和審閱者致謝。

## 拉取要求協議

本專案歡迎各種貢獻和建議。大部分貢獻都要求你同意一份
貢獻者授權協議 (CLA) 聲明你有權利，而且確實會授予我們
使用你所提交貢獻的權利。詳情請瀏覽 https://cla.opensource.microsoft.com.

提交拉取要求時，CLA 機械人會自動判斷你是否需要提供
CLA，並為 PR 加上相應標記 (例如，狀態檢查、留言)。只需按照
機械人提供的指示操作即可。對於所有採用我們 CLA 的儲存庫，你只需完成一次。

## 設定開發環境

我們建議使用 Poetry 管理相依項目，以設定本專案的開發環境。我們使用 `pyproject.toml` 管理專案相依項目，因此安裝相依項目時應使用 Poetry。

### 建立虛擬環境

#### 使用 pip

```bash
python -m venv .venv
```

#### 使用 Poetry

安裝相依項目時，Poetry 會建立並管理專案的虛擬環境：

```bash
poetry install
```

### 啟用虛擬環境

#### 適用於 pip 和 Poetry

- Windows：

    ```bash
    .venv\Scripts\activate.bat
    ```

- Mac/Linux：

    ```bash
    source .venv/bin/activate
    ```

#### 使用 Poetry

```bash
poetry shell
```

### 安裝套件及所需套件

#### 使用 Poetry (來自 pyproject.toml)

```bash
poetry install
```

### 手動測試

提交 PR 前，務必使用實際文件測試翻譯功能：

1. 在根目錄建立測試目錄：
    ```bash
    mkdir test_docs
    ```

2. 將一些你想翻譯的 Markdown 文件和圖片複製到測試目錄。例如：
    ```bash
    cp /path/to/your/docs/*.md test_docs/
    cp /path/to/your/images/*.png test_docs/
    ```

3. 在本機安裝套件：
    ```bash
    pip install -e .
    ```

4. 使用 Co-op Translator 翻譯你的測試文件：
    ```bash
    python -m co_op_translator --language-codes ko --root-dir test_docs
    ```

5. 檢查以下位置的譯文檔案 `test_docs/translations` 和 `test_docs/translated_images` 以確認：
   - 翻譯品質
   - 中繼資料註解正確無誤
   - 保留原有的 Markdown 結構
   - 連結和圖片運作正常

這項手動測試有助確保你的變更在實際情況下運作良好。

### 環境變數

1. 在根目錄建立一個 `.env` 檔案，複製提供的 `.env.template` 檔案即可。
1. 按照指引填寫環境變數。

> [!TIP]
>
> ### 其他開發環境選項
>
> 除了在本機執行專案外，你也可以使用 GitHub Codespaces 或 VS Code Dev Containers，設定其他開發環境。
>
> #### GitHub Codespaces
>
> 你可以透過 GitHub Codespaces 在虛擬環境中執行這些範例，無需額外設定或配置。
>
> 按鈕會在瀏覽器中開啟網頁版 VS Code：
>
> 1. 開啟範本 (這可能需要幾分鐘):
>
>     [![在 GitHub Codespaces 中開啟](https://github.com/codespaces/badge.svg)](https://codespaces.new/azure/co-op-translator)
>
> #### 使用 VS Code Dev Containers 在本機執行
>
> ⚠️ 只有在 Docker Desktop 配置至少 16 GB RAM 時，才能使用此選項。如果 RAM 少於 16 GB，可以嘗試 [GitHub Codespaces 選項](#github-codespaces) 或 [在本機設定](#development-environment-setup).
>
> 另一個相關選項是 VS Code Dev Containers，它會使用以下項目在本機 VS Code 中開啟專案： [Dev Containers 擴充功能](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers):
>
> 1. 啟動 Docker Desktop (如尚未安裝，請先安裝)
> 2. 開啟專案：
>
>    [![在 Dev Containers 中開啟](https://img.shields.io/static/v1?style=for-the-badge&label=Dev%20Containers&message=Open&color=blue&logo=visualstudiocode)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/azure/co-op-translator)


### 程式碼風格

我們使用 [Black](https://github.com/psf/black) 作為 Python 程式碼格式化工具，確保整個專案的程式碼風格一致。Black 是一款要求嚴格的程式碼格式化工具，會自動重新格式化 Python 程式碼，使其符合 Black 程式碼風格。

對於例如 `__init__.py`這類套件重新匯出模組，請使用明確的匯入和明確的 `__all__` 清單，而非萬用字元匯入。

#### 設定

Black 的設定指定於我們的 `pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
```

#### 安裝 Black

你可以使用 Poetry (（建議）) 或 pip 安裝 Black：

##### 使用 Poetry

設定開發環境時會自動安裝 Black：
```bash
poetry install
```

##### 使用 pip

如果你使用 pip，可以直接安裝 Black：
```bash
pip install black
```

#### 使用 Black

##### 使用 Poetry

1. 格式化專案中的所有 Python 檔案：
    ```bash
    poetry run black .
    ```

2. 格式化指定的檔案或目錄：
    ```bash
    poetry run black path/to/file_or_directory
    ```

##### 使用 pip

1. 格式化專案中的所有 Python 檔案：
    ```bash
    black .
    ```

2. 格式化指定的檔案或目錄：
    ```bash
    black path/to/file_or_directory
    ```

> [!TIP]
> 建議設定編輯器，讓它在儲存時使用 Black 自動格式化程式碼。大部分新式編輯器都可透過擴充功能或外掛程式支援此功能。

## 執行 Co-op Translator

如要在你的環境中使用 Poetry 執行 Co-op Translator，請按照以下步驟操作：

1. 前往你想進行翻譯測試的目錄，或建立臨時資料夾作測試用途。

2. 執行以下指令。將 `-l ko` 替換為你想翻譯成的語言代碼。 `-d` 旗標表示除錯模式。

    ```bash
    poetry run co-op-translator translate -l ko -d
    ```

> [!NOTE]
> 確保已啟用 Poetry 環境 (poetry shell) 然後再執行指令。

## 貢獻新語言

我們歡迎支援新語言的貢獻。開啟 PR 前，請完成以下步驟，以確保審閱過程順利。

1. 將語言加入字型對應表
   - 編輯 `src/co_op_translator/fonts/font_language_mappings.yml`
   - 加入一個項目，包含：
     - `code`：類似 ISO 的語言代碼 (例如， `vi`)
     - `name`：方便使用者辨識的顯示名稱
     - `font`：隨 `src/co_op_translator/fonts/` 提供且支援該文字系統的字型
     - `rtl`: `true` 若文字方向為由右至左則使用此字型，否則 `false`

2. 加入所需的字型檔案 (如有需要)
   - 如需新字型，請確認其授權條款適用於開源發佈
   - 將字型檔案加入 `src/co_op_translator/fonts/`

3. 本機驗證
   - 使用小型範例執行翻譯 (按需要測試 Markdown、圖片和筆記本)
   - 確認輸出內容能正確顯示，包括字型，以及適用時的 RTL 版面配置

4. 更新文件
   - 確保語言已列於 `docs/supported-languages.md`
   - 無需修改 `docs/readme-languages-template.md` ；此檔案會根據支援語言清單產生

5. 開啟 PR
   - 說明新增的語言和任何字型/授權考量
   - 如有可能，請附上輸出內容的畫面截圖

YAML 項目範例：

```yaml
new_lang(code):
  name: "New Language"
  font: "NotoSans-Medium.ttf"
  rtl: false
```

### 測試新語言

你可以執行以下指令來測試新語言：

```bash
# Create and activate a virtual environment
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
# Install the development package
pip install -e .
# Run the translation
translate -l "new_lang"
```

## 維護人員

### 提交訊息和合併策略

為確保專案的提交紀錄一致清晰，我們會採用指定的提交訊息格式 <strong>作為最終提交訊息</strong> 在使用 **Squash and Merge** 策略時。

合併 (PR) 後，個別提交會合併壓縮成單一提交。最終提交訊息應遵循以下格式，以保持紀錄整潔一致。

#### 提交訊息格式 (適用於 squash and merge)

我們採用以下提交訊息格式：

```bash
<type>: <description> (#<PR number>)
```

- <strong>類型</strong>: 指定提交的類別。我們使用以下類型：
  - `Docs`：文件更新。
  - `Build`：與建置系統或相依項目相關的變更，包括更新設定檔、CI 工作流程或 Dockerfile。
  - `Core`：專案核心功能或特性的修改，尤其是涉及 `src/co_op_translator/core` 目錄內檔案的修改。

- <strong>描述</strong>: 簡潔概述變更內容。
- **PR 編號**: 與該提交相關的拉取要求編號。

<strong>範例</strong>:

- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

> [!NOTE]
> 目前， **`Docs`**, **`Core`**, 和 **`Build`** 前綴會根據套用於修改後原始碼的標籤，自動加入 PR 標題。只要套用了正確的標籤，通常無需手動更新 PR 標題。你只需確認一切正確，且前綴已正確產生即可。

#### 合併策略

我們使用 **Squash and Merge** 作為拉取要求的預設策略。即使個別提交不符合格式，此策略仍可確保提交訊息符合我們的格式。

<strong>原因</strong>:

- 保持整潔、線性的專案紀錄。
- 統一提交訊息格式。
- 減少瑣碎提交造成的雜訊 (例如「修正錯字」).

合併時，請確保最終提交訊息遵循上述提交訊息格式。

**Squash and Merge 範例**
如果 PR 包含以下提交：

- `fix typo`
- `update README`
- `adjust formatting`

應將它們合併壓縮為：
`Docs: Improve documentation clarity and formatting (#65)`

### 發佈流程

本節說明維護人員發佈 Co-op Translator 新版本的最簡單方法。

#### 1. 更新 `pyproject.toml`

1. 中的版本號 (決定下一個版本號（我們遵循語義化版本控制）： `MAJOR.MINOR.PATCH`).
2. 編輯 `pyproject.toml` 並更新 `version` 底下的欄位 `[tool.poetry]`.
3. 開啟一個專用拉取要求，當中只修改版本 (以及任何自動更新的鎖定檔/中繼資料檔案（如有）).
4. 審閱後，使用 **Squash and Merge** 並確保最終提交訊息遵循上述格式。

#### 2. 建立 GitHub Release

在此儲存庫首次透過可信任發佈進行發佈前，請為專案設定 PyPI Trusted Publishing，讓 GitHub Actions 工作流程可透過 GitHub OIDC 身分識別進行 PyPI 上載。這會取代發佈工作流程中與儲存庫綁定的 API 權杖。

1. 前往 GitHub 儲存庫頁面並開啟 **Releases** → <strong>起草新版本</strong>.
2. 建立新標籤 (例如， `v0.13.0`) 來自 `main` 分支。
3. 將版本標題設定為相同版本 (例如， `v0.13.0`).
4. 按一下 **Generate release notes** 以自動填入變更紀錄。
5. 你也可以選擇編輯文字 (例如，突顯新支援的語言或重要變更).
6. 發佈此版本。
7. 確認 PyPI 發佈工作流程成功，且新套件已出現在專案頁面。
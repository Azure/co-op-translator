# 為 Co-op Translator 作出貢獻

## 你的首次貢獻：無需編寫程式碼

懂得一種語言，並發現了翻譯問題？你無需安裝 Python、設定 API 或編寫提示詞，也可以提供協助。

開啟一份 [翻譯意見報告](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml) 並分享以下資訊：

1. 你正在檢視哪種語言？
2. 你在哪裏發現問題？請附上文件連結及章節。
3. 原文和目前的譯文分別是甚麼？
4. 你會如何修改，原因是甚麼？如果不確定，請描述令你感到困惑的地方。

你也可以檢視他人的建議：說明建議是否保留了原意、提供相關背景，並指出地區用語或術語上的差異。只需一個小例子便可開始。請使用公開摘錄，並且不要包含憑證或私人文件。

如果是課程專屬的措辭修正，請使用該課程的貢獻流程。如果是反覆出現的翻譯問題、結構錯誤或可重用的語言規則，請在此處報告，並連結任何相關的課程問題，而不要複製整段討論。如果不確定，請如實說明；維護人員可協助判斷範圍。

請參閱 [改善語言的貢獻方式](docs/language-contributions.md) 了解一份日文社群報告和現有的語言規則範例。即使你沒有提交程式碼修改，報告和檢視範例也是很有價值的貢獻。維護人員在說明因此作出的修正時，應感謝報告者和檢視者。

## 拉取要求協議

本專案歡迎各種貢獻和建議。大部分貢獻都需要你同意一份
貢獻者授權協議 (CLA) 聲明你有權利，並且確實授予我們
使用你所作貢獻的權利。詳情請瀏覽 https://cla.opensource.microsoft.com.

提交拉取要求時，CLA 機械人會自動判斷你是否需要提供
CLA，並為 PR 加上適當標記 (例如，狀態檢查、留言)。只需按照
機械人提供的指示操作即可。使用我們 CLA 的所有儲存庫只需完成一次。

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

### 啟動虛擬環境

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

#### 使用 Poetry (從 pyproject.toml)

```bash
poetry install
```

### 手動測試

提交 PR 前，務必使用實際文件測試翻譯功能：

1. 在根目錄中建立測試目錄：
    ```bash
    mkdir test_docs
    ```

2. 將你想翻譯的 Markdown 文件和圖片複製到測試目錄。例如：
    ```bash
    cp /path/to/your/docs/*.md test_docs/
    cp /path/to/your/images/*.png test_docs/
    ```

3. 在本機安裝套件：
    ```bash
    pip install -e .
    ```

4. 在測試文件上執行 Co-op Translator：
    ```bash
    python -m co_op_translator --language-codes ko --root-dir test_docs
    ```

5. 檢查以下位置中的翻譯檔案 `test_docs/translations` 和 `test_docs/translated_images` 以確認：
   - 翻譯品質
   - 中繼資料註解正確無誤
   - 原有的 Markdown 結構獲得保留
   - 連結和圖片運作正常

這種手動測試有助確保你的修改在實際情境中運作良好。

### 環境變數

1. 在根目錄中建立一個 `.env` 檔案，並複製提供的 `.env.template` 檔案。
1. 按照指示填寫環境變數。

> [!TIP]
>
> ### 其他開發環境選項
>
> 除了在本機執行專案外，你也可以使用 GitHub Codespaces 或 VS Code Dev Containers，設定另一種開發環境。
>
> #### GitHub Codespaces
>
> 你可以透過 GitHub Codespaces 虛擬執行這些範例，無需進行額外設定或安裝。
>
> 按鈕會在瀏覽器中開啟網頁版 VS Code：
>
> 1. 開啟範本 (這可能需要幾分鐘):
>
>     [![在 GitHub Codespaces 中開啟](https://github.com/codespaces/badge.svg)](https://codespaces.new/azure/co-op-translator)
>
> #### 使用 VS Code Dev Containers 在本機執行
>
> ⚠️ 只有在 Docker Desktop 配置至少 16 GB RAM 時，才能使用此選項。如果你的 RAM 少於 16 GB，可以嘗試 [GitHub Codespaces 選項](#github-codespaces) 或 [在本機設定](#development-environment-setup).
>
> 另一個相關選項是 VS Code Dev Containers，它會使用以下項目，在你的本機 VS Code 中開啟專案： [Dev Containers 擴充功能](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers):
>
> 1. 啟動 Docker Desktop (如果尚未安裝，請先安裝)
> 2. 開啟專案：
>
>    [![在 Dev Containers 中開啟](https://img.shields.io/static/v1?style=for-the-badge&label=Dev%20Containers&message=Open&color=blue&logo=visualstudiocode)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/azure/co-op-translator)


### 程式碼風格

我們使用 [Black](https://github.com/psf/black) 作為 Python 程式碼格式化工具，確保整個專案的程式碼風格一致。Black 是一款要求嚴格的程式碼格式化工具，會自動重新格式化 Python 程式碼，使其符合 Black 程式碼風格。

對於套件重新匯出模組，例如 `__init__.py`，請使用明確的匯入方式及明確的 `__all__` 清單，而不要使用萬用字元匯入。

#### 設定

Black 的設定在我們的 `pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
```

#### 安裝 Black

你可以使用 Poetry (建議) 或 pip 安裝 Black：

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

2. 格式化特定檔案或目錄：
    ```bash
    poetry run black path/to/file_or_directory
    ```

##### 使用 pip

1. 格式化專案中的所有 Python 檔案：
    ```bash
    black .
    ```

2. 格式化特定檔案或目錄：
    ```bash
    black path/to/file_or_directory
    ```

> [!TIP]
> 建議設定編輯器，讓它在儲存時自動使用 Black 格式化程式碼。大部分現代編輯器都可透過擴充功能或外掛支援此功能。

## 執行 Co-op Translator

若要在你的環境中使用 Poetry 執行 Co-op Translator，請按照以下步驟操作：

1. 前往你要進行翻譯測試的目錄，或建立一個臨時資料夾作測試用途。

2. 執行以下指令。將 `-l ko` 替換為你想翻譯成的語言代碼。 `-d` 旗標表示除錯模式。

    ```bash
    poetry run co-op-translator translate -l ko -d
    ```

> [!NOTE]
> 確保已啟動 Poetry 環境 (poetry shell) 然後再執行指令。

## 貢獻新語言

我們歡迎支援新語言的貢獻。開啟 PR 前，請完成以下步驟，確保檢視過程順利。

1. 將語言加入字型對應設定
   - 編輯 `src/co_op_translator/fonts/font_language_mappings.yml`
   - 加入以下項目：
     - `code`：類似 ISO 的語言代碼 (例如， `vi`)
     - `name`：方便使用者識別的顯示名稱
     - `font`：隨附於 `src/co_op_translator/fonts/` 並支援該文字系統的字型
     - `rtl`: `true` 若為由右至左書寫，否則使用 `false`

2. 加入所需的字型檔案 (如有需要)
   - 如需新字型，請確認其授權條款允許開源散佈
   - 將字型檔案加入 `src/co_op_translator/fonts/`

3. 本機驗證
   - 使用小型範例執行翻譯 (視情況選用 Markdown、圖片和筆記本)
   - 確認輸出內容顯示正確，包括字型及任何適用的 RTL 版面配置

4. 更新文件
   - 確保語言已列於 `docs/supported-languages.md`
   - 無需修改 `docs/readme-languages-template.md` ；它會根據支援語言清單產生

5. 開啟 PR
   - 說明新增的語言及任何字型/授權考量
   - 如有可能，請附上輸出顯示效果的螢幕截圖

YAML 項目範例：

```yaml
new_lang(code):
  name: "New Language"
  font: "NotoSans-Medium.ttf"
  rtl: false
```

### 測試新語言

你可以執行以下指令測試新語言：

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

為確保本專案的提交記錄一致且清晰，我們採用特定的提交訊息格式 <strong>作為最終提交訊息</strong> 使用 **Squash and Merge** 策略時。

當拉取要求 (PR) 合併後，個別提交會合併為一個提交。最終提交訊息應遵循以下格式，以保持記錄整潔一致。

#### 提交訊息格式 (適用於 squash and merge)

我們採用以下提交訊息格式：

```bash
<type>: <description> (#<PR number>)
```

- <strong>類型</strong>: 指定提交的類別。我們使用以下類型：
  - `Docs`：用於文件更新。
  - `Build`：用於與建置系統或相依項目相關的修改，包括設定檔、CI 工作流程或 Dockerfile 的更新。
  - `Core`：用於修改專案的核心功能或特性，尤其是涉及以下目錄中的檔案： `src/co_op_translator/core` 目錄。

- <strong>描述</strong>: 對修改內容作簡潔摘要。
- **PR 編號**: 與該提交相關的拉取要求編號。

<strong>範例</strong>:

- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

> [!NOTE]
> 目前， **`Docs`**, **`Core`**, 和 **`Build`** 前綴會根據套用到已修改原始碼的標籤，自動加入 PR 標題。只要套用了正確的標籤，通常無需手動更新 PR 標題。你只需確認所有內容正確，且已適當產生前綴。

#### 合併策略

我們採用 **Squash and Merge** 作為拉取要求的預設策略。即使個別提交不符合格式，此策略仍可確保提交訊息符合我們的格式。

<strong>原因</strong>:

- 保持專案記錄整潔、線性。
- 確保提交訊息一致。
- 減少瑣碎提交造成的雜訊 (例如「修正錯字」).

合併時，請確保最終提交訊息遵循上述提交訊息格式。

**Squash and Merge 範例**
如果 PR 包含以下提交：

- `fix typo`
- `update README`
- `adjust formatting`

應將它們合併為：
`Docs: Improve documentation clarity and formatting (#65)`

### 發布流程

本節介紹維護人員發布 Co-op Translator 新版本的最簡單方法。

#### 1. 更新 `pyproject.toml`

1. 決定下一個版本號 (我們遵循語意化版本控制： `MAJOR.MINOR.PATCH`).
2. 編輯 `pyproject.toml` 並更新 `version` 下的欄位 `[tool.poetry]`.
3. 開啟一個專用的拉取要求，只修改版本 (及任何自動更新的鎖定檔案/中繼資料檔案（如有）).
4. 審核後，使用 **Squash and Merge** 並確保最終提交訊息遵循上述格式。

#### 2. 建立 GitHub Release

在此儲存庫首次進行受信任發布前，請為專案設定 PyPI Trusted Publishing，讓 GitHub Actions 工作流程可以將 GitHub OIDC 身分交換為 PyPI 上載授權。這可取代發布工作流程中限定於儲存庫的 API 權杖。

1. 前往 GitHub 儲存庫頁面並開啟 **Releases** → <strong>起草新版本</strong>.
2. 建立新標籤 (例如， `v0.13.0`) 來自 `main` 分支。
3. 將版本標題設為相同的版本 (例如， `v0.13.0`).
4. 按一下 **Generate release notes** 以自動填寫變更記錄。
5. 你也可以編輯文字 (例如，重點介紹新支援的語言或重要修改).
6. 發布版本。
7. 確認 PyPI 發布工作流程成功，且新套件已顯示在專案頁面上。
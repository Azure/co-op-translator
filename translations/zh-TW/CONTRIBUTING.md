# 為 Co-op Translator 做出貢獻

## 你的第一次貢獻：不需要編寫程式碼

懂一種語言，也注意到翻譯問題了嗎？你可以提供協助，不必安裝 Python、設定 API 或撰寫提示詞。

開啟 [翻譯意見回報](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml) 並分享以下資訊：

1. 你正在檢查哪種語言？
2. 你在哪裡發現問題？請附上文件連結和章節。
3. 原文和目前的譯文內容為何？
4. 你會如何修改，原因是什麼？如果不確定，請描述讓你感到困惑的地方。

你也可以檢視其他人的建議：說明該建議是否保留原意、提供相關背景，並指出地區用語或術語上的差異。從一個小例子開始就足夠。請使用公開摘錄，且勿加入憑證或私人文件。

若要修正特定課程的用詞，請使用該課程的貢獻流程。若是反覆出現的翻譯行為、結構損壞或可重複使用的語言規則，請在此回報，並連結任何相關的課程問題，而不要複製整段討論。如果不確定，請直接說明；維護者可以協助判斷範圍。

請參閱 [貢獻語言改進](docs/language-contributions.md) 以瞭解日文社群回報及現有的語言規則範例。即使沒有提交程式碼變更，回報和檢視範例仍是很有價值的貢獻。維護者在說明後續修正時，應感謝回報者和檢視者。

## 提取要求協議

本專案歡迎各種貢獻和建議。大多數貢獻都需要你同意
貢獻者授權協議 (CLA) 聲明你有權利且確實授予我們
使用你的貢獻的權利。詳情請參閱 https://cla.opensource.microsoft.com.

提交提取要求時，CLA 機器人會自動判斷你是否需要提供
CLA，並為 PR 加上適當標記 (例如，狀態檢查、留言)。只要依照
機器人提供的指示操作即可。對於所有採用我們 CLA 的儲存庫，你只需要完成一次。

## 設定開發環境

若要為此專案設定開發環境，我們建議使用 Poetry 管理相依性。我們使用 `pyproject.toml` 來管理專案相依性，因此安裝相依性時應使用 Poetry。

### 建立虛擬環境

#### 使用 pip

```bash
python -m venv .venv
```

#### 使用 Poetry

安裝相依性時，Poetry 會建立並管理專案的虛擬環境：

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

### 安裝套件和必要套件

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

2. 將想要翻譯的一些 Markdown 文件和圖片複製到測試目錄。例如：
    ```bash
    cp /path/to/your/docs/*.md test_docs/
    cp /path/to/your/images/*.png test_docs/
    ```

3. 在本機安裝套件：
    ```bash
    pip install -e .
    ```

4. 使用 Co-op Translator 翻譯測試文件：
    ```bash
    python -m co_op_translator --language-codes ko --root-dir test_docs
    ```

5. 檢查 `test_docs/translations` 和 `test_docs/translated_images` 中的翻譯檔案，以確認：
   - 翻譯品質
   - 中繼資料註解正確無誤
   - 原始 Markdown 結構完整保留
   - 連結和圖片皆正常運作

這項手動測試有助於確保你的變更在實際情境中運作良好。

### 環境變數

1. 在根目錄建立 `.env` 檔案，並複製提供的 `.env.template` 檔案。
1. 依照指引填入環境變數。

> [!TIP]
>
> ### 其他開發環境選項
>
> 除了在本機執行專案，你也可以使用 GitHub Codespaces 或 VS Code Dev Containers，設定替代的開發環境。
>
> #### GitHub Codespaces
>
> 你可以使用 GitHub Codespaces 在虛擬環境中執行此範例，無需其他設定或安裝。
>
> 按鈕會在瀏覽器中開啟網頁版 VS Code 執行個體：
>
> 1. 開啟範本 (這可能需要幾分鐘):
>
>     [![在 GitHub Codespaces 中開啟](https://github.com/codespaces/badge.svg)](https://codespaces.new/azure/co-op-translator)
>
> #### 使用 VS Code Dev Containers 在本機執行
>
> ⚠️ 只有在 Docker Desktop 配置至少 16 GB RAM 時才能使用此選項。如果 RAM 少於 16 GB，可以試試 [GitHub Codespaces 選項](#github-codespaces) 或 [在本機設定](#development-environment-setup).
>
> 另一個相關選項是 VS Code Dev Containers，它會使用 [Dev Containers 擴充功能](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers):
>
> 1. 啟動 Docker Desktop (如果尚未安裝，請先安裝)
> 2. 開啟專案：
>
>    [![在 Dev Containers 中開啟](https://img.shields.io/static/v1?style=for-the-badge&label=Dev%20Containers&message=Open&color=blue&logo=visualstudiocode)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/azure/co-op-translator)


### 程式碼風格

我們使用 [Black](https://github.com/psf/black) 作為 Python 程式碼格式化工具，以維持整個專案程式碼風格的一致性。Black 是一款不妥協的程式碼格式化工具，會自動重新格式化 Python 程式碼，使其符合 Black 程式碼風格。

對於像是 `__init__.py`這類套件重新匯出模組，請使用明確的匯入，以及明確的 `__all__` 清單，而不要使用萬用字元匯入。

#### 設定

Black 的設定指定於我們的 `pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
```

#### 安裝 Black

你可以透過 Poetry (建議) 或 pip 安裝 Black：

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
> 我們建議設定編輯器，在儲存時自動使用 Black 格式化程式碼。大多數現代編輯器都可透過擴充功能或外掛程式支援此功能。

## 執行 Co-op Translator

若要在你的環境中使用 Poetry 執行 Co-op Translator，請依照下列步驟操作：

1. 前往你要進行翻譯測試的目錄，或建立暫存資料夾進行測試。

2. 執行下列命令。將 `-l ko` 替換為你想翻譯成的語言代碼。 `-d` 旗標表示偵錯模式。

    ```bash
    poetry run co-op-translator translate -l ko -d
    ```

> [!NOTE]
> 確認已啟用 Poetry 環境 (poetry shell) 再執行命令。

## 貢獻新語言

我們歡迎新增語言支援的貢獻。開啟 PR 前，請先完成以下步驟，確保審查流程順利。

1. 將語言加入字型對應表
   - 編輯 `src/co_op_translator/fonts/font_language_mappings.yml`
   - 新增一個項目，包含：
     - `code`: 類似 ISO 的語言代碼 (例如， `vi`)
     - `name`: 易於理解的顯示名稱
     - `font`: 隨附於 `src/co_op_translator/fonts/` 且支援該文字系統的字型
     - `rtl`: `true` 如果是由右至左書寫的語言，請使用；否則請使用 `false`

2. 加入必要的字型檔案 (如有需要)
   - 如果需要新字型，請確認其授權條款符合開放原始碼散布規定
   - 將字型檔案加入 `src/co_op_translator/fonts/`

3. 本機驗證
   - 使用少量範例執行翻譯 (視情況測試 Markdown、圖片和筆記本)
   - 確認輸出內容正確呈現，包括字型，以及適用時的 RTL 版面配置

4. 更新文件
   - 確認語言已列於 `docs/supported-languages.md`
   - 無須變更 `docs/readme-languages-template.md` ；它會根據支援語言清單產生

5. 開啟 PR
   - 說明新增的語言和任何字型/授權考量
   - 如有可能，請附上呈現結果的螢幕截圖

YAML 項目範例：

```yaml
new_lang(code):
  name: "New Language"
  font: "NotoSans-Medium.ttf"
  rtl: false
```

### 測試新語言

你可以執行下列命令來測試新語言：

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

## 維護者

### 提交訊息和合併策略

為確保專案提交記錄的一致性和清晰度，我們採用特定的提交訊息格式 <strong>作為最終提交訊息</strong> 採用 **Squash and Merge** 策略時。

當提取要求 (PR) 合併時，各個提交會壓縮成一個提交。最終提交訊息應遵循以下格式，以維持整潔且一致的記錄。

#### 提交訊息格式 (適用於 squash and merge)

我們使用以下格式撰寫提交訊息：

```bash
<type>: <description> (#<PR number>)
```

- <strong>類型</strong>: 指定提交的類別。我們使用以下類型：
  - `Docs`: 文件更新。
  - `Build`: 與建置系統或相依性相關的變更，包括更新設定檔、CI 工作流程或 Dockerfile。
  - `Core`: 專案核心功能或特性的修改，尤其是涉及 `src/co_op_translator/core` 目錄中的檔案。

- <strong>描述</strong>: 簡潔概述變更內容。
- **PR 編號**: 與該提交相關的提取要求編號。

<strong>範例</strong>:

- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

> [!NOTE]
> 目前， **`Docs`**, **`Core`**, 和 **`Build`** 前綴會根據套用至修改來源程式碼的標籤，自動加到 PR 標題中。只要套用正確的標籤，通常就不需要手動更新 PR 標題。你只需要確認所有內容正確，且前綴已適當產生。

#### 合併策略

我們採用 **Squash and Merge** 作為提取要求的預設策略。即使個別提交不符合我們的格式，此策略仍可確保提交訊息符合格式。

<strong>原因</strong>:

- 保持整潔、線性的專案記錄。
- 讓提交訊息保持一致。
- 減少瑣碎提交造成的雜訊 (例如，「修正錯字」).

合併時，請確認最終提交訊息遵循上述提交訊息格式。

**Squash and Merge 範例**
如果 PR 包含以下提交：

- `fix typo`
- `update README`
- `adjust formatting`

應將它們壓縮為：
`Docs: Improve documentation clarity and formatting (#65)`

### 發布流程

本節說明維護者發布 Co-op Translator 新版本的最簡單方式。

#### 1. 更新 `pyproject.toml`

1. 決定下一個版本號 (我們遵循語意化版本規範： `MAJOR.MINOR.PATCH`).
2. 編輯 `pyproject.toml` 並更新 `version` 底下的欄位 `[tool.poetry]`.
3. 開啟一個專用提取要求，只變更版本 (以及任何自動更新的鎖定/中繼資料檔案（如有）).
4. 審查後，使用 **Squash and Merge** 並確認最終提交訊息遵循上述格式。

#### 2. 建立 GitHub Release

在此儲存庫首次進行受信任發布前，請先為專案設定 PyPI Trusted Publishing，讓 GitHub Actions 工作流程能以 GitHub OIDC 身分向 PyPI 上傳套件。這可取代發布工作流程中限定於儲存庫的 API 權杖。

1. 前往 GitHub 儲存庫頁面並開啟 **Releases** → **Draft a new release**.
2. 建立新標籤 (例如， `v0.13.0`) 從 `main` 分支。
3. 將發布標題設為相同的版本 (例如， `v0.13.0`).
4. 按一下 **Generate release notes** 以自動填入變更紀錄。
5. 你也可以編輯文字 (例如，強調新支援的語言或重要變更).
6. 發布此版本。
7. 確認 PyPI 發布工作流程成功，且新套件已出現在專案頁面上。
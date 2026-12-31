# GitHub Actions

如果你想讓儲存庫自動翻譯有變更的文件，並以產生的輸出內容開啟提取要求，請使用 GitHub Actions。

請先使用標準 `GITHUB_TOKEN` 設定，包括政策允許使用此方式的組織儲存庫。請參閱 [GitHub App 設定](#github-app-setup) 如果你的組織要求使用 App 身分，或你需要自動觸發下游工作流程，請參閱此處。

**人工編輯:** 這些工作流程會重新翻譯有變更的來源檔案全文，並可能覆蓋翻譯中已編輯的措辭。合併前請檢視每個提取要求。若要在 Markdown 區塊層級保留已接受的編輯，必須自訂整合 [Python API 翻譯狀態提供者](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## 你的第一個 README 翻譯提取要求

先從一個根目錄 `README.md` 和一種目標語言開始。此工作流程只會翻譯 Markdown，因此不需要 Azure AI Vision。

1. 複製 [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([在 GitHub 上檢視範本](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) 到 `.github/workflows/translate-readme.yml` 你要翻譯的儲存庫中，並將它提交至該儲存庫的預設分支。範本會使用位於 `Azure/co-op-translator@main`的根目錄 Action，並從相同來源參照安裝 CLI。請固定使用經審核的提交，以確保執行結果可重現。
2. 開啟 **Actions > Translate README > Run workflow**, 選擇語言，並讓 <strong>只預覽</strong> 維持勾選。請在預覽步驟檢視 token 用量估算。預覽不會呼叫模型提供者、寫入翻譯內容或建立提取要求。
3. 新增一個 [文字提供者](#prerequisites)的密碼，並啟用 **允許 GitHub Actions 建立及核准提取要求** 下的設定 **Settings > Actions > General**. 範本會為其工作要求 `contents: write` 和 `pull-requests: write` ；你不需要更改所有工作流程的預設權限。如果組織政策封鎖這些權限或此設定，請向管理員查詢可獲批准使用的 [GitHub App](#github-app-setup).
4. 取消勾選 <strong>只預覽</strong> 後再次執行工作流程。工作流程會先預覽、翻譯及執行 `co-op-review --readme-only`，只有在翻譯和審核成功後才會建立或更新翻譯提取要求。工作流程摘要會連結至提取要求。
5. 請在提取要求中檢視措辭和檔案變更，準備好後再合併。工作流程不會自動合併。

提取要求只會包含 `translations/<language>/README.md` 及其語言中繼資料檔案。來源 README 維持不變，指向其他文件的連結亦會繼續指向來源文件。提取要求內文會列出已變更的檔案和結構審核結果。如果翻譯或審核失敗，請檢查工作流程摘要和失敗步驟的記錄；系統不會建立提取要求。如果沒有變更，便無需建立新的提取要求。

**組織和 CI 注意事項:** GitHub App 並非組織擁有者必須使用的工具。使用 `GITHUB_TOKEN`時，開啟、更新或重新開啟提取要求的提取要求工作流程，需要由具備寫入權限的使用者選取 <strong>允許工作流程執行</strong>. 推送工作流程不會由此 token 觸發。如要執行無人值守的下游 CI，請參閱 [GitHub App 設定](#github-app-setup) 以及 GitHub 的 [工作流程觸發規則](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## 先決條件

建立工作流程前，請先設定翻譯工作所需的 AI 服務密碼。

文字翻譯需要一個語言模型提供者：

- Azure OpenAI： `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI： `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`，以及可選的 `OPENAI_ORG_ID` 和 `OPENAI_BASE_URL`
- Anthropic： `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`，以及可選的 `ANTHROPIC_BASE_URL`

圖像翻譯預設使用 GPT-6.1 Terra。 [升級未包含](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) 的工作流程前，請先查看遷移步驟。 `CO_OP_TRANSLATOR_VISION_PROVIDER`在翻譯步驟的 `env` 中設定提供者以覆寫預設值。

- `azure_document_intelligence` 使用 `AZURE_AI_SERVICE_API_KEY` 和 `AZURE_AI_SERVICE_ENDPOINT` 以及文字提供者的密碼。
- `azure_openai` (預設) 會使用上述 Azure OpenAI 密碼。若要使用與聊天模型分開的自訂 Terra 部署，請設定 `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` 。
- `azure_computer_vision` 已棄用。Image Analysis 4.0 將於 2028 年 9 月 25 日停用。

如需本機設定的詳細資料，請參閱 [設定](configuration.md) 和 [Azure AI 設定](azure-ai-setup.md) 。

## 標準設定

試用 README 工作流程後，使用此設定將儲存庫的 Markdown 檔案翻譯成多種語言。工作流程會在開啟提取要求前執行 Markdown 審核，並且不需要 Azure AI Vision。

### 步驟 1：新增儲存庫密碼

在目標儲存庫中，開啟 **Settings** > **Secrets and variables** > **Actions**, ，然後新增工作流程將使用的提供者密碼。

![選取 Actions secrets](../../../docs/assets/github-actions/select-setting-action.png)

### 步驟 2：啟用工作流程權限

開啟 **Settings** > **Actions** > **General**.

在 **Workflow permissions**:

1. 下，啟用 **允許 GitHub Actions 建立及核准提取要求**.
2. 儲存設定。

以下工作會明確要求 `contents: write` 和 `pull-requests: write` 。維持儲存庫的預設工作流程權限不變。如果組織政策封鎖建立提取要求，請向管理員查詢可獲批准使用的 [GitHub App](#github-app-setup).

### 步驟 3：新增工作流程

建立 `.github/workflows/co-op-translator.yml`:

```yaml
name: Co-op Translator

on:
  push:
    branches:
      - main

jobs:
  co-op-translator:
    runs-on: ubuntu-latest
    env:
      TARGET_LANGUAGES: "es fr de"

    permissions:
      contents: write
      pull-requests: write

    steps:
      - name: Checkout repository
        uses: actions/checkout@v4
        with:
          fetch-depth: 0

      - name: Set up Python
        uses: actions/setup-python@v7
        with:
          python-version: "3.11"

      - name: Install Co-op Translator
        run: |
          python -m pip install --upgrade pip
          pip install co-op-translator

      - name: Run Co-op Translator
        env:
          PYTHONIOENCODING: utf-8
          AZURE_OPENAI_API_KEY: ${{ secrets.AZURE_OPENAI_API_KEY }}
          AZURE_OPENAI_ENDPOINT: ${{ secrets.AZURE_OPENAI_ENDPOINT }}
          AZURE_OPENAI_MODEL_NAME: ${{ secrets.AZURE_OPENAI_MODEL_NAME }}
          AZURE_OPENAI_CHAT_DEPLOYMENT_NAME: ${{ secrets.AZURE_OPENAI_CHAT_DEPLOYMENT_NAME }}
          AZURE_OPENAI_API_VERSION: ${{ secrets.AZURE_OPENAI_API_VERSION }}
          OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
          OPENAI_ORG_ID: ${{ secrets.OPENAI_ORG_ID }}
          OPENAI_CHAT_MODEL_ID: ${{ secrets.OPENAI_CHAT_MODEL_ID }}
          OPENAI_BASE_URL: ${{ secrets.OPENAI_BASE_URL }}
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
          ANTHROPIC_MODEL: ${{ secrets.ANTHROPIC_MODEL }}
          ANTHROPIC_BASE_URL: ${{ secrets.ANTHROPIC_BASE_URL }}
        run: |
          translate -l "$TARGET_LANGUAGES" -md -y

      - name: Review Markdown translations
        run: |
          python - <<'PY'
          import os
          from co_op_translator.api import run_review

          run_review(
              language_codes=os.environ["TARGET_LANGUAGES"].split(),
              markdown=True,
              notebook=False,
              output_format="github",
          )
          PY

      - name: Create Pull Request with translations
        uses: peter-evans/create-pull-request@v5
        with:
          token: ${{ secrets.GITHUB_TOKEN }}
          commit-message: "Update translations via Co-op Translator"
          title: "Update translations via Co-op Translator"
          body: |
            This PR updates translations for recent changes to the main branch.
            Markdown structure, freshness, and local links were reviewed.
            Review translation wording before merging.

            Generated by Co-op Translator.
          branch: update-translations
          base: main
          labels: translation, automated-pr
          delete-branch: true
          add-paths: |
            translations/
```

將 `TARGET_LANGUAGES` 改成專案所需的語言。審核會使用 Python API 只檢查 Markdown，與翻譯步驟一致。翻譯或審核出錯時，工作會在建立提取要求前停止。工作流程不會自動合併提取要求。對於大型儲存庫，請新增 `paths:` 篩選條件至 `on.push` ，令工作流程只會在文件有變更時執行。

### 可選：筆記本和圖像

如需翻譯筆記本，請在翻譯命令中加入 `-nb` ，並在審核步驟中設定 `notebook=True` 。如需翻譯圖像文字，請在翻譯步驟中傳入 [提供者選取器和所需密碼](#prerequisites) 的 `env`，在命令中加入 `-img` ，並在提取要求步驟的 `translated_images/` 中加入 `add-paths`。請以視覺方式檢查已翻譯的圖像；確定性審核不會認證圖像文字或語言準確度。

## GitHub App 設定

如果你的組織要求使用 App 身分，或需要讓產生的提取要求觸發下游 CI 而無需 `GITHUB_TOKEN` 核准步驟，請使用獲批准的 GitHub App。App 不會繞過組織政策；管理員仍可控制其安裝和權限。

### 步驟 1：建立或安裝 GitHub App

如有現成的組織提供 App，請使用該 App；否則請建立一個具有讀取/和寫入權限的 App，以存取 **Contents** 及 **Pull requests**. 在目標儲存庫安裝該 App，並取得任何所需的組織核准。

記錄以下資料：

- App ID
- 私密金鑰內容

將它們儲存為儲存庫密碼：

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### 步驟 2：產生 App Token

將此步驟加到現有提取要求步驟之前。對於 README 範本，請使用相同的成功條件，確保預覽和翻譯失敗時不會要求 App token：

```yaml
      - name: Authenticate GitHub App
        id: generate_token
        if: ${{ !inputs.preview && steps.translate.outcome == 'success' && steps.review.outcome == 'success' }}
        uses: actions/create-github-app-token@v2
        with:
          app-id: ${{ secrets.GH_APP_ID }}
          private-key: ${{ secrets.GH_APP_PRIVATE_KEY }}
          permission-contents: write
          permission-pull-requests: write
```

然後只將現有提取要求步驟的 `token` 輸入改為 `${{ steps.generate_token.outputs.token }}`。保留其成功條件、分支、提取要求內文和 `add-paths` 不變。根據預設，token 的範圍僅限於目前的儲存庫。如要改用標準設定而非 README 範本，請省略上述的 `if` ：該工作流程使用預設成功條件，因此只有在翻譯和審核成功後才會執行 token 建立和提取要求建立。

有關安裝和 token 權限，請參閱官方的 [create-github-app-token Action](https://github.com/actions/create-github-app-token/tree/v2) 。

## 執行器限制

GitHub 託管執行器設有最長工作時間。大型儲存庫或多種目標語言可能會超出該限制。

如需處理大型翻譯工作：

- 每次執行翻譯較少語言。
- 使用內容旗標，例如 `-md`, `-nb`，或 `-img`.
- 如果儲存庫規模或模型延遲令託管執行器不可靠，請使用自我託管執行器。

## 在 CI 中審核

當提取要求需要驗證產生的翻譯，但不應呼叫 LLM 或 Vision 提供者時，請使用 `co-op-review` 。

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` 是 beta 版確定性審核命令。其檢查項目和輸出結構描述可能會演進，但此命令專為 CI 安全使用而設計，因為它不會寫入檔案或呼叫模型提供者。
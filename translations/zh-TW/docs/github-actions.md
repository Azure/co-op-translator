# GitHub Actions

如果您想讓儲存庫自動翻譯變更過的文件，並使用產生的內容開啟拉取要求，請使用 GitHub Actions。

請先使用標準的 `GITHUB_TOKEN` 設定，包括政策允許的組織儲存庫。請參閱 [GitHub App 設定](#github-app-setup) 了解組織要求使用 App 身分，或您需要自動觸發下游工作流程時的做法。

**人工編輯:** 這些工作流程會完整重新翻譯變更過的來源檔案，可能覆寫翻譯內容中的人工編輯文字。合併前請逐一審查每個 PR。若要在 Markdown 區塊層級保留已接受的編輯，必須自訂整合 [Python API 翻譯狀態提供者](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## 建立您的第一個 README 翻譯 PR

先從根目錄中的一個 `README.md` 以及一種目標語言開始。此工作流程只翻譯 Markdown，因此不需要 Azure AI Vision。

1. 複製 [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([在 GitHub 上檢視範本](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) 並將其 `.github/workflows/translate-readme.yml` 放入您要翻譯的儲存庫，然後提交至該儲存庫的預設分支。範本使用 `Azure/co-op-translator@main`中的根目錄 Action，並從相同的來源參照安裝 CLI。若要確保執行結果可重現，請固定使用經審查的提交。
2. 開啟 **Actions > Translate README > Run workflow**, 選擇語言，並保持勾選 **Preview only** 。請在預覽步驟中檢視 Token 用量估算。預覽不會呼叫模型提供者、寫入翻譯內容或建立 PR。
3. 新增一個 [文字提供者](#prerequisites)的密鑰，並啟用 **Allow GitHub Actions to create and approve pull requests** 下的設定 **Settings > Actions > General**. 範本會為工作指定 `contents: write` 和 `pull-requests: write` ；您不需要變更所有工作流程的預設權限。如果組織政策封鎖這些權限或此設定，請向管理員詢問是否有核准的 [GitHub App](#github-app-setup).
4. 再次執行工作流程，並取消勾選 **Preview only** 。工作流程會先預覽、翻譯並執行 `co-op-review --readme-only`，只有翻譯與審查成功後，才會建立或更新翻譯 PR。工作流程摘要中會提供 PR 連結。
5. 請在 PR 中審查措辭和檔案變更，準備好後再合併。工作流程不會自動合併。

PR 僅包含 `translations/<language>/README.md` 及其語言中繼資料檔。來源 README 不會變更，指向其他文件的連結仍會指向來源文件。PR 內容會列出變更的檔案和結構審查結果。如果翻譯或審查失敗，請檢查工作流程摘要和失敗步驟的記錄；不會建立 PR。如果沒有變更，就不需要建立新的 PR。

**組織與 CI 注意事項:** GitHub App 是選用項目，並非組織擁有者的必要條件。使用 `GITHUB_TOKEN`時，開啟、更新或重新開啟 PR 的拉取要求工作流程，必須由具有寫入權限的使用者選取 **Approve workflows to run**. 此 Token 不會觸發推送工作流程。若要執行無人值守的下游 CI，請參閱 [GitHub App 設定](#github-app-setup) 以及 GitHub 的 [工作流程觸發規則](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## 先決條件

建立工作流程之前，請先設定翻譯作業所需的 AI 服務密鑰。

文字翻譯需要一個語言模型提供者：

- Azure OpenAI： `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI： `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`，以及選用的 `OPENAI_ORG_ID` 和 `OPENAI_BASE_URL`
- Anthropic： `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`，以及選用的 `ANTHROPIC_BASE_URL`

影像翻譯預設使用 GPT-6.1 Terra。 [升級省略](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) 的工作流程之前，請先確認遷移步驟。請在翻譯步驟的 `CO_OP_TRANSLATOR_VISION_PROVIDER`中設定提供者以覆寫此設定。 `env` 以覆寫它。

- `azure_document_intelligence` 使用 `AZURE_AI_SERVICE_API_KEY` 和 `AZURE_AI_SERVICE_ENDPOINT` 密鑰，以及您的文字提供者。
- `azure_openai` (預設) 會使用上述 Azure OpenAI 密鑰。若要使用與聊天模型不同的自訂 Terra 部署，請設定 `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` 。
- `azure_computer_vision` 已淘汰。Image Analysis 4.0 將於 2028 年 9 月 25 日退役。

如需本機設定詳細資訊，請參閱 [設定](configuration.md) 和 [Azure AI 設定](azure-ai-setup.md) 。

## 標準設定

試用 README 工作流程後，請使用此設定將儲存庫中的 Markdown 檔案翻譯成多種語言。它會在開啟 PR 前執行 Markdown 審查，且不需要 Azure AI Vision。

### 步驟 1：新增儲存庫密鑰

在目標儲存庫中，開啟 **Settings** > **Secrets and variables** > **Actions**, ，然後新增工作流程將使用的提供者密鑰。

![選取 Actions secrets](../../../docs/assets/github-actions/select-setting-action.png)

### 步驟 2：啟用工作流程權限

開啟 **Settings** > **Actions** > **General**.

在 **Workflow permissions**:

1. 底下，啟用 **Allow GitHub Actions to create and approve pull requests**.
2. 儲存設定。

下方的工作會明確要求 `contents: write` 和 `pull-requests: write` 。請維持儲存庫的預設工作流程權限不變。如果組織政策封鎖 PR 建立，請向管理員詢問是否有核准的 [GitHub App](#github-app-setup).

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

將 `TARGET_LANGUAGES` 變更為專案所需的語言。審查步驟會使用 Python API 只檢查 Markdown，與翻譯步驟一致。翻譯或審查發生錯誤時，工作會在建立 PR 前停止。工作流程不會自動合併 PR。對於大型儲存庫，請在 `paths:` 下新增篩選器 `on.push` ，讓工作流程只在文件變更時執行。

### 選用：筆記本與影像

若要處理筆記本，請在翻譯指令中加入 `-nb` ，並在審查步驟中設定 `notebook=True` 。若要處理影像文字，請在翻譯步驟中傳入 [提供者選擇器和必要的密鑰](#prerequisites) ，再加入 `env`，並在指令中加入 `-img` ，以及在 PR 步驟的 `translated_images/` 中加入 `add-paths`。請以視覺方式檢查翻譯後的影像；確定性審查不會驗證影像文字或語言準確性。

## GitHub App 設定

若組織要求使用 App 身分，或產生的 PR 必須觸發下游 CI，但又不想使用 `GITHUB_TOKEN` 核准步驟，請使用經核准的 GitHub App。App 不會略過組織政策；管理員仍會控管其安裝和權限。

### 步驟 1：建立或安裝 GitHub App

若有現成的組織提供 App，請使用它；否則請建立一個，並設定讀取/與寫入 **Contents** 和 **Pull requests**. 的權限。請在目標儲存庫安裝此 App，並取得任何必要的組織核准。

記下：

- App ID
- 私密金鑰內容

將這些資訊儲存為儲存庫密鑰：

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### 步驟 2：產生 App Token

在現有的拉取要求步驟正前方新增此步驟。若使用 README 範本，請使用相同的成功條件，避免預覽或翻譯失敗時要求 App Token：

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

接著只將現有拉取要求步驟的 `token` 輸入值改為 `${{ steps.generate_token.outputs.token }}`。保留其成功條件、分支、PR 內容和 `add-paths` 不變。Token 預設只會限定於目前的儲存庫。若要調整標準設定而非 README 範本，請省略上方的 `if` ：該工作流程使用預設成功條件，因此只有翻譯與審查成功後，才會執行 Token 建立和 PR 建立。

請參閱官方的 [create-github-app-token Action](https://github.com/actions/create-github-app-token/tree/v2) ，了解安裝方式和 Token 權限。

## 執行器限制

GitHub 託管的執行器有最長工作時間限制。大型儲存庫或多種目標語言可能會超過此限制。

對於大型翻譯工作負載：

- 每次執行翻譯較少的語言。
- 使用 `-md`, `-nb`等內容旗標，或 `-img`.
- 當儲存庫大小或模型延遲導致託管執行器不可靠時，請使用自架執行器。

## 在 CI 中審查

若拉取要求應驗證產生的翻譯，但不呼叫 LLM 或 Vision 提供者，請使用 `co-op-review` 。

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` 是 Beta 版確定性審查指令。其檢查項目和輸出結構描述可能會變動，但此指令不會寫入檔案或呼叫模型提供者，因此適合安全地用於 CI。
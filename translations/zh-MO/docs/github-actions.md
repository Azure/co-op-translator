# GitHub Actions

如果想讓儲存庫自動翻譯有變更的文件，並以產生的輸出內容建立提取要求，可使用 GitHub Actions。

先從標準的 `GITHUB_TOKEN` 設定開始，包括政策允許的組織儲存庫。請參閱 [GitHub App 設定](#github-app-setup) 如果組織要求使用 App 身分，或需要自動觸發下游工作流程。

**人工編輯:** 這些工作流程會重新翻譯有變更的來源檔案全文，並可能覆寫翻譯中經人工編輯的措辭。請在合併前審閱每個 PR。若要保留 Markdown 區塊層級已接受的編輯，必須與 [Python API 翻譯狀態提供者](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## 建立你的第一個 README 翻譯 PR

先使用根目錄中的一個 `README.md` 和一種目標語言。此工作流程只會翻譯 Markdown，因此不需要 Azure AI Vision。

1. 複製 [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([在 GitHub 上檢視範本](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) 到 `.github/workflows/translate-readme.yml` 你要翻譯的儲存庫，並將其提交至該儲存庫的預設分支。範本使用位於 `Azure/co-op-translator@main`的根目錄 Action，並從相同來源參照安裝 CLI。請固定使用經審閱的提交，以確保執行結果可重現。
2. 開啟 **Actions > Translate README > Run workflow**, 選擇語言，並保持勾選 <strong>僅預覽</strong> 。請在預覽步驟中檢視 Token 用量估算。預覽不會呼叫模型供應商、寫入翻譯內容或建立 PR。
3. 新增其中一個 [文字供應商](#prerequisites)的密碼，並啟用 **允許 GitHub Actions 建立及核准提取要求** 下的 **設定 > Actions > 一般**. 範本會為其工作要求 `contents: write` 和 `pull-requests: write` ；你無需變更所有工作流程的預設權限。如果組織政策禁止這些權限或此設定，請向管理員查詢經核准的 [GitHub App](#github-app-setup).
4. 取消勾選 <strong>僅預覽</strong> 後再次執行工作流程。工作流程會先預覽、翻譯並執行 `co-op-review --readme-only`，只有在翻譯和審閱成功後才會建立或更新翻譯 PR。工作流程摘要會提供 PR 連結。
5. 請在 PR 中審閱措辭和檔案變更，準備就緒後再合併。工作流程不會自動合併。

PR 只會包含 `translations/<language>/README.md` 及其語言中繼資料檔案。來源 README 保持不變，指向其他文件的連結也會繼續指向來源文件。PR 內文會列出已變更的檔案和結構審閱結果。如果翻譯或審閱失敗，請檢查工作流程摘要和失敗步驟的記錄；系統不會建立 PR。如果沒有任何變更，則不需要建立新 PR。

**組織與 CI 注意事項:** GitHub App 為可選項，並非組織擁有者的必備條件。使用 `GITHUB_TOKEN`時，開啟、更新或重新開啟 PR 的提取要求工作流程，需要由具有寫入權限的使用者選擇 <strong>核准工作流程執行</strong>. Push 工作流程不會由此 Token 觸發。如需無人值守的下游 CI，請參閱 [GitHub App 設定](#github-app-setup) 以及 GitHub 的 [工作流程觸發規則](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## 先決條件

建立工作流程前，請設定翻譯執行所需的 AI 服務密碼。

文字翻譯需要一個語言模型供應商：

- Azure OpenAI： `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI： `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`，以及可選的 `OPENAI_ORG_ID` 和 `OPENAI_BASE_URL`
- Anthropic： `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`，以及可選的 `ANTHROPIC_BASE_URL`

圖像翻譯預設使用 GPT-6.1 Terra。 [升級未包含](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) 的工作流程前，請查看遷移步驟 `CO_OP_TRANSLATOR_VISION_PROVIDER`。在翻譯步驟的 `env` 中設定供應商，以覆寫預設值。

- `azure_document_intelligence` 使用 `AZURE_AI_SERVICE_API_KEY` 及 `AZURE_AI_SERVICE_ENDPOINT` 密碼，以及文字供應商。
- `azure_openai` (預設) 會使用上述 Azure OpenAI 密碼。若要使用與聊天模型分開的自訂 Terra 部署，請設定 `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` 。
- `azure_computer_vision` 已棄用。Image Analysis 4.0 將於 2028 年 9 月 25 日停止服務。

如需本機設定詳情，請參閱 [設定](configuration.md) 和 [Azure AI 設定](azure-ai-setup.md) 。

## 標準設定

試用 README 工作流程後，可使用此設定將儲存庫的 Markdown 檔案翻譯成多種語言。它會在建立 PR 前執行 Markdown 審閱，而且不需要 Azure AI Vision。

### 步驟 1：新增儲存庫密碼

在目標儲存庫中，開啟 <strong>設定</strong> > <strong>密碼和變數</strong> > **Actions**, 然後新增工作流程將使用的供應商密碼。

![選取 Actions 密碼](../../../docs/assets/github-actions/select-setting-action.png)

### 步驟 2：啟用工作流程權限

開啟 <strong>設定</strong> > **Actions** > <strong>一般</strong>.

在 <strong>工作流程權限</strong>:

1. 啟用 **允許 GitHub Actions 建立及核准提取要求**.
2. 儲存設定。

以下工作會明確要求 `contents: write` 和 `pull-requests: write` 。請保持儲存庫的預設工作流程權限不變。如果組織政策禁止建立 PR，請向管理員查詢經核准的 [GitHub App](#github-app-setup).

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

將 `TARGET_LANGUAGES` 變更為專案所需的語言。審閱會使用 Python API 只檢查 Markdown，與翻譯步驟一致。翻譯或審閱發生錯誤時，工作會在建立 PR 前停止。工作流程不會自動合併 PR。對於大型儲存庫，請新增 `paths:` 篩選條件至 `on.push` ，讓工作流程只在文件變更時執行。

### 可選：筆記本和圖像

如需翻譯筆記本，請在翻譯命令中加入 `-nb` ，並在審閱步驟中設定 `notebook=True` 。如需翻譯圖像文字，請在翻譯步驟的 [中傳入供應商選擇器和所需密碼](#prerequisites) ，加入 `env`至命令，並在 PR 步驟的 `-img` 中加入 `translated_images/` 。請以視覺方式檢查翻譯後的圖像；確定性審閱不會認證圖像文字或語言準確度。 `add-paths`。

## GitHub App 設定

如果組織要求使用 App 身分，或產生的 PR 需要觸發下游 CI，且不想執行 `GITHUB_TOKEN` 核准步驟，請使用經核准的 GitHub App。App 不會繞過組織政策；其安裝和權限仍由管理員控制。

### 步驟 1：建立或安裝 GitHub App

如有現成的組織提供 App，請使用該 App；否則請建立一個具有/讀取／寫入權限的 App，並授予 **Contents** 和 **Pull requests**. 權限。請在目標儲存庫中安裝，並取得任何所需的組織核准。

記錄：

- App ID
- 私密金鑰內容

將其儲存為儲存庫密碼：

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### 步驟 2：產生 App Token

在現有的提取要求步驟前立即新增此步驟。對於 README 範本，請使用相同的成功條件，避免預覽和翻譯失敗時要求 App Token：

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

然後只將現有提取要求步驟的 `token` 輸入變更為 `${{ steps.generate_token.outputs.token }}`。保留其成功條件、分支、PR 內文和 `add-paths` 不變。依預設，Token 的範圍限定為目前的儲存庫。如果使用標準設定而非 README 範本，請省略上方的 `if` ：該工作流程使用預設成功條件，因此只有在翻譯和審閱成功後才會建立 Token 和 PR。

如需安裝和 Token 權限的資訊，請參閱官方的 [create-github-app-token Action](https://github.com/actions/create-github-app-token/tree/v2) 。

## 執行器限制

GitHub 託管的執行器設有工作最長執行時間。大型儲存庫或多種目標語言可能會超出此限制。

對於大型翻譯工作負載：

- 每次執行翻譯較少的語言。
- 使用 `-md`, `-nb`等內容旗標，或 `-img`.
- 如果儲存庫大小或模型延遲令託管執行器不可靠，請使用自我託管的執行器。

## 在 CI 中審閱

如果提取要求需要驗證產生的翻譯，但不呼叫 LLM 或 Vision 供應商，請使用 `co-op-review` 。

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` 是 Beta 版確定性審閱命令。其檢查項目和輸出結構描述可能會有所變更，但由於它不會寫入檔案或呼叫模型供應商，因此設計上適合安全地用於 CI。
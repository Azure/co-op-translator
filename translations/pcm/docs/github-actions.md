# GitHub Actions

Use GitHub Actions if you want make repository automatically translate documentation wey don change and open pull request with the generated outputs.

Start with the standard `GITHUB_TOKEN` setup, even for organization repositories wey policy allow am. See [GitHub App Setup](#github-app-setup) if your organization need App identity or you need automatic downstream workflow runs.

**Human edits:** these workflows go translate changed source files again from beginning, and fit overwrite wording wey person edit for their translations. Review every PR before you merge am. To preserve accepted edits for Markdown block level, you need custom integration with the [Python API translation state provider](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Your first README translation PR

Start with one root `README.md` and one target language. This workflow dey translate Markdown only, so e no need Azure AI Vision.

1. Copy [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([view the template on GitHub](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) go put am `.github/workflows/translate-readme.yml` for the repository wey you wan translate, then commit am to that repository default branch. The template dey use the root Action for `Azure/co-op-translator@main`, wey dey install the CLI from the same source ref. Pin one commit wey you don review so runs go fit repeat.
2. Open **Actions > Translate README > Run workflow**, choose one language, and leave **Preview only** checked. Review the token estimate for the preview step. Preview no dey call model providers, write translations, or create PR.
3. Add the secrets for one [text provider](#prerequisites), and turn on **Allow GitHub Actions to create and approve pull requests** under **Settings > Actions > General**. The template dey request `contents: write` and `pull-requests: write` for the job; you no need change the default permissions for every workflow. If organization policy block these permissions or this setting, ask administrator about approved [GitHub App](#github-app-setup).
4. Run the workflow again with **Preview only** unchecked. E go preview, translate, run `co-op-review --readme-only`, and create or update translation PR only after translation and review succeed. The workflow summary get link to the PR.
5. Review the wording and file changes inside the PR, then merge am when you ready. The workflow no dey merge am automatically.

The PR get only `translations/<language>/README.md` and the language metadata file. The source README no go change, and links to other documents go still point to the source documents. The PR body dey list changed files and structural review results. If translation or review fail, check the workflow summary and logs for the failed step; e no go create PR. If nothing change, no need for new PR.

**Note about organization and CI:** GitHub App optional; organization ownership no make am compulsory. With `GITHUB_TOKEN`, pull-request workflows for opening, updating, or reopening PR need user wey get write access to select **Approve workflows to run**. This token no dey trigger push workflows. For unattended downstream CI, see [GitHub App Setup](#github-app-setup) and GitHub [workflow triggering rules](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## Prerequisites

Before you create the workflow, set the AI service secrets wey your translation run need.

Text translation need one language model provider:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, plus optional `OPENAI_ORG_ID` and `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, plus optional `ANTHROPIC_BASE_URL`

Image translation dey use GPT-6.1 Terra by default. [Check the migration steps](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) before you upgrade workflows wey no include `CO_OP_TRANSLATOR_VISION_PROVIDER`. Set the provider inside the translation step `env` to change am.

- `azure_document_intelligence` dey use `AZURE_AI_SERVICE_API_KEY` and `AZURE_AI_SERVICE_ENDPOINT` secrets together with your text provider.
- `azure_openai` (default) dey use the Azure OpenAI secrets wey dey above. Set `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` for custom Terra deployment wey separate from the chat model.
- `azure_computer_vision` don pass use. Image Analysis 4.0 go retire on September 25, 2028.

See [Configuration](configuration.md) and [Azure AI Setup](azure-ai-setup.md) for local configuration details.

## Standard Setup

After you try the README workflow, use this setup to translate Markdown files for one repository into several languages. E go run Markdown review before opening PR and e no need Azure AI Vision.

### Step 1: Add Repository Secrets

For your target repository, open **Settings** > **Secrets and variables** > **Actions**, then add the provider secrets wey your workflow go use.

![Select Actions secrets](../../../docs/assets/github-actions/select-setting-action.png)

### Step 2: Enable Workflow Permissions

Open **Settings** > **Actions** > **General**.

Under **Workflow permissions**:

1. Turn on **Allow GitHub Actions to create and approve pull requests**.
2. Save the setting.

The job below dey request `contents: write` and `pull-requests: write` directly. Leave the repository default workflow permissions as dem be. If organization policy block PR creation, ask administrator about approved [GitHub App](#github-app-setup).

### Step 3: Add the Workflow

Create `.github/workflows/co-op-translator.yml`:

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

Change `TARGET_LANGUAGES` to the languages wey your project need. The review dey use Python API to check Markdown only, same as the translation step. Translation or review error go stop the job before PR creation. The workflow no dey merge the PR automatically. For big repositories, add one `paths:` filter under `on.push` so the workflow go run only when documentation change.

### Optional: notebooks and images

For notebooks, add `-nb` to the translation command and set `notebook=True` inside the review step. For image text, pass the [provider selector and required secrets](#prerequisites) inside the translation step `env`, add `-img` to the command, and add `translated_images/` to the PR step `add-paths`. Check translated images by eye; the deterministic review no dey confirm image text or language accuracy.

## GitHub App Setup

Use approved GitHub App if your organization need App identity, or if generated PR need to trigger downstream CI without the `GITHUB_TOKEN` approval step. App no dey bypass organization policy; administrators still control where dem install am and the permissions e get.

### Step 1: Create or Install a GitHub App

Use an existing organization-provided App if one dey available, or create one with read/and write access to **Contents** and **Pull requests**. Install am on the target repository with any organization approval wey dem require.

Keep record of:

- App ID
- Private key contents

Save dem as repository secrets:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### Step 2: Generate an App Token

Add this step just before the existing pull request step. For the README template, use the same success condition so preview and failed translations no go request App token:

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

Then change only the existing pull request step `token` input to `${{ steps.generate_token.outputs.token }}`. No change the success condition, branch, PR body, or `add-paths` . By default, the token get scope for the current repository only. If you dey adapt the standard setup instead of the README template, leave out the `if` above: that workflow dey use the default success condition, so token creation and PR creation go run only after translation and review succeed.

See the official [create-github-app-token Action](https://github.com/actions/create-github-app-token/tree/v2) for installation and token permissions.

## Runner Limits

GitHub-hosted runners get maximum job duration. Big repositories or plenty target languages fit pass that limit.

For large translation workloads:

- Translate fewer languages for each run.
- Use content flags like `-md`, `-nb`, or `-img`.
- Use self-hosted runner when repository size or model latency dey make hosted runners unreliable.

## Review in CI

Use `co-op-review` when pull request suppose validate generated translations without calling LLM or Vision providers.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` na beta deterministic review command. The checks and output schema fit change, but dem design am to be safe for CI because e no dey write files or call model providers.
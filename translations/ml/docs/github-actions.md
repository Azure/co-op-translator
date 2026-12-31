# GitHub Actions

മാറിയ ഡോക്യുമെന്റേഷൻ ഒരു ശേഖരത്തിൽ സ്വയമേവ വിവർത്തനം ചെയ്ത്, സൃഷ്ടിച്ച ഔട്ട്പുട്ടുകളോടെ ഒരു പുൾ റിക്വസ്റ്റ് തുറക്കണമെങ്കിൽ GitHub Actions ഉപയോഗിക്കുക.

സാധാരണ `GITHUB_TOKEN` ഓർഗനൈസേഷൻ ശേഖരങ്ങൾക്കായും നയങ്ങൾ അനുവദിക്കുന്നിടത്ത്, സജ്ജീകരണം ഉൾപ്പെടെ. കാണുക [GitHub App Setup](#github-app-setup) നിങ്ങളുടെ ഓർഗനൈസേഷന് App ഐഡന്റിറ്റി ആവശ്യമായിരിക്കുമ്പോഴോ, തുടർന്നുള്ള വർക്ക്ഫ്ലോ റണ്ണുകൾ സ്വയമേവ പ്രവർത്തിപ്പിക്കേണ്ടിവരുമ്പോഴോ.

**മനുഷ്യരുടെ തിരുത്തലുകൾ:** ഈ വർക്ക്ഫ്ലോകൾ മാറിയ ഉറവിട ഫയലുകൾ പൂർണ്ണമായി വീണ്ടും വിവർത്തനം ചെയ്യുന്നതിനാൽ, അവയുടെ വിവർത്തനങ്ങളിൽ തിരുത്തിയ വാചകങ്ങൾ മാറ്റിസ്ഥാപിക്കപ്പെട്ടേക്കാം. ലയിപ്പിക്കുന്നതിന് മുമ്പ് ഓരോ PR-ഉം പരിശോധിക്കുക. അംഗീകരിച്ച തിരുത്തലുകൾ Markdown ബ്ലോക്ക് തലത്തിൽ നിലനിർത്താൻ, ഇതുമായി കസ്റ്റം ഇന്റഗ്രേഷൻ ആവശ്യമാണ് [Python API translation state provider](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## നിങ്ങളുടെ ആദ്യ README വിവർത്തന PR

ഒരു റൂട്ട് `README.md` യും ഒരു ലക്ഷ്യ ഭാഷയും ഉപയോഗിച്ച് തുടങ്ങുക. ഈ വർക്ക്ഫ്ലോ Markdown മാത്രം വിവർത്തനം ചെയ്യുന്നതിനാൽ, Azure AI Vision ആവശ്യമില്ല.

1. പകർത്തി [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([GitHub-ൽ ടെംപ്ലേറ്റ് കാണുക](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) എന്നതിലേക്ക് `.github/workflows/translate-readme.yml` വിവർത്തനം ചെയ്യേണ്ട ശേഖരത്തിൽ ചേർത്ത്, ആ ശേഖരത്തിന്റെ ഡിഫോൾട്ട് ബ്രാഞ്ചിലേക്ക് കമ്മിറ്റ് ചെയ്യുക. ടെംപ്ലേറ്റ് ഇതിലെ റൂട്ട് Action ഉപയോഗിക്കുന്നു `Azure/co-op-translator@main`, അതേ സോഴ്‌സ് റഫറൻസിൽ നിന്ന് CLI ഇൻസ്റ്റാൾ ചെയ്യുന്നതിനായി. ആവർത്തിക്കാവുന്ന റണ്ണുകൾക്കായി പരിശോധിച്ച ഒരു കമ്മിറ്റ് പിൻ ചെയ്യുക.
2. തുറന്ന് **Actions > Translate README > Run workflow**, ഒരു ഭാഷ തിരഞ്ഞെടുക്കുക, കൂടാതെ **Preview only** തിരഞ്ഞെടുത്ത നിലയിൽ വിടുക. പ്രിവ്യൂ ഘട്ടത്തിലെ ടോക്കൺ കണക്ക് പരിശോധിക്കുക. പ്രിവ്യൂ മോഡൽ പ്രൊവൈഡർമാരെ വിളിക്കുകയോ വിവർത്തനങ്ങൾ എഴുതുകയോ PR സൃഷ്ടിക്കുകയോ ചെയ്യുന്നില്ല.
3. ഒന്നിനായുള്ള സീക്രറ്റുകൾ ചേർക്കുക [ടെക്സ്റ്റ് പ്രൊവൈഡർ](#prerequisites)പ്രവർത്തനക്ഷമമാക്കുക **Allow GitHub Actions to create and approve pull requests** ഇതിനു കീഴിൽ **Settings > Actions > General**. ടെംപ്ലേറ്റ് ആവശ്യപ്പെടുന്നത് `contents: write` യും `pull-requests: write` അതിന്റെ ജോലിക്കായി; എല്ലാ വർക്ക്ഫ്ലോകളുടെയും ഡിഫോൾട്ട് അനുമതികൾ മാറ്റേണ്ടതില്ല. ഓർഗനൈസേഷൻ നയം ഈ അനുമതികളെയോ ഈ ക്രമീകരണത്തെയോ തടയുന്നുവെങ്കിൽ, അംഗീകരിച്ച ഒരു [GitHub App](#github-app-setup).
4. വർക്ക്ഫ്ലോ വീണ്ടും പ്രവർത്തിപ്പിക്കുക, ഈ ഓപ്ഷൻ **Preview only** തിരഞ്ഞെടുക്കാതെയാക്കി. ഇത് പ്രിവ്യൂ ചെയ്യുകയും വിവർത്തനം നടത്തുകയും `co-op-review --readme-only`പ്രവർത്തിപ്പിക്കുകയും ചെയ്യും; വിവർത്തനവും അവലോകനവും വിജയിച്ചാൽ മാത്രമേ വിവർത്തന PR സൃഷ്ടിക്കുകയോ പുതുക്കുകയോ ചെയ്യൂ. വർക്ക്ഫ്ലോ സംഗ്രഹത്തിൽ PR-ലേക്കുള്ള ലിങ്കുണ്ട്.
5. PR-ലെ വാചകവും ഫയൽ മാറ്റങ്ങളും പരിശോധിച്ചശേഷം, തയ്യാറാകുമ്പോൾ ലയിപ്പിക്കുക. വർക്ക്ഫ്ലോ സ്വയമേവ ലയിപ്പിക്കില്ല.

PR-ൽ ഉൾപ്പെടുന്നത് `translations/<language>/README.md` ഉം അതിന്റെ ഭാഷാ മെറ്റാഡാറ്റ ഫയലും മാത്രമാണ്. ഉറവിട README മാറ്റമില്ലാതെ തുടരും; മറ്റ് ഡോക്യുമെന്റുകളിലേക്കുള്ള ലിങ്കുകൾ ഉറവിട ഡോക്യുമെന്റുകളിലേക്കുതന്നെ ചൂണ്ടിക്കാണിക്കും. മാറ്റിയ ഫയലുകളും ഘടനാപരമായ അവലോകന ഫലങ്ങളും PR ഉള്ളടക്കത്തിൽ പട്ടികപ്പെടുത്തും. വിവർത്തനമോ അവലോകനമോ പരാജയപ്പെട്ടാൽ, വർക്ക്ഫ്ലോ സംഗ്രഹവും പരാജയപ്പെട്ട ഘട്ടത്തിന്റെ ലോഗുകളും പരിശോധിക്കുക; PR സൃഷ്ടിക്കില്ല. മാറ്റങ്ങളൊന്നുമില്ലെങ്കിൽ പുതിയ PR ആവശ്യമില്ല.

**ഓർഗനൈസേഷനും CI-യും സംബന്ധിച്ച കുറിപ്പ്:** GitHub App ഐച്ഛികമാണ്; ഓർഗനൈസേഷന്റെ ഉടമസ്ഥതയുള്ളതിനാൽ അത് നിർബന്ധമല്ല. ഇത് ഉപയോഗിക്കുമ്പോൾ `GITHUB_TOKEN`, ഒരു PR തുറക്കുന്നതിനോ പുതുക്കുന്നതിനോ വീണ്ടും തുറക്കുന്നതിനോ ഉള്ള പുൾ-റിക്വസ്റ്റ് വർക്ക്ഫ്ലോകൾക്ക്, write access ഉള്ള ഒരു ഉപയോക്താവ് ഇത് തിരഞ്ഞെടുക്കണം **Approve workflows to run**. ഈ ടോക്കൺ പുഷ് വർക്ക്ഫ്ലോകൾ പ്രവർത്തിപ്പിക്കില്ല. മേൽനോട്ടമില്ലാത്ത തുടർ CI-ക്കായി കാണുക [GitHub App Setup](#github-app-setup) കൂടാതെ GitHub-ന്റെ [വർക്ക്ഫ്ലോ പ്രവർത്തനക്ഷമമാക്കൽ നിയമങ്ങൾ](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## മുൻവ്യവസ്ഥകൾ

വർക്ക്ഫ്ലോ സൃഷ്ടിക്കുന്നതിന് മുമ്പ്, വിവർത്തന റണ്ണിന് ആവശ്യമായ AI സേവന സീക്രറ്റുകൾ ക്രമീകരിക്കുക.

ടെക്സ്റ്റ് വിവർത്തനത്തിന് ഒരു ഭാഷാ മോഡൽ പ്രൊവൈഡർ ആവശ്യമാണ്:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, കൂടാതെ ഐച്ഛികമായി `OPENAI_ORG_ID` യും `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, കൂടാതെ ഐച്ഛികമായി `ANTHROPIC_BASE_URL`

ചിത്ര വിവർത്തനത്തിനായി ഡിഫോൾട്ടായി GPT-6.1 Terra ഉപയോഗിക്കുന്നു. [മൈഗ്രേഷൻ ഘട്ടങ്ങൾ പരിശോധിക്കുക](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) ഒഴിവാക്കുന്ന വർക്ക്ഫ്ലോകൾ അപ്‌ഗ്രേഡ് ചെയ്യുന്നതിന് മുമ്പ് `CO_OP_TRANSLATOR_VISION_PROVIDER`. അത് മറികടക്കാൻ വിവർത്തന ഘട്ടത്തിലെ `env` ൽ പ്രൊവൈഡർ സജ്ജമാക്കുക.

- `azure_document_intelligence` ഉപയോഗിക്കുന്നു `AZURE_AI_SERVICE_API_KEY` യും `AZURE_AI_SERVICE_ENDPOINT` നിങ്ങളുടെ ടെക്സ്റ്റ് പ്രൊവൈഡറിനൊപ്പം സീക്രറ്റുകളും.
- `azure_openai` (ഡിഫോൾട്ട്) മുകളിലെ Azure OpenAI സീക്രറ്റുകൾ ഉപയോഗിക്കുന്നു. ചാറ്റ് മോഡലിൽ നിന്ന് വ്യത്യസ്തമായ കസ്റ്റം Terra ഡിപ്ലോയ്മെന്റിനായി സജ്ജമാക്കുക `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` .
- `azure_computer_vision` ഒഴിവാക്കിയിരിക്കുന്നു. Image Analysis 4.0, 2028 സെപ്റ്റംബർ 25-ന് വിരമിക്കും.

കാണുക [Configuration](configuration.md) കൂടാതെ [Azure AI Setup](azure-ai-setup.md) ലോക്കൽ ക്രമീകരണ വിശദാംശങ്ങൾക്കായി.

## സാധാരണ സജ്ജീകരണം

README വർക്ക്ഫ്ലോ പരീക്ഷിച്ചശേഷം, ഒരു ശേഖരത്തിലെ Markdown ഫയലുകൾ പല ഭാഷകളിലേക്കും വിവർത്തനം ചെയ്യാൻ ഈ സജ്ജീകരണം ഉപയോഗിക്കുക. PR തുറക്കുന്നതിന് മുമ്പ് ഇത് Markdown അവലോകനം നടത്തും; Azure AI Vision ആവശ്യമില്ല.

### ഘട്ടം 1: ശേഖരണ സീക്രറ്റുകൾ ചേർക്കുക

നിങ്ങളുടെ ലക്ഷ്യ ശേഖരത്തിൽ തുറക്കുക **Settings** > **Secrets and variables** > **Actions**, തുടർന്ന് വർക്ക്ഫ്ലോ ഉപയോഗിക്കുന്ന പ്രൊവൈഡർ സീക്രറ്റുകൾ ചേർക്കുക.

![Actions secrets തിരഞ്ഞെടുക്കുക](../../../docs/assets/github-actions/select-setting-action.png)

### ഘട്ടം 2: വർക്ക്ഫ്ലോ അനുമതികൾ പ്രവർത്തനക്ഷമമാക്കുക

തുറക്കുക **Settings** > **Actions** > **General**.

ഇതിനു കീഴിൽ **Workflow permissions**:

1. പ്രവർത്തനക്ഷമമാക്കുക **Allow GitHub Actions to create and approve pull requests**.
2. ക്രമീകരണം സംരക്ഷിക്കുക.

താഴെയുള്ള ജോലി വ്യക്തമായി അഭ്യർത്ഥിക്കുന്നത് `contents: write` യും `pull-requests: write` ഉം ആണ്. ശേഖരത്തിന്റെ ഡിഫോൾട്ട് വർക്ക്ഫ്ലോ അനുമതികൾ മാറ്റാതെ നിലനിർത്തുക. ഓർഗനൈസേഷൻ നയം PR സൃഷ്ടിക്കുന്നത് തടയുന്നുവെങ്കിൽ, അംഗീകരിച്ച ഒരു [GitHub App](#github-app-setup).

### ഘട്ടം 3: വർക്ക്ഫ്ലോ ചേർക്കുക

സൃഷ്ടിക്കുക `.github/workflows/co-op-translator.yml`:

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

മാറ്റുക `TARGET_LANGUAGES` നിങ്ങളുടെ പ്രോജക്റ്റിന് ആവശ്യമായ ഭാഷകളിലേക്ക്. വിവർത്തന ഘട്ടവുമായി പൊരുത്തപ്പെടുന്ന രീതിയിൽ, Markdown മാത്രം പരിശോധിക്കാൻ അവലോകനം Python API ഉപയോഗിക്കുന്നു. വിവർത്തനമോ അവലോകനമോ പിശകിലായാൽ PR സൃഷ്ടിക്കുന്നതിന് മുമ്പ് ജോലി നിൽക്കും. വർക്ക്ഫ്ലോ PR സ്വയമേവ ലയിപ്പിക്കില്ല. വലിയ ശേഖരങ്ങൾക്ക്, ഒരു `paths:` ഫിൽട്ടർ ഇതിനു കീഴിൽ ചേർക്കുക `on.push` ഡോക്യുമെന്റേഷനിൽ മാറ്റം വരുമ്പോൾ മാത്രം വർക്ക്ഫ്ലോ പ്രവർത്തിക്കാൻ.

### ഐച്ഛികം: നോട്ട്ബുക്കുകളും ചിത്രങ്ങളും

നോട്ട്ബുക്കുകൾക്കായി, വിവർത്തന കമാൻഡിൽ ചേർക്കുക `-nb` അവലോകന ഘട്ടത്തിൽ സജ്ജമാക്കുക `notebook=True` . ചിത്രങ്ങളിലെ ടെക്സ്റ്റിനായി, കൈമാറുക [പ്രൊവൈഡർ സെലക്ടറും ആവശ്യമായ സീക്രറ്റുകളും](#prerequisites) വിവർത്തന ഘട്ടത്തിലെ `env`ൽ; ചേർക്കുക `-img` കമാൻഡിലേക്ക്; കൂടാതെ ചേർക്കുക `translated_images/` PR ഘട്ടത്തിലെ `add-paths`ലേക്ക്. വിവർത്തനം ചെയ്ത ചിത്രങ്ങൾ കണ്ണുകൊണ്ട് പരിശോധിക്കുക; നിർണയാത്മക അവലോകനം ചിത്രത്തിലെ ടെക്സ്റ്റിനെയോ ഭാഷാപരമായ കൃത്യതയെയോ സാക്ഷ്യപ്പെടുത്തുന്നില്ല.

## GitHub App സജ്ജീകരണം

നിങ്ങളുടെ ഓർഗനൈസേഷന് App ഐഡന്റിറ്റി ആവശ്യമായിരിക്കുമ്പോഴോ, സൃഷ്ടിച്ച PR തുടർ CI പ്രവർത്തനക്ഷമമാക്കേണ്ടതും `GITHUB_TOKEN` അംഗീകാര ഘട്ടം ഒഴിവാക്കാനാകേണ്ടതുമുണ്ടെങ്കിൽ അംഗീകരിച്ച GitHub App ഉപയോഗിക്കുക. App ഓർഗനൈസേഷൻ നയങ്ങളെ മറികടക്കില്ല; അതിന്റെ ഇൻസ്റ്റലേഷനും അനുമതികളും അഡ്മിനിസ്ട്രേറ്റർമാരുടെ നിയന്ത്രണത്തിലാണ്.

### ഘട്ടം 1: ഒരു GitHub App സൃഷ്ടിക്കുകയോ ഇൻസ്റ്റാൾ ചെയ്യുകയോ ചെയ്യുക

ലഭ്യമെങ്കിൽ, ഓർഗനൈസേഷൻ നൽകിയ നിലവിലുള്ള App ഉപയോഗിക്കുക; അല്ലെങ്കിൽ വായനയ്ക്കും/എഴുത്തിനും പ്രവേശനം അനുവദിച്ച് സൃഷ്ടിക്കുക **Contents** യും **Pull requests**. ആവശ്യമായ ഓർഗനൈസേഷൻ അംഗീകാരങ്ങളോടെ ലക്ഷ്യ ശേഖരത്തിൽ അത് ഇൻസ്റ്റാൾ ചെയ്യുക.

രേഖപ്പെടുത്തുക:

- App ID
- പ്രൈവറ്റ് കീയുടെ ഉള്ളടക്കം

അവ ശേഖരണ സീക്രറ്റുകളായി സൂക്ഷിക്കുക:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### ഘട്ടം 2: ഒരു App ടോക്കൺ സൃഷ്ടിക്കുക

നിലവിലുള്ള പുൾ റിക്വസ്റ്റ് ഘട്ടത്തിന് തൊട്ടുമുമ്പ് ഈ ഘട്ടം ചേർക്കുക. README ടെംപ്ലേറ്റിൽ, പ്രിവ്യൂകൾക്കും പരാജയപ്പെട്ട വിവർത്തനങ്ങൾക്കും App ടോക്കൺ ആവശ്യപ്പെടാതിരിക്കാൻ അതേ വിജയ വ്യവസ്ഥ ഉപയോഗിക്കുക:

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

തുടർന്ന് നിലവിലുള്ള പുൾ റിക്വസ്റ്റ് ഘട്ടത്തിലെ `token` ഇൻപുട്ട് മാത്രം ഇതിലേക്ക് മാറ്റുക `${{ steps.generate_token.outputs.token }}`. එහි വിജയ വ്യവസ്ഥ, ബ്രാഞ്ച്, PR ഉള്ളടക്കം, `add-paths` എന്നിവ മാറ്റമില്ലാതെ നിലനിർത്തുക. ഡിഫോൾട്ടായി ടോക്കണിന്റെ പരിധി നിലവിലെ ശേഖരത്തിൽ മാത്രമാണ്. README ടെംപ്ലേറ്റിനു പകരം സാധാരണ സജ്ജീകരണം ക്രമീകരിക്കുമ്പോൾ, മുകളിലുള്ള `if` ഒഴിവാക്കുക: ആ വർക്ക്ഫ്ലോ ഡിഫോൾട്ട് വിജയ വ്യവസ്ഥ ഉപയോഗിക്കുന്നതിനാൽ, വിവർത്തനവും അവലോകനവും വിജയിച്ചാൽ മാത്രമേ ടോക്കൺ സൃഷ്ടിക്കലും PR സൃഷ്ടിക്കലും നടക്കൂ.

ഔദ്യോഗിക [create-github-app-token Action](https://github.com/actions/create-github-app-token/tree/v2) ൽ ഇൻസ്റ്റലേഷനും ടോക്കൺ അനുമതികളും കാണുക.

## റണ്ണർ പരിധികൾ

GitHub-ഹോസ്റ്റഡ് റണ്ണറുകൾക്ക് പരമാവധി ജോലി ദൈർഘ്യമുണ്ട്. വലിയ ശേഖരങ്ങൾക്കോ നിരവധി ലക്ഷ്യഭാഷകൾക്കോ ആ പരിധി കവിയാം.

വലിയ വിവർത്തന ജോലിഭാരങ്ങൾക്ക്:

- ഓരോ റണ്ണിലും കുറച്ച് ഭാഷകൾ മാത്രം വിവർത്തനം ചെയ്യുക.
- പോലുള്ള ഉള്ളടക്ക ഫ്ലാഗുകൾ ഉപയോഗിക്കുക `-md`, `-nb`, അല്ലെങ്കിൽ `-img`.
- ശേഖരത്തിന്റെ വലുപ്പമോ മോഡൽ ലേറ്റൻസിയോ കാരണം ഹോസ്റ്റഡ് റണ്ണറുകൾ വിശ്വസനീയമല്ലെങ്കിൽ, സ്വയം ഹോസ്റ്റ് ചെയ്ത റണ്ണർ ഉപയോഗിക്കുക.

## CI-യിലെ അവലോകനം

ഉപയോഗിക്കുക `co-op-review` LLM അല്ലെങ്കിൽ Vision പ്രൊവൈഡറുകളെ വിളിക്കാതെ, ഒരു പുൾ റിക്വസ്റ്റിൽ സൃഷ്ടിച്ച വിവർത്തനങ്ങൾ സാധൂകരിക്കേണ്ടപ്പോൾ.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` ഒരു ബീറ്റാ നിർണയാത്മക അവലോകന കമാൻഡാണ്. ഇതിന്റെ പരിശോധനകളും ഔട്ട്പുട്ട് സ്കീമയും മാറിയേക്കാം; എന്നാൽ ഇത് ഫയലുകൾ എഴുതുകയോ മോഡൽ പ്രൊവൈഡർമാരെ വിളിക്കുകയോ ചെയ്യാത്തതിനാൽ CI-യിൽ സുരക്ഷിതമായി ഉപയോഗിക്കാനാണ് രൂപകൽപ്പന ചെയ്തിരിക്കുന്നത്.
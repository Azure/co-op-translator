# GitHub Actions

ប្រើ GitHub Actions នៅពេលអ្នកចង់ឱ្យឃ្លាំងបកប្រែឯកសារដែលបានផ្លាស់ប្តូរដោយស្វ័យប្រវត្តិ ហើយបើក pull request ដែលមានលទ្ធផលបកប្រែដែលបានបង្កើត។

ចាប់ផ្តើមជាមួយការរៀបចំ `GITHUB_TOKEN` ស្តង់ដារ រួមទាំងសម្រាប់ឃ្លាំងរបស់ស្ថាប័នដែលគោលការណ៍អនុញ្ញាត។ សូមមើល [ការរៀបចំ GitHub App](#github-app-setup) នៅពេលស្ថាប័នរបស់អ្នកតម្រូវឱ្យប្រើអត្តសញ្ញាណ App ឬអ្នកត្រូវការឱ្យដំណើរការលំហូរការងារបន្តដោយស្វ័យប្រវត្តិ។

**ការកែសម្រួលដោយមនុស្ស:** លំហូរការងារទាំងនេះបកប្រែឯកសារប្រភពដែលបានផ្លាស់ប្តូរឡើងវិញទាំងស្រុង ហើយអាចសរសេរជំនួសអត្ថបទដែលបានកែសម្រួលនៅក្នុងការបកប្រែរបស់វា។ សូមពិនិត្យ PR នីមួយៗមុនពេលបញ្ចូល។ ការរក្សាទុកការកែសម្រួលដែលបានទទួលយកនៅកម្រិតប្លុក Markdown តម្រូវឱ្យមានការរួមបញ្ចូលផ្ទាល់ខ្លួនជាមួយ [អ្នកផ្តល់ស្ថានភាពការបកប្រែ Python API](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## PR បកប្រែ README ដំបូងរបស់អ្នក

ចាប់ផ្តើមដោយឯកសារ root `README.md` មួយ និងភាសាគោលដៅមួយ។ លំហូរការងារនេះបកប្រែតែ Markdown ប៉ុណ្ណោះ ដូច្នេះមិនត្រូវការ Azure AI Vision ទេ។

1. ចម្លង [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([មើលគំរូនៅលើ GitHub](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) ទៅកាន់ `.github/workflows/translate-readme.yml` ឃ្លាំងដែលអ្នកចង់បកប្រែ ហើយ commit វាទៅកាន់ branch លំនាំដើមរបស់ឃ្លាំងនោះ។ គំរូនេះប្រើ Root Action នៅក្នុង `Azure/co-op-translator@main`ដែលដំឡើង CLI ពីប្រភព ref ដូចគ្នា។ សូម pin commit ដែលបានពិនិត្យរួច ដើម្បីឱ្យការដំណើរការអាចធ្វើឡើងវិញបាន។
2. បើក **Actions > Translate README > Run workflow**, ជ្រើសរើសភាសា ហើយទុក **មើលជាមុនប៉ុណ្ណោះ** ឱ្យបានធីក។ ពិនិត្យការប៉ាន់ស្មានចំនួន token នៅជំហានមើលជាមុន។ ការមើលជាមុនមិនហៅអ្នកផ្តល់សេវាម៉ូដែល មិនសរសេរការបកប្រែ និងមិនបង្កើត PR ទេ។
3. បន្ថែម secrets សម្រាប់អ្នកផ្តល់សេវា [បកប្រែអត្ថបទ](#prerequisites)ហើយបើក **អនុញ្ញាតឱ្យ GitHub Actions បង្កើត និងអនុម័ត pull request** នៅក្រោម **Settings > Actions > General**. គំរូនេះស្នើសុំ `contents: write` និង `pull-requests: write` សម្រាប់ job របស់វា; អ្នកមិនចាំបាច់ផ្លាស់ប្តូរសិទ្ធិលំនាំដើមសម្រាប់គ្រប់លំហូរការងារទេ។ ប្រសិនបើគោលការណ៍របស់ស្ថាប័នរារាំងសិទ្ធិទាំងនេះ ឬការកំណត់នេះ សូមសួរអ្នកគ្រប់គ្រងអំពី [GitHub App](#github-app-setup).
4. ដំណើរការលំហូរការងារម្តងទៀតដោយ **មើលជាមុនប៉ុណ្ណោះ** មិនបានធីក។ វាមើលជាមុន បកប្រែ ដំណើរការ `co-op-review --readme-only`ហើយបង្កើត ឬធ្វើបច្ចុប្បន្នភាព PR បកប្រែ តែបន្ទាប់ពីការបកប្រែ និងការពិនិត្យបានជោគជ័យប៉ុណ្ណោះ។ សេចក្ដីសង្ខេបលំហូរការងារមានតំណទៅកាន់ PR។
5. ពិនិត្យអត្ថបទ និងការផ្លាស់ប្តូរឯកសារនៅក្នុង PR បន្ទាប់មកបញ្ចូលវានៅពេលរួចរាល់។ លំហូរការងារមិនបញ្ចូលដោយស្វ័យប្រវត្តិទេ។

PR មានតែ `translations/<language>/README.md` និងឯកសារទិន្នន័យមេតាភាសារបស់វាប៉ុណ្ណោះ។ README ប្រភពនៅដដែល ហើយតំណទៅឯកសារផ្សេងទៀតនៅតែចង្អុលទៅឯកសារប្រភព។ តួ PR រាយបញ្ជីឯកសារដែលបានផ្លាស់ប្តូរ និងលទ្ធផលពិនិត្យរចនាសម្ព័ន្ធ។ ប្រសិនបើការបកប្រែ ឬការពិនិត្យបរាជ័យ សូមពិនិត្យសេចក្ដីសង្ខេបលំហូរការងារ និងកំណត់ហេតុជំហានដែលបរាជ័យ; មិនមាន PR ត្រូវបានបង្កើតទេ។ ប្រសិនបើគ្មានការផ្លាស់ប្តូរ នោះមិនចាំបាច់មាន PR ថ្មីទេ។

**ចំណាំអំពីស្ថាប័ន និង CI:** GitHub App ជាជម្រើស មិនមែនជាលក្ខខណ្ឌតម្រូវសម្រាប់ភាពជាម្ចាស់របស់ស្ថាប័នទេ។ ជាមួយ `GITHUB_TOKEN`, លំហូរការងារ pull request សម្រាប់បើក ធ្វើបច្ចុប្បន្នភាព ឬបើក PR ឡើងវិញ តម្រូវឱ្យអ្នកប្រើដែលមានសិទ្ធិសរសេរជ្រើសរើស **អនុម័តឱ្យដំណើរការលំហូរការងារ**. លំហូរការងារ Push មិនត្រូវបានបង្កឡើងដោយ token នេះទេ។ សម្រាប់ CI បន្តដែលមិនត្រូវការអ្នកបញ្ជា សូមមើល [ការរៀបចំ GitHub App](#github-app-setup) និង [ច្បាប់បង្កលំហូរការងាររបស់ GitHub](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## តម្រូវការជាមុន

មុនពេលបង្កើតលំហូរការងារ សូមកំណត់រចនាសម្ព័ន្ធ secrets សេវា AI ដែលការដំណើរការបកប្រែរបស់អ្នកត្រូវការ។

ការបកប្រែអត្ថបទតម្រូវឱ្យមានអ្នកផ្តល់សេវាម៉ូដែលភាសាមួយ៖

- Azure OpenAI៖ `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI៖ `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, និងជម្រើសបន្ថែម `OPENAI_ORG_ID` និង `OPENAI_BASE_URL`
- Anthropic៖ `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, និងជម្រើសបន្ថែម `ANTHROPIC_BASE_URL`

ការបកប្រែរូបភាពប្រើ GPT-6.1 Terra ជាលំនាំដើម។ [ពិនិត្យជំហានផ្លាស់ប្តូរ](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) មុនពេលធ្វើបច្ចុប្បន្នភាពលំហូរការងារដែលមិនបញ្ជាក់ `CO_OP_TRANSLATOR_VISION_PROVIDER`។ កំណត់អ្នកផ្តល់សេវានៅក្នុង `env` នៃជំហានបកប្រែ ដើម្បីប្តូរវា។

- `azure_document_intelligence` ប្រើ `AZURE_AI_SERVICE_API_KEY` និង `AZURE_AI_SERVICE_ENDPOINT` secrets រួមជាមួយអ្នកផ្តល់សេវាអត្ថបទរបស់អ្នក។
- `azure_openai` (លំនាំដើម) ប្រើ secrets Azure OpenAI ខាងលើ។ កំណត់ `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` សម្រាប់ការដាក់ប្រើ Terra ផ្ទាល់ខ្លួន ដែលដាច់ដោយឡែកពីម៉ូដែលជជែក។
- `azure_computer_vision` ត្រូវបានលែងប្រើ។ Image Analysis 4.0 នឹងឈប់ដំណើរការនៅថ្ងៃទី 25 ខែកញ្ញា ឆ្នាំ 2028។

សូមមើល [ការកំណត់រចនាសម្ព័ន្ធ](configuration.md) និង [ការរៀបចំ Azure AI](azure-ai-setup.md) សម្រាប់ព័ត៌មានលម្អិតអំពីការកំណត់រចនាសម្ព័ន្ធក្នុងមូលដ្ឋាន។

## ការរៀបចំស្តង់ដារ

បន្ទាប់ពីសាកល្បងលំហូរការងារ README សូមប្រើការរៀបចំនេះដើម្បីបកប្រែឯកសារ Markdown របស់ឃ្លាំងទៅជាភាសាជាច្រើន។ វាដំណើរការការពិនិត្យ Markdown មុនពេលបើក PR ហើយមិនត្រូវការ Azure AI Vision ទេ។

### ជំហានទី 1៖ បន្ថែម Secrets របស់ឃ្លាំង

នៅក្នុងឃ្លាំងគោលដៅរបស់អ្នក សូមបើក **Settings** > **Secrets and variables** > **Actions**, បន្ទាប់មកបន្ថែម secrets អ្នកផ្តល់សេវាដែលលំហូរការងាររបស់អ្នកនឹងប្រើ។

![ជ្រើសរើស Actions secrets](../../../docs/assets/github-actions/select-setting-action.png)

### ជំហានទី 2៖ បើកសិទ្ធិលំហូរការងារ

បើក **Settings** > **Actions** > **General**.

នៅក្រោម **សិទ្ធិលំហូរការងារ**:

1. បើក **អនុញ្ញាតឱ្យ GitHub Actions បង្កើត និងអនុម័ត pull request**.
2. រក្សាទុកការកំណត់។

job ខាងក្រោមស្នើសុំ `contents: write` និង `pull-requests: write` យ៉ាងច្បាស់។ ទុកសិទ្ធិលំហូរការងារលំនាំដើមរបស់ឃ្លាំងឱ្យនៅដដែល។ ប្រសិនបើគោលការណ៍របស់ស្ថាប័នរារាំងការបង្កើត PR សូមសួរអ្នកគ្រប់គ្រងអំពី [GitHub App](#github-app-setup).

### ជំហានទី 3៖ បន្ថែមលំហូរការងារ

បង្កើត `.github/workflows/co-op-translator.yml`:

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

ផ្លាស់ប្តូរ `TARGET_LANGUAGES` ទៅជាភាសាដែលគម្រោងរបស់អ្នកត្រូវការ។ ការពិនិត្យប្រើ Python API ដើម្បីពិនិត្យតែ Markdown ប៉ុណ្ណោះ ដូចគ្នានឹងជំហានបកប្រែ។ កំហុសក្នុងការបកប្រែ ឬការពិនិត្យនឹងបញ្ឈប់ job មុនពេលបង្កើត PR។ លំហូរការងារមិនបញ្ចូល PR ដោយស្វ័យប្រវត្តិទេ។ សម្រាប់ឃ្លាំងធំៗ សូមបន្ថែម `paths:` filter នៅក្រោម `on.push` ដើម្បីឱ្យលំហូរការងារដំណើរការតែនៅពេលឯកសារបានផ្លាស់ប្តូរប៉ុណ្ណោះ។

### ជាជម្រើស៖ notebooks និងរូបភាព

សម្រាប់ notebooks សូមបន្ថែម `-nb` ទៅកាន់ពាក្យបញ្ជាបកប្រែ ហើយកំណត់ `notebook=True` នៅក្នុងជំហានពិនិត្យ។ សម្រាប់អត្ថបទក្នុងរូបភាព សូមបញ្ជាក់ [ឧបករណ៍ជ្រើសរើសអ្នកផ្តល់សេវា និង secrets ដែលត្រូវការ](#prerequisites) នៅក្នុង `env`នៃជំហានបកប្រែ បន្ថែម `-img` ទៅកាន់ពាក្យបញ្ជា ហើយបន្ថែម `translated_images/` ទៅកាន់ `add-paths`របស់ជំហាន PR។ សូមពិនិត្យរូបភាពដែលបានបកប្រែដោយមើលផ្ទាល់; ការពិនិត្យដែលអាចកំណត់លទ្ធផលដដែលៗបាន មិនបញ្ជាក់ភាពត្រឹមត្រូវនៃអត្ថបទក្នុងរូបភាព ឬភាពត្រឹមត្រូវផ្នែកភាសាទេ។

## ការរៀបចំ GitHub App

ប្រើ GitHub App ដែលបានអនុម័ត នៅពេលស្ថាប័នរបស់អ្នកតម្រូវឱ្យមានអត្តសញ្ញាណ App ឬនៅពេល PR ដែលបានបង្កើតត្រូវបង្ក CI បន្ត ដោយមិនចាំបាច់មានជំហាន `GITHUB_TOKEN` អនុម័ត។ App មិនអាចរំលងគោលការណ៍របស់ស្ថាប័នបានទេ; អ្នកគ្រប់គ្រងនៅតែគ្រប់គ្រងការដំឡើង និងសិទ្ធិរបស់វា។

### ជំហានទី 1៖ បង្កើត ឬដំឡើង GitHub App

ប្រើ App ដែលស្ថាប័នបានផ្តល់ឱ្យដែលមានស្រាប់ ប្រសិនបើមាន ឬបង្កើត App មួយដែលមានសិទ្ធិអាន/និងសរសេរទៅកាន់ **Contents** និង **Pull requests**. ដំឡើងវានៅលើឃ្លាំងគោលដៅ ដោយទទួលការអនុម័តពីស្ថាប័នតាមតម្រូវការ។

កត់ត្រា៖

- លេខសម្គាល់ App
- មាតិកា private key

រក្សាទុកវាជា secrets របស់ឃ្លាំង៖

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### ជំហានទី 2៖ បង្កើត App Token

បន្ថែមជំហាននេះភ្លាមៗមុនជំហាន pull request ដែលមានស្រាប់។ សម្រាប់គំរូ README សូមប្រើលក្ខខណ្ឌជោគជ័យដូចគ្នា ដើម្បីកុំឱ្យការមើលជាមុន និងការបកប្រែដែលបរាជ័យស្នើសុំ App token៖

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

បន្ទាប់មកប្តូរតែ `token` របស់ជំហាន pull request ដែលមានស្រាប់ទៅជា `${{ steps.generate_token.outputs.token }}`។ ទុកលក្ខខណ្ឌជោគជ័យ branch តួ PR និង `add-paths` ឱ្យនៅដដែល។ តាមលំនាំដើម token មានសិទ្ធិតែក្នុងឃ្លាំងបច្ចុប្បន្នប៉ុណ្ណោះ។ នៅពេលកែសម្រួលការរៀបចំស្តង់ដារ ជំនួសឱ្យគំរូ README សូមលុប `if` ខាងលើចេញ៖ លំហូរការងារនោះប្រើលក្ខខណ្ឌជោគជ័យលំនាំដើម ដូច្នេះការបង្កើត token និង PR ដំណើរការតែបន្ទាប់ពីការបកប្រែ និងការពិនិត្យបានជោគជ័យប៉ុណ្ណោះ។

សូមមើល [Action create-github-app-token ផ្លូវការ](https://github.com/actions/create-github-app-token/tree/v2) សម្រាប់ការដំឡើង និងសិទ្ធិ token។

## ដែនកំណត់ Runner

runner ដែល GitHub បង្ហោះមានរយៈពេលដំណើរការ job អតិបរមា។ ឃ្លាំងធំៗ ឬភាសាគោលដៅច្រើនអាចលើសដែនកំណត់នេះ។

សម្រាប់បន្ទុកការងារបកប្រែធំៗ៖

- បកប្រែភាសាតិចជាងមុនក្នុងមួយដំណើរការ។
- ប្រើ flags មាតិកាដូចជា `-md`, `-nb`, ឬ `-img`.
- ប្រើ runner ដែលបង្ហោះដោយខ្លួនឯង នៅពេលទំហំឃ្លាំង ឬភាពយឺតយ៉ាវរបស់ម៉ូដែលធ្វើឱ្យ runner ដែលបង្ហោះមិនអាចទុកចិត្តបាន។

## ពិនិត្យក្នុង CI

ប្រើ `co-op-review` នៅពេល pull request គួរតែផ្ទៀងផ្ទាត់ការបកប្រែដែលបានបង្កើត ដោយមិនហៅអ្នកផ្តល់សេវា LLM ឬ Vision។

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` គឺជាពាក្យបញ្ជាពិនិត្យកំណែបេតាដែលមានលទ្ធផលកំណត់ជាក់លាក់។ ការត្រួតពិនិត្យ និងគ្រោងការណ៍លទ្ធផលរបស់វាអាចផ្លាស់ប្តូរ ប៉ុន្តែវាត្រូវបានរចនាឱ្យមានសុវត្ថិភាពសម្រាប់ CI ព្រោះវាមិនសរសេរឯកសារ ឬហៅអ្នកផ្តល់សេវាម៉ូដែលទេ។
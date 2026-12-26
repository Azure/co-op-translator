# GitHub Actions

ပြောင်းလဲထားသော documentation ကို repository တစ်ခုက အလိုအလျောက် ဘာသာပြန်ပြီး ထုတ်လုပ်ထားသောရလဒ်များနှင့်အတူ pull request တစ်ခုဖွင့်စေလိုပါက GitHub Actions ကို အသုံးပြုပါ။

ပုံမှန် `GITHUB_TOKEN` တပ်ဆင်မှုဖြင့် စတင်ပါ။ မူဝါဒက ခွင့်ပြုသည့် organization repository များအတွက်လည်း အလားတူဖြစ်သည်။ [GitHub App Setup](#github-app-setup) သင့် organization က App identity ကို လိုအပ်သည့်အခါ သို့မဟုတ် အောက်ဆင့် workflow များကို အလိုအလျောက် လုပ်ဆောင်စေလိုသည့်အခါတွင်

**လူက တည်းဖြတ်ထားသောအကြောင်းအရာ:** ဤ workflow များသည် ပြောင်းလဲထားသော source ဖိုင်များကို အပြည့်အဝ ပြန်လည်ဘာသာပြန်ပြီး ဘာသာပြန်ထားသည့်ဖိုင်များတွင် တည်းဖြတ်ထားသော စကားလုံးအသုံးအနှုန်းများကို အစားထိုးနိုင်သည်။ ပေါင်းမထည့်မီ PR တစ်ခုစီကို စစ်ဆေးပါ။ လက်ခံပြီးသော ပြင်ဆင်ချက်များကို Markdown block အဆင့်တွင် ထိန်းသိမ်းရန် [Python API translation state provider](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## သင်၏ ပထမဆုံး README ဘာသာပြန် PR

root `README.md` တစ်ခုနှင့် target language တစ်ခုဖြင့် စတင်ပါ။ ဤ workflow သည် Markdown ကိုသာ ဘာသာပြန်သောကြောင့် Azure AI Vision မလိုအပ်ပါ။

1. ကူးယူပါ [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([GitHub ရှိ template ကို ကြည့်ရန်](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) ထဲသို့ `.github/workflows/translate-readme.yml` ဘာသာပြန်လိုသည့် repository တွင် ထည့်ပြီး ထို repository ၏ default branch သို့ commit လုပ်ပါ။ ဤ template သည် CLI ကို တူညီသော source ref မှ ထည့်သွင်းပေးသော `Azure/co-op-translator@main`ရှိ root Action ကို အသုံးပြုသည်။ ပြန်လည်ထုတ်လုပ်နိုင်သော လုပ်ဆောင်မှုများအတွက် စစ်ဆေးအတည်ပြုထားသော commit ကို pin လုပ်ပါ။
2. ဖွင့်ပါ **Actions > Translate README > Run workflow**, ဘာသာစကားတစ်ခုကို ရွေးချယ်ပြီး **အစမ်းကြည့်ရန်သာ** ကို အမှန်ခြစ်ထားပါ။ အစမ်းကြည့်ရှုမှုအဆင့်တွင် ခန့်မှန်း token ပမာဏကို စစ်ဆေးပါ။ အစမ်းကြည့်ရှုမှုသည် model provider များကို မခေါ်ဆိုပါ၊ ဘာသာပြန်ချက်များကို မရေးသားပါ၊ PR တစ်ခုကိုလည်း မဖန်တီးပါ။
3. တစ်ခုအတွက် secrets များကို ထည့်ပါ [စာသားဘာသာပြန် provider](#prerequisites)နှင့် ဖွင့်ပါ **GitHub Actions ကို pull request များ ဖန်တီးရန်နှင့် အတည်ပြုရန် ခွင့်ပြုပါ** အောက်ရှိ **Settings > Actions > General**. ဤ template သည် ၎င်း၏ job အတွက် `contents: write` နှင့် `pull-requests: write` ကို တောင်းဆိုသည်။ workflow တိုင်းအတွက် default permissions ကို ပြောင်းလဲရန် မလိုပါ။ organization မူဝါဒက ဤ permissions သို့မဟုတ် setting ကို ပိတ်ပင်ထားပါက အတည်ပြုထားသော [GitHub App](#github-app-setup).
4. ဖြင့် workflow ကို ထပ်မံလုပ်ဆောင်ပါ **အစမ်းကြည့်ရန်သာ** ကို အမှန်ခြစ်ဖြုတ်ပါ။ ၎င်းသည် အစမ်းကြည့်ရှုပြီး ဘာသာပြန်ကာ `co-op-review --readme-only`ကို လုပ်ဆောင်ပြီး၊ ဘာသာပြန်ခြင်းနှင့် စစ်ဆေးခြင်း အောင်မြင်မှသာ ဘာသာပြန် PR တစ်ခုကို ဖန်တီးခြင်း သို့မဟုတ် အပ်ဒိတ်လုပ်ခြင်း ပြုလုပ်သည်။ workflow အနှစ်ချုပ်တွင် PR သို့ လင့်ခ်ပါရှိသည်။
5. PR ရှိ စကားလုံးအသုံးအနှုန်းနှင့် ဖိုင်ပြောင်းလဲမှုများကို စစ်ဆေးပြီး အဆင်သင့်ဖြစ်သည့်အခါ ပေါင်းထည့်ပါ။ workflow သည် အလိုအလျောက် ပေါင်းထည့်မည်မဟုတ်ပါ။

PR တွင် အောက်ပါတို့သာ ပါဝင်သည် `translations/<language>/README.md` နှင့် ၎င်း၏ ဘာသာစကား metadata ဖိုင်။ မူရင်း README သည် မပြောင်းလဲဘဲ ကျန်ရှိပြီး အခြားစာရွက်စာတမ်းများသို့ လင့်ခ်များသည် မူရင်းစာရွက်စာတမ်းများကို ဆက်လက်ညွှန်းသည်။ PR body တွင် ပြောင်းလဲထားသောဖိုင်များနှင့် ဖွဲ့စည်းပုံဆိုင်ရာ စစ်ဆေးမှုရလဒ်များကို ဖော်ပြထားသည်။ ဘာသာပြန်ခြင်း သို့မဟုတ် စစ်ဆေးခြင်း မအောင်မြင်ပါက workflow အနှစ်ချုပ်နှင့် မအောင်မြင်သော အဆင့်၏ log များကို စစ်ဆေးပါ။ PR ကို ဖန်တီးမည်မဟုတ်ပါ။ ပြောင်းလဲမှုမရှိပါက PR အသစ် မလိုအပ်ပါ။

**Organization နှင့် CI ဆိုင်ရာ မှတ်ချက်:** GitHub App သည် ရွေးချယ်နိုင်သည့်အရာဖြစ်ပြီး organization ပိုင်ဆိုင်မှုအတွက် မဖြစ်မနေလိုအပ်ချက် မဟုတ်ပါ။ `GITHUB_TOKEN`ဖြင့် PR ဖွင့်ခြင်း၊ အပ်ဒိတ်လုပ်ခြင်း သို့မဟုတ် ပြန်ဖွင့်ခြင်းအတွက် pull-request workflow များတွင် write access ရှိသော အသုံးပြုသူတစ်ဦးက **workflow များ လုပ်ဆောင်ရန် အတည်ပြုပါ**. Push workflow များကို ဤ token ဖြင့် အစပျိုး၍မရပါ။ လူမပါဘဲ အောက်ဆင့် CI လုပ်ဆောင်စေရန် [GitHub App Setup](#github-app-setup) နှင့် GitHub ၏ [workflow အစပျိုးခြင်းဆိုင်ရာ စည်းမျဉ်းများ](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## လိုအပ်ချက်များ

workflow မဖန်တီးမီ ဘာသာပြန်လုပ်ဆောင်မှုအတွက် လိုအပ်သော AI service secrets များကို သတ်မှတ်ပါ။

စာသားဘာသာပြန်ရန် language model provider တစ်ခု လိုအပ်သည်-

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`အပြင် ရွေးချယ်နိုင်သော `OPENAI_ORG_ID` နှင့် `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`အပြင် ရွေးချယ်နိုင်သော `ANTHROPIC_BASE_URL`

ပုံဘာသာပြန်ခြင်းတွင် GPT-6.1 Terra ကို မူလသတ်မှတ်ထားသည်။ [အဆင့်မြှင့်တင်မီ migration အဆင့်များကို](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) ချန်လှပ်ထားသော workflow များအတွက် စစ်ဆေးပါ။ `CO_OP_TRANSLATOR_VISION_PROVIDER`ဘာသာပြန်အဆင့်၏ `env` တွင် provider ကို သတ်မှတ်ပြီး အစားထိုးပါ။

- `azure_document_intelligence` ကို အသုံးပြုပြီး `AZURE_AI_SERVICE_API_KEY` နှင့် `AZURE_AI_SERVICE_ENDPOINT` secrets များကို သင့်စာသား provider နှင့်အတူ အသုံးပြုပါ။
- `azure_openai` (မူလသတ်မှတ်ချက်) သည် အထက်ပါ Azure OpenAI secrets များကို အသုံးပြုသည်။ `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` chat model နှင့် သီးခြားဖြစ်သော စိတ်ကြိုက် Terra deployment အတွက် သတ်မှတ်ပါ။
- `azure_computer_vision` ကို ပယ်ဖျက်ထားသည်။ Image Analysis 4.0 ကို ၂၀၂၈ ခုနှစ် စက်တင်ဘာလ ၂၅ ရက်တွင် ရပ်ဆိုင်းမည်။

အသေးစိတ်ကို ကြည့်ရန် [Configuration](configuration.md) နှင့် [Azure AI Setup](azure-ai-setup.md) တို့တွင် local configuration အသေးစိတ်ကို ကြည့်ပါ။

## ပုံမှန်တပ်ဆင်မှု

README workflow ကို စမ်းသုံးပြီးနောက် repository တစ်ခု၏ Markdown ဖိုင်များကို ဘာသာစကားအများအပြားသို့ ဘာသာပြန်ရန် ဤတပ်ဆင်မှုကို အသုံးပြုပါ။ ၎င်းသည် PR မဖွင့်မီ Markdown စစ်ဆေးမှုကို လုပ်ဆောင်ပြီး Azure AI Vision မလိုအပ်ပါ။

### အဆင့် ၁- Repository Secrets ထည့်ပါ

သင်၏ target repository တွင် **Settings** > **Secrets and variables** > **Actions**, ကို ဖွင့်ပြီး workflow အသုံးပြုမည့် provider secrets များကို ထည့်ပါ။

![Actions secrets ကို ရွေးပါ](../../../docs/assets/github-actions/select-setting-action.png)

### အဆင့် ၂- Workflow Permissions ကို ဖွင့်ပါ

ဖွင့်ပါ **Settings** > **Actions** > **General**.

အောက်တွင် **Workflow permissions**:

1. ကို ဖွင့်ပါ **GitHub Actions ကို pull request များ ဖန်တီးရန်နှင့် အတည်ပြုရန် ခွင့်ပြုပါ**.
2. setting ကို သိမ်းပါ။

အောက်ပါ job သည် `contents: write` နှင့် `pull-requests: write` ကို အတိအလင်း တောင်းဆိုသည်။ repository ၏ မူလ workflow permissions များကို မပြောင်းလဲပါနှင့်။ organization မူဝါဒက PR ဖန်တီးခြင်းကို ပိတ်ပင်ထားပါက အတည်ပြုထားသော [GitHub App](#github-app-setup).

### အဆင့် ၃- Workflow ထည့်ပါ

ဖန်တီးပါ `.github/workflows/co-op-translator.yml`:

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

သင့်ပရောဂျက်လိုအပ်သော ဘာသာစကားများသို့ ပြောင်းပါ။ စစ်ဆေးမှုသည် Python API ကို အသုံးပြုပြီး Markdown ကိုသာ စစ်ဆေးကာ ဘာသာပြန်အဆင့်နှင့် ကိုက်ညီစေသည်။ ဘာသာပြန်ခြင်း သို့မဟုတ် စစ်ဆေးခြင်း အမှားဖြစ်ပါက PR မဖန်တီးမီ job ကို ရပ်တန့်စေသည်။ workflow သည် PR ကို အလိုအလျောက် ပေါင်းထည့်မည်မဟုတ်ပါ။ repository ကြီးများအတွက် `TARGET_LANGUAGES` ကို ထည့်ပါ `paths:` အောက်ရှိ filter တစ်ခု `on.push` စာရွက်စာတမ်းများ ပြောင်းလဲသည့်အခါမှသာ workflow လုပ်ဆောင်စေရန်။

### ရွေးချယ်နိုင်သည်- notebooks နှင့် ပုံများ

notebook များအတွက် `-nb` ကို ဘာသာပြန်အမိန့်ထဲသို့ ထည့်ပြီး စစ်ဆေးမှုအဆင့်တွင် `notebook=True` ကို သတ်မှတ်ပါ။ ပုံထဲရှိ စာသားအတွက် [provider ရွေးгч болон шаардлагатай secrets](#prerequisites) ဘာသာပြန်အဆင့်၏ `env`တွင် ထည့်ပါ၊ `-img` ကို အမိန့်ထဲသို့ ထည့်ပါ၊ ထို့နောက် `translated_images/` ကို PR အဆင့်၏ `add-paths`တွင် ထည့်ပါ။ ဘာသာပြန်ထားသောပုံများကို မျက်မြင်စစ်ဆေးပါ။ အဆုံးအဖြတ်ပေးနိုင်သော စစ်ဆေးမှုသည် ပုံစာသား သို့မဟုတ် ဘာသာစကားတိကျမှုကို အာမမခံပါ။

## GitHub App တပ်ဆင်မှု

သင့် organization က App identity ကို လိုအပ်သည့်အခါ သို့မဟုတ် ထုတ်လုပ်ထားသော PR က အောက်ဆင့် CI ကို အစပျိုးစေရန် လိုအပ်သည့်အခါ အတည်ပြုထားသော GitHub App ကို အသုံးပြုပါ။ `GITHUB_TOKEN` အတည်ပြုမှုအဆင့်မပါဘဲ App တစ်ခုသည် organization မူဝါဒကို ကျော်လွှားပေးမည်မဟုတ်ပါ။ ၎င်း၏ တပ်ဆင်မှုနှင့် permissions များကို administrator များက ဆက်လက်ထိန်းချုပ်သည်။

### အဆင့် ၁- GitHub App ဖန်တီးခြင်း သို့မဟုတ် တပ်ဆင်ခြင်း

ရရှိနိုင်ပါက organization က ပံ့ပိုးထားသော ရှိပြီးသား App ကို အသုံးပြုပါ၊ သို့မဟုတ် read/နှင့် write access ကို **Contents** နှင့် **Pull requests**. တို့တွင် ရှိသည့် App တစ်ခုကို ဖန်တီးပါ။ လိုအပ်သော organization အတည်ပြုချက်များဖြင့် ၎င်းကို target repository တွင် တပ်ဆင်ပါ။

မှတ်တမ်းတင်ပါ-

- App ID
- Private key အကြောင်းအရာ

၎င်းတို့ကို repository secrets အဖြစ် သိမ်းဆည်းပါ-

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### အဆင့် ၂- App Token ထုတ်ပေးပါ

ရှိပြီးသား pull request အဆင့်မတိုင်မီ ချက်ချင်း ဤအဆင့်ကို ထည့်ပါ။ README template အတွက်လည်း အစမ်းကြည့်မှုများနှင့် မအောင်မြင်သော ဘာသာပြန်မှုများတွင် App token မတောင်းဆိုစေရန် တူညီသော success condition ကို အသုံးပြုပါ-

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

ထို့နောက် ရှိပြီးသား pull request အဆင့်၏ `token` input ကိုသာ `${{ steps.generate_token.outputs.token }}`သို့ ပြောင်းပါ။ ၎င်း၏ success condition၊ branch၊ PR body နှင့် `add-paths` ကို မပြောင်းပါနှင့်။ ပုံမှန်အားဖြင့် token ၏ scope သည် လက်ရှိ repository အတွက်သာ ဖြစ်သည်။ README template အစား ပုံမှန်တပ်ဆင်မှုကို ပြင်ဆင်အသုံးပြုပါက အထက်ပါ `if` ကို ချန်လှပ်ပါ။ ထို workflow သည် မူလ success condition ကို အသုံးပြုသောကြောင့် token ဖန်တီးခြင်းနှင့် PR ဖန်တီးခြင်းသည် ဘာသာပြန်ခြင်းနှင့် စစ်ဆေးခြင်း အောင်မြင်ပြီးမှသာ လုပ်ဆောင်သည်။

တပ်ဆင်မှုနှင့် token permissions ဆိုင်ရာ အသေးစိတ်ကို တရားဝင် [create-github-app-token Action](https://github.com/actions/create-github-app-token/tree/v2) တွင် ကြည့်ပါ။

## Runner ကန့်သတ်ချက်များ

GitHub-hosted runner များတွင် job လုပ်ဆောင်ချိန် အများဆုံးကန့်သတ်ချက် ရှိသည်။ repository ကြီးများ သို့မဟုတ် target language များစွာရှိပါက ထိုကန့်သတ်ချက်ကို ကျော်လွန်နိုင်သည်။

ဘာသာပြန်လုပ်ဆောင်မှု ကြီးမားပါက-

- တစ်ကြိမ်လုပ်ဆောင်ရာတွင် ဘာသာစကားနည်းနည်းကိုသာ ဘာသာပြန်ပါ။
- ကဲ့သို့သော content flag များကို အသုံးပြုပါ `-md`, `-nb`သို့မဟုတ် `-img`.
- repository အရွယ်အစား သို့မဟုတ် model တုံ့ပြန်ချိန်ကြောင့် hosted runner များကို အားကိုး၍မရပါက ကိုယ်ပိုင် host လုပ်ထားသော runner ကို အသုံးပြုပါ။

## CI တွင် စစ်ဆေးခြင်း

LLM သို့မဟုတ် Vision provider များကို မခေါ်ဆိုဘဲ ထုတ်လုပ်ထားသော ဘာသာပြန်ချက်များကို pull request က အတည်ပြုစစ်ဆေးရန်လိုပါက `co-op-review` ကို အသုံးပြုပါ။

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` သည် beta အဆင့်ရှိ အဆုံးအဖြတ်ပေးနိုင်သော စစ်ဆေးမှုအမိန့်ဖြစ်သည်။ ၎င်း၏ စစ်ဆေးမှုများနှင့် output schema သည် ပြောင်းလဲနိုင်သော်လည်း ဖိုင်များကို မရေးသားဘဲ model provider များကို မခေါ်ဆိုသောကြောင့် CI တွင် ဘေးကင်းစွာ အသုံးပြုနိုင်ရန် ရည်ရွယ်ထားသည်။
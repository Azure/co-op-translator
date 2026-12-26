# GitHub Actions

மாற்றப்பட்ட ஆவணங்களை ஒரு களஞ்சியம் தானாக மொழிபெயர்த்து, உருவாக்கப்பட்ட வெளியீடுகளுடன் புல் கோரிக்கையைத் திறக்க விரும்பினால் GitHub Actions-ஐப் பயன்படுத்தவும்.

நிலையான `GITHUB_TOKEN` அமைப்பில் தொடங்கவும்; கொள்கை அனுமதிக்கும் நிறுவனக் களஞ்சியங்களுக்கும் இது பொருந்தும். இதைப் பார்க்கவும்: [GitHub App அமைப்பு](#github-app-setup) உங்கள் நிறுவனத்துக்கு App அடையாளம் தேவைப்பட்டாலோ, அடுத்தடுத்த workflow இயக்கங்கள் தானாகத் தொடங்க வேண்டுமென்றாலோ.

**மனிதர் செய்த திருத்தங்கள்:** இந்த workflow-கள் மாற்றப்பட்ட மூலக் கோப்புகளை முழுமையாக மறுமொழிபெயர்த்து, மொழிபெயர்ப்புகளில் திருத்தப்பட்ட சொற்களை மேலெழுதக்கூடும். ஒன்றிணைப்பதற்கு முன் ஒவ்வொரு PR-ஐயும் மதிப்பாய்வு செய்யவும். ஏற்கப்பட்ட திருத்தங்களை Markdown தொகுதி நிலையில் பாதுகாக்க, இதனுடன் தனிப்பயன் ஒருங்கிணைப்பு தேவை: [Python API மொழிபெயர்ப்பு நிலை வழங்குநர்](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## உங்கள் முதல் README மொழிபெயர்ப்பு PR

ஒரு மூல `README.md` மற்றும் ஒரு இலக்கு மொழியுடன் தொடங்கவும். இந்த workflow Markdown-ஐ மட்டுமே மொழிபெயர்ப்பதால், Azure AI Vision தேவையில்லை.

1. நகலெடுக்கவும் [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([GitHub-இல் வார்ப்புருவைப் பார்க்கவும்](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) க்கு `.github/workflows/translate-readme.yml` மொழிபெயர்க்க விரும்பும் களஞ்சியத்தில், அதை அந்தக் களஞ்சியத்தின் இயல்புநிலை கிளையில் commit செய்யவும். இந்த வார்ப்புரு, CLI-ஐ அதே மூல ref-இலிருந்து நிறுவும் மூல Action-ஐப் பயன்படுத்துகிறது `Azure/co-op-translator@main`இல். மீண்டும் உருவாக்கக்கூடிய இயக்கங்களுக்கு மதிப்பாய்வு செய்யப்பட்ட commit-ஐப் பின் செய்யவும்.
2. திறக்கவும் **Actions > Translate README > Run workflow**, ஒரு மொழியைத் தேர்ந்தெடுத்து, **முன்னோட்டம் மட்டும்** என்பதைத் தேர்ந்த நிலையில் வைக்கவும். முன்னோட்டப் படியில் காட்டப்படும் token மதிப்பீட்டை மதிப்பாய்வு செய்யவும். முன்னோட்டம் மாதிரி வழங்குநர்களை அழைக்காது, மொழிபெயர்ப்புகளை எழுதாது அல்லது PR உருவாக்காது.
3. ஒரு [உரை வழங்குநருக்கான](#prerequisites)ரகசியங்களைச் சேர்த்து, **புல் கோரிக்கைகளை உருவாக்கவும் அங்கீகரிக்கவும் GitHub Actions-ஐ அனுமதி** என்பதை **அமைப்புகள் > செயல்பாடுகள் > பொது**. என்பதன் கீழ் இயக்கவும். வார்ப்புரு அதன் பணிக்காக `contents: write` மற்றும் `pull-requests: write` அனுமதிகளைக் கோருகிறது; ஒவ்வொரு workflow-வுக்குமான இயல்புநிலை அனுமதிகளை மாற்ற வேண்டியதில்லை. நிறுவனக் கொள்கை இந்த அனுமதிகளையோ அமைப்பையோ தடுத்தால், அங்கீகரிக்கப்பட்ட [GitHub App](#github-app-setup).
4. உடன் workflow-ஐ மீண்டும் இயக்கவும்; **முன்னோட்டம் மட்டும்** என்பதைத் தேர்வுநீக்கவும். இது முன்னோட்டமிட்டு, மொழிபெயர்த்து, `co-op-review --readme-only`ஐ இயக்கி, மொழிபெயர்ப்பும் மதிப்பாய்வும் வெற்றியடைந்த பின்னரே மொழிபெயர்ப்பு PR-ஐ உருவாக்கும் அல்லது புதுப்பிக்கும். workflow சுருக்கத்தில் PR-க்கான இணைப்பு இருக்கும்.
5. PR-இல் உள்ள சொற்றொடர்களையும் கோப்பு மாற்றங்களையும் மதிப்பாய்வு செய்து, தயாரானதும் ஒன்றிணைக்கவும். workflow தானாக ஒன்றிணைக்காது.

PR-இல் `translations/<language>/README.md` மற்றும் அதன் மொழி metadata கோப்பு மட்டுமே இருக்கும். மூல README மாற்றமின்றி இருக்கும்; பிற ஆவணங்களுக்கான இணைப்புகள் தொடர்ந்து மூல ஆவணங்களையே சுட்டும். PR விவரத்தில் மாற்றப்பட்ட கோப்புகளும் கட்டமைப்பு மதிப்பாய்வு முடிவுகளும் பட்டியலிடப்படும். மொழிபெயர்ப்பு அல்லது மதிப்பாய்வு தோல்வியடைந்தால், workflow சுருக்கத்தையும் தோல்வியடைந்த படியின் பதிவுகளையும் பார்க்கவும்; PR உருவாக்கப்படாது. மாற்றங்கள் இல்லையெனில், புதிய PR தேவையில்லை.

**நிறுவனம் மற்றும் CI குறிப்பு:** GitHub App விருப்பத்தேர்வே தவிர, நிறுவனத்தின் உரிமையால் கட்டாயமாகத் தேவைப்படுவது அல்ல. இதைப் பயன்படுத்தும்போது, `GITHUB_TOKEN`PR-ஐத் திறக்க, புதுப்பிக்க அல்லது மீண்டும் திறக்க வேண்டிய pull-request workflow-களுக்கு, எழுதும் அணுகல் உள்ள பயனர் ஒருவர் **Workflow-களை இயக்க அங்கீகரிக்கவும்**. என்பதைத் தேர்ந்தெடுக்க வேண்டும். இந்த token மூலம் push workflow-கள் தொடங்கப்படாது. கவனிப்பின்றி இயங்கும் அடுத்தடுத்த CI-க்காக, இதைப் பார்க்கவும்: [GitHub App அமைப்பு](#github-app-setup) மற்றும் GitHub-இன் [workflow தொடக்க விதிகள்](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## முன்தேவைகள்

workflow-ஐ உருவாக்குவதற்கு முன், உங்கள் மொழிபெயர்ப்பு இயக்கத்திற்குத் தேவையான AI சேவை ரகசியங்களை அமைக்கவும்.

உரை மொழிபெயர்ப்புக்கு ஒரு மொழி மாதிரி வழங்குநர் தேவை:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`; விருப்பத்தேர்வாக `OPENAI_ORG_ID` மற்றும் `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`; விருப்பத்தேர்வாக `ANTHROPIC_BASE_URL`

பட மொழிபெயர்ப்புக்கு இயல்புநிலையாக GPT-6.1 Terra பயன்படுத்தப்படும். [இடம்பெயர்வு படிகளைப் பார்க்கவும்](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) விடுபட்டுள்ள workflow-களை மேம்படுத்துவதற்கு முன் `CO_OP_TRANSLATOR_VISION_PROVIDER`ஐ அமைக்கவும். அதை மாற்ற, மொழிபெயர்ப்பு படியின் `env` இல் வழங்குநரை அமைக்கவும்.

- `azure_document_intelligence` பயன்படுத்துகிறது `AZURE_AI_SERVICE_API_KEY` மற்றும் `AZURE_AI_SERVICE_ENDPOINT` ரகசியங்களை உங்கள் உரை வழங்குநருடன் சேர்த்துப் பயன்படுத்துகிறது.
- `azure_openai` (இயல்புநிலை) மேலுள்ள Azure OpenAI ரகசியங்களைப் பயன்படுத்துகிறது. அரட்டை மாதிரியிலிருந்து வேறுபட்ட தனிப்பயன் Terra deployment-க்காக `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` ஐ அமைக்கவும்.
- `azure_computer_vision` பயன்பாடு நிறுத்தப்படுகிறது. Image Analysis 4.0, செப்டம்பர் 25, 2028 அன்று ஓய்வுபெறும்.

இதையும் பார்க்கவும்: [உள்ளமைவு](configuration.md) மற்றும் [Azure AI அமைப்பு](azure-ai-setup.md) உள்ளூர் உள்ளமைவு விவரங்களுக்கு.

## நிலையான அமைப்பு

README workflow-ஐ முயற்சித்த பிறகு, ஒரு களஞ்சியத்தின் Markdown கோப்புகளைப் பல மொழிகளில் மொழிபெயர்க்க இந்த அமைப்பைப் பயன்படுத்தவும். PR திறப்பதற்கு முன் இது Markdown மதிப்பாய்வை இயக்கும்; Azure AI Vision தேவையில்லை.

### படி 1: களஞ்சிய ரகசியங்களைச் சேர்க்கவும்

இலக்கு களஞ்சியத்தில், **அமைப்புகள்** > **ரகசியங்கள் மற்றும் மாறிகள்** > **செயல்பாடுகள்**, என்பதைத் திறந்து, workflow பயன்படுத்தும் வழங்குநருக்கான ரகசியங்களைச் சேர்க்கவும்.

![Actions secrets-ஐத் தேர்ந்தெடுக்கவும்](../../../docs/assets/github-actions/select-setting-action.png)

### படி 2: Workflow அனுமதிகளை இயக்கவும்

திறக்கவும் **அமைப்புகள்** > **செயல்பாடுகள்** > **பொது**.

என்பதன் கீழ் **Workflow அனுமதிகள்**:

1. இயக்கவும் **புல் கோரிக்கைகளை உருவாக்கவும் அங்கீகரிக்கவும் GitHub Actions-ஐ அனுமதி**.
2. அமைப்பைச் சேமிக்கவும்.

கீழே உள்ள பணி வெளிப்படையாக `contents: write` மற்றும் `pull-requests: write` ஆகியவற்றைக் கோருகிறது. களஞ்சியத்தின் இயல்புநிலை workflow அனுமதிகளை மாற்றாமல் வைக்கவும். நிறுவனக் கொள்கை PR உருவாக்கத்தைத் தடுத்தால், அங்கீகரிக்கப்பட்ட [GitHub App](#github-app-setup).

### படி 3: Workflow-ஐச் சேர்க்கவும்

உருவாக்கவும் `.github/workflows/co-op-translator.yml`:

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

உங்கள் திட்டத்திற்குத் தேவையான மொழிகளுக்கு மாற்றவும். மதிப்பாய்வு, மொழிபெயர்ப்புப் படியுடன் ஒத்தவாறு Markdown-ஐ மட்டும் சரிபார்க்க Python API-ஐப் பயன்படுத்துகிறது. மொழிபெயர்ப்பு அல்லது மதிப்பாய்வில் பிழை ஏற்பட்டால், PR உருவாக்கப்படுவதற்கு முன் பணி நிறுத்தப்படும். workflow PR-ஐத் தானாக ஒன்றிணைக்காது. பெரிய களஞ்சியங்களுக்கு, `TARGET_LANGUAGES` ஒன்றைச் சேர்க்கவும். `paths:` என்பதன் கீழ் வடிப்பானைச் சேர்த்து, ஆவணங்கள் மாறும்போது மட்டுமே workflow இயங்குமாறு செய்யவும். `on.push` இல்

### விருப்பத்தேர்வு: நோட்புக்குகள் மற்றும் படங்கள்

நோட்புக்குகளுக்கு, மொழிபெயர்ப்பு கட்டளையில் `-nb` ஐச் சேர்த்து, மதிப்பாய்வுப் படியில் `notebook=True` ஐ அமைக்கவும். படங்களில் உள்ள உரைக்கு, மொழிபெயர்ப்புப் படியின் [வழங்குநர் தேர்வையும் தேவையான ரகசியங்களையும்](#prerequisites) இல் வழங்கி, `env`ஐச் சேர்க்கவும் `-img` கட்டளையில், மேலும் PR படியின் `translated_images/` இல் `add-paths`ஐச் சேர்க்கவும். மொழிபெயர்க்கப்பட்ட படங்களை கண்ணால் மதிப்பாய்வு செய்யவும்; தீர்மானகரமான மதிப்பாய்வு பட உரையையோ மொழியியல் துல்லியத்தையோ சான்றளிக்காது.

## GitHub App அமைப்பு

உங்கள் நிறுவனத்துக்கு App அடையாளம் தேவைப்பட்டாலோ, உருவாக்கப்பட்ட PR அடுத்தடுத்த CI-ஐத் தொடங்க வேண்டுமென்றாலோ, அங்கீகரிக்கப்பட்ட GitHub App-ஐப் பயன்படுத்தவும்; இதற்கு `GITHUB_TOKEN` அங்கீகாரப் படி தேவையில்லை. App நிறுவனக் கொள்கையை மீறாது; அதன் நிறுவலையும் அனுமதிகளையும் நிர்வாகிகள் தொடர்ந்து கட்டுப்படுத்துவார்கள்.

### படி 1: GitHub App-ஐ உருவாக்கவும் அல்லது நிறுவவும்

கிடைக்கும்போது, நிறுவனத்தால் வழங்கப்பட்ட App-ஐப் பயன்படுத்தவும்; இல்லையெனில் படிக்கும்/மற்றும் எழுதும் அணுகலை **உள்ளடக்கங்கள்** மற்றும் **புல் கோரிக்கைகள்**. ஆகியவற்றுக்கு வழங்கி App-ஐ உருவாக்கவும். தேவையான நிறுவன ஒப்புதலுடன் அதை இலக்கு களஞ்சியத்தில் நிறுவவும்.

பதிவுசெய்யவும்:

- App ID
- தனிப்பட்ட விசையின் உள்ளடக்கம்

அவற்றை களஞ்சிய ரகசியங்களாகச் சேமிக்கவும்:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### படி 2: App token-ஐ உருவாக்கவும்

ஏற்கனவே உள்ள pull request படிக்கு உடனடியாக முன் இந்தப் படியைச் சேர்க்கவும். README வார்ப்புருவுக்கு, முன்னோட்டங்களும் தோல்வியடைந்த மொழிபெயர்ப்புகளும் App token-ஐக் கோராதபடி அதே வெற்றிநிபந்தனையைப் பயன்படுத்தவும்:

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

பிறகு, ஏற்கனவே உள்ள pull request படியின் `token` உள்ளீட்டை மட்டும் `${{ steps.generate_token.outputs.token }}`ஆக மாற்றவும். அதன் வெற்றிநிபந்தனை, கிளை, PR விவரம் மற்றும் `add-paths` ஆகியவற்றை மாற்றாமல் வைக்கவும். இயல்பாகவே token தற்போதைய களஞ்சியத்துக்கு மட்டுமே வரையறுக்கப்படும். README வார்ப்புருவுக்குப் பதிலாக நிலையான அமைப்பை மாற்றிப் பயன்படுத்தும்போது, மேலுள்ள `if` ஐ விடுவிக்கவும்: அந்த workflow இயல்புநிலை வெற்றிநிபந்தனையைப் பயன்படுத்துவதால், மொழிபெயர்ப்பும் மதிப்பாய்வும் வெற்றியடைந்த பின்னரே token உருவாக்கமும் PR உருவாக்கமும் நடைபெறும்.

நிறுவல் மற்றும் token அனுமதிகள் குறித்த விவரங்களுக்கு, அதிகாரப்பூர்வமான [create-github-app-token Action](https://github.com/actions/create-github-app-token/tree/v2) ஐப் பார்க்கவும்.

## Runner வரம்புகள்

GitHub வழங்கும் runner-களுக்கு அதிகபட்ச பணி நேர வரம்பு உண்டு. பெரிய களஞ்சியங்கள் அல்லது பல இலக்கு மொழிகள் அந்த வரம்பை மீறக்கூடும்.

பெரிய மொழிபெயர்ப்புப் பணிகளுக்கு:

- ஒவ்வொரு இயக்கத்திலும் குறைவான மொழிகளை மொழிபெயர்க்கவும்.
- போன்ற உள்ளடக்கக் கொடிகளைப் பயன்படுத்தவும் `-md`, `-nb`அல்லது `-img`.
- களஞ்சியத்தின் அளவு அல்லது மாதிரி தாமதம் காரணமாக வழங்கப்பட்ட runner-கள் நம்பகமற்றதாக இருந்தால், சுயமாக வழங்கப்படும் runner-ஐப் பயன்படுத்தவும்.

## CI-இல் மதிப்பாய்வு

LLM அல்லது Vision வழங்குநர்களை அழைக்காமல், உருவாக்கப்பட்ட மொழிபெயர்ப்புகளை pull request சரிபார்க்க வேண்டுமெனில் `co-op-review` ஐப் பயன்படுத்தவும்.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` பீட்டா நிலையில் உள்ள தீர்மானகரமான மதிப்பாய்வு கட்டளை. இதன் சரிபார்ப்புகளும் வெளியீட்டுத் திட்டவடிவமும் மாறக்கூடும்; இருப்பினும், இது கோப்புகளை எழுதவோ மாதிரி வழங்குநர்களை அழைக்கவோ செய்யாததால் CI-இல் பாதுகாப்பாகப் பயன்படுத்தும் வகையில் வடிவமைக்கப்பட்டுள்ளது.
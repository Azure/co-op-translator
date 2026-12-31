# GitHub Actions

बदललेले दस्तऐवज आपोआप भाषांतरित करून तयार झालेले आउटपुट असलेली पुल रिक्वेस्ट उघडायची असल्यास GitHub Actions वापरा.

मानक `GITHUB_TOKEN` सेटअपपासून सुरुवात करा; धोरण परवानगी देत असल्यास संस्थेच्या रिपॉझिटरींसाठीही. पहा [GitHub App सेटअप](#github-app-setup) जेव्हा तुमच्या संस्थेला App ओळख आवश्यक असते किंवा तुम्हाला आपोआप downstream workflow चालवायचे असतात.

**मानवी संपादने:** या workflows बदललेल्या स्रोत फाइल्सचे पूर्णपणे पुन्हा भाषांतर करतात आणि त्यांच्या भाषांतरांमध्ये केलेले शब्दांकन बदल अधिलिखित करू शकतात. प्रत्येक PR विलीन करण्यापूर्वी त्याचे पुनरावलोकन करा. स्वीकारलेल्या संपादनांचे Markdown ब्लॉक-स्तरीय जतन करण्यासाठी [Python API translation state provider](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## तुमची पहिली README भाषांतर PR

एका रूट `README.md` आणि एका लक्ष्य भाषेपासून सुरुवात करा. हे workflow फक्त Markdown चे भाषांतर करते, त्यामुळे Azure AI Vision आवश्यक नाही.

1. प्रत [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([GitHub वरील टेम्पलेट पहा](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) मध्ये `.github/workflows/translate-readme.yml` तुम्हाला भाषांतर करायचे असलेल्या रिपॉझिटरीत, आणि ते त्या रिपॉझिटरीच्या डीफॉल्ट शाखेत कमिट करा. हे टेम्पलेट मधील रूट Action वापरते `Azure/co-op-translator@main`, जे त्याच स्रोत ref मधून CLI इन्स्टॉल करते. पुनरुत्पादनीय runs साठी पुनरावलोकन केलेला commit पिन करा.
2. उघडा **Actions > README भाषांतरित करा > Workflow चालवा**, भाषा निवडा आणि **फक्त पूर्वावलोकन** निवडलेलेच ठेवा. पूर्वावलोकन टप्प्यातील टोकन अंदाज तपासा. पूर्वावलोकनात model provider शी संपर्क होत नाही, भाषांतरे लिहिली जात नाहीत किंवा PR तयार होत नाही.
3. एका [मजकूर provider](#prerequisites)साठी secrets जोडा आणि **GitHub Actions ला पुल रिक्वेस्ट तयार करण्याची आणि मंजूर करण्याची परवानगी द्या** खाली **Settings > Actions > General**. टेम्पलेट त्याच्या job साठी `contents: write` आणि `pull-requests: write` ची विनंती करते; प्रत्येक workflow साठी डीफॉल्ट परवानग्या बदलण्याची गरज नाही. संस्थेचे धोरण या परवानग्या किंवा या सेटिंगला प्रतिबंधित करत असल्यास, मंजूर [GitHub App](#github-app-setup).
4. Workflow पुन्हा चालवा आणि **फक्त पूर्वावलोकन** निवडलेले नसल्याची खात्री करा. ते पूर्वावलोकन करते, भाषांतर करते, `co-op-review --readme-only`चालवते आणि भाषांतर व पुनरावलोकन यशस्वी झाल्यानंतरच भाषांतर PR तयार करते किंवा अपडेट करते. Workflow सारांशात PR ची लिंक असते.
5. PR मधील शब्दांकन आणि फाइल बदल तपासा, आणि तयार झाल्यावर विलीन करा. Workflow आपोआप विलीन करत नाही.

PR मध्ये फक्त `translations/<language>/README.md` आणि त्याची भाषा मेटाडेटा फाइल असते. स्रोत README अपरिवर्तित राहते आणि इतर दस्तऐवजांच्या लिंक स्रोत दस्तऐवजांकडेच निर्देश करतात. PR च्या मुख्य मजकुरात बदललेल्या फाइल्स आणि संरचनात्मक पुनरावलोकनाचे परिणाम दिलेले असतात. भाषांतर किंवा पुनरावलोकन अयशस्वी झाल्यास, workflow सारांश आणि अयशस्वी टप्प्याचे लॉग तपासा; PR तयार होत नाही. कोणतेही बदल नसल्यास, नवीन PR आवश्यक नाही.

**संस्था आणि CI संबंधी सूचना:** GitHub App पर्यायी आहे; संस्थेची मालकी असल्यामुळे ती आवश्यक ठरत नाही. वापरताना `GITHUB_TOKEN`, PR उघडण्यासाठी, अपडेट करण्यासाठी किंवा पुन्हा उघडण्यासाठीचे pull-request workflows निवडण्यासाठी write access असलेला वापरकर्ता आवश्यक असतो **Workflows चालवण्यास मंजुरी द्या**. या token मुळे push workflows सुरू होत नाहीत. मानवी हस्तक्षेपाशिवाय downstream CI चालवण्यासाठी पहा [GitHub App सेटअप](#github-app-setup) आणि GitHub चे [workflow सुरू होण्याचे नियम](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## पूर्वतयारी

Workflow तयार करण्यापूर्वी, तुमच्या भाषांतर run साठी आवश्यक AI सेवा secrets कॉन्फिगर करा.

मजकूर भाषांतरासाठी एका language model provider ची आवश्यकता आहे:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, तसेच पर्यायी `OPENAI_ORG_ID` आणि `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, तसेच पर्यायी `ANTHROPIC_BASE_URL`

प्रतिमा भाषांतरासाठी डीफॉल्ट GPT-6.1 Terra वापरले जाते. [Workflow अपग्रेड करण्यापूर्वी स्थलांतराच्या पायऱ्या तपासा](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) ज्यात `CO_OP_TRANSLATOR_VISION_PROVIDER`नाही. भाषांतर टप्प्यातील `env` मध्ये provider सेट करून तो बदलू शकता.

- `azure_document_intelligence` वापरते `AZURE_AI_SERVICE_API_KEY` आणि `AZURE_AI_SERVICE_ENDPOINT` तुमच्या मजकूर provider सोबतचे secrets.
- `azure_openai` (डीफॉल्ट) वरील Azure OpenAI secrets वापरते. chat model पेक्षा वेगळ्या custom Terra deployment साठी सेट करा `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` .
- `azure_computer_vision` deprecated आहे. Image Analysis 4.0 हे 25 सप्टेंबर 2028 रोजी निवृत्त होईल.

पहा [कॉन्फिगरेशन](configuration.md) आणि [Azure AI सेटअप](azure-ai-setup.md) स्थानिक कॉन्फिगरेशनच्या तपशीलांसाठी.

## मानक सेटअप

README workflow वापरून पाहिल्यानंतर, रिपॉझिटरीतील Markdown फाइल्सचे अनेक भाषांमध्ये भाषांतर करण्यासाठी हा सेटअप वापरा. PR उघडण्यापूर्वी तो Markdown चे पुनरावलोकन करतो आणि Azure AI Vision ची आवश्यकता नसते.

### पायरी 1: रिपॉझिटरी Secrets जोडा

तुमच्या लक्ष्य रिपॉझिटरीत **Settings** > **Secrets and variables** > **Actions**, उघडा, त्यानंतर workflow वापरणार असलेले provider secrets जोडा.

![Actions secrets निवडा](../../../docs/assets/github-actions/select-setting-action.png)

### पायरी 2: Workflow परवानग्या सुरू करा

उघडा **Settings** > **Actions** > **General**.

खालील **Workflow permissions**:

1. सुरू करा **GitHub Actions ला पुल रिक्वेस्ट तयार करण्याची आणि मंजूर करण्याची परवानगी द्या**.
2. सेटिंग जतन करा.

खालील job स्पष्टपणे `contents: write` आणि `pull-requests: write` ची विनंती करते. रिपॉझिटरीच्या डीफॉल्ट workflow परवानग्या अपरिवर्तित ठेवा. संस्थेचे धोरण PR तयार करण्यास प्रतिबंध करत असल्यास, मंजूर [GitHub App](#github-app-setup).

### पायरी 3: Workflow जोडा

तयार करा `.github/workflows/co-op-translator.yml`:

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

बदला `TARGET_LANGUAGES` तुमच्या प्रकल्पाला आवश्यक असलेल्या भाषांनुसार. पुनरावलोकनासाठी भाषांतर टप्प्याप्रमाणेच Python API वापरून फक्त Markdown तपासले जाते. भाषांतर किंवा पुनरावलोकनातील त्रुटीमुळे PR तयार होण्यापूर्वी job थांबते. Workflow PR आपोआप विलीन करत नाही. मोठ्या रिपॉझिटरींसाठी, एक `paths:` फिल्टर जोडा `on.push` म्हणजे दस्तऐवजांमध्ये बदल झाल्यावरच workflow चालेल.

### पर्यायी: नोटबुक आणि प्रतिमा

नोटबुकसाठी, भाषांतर कमांडमध्ये `-nb` जोडा आणि पुनरावलोकन टप्प्यात `notebook=True` सेट करा. प्रतिमांतील मजकुरासाठी, भाषांतर टप्प्यात [provider selector आणि आवश्यक secrets](#prerequisites) द्या; त्यात `env`जोडा, कमांडमध्ये `-img` जोडा आणि PR टप्प्यातील `translated_images/` मध्ये `add-paths`जोडा. भाषांतरित प्रतिमांचे दृश्यरूपाने पुनरावलोकन करा; निर्धारक पुनरावलोकन प्रतिमांतील मजकूर किंवा भाषिक अचूकतेची खात्री देत नाही.

## GitHub App सेटअप

तुमच्या संस्थेला App ओळख आवश्यक असल्यास, किंवा तयार झालेल्या PR मुळे downstream CI सुरू व्हायला हवे आणि `GITHUB_TOKEN` मंजुरीचा टप्पा टाळायचा असल्यास, मंजूर GitHub App वापरा. App संस्थेचे धोरण बाजूला सारत नाही; त्याची स्थापना आणि परवानग्या प्रशासकांच्या नियंत्रणाखालीच असतात.

### पायरी 1: GitHub App तयार करा किंवा इन्स्टॉल करा

उपलब्ध असल्यास संस्थेने दिलेले विद्यमान App वापरा, किंवा read/आणि write access सह **Contents** आणि **Pull requests**. यांसाठी App तयार करा. आवश्यक असल्यास संस्थेची मंजुरी घेऊन ते लक्ष्य रिपॉझिटरीवर इन्स्टॉल करा.

नोंद करा:

- App ID
- Private key मधील मजकूर

ते रिपॉझिटरी secrets म्हणून साठवा:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### पायरी 2: App Token तयार करा

विद्यमान pull request टप्प्याच्या लगेच आधी ही पायरी जोडा. README टेम्पलेटसाठी, पूर्वावलोकन आणि अयशस्वी भाषांतरांमुळे App token ची विनंती होऊ नये म्हणून तीच यशाची अट वापरा:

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

त्यानंतर फक्त विद्यमान pull request टप्प्यातील `token` इनपुट बदलून `${{ steps.generate_token.outputs.token }}`करा. त्याची यशाची अट, शाखा, PR मुख्य मजकूर आणि `add-paths` अपरिवर्तित ठेवा. डीफॉल्टनुसार token ची व्याप्ती सध्याच्या रिपॉझिटरीपुरतीच असते. README टेम्पलेटऐवजी मानक सेटअपमध्ये बदल करताना, वरील `if` वगळा: त्या workflow मध्ये डीफॉल्ट यशाची अट वापरली जाते, त्यामुळे भाषांतर आणि पुनरावलोकन यशस्वी झाल्यानंतरच token तयार करणे आणि PR तयार करणे चालते.

अधिकृत [create-github-app-token Action](https://github.com/actions/create-github-app-token/tree/v2) मध्ये इन्स्टॉलेशन आणि token परवानग्यांची माहिती पहा.

## Runner मर्यादा

GitHub-hosted runners साठी job चा कमाल कालावधी मर्यादित असतो. मोठ्या रिपॉझिटरी किंवा अनेक लक्ष्य भाषा ही मर्यादा ओलांडू शकतात.

मोठ्या भाषांतर कामांसाठी:

- प्रत्येक run मध्ये कमी भाषांचे भाषांतर करा.
- यांसारखे content flags वापरा `-md`, `-nb`, किंवा `-img`.
- रिपॉझिटरीचा आकार किंवा model चा प्रतिसाद वेळ यामुळे hosted runners अविश्वसनीय ठरत असल्यास self-hosted runner वापरा.

## CI मध्ये पुनरावलोकन

LLM किंवा Vision providers ना कॉल न करता pull request मधील तयार भाषांतरांची पडताळणी करायची असल्यास `co-op-review` वापरा.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` ही beta निर्धारक पुनरावलोकन कमांड आहे. तिच्या तपासण्या आणि आउटपुट स्कीमा बदलू शकतात; परंतु ती फाइल्स लिहीत नाही किंवा model providers ना कॉल करत नाही, त्यामुळे CI मध्ये सुरक्षितपणे वापरण्यासाठी तिची रचना केली आहे.
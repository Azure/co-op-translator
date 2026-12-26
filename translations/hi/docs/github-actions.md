# GitHub Actions

जब आप चाहते हैं कि कोई repository बदले गए दस्तावेज़ों का अपने-आप अनुवाद करे और तैयार आउटपुट के साथ pull request खोले, तो GitHub Actions का उपयोग करें।

मानक `GITHUB_TOKEN` सेटअप से शुरू करें, इसमें वे organization repositories भी शामिल हैं जहाँ नीतियाँ इसकी अनुमति देती हैं। देखें [GitHub App Setup](#github-app-setup) जब आपके organization को App identity की आवश्यकता हो या आपको अपने-आप चलने वाले downstream workflow runs चाहिए हों।

**मानवीय संपादन:** ये workflows बदली गई source files का पूरा फिर से अनुवाद करते हैं और उनके अनुवादों में संपादित शब्दावली को अधिलेखित कर सकते हैं। मर्ज करने से पहले हर PR की समीक्षा करें। स्वीकार किए गए संपादनों को Markdown block स्तर पर सुरक्षित रखने के लिए, [Python API translation state provider](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## अपना पहला README अनुवाद PR

एक root `README.md` और एक target language से शुरू करें। यह workflow केवल Markdown का अनुवाद करता है, इसलिए Azure AI Vision की आवश्यकता नहीं है।

1. कॉपी करें [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([GitHub पर टेम्पलेट देखें](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) को `.github/workflows/translate-readme.yml` उस repository में जिसे आप अनुवाद करना चाहते हैं, और उसे उस repository की default branch में commit करें। टेम्पलेट root Action का उपयोग करता है `Azure/co-op-translator@main`में, जो उसी source ref से CLI इंस्टॉल करता है। दोहराए जा सकने वाले runs के लिए समीक्षा किया हुआ commit pin करें।
2. खोलें **Actions > Translate README > Run workflow**, एक भाषा चुनें और **केवल पूर्वावलोकन** चेक किया हुआ रहने दें। पूर्वावलोकन चरण में टोकन अनुमान की समीक्षा करें। पूर्वावलोकन model providers को कॉल नहीं करता, अनुवाद नहीं लिखता और PR नहीं बनाता।
3. एक [पाठ प्रदाता](#prerequisites)के लिए secrets जोड़ें और सक्षम करें **Allow GitHub Actions to create and approve pull requests** के अंतर्गत **Settings > Actions > General**. टेम्पलेट अपने job के लिए `contents: write` और `pull-requests: write` की मांग करता है; आपको हर workflow की default permissions बदलने की आवश्यकता नहीं है। यदि organization नीति इन permissions या इस सेटिंग को रोकती है, तो किसी व्यवस्थापक से स्वीकृत [GitHub App](#github-app-setup).
4. workflow को फिर से चलाएँ, इस बार **केवल पूर्वावलोकन** को अनचेक करके। यह पूर्वावलोकन करता है, अनुवाद करता है, `co-op-review --readme-only`चलाता है, और अनुवाद तथा समीक्षा सफल होने के बाद ही अनुवाद PR बनाता या अपडेट करता है। Workflow का सारांश PR का लिंक देता है।
5. PR में शब्दावली और फ़ाइल में हुए बदलावों की समीक्षा करें, फिर तैयार होने पर मर्ज करें। Workflow अपने-आप मर्ज नहीं करता।

PR में केवल `translations/<language>/README.md` और उसकी भाषा metadata फ़ाइल होती है। Source README अपरिवर्तित रहता है, और अन्य दस्तावेज़ों के लिंक source दस्तावेज़ों की ओर ही जाते हैं। PR का विवरण बदली गई फ़ाइलों और संरचनात्मक समीक्षा के नतीजों की सूची देता है। अनुवाद या समीक्षा विफल होने पर workflow सारांश और विफल चरण के लॉग देखें; कोई PR नहीं बनाया जाता। यदि कोई बदलाव नहीं है, तो नए PR की आवश्यकता नहीं है।

**Organization और CI संबंधी सूचना:** GitHub App वैकल्पिक है; organization का स्वामित्व होने पर इसकी आवश्यकता नहीं होती। `GITHUB_TOKEN`के साथ, PR खोलने, अपडेट करने या फिर से खोलने वाले pull-request workflows के लिए write access वाले उपयोगकर्ता को **Approve workflows to run**. चुनना आवश्यक है। इस token से push workflows ट्रिगर नहीं होते। बिना निगरानी चलने वाले downstream CI के लिए देखें [GitHub App Setup](#github-app-setup) और GitHub के [workflow triggering rules](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## पूर्वापेक्षाएँ

Workflow बनाने से पहले, अनुवाद के लिए आवश्यक AI service secrets कॉन्फ़िगर करें।

पाठ-अनुवाद के लिए एक language model provider आवश्यक है:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`साथ ही वैकल्पिक `OPENAI_ORG_ID` और `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`साथ ही वैकल्पिक `ANTHROPIC_BASE_URL`

छवि-अनुवाद के लिए डिफ़ॉल्ट रूप से GPT-6.1 Terra का उपयोग होता है। [अपग्रेड करने से पहले migration चरण देखें](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) उन workflows का जिन्हें `CO_OP_TRANSLATOR_VISION_PROVIDER`छोड़ दिया गया हो। अनुवाद चरण के `env` में provider सेट करके इसे बदलें।

- `azure_document_intelligence` उपयोग करता है `AZURE_AI_SERVICE_API_KEY` और `AZURE_AI_SERVICE_ENDPOINT` secrets का, आपके पाठ provider के साथ।
- `azure_openai` (डिफ़ॉल्ट) ऊपर दिए गए Azure OpenAI secrets का उपयोग करता है। चैट मॉडल से अलग custom Terra deployment के लिए `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` सेट करें।
- `azure_computer_vision` को deprecated किया गया है। Image Analysis 4.0, 25 सितंबर 2028 को सेवा-निवृत्त होगा।

देखें [Configuration](configuration.md) और [Azure AI Setup](azure-ai-setup.md) स्थानीय configuration के विवरण के लिए।

## मानक सेटअप

README workflow आज़माने के बाद, repository की Markdown फ़ाइलों का कई भाषाओं में अनुवाद करने के लिए इस सेटअप का उपयोग करें। यह PR खोलने से पहले Markdown की समीक्षा करता है और इसके लिए Azure AI Vision की आवश्यकता नहीं होती।

### चरण 1: Repository Secrets जोड़ें

अपने target repository में **Settings** > **Secrets and variables** > **Actions**, खोलें, फिर उन provider secrets को जोड़ें जिनका workflow उपयोग करेगा।

![Actions secrets चुनें](../../../docs/assets/github-actions/select-setting-action.png)

### चरण 2: Workflow Permissions सक्षम करें

खोलें **Settings** > **Actions** > **General**.

के अंतर्गत **Workflow permissions**:

1. सक्षम करें **Allow GitHub Actions to create and approve pull requests**.
2. सेटिंग सहेजें।

नीचे दिया गया job स्पष्ट रूप से `contents: write` और `pull-requests: write` की मांग करता है। Repository की default workflow permissions को अपरिवर्तित रखें। यदि organization नीति PR बनाने से रोकती है, तो किसी व्यवस्थापक से स्वीकृत [GitHub App](#github-app-setup).

### चरण 3: Workflow जोड़ें

बनाएँ `.github/workflows/co-op-translator.yml`:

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

को अपने project की आवश्यक भाषाओं के अनुसार बदलें। समीक्षा Python API का उपयोग करके केवल Markdown की जाँच करती है, जो अनुवाद चरण के अनुरूप है। अनुवाद या समीक्षा में त्रुटि होने पर PR बनने से पहले job रुक जाता है। Workflow PR को अपने-आप मर्ज नहीं करता। बड़ी repositories के लिए, एक `TARGET_LANGUAGES` जोड़ें `paths:` के अंतर्गत `on.push` ताकि workflow केवल दस्तावेज़ों में बदलाव होने पर चले।

### वैकल्पिक: notebooks और images

Notebooks के लिए, अनुवाद command में `-nb` जोड़ें और समीक्षा चरण में `notebook=True` सेट करें। छवि-पाठ के लिए, [provider selector और आवश्यक secrets](#prerequisites) अनुवाद चरण के `env`में पास करें, `-img` command में जोड़ें, और `translated_images/` PR चरण के `add-paths`में जोड़ें। अनुवादित images की दृष्टिगत रूप से समीक्षा करें; नियतात्मक समीक्षा छवि-पाठ या भाषाई सटीकता को प्रमाणित नहीं करती।

## GitHub App सेटअप

स्वीकृत GitHub App का उपयोग तब करें जब आपके organization को App identity की आवश्यकता हो, या जब तैयार PR को बिना `GITHUB_TOKEN` चरण के downstream CI ट्रिगर करना हो। App organization नीति को दरकिनार नहीं करता; व्यवस्थापक अब भी उसके installation और permissions को नियंत्रित करते हैं।

### चरण 1: GitHub App बनाएँ या इंस्टॉल करें

जहाँ उपलब्ध हो, organization द्वारा उपलब्ध कराए गए मौजूदा App का उपयोग करें, या ऐसा App बनाएँ जिसे/और **Contents** तथा **Pull requests**. के लिए read/write access हो। आवश्यक संगठनात्मक अनुमोदन के साथ इसे target repository पर इंस्टॉल करें।

दर्ज करें:

- App ID
- Private key की सामग्री

इन्हें repository secrets के रूप में सहेजें:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### चरण 2: App Token बनाएँ

इस चरण को मौजूदा pull request चरण से ठीक पहले जोड़ें। README टेम्पलेट के लिए, वही success condition उपयोग करें ताकि previews और विफल अनुवादों में App token की मांग न की जाए:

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

फिर मौजूदा pull request चरण के केवल `token` input को बदलकर `${{ steps.generate_token.outputs.token }}`करें। इसकी success condition, branch, PR body और `add-paths` को अपरिवर्तित रखें। डिफ़ॉल्ट रूप से token का दायरा वर्तमान repository तक सीमित होता है। README टेम्पलेट के बजाय मानक सेटअप को अनुकूलित करते समय, ऊपर दिया गया `if` हटा दें: यह workflow default success condition का उपयोग करता है, इसलिए token बनाना और PR बनाना केवल अनुवाद तथा समीक्षा सफल होने के बाद ही चलता है।

आधिकारिक [create-github-app-token Action](https://github.com/actions/create-github-app-token/tree/v2) में installation और token permissions के बारे में जानें।

## Runner की सीमाएँ

GitHub-hosted runners के लिए job की अधिकतम अवधि सीमित होती है। बड़ी repositories या कई target languages इस सीमा से अधिक समय ले सकती हैं।

बड़े अनुवाद कार्यभार के लिए:

- हर run में कम भाषाओं का अनुवाद करें।
- जैसे content flags का उपयोग करें `-md`, `-nb`या `-img`.
- जब repository का आकार या model latency hosted runners को अविश्वसनीय बना दे, तो self-hosted runner का उपयोग करें।

## CI में समीक्षा

का उपयोग तब करें `co-op-review` जब pull request में तैयार अनुवादों की जाँच करनी हो, बिना LLM या Vision providers को कॉल किए।

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` एक beta नियतात्मक समीक्षा command है। इसकी जाँचें और output schema विकसित हो सकते हैं, लेकिन इसे CI के लिए सुरक्षित बनाया गया है, क्योंकि यह फ़ाइलें नहीं लिखता और model providers को कॉल नहीं करता।
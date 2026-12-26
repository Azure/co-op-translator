# GitHub Actions

परिवर्तित दस्तावेजहरूलाई स्वचालित रूपमा अनुवाद गरेर तयार भएका आउटपुटसहित पुल अनुरोध खोल्न चाहनुहुन्छ भने GitHub Actions प्रयोग गर्नुहोस्।

मानकबाट सुरु गर्नुहोस् `GITHUB_TOKEN` सेटअप, संगठनका रिपोजिटरीहरूका लागि पनि जहाँ नीतिले अनुमति दिन्छ। हेर्नुहोस् [GitHub App सेटअप](#github-app-setup) तपाईंको संगठनलाई App पहिचान आवश्यक पर्दा वा स्वचालित डाउनस्ट्रीम वर्कफ्लो रन चाहिँदा।

**मानिसले गरेका सम्पादनहरू:** यी वर्कफ्लोहरूले परिवर्तन गरिएका स्रोत फाइलहरूलाई पूर्ण रूपमा पुनःअनुवाद गर्छन् र तिनका अनुवादमा सम्पादन गरिएका शब्दावलीलाई अधिलेखन गर्न सक्छन्। मर्ज गर्नुअघि प्रत्येक PR समीक्षा गर्नुहोस्। स्वीकार गरिएका सम्पादनहरूलाई Markdown को ब्लक-स्तरमा जोगाउन [Python API अनुवाद अवस्था प्रदायक](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## तपाईंको पहिलो README अनुवाद PR

एउटा मूल `README.md` र एउटा लक्ष्य भाषा लिएर सुरु गर्नुहोस्। यो वर्कफ्लोले Markdown मात्र अनुवाद गर्छ, त्यसैले Azure AI Vision आवश्यक पर्दैन।

1. प्रतिलिपि गर्नुहोस् [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([GitHub मा टेम्प्लेट हेर्नुहोस्](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) मा `.github/workflows/translate-readme.yml` तपाईंले अनुवाद गर्न चाहेको रिपोजिटरीमा राख्नुहोस् र त्यस रिपोजिटरीको पूर्वनिर्धारित शाखामा कमिट गर्नुहोस्। टेम्प्लेटले `Azure/co-op-translator@main`मा रहेको मूल Action प्रयोग गर्छ, जसले CLI लाई सोही स्रोत रेफरेन्सबाट स्थापना गर्छ। पुनरुत्पादनयोग्य रनका लागि समीक्षा गरिएको कमिट पिन गर्नुहोस्।
2. खोल्नुहोस् **Actions > README अनुवाद गर्नुहोस् > वर्कफ्लो चलाउनुहोस्**, भाषा छान्नुहोस् र **पूर्वावलोकन मात्र** चयन गरिएको नै राख्नुहोस्। पूर्वावलोकन चरणमा देखाइएको टोकन अनुमान समीक्षा गर्नुहोस्। पूर्वावलोकनले मोडेल प्रदायकहरूलाई कल गर्दैन, अनुवादहरू लेख्दैन वा PR सिर्जना गर्दैन।
3. एउटा [पाठ प्रदायक](#prerequisites)का लागि गोप्य मानहरू थप्नुहोस् र **GitHub Actions लाई पुल अनुरोधहरू सिर्जना गर्न र स्वीकृत गर्न अनुमति दिनुहोस्** अन्तर्गत **सेटिङहरू > Actions > सामान्य**. टेम्प्लेटले आफ्नो कामका लागि `contents: write` र `pull-requests: write` अनुरोध गर्छ; तपाईंले प्रत्येक वर्कफ्लोका पूर्वनिर्धारित अनुमतिहरू परिवर्तन गर्नुपर्दैन। संगठनको नीतिले यी अनुमतिहरू वा यो सेटिङ रोक्छ भने, स्वीकृत [GitHub App](#github-app-setup).
4. वर्कफ्लो फेरि चलाउनुहोस् र **पूर्वावलोकन मात्र** को चयन हटाउनुहोस्। यसले पूर्वावलोकन गर्छ, अनुवाद गर्छ, `co-op-review --readme-only`चलाउँछ र अनुवाद तथा समीक्षा सफल भएपछि मात्र अनुवाद PR सिर्जना वा अद्यावधिक गर्छ। वर्कफ्लोको सारांशमा PR को लिङ्क हुन्छ।
5. PR मा भएका शब्दावली र फाइल परिवर्तनहरू समीक्षा गर्नुहोस्, अनि तयार भएपछि मर्ज गर्नुहोस्। वर्कफ्लोले स्वचालित रूपमा मर्ज गर्दैन।

PR मा केवल `translations/<language>/README.md` र त्यसको भाषा मेटाडेटा फाइल हुन्छ। स्रोत README अपरिवर्तित रहन्छ र अन्य दस्तावेजहरूका लिङ्कले स्रोत दस्तावेजहरूतर्फ नै सङ्केत गर्छन्। PR को विवरणमा परिवर्तन भएका फाइलहरू र संरचनात्मक समीक्षा नतिजाहरू सूचीबद्ध हुन्छन्। अनुवाद वा समीक्षा असफल भएमा, वर्कफ्लोको सारांश र असफल चरणका लगहरू हेर्नुहोस्; PR सिर्जना हुँदैन। कुनै परिवर्तन नभएमा नयाँ PR आवश्यक पर्दैन।

**संगठन र CI सम्बन्धी टिप्पणी:** GitHub App ऐच्छिक हो, संगठनको स्वामित्वको आवश्यकता होइन। `GITHUB_TOKEN`सहित, PR खोल्ने, अद्यावधिक गर्ने वा पुनःखोल्ने पुल-अनुरोध वर्कफ्लोहरूका लागि चयन गर्न लेख्ने पहुँच भएको प्रयोगकर्ता आवश्यक हुन्छ **वर्कफ्लो चलाउन स्वीकृत गर्नुहोस्**. यो टोकनले पुश वर्कफ्लोहरू ट्रिगर गर्दैन। मानवरहित डाउनस्ट्रीम CI का लागि हेर्नुहोस् [GitHub App सेटअप](#github-app-setup) र GitHub का [वर्कफ्लो ट्रिगर गर्ने नियमहरू](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## पूर्वापेक्षाहरू

वर्कफ्लो सिर्जना गर्नुअघि, अनुवाद रनका लागि आवश्यक AI सेवा गोप्य मानहरू कन्फिगर गर्नुहोस्।

पाठ अनुवादका लागि एउटा भाषा मोडेल प्रदायक आवश्यक हुन्छ:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, साथै ऐच्छिक `OPENAI_ORG_ID` र `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, साथै ऐच्छिक `ANTHROPIC_BASE_URL`

छवि अनुवादमा पूर्वनिर्धारित रूपमा GPT-6.1 Terra प्रयोग हुन्छ। [माइग्रेसनका चरणहरू हेर्नुहोस्](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) छोड्ने वर्कफ्लोहरू अपग्रेड गर्नुअघि `CO_OP_TRANSLATOR_VISION_PROVIDER`। अनुवाद चरणको `env` मा प्रदायक सेट गरेर यसलाई अधिलेखन गर्नुहोस्।

- `azure_document_intelligence` प्रयोग गर्छ `AZURE_AI_SERVICE_API_KEY` र `AZURE_AI_SERVICE_ENDPOINT` तपाईंको पाठ प्रदायकसँगै गोप्य मानहरू।
- `azure_openai` (पूर्वनिर्धारित) माथिका Azure OpenAI गोप्य मानहरू प्रयोग गर्छ। च्याट मोडेलबाट अलग कस्टम Terra डिप्लोयमेन्टका लागि `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` सेट गर्नुहोस्।
- `azure_computer_vision` अप्रचलित भएको छ। Image Analysis 4.0 सेप्टेम्बर २५, २०२८ मा सेवा निवृत्त हुनेछ।

हेर्नुहोस् [कन्फिगरेसन](configuration.md) र [Azure AI सेटअप](azure-ai-setup.md) स्थानीय कन्फिगरेसनका विवरणहरूका लागि।

## मानक सेटअप

README वर्कफ्लो चलाएर हेरेपछि, रिपोजिटरीका Markdown फाइलहरूलाई धेरै भाषामा अनुवाद गर्न यो सेटअप प्रयोग गर्नुहोस्। यसले PR खोल्नुअघि Markdown समीक्षा चलाउँछ र Azure AI Vision आवश्यक पर्दैन।

### चरण १: रिपोजिटरी गोप्य मानहरू थप्नुहोस्

लक्ष्य रिपोजिटरीमा **सेटिङहरू** > **गोप्य मानहरू र भेरिएबलहरू** > **Actions**, खोल्नुहोस्, त्यसपछि वर्कफ्लोले प्रयोग गर्ने प्रदायकका गोप्य मानहरू थप्नुहोस्।

![Actions गोप्य मानहरू चयन गर्नुहोस्](../../../docs/assets/github-actions/select-setting-action.png)

### चरण २: वर्कफ्लो अनुमतिहरू सक्षम गर्नुहोस्

खोल्नुहोस् **सेटिङहरू** > **Actions** > **सामान्य**.

अन्तर्गत **वर्कफ्लो अनुमतिहरू**:

1. सक्षम गर्नुहोस् **GitHub Actions लाई पुल अनुरोधहरू सिर्जना गर्न र स्वीकृत गर्न अनुमति दिनुहोस्**.
2. सेटिङ सुरक्षित गर्नुहोस्।

तलको कामले स्पष्ट रूपमा `contents: write` र `pull-requests: write` अनुरोध गर्छ। रिपोजिटरीका पूर्वनिर्धारित वर्कफ्लो अनुमतिहरू यथावत् राख्नुहोस्। संगठनको नीतिले PR सिर्जना गर्न रोक्छ भने, स्वीकृत [GitHub App](#github-app-setup).

### चरण ३: वर्कफ्लो थप्नुहोस्

सिर्जना गर्नुहोस् `.github/workflows/co-op-translator.yml`:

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

परिवर्तन गर्नुहोस् `TARGET_LANGUAGES` तपाईंको परियोजनालाई आवश्यक भाषाहरूमा। समीक्षाले अनुवाद चरणसँग मेल खाने गरी Markdown मात्र जाँच्न Python API प्रयोग गर्छ। अनुवाद वा समीक्षामा त्रुटि आएमा PR सिर्जना हुनुअघि काम रोकिन्छ। वर्कफ्लोले PR स्वतः मर्ज गर्दैन। ठूला रिपोजिटरीहरूका लागि `paths:` अन्तर्गत फिल्टर थप्नुहोस् `on.push` ताकि वर्कफ्लो दस्तावेजहरू परिवर्तन हुँदा मात्र चलोस्।

### ऐच्छिक: नोटबुक र छविहरू

नोटबुकहरूका लागि, अनुवाद आदेशमा `-nb` थप्नुहोस् र समीक्षा चरणमा `notebook=True` सेट गर्नुहोस्। छविको पाठका लागि, अनुवाद चरणको [प्रदायक चयनकर्ता र आवश्यक गोप्य मानहरू](#prerequisites) मा `env`थप्नुहोस्, आदेशमा `-img` थप्नुहोस् र PR चरणको `translated_images/` मा `add-paths`थप्नुहोस्। अनुवाद गरिएका छविहरूलाई आँखाले समीक्षा गर्नुहोस्; नियतात्मक समीक्षाले छविको पाठ वा भाषिक शुद्धताको प्रमाणित गर्दैन।

## GitHub App सेटअप

तपाईंको संगठनलाई App पहिचान आवश्यक पर्दा, वा तयार पारिएको PR ले डाउनस्ट्रीम CI ट्रिगर गर्नुपर्ने र `GITHUB_TOKEN` स्वीकृति चरण आवश्यक नपर्दा स्वीकृत GitHub App प्रयोग गर्नुहोस्। App ले संगठनको नीति छल्दैन; प्रशासकहरूले यसको स्थापना र अनुमतिहरू अझै नियन्त्रण गर्छन्।

### चरण १: GitHub App सिर्जना वा स्थापना गर्नुहोस्

उपलब्ध भएमा संगठनले उपलब्ध गराएको विद्यमान App प्रयोग गर्नुहोस्, वा निम्नमा पढ्ने र/लेख्ने पहुँच भएको App सिर्जना गर्नुहोस् **Contents** र **Pull requests**. कुनै आवश्यक संगठन स्वीकृतिसहित लक्ष्य रिपोजिटरीमा स्थापना गर्नुहोस्।

यी विवरण राख्नुहोस्:

- App ID
- निजी कुञ्जीको सामग्री

तिनलाई रिपोजिटरीका गोप्य मानका रूपमा भण्डारण गर्नुहोस्:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### चरण २: App टोकन सिर्जना गर्नुहोस्

यो चरण विद्यमान पुल अनुरोध चरणको ठीक अगाडि थप्नुहोस्। README टेम्प्लेटका लागि पनि यही सफलताको सर्त प्रयोग गर्नुहोस्, ताकि पूर्वावलोकन र असफल अनुवादहरूले App टोकन अनुरोध नगरून्:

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

त्यसपछि विद्यमान पुल अनुरोध चरणको `token` इनपुट मात्र परिवर्तन गरेर `${{ steps.generate_token.outputs.token }}`बनाउनुहोस्। यसको सफलताको सर्त, शाखा, PR विवरण र `add-paths` अपरिवर्तित राख्नुहोस्। पूर्वनिर्धारित रूपमा टोकन हालको रिपोजिटरीमा मात्र सीमित हुन्छ। README टेम्प्लेटको सट्टा मानक सेटअप अनुकूलन गर्दा माथिको `if` हटाउनुहोस्: त्यो वर्कफ्लोले पूर्वनिर्धारित सफलताको सर्त प्रयोग गर्छ, त्यसैले टोकन सिर्जना र PR सिर्जना अनुवाद तथा समीक्षा सफल भएपछि मात्र चल्छन्।

आधिकारिक [create-github-app-token Action](https://github.com/actions/create-github-app-token/tree/v2) हेर्नुहोस्—स्थापना र टोकन अनुमतिहरूका लागि।

## रनरका सीमाहरू

GitHub-होस्ट गरिएका रनरहरूमा कामको अधिकतम अवधि हुन्छ। ठूला रिपोजिटरी वा धेरै लक्ष्य भाषाले त्यो सीमा नाघ्न सक्छन्।

ठूलो अनुवाद कार्यभारका लागि:

- प्रति रन कम भाषाहरू अनुवाद गर्नुहोस्।
- जस्तै सामग्री फ्ल्यागहरू प्रयोग गर्नुहोस् `-md`, `-nb`, वा `-img`.
- रिपोजिटरीको आकार वा मोडेलको ढिलाइका कारण होस्ट गरिएका रनरहरू अविश्वसनीय हुने अवस्थामा स्व-होस्ट गरिएको रनर प्रयोग गर्नुहोस्।

## CI मा समीक्षा

प्रयोग गर्नुहोस् `co-op-review` जब पुल अनुरोधले LLM वा Vision प्रदायकहरूलाई कल नगरी तयार पारिएका अनुवादहरू मान्य गर्नुपर्छ।

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` नियतात्मक समीक्षा आदेश बिटा संस्करणमा छ। यसका जाँचहरू र आउटपुट स्किमा परिवर्तन हुन सक्छन्, तर यसले फाइलहरू लेख्ने वा मोडेल प्रदायकहरूलाई कल नगर्ने भएकाले CI मा सुरक्षित हुन यसलाई डिजाइन गरिएको हो।
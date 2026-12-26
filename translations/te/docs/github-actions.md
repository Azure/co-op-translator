# GitHub Actions

మారిన డాక్యుమెంటేషన్‌ను రిపాజిటరీలో స్వయంచాలకంగా అనువదించి, రూపొందించిన అవుట్‌పుట్‌లతో పుల్ రిక్వెస్ట్‌ను తెరవాలనుకుంటే GitHub Actions‌ను ఉపయోగించండి.

ప్రామాణిక `GITHUB_TOKEN` సెటప్‌తో ప్రారంభించండి; విధానం అనుమతించే సంస్థ రిపాజిటరీలకూ ఇది వర్తిస్తుంది. చూడండి [GitHub App సెటప్](#github-app-setup) మీ సంస్థకు App గుర్తింపు అవసరమైనప్పుడు లేదా దిగువ వర్క్‌ఫ్లో రన్‌లు స్వయంచాలకంగా జరగాల్సినప్పుడు.

**మానవ సవరణలు:** ఈ వర్క్‌ఫ్లోలు మారిన సోర్స్ ఫైళ్లను పూర్తిగా మళ్లీ అనువదిస్తాయి, వాటి అనువాదాల్లో సవరించిన పదాలను భర్తీ చేయవచ్చు. విలీనం చేసే ముందు ప్రతి PR‌ను సమీక్షించండి. ఆమోదించిన సవరణలను Markdown బ్లాక్ స్థాయిలో అలాగే ఉంచడానికి [Python API అనువాద స్థితి ప్రొవైడర్‌తో కస్టమ్ ఇంటిగ్రేషన్ అవసరం](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## మీ మొదటి README అనువాద PR

ఒక రూట్ `README.md` మరియు ఒక లక్ష్య భాషతో ప్రారంభించండి. ఈ వర్క్‌ఫ్లో Markdown‌ను మాత్రమే అనువదిస్తుంది కాబట్టి Azure AI Vision అవసరం లేదు.

1. కాపీ చేయండి [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([GitHubలో టెంప్లేట్‌ను చూడండి](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) ను `.github/workflows/translate-readme.yml` మీరు అనువదించాలనుకుంటున్న రిపాజిటరీలో ఉంచి, ఆ రిపాజిటరీ డిఫాల్ట్ బ్రాంచ్‌కు కమిట్ చేయండి. ఈ టెంప్లేట్‌లోని root Action `Azure/co-op-translator@main`నుంచి CLI ఇన్‌స్టాల్ అవుతుంది. పునరుత్పాదక రన్‌ల కోసం సమీక్షించిన కమిట్‌ను పిన్ చేయండి.
2. తెరవండి **Actions > READMEని అనువదించండి > వర్క్‌ఫ్లోను అమలు చేయండి**, భాషను ఎంచుకుని, **ప్రివ్యూ మాత్రమే** ఎంపికను ఎంచుకున్నట్లుగానే ఉంచండి. ప్రివ్యూ దశలో చూపించే టోకెన్ అంచనాను సమీక్షించండి. ప్రివ్యూ మోడల్ ప్రొవైడర్లను సంప్రదించదు, అనువాదాలను రాయదు లేదా PR‌ను సృష్టించదు.
3. ఒక [టెక్స్ట్ ప్రొవైడర్](#prerequisites)కోసం సీక్రెట్‌లను జోడించి, **పుల్ రిక్వెస్ట్‌లను సృష్టించడానికి, ఆమోదించడానికి GitHub Actions‌ను అనుమతించండి** లోని **సెట్టింగ్‌లు > Actions > సాధారణం**. ఈ టెంప్లేట్ తన జాబ్ కోసం `contents: write` మరియు `pull-requests: write` అనుమతులను కోరుతుంది; ప్రతి వర్క్‌ఫ్లోకు డిఫాల్ట్ అనుమతులను మార్చాల్సిన అవసరం లేదు. సంస్థ విధానం ఈ అనుమతులను లేదా ఈ సెట్టింగ్‌ను నిరోధిస్తే, ఆమోదిత [GitHub App](#github-app-setup).
4. తో వర్క్‌ఫ్లోను మళ్లీ అమలు చేయండి; **ప్రివ్యూ మాత్రమే** ఎంపికను తీసివేయండి. ఇది ప్రివ్యూ చేస్తుంది, అనువదిస్తుంది, `co-op-review --readme-only`ను అమలు చేస్తుంది; అనువాదం, సమీక్ష విజయవంతమైన తర్వాత మాత్రమే అనువాద PR‌ను సృష్టిస్తుంది లేదా అప్‌డేట్ చేస్తుంది. వర్క్‌ఫ్లో సారాంశంలో PR లింక్ ఉంటుంది.
5. PR‌లోని పదప్రయోగం, ఫైల్ మార్పులను సమీక్షించి, సిద్ధమైనప్పుడు విలీనం చేయండి. వర్క్‌ఫ్లో స్వయంచాలకంగా విలీనం చేయదు.

PR‌లో ఇవి మాత్రమే ఉంటాయి: `translations/<language>/README.md` మరియు దాని భాషా మెటాడేటా ఫైల్. సోర్స్ README మారదు; ఇతర డాక్యుమెంట్‌లకు వెళ్లే లింక్‌లు సోర్స్ డాక్యుమెంట్‌లనే సూచిస్తాయి. PR వివరణలో మారిన ఫైళ్లు, నిర్మాణ సమీక్ష ఫలితాలు ఉంటాయి. అనువాదం లేదా సమీక్ష విఫలమైతే, వర్క్‌ఫ్లో సారాంశం, విఫలమైన దశ లాగ్‌లను పరిశీలించండి; PR సృష్టించబడదు. మార్పులు లేకపోతే కొత్త PR అవసరం లేదు.

**సంస్థలు మరియు CI గురించి గమనిక:** GitHub App ఐచ్ఛికం; సంస్థకు చెందినదిగా ఉండటం వల్ల అది తప్పనిసరి కాదు. దీనితో `GITHUB_TOKEN`ను ఉపయోగించినప్పుడు, PR‌ను తెరవడానికి, అప్‌డేట్ చేయడానికి లేదా మళ్లీ తెరవడానికి సంబంధించిన పుల్-రిక్వెస్ట్ వర్క్‌ఫ్లోలను ఎంచుకోవడానికి రైట్ యాక్సెస్ ఉన్న వినియోగదారు అవసరం: **వర్క్‌ఫ్లోలను అమలు చేయడానికి ఆమోదించండి**. ఈ టోకెన్ ద్వారా పుష్ వర్క్‌ఫ్లోలు ట్రిగర్ కావు. పర్యవేక్షణ లేకుండా నడిచే దిగువ CI కోసం చూడండి [GitHub App సెటప్](#github-app-setup) మరియు GitHub యొక్క [వర్క్‌ఫ్లో ట్రిగరింగ్ నియమాలు](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## ముందస్తు అవసరాలు

వర్క్‌ఫ్లోను సృష్టించే ముందు, మీ అనువాద రన్‌కు అవసరమైన AI సర్వీస్ సీక్రెట్‌లను కాన్ఫిగర్ చేయండి.

టెక్స్ట్ అనువాదానికి ఒక భాషా మోడల్ ప్రొవైడర్ అవసరం:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`తో పాటు ఐచ్ఛికంగా `OPENAI_ORG_ID` మరియు `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`తో పాటు ఐచ్ఛికంగా `ANTHROPIC_BASE_URL`

చిత్రాల అనువాదానికి డిఫాల్ట్‌గా GPT-6.1 Terra ఉపయోగించబడుతుంది. [వర్క్‌ఫ్లోలను అప్‌గ్రేడ్ చేయడానికి ముందు](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) ను వదిలేసినప్పుడు వర్తించే వలస దశలను పరిశీలించండి `CO_OP_TRANSLATOR_VISION_PROVIDER`ను సెట్ చేయండి. ప్రొవైడర్‌ను మార్చడానికి అనువాద దశలోని `env` లో విలువను సెట్ చేయండి.

- `azure_document_intelligence` ఉపయోగిస్తుంది `AZURE_AI_SERVICE_API_KEY` మరియు `AZURE_AI_SERVICE_ENDPOINT` టెక్స్ట్ ప్రొవైడర్‌తో పాటు సీక్రెట్‌లను ఉపయోగిస్తుంది.
- `azure_openai` (డిఫాల్ట్) పైన పేర్కొన్న Azure OpenAI సీక్రెట్‌లను ఉపయోగిస్తుంది. చాట్ మోడల్‌కు వేరుగా కస్టమ్ Terra డిప్లాయ్‌మెంట్ కోసం `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` ను సెట్ చేయండి.
- `azure_computer_vision` నిలిపివేయబడింది. Image Analysis 4.0, సెప్టెంబర్ 25, 2028న నిలిపివేయబడుతుంది.

చూడండి [కాన్ఫిగరేషన్](configuration.md) మరియు [Azure AI సెటప్](azure-ai-setup.md) స్థానిక కాన్ఫిగరేషన్ వివరాల కోసం.

## ప్రామాణిక సెటప్

README వర్క్‌ఫ్లోను ప్రయత్నించిన తర్వాత, రిపాజిటరీలోని Markdown ఫైళ్లను అనేక భాషల్లోకి అనువదించడానికి ఈ సెటప్‌ను ఉపయోగించండి. PR తెరవడానికి ముందు ఇది Markdown సమీక్షను నిర్వహిస్తుంది; Azure AI Vision అవసరం లేదు.

### దశ 1: రిపాజిటరీ సీక్రెట్‌లను జోడించండి

మీ లక్ష్య రిపాజిటరీలో, తెరవండి **సెట్టింగ్‌లు** > **సీక్రెట్‌లు మరియు వేరియబుల్స్** > **Actions**, ఆపై మీ వర్క్‌ఫ్లో ఉపయోగించే ప్రొవైడర్ సీక్రెట్‌లను జోడించండి.

![Actions సీక్రెట్‌లను ఎంచుకోండి](../../../docs/assets/github-actions/select-setting-action.png)

### దశ 2: వర్క్‌ఫ్లో అనుమతులను ప్రారంభించండి

తెరవండి **సెట్టింగ్‌లు** > **Actions** > **సాధారణం**.

కింద ఉన్న **వర్క్‌ఫ్లో అనుమతులు**:

1. ఎంపికను ప్రారంభించండి: **పుల్ రిక్వెస్ట్‌లను సృష్టించడానికి, ఆమోదించడానికి GitHub Actions‌ను అనుమతించండి**.
2. సెట్టింగ్‌ను సేవ్ చేయండి.

దిగువ జాబ్ స్పష్టంగా `contents: write` మరియు `pull-requests: write` అనుమతులను కోరుతుంది. రిపాజిటరీ డిఫాల్ట్ వర్క్‌ఫ్లో అనుమతులను అలాగే ఉంచండి. సంస్థ విధానం PR సృష్టిని నిరోధిస్తే, ఆమోదిత [GitHub App](#github-app-setup).

### దశ 3: వర్క్‌ఫ్లోను జోడించండి

సృష్టించండి `.github/workflows/co-op-translator.yml`:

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

మార్చండి `TARGET_LANGUAGES` మీ ప్రాజెక్ట్‌కు అవసరమైన భాషలకు. సమీక్ష Python APIని ఉపయోగించి Markdown‌ను మాత్రమే తనిఖీ చేస్తుంది; ఇది అనువాద దశకు అనుగుణంగా ఉంటుంది. అనువాదం లేదా సమీక్షలో లోపం వస్తే, PR సృష్టించకముందే జాబ్ ఆగిపోతుంది. వర్క్‌ఫ్లో PR‌ను స్వయంచాలకంగా విలీనం చేయదు. పెద్ద రిపాజిటరీల కోసం, ఒక `paths:` ఫిల్టర్‌ను `on.push` కింద జోడించండి; అప్పుడు డాక్యుమెంటేషన్ మారినప్పుడే వర్క్‌ఫ్లో రన్ అవుతుంది.

### ఐచ్ఛికం: నోట్‌బుక్‌లు మరియు చిత్రాలు

నోట్‌బుక్‌ల కోసం, `-nb` ను అనువాద కమాండ్‌కు జోడించి, సమీక్ష దశలో `notebook=True` ను సెట్ చేయండి. చిత్రాల్లోని టెక్స్ట్ కోసం, [ప్రొవైడర్ ఎంపికను, అవసరమైన సీక్రెట్‌లను](#prerequisites) అనువాద దశలోని `env`లో ఇవ్వండి, `-img` ను కమాండ్‌కు జోడించి, `translated_images/` ను PR దశలోని `add-paths`కు జోడించండి. అనువదించిన చిత్రాలను కళ్లతో సమీక్షించండి; నిర్ణీత సమీక్ష చిత్రంలోని టెక్స్ట్ లేదా భాషా ఖచ్చితత్వానికి ధృవీకరణ ఇవ్వదు.

## GitHub App సెటప్

మీ సంస్థకు App గుర్తింపు అవసరమైనప్పుడు లేదా రూపొందించిన PR, `GITHUB_TOKEN` ఆమోద దశ లేకుండానే దిగువ CIని ట్రిగర్ చేయాల్సినప్పుడు ఆమోదిత GitHub App‌ను ఉపయోగించండి. App సంస్థ విధానాన్ని అధిగమించదు; దాని ఇన్‌స్టాలేషన్, అనుమతులను నిర్వాహకులే నియంత్రిస్తారు.

### దశ 1: GitHub App‌ను సృష్టించండి లేదా ఇన్‌స్టాల్ చేయండి

అందుబాటులో ఉంటే, సంస్థ అందించిన ప్రస్తుత App‌ను ఉపయోగించండి; లేకపోతే దీనికి రీడ్/రైట్ యాక్సెస్‌తో App‌ను సృష్టించండి: **కంటెంట్‌లు** మరియు **పుల్ రిక్వెస్ట్‌లు**. అవసరమైన సంస్థ ఆమోదాలతో దాన్ని లక్ష్య రిపాజిటరీలో ఇన్‌స్టాల్ చేయండి.

ఈ వివరాలను నమోదు చేసుకోండి:

- App ID
- ప్రైవేట్ కీ కంటెంట్

వాటిని రిపాజిటరీ సీక్రెట్‌లుగా నిల్వ చేయండి:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### దశ 2: App టోకెన్‌ను రూపొందించండి

ప్రస్తుత పుల్ రిక్వెస్ట్ దశకు వెంటనే ముందు ఈ దశను జోడించండి. README టెంప్లేట్ కోసం, ప్రివ్యూలు మరియు విఫలమైన అనువాదాలు App టోకెన్‌ను అడగకుండా ఉండేందుకు అదే విజయ షరతును ఉపయోగించండి:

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

ఆపై ప్రస్తుత పుల్ రిక్వెస్ట్ దశలోని `token` ఇన్‌పుట్‌ను మాత్రమే `${{ steps.generate_token.outputs.token }}`గా మార్చండి. దాని విజయ షరతు, బ్రాంచ్, PR వివరణ, `add-paths` లను అలాగే ఉంచండి. డిఫాల్ట్‌గా టోకెన్ ప్రస్తుత రిపాజిటరీకే పరిమితం అవుతుంది. README టెంప్లేట్‌కు బదులుగా ప్రామాణిక సెటప్‌ను మార్చేటప్పుడు, పై `if` ను వదిలేయండి: ఆ వర్క్‌ఫ్లో డిఫాల్ట్ విజయ షరతును ఉపయోగిస్తుంది కాబట్టి, అనువాదం, సమీక్ష విజయవంతమైన తర్వాతే టోకెన్ సృష్టి, PR సృష్టి జరుగుతాయి.

అధికారిక [create-github-app-token Action](https://github.com/actions/create-github-app-token/tree/v2) ను ఇన్‌స్టాలేషన్, టోకెన్ అనుమతుల కోసం చూడండి.

## రన్నర్ పరిమితులు

GitHub-హోస్ట్ చేసిన రన్నర్‌లలో జాబ్‌కు గరిష్ఠ సమయ పరిమితి ఉంటుంది. పెద్ద రిపాజిటరీలు లేదా అనేక లక్ష్య భాషలు ఆ పరిమితిని మించవచ్చు.

పెద్ద అనువాద పనిభారాల కోసం:

- ప్రతి రన్‌లో తక్కువ భాషలను అనువదించండి.
- వంటి కంటెంట్ ఫ్లాగ్‌లను ఉపయోగించండి `-md`, `-nb`లేదా `-img`.
- రిపాజిటరీ పరిమాణం లేదా మోడల్ ఆలస్యం కారణంగా హోస్ట్ చేసిన రన్నర్‌లు నమ్మదగినవిగా లేకపోతే, స్వీయ-హోస్ట్ చేసిన రన్నర్‌ను ఉపయోగించండి.

## CIలో సమీక్ష

LLM లేదా Vision ప్రొవైడర్‌లను సంప్రదించకుండా రూపొందించిన అనువాదాలను ధృవీకరించాల్సిన పుల్ రిక్వెస్ట్‌లలో `co-op-review` ను ఉపయోగించండి.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` ఇది బీటా దశలోని నిర్ణీత సమీక్ష కమాండ్. దీని తనిఖీలు, అవుట్‌పుట్ స్కీమా మారవచ్చు; అయినప్పటికీ, ఇది ఫైళ్లను రాయదు లేదా మోడల్ ప్రొవైడర్‌లను సంప్రదించదు కాబట్టి CIలో సురక్షితంగా ఉపయోగించేందుకు రూపొందించబడింది.
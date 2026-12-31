# GitHub Actions

Tumia GitHub Actions unapotaka hazina itafsiri kiotomatiki nyaraka zilizobadilishwa na kufungua ombi la kuvuta lenye matokeo yaliyotengenezwa.

Anza na usanidi wa kawaida `GITHUB_TOKEN` ikiwemo kwa hazina za shirika ambako sera inaruhusu. Angalia [GitHub App Setup](#github-app-setup) wakati shirika lako linahitaji utambulisho wa App au unapohitaji uendeshaji wa kiotomatiki wa workflow zinazofuata.

**Marekebisho ya binadamu:** workflow hizi hutafsiri upya faili za chanzo zilizobadilishwa kwa ukamilifu na zinaweza kubatilisha maneno yaliyohaririwa katika tafsiri zake. Kagua kila PR kabla ya kuiunganisha. Kuhifadhi mabadiliko yaliyokubaliwa katika kiwango cha vizuizi vya Markdown kunahitaji muunganisho maalum na [Python API translation state provider](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## PR yako ya kwanza ya tafsiri ya README

Anza na faili moja ya mzizi `README.md` na lugha moja lengwa. Workflow hii hutafsiri Markdown pekee, kwa hivyo Azure AI Vision haihitajiki.

1. Nakili [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([tazama kiolezo kwenye GitHub](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) kwenye `.github/workflows/translate-readme.yml` katika hazina unayotaka kutafsiri, kisha uikabidhi kwenye tawi chaguomsingi la hazina hiyo. Kiolezo kinatumia Action ya mzizi katika `Azure/co-op-translator@main`, ambayo husakinisha CLI kutoka kwa rejeleo lilelile la chanzo. Bandika commit iliyokaguliwa ili kuhakikisha uendeshaji unaoweza kurudiwa.
2. Fungua **Actions > Translate README > Run workflow**, chagua lugha, na uache **Preview only** ikiwa imechaguliwa. Kagua makadirio ya tokeni katika hatua ya onyesho la awali. Onyesho la awali haliiti watoa huduma wa modeli, haliandiki tafsiri, wala halitengenezi PR.
3. Ongeza siri za [mtoa huduma wa maandishi](#prerequisites)mmoja, na uwashe **Allow GitHub Actions to create and approve pull requests** chini ya **Settings > Actions > General**. Kiolezo kinaomba `contents: write` na `pull-requests: write` kwa kazi yake; huhitaji kubadilisha ruhusa chaguomsingi kwa kila workflow. Ikiwa sera ya shirika inazuia ruhusa hizi au mpangilio huu, mwombe msimamizi kuhusu [GitHub App](#github-app-setup).
4. Endesha workflow tena huku **Preview only** ikiwa haijachaguliwa. Hutoa onyesho la awali, hutafsiri, huendesha `co-op-review --readme-only`, na hutengeneza au kusasisha PR ya tafsiri tu baada ya tafsiri na ukaguzi kufanikiwa. Muhtasari wa workflow una kiungo cha PR.
5. Kagua maneno na mabadiliko ya faili katika PR, kisha iunganishe ukiwa tayari. Workflow haiunganishi kiotomatiki.

PR ina `translations/<language>/README.md` pekee na faili yake ya metadata ya lugha. README ya chanzo hubaki bila kubadilishwa, na viungo vya nyaraka nyingine vinaendelea kuelekeza kwenye nyaraka za chanzo. Maandishi ya PR yanaorodhesha faili zilizobadilishwa na matokeo ya ukaguzi wa muundo. Tafsiri au ukaguzi ukishindwa, kagua muhtasari wa workflow na kumbukumbu za hatua iliyoshindwa; hakuna PR itakayoundwa. Ikiwa hakuna mabadiliko, hakuna haja ya PR mpya.

**Dokezo kuhusu shirika na CI:** GitHub App ni ya hiari, si sharti la umiliki wa shirika. Ukiwa na `GITHUB_TOKEN`, workflow za ombi la kuvuta za kufungua, kusasisha au kufungua tena PR zinahitaji mtumiaji mwenye ruhusa ya kuandika achague **Approve workflows to run**. Workflow za Push hazianzishwi na tokeni hii. Kwa CI ya baadaye isiyohitaji uangalizi, angalia [GitHub App Setup](#github-app-setup) na [workflow triggering rules](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## Mahitaji ya awali

Kabla ya kuunda workflow, sanidi siri za huduma ya AI zinazohitajika na uendeshaji wako wa tafsiri.

Tafsiri ya maandishi inahitaji mtoa huduma mmoja wa modeli ya lugha:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, pamoja na hiari `OPENAI_ORG_ID` na `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, pamoja na hiari `ANTHROPIC_BASE_URL`

Tafsiri ya picha hutumia GPT-6.1 Terra kwa chaguomsingi. [Kagua hatua za uhamishaji](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) kabla ya kuboresha workflow zinazoacha `CO_OP_TRANSLATOR_VISION_PROVIDER`nje. Weka mtoa huduma katika `env` ya hatua ya tafsiri ili kuibadilisha.

- `azure_document_intelligence` hutumia `AZURE_AI_SERVICE_API_KEY` na `AZURE_AI_SERVICE_ENDPOINT` siri pamoja na mtoa huduma wako wa maandishi.
- `azure_openai` (chaguomsingi) hutumia siri za Azure OpenAI zilizo hapo juu. Weka `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` kwa uwekaji maalum wa Terra ulio tofauti na modeli ya mazungumzo.
- `azure_computer_vision` imepitwa na wakati. Image Analysis 4.0 itasitishwa tarehe 25 Septemba 2028.

Angalia [Configuration](configuration.md) na [Azure AI Setup](azure-ai-setup.md) kwa maelezo ya usanidi wa ndani.

## Usanidi wa Kawaida

Baada ya kujaribu workflow ya README, tumia usanidi huu kutafsiri faili za Markdown za hazina katika lugha kadhaa. Huendesha ukaguzi wa Markdown kabla ya kufungua PR na hauhitaji Azure AI Vision.

### Hatua ya 1: Ongeza Siri za Hazina

Katika hazina lengwa, fungua **Settings** > **Secrets and variables** > **Actions**, kisha ongeza siri za mtoa huduma ambazo workflow yako itatumia.

![Chagua Actions secrets](../../../docs/assets/github-actions/select-setting-action.png)

### Hatua ya 2: Wezesha Ruhusa za Workflow

Fungua **Settings** > **Actions** > **General**.

Chini ya **Workflow permissions**:

1. Wezesha **Allow GitHub Actions to create and approve pull requests**.
2. Hifadhi mpangilio huo.

Kazi iliyo hapa chini inaomba `contents: write` na `pull-requests: write` waziwazi. Acha ruhusa chaguomsingi za workflow za hazina bila kubadilishwa. Ikiwa sera ya shirika inazuia uundaji wa PR, mwombe msimamizi kuhusu [GitHub App](#github-app-setup).

### Hatua ya 3: Ongeza Workflow

Unda `.github/workflows/co-op-translator.yml`:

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

Badilisha `TARGET_LANGUAGES` ziwe lugha zinazohitajika na mradi wako. Ukaguzi hutumia Python API kukagua Markdown pekee, sawia na hatua ya tafsiri. Hitilafu ya tafsiri au ukaguzi husimamisha kazi kabla ya kuunda PR. Workflow haiunganishi PR kiotomatiki. Kwa hazina kubwa, ongeza kichujio cha `paths:` chini ya `on.push` ili workflow iendeshwe tu nyaraka zinapobadilika.

### Hiari: daftari na picha

Kwa daftari, ongeza `-nb` kwenye amri ya tafsiri na uweke `notebook=True` katika hatua ya ukaguzi. Kwa maandishi ya picha, pitisha [kichagua mtoa huduma na siri zinazohitajika](#prerequisites) katika `env`ya hatua ya tafsiri, ongeza `-img` kwenye amri, na ongeza `translated_images/` kwenye `add-paths`ya hatua ya PR. Kagua picha zilizotafsiriwa kwa kuzitazama; ukaguzi wa kiotomatiki hauhakikishi maandishi ya picha wala usahihi wa lugha.

## Usanidi wa GitHub App

Tumia GitHub App iliyoidhinishwa ikiwa shirika lako linahitaji utambulisho wa App, au ikiwa PR iliyotengenezwa inahitaji kuanzisha CI inayofuata bila hatua ya `GITHUB_TOKEN` . App haipiti sera ya shirika; wasimamizi bado hudhibiti usakinishaji na ruhusa zake.

### Hatua ya 1: Unda au Sakinisha GitHub App

Tumia App iliyotolewa na shirika ikiwa inapatikana, au unda moja yenye ruhusa za kusoma/na kuandika kwa **Contents** na **Pull requests**. Isakinishe kwenye hazina lengwa kwa idhini yoyote ya shirika inayohitajika.

Rekodi:

- Kitambulisho cha App
- Maudhui ya ufunguo wa faragha

Zihifadhi kama siri za hazina:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### Hatua ya 2: Tengeneza Tokeni ya App

Ongeza hatua hii mara moja kabla ya hatua iliyopo ya ombi la kuvuta. Kwa kiolezo cha README, tumia sharti lilelile la mafanikio ili onyesho la awali na tafsiri zilizoshindwa zisiombe tokeni ya App:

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

Kisha badilisha tu `token` ingizo la hatua iliyopo ya ombi la kuvuta kuwa `${{ steps.generate_token.outputs.token }}`. Acha sharti lake la mafanikio, tawi, maudhui ya PR na `add-paths` bila kubadilishwa. Tokeni ina upeo wa hazina ya sasa kwa chaguomsingi. Unaporekebisha usanidi wa kawaida badala ya kiolezo cha README, acha `if` iliyo hapo juu: workflow hiyo hutumia sharti la mafanikio chaguomsingi, kwa hivyo uundaji wa tokeni na uundaji wa PR hufanyika tu baada ya tafsiri na ukaguzi kufanikiwa.

Angalia [create-github-app-token Action](https://github.com/actions/create-github-app-token/tree/v2) rasmi kwa maelezo kuhusu usakinishaji na ruhusa za tokeni.

## Vikomo vya Runner

Runner zinazopangishwa na GitHub zina muda wa juu zaidi wa kazi. Hazina kubwa au lugha nyingi lengwa zinaweza kuzidi kikomo hicho.

Kwa kazi kubwa za tafsiri:

- Tafsiri lugha chache kwa kila uendeshaji.
- Tumia alama za maudhui kama vile `-md`, `-nb`, au `-img`.
- Tumia runner inayojihostia ikiwa ukubwa wa hazina au ucheleweshaji wa modeli unasababisha runner zinazopangishwa kutotegemeka.

## Ukaguzi katika CI

Tumia `co-op-review` wakati ombi la kuvuta linapaswa kuthibitisha tafsiri zilizotengenezwa bila kuita watoa huduma wa LLM au Vision.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` ni amri ya ukaguzi ya beta inayotumia mbinu thabiti. Ukaguzi na muundo wa matokeo yake unaweza kubadilika, lakini imeundwa kuwa salama kwa CI kwa kuwa haiandiki faili wala kuita watoa huduma wa modeli.
# GitHub Actions

Gamitin ang GitHub Actions kung gusto mong awtomatikong isalin ng isang repository ang binagong dokumentasyon at magbukas ng pull request kasama ang mga nabuong output.

Magsimula sa karaniwang `GITHUB_TOKEN` setup, pati na sa mga repository ng organisasyon kung pinapayagan ng patakaran. Tingnan ang [GitHub App Setup](#github-app-setup) kung nangangailangan ang iyong organisasyon ng pagkakakilanlan ng App o kailangan mo ng awtomatikong pagpapatakbo ng mga kasunod na workflow.

**Mga manu-manong pag-edit:** muling isinasalin ng mga workflow na ito nang buo ang mga binagong source file at maaaring mapalitan ang mga salitang manu-manong inedit sa mga salin ng mga ito. Suriin ang bawat PR bago ito i-merge. Para mapanatili sa antas ng Markdown block ang mga tinanggap na pag-edit, kailangan ng custom na integration sa [Python API translation state provider](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Ang una mong README translation PR

Magsimula sa isang root `README.md` at isang target na wika. Markdown lang ang isinasalin ng workflow na ito, kaya hindi kailangan ang Azure AI Vision.

1. Kopyahin ang [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([tingnan ang template sa GitHub](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) papunta sa `.github/workflows/translate-readme.yml` sa repository na gusto mong isalin, at i-commit ito sa default na branch ng repository na iyon. Ginagamit ng template ang root Action sa `Azure/co-op-translator@main`, na nag-i-install ng CLI mula sa parehong source ref. I-pin ang isang nirepasong commit para matiyak na mauulit ang mga run.
2. Buksan ang **Actions > Translate README > Run workflow**, pumili ng wika, at panatilihing may tsek ang **Preview only** . Suriin ang tantiya sa token sa hakbang ng preview. Hindi tumatawag ng mga model provider, nagsusulat ng mga salin, o gumagawa ng PR ang preview.
3. Idagdag ang mga secret para sa isang [text provider](#prerequisites), at paganahin ang **Allow GitHub Actions to create and approve pull requests** sa ilalim ng **Settings > Actions > General**. Hinihiling ng template ang `contents: write` at `pull-requests: write` para sa job nito; hindi mo kailangang baguhin ang mga default na pahintulot para sa bawat workflow. Kung hinaharang ng patakaran ng organisasyon ang mga pahintulot na ito o ang setting na ito, magtanong sa administrator tungkol sa aprubadong [GitHub App](#github-app-setup).
4. Patakbuhin muli ang workflow nang **Preview only** walang tsek. Nagpi-preview ito, nagsasalin, nagpapatakbo ng `co-op-review --readme-only`, at gumagawa o nag-a-update ng translation PR kapag matagumpay lang ang pagsasalin at pagsusuri. May link sa PR sa buod ng workflow.
5. Suriin ang pagkakasulat at mga pagbabago sa file sa PR, at saka ito i-merge kapag handa na. Hindi awtomatikong nagme-merge ang workflow.

Ang PR ay naglalaman lamang ng `translations/<language>/README.md` at ng metadata file nito para sa wika. Hindi nagbabago ang source README, at patuloy na nakaturo sa mga source document ang mga link papunta sa ibang dokumento. Nakalista sa katawan ng PR ang mga binagong file at resulta ng pagsusuring pang-istruktura. Kung mabigo ang pagsasalin o pagsusuri, tingnan ang buod ng workflow at mga log ng nabigong hakbang; walang gagawing PR. Kung walang mga pagbabago, hindi kailangan ng bagong PR.

**Paalala tungkol sa organisasyon at CI:** Opsyonal ang GitHub App at hindi ito kinakailangan dahil pag-aari ng organisasyon ang repository. Kapag ginamit ang `GITHUB_TOKEN`, kailangan ng pull-request workflow para magbukas, mag-update, o muling magbukas ng PR ng user na may pahintulot sa pagsulat para piliin ang **Approve workflows to run**. Hindi pinapagana ng token na ito ang mga push workflow. Para sa mga kasunod na CI na tumatakbo nang walang manu-manong interbensyon, tingnan ang [GitHub App Setup](#github-app-setup) at ang [mga panuntunan ng GitHub sa pagti-trigger ng workflow](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## Mga Kinakailangan

Bago gawin ang workflow, i-configure ang mga secret ng AI service na kailangan ng pagsasalin.

Kailangan ng pagsasalin ng teksto ng isang language model provider:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, kasama ang opsyonal na `OPENAI_ORG_ID` at `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, kasama ang opsyonal na `ANTHROPIC_BASE_URL`

GPT-6.1 Terra ang default para sa pagsasalin ng larawan. [Tingnan ang mga hakbang sa paglipat](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) bago mag-upgrade ng mga workflow na hindi nagsasama ng `CO_OP_TRANSLATOR_VISION_PROVIDER`. Itakda ang provider sa `env` ng hakbang ng pagsasalin para palitan ito.

- `azure_document_intelligence` gumagamit ng `AZURE_AI_SERVICE_API_KEY` at `AZURE_AI_SERVICE_ENDPOINT` mga secret kasama ng text provider mo.
- `azure_openai` (default) ay gumagamit ng mga secret ng Azure OpenAI sa itaas. Itakda ang `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` para sa custom na Terra deployment na hiwalay sa chat model.
- `azure_computer_vision` hindi na ginagamit. Ititigil ang Image Analysis 4.0 sa Setyembre 25, 2028.

Tingnan ang [Configuration](configuration.md) at [Azure AI Setup](azure-ai-setup.md) para sa mga detalye ng lokal na configuration.

## Karaniwang Setup

Pagkatapos subukan ang README workflow, gamitin ang setup na ito para isalin sa ilang wika ang mga Markdown file ng isang repository. Nagpapatakbo ito ng pagsusuri sa Markdown bago magbukas ng PR at hindi nito kailangan ang Azure AI Vision.

### Hakbang 1: Magdagdag ng mga Secret ng Repository

Sa target mong repository, buksan ang **Settings** > **Secrets and variables** > **Actions**, at idagdag ang mga secret ng provider na gagamitin ng workflow mo.

![Piliin ang Actions secrets](../../../docs/assets/github-actions/select-setting-action.png)

### Hakbang 2: Paganahin ang mga Pahintulot ng Workflow

Buksan ang **Settings** > **Actions** > **General**.

Sa ilalim ng **Workflow permissions**:

1. Paganahin ang **Allow GitHub Actions to create and approve pull requests**.
2. I-save ang setting.

Tahasan na hinihiling ng job sa ibaba ang `contents: write` at `pull-requests: write` . Panatilihing hindi nagbabago ang mga default na pahintulot ng workflow ng repository. Kung hinaharang ng patakaran ng organisasyon ang paggawa ng PR, magtanong sa administrator tungkol sa aprubadong [GitHub App](#github-app-setup).

### Hakbang 3: Idagdag ang Workflow

Gumawa ng `.github/workflows/co-op-translator.yml`:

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

Palitan ang `TARGET_LANGUAGES` ng mga wikang kailangan ng proyekto mo. Ginagamit ng pagsusuri ang Python API para Markdown lang ang tingnan, gaya ng hakbang ng pagsasalin. Ihihinto ng error sa pagsasalin o pagsusuri ang job bago gumawa ng PR. Hindi awtomatikong imi-merge ng workflow ang PR. Para sa malalaking repository, magdagdag ng `paths:` filter sa ilalim ng `on.push` para tumakbo lang ang workflow kapag may pagbabago sa dokumentasyon.

### Opsyonal: mga notebook at larawan

Para sa mga notebook, idagdag ang `-nb` sa command ng pagsasalin at itakda ang `notebook=True` sa hakbang ng pagsusuri. Para sa teksto sa larawan, ipasa ang [pangpili ng provider at mga kinakailangang secret](#prerequisites) sa `env`ng hakbang ng pagsasalin, idagdag ang `-img` sa command, at idagdag ang `translated_images/` sa `add-paths`ng hakbang para sa PR. Biswal na suriin ang mga isinaling larawan; hindi pinatutunayan ng deterministikong pagsusuri ang teksto sa larawan o ang katumpakan ng wika.

## GitHub App Setup

Gumamit ng aprubadong GitHub App kung nangangailangan ang organisasyon mo ng pagkakakilanlan ng App, o kung kailangang mag-trigger ng downstream CI ang nabuong PR nang hindi dumaraan sa hakbang ng `GITHUB_TOKEN` pag-apruba. Hindi nalalampasan ng App ang patakaran ng organisasyon; kontrolado pa rin ng mga administrator ang pag-install at mga pahintulot nito.

### Hakbang 1: Gumawa o Mag-install ng GitHub App

Gumamit ng App na ibinigay ng organisasyon kung mayroon, o gumawa nito na may pahintulot sa pagbasa at/pagsulat sa **Contents** at **Pull requests**. I-install ito sa target na repository nang may anumang kinakailangang pag-apruba ng organisasyon.

Itala ang:

- App ID
- mga nilalaman ng pribadong key

Itago ang mga ito bilang mga secret ng repository:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### Hakbang 2: Gumawa ng App Token

Idagdag ang hakbang na ito kaagad bago ang kasalukuyang hakbang para sa pull request. Para sa README template, gamitin ang parehong kundisyon ng tagumpay para hindi humiling ng App token ang mga preview at nabigong pagsasalin:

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

Pagkatapos, palitan lang ang `token` input ng kasalukuyang hakbang para sa pull request ng `${{ steps.generate_token.outputs.token }}`. Panatilihing hindi nagbabago ang kundisyon ng tagumpay, branch, katawan ng PR, at `add-paths` . Nakatakda bilang default ang token para sa kasalukuyang repository lang. Kapag inaangkop ang karaniwang setup sa halip na ang README template, alisin ang `if` sa itaas: ginagamit ng workflow na iyon ang default na kundisyon ng tagumpay, kaya tumatakbo lang ang paggawa ng token at PR kapag matagumpay ang pagsasalin at pagsusuri.

Tingnan ang opisyal na [create-github-app-token Action](https://github.com/actions/create-github-app-token/tree/v2) para sa mga pahintulot sa pag-install at token.

## Mga Limitasyon ng Runner

May maximum na tagal ng job ang mga runner na hino-host ng GitHub. Maaaring lumampas sa limitasyong iyon ang malalaking repository o maraming target na wika.

Para sa malalaking gawain sa pagsasalin:

- Magsalin ng mas kaunting wika sa bawat run.
- Gumamit ng mga content flag gaya ng `-md`, `-nb`, o `-img`.
- Gumamit ng self-hosted runner kapag hindi maaasahan ang mga runner na hino-host dahil sa laki ng repository o tagal ng pagtugon ng model.

## Pagsusuri sa CI

Gamitin ang `co-op-review` kapag kailangang patunayan ng pull request ang mga nabuong salin nang hindi tumatawag sa mga LLM o Vision provider.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` Isa itong beta na deterministikong utos sa pagsusuri. Maaaring magbago ang mga pagsusuri nito at ang output schema, pero dinisenyo ito para ligtas gamitin sa CI dahil hindi ito nagsusulat ng mga file o tumatawag sa mga model provider.
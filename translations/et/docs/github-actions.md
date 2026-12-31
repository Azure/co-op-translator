# GitHub Actions

Kasutage GitHub Actionsit, kui soovite, et hoidla tõlgiks muudetud dokumentatsiooni automaatselt ja avaks loodud tõlgetega pull request'i.

Alustage tavapärasest `GITHUB_TOKEN` seadistusest, sealhulgas organisatsioonide hoidlates, kui eeskirjad seda lubavad. Vt [GitHub Appi seadistamine](#github-app-setup) kui teie organisatsioon nõuab Appi identiteeti või kui vajate järgnevate töövoogude automaatset käivitamist.

**Inimeste tehtud muudatused:** need töövood tõlgivad muudetud lähtefailid uuesti tervikuna ja võivad tõlgetes käsitsi muudetud sõnastuse üle kirjutada. Vaadake iga PR enne ühendamist üle. Markdowni plokitaseme aktsepteeritud muudatuste säilitamiseks on vaja kohandatud integratsiooni [Pythoni API tõlkeoleku pakkujaga](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Teie esimene README tõlke-PR

Alustage ühest juurkausta `README.md` ja ühest sihtkeelest. See töövoog tõlgib ainult Markdowni, seega Azure AI Visionit pole vaja.

1. Kopeerige [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([vaadake malli GitHubis](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) kausta `.github/workflows/translate-readme.yml` hoidlasse, mida soovite tõlkida, ja kinnitage see hoidla vaikeharusse. Mall kasutab juurtoimingut `Azure/co-op-translator@main`, mis installib CLI sama lähteviite põhjal. Korratavate käivituste jaoks fikseerige üle vaadatud commit.
2. Avage **Actions > Tõlgi README > Käivita töövoog**, valige keel ja jätke valik **Ainult eelvaade** märgituks. Vaadake eelvaate sammus üle tokenite hinnang. Eelvaade ei kutsu mudeliteenuse pakkujaid, kirjuta tõlkeid ega loo PR-i.
3. Lisage ühe [tekstiteenuse pakkuja](#prerequisites)salavõtmed ja lubage valik **Luba GitHub Actionsil pull request'e luua ja kinnitada** jaotises **Seaded > Actions > Üldine**. Mall taotleb oma töö jaoks õigusi `contents: write` ja `pull-requests: write` ; te ei pea muutma kõigi töövoogude vaikeõigusi. Kui organisatsiooni eeskirjad neid õigusi või seda seadet blokeerivad, küsige administraatorilt heakskiidetud [GitHub Appi](#github-app-setup).
4. Käivitage töövoog uuesti nii, et valik **Ainult eelvaade** poleks märgitud. See loob eelvaate, tõlgib ja käivitab `co-op-review --readme-only`ning loob või uuendab tõlke-PR-i alles pärast tõlkimise ja ülevaatuse edukat läbimist. Töövoo kokkuvõttes on link PR-ile.
5. Vaadake PR-is sõnastus ja failimuudatused üle ning ühendage see, kui olete valmis. Töövoog ei ühenda muudatusi automaatselt.

PR sisaldab ainult faili `translations/<language>/README.md` ja selle keele metaandmete faili. Lähte-README jääb muutmata ning lingid teistele dokumentidele viitavad endiselt läh tedokumentidele. PR-i kirjelduses on muudetud failide loend ja struktuuriülevaatuse tulemused. Kui tõlkimine või ülevaatus ebaõnnestub, vaadake töövoo kokkuvõtet ja nurjunud sammu logisid; PR-i ei looda. Kui muudatusi pole, pole uut PR-i vaja.

**Märkus organisatsioonide ja CI kohta:** GitHub App on valikuline ega ole organisatsiooni omamise nõue. Kui kasutate `GITHUB_TOKEN`, nõuavad pull request'i avamise, uuendamise või taasavamise töövood, et kirjutusõigusega kasutaja valiks **Luba töövoogude käivitamine**. Push-töövooge see token ei käivita. Järelevalveta järgnevate CI-töövoogude kohta vaadake [GitHub Appi seadistamine](#github-app-setup) ja GitHubi [töövoogude käivitamise reegleid](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## Eeltingimused

Enne töövoo loomist seadistage AI-teenuse salavõtmed, mida tõlkimine vajab.

Teksti tõlkimiseks on vaja ühte keelemudeli pakkujat:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, lisaks valikuliselt `OPENAI_ORG_ID` ja `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, lisaks valikuliselt `ANTHROPIC_BASE_URL`

Piltide tõlkimiseks kasutatakse vaikimisi GPT-6.1 Terrat. [Enne selliste töövoogude uuendamist, milles puudub](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) kontrollige migratsiooni samme. Määrake pakkuja tõlkimissammu `CO_OP_TRANSLATOR_VISION_PROVIDER`sättega `env` selle tühistamiseks.

- `azure_document_intelligence` kasutab `AZURE_AI_SERVICE_API_KEY` ja `AZURE_AI_SERVICE_ENDPOINT` salavõtmeid lisaks teie tekstiteenuse pakkujale.
- `azure_openai` (vaikimisi) kasutab ülaltoodud Azure OpenAI salavõtmeid. Kohandatud Terra juurutuse jaoks, mis erineb vestlusmudelist, määrake `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` .
- `azure_computer_vision` on aegunud. Image Analysis 4.0 tugi lõpeb 25. septembril 2028.

Vaadake [konfigureerimist](configuration.md) ja [Azure AI seadistamist](azure-ai-setup.md) kohaliku konfiguratsiooni üksikasjade kohta.

## Tavapärane seadistus

Pärast README töövoo proovimist kasutage seda seadistust hoidla Markdown-failide tõlkimiseks mitmesse keelde. Enne PR-i avamist käivitatakse Markdowni ülevaatus ning Azure AI Visionit pole vaja.

### 1. samm: lisage hoidla salavõtmed

Avage sihthoidlas **Seaded** > **Salavõtmed ja muutujad** > **Actions**, ning lisage teenusepakkuja salavõtmed, mida töövoog kasutab.

![Valige Actionsi salavõtmed](../../../docs/assets/github-actions/select-setting-action.png)

### 2. samm: lubage töövoo õigused

Avage **Seaded** > **Actions** > **Üldine**.

Jaotises **Töövoo õigused**:

1. lubage **Luba GitHub Actionsil pull request'e luua ja kinnitada**.
2. Salvestage seade.

Allolev töö taotleb sõnaselgelt õigusi `contents: write` ja `pull-requests: write` . Jätke hoidla töövoogude vaikeõigused muutmata. Kui organisatsiooni eeskirjad PR-ide loomise blokeerivad, küsige administraatorilt heakskiidetud [GitHub Appi](#github-app-setup).

### 3. samm: lisage töövoog

Looge fail `.github/workflows/co-op-translator.yml`:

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

Muutke `TARGET_LANGUAGES` projekti jaoks vajalike keelte loendiks. Ülevaatus kasutab Pythoni API-t ainult Markdowni kontrollimiseks, nagu ka tõlkimissamm. Tõlkimis- või ülevaatusviga peatab töö enne PR-i loomist. Töövoog ei ühenda PR-i automaatselt. Suurte hoidlate puhul lisage `paths:` filter jaotisesse `on.push` et töövoog käivituks ainult dokumentatsiooni muutmisel.

### Valikuline: märkmikud ja pildid

Märkmike puhul lisage tõlkekäsule `-nb` ja määrake ülevaatusetapis `notebook=True` . Piltidel oleva teksti puhul edastage [teenusepakkuja valija ja nõutavad salavõtmed](#prerequisites) tõlkimissammu `env`sättes, lisage käsule `-img` ning PR-sammu `translated_images/` sättesse `add-paths`. Vaadake tõlgitud pildid visuaalselt üle; deterministlik ülevaatus ei kinnita pilditeksti ega keelelist täpsust.

## GitHub Appi seadistamine

Kasutage heakskiidetud GitHub Appi, kui teie organisatsioon nõuab Appi identiteeti või kui loodud PR peab käivitama järgneva CI ilma `GITHUB_TOKEN` kinnitussammuta. App ei möödu organisatsiooni eeskirjadest; administraatorid kontrollivad endiselt selle installimist ja õigusi.

### 1. samm: looge või installige GitHub App

Võimaluse korral kasutage organisatsiooni pakutavat olemasolevat Appi või looge App, millel on lugemis- ja/kirjutamisõigus järgmisele: **Contents** ja **Pull requests**. Installige see sihthoidlasse ja hankige vajaduse korral organisatsiooni heakskiit.

Pange kirja:

- Appi ID
- privaatvõtme sisu

Salvestage need hoidla salavõtmetena:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### 2. samm: looge Appi token

Lisage see samm vahetult enne olemasolevat pull request'i sammu. README malli puhul kasutage sama õnnestumise tingimust, et eelvaated ega nurjunud tõlked ei taotleks Appi tokenit:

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

Seejärel muutke ainult olemasoleva pull request'i sammu `token` sisend väärtuseks `${{ steps.generate_token.outputs.token }}`. Jätke selle õnnestumise tingimus, haru, PR-i sisu ja `add-paths` muutmata. Vaikimisi piirdub token praeguse hoidlaga. Kui kohandate README malli asemel tavapärast seadistust, jätke ülaltoodud `if` välja: see töövoog kasutab vaikimisi õnnestumise tingimust, seega käivitatakse tokeni loomine ja PR-i loomine alles pärast tõlkimise ja ülevaatuse edukat läbimist.

Vaadake ametlikku [create-github-app-token Actionit](https://github.com/actions/create-github-app-token/tree/v2) installimise ja tokeniõiguste kohta.

## Käivitaja piirangud

GitHubi hallatavatel käivitajatel on töö maksimaalse kestuse piirang. Suured hoidlad või paljud sihtkeeled võivad selle piirangu ületada.

Suure tõlketöö korral:

- Tõlkige iga käivitusega vähem keeli.
- Kasutage sisufiltreid, näiteks `-md`, `-nb`, või `-img`.
- Kasutage isehallatavat käivitajat, kui hoidla suurus või mudeli latentsus muudab hallatavad käivitajad ebausaldusväärseks.

## Ülevaatus CI-s

Kasutage `co-op-review` kui pull request peab valideerima loodud tõlked ilma LLM-i või Visioni teenusepakkujaid kutsumata.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` on beetaversioonis olev deterministlik ülevaatuskäsk. Selle kontrollid ja väljundskeem võivad muutuda, kuid see on loodud CI-s ohutult kasutamiseks, sest see ei kirjuta faile ega kutsu mudeliteenuse pakkujaid.
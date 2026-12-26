# GitHub Actions

Použite GitHub Actions, ak chcete, aby sa zmenená dokumentácia v repozitári automaticky preložila a aby sa otvoril pull request s vygenerovanými výstupmi.

Začnite štandardným `GITHUB_TOKEN` nastavením, a to aj pre organizačné repozitáre, v ktorých to pravidlá povoľujú. Pozrite si [Nastavenie aplikácie GitHub App](#github-app-setup) ak vaša organizácia vyžaduje identitu aplikácie alebo potrebujete automatické spúšťanie následných pracovných postupov.

**Úpravy vykonané ľuďmi:** tieto pracovné postupy znova prekladajú celé zmenené zdrojové súbory a môžu prepísať znenie upravené v ich prekladoch. Pred zlúčením skontrolujte každý PR. Zachovanie úprav na úrovni blokov Markdownu vyžaduje vlastnú integráciu s [poskytovateľom stavu prekladov rozhrania Python API](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Váš prvý PR s prekladom súboru README

Začnite jedným koreňovým súborom `README.md` a jedným cieľovým jazykom. Tento pracovný postup prekladá iba Markdown, preto Azure AI Vision nie je potrebné.

1. Skopírujte [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([zobraziť šablónu na GitHube](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) do `.github/workflows/translate-readme.yml` v repozitári, ktorý chcete preložiť, a potvrďte ju do predvolenej vetvy daného repozitára. Šablóna používa koreňovú Action v `Azure/co-op-translator@main`, ktorá inštaluje CLI z toho istého zdrojového odkazu. Pre reprodukovateľné spustenia pripnite skontrolovaný commit.
2. Otvorte **Akcie > Preložiť súbor README > Spustiť pracovný postup**, vyberte jazyk a nechajte možnosť **Iba ukážka** začiarknutú. Skontrolujte odhad tokenov v kroku ukážky. Ukážka nevolá poskytovateľov modelov, nezapisuje preklady ani nevytvára PR.
3. Pridajte tajné kľúče pre jedného [poskytovateľa prekladu textu](#prerequisites)a povoľte možnosť **Povoliť GitHub Actions vytvárať a schvaľovať pull requesty** v časti **Nastavenia > Akcie > Všeobecné**. Šablóna požaduje `contents: write` a `pull-requests: write` pre svoju úlohu; nemusíte meniť predvolené povolenia pre každý pracovný postup. Ak pravidlá organizácie tieto povolenia alebo toto nastavenie blokujú, požiadajte správcu o schválenú [GitHub App](#github-app-setup).
4. Spustite pracovný postup znova s možnosťou **Iba ukážka** vypnutou. Vytvorí ukážku, preloží, spustí `co-op-review --readme-only`a vytvorí alebo aktualizuje PR s prekladom až po úspešnom preklade a kontrole. Súhrn pracovného postupu obsahuje odkaz na PR.
5. Skontrolujte znenie a zmeny súborov v PR a potom ho podľa potreby zlúčte. Pracovný postup zlúčenie nevykoná automaticky.

PR obsahuje iba `translations/<language>/README.md` a súbor s metadátami jazyka. Zdrojový súbor README zostáva nezmenený a odkazy na ďalšie dokumenty naďalej smerujú na zdrojové dokumenty. Telo PR uvádza zmenené súbory a výsledky štrukturálnej kontroly. Ak preklad alebo kontrola zlyhá, prezrite si súhrn pracovného postupu a protokoly neúspešných krokov; PR sa nevytvorí. Ak nedošlo k žiadnym zmenám, nový PR nie je potrebný.

**Poznámka k organizácii a CI:** GitHub App je voliteľná, vlastníctvo organizácie ju nevyžaduje. Pri použití `GITHUB_TOKEN`vyžadujú pracovné postupy pull requestov na otvorenie, aktualizáciu alebo opätovné otvorenie PR, aby používateľ s prístupom na zápis vybral možnosť **Schvaľovať spúšťanie pracovných postupov**. Pracovné postupy push sa týmto tokenom nespúšťajú. Informácie o bezobslužnom následnom CI nájdete v časti [Nastavenie aplikácie GitHub App](#github-app-setup) a v [pravidlách spúšťania pracovných postupov GitHubu](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## Predpoklady

Pred vytvorením pracovného postupu nakonfigurujte tajné kľúče služieb umelej inteligencie potrebné na spustenie prekladu.

Preklad textu vyžaduje jedného poskytovateľa jazykového modelu:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, plus voliteľné `OPENAI_ORG_ID` a `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, plus voliteľné `ANTHROPIC_BASE_URL`

Preklad obrázkov predvolene používa GPT-6.1 Terra. [Skontrolujte kroky migrácie](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) pred aktualizáciou pracovných postupov, v ktorých chýba `CO_OP_TRANSLATOR_VISION_PROVIDER`. Poskytovateľa nastavte v kroku prekladu v položke `env` ak ho chcete prepísať.

- `azure_document_intelligence` používa `AZURE_AI_SERVICE_API_KEY` a `AZURE_AI_SERVICE_ENDPOINT` tajné kľúče spolu s poskytovateľom prekladu textu.
- `azure_openai` (predvolená hodnota) používa vyššie uvedené tajné kľúče Azure OpenAI. Nastavte `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` pre vlastné nasadenie Terra oddelené od chatovacieho modelu.
- `azure_computer_vision` je zastarané. Image Analysis 4.0 prestane byť dostupné 25. septembra 2028.

Pozrite si [Konfiguráciu](configuration.md) a [Nastavenie Azure AI](azure-ai-setup.md) kde nájdete podrobnosti o miestnej konfigurácii.

## Štandardné nastavenie

Po vyskúšaní pracovného postupu pre README použite toto nastavenie na preklad súborov Markdown v repozitári do viacerých jazykov. Pred otvorením PR spustí kontrolu Markdownu a nevyžaduje Azure AI Vision.

### Krok 1: Pridajte tajné kľúče repozitára

V cieľovom repozitári otvorte **Nastavenia** > **Tajné kľúče a premenné** > **Akcie**, a potom pridajte tajné kľúče poskytovateľa, ktorého bude pracovný postup používať.

![Vyberte tajné kľúče akcií](../../../docs/assets/github-actions/select-setting-action.png)

### Krok 2: Povoľte oprávnenia pracovného postupu

Otvorte **Nastavenia** > **Akcie** > **Všeobecné**.

V časti **Oprávnenia pracovného postupu**:

1. Povoľte možnosť **Povoliť GitHub Actions vytvárať a schvaľovať pull requesty**.
2. Uložte nastavenie.

Nasledujúca úloha výslovne požaduje `contents: write` a `pull-requests: write` . Predvolené oprávnenia pracovného postupu v repozitári ponechajte nezmenené. Ak pravidlá organizácie blokujú vytváranie PR, požiadajte správcu o schválenú [GitHub App](#github-app-setup).

### Krok 3: Pridajte pracovný postup

Vytvorte `.github/workflows/co-op-translator.yml`:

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

Zmeňte `TARGET_LANGUAGES` na jazyky, ktoré váš projekt potrebuje. Kontrola používa rozhranie Python API na overenie iba Markdownu, rovnako ako krok prekladu. Chyba pri preklade alebo kontrole zastaví úlohu pred vytvorením PR. Pracovný postup PR automaticky nezlúči. Pri veľkých repozitároch pridajte filter `paths:` v časti `on.push` aby sa pracovný postup spúšťal iba pri zmenách dokumentácie.

### Voliteľné: poznámkové bloky a obrázky

V prípade poznámkových blokov pridajte `-nb` do príkazu prekladu a v kroku kontroly nastavte `notebook=True` . Ak chcete prekladať text v obrázkoch, odovzdajte [výber poskytovateľa a požadované tajné kľúče](#prerequisites) v kroku prekladu v položke `env`, do príkazu pridajte `-img` a do kroku PR pridajte `translated_images/` v položke `add-paths`. Preložené obrázky skontrolujte vizuálne; deterministická kontrola nepotvrdzuje správnosť textu v obrázkoch ani jazykovú presnosť.

## Nastavenie aplikácie GitHub App

Použite schválenú aplikáciu GitHub App, ak vaša organizácia vyžaduje identitu aplikácie alebo ak má vygenerovaný PR spúšťať následné CI bez kroku `GITHUB_TOKEN` . Aplikácia neobchádza pravidlá organizácie; správcovia naďalej riadia jej inštaláciu a povolenia.

### Krok 1: Vytvorte alebo nainštalujte aplikáciu GitHub App

Ak je k dispozícii, použite existujúcu aplikáciu poskytnutú organizáciou alebo vytvorte aplikáciu s prístupom na čítanie a/zápis do **Obsahu** a **Pull requestov**. Nainštalujte ju do cieľového repozitára a získajte všetky požadované schválenia organizácie.

Zaznamenajte si:

- ID aplikácie
- Obsah súkromného kľúča

Uložte ich ako tajné kľúče repozitára:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### Krok 2: Vygenerujte token aplikácie

Pridajte tento krok bezprostredne pred existujúci krok pull requestu. V prípade šablóny README použite rovnakú podmienku úspechu, aby sa pri ukážkach a neúspešných prekladoch nepožadoval token aplikácie:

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

Potom zmeňte iba vstup `token` existujúceho kroku pull requestu na `${{ steps.generate_token.outputs.token }}`. Podmienku úspechu, vetvu, telo PR a `add-paths` ponechajte nezmenené. Token je predvolene obmedzený na aktuálny repozitár. Ak namiesto šablóny README upravujete štandardné nastavenie, vynechajte vyššie uvedený `if` : tento pracovný postup používa predvolenú podmienku úspechu, takže vytvorenie tokenu a PR sa spustí iba po úspešnom preklade a kontrole.

Pozrite si oficiálnu akciu [create-github-app-token](https://github.com/actions/create-github-app-token/tree/v2) kde nájdete informácie o inštalácii a povoleniach tokenu.

## Obmedzenia spúšťacích prostredí

Spúšťacie prostredia hostované GitHubom majú maximálnu dĺžku trvania úlohy. Veľké repozitáre alebo množstvo cieľových jazykov môžu tento limit prekročiť.

Pri rozsiahlych prekladateľských úlohách:

- Prekladajte pri jednom spustení menej jazykov.
- Použite príznaky obsahu, napríklad `-md`, `-nb`, alebo `-img`.
- Ak veľkosť repozitára alebo latencia modelu spôsobuje nespoľahlivosť hostovaných spúšťacích prostredí, použite vlastné spúšťacie prostredie.

## Kontrola v CI

Použite `co-op-review` keď má pull request overiť vygenerované preklady bez volania poskytovateľov LLM alebo Vision.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` je beta príkaz na deterministickú kontrolu. Jeho kontroly a výstupná schéma sa môžu meniť, no je navrhnutý tak, aby bol bezpečný pre CI, pretože nezapisuje súbory ani nevolá poskytovateľov modelov.
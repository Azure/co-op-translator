# GitHub Actions

Bruk GitHub Actions når du vil at et repositorium automatisk skal oversette endret dokumentasjon og åpne en pull-forespørsel med de genererte resultatene.

Begynn med standard `GITHUB_TOKEN` oppsett, også for organisasjonsrepositorier der retningslinjene tillater det. Se [Konfigurasjon av GitHub App](#github-app-setup) hvis organisasjonen krever en App-identitet, eller du trenger automatiske kjøringer av nedstrøms arbeidsflyter.

**Manuelle endringer:** disse arbeidsflytene oversetter endrede kildefiler på nytt i sin helhet og kan overskrive tekst som er redigert i oversettelsene. Gå gjennom hver pull-forespørsel før sammenslåing. Bevaring av godkjente endringer på blokknivå i Markdown krever en tilpasset integrasjon med [leverandøren for oversettelsestilstand i Python API](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Din første pull-forespørsel med en oversatt README

Begynn med én README i rotmappen `README.md` og ett målspråk. Denne arbeidsflyten oversetter bare Markdown, så Azure AI Vision er ikke nødvendig.

1. Kopier [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([vis malen på GitHub](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) til `.github/workflows/translate-readme.yml` i repositoriet du vil oversette, og legg den inn på standardgrenen i repositoriet. Malen bruker rot-handlingen i `Azure/co-op-translator@main`, som installerer CLI fra samme kildekodeversjon. Fest en gjennomgått commit for å få reproduserbare kjøringer.
2. Åpne **Actions > Translate README > Run workflow**, velg et språk, og la **Preview only** være valgt. Gå gjennom tokenestimatet i forhåndsvisningstrinnet. Forhåndsvisningen kaller ikke modelltilbydere, skriver ikke oversettelser og oppretter ikke en pull-forespørsel.
3. Legg til hemmelighetene for én [tekstleverandør](#prerequisites), og aktiver **Allow GitHub Actions to create and approve pull requests** under **Settings > Actions > General**. Malen ber om `contents: write` og `pull-requests: write` for jobben; du trenger ikke å endre standardtillatelsene for alle arbeidsflyter. Hvis organisasjonens retningslinjer blokkerer disse tillatelsene eller denne innstillingen, spør en administrator om en godkjent [GitHub App](#github-app-setup).
4. Kjør arbeidsflyten på nytt med **Preview only** ikke valgt. Den forhåndsviser, oversetter, kjører `co-op-review --readme-only`og oppretter eller oppdaterer en oversettelses-pull-forespørsel først når oversettelsen og gjennomgangen er fullført. Sammendraget av arbeidsflyten inneholder en lenke til pull-forespørselen.
5. Gå gjennom ordlyden og filendringene i pull-forespørselen, og slå den deretter sammen når du er klar. Arbeidsflyten slår den ikke sammen automatisk.

Pull-forespørselen inneholder bare `translations/<language>/README.md` og språkmetadatafilen. Kilde-README-filen forblir uendret, og lenker til andre dokumenter fortsetter å peke til kildedokumentene. Brødteksten i pull-forespørselen viser endrede filer og resultatene av den strukturelle gjennomgangen. Hvis oversettelsen eller gjennomgangen mislykkes, undersøk sammendraget av arbeidsflyten og loggene fra trinnet som mislyktes; ingen pull-forespørsel opprettes. Hvis det ikke er noen endringer, er det ikke nødvendig med en ny pull-forespørsel.

**Merknad om organisasjoner og CI:** En GitHub App er valgfri, ikke et krav for organisasjonsrepositorier. Med `GITHUB_TOKEN`krever arbeidsflyter for pull-forespørsler – når de opprettes, oppdateres eller åpnes på nytt – at en bruker med skrivetilgang velger **Approve workflows to run**. Push-arbeidsflyter utløses ikke av dette tokenet. Se [Konfigurasjon av GitHub App](#github-app-setup) og GitHubs [regler for utløsning av arbeidsflyter](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## Forutsetninger

Før du oppretter arbeidsflyten, konfigurerer du hemmelighetene for AI-tjenestene som oversettelseskjøringen trenger.

Tekstoversettelse krever én språkmodelltilbyder:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, samt valgfritt `OPENAI_ORG_ID` og `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, samt valgfritt `ANTHROPIC_BASE_URL`

Bildeoversettelse bruker GPT-6.1 Terra som standard. [Se gjennom migreringstrinnene](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) før du oppgraderer arbeidsflyter som utelater `CO_OP_TRANSLATOR_VISION_PROVIDER`. Angi leverandøren i oversettelsestrinnets `env` for å overstyre den.

- `azure_document_intelligence` bruker `AZURE_AI_SERVICE_API_KEY` og `AZURE_AI_SERVICE_ENDPOINT` hemmeligheter i tillegg til tekstleverandøren.
- `azure_openai` (standard) bruker Azure OpenAI-hemmelighetene ovenfor. Angi `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` for en tilpasset Terra-distribusjon som er atskilt fra chatmodellen.
- `azure_computer_vision` er avskrevet. Image Analysis 4.0 tas ut av bruk 25. september 2028.

Se [Konfigurasjon](configuration.md) og [Konfigurasjon av Azure AI](azure-ai-setup.md) for detaljer om lokal konfigurasjon.

## Standardoppsett

Når du har prøvd README-arbeidsflyten, bruker du dette oppsettet til å oversette Markdown-filene i et repositorium til flere språk. Den kjører en Markdown-gjennomgang før den åpner en pull-forespørsel, og krever ikke Azure AI Vision.

### Trinn 1: Legg til hemmeligheter i repositoriet

Åpne **Settings** > **Secrets and variables** > **Actions**, i måldrepositoriet, og legg deretter til hemmelighetene for leverandørene arbeidsflyten skal bruke.

![Velg Actions secrets](../../../docs/assets/github-actions/select-setting-action.png)

### Trinn 2: Aktiver tillatelser for arbeidsflyter

Åpne **Settings** > **Actions** > **General**.

Under **Workflow permissions**:

1. Aktiver **Allow GitHub Actions to create and approve pull requests**.
2. Lagre innstillingen.

Jobben nedenfor ber uttrykkelig om `contents: write` og `pull-requests: write` . La standardtillatelsene for arbeidsflyter i repositoriet være uendret. Hvis organisasjonens retningslinjer blokkerer oppretting av pull-forespørsler, spør en administrator om en godkjent [GitHub App](#github-app-setup).

### Trinn 3: Legg til arbeidsflyten

Opprett `.github/workflows/co-op-translator.yml`:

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

Endre `TARGET_LANGUAGES` til språkene prosjektet trenger. Gjennomgangen bruker Python API til å kontrollere bare Markdown, i likhet med oversettelsestrinnet. En feil i oversettelsen eller gjennomgangen stopper jobben før pull-forespørselen opprettes. Arbeidsflyten slår ikke sammen pull-forespørselen automatisk. For store repositorier kan du legge til et `paths:` filter under `on.push` slik at arbeidsflyten bare kjøres når dokumentasjonen endres.

### Valgfritt: Notatbøker og bilder

For notatbøker legger du til `-nb` i oversettelseskommandoen og angir `notebook=True` i gjennomgangstrinnet. For tekst i bilder sender du [leverandørvelgeren og nødvendige hemmeligheter](#prerequisites) i oversettelsestrinnets `env`, legger til `-img` i kommandoen og legger til `translated_images/` i pull-forespørselstrinnets `add-paths`. Kontroller oversatte bilder visuelt; den deterministiske gjennomgangen bekrefter ikke teksten i bilder eller den språklige nøyaktigheten.

## Konfigurasjon av GitHub App

Bruk en godkjent GitHub App hvis organisasjonen krever en App-identitet, eller hvis den genererte pull-forespørselen må utløse nedstrøms CI uten `GITHUB_TOKEN` godkjenningstrinnet. En App omgår ikke organisasjonens retningslinjer; administratorer kontrollerer fortsatt installasjonen og tillatelsene.

### Trinn 1: Opprett eller installer en GitHub App

Bruk en eksisterende App som organisasjonen tilbyr, hvis det finnes en, eller opprett en med lese-/og skrivetilgang til **Contents** og **Pull requests**. Installer den på måldrepositoriet med eventuell nødvendig godkjenning fra organisasjonen.

Noter:

- App-ID
- Innholdet i den private nøkkelen

Lagre dem som hemmeligheter i repositoriet:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### Trinn 2: Generer et App-token

Legg til dette trinnet rett før det eksisterende pull-forespørselstrinnet. For README-malen bruker du den samme suksessbetingelsen, slik at forhåndsvisninger og mislykkede oversettelser ikke ber om et App-token:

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

Endre deretter bare `token` -inndata i det eksisterende pull-forespørselstrinnet til `${{ steps.generate_token.outputs.token }}`. Behold suksessbetingelsen, grenen, brødteksten i pull-forespørselen og `add-paths` uendret. Tokenet er som standard begrenset til det gjeldende repositoriet. Når du tilpasser standardoppsettet i stedet for README-malen, utelater du `if` ovenfor: denne arbeidsflyten bruker standardbetingelsen for suksess, så oppretting av token og pull-forespørsel skjer bare når oversettelsen og gjennomgangen er fullført.

Se den offisielle [handlingen create-github-app-token](https://github.com/actions/create-github-app-token/tree/v2) for informasjon om installasjon og tokentillatelser.

## Begrensninger for kjøringsmiljøet

GitHub-hostede kjøringsmiljøer har en maksimal jobblengde. Store repositorier eller mange målspråk kan overskride denne grensen.

For store oversettelsesjobber:

- Oversett færre språk per kjøring.
- Bruk innholdsflagg som `-md`, `-nb`, eller `-img`.
- Bruk et selvhostet kjøringsmiljø når størrelsen på repositoriet eller modellforsinkelsen gjør GitHub-hostede kjøringsmiljøer upålitelige.

## Gjennomgang i CI

Bruk `co-op-review` når en pull-forespørsel skal validere genererte oversettelser uten å kalle LLM- eller Vision-leverandører.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` er en deterministisk gjennomgangskommando i betaversjon. Kontrollene og utdataenes skjema kan endres, men kommandoen er utviklet for å være trygg i CI fordi den ikke skriver filer eller kaller modelltilbydere.
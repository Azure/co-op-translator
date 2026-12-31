# GitHub Actions

Använd GitHub Actions när du vill att ett repository automatiskt ska översätta ändrad dokumentation och öppna en pull-begäran med de genererade resultaten.

Börja med standard- `GITHUB_TOKEN` konfigurationen, även för organisationsrepositoryn där policyn tillåter det. Se [Konfigurera GitHub App](#github-app-setup) om organisationen kräver en App-identitet eller om du behöver automatiska nedströmskörningar av arbetsflöden.

**Mänskliga redigeringar:** dessa arbetsflöden översätter ändrade källfiler på nytt i sin helhet och kan skriva över formuleringar som redigerats i översättningarna. Granska varje PR innan den slås samman. För att bevara accepterade redigeringar på Markdown-blocknivå krävs en anpassad integrering med [leverantören av översättningstillstånd i Python API](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Din första PR med README-översättningen

Börja med en rot- `README.md` och ett målspråk. Det här arbetsflödet översätter endast Markdown, så Azure AI Vision behövs inte.

1. Kopiera [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([visa mallen på GitHub](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) till `.github/workflows/translate-readme.yml` det repository som du vill översätta och checka in den på repositoryts standardgren. Mallen använder rotåtgärden i `Azure/co-op-translator@main`, som installerar CLI från samma källreferens. Ange en granskad commit för reproducerbara körningar.
2. Öppna **Actions > Translate README > Run workflow**, välj ett språk och låt **Endast förhandsgranskning** vara markerat. Granska tokenuppskattningen i förhandsgranskningssteget. Förhandsgranskningen anropar inte modellleverantörer, skriver inga översättningar och skapar ingen PR.
3. Lägg till hemligheterna för en [textleverantör](#prerequisites)och aktivera **Tillåt GitHub Actions att skapa och godkänna pull-begäranden** under **Settings > Actions > General**. Mallen begär `contents: write` och `pull-requests: write` för sitt jobb; du behöver inte ändra standardbehörigheterna för alla arbetsflöden. Om organisationens policy blockerar dessa behörigheter eller den här inställningen kan du be en administratör om en godkänd [GitHub App](#github-app-setup).
4. Kör arbetsflödet igen med **Endast förhandsgranskning** avmarkerat. Det förhandsgranskar, översätter, kör `co-op-review --readme-only`och skapar eller uppdaterar en översättnings-PR först när översättningen och granskningen har slutförts utan fel. Arbetsflödessammanfattningen innehåller en länk till PR:en.
5. Granska formuleringarna och filändringarna i PR:en och slå sedan samman den när du är redo. Arbetsflödet slår inte samman automatiskt.

PR:en innehåller endast `translations/<language>/README.md` och dess språkmetadatafil. Käll-README-filen förblir oförändrad och länkar till andra dokument fortsätter att peka på källdokumenten. PR-beskrivningen listar ändrade filer och resultat av den strukturella granskningen. Om översättningen eller granskningen misslyckas granskar du arbetsflödessammanfattningen och loggarna från det misslyckade steget; ingen PR skapas. Om det inte finns några ändringar behövs ingen ny PR.

**Information om organisationer och CI:** En GitHub App är valfri, inte ett krav för organisationsägda repositoryn. Med `GITHUB_TOKEN`kräver arbetsflöden för pull-begäranden som öppnar, uppdaterar eller återöppnar en PR att en användare med skrivåtkomst väljer **Godkänn att arbetsflöden körs**. Push-arbetsflöden utlöses inte av den här tokenen. Se [Konfigurera GitHub App](#github-app-setup) och GitHubs [regler för att utlösa arbetsflöden](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## Förutsättningar

Konfigurera AI-tjänstens hemligheter som översättningskörningen behöver innan du skapar arbetsflödet.

Textöversättning kräver en språkmodellleverantör:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, plus valfri `OPENAI_ORG_ID` och `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, plus valfri `ANTHROPIC_BASE_URL`

Bildöversättning använder GPT-6.1 Terra som standard. [Kontrollera migreringsstegen](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) innan du uppgraderar arbetsflöden som utelämnar `CO_OP_TRANSLATOR_VISION_PROVIDER`. Ange leverantören i översättningsstegets `env` för att åsidosätta den.

- `azure_document_intelligence` använder `AZURE_AI_SERVICE_API_KEY` och `AZURE_AI_SERVICE_ENDPOINT` hemligheter tillsammans med textleverantören.
- `azure_openai` (standard) använder Azure OpenAI-hemligheterna ovan. Ange `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` för en anpassad Terra-distribution som är separat från chattmodellen.
- `azure_computer_vision` är föråldrad. Image Analysis 4.0 upphör den 25 september 2028.

Se [Konfiguration](configuration.md) och [Konfigurera Azure AI](azure-ai-setup.md) för information om lokal konfiguration.

## Standardkonfiguration

När du har provat README-arbetsflödet använder du den här konfigurationen för att översätta ett repositorys Markdown-filer till flera språk. Den kör en Markdown-granskning innan en PR öppnas och kräver inte Azure AI Vision.

### Steg 1: Lägg till repositoryhemligheter

Öppna **Settings** > **Secrets and variables** > **Actions**, i målrepositoryt och lägg sedan till de leverantörshemligheter som arbetsflödet ska använda.

![Välj Actions-hemligheter](../../../docs/assets/github-actions/select-setting-action.png)

### Steg 2: Aktivera arbetsflödesbehörigheter

Öppna **Settings** > **Actions** > **General**.

Under **Workflow permissions**:

1. aktiverar du **Tillåt GitHub Actions att skapa och godkänna pull-begäranden**.
2. Spara inställningen.

Jobbet nedan begär `contents: write` och `pull-requests: write` uttryckligen. Låt repositoryts standardbehörigheter för arbetsflöden vara oförändrade. Om organisationens policy blockerar skapandet av PR:er ber du en administratör om en godkänd [GitHub App](#github-app-setup).

### Steg 3: Lägg till arbetsflödet

Skapa `.github/workflows/co-op-translator.yml`:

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

Ändra `TARGET_LANGUAGES` till de språk som projektet behöver. Granskningen använder Python API för att endast kontrollera Markdown, precis som översättningssteget. Ett översättnings- eller granskningsfel stoppar jobbet innan en PR skapas. Arbetsflödet slår inte samman PR:en automatiskt. För stora repositoryn lägger du till ett `paths:` filter under `on.push` så att arbetsflödet endast körs när dokumentationen ändras.

### Valfritt: anteckningsböcker och bilder

För anteckningsböcker lägger du till `-nb` i översättningskommandot och anger `notebook=True` i granskningssteget. För text i bilder skickar du med [leverantörsväljaren och obligatoriska hemligheter](#prerequisites) i översättningsstegets `env`, lägger till `-img` i kommandot och lägger till `translated_images/` i PR-stegets `add-paths`. Granska översatta bilder visuellt; den deterministiska granskningen intygar varken bildtextens riktighet eller den språkliga kvaliteten.

## Konfigurera GitHub App

Använd en godkänd GitHub App när organisationen kräver en App-identitet eller när den genererade PR:en behöver utlösa nedströms-CI utan `GITHUB_TOKEN` godkännandesteget. En App åsidosätter inte organisationspolicyn; administratörer styr fortfarande dess installation och behörigheter.

### Steg 1: Skapa eller installera en GitHub App

Använd en befintlig App som organisationen tillhandahåller när det finns en, eller skapa en med läs/och skrivåtkomst till **Contents** och **Pull requests**. Installera den i målrepositoryt med eventuella godkännanden som organisationen kräver.

Spara:

- App-ID
- Innehållet i den privata nyckeln

Lagra dem som repositoryhemligheter:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### Steg 2: Generera en App-token

Lägg till det här steget omedelbart före det befintliga steget för pull-begäran. Använd samma villkor för lyckat resultat som i README-mallen, så att förhandsgranskningar och misslyckade översättningar inte begär en App-token:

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

Ändra sedan endast det befintliga pull-begäransstegets `token` indata till `${{ steps.generate_token.outputs.token }}`. Behåll villkoret för lyckat resultat, grenen, PR-beskrivningen och `add-paths` oförändrade. Som standard är tokenen begränsad till det aktuella repositoryt. När du anpassar standardkonfigurationen i stället för README-mallen utelämnar du `if` ovan: det arbetsflödet använder standardvillkoret för lyckat resultat, så token- och PR-skapandet körs endast när översättningen och granskningen har slutförts utan fel.

Se den officiella [åtgärden create-github-app-token](https://github.com/actions/create-github-app-token/tree/v2) för information om installation och tokenbehörigheter.

## Begränsningar för körmiljöer

GitHubs värdbaserade körmiljöer har en maximal jobblängd. Stora repositoryn eller många målspråk kan överskrida den gränsen.

För stora översättningsjobb:

- Översätt färre språk per körning.
- Använd innehållsflaggor som `-md`, `-nb`, eller `-img`.
- Använd en egenhanterad körmiljö när repositoryts storlek eller modellens svarstid gör värdbaserade körmiljöer opålitliga.

## Granskning i CI

Använd `co-op-review` när en pull-begäran ska validera genererade översättningar utan att anropa LLM- eller Vision-leverantörer.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` är ett betaversionerat deterministiskt granskningskommando. Kontrollerna och utdataschemat kan komma att ändras, men kommandot är utformat för att vara säkert i CI eftersom det inte skriver filer eller anropar modellleverantörer.
# GitHub Actions

Brug GitHub Actions, når du vil have et repository til automatisk at oversætte ændret dokumentation og åbne en pull request med de genererede resultater.

Start med standardopsætningen `GITHUB_TOKEN` opsætning, også for organisationsrepositories, hvor politikken tillader det. Se [Opsætning af GitHub App](#github-app-setup) hvis din organisation kræver en App-identitet, eller hvis du har brug for automatiske efterfølgende workflowkørsler.

**Menneskelige redigeringer:** disse workflows oversætter ændrede kildefiler igen i deres helhed og kan overskrive formuleringer, der er redigeret i oversættelserne. Gennemgå hver PR, før den flettes. Bevarelse af accepterede redigeringer på blokniveau i Markdown kræver en brugerdefineret integration med [Python API-udbyderen af oversættelsestilstand](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Din første README-oversættelses-PR

Start med en enkelt README-fil i roden `README.md` og ét målsprog. Dette workflow oversætter kun Markdown, så Azure AI Vision er ikke påkrævet.

1. Kopiér [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([se skabelonen på GitHub](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) til `.github/workflows/translate-readme.yml` i det repository, du vil oversætte, og commit den til repositoryets standardgren. Skabelonen bruger root Action i `Azure/co-op-translator@main`, som installerer CLI'en fra den samme kilde-ref. Fastlås en gennemgået commit for at få reproducerbare kørsler.
2. Åbn **Handlinger > Oversæt README > Kør workflow**, vælg et sprog, og lad **Kun forhåndsvisning** være markeret. Gennemgå tokenestimatet i forhåndsvisningstrinnet. Forhåndsvisning kalder ikke modeludbydere, skriver ikke oversættelser og opretter ikke en PR.
3. Tilføj hemmelighederne for én [tekstudbyder](#prerequisites), og aktivér **Tillad GitHub Actions at oprette og godkende pull requests** under **Indstillinger > Handlinger > Generelt**. Skabelonen anmoder om `contents: write` og `pull-requests: write` til sit job; du behøver ikke ændre standardtilladelserne for alle workflows. Hvis organisationspolitikken blokerer disse tilladelser eller denne indstilling, skal du spørge en administrator om en godkendt [GitHub App](#github-app-setup).
4. Kør workflowet igen med **Kun forhåndsvisning** ikke markeret. Det laver en forhåndsvisning, oversætter, kører `co-op-review --readme-only`, og opretter eller opdaterer kun en oversættelses-PR, hvis oversættelsen og gennemgangen lykkes. Workflowoversigten indeholder et link til PR'en.
5. Gennemgå formuleringerne og filændringerne i PR'en, og flet den, når du er klar. Workflowet fletter ikke automatisk.

PR'en indeholder kun `translations/<language>/README.md` og dens sprogmetadatafil. Kilde-README-filen forbliver uændret, og links til andre dokumenter peger fortsat på kildedokumenterne. PR-beskrivelsen viser ændrede filer og resultater af den strukturelle gennemgang. Hvis oversættelsen eller gennemgangen mislykkes, skal du undersøge workflowoversigten og logfilerne fra det mislykkede trin; der oprettes ingen PR. Hvis der ikke er ændringer, er en ny PR ikke nødvendig.

**Bemærkning om organisationer og CI:** En GitHub App er valgfri og ikke et krav, fordi repositoryet ejes af en organisation. Med `GITHUB_TOKEN`, kræver pull request-workflows, der åbner, opdaterer eller genåbner en PR, at en bruger med skriverettigheder vælger **Godkend workflows, der skal køres**. Push-workflows udløses ikke af dette token. Se [Opsætning af GitHub App](#github-app-setup) og GitHubs [regler for udløsning af workflows](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## Forudsætninger

Før du opretter workflowet, skal du konfigurere de AI-tjenestehemmeligheder, som din oversættelseskørsel kræver.

Tekstoversættelse kræver én sprogmodeludbyder:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, samt valgfrit `OPENAI_ORG_ID` og `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, samt valgfrit `ANTHROPIC_BASE_URL`

Billedoversættelse bruger som standard GPT-6.1 Terra. [Se trinnene til migrering](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) før du opgraderer workflows, der udelader `CO_OP_TRANSLATOR_VISION_PROVIDER`. Angiv udbyderen i oversættelsestrinnets `env` for at tilsidesætte den.

- `azure_document_intelligence` bruger `AZURE_AI_SERVICE_API_KEY` og `AZURE_AI_SERVICE_ENDPOINT` hemmeligheder sammen med din tekstudbyder.
- `azure_openai` (standard) bruger Azure OpenAI-hemmelighederne ovenfor. Angiv `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` for en brugerdefineret Terra-udrulning, der er adskilt fra chatmodellen.
- `azure_computer_vision` er forældet. Image Analysis 4.0 udfases den 25. september 2028.

Se [Konfiguration](configuration.md) og [Opsætning af Azure AI](azure-ai-setup.md) for oplysninger om lokal konfiguration.

## Standardopsætning

Når du har afprøvet README-workflowet, kan du bruge denne opsætning til at oversætte et repositorys Markdown-filer til flere sprog. Den kører en Markdown-gennemgang, før den åbner en PR, og kræver ikke Azure AI Vision.

### Trin 1: Tilføj repositoryhemmeligheder

Åbn **Indstillinger** > **Hemmeligheder og variabler** > **Handlinger**, i dit målrepository, og tilføj derefter de udbyderhemmeligheder, som dit workflow skal bruge.

![Vælg Actions-hemmeligheder](../../../docs/assets/github-actions/select-setting-action.png)

### Trin 2: Aktivér workflowtilladelser

Åbn **Indstillinger** > **Handlinger** > **Generelt**.

Under **Workflowtilladelser**:

1. skal du aktivere **Tillad GitHub Actions at oprette og godkende pull requests**.
2. Gem indstillingen.

Jobbet nedenfor anmoder udtrykkeligt om `contents: write` og `pull-requests: write` . Behold repositoryets standardtilladelser for workflows uændret. Hvis organisationspolitikken blokerer oprettelse af PR'er, skal du spørge en administrator om en godkendt [GitHub App](#github-app-setup).

### Trin 3: Tilføj workflowet

Opret `.github/workflows/co-op-translator.yml`:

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

Skift `TARGET_LANGUAGES` til de sprog, dit projekt har brug for. Gennemgangen bruger Python API'en til kun at kontrollere Markdown, ligesom oversættelsestrinnet. En oversættelses- eller gennemgangsfejl stopper jobbet, før der oprettes en PR. Workflowet fletter ikke automatisk PR'en. For store repositories kan du tilføje et `paths:` filter under `on.push` så workflowet kun kører, når dokumentationen ændres.

### Valgfrit: notesbøger og billeder

For notesbøger skal du føje `-nb` til oversættelseskommandoen og angive `notebook=True` i gennemgangstrinnet. For billedtekst skal du angive [udbydervælgeren og de påkrævede hemmeligheder](#prerequisites) i oversættelsestrinnets `env`, føje `-img` til kommandoen og føje `translated_images/` til PR-trinnets `add-paths`. Gennemgå oversatte billeder visuelt; den deterministiske gennemgang godkender ikke billedtekst eller sproglig nøjagtighed.

## Opsætning af GitHub App

Brug en godkendt GitHub App, hvis din organisation kræver en App-identitet, eller hvis den genererede PR skal udløse efterfølgende CI uden `GITHUB_TOKEN` godkendelsestrinnet. En App omgår ikke organisationspolitikken; administratorer styrer stadig dens installation og tilladelser.

### Trin 1: Opret eller installér en GitHub App

Brug en eksisterende App, som organisationen stiller til rådighed, hvis der er en, eller opret en med læse- og/skriveadgang til **Indhold** og **Pull requests**. Installér den på målrepositoryet med eventuelle påkrævede organisationstilladelser.

Notér:

- App-id
- Indholdet af den private nøgle

Gem dem som repositoryhemmeligheder:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### Trin 2: Generér et App-token

Tilføj dette trin umiddelbart før det eksisterende pull request-trin. For README-skabelonen skal du bruge den samme succeskondition, så forhåndsvisninger og mislykkede oversættelser ikke anmoder om et App-token:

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

Skift derefter kun det eksisterende pull request-trins `token` input til `${{ steps.generate_token.outputs.token }}`. Behold dets succeskondition, gren, PR-beskrivelse og `add-paths` uændret. Tokenet er som standard begrænset til det aktuelle repository. Hvis du tilpasser standardopsætningen i stedet for README-skabelonen, skal du udelade ovenstående `if` : dette workflow bruger standardbetingelsen for succes, så oprettelse af token og PR kun køres, når oversættelsen og gennemgangen lykkes.

Se den officielle [create-github-app-token Action](https://github.com/actions/create-github-app-token/tree/v2) for oplysninger om installation og tokentilladelser.

## Begrænsninger for runners

GitHub-hostede runners har en maksimal jobvarighed. Store repositories eller mange målsprog kan overskride denne grænse.

Ved store oversættelsesarbejdsbelastninger:

- Oversæt færre sprog pr. kørsel.
- Brug indholdsflag som `-md`, `-nb`, eller `-img`.
- Brug en selvhostet runner, når repositoryets størrelse eller modelventetid gør hostede runners upålidelige.

## Gennemgang i CI

Brug `co-op-review` når en pull request skal validere genererede oversættelser uden at kalde LLM- eller Vision-udbydere.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` er en deterministisk gennemgangskommando i beta. Dens kontroller og outputskema kan ændre sig, men den er designet til at være sikker i CI, fordi den ikke skriver filer eller kalder modeludbydere.
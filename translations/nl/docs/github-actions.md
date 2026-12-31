# GitHub Actions

Gebruik GitHub Actions wanneer je wilt dat een repository gewijzigde documentatie automatisch vertaalt en een pull request opent met de gegenereerde uitvoer.

Begin met de standaard `GITHUB_TOKEN` installatie, ook voor organisatierepositories waar het beleid dit toestaat. Zie [GitHub App Setup](#github-app-setup) wanneer je organisatie een App-identiteit vereist of wanneer je automatische downstream-workflowruns nodig hebt.

**Bewerkingen door mensen:** deze workflows vertalen gewijzigde bronbestanden volledig opnieuw en kunnen aangepaste formuleringen in vertalingen overschrijven. Controleer elke PR voordat je deze samenvoegt. Behoud van geaccepteerde bewerkingen op Markdown-blokniveau vereist een aangepaste integratie met de [Python API translation state provider](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Je eerste README-vertaal-PR

Begin met één README in de hoofdmap `README.md` en één doeltaal. Deze workflow vertaalt alleen Markdown, dus Azure AI Vision is niet vereist.

1. Kopieer [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([bekijk de sjabloon op GitHub](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) naar `.github/workflows/translate-readme.yml` in de repository die je wilt vertalen en commit het bestand naar de standaardbranch van die repository. De sjabloon gebruikt de root Action in `Azure/co-op-translator@main`, die de CLI installeert vanaf dezelfde bronreferentie. Pin een gecontroleerde commit voor reproduceerbare runs.
2. Open **Actions > README vertalen > Workflow uitvoeren**, kies een taal en laat **Alleen voorbeeld** aangevinkt. Controleer de tokenschating in de voorbeeldstap. De voorbeeldweergave roept geen modelproviders aan, schrijft geen vertalingen weg en maakt geen PR aan.
3. Voeg de secrets toe voor één [tekstprovider](#prerequisites)en schakel in **GitHub Actions toestaan pull requests te maken en goed te keuren** onder **Settings > Actions > General**. De sjabloon vraagt voor de taak om `contents: write` en `pull-requests: write` ; je hoeft de standaardmachtigingen niet voor elke workflow te wijzigen. Als het organisatiebeleid deze machtigingen of deze instelling blokkeert, vraag dan een beheerder naar een goedgekeurde [GitHub App](#github-app-setup).
4. Voer de workflow opnieuw uit met **Alleen voorbeeld** uitgeschakeld. De workflow toont een voorbeeld, vertaalt, voert `co-op-review --readme-only`uit en maakt of werkt een vertaal-PR alleen bij nadat de vertaling en controle zijn geslaagd. De workflowsamenvatting bevat een link naar de PR.
5. Controleer de formulering en bestandswijzigingen in de PR en voeg deze samen wanneer je klaar bent. De workflow voegt de PR niet automatisch samen.

De PR bevat alleen `translations/<language>/README.md` en het bijbehorende taalmetadatabestand. De bron-README blijft ongewijzigd en links naar andere documenten blijven naar de brondocumenten verwijzen. De PR-beschrijving vermeldt de gewijzigde bestanden en de resultaten van de structurele controle. Als de vertaling of controle mislukt, bekijk dan de workflowsamenvatting en de logboeken van de mislukte stap; er wordt geen PR aangemaakt. Als er geen wijzigingen zijn, is er geen nieuwe PR nodig.

**Opmerking over organisaties en CI:** Een GitHub App is optioneel en niet vereist omdat een repository eigendom is van een organisatie. Met `GITHUB_TOKEN`vereisen workflows voor pull requests die een PR openen, bijwerken of opnieuw openen dat een gebruiker met schrijftoegang **Workflows goedkeuren om ze uit te voeren**. Push-workflows worden niet geactiveerd door dit token. Zie voor unattended downstream-CI [GitHub App Setup](#github-app-setup) en de [regels voor het activeren van workflows van GitHub](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## Vereisten

Configureer voordat je de workflow maakt de secrets voor de AI-service die je vertaalrun nodig heeft.

Voor tekstvertaling is één taalmodelprovider vereist:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, plus optioneel `OPENAI_ORG_ID` en `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, plus optioneel `ANTHROPIC_BASE_URL`

Afbeeldingsvertaling gebruikt standaard GPT-6.1 Terra. [Controleer de migratiestappen](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) voordat je workflows bijwerkt die `CO_OP_TRANSLATOR_VISION_PROVIDER`weglaten. Stel de provider in via de `env` van de vertaalstap om deze te overschrijven.

- `azure_document_intelligence` gebruikt `AZURE_AI_SERVICE_API_KEY` en `AZURE_AI_SERVICE_ENDPOINT` secrets naast je tekstprovider.
- `azure_openai` (standaard) gebruikt de bovenstaande Azure OpenAI-secrets. Stel `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` in voor een aangepaste Terra-implementatie die losstaat van het chatmodel.
- `azure_computer_vision` is verouderd. Image Analysis 4.0 wordt op 25 september 2028 buiten gebruik gesteld.

Zie [Configuratie](configuration.md) en [Azure AI Setup](azure-ai-setup.md) voor details over de lokale configuratie.

## Standaardinstallatie

Probeer na de README-workflow deze installatie om de Markdown-bestanden van een repository naar meerdere talen te vertalen. Voordat er een PR wordt geopend, wordt een Markdown-controle uitgevoerd. Azure AI Vision is niet vereist.

### Stap 1: Repositorysecrets toevoegen

Open in je do repository **Settings** > **Secrets and variables** > **Actions**, en voeg vervolgens de providersecrets toe die je workflow gaat gebruiken.

![Selecteer Actions-secrets](../../../docs/assets/github-actions/select-setting-action.png)

### Stap 2: Workflowmachtigingen inschakelen

Open **Settings** > **Actions** > **General**.

Schakel onder **Workflow permissions**:

1. de optie in **GitHub Actions toestaan pull requests te maken en goed te keuren**.
2. Sla de instelling op.

De onderstaande taak vraagt expliciet om `contents: write` en `pull-requests: write` . Laat de standaardworkflowmachtigingen van de repository ongewijzigd. Als het organisatiebeleid het maken van PR's blokkeert, vraag dan een beheerder naar een goedgekeurde [GitHub App](#github-app-setup).

### Stap 3: Workflow toevoegen

Maak `.github/workflows/co-op-translator.yml`:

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

Wijzig `TARGET_LANGUAGES` in de talen die je project nodig heeft. De controle gebruikt de Python API om alleen Markdown te controleren, net als de vertaalstap. Bij een vertaal- of controlefout stopt de taak voordat er een PR wordt aangemaakt. De workflow voegt de PR niet automatisch samen. Voeg voor grote repositories een `paths:` filter toe onder `on.push` zodat de workflow alleen wordt uitgevoerd wanneer de documentatie verandert.

### Optioneel: notebooks en afbeeldingen

Voeg voor notebooks `-nb` toe aan de vertaalopdracht en stel `notebook=True` in de controlestap in. Geef voor tekst in afbeeldingen de [providerselector en vereiste secrets door](#prerequisites) in de `env`van de vertaalstap, voeg `-img` toe aan de opdracht en voeg `translated_images/` toe aan de `add-paths`van de PR-stap. Controleer vertaalde afbeeldingen visueel; de deterministische controle bevestigt niet de tekst in afbeeldingen of de taalkundige nauwkeurigheid.

## GitHub App Setup

Gebruik een goedgekeurde GitHub App wanneer je organisatie een App-identiteit vereist, of wanneer de gegenereerde PR downstream-CI moet activeren zonder de `GITHUB_TOKEN` goedkeuringsstap. Een App omzeilt het organisatiebeleid niet; beheerders bepalen nog steeds de installatie en machtigingen ervan.

### Stap 1: Een GitHub App maken of installeren

Gebruik indien beschikbaar een bestaande App van de organisatie, of maak er een met lees-/schrijftoegang tot **Contents** en **Pull requests**. Installeer deze op de doelrepository en vraag indien nodig goedkeuring van de organisatie aan.

Noteer:

- App-ID
- Inhoud van de privésleutel

Sla deze op als repositorysecrets:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### Stap 2: Een App-token genereren

Voeg deze stap direct vóór de bestaande pull-requeststap toe. Gebruik voor de README-sjabloon dezelfde succesvoorwaarde, zodat er voor voorbeelden en mislukte vertalingen geen App-token wordt aangevraagd:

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

Wijzig vervolgens alleen de bestaande `token` invoer van de pull-requeststap in `${{ steps.generate_token.outputs.token }}`. Laat de succesvoorwaarde, branch, PR-beschrijving en `add-paths` ongewijzigd. Het token is standaard beperkt tot de huidige repository. Laat bij het aanpassen van de standaardinstallatie in plaats van de README-sjabloon de bovenstaande `if` weg: die workflow gebruikt de standaard succesvoorwaarde, zodat het token alleen wordt aangemaakt en de PR alleen wordt aangemaakt nadat de vertaling en controle zijn geslaagd.

Zie de officiële [create-github-app-token Action](https://github.com/actions/create-github-app-token/tree/v2) voor installatie- en tokenmachtigingen.

## Runnerlimieten

GitHub-hosted runners hebben een maximale taakduur. Grote repositories of veel doeltalen kunnen die limiet overschrijden.

Voor grote vertaalworkloads:

- Vertaal minder talen per run.
- Gebruik inhoudsopties zoals `-md`, `-nb`, of `-img`.
- Gebruik een self-hosted runner wanneer de repositorygrootte of modelvertraging hosted runners onbetrouwbaar maakt.

## Controleren in CI

Gebruik `co-op-review` wanneer een pull request de gegenereerde vertalingen moet controleren zonder LLM- of Vision-providers aan te roepen.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` is een bètaopdracht voor deterministische controle. De controles en het uitvoerschema kunnen veranderen, maar de opdracht is ontworpen voor veilig gebruik in CI omdat deze geen bestanden schrijft en geen modelproviders aanroept.
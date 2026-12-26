# AGENTS.md

## Projectoverzicht

Co‑op Translator is een Python-opdrachtregelprogramma en GitHub Actions-workflow die Markdown-bestanden, Jupyter-notebooks en tekst in afbeeldingen naar meerdere talen vertaalt. De uitvoer wordt geordend in taalspecifieke mappen en vertalingen blijven gesynchroniseerd met de brontekst. Het project is opgezet als een door Poetry beheerde bibliotheek met CLI-ingangspunten.

### Architectuuroverzicht

- CLI-ingangspunten (`translate`, `migrate-links`, `evaluate`) roepen een uniforme CLI aan die vertaal-, linkmigratie- en evaluatieworkflows uitvoert.
- De configuratielader leest `.env` en detecteert automatisch de LLM-provider (Azure OpenAI of OpenAI) en, indien aangevraagd, de geconfigureerde provider voor afbeeldingsvertaling.
- De vertaalkern verwerkt Markdown en notebooks; de vision-pijplijn haalt tekst uit afbeeldingen wanneer `-img` wordt gebruikt.
- Uitvoer wordt geordend in `translations/<lang>/` voor tekst en `translated_images/` voor afbeeldingen, met behoud van de oorspronkelijke structuur.

### Belangrijke technologieën en frameworks

- Python 3.11–3.14, Poetry voor pakketbeheer
- CLI: `click`
- LLM/AI-SDK's: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- Vision: Azure AI Vision, Document Intelligence Read of Azure OpenAI
- HTTP en gegevens: `httpx`, `pydantic`
- Afbeeldingsverwerking: `pillow`, `opencv-python`, `matplotlib`
- Hulpmiddelen: `pytest`, `black`, `ruff`

## Installatieopdrachten

### Vereisten

- Python 3.11–3.14
- Azure-abonnement (optioneel, voor Azure AI-services)
- Internettoegang voor LLM/Vision-API's (bijv. Azure OpenAI/OpenAI, Azure AI Vision)

### Optie A: Poetry (aanbevolen)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### Optie B: pip/venv

```bash
# Create & activate virtual environment
python -m venv .venv
# Windows
.venv\\Scripts\\activate
# Linux/macOS
# source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# (Optional) Editable install for local development
pip install -e .
```

## Gebruik voor eindgebruikers

### Docker (gepubliceerde image)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

Opmerkingen:
- Het standaard-ingangspunt is `translate`. Overschrijf dit met `--entrypoint migrate-links` voor linkmigratie.
- Zorg ervoor dat de zichtbaarheid van het GHCR-pakket op Public staat, zodat anonieme pulls mogelijk zijn.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### Omgevingsconfiguratie

Maak een `.env` bestand aan in de hoofdmap van de repository en geef inloggegevens op/eindpunten voor het gekozen taalmodel en (optioneel) vision-service. Raadpleeg voor provider-specifieke configuratie `docs/azure-ai-setup.md`.

### Vereiste omgevingsvariabelen

Er moet ten minste één LLM-provider zijn geconfigureerd. Configureer voor afbeeldingsvertaling een vision-provider.

- Azure OpenAI (tekstvertaling):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (alternatief voor tekstvertaling):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (optioneel)
  - `OPENAI_CHAT_MODEL_ID` (vereist bij gebruik van de OpenAI-provider)
  - `OPENAI_BASE_URL` (optioneel; standaard ingesteld op `https://api.openai.com/v1`)

- Kies een provider voor afbeeldingsvertaling bij gebruik van `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (standaard) gebruikt GPT-6.1 Terra op Azure OpenAI voor zowel herkenning als vertaling. Hiervoor zijn afbeeldingsinvoer, JSON-modus en een lage redeneerinspanning vereist. Laat de afzonderlijke OCR-inloggegevens achterwege in deze modus.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` selecteert Document Intelligence Read (`2024-11-30`). Alleen expliciet `azure_computer_vision` gebruikt de verouderde Image Analysis.
  - `AZURE_AI_SERVICE_API_KEY` (aanbevolen) of de verouderde `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

Voorbeeld `.env` fragment:

```bash
# Custom Terra deployment for image translation
AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME="<your-terra-deployment>"

# Azure OpenAI (primary option)
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<your-azure-openai>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# OpenAI (alternative option)
OPENAI_API_KEY="..."
OPENAI_ORG_ID="..."            # optional
OPENAI_CHAT_MODEL_ID="gpt-4o"   # required when using OpenAI
OPENAI_BASE_URL="https://api.openai.com/v1" # optional
```

Opmerkingen:

- De tool detecteert automatisch welke LLM-provider beschikbaar is; configureer Azure OpenAI of OpenAI.
- Voor afzonderlijke OCR zijn zowel `AZURE_AI_SERVICE_API_KEY` als `AZURE_AI_SERVICE_ENDPOINT`.
- De CLI geeft een duidelijke foutmelding als vereiste variabelen ontbreken.

## Ontwikkelworkflow

- De broncode staat onder `src/co_op_translator`; tests staan onder `tests/`.
- Belangrijkste CLI's (geïnstalleerd via ingangspunten):

```bash
# Translate content to one or more languages (space‑separated codes)
translate -l "fr es de"

# Restrict by content type
translate -l "ja" -md            # only Markdown
translate -l "ko" -nb            # only notebooks
translate -l "zh" -md -img       # Markdown + images

# Update links in previously translated notebooks/Markdown
migrate-links -l "all" -y
```

Zie aanvullende gebruiksdocumentatie in `docs/`.

## Testinstructies

Voer tests uit vanuit de hoofdmap van de repository. Voor sommige tests zijn mogelijk API-inloggegevens vereist; sla deze tests indien nodig over.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

Optionele dekking (vereist `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## Richtlijnen voor codestijl

- Formatter: Black (geconfigureerd in `pyproject.toml`, regellengte 88)
- Linter: Ruff (geconfigureerd in `pyproject.toml`, regellengte 120)
- Typecontrole: mypy (configuratie aanwezig; inschakelen indien geïnstalleerd)

Opdrachten:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Orden Python-bronbestanden onder `src/`, tests onder `tests/`en gebruik bij voorkeur expliciete imports binnen de pakketnamespace (`co_op_translator.*`).

## Build en implementatie

Buildartefacten worden gepubliceerd naar `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

Automatisering via GitHub Actions wordt ondersteund; zie:

- `docs/github-actions.md`

### Containerimage (GHCR)

- Officiële image: `ghcr.io/azure/co-op-translator:<tag>`
- Tags: `latest` (op main), semantische tags zoals `vX.Y.Z`, en een `sha` tag
- Meerdere architecturen: `linux/amd64, linux/arm64` ondersteund via Buildx
- Dockerfile-patroon: bouw afhankelijkheidswheels in de builder (met `build-essential` en `python3-dev`) en installeer vanuit de lokale wheelhouse in de runtime (`pip install --no-index --find-links=/wheels`)
- Workflow: `.github/workflows/docker-publish.yml` bouwt en pusht naar GHCR

## Beveiligingsoverwegingen

- Bewaar API-sleutels en eindpunten in `.env` of in de geheime gegevens van je CI-omgeving; commit nooit geheimen.
- Gebruik voor afbeeldingsvertaling inloggegevens voor de geselecteerde vision-provider.
- Controleer de quota van providers/en snelheidslimieten bij het uitvoeren van grote vertaalbatches.

## Richtlijnen voor pull-aanvragen

### Voordat je indient

1. **Test je wijzigingen:**
   - Voer gewijzigde notebooks volledig uit
   - Controleer of alle cellen zonder fouten worden uitgevoerd
   - Controleer of de uitvoer geschikt is

2. **Documentatie bijwerken:**
   - Werk `README.md` bij als je nieuwe concepten toevoegt
   - Voeg bij complexe code opmerkingen toe aan notebooks
   - Zorg dat Markdown-cellen het doel uitleggen

3. **Bestandswijzigingen:**
   - Commit geen `.env` bestanden (gebruik `.env.example`)
   - Commit geen `venv/` of `__pycache__/` mappen
   - Behoud notebookuitvoer wanneer deze concepten verduidelijkt
   - Verwijder tijdelijke bestanden en back-upnotebooks (`*-backup.ipynb`)

4. **Stijl en opmaak:**
   - Volg de richtlijnen voor stijl en opmaak
   - Voer `poetry run black .` en `poetry run ruff check .` uit om problemen met stijl en opmaak te controleren

5. **Voeg/tests bijwerken en CLI-help aanpassen:**
   - Voeg tests toe of werk ze bij wanneer gedrag verandert
   - Zorg dat de CLI-help overeenkomt met de wijzigingen


### Commitbericht en samenvoegstrategie

Standaard gebruiken we Squash and Merge. Het uiteindelijke squash-commitbericht moet deze opbouw volgen:

```bash
<type>: <description> (#<PR number>)
```

Toegestane typen:
- `Docs` — documentatie-updates
- `Build` — buildsysteem, afhankelijkheden, configuratie/CI
- `Core` — kernfunctionaliteit en functies (bijv. `src/co_op_translator/core`)

Voorbeelden:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

Opmerkingen:
- PR-titels krijgen vaak automatisch een voorvoegsel op basis van labels; controleer of het gegenereerde voorvoegsel juist is.

### Indeling van PR-titels

Gebruik duidelijke, beknopte titels. Gebruik bij voorkeur dezelfde structuur als voor het uiteindelijke squash-commitbericht:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## Foutopsporing en probleemoplossing

- Veelvoorkomende problemen en oplossingen: `docs/troubleshooting.md`
- Ondersteunde talen en opmerkingen (inclusief lettertypen/bekende problemen): `docs/supported-languages.md`
- Voer bij linkproblemen in notebooks opnieuw uit: `migrate-links -l "all" -y`

## Opmerkingen voor agents

- Gebruik bij voorkeur Poetry voor reproduceerbare omgevingen; gebruik anders `requirements.txt`.
- Geef bij het aanroepen van CLI's in CI vereiste geheimen door via omgevingsvariabelen of `.env` injectie.
- Voor gebruikers van monorepo's fungeert deze repository als een zelfstandig pakket; afstemming met subpakketten is niet nodig.

- Richtlijn voor meerdere architecturen: behoud `linux/arm64` wanneer ARM-gebruikers (Apple Silicon/ARM-servers) als doel hebben; anders `linux/amd64` is alleen voldoende voor de eenvoud.
- Verwijs gebruikers naar Docker Quick Start in `README.md` wanneer ze liever containers gebruiken; neem Bash- en PowerShell-varianten op vanwege verschillen in aanhalingstekens.
# AGENTS.md

## Prosjektoversikt

Co‑op Translator er et Python-kommandolinjeverktøy og en GitHub Actions-arbeidsflyt som oversetter Markdown-filer, Jupyter-notatbøker og tekst i bilder til flere språk. Verktøyet organiserer resultatene i språkspesifikke mapper og holder oversettelsene synkronisert med kildeinnholdet. Prosjektet er strukturert som et Poetry-administrert bibliotek med CLI-inngangspunkter.

### Arkitekturoversikt

- CLI-inngangspunkter (`translate`, `migrate-links`, `evaluate`) starter et enhetlig CLI-verktøy som sender videre til oversettelses-, lenkemigrerings- og evalueringsflyter.
- Konfigurasjonsinnleseren leser `.env` og oppdager automatisk LLM-leverandøren (Azure OpenAI eller OpenAI) og, hvis ønskelig, den konfigurerte leverandøren for bildeoversettelse.
- Oversettelseskjernen håndterer Markdown og notatbøker; synspipelinen trekker ut tekst fra bilder når `-img` brukes.
- Resultater organiseres i `translations/<lang>/` for tekst og `translated_images/` for bilder, samtidig som den opprinnelige strukturen bevares.

### Viktige teknologier og rammeverk

- Python 3.11–3.14, Poetry for pakkehåndtering
- CLI: `click`
- LLM/AI SDK-er: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- Syn: Azure AI Vision, Document Intelligence Read eller Azure OpenAI
- HTTP og data: `httpx`, `pydantic`
- Bildebehandling: `pillow`, `opencv-python`, `matplotlib`
- Verktøy: `pytest`, `black`, `ruff`

## Oppsettskommandoer

### Forutsetninger

- Python 3.11–3.14
- Azure-abonnement (valgfritt, for Azure AI-tjenester)
- Internett-tilgang for LLM/Vision-API-er (f.eks. Azure OpenAI/OpenAI, Azure AI Vision)

### Alternativ A: Poetry (anbefalt)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### Alternativ B: pip/venv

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

## Bruk for sluttbrukere

### Docker (publisert avbildning)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

Merknader:
- Standardinngangspunktet er `translate`. Overstyr med `--entrypoint migrate-links` for lenkemigrering.
- Kontroller at GHCR-pakkens synlighet er satt til Public for anonyme nedlastinger.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### Miljøkonfigurasjon

Opprett en `.env` fil i roten av repositoriet, og oppgi legitimasjon/endepunkter for den valgte språkmodellen og (eventuelt) synstjeneste. Se `docs/azure-ai-setup.md`.

### Nødvendige miljøvariabler

Minst én LLM-leverandør må være konfigurert. For bildeoversettelse må du konfigurere en synsleverandør.

- Azure OpenAI (tekstoversettelse):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (alternativ for tekstoversettelse):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (valgfritt)
  - `OPENAI_CHAT_MODEL_ID` (kreves når OpenAI-leverandøren brukes)
  - `OPENAI_BASE_URL` (valgfritt; standard er `https://api.openai.com/v1`)

- Velg en leverandør for bildeoversettelse når du bruker `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (standard) bruker GPT-6.1 Terra på Azure OpenAI til både gjenkjenning og oversettelse. Dette krever bildeinndata, JSON-modus og lav innsats for resonnering. Utelat separat OCR-legitimasjon i denne modusen.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` velger Document Intelligence Read (`2024-11-30`). Bare eksplisitt `azure_computer_vision` bruker utdatert Image Analysis.
  - `AZURE_AI_SERVICE_API_KEY` (foretrukket) eller eldre `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

Eksempel `.env` kodebit:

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

Merknader:

- Verktøyet oppdager automatisk hvilken LLM-leverandør som er tilgjengelig; konfigurer enten Azure OpenAI eller OpenAI.
- Separat OCR krever både `AZURE_AI_SERVICE_API_KEY` og `AZURE_AI_SERVICE_ENDPOINT`.
- CLI-verktøyet viser en tydelig feilmelding hvis nødvendige variabler mangler.

## Utviklingsarbeidsflyt

- Kildekoden ligger under `src/co_op_translator`; tester ligger under `tests/`.
- Primære CLI-verktøy (installert via inngangspunkter):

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

Se ytterligere dokumentasjon om bruk i `docs/`.

## Instruksjoner for testing

Kjør tester fra roten av repositoriet. Enkelte tester kan kreve API-legitimasjon; hopp over dem ved behov.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

Valgfri dekning (krever `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## Retningslinjer for kodestil

- Formateringsverktøy: Black (konfigurert i `pyproject.toml`, linjelengde 88)
- Lint-verktøy: Ruff (konfigurert i `pyproject.toml`, linjelengde 120)
- Typesjekking: mypy (konfigurasjon finnes; aktiver hvis installert)

Kommandoer:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Organiser Python-kildekode under `src/`, tester under `tests/`, og foretrekk eksplisitte importer innenfor pakkens navnerom (`co_op_translator.*`).

## Bygging og distribusjon

Byggartefakter publiseres til `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

Automatisering via GitHub Actions støttes; se:

- `docs/github-actions.md`

### Containeravbildning (GHCR)

- Offisiell avbildning: `ghcr.io/azure/co-op-translator:<tag>`
- Tagger: `latest` (på main), semantiske tagger som `vX.Y.Z`, og en `sha` tagg
- Flere arkitekturer: `linux/amd64, linux/arm64` støttes via Buildx
- Dockerfile-mønster: bygg avhengighetshjul i builder (med `build-essential` og `python3-dev`) og installer fra lokalt wheelhouse i runtime (`pip install --no-index --find-links=/wheels`)
- Arbeidsflyt: `.github/workflows/docker-publish.yml` bygger og sender til GHCR

## Sikkerhetshensyn

- Oppbevar API-nøkler og endepunkter i `.env` eller i CI-hemmelighetslageret ditt; legg aldri inn hemmeligheter i kildekoden.
- For bildeoversettelse må du bruke legitimasjon for den valgte synsleverandøren.
- Valider leverandørens kvoter/og hastighetsbegrensninger ved kjøring av store oversettelsesbatcher.

## Retningslinjer for pull requests

### Før innsending

1. **Test endringene dine:**
   - Kjør berørte notatbøker fullstendig
   - Kontroller at alle celler kjøres uten feil
   - Kontroller at resultatene er passende

2. **Dokumentasjonsoppdateringer:**
   - Oppdater `README.md` hvis du legger til nye konsepter
   - Legg til kommentarer i notatbøker for komplisert kode
   - Sørg for at Markdown-celler forklarer hensikten

3. **Filendringer:**
   - Unngå å legge til `.env` filer (bruk `.env.example`)
   - Ikke legg til `venv/` eller `__pycache__/` kataloger
   - Behold utdata fra notatbøker når de illustrerer konsepter
   - Fjern midlertidige filer og sikkerhetskopier av notatbøker (`*-backup.ipynb`)

4. **Stil og formatering:**
   - Følg retningslinjene for stil og formatering
   - Kjør `poetry run black .` og `poetry run ruff check .` for å kontrollere stil- og formateringsproblemer

5. **Legg til/oppdater tester og CLI-hjelpetekst:**
   - Legg til eller oppdater tester når du endrer atferd
   - Sørg for at CLI-hjelpeteksten samsvarer med endringene


### Commit-melding og sammenslåingsstrategi

Vi bruker Squash and Merge som standard. Den endelige squash-commit-meldingen skal følge dette formatet:

```bash
<type>: <description> (#<PR number>)
```

Tillatte typer:
- `Docs` — dokumentasjonsoppdateringer
- `Build` — byggesystem, avhengigheter, konfigurasjon/CI
- `Core` — kjernefunksjonalitet og funksjoner (f.eks. `src/co_op_translator/core`)

Eksempler:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

Merknader:
- PR-titler får ofte automatisk prefiks basert på etiketter; kontroller at det genererte prefikset er riktig.

### Format for PR-tittel

Bruk tydelige og konsise titler. Følg helst samme struktur som den endelige squash-commit-meldingen:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## Feilsøking

- Vanlige problemer og løsninger: `docs/troubleshooting.md`
- Støttede språk og merknader (inkludert skrifttyper/kjente problemer): `docs/supported-languages.md`
- Kjør på nytt hvis det oppstår lenkeproblemer i notatbøker: `migrate-links -l "all" -y`

## Merknader for agenter

- Foretrekk Poetry for reproduserbare miljøer; bruk ellers `requirements.txt`.
- Når du kjører CLI-verktøy i CI, oppgi nødvendige hemmeligheter via miljøvariabler eller `.env` injisering.
- For monorepo-brukere fungerer dette repositoriet som en frittstående pakke; det er ikke nødvendig å koordinere med underpakker.

- Veiledning for flere arkitekturer: behold `linux/arm64` når ARM-brukere (Apple Silicon/ARM-servere) er et mål; ellers `linux/amd64` alene er tilstrekkelig for enkelhets skyld.
- Vis brukere til Docker Quick Start i `README.md` når de foretrekker å bruke containere; ta med varianter for Bash og PowerShell på grunn av forskjeller i sitering.
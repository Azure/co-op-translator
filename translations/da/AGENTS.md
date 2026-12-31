# AGENTS.md

## Projektoversigt

Co‑op Translator er et Python-kommandolinjeværktøj og en GitHub Actions-arbejdsgang, der oversætter Markdown-filer, Jupyter-notebooks og tekst i billeder til flere sprog. Det organiserer output i sprogspecifikke mapper og holder oversættelser synkroniseret med kildeindholdet. Projektet er struktureret som et Poetry-administreret bibliotek med CLI-indgangspunkter.

### Arkitekturoversigt

- CLI-indgangspunkter (`translate`, `migrate-links`, `evaluate`) starter en samlet CLI, der videresender til oversættelses-, linkmigrerings- og evalueringsforløb.
- Konfigurationsindlæseren læser `.env` og registrerer automatisk LLM-udbyderen (Azure OpenAI eller OpenAI) og, hvis det ønskes, den konfigurerede udbyder til billedoversættelse.
- Oversættelseskernen håndterer Markdown og notebooks; visionspipelinen udtrækker tekst fra billeder, når `-img` bruges.
- Output organiseres i `translations/<lang>/` til tekst og `translated_images/` til billeder, mens den oprindelige struktur bevares.

### Vigtige teknologier og frameworks

- Python 3.11–3.14, Poetry til pakkehåndtering
- CLI: `click`
- LLM/AI-SDK'er: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- Vision: Azure AI Vision, Document Intelligence Read eller Azure OpenAI
- HTTP og data: `httpx`, `pydantic`
- Billedbehandling: `pillow`, `opencv-python`, `matplotlib`
- Værktøjer: `pytest`, `black`, `ruff`

## Opsætningskommandoer

### Forudsætninger

- Python 3.11–3.14
- Azure-abonnement (valgfrit, til Azure AI-tjenester)
- Internetadgang til LLM/Vision-API'er (f.eks. Azure OpenAI/OpenAI, Azure AI Vision)

### Mulighed A: Poetry (anbefalet)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### Mulighed B: pip/venv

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

## Brug for slutbrugere

### Docker (offentliggjort image)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

Bemærkninger:
- Standardindgangspunktet er `translate`. Tilsidesæt med `--entrypoint migrate-links` til linkmigrering.
- Sørg for, at GHCR-pakkens synlighed er offentlig, så den kan hentes anonymt.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### Miljøkonfiguration

Opret en `.env` fil i roden af arkivet, og angiv legitimationsoplysninger/endepunkter for den valgte sprogmodel og (eventuelt) visionstjeneste. Se `docs/azure-ai-setup.md`.

### Påkrævede miljøvariabler

Der skal være konfigureret mindst én LLM-udbyder. Til billedoversættelse skal du konfigurere en visionsudbyder.

- Azure OpenAI (tekstoversættelse):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (alternativ til tekstoversættelse):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (valgfrit)
  - `OPENAI_CHAT_MODEL_ID` (påkrævet ved brug af OpenAI-udbyderen)
  - `OPENAI_BASE_URL` (valgfrit; standarden er `https://api.openai.com/v1`)

- Vælg en udbyder til billedoversættelse, når du bruger `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (standard) bruger GPT-6.1 Terra på Azure OpenAI til både genkendelse og oversættelse. Det kræver billedinput, JSON-tilstand og lav ræsonneringsindsats. Udelad de separate OCR-legitimationsoplysninger i denne tilstand.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` vælger Document Intelligence Read (`2024-11-30`). Kun eksplicit `azure_computer_vision` bruger den forældede Image Analysis.
  - `AZURE_AI_SERVICE_API_KEY` (foretrukket) eller ældre `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

Eksempel `.env` kodestykke:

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

Bemærkninger:

- Værktøjet registrerer automatisk den tilgængelige LLM-udbyder; konfigurer enten Azure OpenAI eller OpenAI.
- Separat OCR kræver både `AZURE_AI_SERVICE_API_KEY` og `AZURE_AI_SERVICE_ENDPOINT`.
- CLI'en viser en tydelig fejl, hvis påkrævede variabler mangler.

## Udviklingsarbejdsgang

- Kildekoden findes under `src/co_op_translator`; test under `tests/`.
- Primære CLI'er (installeret via indgangspunkter):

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

Se yderligere dokumentation om brug i `docs/`.

## Testinstruktioner

Kør test fra arkivets rodmappe. Nogle test kan kræve API-legitimationsoplysninger; spring dem over efter behov.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

Valgfri dækningsrapport (kræver `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## Retningslinjer for kodestil

- Formattering: Black (konfigureret i `pyproject.toml`, linjelængde 88)
- Linter: Ruff (konfigureret i `pyproject.toml`, linjelængde 120)
- Typekontrol: mypy (konfiguration findes; aktivér, hvis installeret)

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

Organiser Python-kildefiler under `src/`, test under `tests/`, og foretræk eksplicitte importer inden for pakkens navnerum (`co_op_translator.*`).

## Bygning og udrulning

Byggeartefakter offentliggøres til `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

Automatisering via GitHub Actions understøttes; se:

- `docs/github-actions.md`

### Containerimage (GHCR)

- Officielt image: `ghcr.io/azure/co-op-translator:<tag>`
- Tags: `latest` (på main), semantiske tags som `vX.Y.Z`og en `sha` tag
- Multiarkitektur: `linux/amd64, linux/arm64` understøttes via Buildx
- Dockerfile-mønster: byg afhængighedshjul i builder (med `build-essential` og `python3-dev`) og installer fra det lokale wheelhouse i runtime (`pip install --no-index --find-links=/wheels`)
- Arbejdsgang: `.github/workflows/docker-publish.yml` bygger og skubber til GHCR

## Sikkerhedsovervejelser

- Opbevar API-nøgler og endepunkter i `.env` eller i din CI-hemmelighedslager; commit aldrig hemmeligheder.
- Til billedoversættelse skal du bruge legitimationsoplysninger til den valgte visionsudbyder.
- Kontrollér udbyderkvoter/hastighedsgrænser ved kørsel af store oversættelsesbatcher.

## Retningslinjer for pull requests

### Før indsendelse

1. **Test dine ændringer:**
   - Kør de berørte notebooks helt igennem
   - Kontrollér, at alle celler køres uden fejl
   - Kontrollér, at output er passende

2. **Dokumentationsopdateringer:**
   - Opdatér `README.md` hvis du tilføjer nye begreber
   - Tilføj kommentarer i notebooks til kompleks kode
   - Sørg for, at Markdown-celler forklarer formålet

3. **Filændringer:**
   - Undgå at committe `.env` filer (brug `.env.example`)
   - Commit ikke `venv/` eller `__pycache__/` mapper
   - Behold notebook-output, når det illustrerer begreber
   - Fjern midlertidige filer og sikkerhedskopier af notebooks (`*-backup.ipynb`)

4. **Stil og formatering:**
   - Følg retningslinjerne for stil og formatering
   - Kør `poetry run black .` og `poetry run ruff check .` for at kontrollere stil- og formateringsproblemer

5. **Tilføj/opdatér test og CLI-hjælp:**
   - Tilføj eller opdatér test, når adfærd ændres
   - Sørg for, at CLI-hjælpen stemmer overens med ændringerne


### Commitmeddelelse og merge-strategi

Vi bruger Squash and Merge som standard. Den endelige squash-commitmeddelelse skal følge dette format:

```bash
<type>: <description> (#<PR number>)
```

Tilladte typer:
- `Docs` — dokumentationsopdateringer
- `Build` — byggesystem, afhængigheder, konfiguration/CI
- `Core` — kernefunktionalitet og funktioner (f.eks. `src/co_op_translator/core`)

Eksempler:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

Bemærkninger:
- PR-titler får ofte automatisk et præfiks baseret på etiketter; kontrollér, at det genererede præfiks er korrekt.

### Format for PR-titler

Brug tydelige, præcise titler. Foretræk samme struktur som den endelige squash-commit:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## Fejlfinding og problemløsning

- Almindelige problemer og løsninger: `docs/troubleshooting.md`
- Understøttede sprog og bemærkninger (herunder skrifttyper/kendte problemer): `docs/supported-languages.md`
- Kør følgende igen ved problemer med links i notebooks: `migrate-links -l "all" -y`

## Bemærkninger til agenter

- Foretræk Poetry for reproducerbare miljøer; brug ellers `requirements.txt`.
- Når du kører CLI'er i CI, skal du angive påkrævede hemmeligheder via miljøvariabler eller `.env` indsættelse.
- For brugere af monorepoer fungerer dette arkiv som en selvstændig pakke; koordinering med underpakker er ikke nødvendig.

- Vejledning til multiarkitektur: behold `linux/arm64` når ARM-brugere (Apple Silicon/ARM-servere) er et mål; ellers `linux/amd64` er tilstrækkeligt af hensyn til enkelheden.
- Henvis brugere til Docker Quick Start i `README.md` hvis de foretrækker at bruge containere; medtag Bash- og PowerShell-varianter på grund af forskelle i citering.
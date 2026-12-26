# AGENTS.md

## Projektöversikt

Co‑op Translator är ett Python-kommandoradsverktyg och ett GitHub Actions-arbetsflöde som översätter Markdown-filer, Jupyter-notebookar och text i bilder till flera språk. Verktyget organiserar utdata i språkspecifika mappar och håller översättningarna synkroniserade med källinnehållet. Projektet är strukturerat som ett Poetry-hanterat bibliotek med CLI-ingångspunkter.

### Arkitekturöversikt

- CLI-ingångspunkter (`translate`, `migrate-links`, `evaluate`) anropa ett enhetligt CLI som dirigerar vidare till översättnings-, länkflyttnings- och utvärderingsflöden.
- Konfigurationsläsaren läser `.env` och identifierar automatiskt LLM-leverantören (Azure OpenAI eller OpenAI) och, om det efterfrågas, den konfigurerade leverantören för bildöversättning.
- Översättningskärnan hanterar Markdown och notebookar; visionspipelinen extraherar text från bilder när `-img` används.
- Utdata organiseras i `translations/<lang>/` för text och `translated_images/` för bilder, med den ursprungliga strukturen bevarad.

### Viktiga tekniker och ramverk

- Python 3.11–3.14, Poetry för paketering
- CLI: `click`
- LLM/AI-SDK:er: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- Vision: Azure AI Vision, Document Intelligence Read eller Azure OpenAI
- HTTP och data: `httpx`, `pydantic`
- Bildhantering: `pillow`, `opencv-python`, `matplotlib`
- Verktyg: `pytest`, `black`, `ruff`

## Installationskommandon

### Förutsättningar

- Python 3.11–3.14
- Azure-prenumeration (valfritt, för Azure AI-tjänster)
- Internetåtkomst för LLM/Vision-API:er (t.ex. Azure OpenAI/OpenAI, Azure AI Vision)

### Alternativ A: Poetry (rekommenderas)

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

## Användning för slutanvändare

### Docker (publicerad avbildning)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

Obs!
- Standardingångspunkten är `translate`. Åsidosätt med `--entrypoint migrate-links` för länkflyttning.
- Se till att GHCR-paketets synlighet är Public för anonyma hämtningar.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### Miljökonfiguration

Skapa en `.env` fil i rotmappen för arkivet och ange autentiseringsuppgifter/slutpunkter för den språkmodell du valt och (eventuellt) visionstjänst. Information om leverantörsspecifik konfiguration finns i `docs/azure-ai-setup.md`.

### Obligatoriska miljövariabler

Minst en LLM-leverantör måste konfigureras. För bildöversättning ska en visionsleverantör konfigureras.

- Azure OpenAI (textöversättning):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (alternativ för textöversättning):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (valfritt)
  - `OPENAI_CHAT_MODEL_ID` (obligatoriskt när OpenAI-leverantören används)
  - `OPENAI_BASE_URL` (valfritt; standardvärdet är `https://api.openai.com/v1`)

- Välj en leverantör för bildöversättning när du använder `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (standard) använder GPT-6.1 Terra på Azure OpenAI för både igenkänning och översättning. Det kräver bildindata, JSON-läge och låg resonemangsintensitet. Utelämna separata OCR-autentiseringsuppgifter i detta läge.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` väljer Document Intelligence Read (`2024-11-30`). Endast uttryckligt `azure_computer_vision` använder föråldrad Image Analysis.
  - `AZURE_AI_SERVICE_API_KEY` (rekommenderat) eller äldre `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

Exempel `.env` kodavsnitt:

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

Obs!

- Verktyget identifierar automatiskt tillgänglig LLM-leverantör; konfigurera antingen Azure OpenAI eller OpenAI.
- Separat OCR kräver både `AZURE_AI_SERVICE_API_KEY` och `AZURE_AI_SERVICE_ENDPOINT`.
- CLI:t visar ett tydligt fel om obligatoriska variabler saknas.

## Utvecklingsarbetsflöde

- Källkoden finns under `src/co_op_translator`; tester finns under `tests/`.
- Primära CLI:er (installeras via ingångspunkter):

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

Se ytterligare användningsdokumentation i `docs/`.

## Testinstruktioner

Kör tester från arkivets rotmapp. Vissa tester kan kräva API-autentiseringsuppgifter; hoppa över dem vid behov.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

Valfri kodtäckning (kräver `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## Riktlinjer för kodstil

- Formaterare: Black (konfigurerad i `pyproject.toml`, radlängd 88)
- Linter: Ruff (konfigurerad i `pyproject.toml`, radlängd 120)
- Typkontroller: mypy (konfiguration finns; aktivera om det är installerat)

Kommandon:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Organisera Python-källkod under `src/`, tester under `tests/`, och föredra explicita importer inom paketets namnrymd (`co_op_translator.*`).

## Bygg och distribution

Byggartefakter publiceras till `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

Automatisering via GitHub Actions stöds; se:

- `docs/github-actions.md`

### Containeravbildning (GHCR)

- Officiell avbildning: `ghcr.io/azure/co-op-translator:<tag>`
- Taggar: `latest` (på main), semantiska taggar som `vX.Y.Z`, och en `sha` tagg
- Flera arkitekturer: `linux/amd64, linux/arm64` stöds via Buildx
- Dockerfile-mönster: bygg beroendehjul i byggsteget (med `build-essential` och `python3-dev`) installera från det lokala hjulförrådet i körningssteget (`pip install --no-index --find-links=/wheels`)
- Arbetsflöde: `.github/workflows/docker-publish.yml` bygger och pushar till GHCR

## Säkerhetsöverväganden

- Förvara API-nycklar och slutpunkter i `.env` eller i CI-tjänstens hemlighetslagring; checka aldrig in hemligheter.
- Använd autentiseringsuppgifter för den valda visionsleverantören vid bildöversättning.
- Kontrollera leverantörernas kvoter/och hastighetsbegränsningar när du kör stora översättningsjobb.

## Riktlinjer för pull requests

### Innan du skickar in

1. **Testa ändringarna:**
   - Kör berörda notebookar helt
   - Kontrollera att alla celler körs utan fel
   - Kontrollera att utdata är lämpliga

2. **Dokumentationsuppdateringar:**
   - Uppdatera `README.md` om du lägger till nya begrepp
   - Lägg till kommentarer i notebookar för komplex kod
   - Se till att Markdown-celler förklarar syftet

3. **Filändringar:**
   - Undvik att checka in `.env` filer (använd `.env.example`)
   - Checka inte in `venv/` eller `__pycache__/` mappar
   - Behåll notebook-utdata när de demonstrerar koncept
   - Ta bort temporära filer och säkerhetskopior av notebookar (`*-backup.ipynb`)

4. **Stil och formatering:**
   - Följ riktlinjerna för stil och formatering
   - Kör `poetry run black .` och `poetry run ruff check .` för att kontrollera stil- och formateringsproblem

5. **Lägg till/uppdatera tester och CLI-hjälp:**
   - Lägg till eller uppdatera tester när beteendet ändras
   - Se till att CLI-hjälpen stämmer överens med ändringarna


### Commit-meddelande och sammanfogningsstrategi

Vi använder Squash and Merge som standard. Det slutliga squash-commit-meddelandet ska följa detta format:

```bash
<type>: <description> (#<PR number>)
```

Tillåtna typer:
- `Docs` — dokumentationsuppdateringar
- `Build` — byggsystem, beroenden, konfiguration/CI
- `Core` — kärnfunktionalitet och funktioner (t.ex.,” `src/co_op_translator/core`)

Exempel:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

Obs!
- PR-titlar får ofta automatiskt ett prefix baserat på etiketter; kontrollera att det genererade prefixet stämmer.

### Format för PR-titel

Använd tydliga och koncisa titlar. Föredra samma struktur som det slutliga squash-commit-meddelandet:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## Felsökning och problemhantering

- Vanliga problem och lösningar: `docs/troubleshooting.md`
- Språk som stöds och information (inklusive teckensnitt/kända problem): `docs/supported-languages.md`
- Kör följande igen vid länkproblem i notebookar: `migrate-links -l "all" -y`

## Anvisningar för agenter

- Föredra Poetry för reproducerbara miljöer; använd annars `requirements.txt`.
- När du kör CLI:er i CI ska obligatoriska hemligheter anges via miljövariabler eller `.env` injektion.
- För användare av monorepon fungerar detta arkiv som ett fristående paket; ingen samordning mellan delpaket behövs.

- Vägledning för flera arkitekturer: behåll `linux/arm64` när ARM-användare (Apple Silicon/ARM-servrar) är målplattformar; annars `linux/amd64` räcker endast för enkelhetens skull.
- Hänvisa användare till Docker Quick Start i `README.md` när de föredrar att använda containrar; ta med varianter för Bash och PowerShell på grund av skillnader i citattecken.
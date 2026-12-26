# AGENTS.md

## Pangkalahatang-ideya ng Proyekto

Ang Co‑op Translator ay isang Python command-line tool at workflow ng GitHub Actions na nagsasalin ng mga Markdown file, Jupyter notebook, at teksto sa mga larawan sa maraming wika. Inaayos nito ang mga output sa mga folder na nakalaan sa bawat wika at pinananatiling naka-synchronize ang mga pagsasalin sa pinagmulang nilalaman. Nakaayos ang proyekto bilang library na pinamamahalaan ng Poetry at may mga entry point para sa CLI.

### Pangkalahatang-ideya ng arkitektura

- Mga entry point ng CLI (`translate`, `migrate-links`, `evaluate`) gumagamit ng pinag-isang CLI na namamahagi ng mga gawain sa pagsasalin, paglilipat ng link, at pagsusuri.
- Binabasa ng loader ng configuration ang `.env` at awtomatikong tinutukoy ang provider ng LLM (Azure OpenAI o OpenAI) at, kung hiniling, ang naka-configure na provider ng pagsasalin ng larawan.
- Pinangangasiwaan ng core ng pagsasalin ang Markdown at mga notebook; kinukuha ng vision pipeline ang teksto mula sa mga larawan kapag ginagamit ang `-img` .
- Inaayos ang mga output sa `translations/<lang>/` para sa teksto at `translated_images/` para sa mga larawan, habang pinananatili ang orihinal na estruktura.

### Mga pangunahing teknolohiya at framework

- Python 3.11–3.14, Poetry para sa packaging
- CLI: `click`
- LLM/Mga AI SDK: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- Vision: Azure AI Vision, Document Intelligence Read, o Azure OpenAI
- HTTP at datos: `httpx`, `pydantic`
- Pagpoproseso ng larawan: `pillow`, `opencv-python`, `matplotlib`
- Mga tool: `pytest`, `black`, `ruff`

## Mga Utos sa Pag-setup

### Mga Kinakailangan

- Python 3.11–3.14
- Subscription sa Azure (opsyonal, para sa mga serbisyo ng Azure AI)
- Internet access para sa mga API ng LLM/at Vision (hal., Azure OpenAI/OpenAI, Azure AI Vision)

### Opsyon A: Poetry (inirerekomenda)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### Opsyon B: pip/venv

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

## Paggamit ng End User

### Docker (inilathalang image)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

Mga tala:
- Ang default na entry point ay `translate`. I-override gamit ang `--entrypoint migrate-links` para sa paglilipat ng link.
- Tiyaking Public ang visibility ng package sa GHCR para makapag-pull nang hindi nagpapakilala.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### Pag-configure ng kapaligiran

Gumawa ng `.env` file sa root ng repository at ilagay ang mga kredensyal/at mga endpoint para sa napili mong language model at (opsyonal na) serbisyo ng vision. Para sa pag-setup na partikular sa provider, tingnan ang `docs/azure-ai-setup.md`.

### Mga Kinakailangang Environment Variable

Dapat naka-configure ang kahit isang provider ng LLM. Para sa pagsasalin ng larawan, mag-configure ng provider ng vision.

- Azure OpenAI (pagsasalin ng teksto):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (alternatibo para sa pagsasalin ng teksto):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (opsyonal)
  - `OPENAI_CHAT_MODEL_ID` (kinakailangan kapag ginagamit ang provider ng OpenAI)
  - `OPENAI_BASE_URL` (opsyonal; default ay `https://api.openai.com/v1`)

- Pumili ng provider ng pagsasalin ng larawan kapag ginagamit ang `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (default) gumagamit ng GPT-6.1 Terra sa Azure OpenAI para sa pagkilala at pagsasalin. Nangangailangan ito ng input na larawan, JSON mode, at mababang antas ng pagsisikap sa pangangatwiran. Huwag isama ang hiwalay na mga kredensyal ng OCR sa mode na ito.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` pinipili ang Document Intelligence Read (`2024-11-30`). Tanging tahasang `azure_computer_vision` ang gumagamit ng hindi na sinusuportahang Image Analysis.
  - `AZURE_AI_SERVICE_API_KEY` (mas mainam) o legacy `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

Halimbawa `.env` snippet:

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

Mga tala:

- Awtomatikong tinutukoy ng tool ang available na provider ng LLM; i-configure ang Azure OpenAI o OpenAI.
- Nangangailangan ang hiwalay na OCR ng parehong `AZURE_AI_SERVICE_API_KEY` at `AZURE_AI_SERVICE_ENDPOINT`.
- Magpapakita ang CLI ng malinaw na error kung may nawawalang kinakailangang variable.

## Workflow sa Pag-develop

- Nasa ilalim ng `src/co_op_translator`ang source code; nasa ilalim naman ng `tests/`.
- Mga pangunahing CLI (na ini-install sa pamamagitan ng mga entry point):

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

Tingnan ang mga karagdagang dokumento sa paggamit sa `docs/`.

## Mga Tagubilin sa Pagsubok

Patakbuhin ang mga pagsubok mula sa root ng repository. Maaaring mangailangan ng mga kredensyal ng API ang ilang pagsubok; laktawan ang mga iyon kung kinakailangan.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

Opsyonal na coverage (nangangailangan ng `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## Mga Alituntunin sa Estilo ng Code

- Formatter: Black (naka-configure sa `pyproject.toml`, haba ng linya na 88)
- Linter: Ruff (naka-configure sa `pyproject.toml`, haba ng linya na 120)
- Pagsusuri ng mga uri: mypy (may configuration; paganahin kung naka-install)

Mga utos:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Ayusin ang mga source ng Python sa ilalim ng `src/`, mga pagsubok sa ilalim ng `tests/`, at mas piliin ang mga tahasang import sa loob ng namespace ng package (`co_op_translator.*`).

## Pagbuo at Pag-deploy

Inilalathala ang mga artifact ng build sa `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

Sinusuportahan ang automation sa pamamagitan ng GitHub Actions; tingnan ang:

- `docs/github-actions.md`

### Container Image (GHCR)

- Opisyal na image: `ghcr.io/azure/co-op-translator:<tag>`
- Mga tag: `latest` (sa main), mga semantic tag gaya ng `vX.Y.Z`, at isang `sha` tag
- Multi-arch: `linux/amd64, linux/arm64` sinusuportahan sa pamamagitan ng Buildx
- Pattern ng Dockerfile: bumuo ng mga wheel ng dependency sa builder (gamit ang `build-essential` at `python3-dev`) at mag-install mula sa lokal na wheelhouse sa runtime (`pip install --no-index --find-links=/wheels`)
- Workflow: `.github/workflows/docker-publish.yml` bumubuo at nagtutulak ng mga image sa GHCR

## Mga Pagsasaalang-alang sa Seguridad

- Itago ang mga API key at endpoint sa `.env` o sa imbakan ng mga lihim ng CI; huwag kailanman mag-commit ng mga lihim.
- Para sa pagsasalin ng larawan, gumamit ng mga kredensyal para sa napiling provider ng vision.
- Tiyakin ang mga quota ng provider/at limitasyon sa rate kapag nagpapatakbo ng malalaking batch ng pagsasalin.

## Mga Alituntunin sa Pull Request

### Bago Magsumite

1. **Subukan ang iyong mga pagbabago:**
   - Patakbuhin nang buo ang mga naapektuhang notebook
   - Tiyaking naipapatupad ang lahat ng cell nang walang error
   - Suriing angkop ang mga output

2. **Mga update sa dokumentasyon:**
   - I-update ang `README.md` kung magdaragdag ng mga bagong konsepto
   - Magdagdag ng mga komento sa mga notebook para sa masalimuot na code
   - Tiyaking ipinapaliwanag ng mga Markdown cell ang layunin

3. **Mga pagbabago sa file:**
   - Iwasang mag-commit ng `.env` mga file (gumamit ng `.env.example`)
   - Huwag mag-commit ng `venv/` o `__pycache__/` mga direktoryo
   - Panatilihin ang mga output ng notebook kapag nagpapakita ang mga ito ng mga konsepto
   - Alisin ang mga pansamantalang file at backup na notebook (`*-backup.ipynb`)

4. **Estilo at pag-format:**
   - Sundin ang mga alituntunin sa estilo at pag-format
   - Patakbuhin ang `poetry run black .` at `poetry run ruff check .` upang tingnan kung may mga isyu sa estilo at pag-format

5. **Magdagdag ng/i-update ang mga pagsubok at tulong ng CLI:**
   - Magdagdag o mag-update ng mga pagsubok kapag nagbabago ang gawi
   - Panatilihing naaayon ang tulong ng CLI sa mga pagbabago


### Mensahe ng commit at estratehiya sa pagsasama

Squash and Merge ang ginagamit namin bilang default. Dapat sundin ng huling squash commit message ang format na ito:

```bash
<type>: <description> (#<PR number>)
```

Mga pinapahintulutang uri:
- `Docs` — mga update sa dokumentasyon
- `Build` — sistema ng build, mga dependency, configuration/CI
- `Core` — pangunahing functionality at mga feature (hal., `src/co_op_translator/core`)

Mga halimbawa:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

Mga tala:
- Madalas na awtomatikong nilalagyan ng prefix ang mga pamagat ng PR batay sa mga label; tiyaking tama ang nabuong prefix.

### Format ng Pamagat ng PR

Gumamit ng malinaw at maikling mga pamagat. Mas piliin ang kaparehong estruktura ng huling squash commit:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## Pagde-debug at Pag-troubleshoot

- Mga karaniwang isyu at solusyon: `docs/troubleshooting.md`
- Mga sinusuportahang wika at tala (kasama ang mga font/mga kilalang isyu): `docs/supported-languages.md`
- Para sa mga isyu sa link sa mga notebook, patakbuhin muli ang: `migrate-links -l "all" -y`

## Mga Tala para sa mga Agent

- Mas piliin ang Poetry para sa mga environment na madaling ulitin; kung hindi, gamitin ang `requirements.txt`.
- Kapag nagpapatakbo ng mga CLI sa CI, ibigay ang mga kinakailangang lihim sa pamamagitan ng mga environment variable o `.env` pag-iniksyon.
- Para sa mga gumagamit ng monorepo, gumaganap ang repo na ito bilang standalone package; hindi kailangan ang koordinasyon sa mga sub-package.

- Gabay sa multi-arch: panatilihin ang `linux/arm64` kapag target ang mga ARM user sa (Apple Silicon/mga ARM server) ; kung hindi, sapat na ang `linux/amd64` lamang para sa pagiging simple.
- Ituro ang mga user sa Docker Quick Start sa `README.md` kapag mas gusto nila ang paggamit ng container; isama ang mga variant para sa Bash at PowerShell dahil sa pagkakaiba sa pag-quote.
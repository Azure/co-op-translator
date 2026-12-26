# AGENTS.md

## Muhtasari wa Mradi

Co‑op Translator ni zana ya mstari wa amri ya Python na mtiririko wa kazi wa GitHub Actions unaotafsiri faili za Markdown, daftari za Jupyter na maandishi kwenye picha katika lugha nyingi. Hupanga matokeo katika folda mahususi kwa kila lugha na kusawazisha tafsiri na maudhui ya chanzo. Mradi umeundwa kama maktaba inayosimamiwa na Poetry yenye sehemu za kuingilia za CLI.

### Muhtasari wa usanifu

- Sehemu za kuingilia za CLI (`translate`, `migrate-links`, `evaluate`) hutumia CLI iliyounganishwa inayoelekeza kazi kwenye tafsiri, uhamishaji wa viungo na tathmini.
- Kipakiaji cha usanidi husoma `.env` na hutambua kiotomatiki mtoa huduma wa LLM (Azure OpenAI au OpenAI) na, ikihitajika, mtoa huduma wa tafsiri ya picha aliyesanidiwa.
- Msingi wa tafsiri hushughulikia Markdown na daftari; mfumo wa vision hutoa maandishi kwenye picha wakati `-img` inapotumika.
- Matokeo hupangwa katika `translations/<lang>/` kwa maandishi na `translated_images/` kwa picha, huku muundo wa awali ukihifadhiwa.

### Teknolojia na mifumo muhimu

- Python 3.11–3.14, Poetry kwa ajili ya kufungasha
- CLI: `click`
- LLM/SDK za AI: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- Vision: Azure AI Vision, Document Intelligence Read, au Azure OpenAI
- HTTP na data: `httpx`, `pydantic`
- Usindikaji wa picha: `pillow`, `opencv-python`, `matplotlib`
- Zana: `pytest`, `black`, `ruff`

## Amri za Usanidi

### Mahitaji ya awali

- Python 3.11–3.14
- Usajili wa Azure (si lazima, kwa huduma za Azure AI)
- Ufikiaji wa intaneti kwa LLM/API za Vision (kwa mfano, Azure OpenAI/OpenAI, Azure AI Vision)

### Chaguo A: Poetry (inapendekezwa)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### Chaguo B: pip/venv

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

## Matumizi kwa Mtumiaji wa Mwisho

### Docker (picha iliyochapishwa)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

Maelezo:
- Sehemu-msingi ya kuingilia ni `translate`. Ibadilishe kwa kutumia `--entrypoint migrate-links` kwa uhamishaji wa viungo.
- Hakikisha mwonekano wa kifurushi cha GHCR umewekwa kuwa Public ili kuruhusu upakuaji bila uthibitishaji.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### Usanidi wa mazingira

Unda faili ya `.env` katika mzizi wa hazina na uweke taarifa za uthibitishaji/miisho ya modeli ya lugha uliyochagua na (kwa hiari) huduma ya vision. Kwa maelekezo ya usanidi mahususi kwa mtoa huduma, angalia `docs/azure-ai-setup.md`.

### Vigeu vya Mazingira Vinavyohitajika

Lazima angalau mtoa huduma mmoja wa LLM awe amesanidiwa. Kwa tafsiri ya picha, sanidi mtoa huduma wa vision.

- Azure OpenAI (tafsiri ya maandishi):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (mbadala wa tafsiri ya maandishi):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (si lazima)
  - `OPENAI_CHAT_MODEL_ID` (inahitajika unapotumia mtoa huduma wa OpenAI)
  - `OPENAI_BASE_URL` (si lazima; chaguo-msingi ni `https://api.openai.com/v1`)

- Chagua mtoa huduma wa tafsiri ya picha unapotumia `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (chaguo-msingi) hutumia GPT-6.1 Terra kwenye Azure OpenAI kwa utambuzi na tafsiri. Inahitaji ingizo la picha, hali ya JSON na juhudi ndogo za hoja. Usijumuishe taarifa tofauti za OCR katika hali hii.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` huchagua Document Intelligence Read (`2024-11-30`). Ni pale tu ambapo `azure_computer_vision` hutumia Image Analysis iliyoacha kutumika.
  - `AZURE_AI_SERVICE_API_KEY` (inapendekezwa) au ya zamani `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

Mfano `.env` wa kipande cha msimbo:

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

Maelezo:

- Zana hutambua kiotomatiki mtoa huduma wa LLM anayepatikana; sanidi Azure OpenAI au OpenAI.
- OCR tofauti inahitaji zote mbili `AZURE_AI_SERVICE_API_KEY` na `AZURE_AI_SERVICE_ENDPOINT`.
- CLI itatoa hitilafu inayoeleweka ikiwa vigeu vinavyohitajika havipo.

## Mtiririko wa Kazi ya Uendelezaji

- Msimbo chanzo uko chini ya `src/co_op_translator`; majaribio yako chini ya `tests/`.
- CLI kuu (zilizosakinishwa kupitia sehemu za kuingilia):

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

Tazama nyaraka za ziada za matumizi katika `docs/`.

## Maelekezo ya Majaribio

Endesha majaribio kutoka kwenye mzizi wa hazina. Baadhi ya majaribio yanaweza kuhitaji taarifa za API; yaruke inapohitajika.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

Upimaji wa hiari wa kiwango cha kufunikwa na majaribio (unahitaji `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## Mwongozo wa Mtindo wa Msimbo

- Kifomati: Black (imesanidiwa katika `pyproject.toml`, urefu wa mstari ni 88)
- Kikagua msimbo: Ruff (imesanidiwa katika `pyproject.toml`, urefu wa mstari ni 120)
- Ukaguzi wa aina: mypy (usanidi upo; kiwashe ikiwa kimesakinishwa)

Amri:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Panga msimbo chanzo wa Python chini ya `src/`, majaribio chini ya `tests/`, na pendelea uingizaji ulio wazi ndani ya nafasi ya majina ya kifurushi (`co_op_translator.*`).

## Uundaji na Utoaji

Vifurushi vya ujenzi huchapishwa kwenye `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

Uendeshaji otomatiki kupitia GitHub Actions unatumika; tazama:

- `docs/github-actions.md`

### Picha ya Kontena (GHCR)

- Picha rasmi: `ghcr.io/azure/co-op-translator:<tag>`
- Lebo: `latest` (kwenye main), lebo za kisemantiki kama `vX.Y.Z`, na lebo ya `sha` lebo
- Miundo mingi ya usanifu: `linux/amd64, linux/arm64` inaungwa mkono kupitia Buildx
- Muundo wa Dockerfile: jenga magurudumu ya vitegemezi katika hatua ya builder (kwa kutumia `build-essential` na `python3-dev`) na usakinishe kutoka kwenye wheelhouse ya ndani katika hatua ya runtime (`pip install --no-index --find-links=/wheels`)
- Mtiririko wa kazi: `.github/workflows/docker-publish.yml` hujenga na kusukuma hadi GHCR

## Mazingatio ya Usalama

- Hifadhi funguo za API na miisho katika `.env` au hifadhi ya siri za CI; usiwahi kuweka siri kwenye hazina.
- Kwa tafsiri ya picha, tumia taarifa za uthibitishaji za mtoa huduma wa vision aliyechaguliwa.
- Thibitisha viwango vya matumizi vya mtoa huduma/vikomo vya kasi unapoendesha makundi makubwa ya tafsiri.

## Mwongozo wa Maombi ya Mabadiliko

### Kabla ya Kuwasilisha

1. **Jaribu mabadiliko yako:**
   - Endesha daftari zilizoathiriwa kikamilifu
   - Thibitisha kuwa seli zote zinaendeshwa bila hitilafu
   - Hakikisha matokeo yanafaa

2. **Masasisho ya nyaraka:**
   - Sasisha `README.md` ikiwa unaongeza dhana mpya
   - Ongeza maoni kwenye daftari kwa msimbo changamano
   - Hakikisha seli za Markdown zinaeleza madhumuni

3. **Mabadiliko ya faili:**
   - Epuka kuweka kwenye commit faili za `.env` files (tumia `.env.example`)
   - Usiweke kwenye commit `venv/` au `__pycache__/` directories
   - Hifadhi matokeo ya daftari yanapoonyesha dhana
   - Ondoa faili za muda na nakala za daftari (`*-backup.ipynb`)

4. **Mtindo na uumbizaji:**
   - Fuata miongozo ya mtindo na uumbizaji
   - Endesha `poetry run black .` na `poetry run ruff check .` ili kukagua matatizo ya mtindo na uumbizaji

5. **Ongeza/sasisha majaribio na usaidizi wa CLI:**
   - Ongeza au sasisha majaribio unapobadilisha tabia
   - Hakikisha usaidizi wa CLI unaendana na mabadiliko


### Ujumbe wa commit na mkakati wa kuunganisha

Tunatumia Squash and Merge kama chaguo-msingi. Ujumbe wa mwisho wa squash commit unapaswa kufuata muundo huu:

```bash
<type>: <description> (#<PR number>)
```

Aina zinazoruhusiwa:
- `Docs` — masasisho ya nyaraka
- `Build` — mfumo wa ujenzi, vitegemezi, usanidi/CI
- `Core` — utendaji mkuu na vipengele (kwa mfano, `src/co_op_translator/core`)

Mifano:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

Maelezo:
- Majina ya PR mara nyingi huongezewa kiambishi awali kiotomatiki kulingana na lebo; hakikisha kiambishi awali kilichozalishwa ni sahihi.

### Muundo wa Kichwa cha PR

Tumia vichwa vilivyo wazi na vifupi. Pendelea muundo sawa na ujumbe wa mwisho wa squash commit:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## Utatuzi na Utatuzi wa Hitilafu

- Matatizo ya kawaida na suluhisho zake: `docs/troubleshooting.md`
- Lugha zinazotumika na maelezo (pamoja na fonti/matatizo yanayojulikana): `docs/supported-languages.md`
- Kwa matatizo ya viungo kwenye daftari, endesha tena: `migrate-links -l "all" -y`

## Maelezo kwa Mawakala

- Pendelea Poetry kwa mazingira yanayoweza kuzalishwa tena; vinginevyo tumia `requirements.txt`.
- Unapoendesha CLI katika CI, toa siri zinazohitajika kupitia vigeu vya mazingira au `.env` uingizaji.
- Kwa watumiaji wa monorepo, hazina hii hutumika kama kifurushi kinachojitegemea; hakuna haja ya kuratibu vifurushi vidogo.

- Mwongozo wa miundo mingi ya usanifu: hifadhi `linux/arm64` watumiaji wa ARM wanapokuwa (Apple Silicon/seva za ARM) walengwa; vinginevyo `linux/amd64` peke yake inatosha kwa urahisi.
- Waelekeze watumiaji kwenye Docker Quick Start katika `README.md` wanapopendelea kutumia kontena; jumuisha matoleo ya Bash na PowerShell kwa sababu ya tofauti za nukuu.
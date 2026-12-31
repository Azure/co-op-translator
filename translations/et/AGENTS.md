# AGENTS.md

## Projekti ülevaade

Co‑op Translator on Pythoni käsureatööriist ja GitHub Actionsi töövoog, mis tõlgib Markdown-faile, Jupyteri märkmikke ja piltidel olevat teksti mitmesse keelde. See korraldab väljundid keelepõhistesse kaustadesse ja hoiab tõlked lähtesisuga sünkroonis. Projekt on üles ehitatud Poetry hallatava teegina, millel on CLI sisenemispunktid.

### Arhitektuuri ülevaade

- CLI sisenemispunktid (`translate`, `migrate-links`, `evaluate`) käivitavad ühtse CLI, mis suunab päringud tõlkimise, linkide migreerimise ja hindamise töövoogudesse.
- Seadistuse laadija loeb `.env` ja tuvastab automaatselt LLM-i pakkuja (Azure OpenAI või OpenAI) ning soovi korral seadistatud pilditõlke pakkuja.
- Tõlke põhikomponent käsitleb Markdowni ja märkmikke; nägemistöötluse konveier eraldab piltidelt teksti, kui kasutatakse `-img` .
- Väljundid korraldatakse asukohtadesse `translations/<lang>/` teksti jaoks ja `translated_images/` piltide jaoks, säilitades algse struktuuri.

### Peamised tehnoloogiad ja raamistikud

- Python 3.11–3.14, pakendamiseks Poetry
- CLI: `click`
- LLM/AI SDK-d: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- Nägemistöötlus: Azure AI Vision, Document Intelligence Read või Azure OpenAI
- HTTP ja andmed: `httpx`, `pydantic`
- Pilditöötlus: `pillow`, `opencv-python`, `matplotlib`
- Tööriistad: `pytest`, `black`, `ruff`

## Seadistuskäsud

### Eeltingimused

- Python 3.11–3.14
- Azure’i tellimus (valikuline, Azure’i tehisintellektiteenuste jaoks)
- Internetiühendus LLM-i jaoks/nägemise API-d (nt Azure OpenAI/OpenAI, Azure AI Vision)

### Valik A: Poetry (soovitatav)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### Valik B: pip/venv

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

## Lõppkasutaja juhend

### Docker (avaldatud tõmmis)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

Märkused:
- Vaikimisi sisenemispunkt on `translate`. Linkide migreerimiseks asenda see käsuga `--entrypoint migrate-links` .
- Anonüümseks allalaadimiseks veendu, et GHCR-i paketi nähtavus oleks Public.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### Keskkonna seadistamine

Loo hoidla juurkausta fail `.env` ja lisa sinna mandaadid/valitud keelemudeli lõpp-punktid ja (valikuliselt) nägemisteenuse jaoks. Pakkujapõhiste seadistusjuhiste saamiseks vaata `docs/azure-ai-setup.md`.

### Nõutavad keskkonnamuutujad

Seadistatud peab olema vähemalt üks LLM-i pakkuja. Piltide tõlkimiseks seadista nägemisteenuse pakkuja.

- Azure OpenAI (tekstitõlge):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (tekstitõlke alternatiiv):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (valikuline)
  - `OPENAI_CHAT_MODEL_ID` (vajalik OpenAI pakkuja kasutamisel)
  - `OPENAI_BASE_URL` (valikuline; vaikeväärtus on `https://api.openai.com/v1`)

- Piltide tõlkimisel vali nägemisteenuse pakkuja `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (vaikimisi) kasutab nii tuvastamiseks kui ka tõlkimiseks Azure OpenAI GPT-6.1 Terrat. See nõuab pildisisendit, JSON-režiimi ja väikest arutluspingutust. Selles režiimis jäta eraldi OCR-i mandaadid lisamata.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` valib Document Intelligence Read’i (`2024-11-30`). Ainult selgesõnaline valik `azure_computer_vision` kasutab iganenud Image Analysis’t.
  - `AZURE_AI_SERVICE_API_KEY` (eelistatud) või pärand- `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

Näide `.env` koodinäide:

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

Märkused:

- Tööriist tuvastab saadaoleva LLM-i pakkuja automaatselt; seadista kas Azure OpenAI või OpenAI.
- Eraldi OCR vajab mõlemat muutujat `AZURE_AI_SERVICE_API_KEY` ja `AZURE_AI_SERVICE_ENDPOINT`.
- Kui nõutavad muutujad puuduvad, kuvab CLI selge veateate.

## Arenduse töövoog

- Lähtekood asub kaustas `src/co_op_translator`; testid kaustas `tests/`.
- Peamised CLI-d (mis paigaldatakse sisenemispunktidena):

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

Lisateavet kasutamise kohta leiad failist `docs/`.

## Testimise juhised

Käivita testid hoidla juurkataloogist. Mõned testid võivad vajada API mandaate; jäta need vajaduse korral vahele.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

Valikuline katvus (vajab `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## Koodistiili juhised

- Vormindaja: Black (seadistatud failis `pyproject.toml`, rea pikkus 88)
- Lintija: Ruff (seadistatud failis `pyproject.toml`, rea pikkus 120)
- Tüübikontroll: mypy (seadistus on olemas; lülita sisse, kui paigaldatud)

Käsud:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Paiguta Pythoni lähtekood kausta `src/`, testid kausta `tests/`ja eelista paketi nimeruumis selgesõnalisi importlauseid (`co_op_translator.*`).

## Järk ja juurutamine

Järgud avaldatakse asukohas `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

GitHub Actionsi kaudu automatiseerimine on toetatud; vaata:

- `docs/github-actions.md`

### Konteineri tõmmis (GHCR)

- Ametlik tõmmis: `ghcr.io/azure/co-op-translator:<tag>`
- Sildid: `latest` (main-harul), semantilised sildid, näiteks `vX.Y.Z`, ning `sha` silt
- Mitme arhitektuuri tugi: `linux/amd64, linux/arm64` toetatud Buildxi kaudu
- Dockeri faili muster: ehita sõltuvuste rattad koostajaetapis (abil `build-essential` ja `python3-dev`) ning paigalda need käitusfaasis kohalikust wheelhouse’ist (`pip install --no-index --find-links=/wheels`)
- Töövoog: `.github/workflows/docker-publish.yml` ehitab tõmmise ja laadib selle GHCR-i üles

## Turvalisuse kaalutlused

- Hoia API võtmeid ja lõpp-punkte failis `.env` või CI saladuste hoidlas; ära kunagi lisa saladusi versioonihaldusse.
- Piltide tõlkimiseks kasuta valitud nägemisteenuse pakkuja mandaate.
- Kontrolli pakkuja kvoote/ja päringupiiranguid suurte tõlkepartiide käitamisel.

## Tõmbetaotluste juhised

### Enne esitamist

1. **Testi oma muudatusi:**
   - Käivita muudetud märkmikud tervikuna
   - Veendu, et kõik lahtrid käivituvad vigadeta
   - Kontrolli, et väljundid oleksid sobivad

2. **Dokumentatsiooni uuendused:**
   - Uuenda faili `README.md` kui lisad uusi mõisteid
   - Lisa märkmikesse keeruka koodi kohta kommentaare
   - Veendu, et Markdowni lahtrid selgitaksid eesmärki

3. **Failimuudatused:**
   - Väldi failide lisamist `.env` faile (kasuta `.env.example`)
   - Ära lisa versioonihaldusse `venv/` ega `__pycache__/` katalooge
   - Säilita märkmike väljundid, kui need aitavad mõisteid selgitada
   - Eemalda ajutised failid ja märkmike varukoopiad (`*-backup.ipynb`)

4. **Stiil ja vormindus:**
   - Järgi stiili- ja vormindusjuhiseid
   - Käivita `poetry run black .` ja `poetry run ruff check .` stiili- ja vormindusprobleemide kontrollimiseks

5. **Lisa/uuenda teste ja CLI spikrit:**
   - Käitumise muutmisel lisa või uuenda teste
   - Hoia CLI spikker muudatustega kooskõlas


### Commit-sõnum ja ühendamisstrateegia

Vaikimisi kasutame valikut Squash and Merge. Lõplik squash-commit-sõnum peaks järgima järgmist vormingut:

```bash
<type>: <description> (#<PR number>)
```

Lubatud tüübid:
- `Docs` — dokumentatsiooni uuendused
- `Build` — ehitussüsteem, sõltuvused, seadistus/CI
- `Core` — põhifunktsionaalsus ja funktsioonid (nt `src/co_op_translator/core`)

Näited:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

Märkused:
- PR-ide pealkirjadele lisatakse sageli siltide põhjal automaatselt prefiks; kontrolli, et loodud prefiks oleks õige.

### PR-i pealkirja vorming

Kasuta selgeid ja lühikesi pealkirju. Eelista lõpliku squash-commitiga sama struktuuri:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## Silumine ja tõrkeotsing

- Levinud probleemid ja lahendused: `docs/troubleshooting.md`
- Toetatud keeled ja märkused (sh fondid/teadaolevad probleemid): `docs/supported-languages.md`
- Kui märkmike linkidega on probleeme, käivita uuesti: `migrate-links -l "all" -y`

## Märkused agentidele

- Eelista korratavate keskkondade jaoks Poetryt; muul juhul kasuta `requirements.txt`.
- CI-s CLI-de käivitamisel edasta nõutavad saladused keskkonnamuutujate või `.env` sisestamise teel.
- Monorepo kasutajate jaoks toimib see hoidla iseseisva paketina; alamprojektide koordineerimine pole vajalik.

- Mitme arhitektuuri juhis: hoia alles `linux/arm64` kui sihtrühmas on ARM-i kasutajaid (Apple’i räniga seadmed/ARM-serverid) on sihtrühmas; muul juhul `linux/amd64` piisab lihtsuse huvides ainult sellest.
- Kui kasutajad eelistavad konteinerit, suuna nad failis `README.md` oleva Dockeri kiirkäivituse juurde; tsiteerimiserinevuste tõttu lisa nii Bashi kui ka PowerShelli näited.
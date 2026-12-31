# AGENTS.md

## Pregled projekta

Co-op Translator je orodje ukazne vrstice Python in potek dela GitHub Actions, ki prevaja datoteke Markdown, zvezke Jupyter in besedilo na slikah v več jezikov. Izhodne datoteke razvršča v mape za posamezne jezike in skrbi za usklajenost prevodov z izvorno vsebino. Projekt je zasnovan kot knjižnica, upravljana s Poetry, z vstopnimi točkami CLI.

### Pregled arhitekture

- Vstopne točke CLI (`translate`, `migrate-links`, `evaluate`) uporabljajo enoten CLI, ki usmerja izvajanje v prevajanje, selitev povezav in vrednotenje.
- Nalagalnik konfiguracije prebere `.env` in samodejno zazna ponudnika LLM (Azure OpenAI ali OpenAI) ter po potrebi konfiguriranega ponudnika prevajanja slik.
- Jedro za prevajanje obravnava Markdown in zvezke; cevovod za vid iz slik izvleče besedilo, ko se uporablja `-img` .
- Izhodne datoteke so razvrščene v `translations/<lang>/` za besedilo in `translated_images/` za slike, pri čemer se ohrani izvirna struktura.

### Ključne tehnologije in ogrodja

- Python 3.11–3.14, Poetry za upravljanje paketov
- CLI: `click`
- LLM/Kompleti za razvoj programske opreme AI: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- Vid: Azure AI Vision, Document Intelligence Read ali Azure OpenAI
- HTTP in podatki: `httpx`, `pydantic`
- Obdelava slik: `pillow`, `opencv-python`, `matplotlib`
- Orodja: `pytest`, `black`, `ruff`

## Ukazi za nastavitev

### Predpogoji

- Python 3.11–3.14
- Naročnina Azure (izbirno, za storitve Azure AI)
- Dostop do interneta za LLM/API-ji za vid (npr. Azure OpenAI/OpenAI, Azure AI Vision)

### Možnost A: Poetry (priporočeno)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### Možnost B: pip/venv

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

## Uporaba za končne uporabnike

### Docker (objavljena slika)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

Opombe:
- Privzeta vstopna točka je `translate`. Nadomestite jo z `--entrypoint migrate-links` za selitev povezav.
- Poskrbite, da bo paket GHCR javno viden, da ga bo mogoče prenesti brez prijave.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### Konfiguracija okolja

Ustvarite datoteko `.env` v korenski mapi repozitorija in vnesite poverilnice/končne točke za izbrani jezikovni model in (po želji) storitev za vid. Za nastavitev posameznih ponudnikov glejte `docs/azure-ai-setup.md`.

### Obvezne spremenljivke okolja

Konfiguriran mora biti vsaj en ponudnik LLM. Za prevajanje slik konfigurirajte ponudnika za vid.

- Azure OpenAI (prevajanje besedila):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (alternativa za prevajanje besedila):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (izbirno)
  - `OPENAI_CHAT_MODEL_ID` (obvezno pri uporabi ponudnika OpenAI)
  - `OPENAI_BASE_URL` (izbirno; privzeta vrednost je `https://api.openai.com/v1`)

- Izberite ponudnika za prevajanje slik pri uporabi `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (privzeto) za prepoznavanje in prevajanje uporablja GPT-6.1 Terra v storitvi Azure OpenAI. Zahteva slikovni vhod, način JSON in nizko raven sklepanja. V tem načinu izpustite ločene poverilnice OCR.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` izbere Document Intelligence Read (`2024-11-30`). Samo izrecna nastavitev `azure_computer_vision` uporablja zastarelo funkcijo Image Analysis.
  - `AZURE_AI_SERVICE_API_KEY` (priporočeno) ali zastarelo `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

Primer `.env` izsek:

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

Opombe:

- Orodje samodejno zazna razpoložljivega ponudnika LLM; konfigurirajte Azure OpenAI ali OpenAI.
- Ločeni OCR zahteva tako `AZURE_AI_SERVICE_API_KEY` kot `AZURE_AI_SERVICE_ENDPOINT`.
- Če manjkajo zahtevane spremenljivke, bo CLI prikazal jasno napako.

## Potek razvojnega dela

- Izvorna koda je v mapi `src/co_op_translator`; testi so v mapi `tests/`.
- Glavni vmesniki CLI (nameščeni prek vstopnih točk):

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

Dodatna navodila za uporabo so v `docs/`.

## Navodila za testiranje

Teste zaženite iz korenske mape repozitorija. Nekateri testi morda zahtevajo poverilnice API-ja; po potrebi jih preskočite.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

Izbirno preverjanje pokritosti (zahteva `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## Smernice za slog kode

- Oblikovalnik: Black (konfiguriran v `pyproject.toml`, dolžina vrstice 88)
- Linter: Ruff (konfiguriran v `pyproject.toml`, dolžina vrstice 120)
- Preverjanje tipov: mypy (konfiguracija je na voljo; omogočite jo, če je nameščen)

Ukazi:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Izvorno kodo Python hranite v mapi `src/`, teste pa v mapi `tests/`, znotraj imenskega prostora paketa pa dajte prednost izrecnim uvozom (`co_op_translator.*`).

## Gradnja in nameščanje

Artefakti gradnje so objavljeni v `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

Podprta je avtomatizacija prek GitHub Actions; glejte:

- `docs/github-actions.md`

### Slika vsebnika (GHCR)

- Uradna slika: `ghcr.io/azure/co-op-translator:<tag>`
- Oznake: `latest` (na veji main), semantične oznake, kot je `vX.Y.Z`, in oznaka `sha` tag
- Več arhitektur: `linux/amd64, linux/arm64` podprto prek Buildx
- Vzorec Dockerfile: zgradite kolesa odvisnosti v gradbeni stopnji (z uporabo `build-essential` in `python3-dev`) jih namestite iz lokalne mape s kolesi v izvajalni stopnji (`pip install --no-index --find-links=/wheels`)
- Potek dela: `.github/workflows/docker-publish.yml` zgradi in potisne slike v GHCR

## Varnostni vidiki

- Ključe API-ja in končne točke hranite v `.env` ali shrambi skrivnosti CI; skrivnosti nikoli ne objavite v repozitoriju.
- Za prevajanje slik uporabite poverilnice izbranega ponudnika za vid.
- Preverite kvote ponudnika/in omejitve hitrosti pri izvajanju velikih paketov prevodov.

## Smernice za zahteve za združitev

### Pred oddajo

1. **Preizkusite svoje spremembe:**
   - V celoti zaženite spremenjene zvezke
   - Preverite, ali se vse celice izvedejo brez napak
   - Preverite, ali so izhodi ustrezni

2. **Posodobitve dokumentacije:**
   - Posodobite `README.md` če dodajate nove koncepte
   - Za zapleteno kodo v zvezke dodajte komentarje
   - Poskrbite, da celice Markdown pojasnjujejo namen

3. **Spremembe datotek:**
   - Izogibajte se objavljanju datotek `.env` datotek (uporabite `.env.example`)
   - Ne objavljajte `venv/` ali `__pycache__/` map
   - Izhode zvezkov ohranite, kadar ponazarjajo koncepte
   - Odstranite začasne datoteke in varnostne kopije zvezkov (`*-backup.ipynb`)

4. **Slog in oblikovanje:**
   - Upoštevajte smernice za slog in oblikovanje
   - Zaženite `poetry run black .` in `poetry run ruff check .` za preverjanje težav s slogom in oblikovanjem

5. **Dodajte/posodobite teste in pomoč CLI-ja:**
   - Ob spremembi delovanja dodajte ali posodobite teste
   - Pomoč CLI-ja naj bo usklajena s spremembami


### Sporočilo objave in strategija združevanja

Privzeto uporabljamo možnost Squash and Merge. Končno strnjeno sporočilo objave naj bo v tej obliki:

```bash
<type>: <description> (#<PR number>)
```

Dovoljene vrste:
- `Docs` — posodobitve dokumentacije
- `Build` — sistem gradnje, odvisnosti, konfiguracija/CI
- `Core` — osnovna funkcionalnost in funkcije (npr. `src/co_op_translator/core`)

Primeri:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

Opombe:
- Naslovi zahtev za združitev so pogosto samodejno opremljeni s predpono na podlagi oznak; preverite, ali je ustvarjena predpona pravilna.

### Oblika naslova zahteve za združitev

Uporabljajte jasne in jedrnate naslove. Prednost dajte enaki strukturi kot pri končnem strnjenem sporočilu objave:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## Odpravljanje napak in težav

- Pogoste težave in rešitve: `docs/troubleshooting.md`
- Podprti jeziki in opombe (vključno s pisavami/znane težave): `docs/supported-languages.md`
- Če imate težave s povezavami v zvezkih, znova zaženite: `migrate-links -l "all" -y`

## Opombe za agente

- Za ponovljiva okolja dajte prednost Poetry; sicer uporabite `requirements.txt`.
- Pri klicanju CLI-jev v CI posredujte zahtevane skrivnosti prek spremenljivk okolja ali `.env` vbrizgavanja.
- Za uporabnike monorepozitorijev ta repozitorij deluje kot samostojen paket; usklajevanje s podpaketi ni potrebno.

- Navodila za več arhitektur: ohranite `linux/arm64` kadar so uporabniki ARM (s procesorji Apple Silicon/strežniki ARM) ciljna skupina; sicer zadostuje `linux/amd64` zaradi preprostosti.
- Uporabnike, ki raje uporabljajo vsebnike, napotite na Docker Quick Start v `README.md` ; zaradi razlik pri narekovajih vključite različici za Bash in PowerShell.
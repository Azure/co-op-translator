# AGENTS.md

## Pregled projekta

Co-op Translator je Pythonov alat naredbenog retka i tijek rada GitHub Actions koji prevodi Markdown datoteke, Jupyterove bilježnice i tekst na slikama na više jezika. Izlazne datoteke organizira u mape za pojedine jezike i održava prijevode usklađenima s izvornim sadržajem. Projekt je strukturiran kao biblioteka kojom upravlja Poetry, s ulaznim točkama CLI-ja.

### Pregled arhitekture

- Ulazne točke CLI-ja (`translate`, `migrate-links`, `evaluate`) pozivaju objedinjeni CLI koji usmjerava tijekove rada za prevođenje, migraciju poveznica i evaluaciju.
- Učitavač konfiguracije čita `.env` i automatski prepoznaje pružatelja LLM-a (Azure OpenAI ili OpenAI) i, ako je zatraženo, konfiguriranog pružatelja usluge prevođenja slika.
- Jezgra za prevođenje obrađuje Markdown i bilježnice; cjevovod za obradu slike izdvaja tekst sa slika kada se koristi `-img` .
- Izlazne datoteke organizirane su u `translations/<lang>/` za tekst i `translated_images/` za slike, uz očuvanje izvorne strukture.

### Ključne tehnologije i okviri

- Python 3.11–3.14, Poetry za upravljanje paketima
- CLI: `click`
- LLM/SDK-ovi za AI: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- Vizualna obrada: Azure AI Vision, Document Intelligence Read ili Azure OpenAI
- HTTP i podaci: `httpx`, `pydantic`
- Obrada slika: `pillow`, `opencv-python`, `matplotlib`
- Alati: `pytest`, `black`, `ruff`

## Naredbe za postavljanje

### Preduvjeti

- Python 3.11–3.14
- Pretplata na Azure (neobavezno, za Azure AI usluge)
- Pristup internetu za LLM/API-jevi za vizualnu obradu (npr. Azure OpenAI/OpenAI, Azure AI Vision)

### Opcija A: Poetry (preporučeno)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### Opcija B: pip/venv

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

## Upotreba za krajnje korisnike

### Docker (objavljena slika)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

Napomene:
- Zadana ulazna točka je `translate`. Nadjačajte je pomoću `--entrypoint migrate-links` za migraciju poveznica.
- Provjerite je li vidljivost paketa GHCR postavljena na Public kako bi anonimna preuzimanja bila moguća.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### Konfiguracija okruženja

Stvorite datoteku `.env` u korijenu repozitorija i navedite vjerodajnice/krajnje točke za odabrani jezični model i (po želji) uslugu vizualne obrade. Za postavljanje specifično za pojedinog pružatelja pogledajte `docs/azure-ai-setup.md`.

### Obavezne varijable okruženja

Mora biti konfiguriran barem jedan pružatelj LLM-a. Za prevođenje slika konfigurirajte pružatelja usluge vizualne obrade.

- Azure OpenAI (prevođenje teksta):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (alternativa za prevođenje teksta):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (neobavezno)
  - `OPENAI_CHAT_MODEL_ID` (obavezno pri upotrebi pružatelja OpenAI)
  - `OPENAI_BASE_URL` (neobavezno; zadano je `https://api.openai.com/v1`)

- Odaberite pružatelja usluge prevođenja slika pri upotrebi `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (zadano) upotrebljava GPT-6.1 Terra na usluzi Azure OpenAI za prepoznavanje i prevođenje. Zahtijeva unos slike, način rada JSON i nisku razinu napora u zaključivanju. U tom načinu rada izostavite zasebne vjerodajnice za OCR.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` odabire Document Intelligence Read (`2024-11-30`). Samo izričiti odabir `azure_computer_vision` upotrebljava zastarjelu uslugu Image Analysis.
  - `AZURE_AI_SERVICE_API_KEY` (preporučeno) ili naslijeđeno `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

Primjer `.env` isječak:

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

Napomene:

- Alat automatski prepoznaje dostupnog pružatelja LLM-a; konfigurirajte Azure OpenAI ili OpenAI.
- Za zasebni OCR potrebni su i `AZURE_AI_SERVICE_API_KEY` i `AZURE_AI_SERVICE_ENDPOINT`.
- CLI će prikazati jasnu pogrešku ako nedostaju obavezne varijable.

## Tijek rada za razvoj

- Izvorni se kod nalazi u `src/co_op_translator`; testovi su u `tests/`.
- Primarni CLI-jevi (instaliraju se putem ulaznih točaka):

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

Dodatne upute za upotrebu potražite u `docs/`.

## Upute za testiranje

Pokrenite testove iz korijena repozitorija. Za neke testove mogu biti potrebne vjerodajnice za API; po potrebi ih preskočite.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

Neobavezno pokrivanje koda (zahtijeva `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## Smjernice za stil koda

- Formatiranje: Black (konfiguriran u `pyproject.toml`, duljina retka 88)
- Linter: Ruff (konfiguriran u `pyproject.toml`, duljina retka 120)
- Provjera tipova: mypy (konfiguracija je prisutna; omogućite je ako je instalirana)

Naredbe:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Organizirajte Pythonov izvorni kod u `src/`, testove u `tests/`, a unutar imenskog prostora paketa dajte prednost izričitim uvozima (`co_op_translator.*`).

## Izgradnja i implementacija

Artefakti izgradnje objavljuju se u `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

Podržana je automatizacija putem GitHub Actions; pogledajte:

- `docs/github-actions.md`

### Slika spremnika (GHCR)

- Službena slika: `ghcr.io/azure/co-op-translator:<tag>`
- Oznake: `latest` (na grani main), semantičke oznake poput `vX.Y.Z`, i oznaka `sha` tag
- Više arhitektura: `linux/amd64, linux/arm64` podržano putem Buildxa
- Uobičajeni obrazac za Dockerfile: izgradite kotačiće ovisnosti u fazi builder (s `build-essential` i `python3-dev`) te ih instalirajte iz lokalnog spremišta kotačića u fazi runtime (`pip install --no-index --find-links=/wheels`)
- Tijek rada: `.github/workflows/docker-publish.yml` izgrađuje i šalje u GHCR

## Sigurnosna razmatranja

- Čuvajte API ključeve i krajnje točke u `.env` ili u spremištu tajni CI-ja; nikad nemojte predavati tajne u repozitorij.
- Za prevođenje slika upotrebljavajte vjerodajnice odabranog pružatelja usluge vizualne obrade.
- Provjerite kvote pružatelja/i ograničenja brzine pri izvođenju velikih skupina prijevoda.

## Smjernice za zahtjeve za povlačenje

### Prije slanja

1. **Testirajte promjene:**
   - U cijelosti pokrenite zahvaćene bilježnice
   - Provjerite izvršavaju li se sve ćelije bez pogrešaka
   - Provjerite jesu li izlazni rezultati primjereni

2. **Ažuriranja dokumentacije:**
   - Ažurirajte `README.md` ako dodajete nove koncepte
   - Dodajte komentare u bilježnice za složen kod
   - Provjerite objašnjavaju li Markdownove ćelije svrhu

3. **Promjene datoteka:**
   - Izbjegavajte predavanje `.env` datoteka (upotrijebite `.env.example`)
   - Nemojte predavati `venv/` ili `__pycache__/` direktorije
   - Zadržite izlazne rezultate bilježnica kada prikazuju koncepte
   - Uklonite privremene datoteke i sigurnosne kopije bilježnica (`*-backup.ipynb`)

4. **Stil i oblikovanje:**
   - Slijedite smjernice za stil i oblikovanje
   - Pokrenite `poetry run black .` i `poetry run ruff check .` kako biste provjerili postoje li problemi sa stilom i oblikovanjem

5. **Dodajte/ažurirajte testove i pomoć za CLI:**
   - Dodajte ili ažurirajte testove pri promjeni ponašanja
   - Uskladite pomoć za CLI s promjenama


### Poruka za predaju i strategija spajanja

Kao zadanu strategiju upotrebljavamo Squash and Merge. Konačna poruka za squash predaju trebala bi slijediti ovaj format:

```bash
<type>: <description> (#<PR number>)
```

Dopuštene vrste:
- `Docs` — ažuriranja dokumentacije
- `Build` — sustav izgradnje, ovisnosti, konfiguracija/CI
- `Core` — osnovna funkcionalnost i značajke (npr. `src/co_op_translator/core`)

Primjeri:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

Napomene:
- Naslovi PR-ova često se automatski prefiksiraju na temelju oznaka; provjerite je li generirani prefiks točan.

### Format naslova PR-a

Upotrebljavajte jasne i sažete naslove. Dajte prednost istoj strukturi kao u konačnoj squash predaji:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## Otklanjanje pogrešaka i rješavanje problema

- Uobičajeni problemi i rješenja: `docs/troubleshooting.md`
- Podržani jezici i napomene (uključujući fontove/poznati problemi): `docs/supported-languages.md`
- Za probleme s poveznicama u bilježnicama ponovno pokrenite: `migrate-links -l "all" -y`

## Napomene za agente

- Dajte prednost Poetryju za ponovljiva okruženja; u suprotnom upotrijebite `requirements.txt`.
- Pri pozivanju CLI-jeva u CI-ju proslijedite obavezne tajne putem varijabli okruženja ili `.env` ubrizgavanja.
- Za korisnike monorepozitorija ovaj repozitorij služi kao samostalni paket; koordinacija s podpaketima nije potrebna.

- Smjernice za više arhitektura: zadržite `linux/arm64` kada su korisnici ARM-a (Apple Silicon/ARM poslužitelji) ciljna platforma; u suprotnom `linux/amd64` samo je prihvatljivo radi jednostavnosti.
- Uputite korisnike na Docker Quick Start u `README.md` ako žele upotrebljavati spremnik; uključite varijante za Bash i PowerShell zbog razlika u navodnicima.
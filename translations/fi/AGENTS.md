# AGENTS.md

## Projektin yleiskatsaus

Co‑op Translator on Python-komentorivityökalu ja GitHub Actions -työnkulku, joka kääntää Markdown-tiedostoja, Jupyter-muistikirjoja ja kuvien tekstiä useille kielille. Se järjestää tulosteet kielikohtaisiin kansioihin ja pitää käännökset synkronoituina lähdesisällön kanssa. Projekti on Poetrylla hallinnoitu kirjasto, jossa on CLI:n aloituskohdat.

### Arkkitehtuurin yleiskatsaus

- CLI:n aloituskohdat (`translate`, `migrate-links`, `evaluate`) kutsuvat yhtenäistä CLI:tä, joka ohjaa käännös-, linkkien siirto- ja arviointitoimintoja.
- Asetusten lataaja lukee `.env` ja tunnistaa LLM-palveluntarjoajan automaattisesti (Azure OpenAI tai OpenAI) sekä pyydettäessä määritetyn kuvankäännöspalveluntarjoajan.
- Käännösydin käsittelee Markdown-tiedostoja ja muistikirjoja; näköputki poimii tekstiä kuvista, kun käytössä on `-img` .
- Tulosteet järjestetään hakemistoihin `translations/<lang>/` tekstille ja `translated_images/` kuville alkuperäinen rakenne säilyttäen.

### Keskeiset teknologiat ja kehykset

- Python 3.11–3.14, Poetry pakettien hallintaan
- CLI: `click`
- LLM/tekoälyn SDK:t: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- Näkö: Azure AI Vision, Document Intelligence Read tai Azure OpenAI
- HTTP ja data: `httpx`, `pydantic`
- Kuvankäsittely: `pillow`, `opencv-python`, `matplotlib`
- Työkalut: `pytest`, `black`, `ruff`

## Asennuskomennot

### Edellytykset

- Python 3.11–3.14
- Azure-tilaus (valinnainen Azure AI -palveluille)
- Internet-yhteys LLM-/ja näkörajapinnoille (esim. Azure OpenAI/OpenAI, Azure AI Vision)

### Vaihtoehto A: Poetry (suositeltu)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### Vaihtoehto B: pip/venv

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

## Loppukäyttäjän käyttö

### Docker (julkaistu image)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

Huomioita:
- Oletusarvoinen aloituskohta on `translate`. Korvaa se arvolla `--entrypoint migrate-links` linkkien siirtoa varten.
- Varmista, että GHCR-paketin näkyvyys on Public, jotta anonyymit lataukset onnistuvat.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### Ympäristön määritys

Luo `.env` tiedosto arkiston juureen ja määritä tunnistetiedot/valitsemallesi kielimallille ja (halutessasi) näköpalvelulle. Palveluntarjoajakohtaiset määritysohjeet ovat kohdassa `docs/azure-ai-setup.md`.

### Vaaditut ympäristömuuttujat

Vähintään yksi LLM-palveluntarjoaja on määritettävä. Määritä kuvankäännöstä varten näköpalveluntarjoaja.

- Azure OpenAI (tekstin käännös):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (vaihtoehtoinen tekstinkäännös):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (valinnainen)
  - `OPENAI_CHAT_MODEL_ID` (pakollinen OpenAI-palveluntarjoajaa käytettäessä)
  - `OPENAI_BASE_URL` (valinnainen; oletusarvo on `https://api.openai.com/v1`)

- Valitse kuvankäännöspalveluntarjoaja, kun käytät `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (oletus) käyttää GPT-6.1 Terraa Azure OpenAIssa sekä tunnistukseen että kääntämiseen. Se edellyttää kuva-aineistoa, JSON-tilaa ja vähäistä päättelytyötä. Jätä erilliset OCR-tunnistetiedot pois tässä tilassa.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` valitsee Document Intelligence Readin (`2024-11-30`). Vain nimenomainen `azure_computer_vision` käyttää vanhentunutta Image Analysis -palvelua.
  - `AZURE_AI_SERVICE_API_KEY` (suositeltu) tai vanha `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

Esimerkki `.env` katkelma:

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

Huomioita:

- Työkalu tunnistaa käytettävissä olevan LLM-palveluntarjoajan automaattisesti; määritä joko Azure OpenAI tai OpenAI.
- Erillinen OCR edellyttää molempia muuttujia `AZURE_AI_SERVICE_API_KEY` ja `AZURE_AI_SERVICE_ENDPOINT`.
- CLI antaa selkeän virheilmoituksen, jos vaadittuja muuttujia puuttuu.

## Kehitystyönkulku

- Lähdekoodi on hakemistossa `src/co_op_translator`; testit hakemistossa `tests/`.
- Ensisijaiset CLI:t (asennetaan aloituskohtien kautta):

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

Katso käyttöohjeiden lisätiedot kohdasta `docs/`.

## Testausohjeet

Suorita testit arkiston juuresta. Jotkin testit saattavat vaatia API-tunnistetietoja; ohita ne tarvittaessa.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

Valinnainen kattavuus (edellyttää `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## Koodityyliohjeet

- Muotoilija: Black (määritetty tiedostossa `pyproject.toml`, rivin pituus 88)
- Lintteri: Ruff (määritetty tiedostossa `pyproject.toml`, rivin pituus 120)
- Tyyppitarkistukset: mypy (määritys on mukana; ota käyttöön, jos asennettu)

Komennot:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Sijoita Python-lähdekoodi hakemistoon `src/`, testit hakemistoon `tests/`, ja suosi eksplisiittisiä tuonteja paketin nimenavaruuden sisällä (`co_op_translator.*`).

## Koonti ja käyttöönotto

Koontitiedostot julkaistaan kohteeseen `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

Automaatio GitHub Actionsin kautta on tuettu; katso:

- `docs/github-actions.md`

### Kontti-image (GHCR)

- Virallinen image: `ghcr.io/azure/co-op-translator:<tag>`
- Tunnisteet: `latest` (main-haarassa), semanttiset tunnisteet, kuten `vX.Y.Z`, ja `sha` tunniste
- Moniarkkitehtuuri: `linux/amd64, linux/arm64` tuettu Buildxillä
- Dockerfile-malli: rakenna riippuvuuksien wheel-paketit builder-vaiheessa (ja `build-essential` sekä `python3-dev`) asenna ne runtime-vaiheessa paikallisesta wheelhouse-hakemistosta (`pip install --no-index --find-links=/wheels`)
- Työnkulku: `.github/workflows/docker-publish.yml` rakentaa ja lähettää GHCR:ään

## Tietoturvaan liittyvät näkökohdat

- Säilytä API-avaimet ja päätepisteet tiedostossa `.env` tai CI:n salaisuuksien tallennuspaikassa; älä koskaan tallenna salaisuuksia versionhallintaan.
- Käytä kuvankäännöksessä valitun näköpalveluntarjoajan tunnistetietoja.
- Tarkista palveluntarjoajan kiintiöt/ja nopeusrajoitukset, kun suoritat suuria käännöseriä.

## Pull request -ohjeet

### Ennen lähettämistä

1. **Testaa tekemäsi muutokset:**
   - Suorita muutetut muistikirjat kokonaan
   - Varmista, että kaikki solut suoritetaan virheettä
   - Tarkista, että tulosteet ovat asianmukaisia

2. **Dokumentaation päivitykset:**
   - Päivitä `README.md` jos lisäät uusia käsitteitä
   - Lisää muistikirjoihin kommentteja monimutkaisesta koodista
   - Varmista, että Markdown-solut selittävät tarkoituksen

3. **Tiedostomuutokset:**
   - Vältä tiedostojen lisäämistä versionhallintaan `.env` tiedostot (käytä `.env.example`)
   - Älä lisää versionhallintaan `venv/` tai `__pycache__/` hakemistoja
   - Säilytä muistikirjojen tulosteet, kun ne havainnollistavat käsitteitä
   - Poista väliaikaiset tiedostot ja muistikirjojen varmuuskopiot (`*-backup.ipynb`)

4. **Tyyli ja muotoilu:**
   - Noudata tyyli- ja muotoiluohjeita
   - Suorita `poetry run black .` ja `poetry run ruff check .` tyyli- ja muotoiluongelmien tarkistamiseksi

5. **Lisää/päivitä testit ja CLI:n ohje:**
   - Lisää tai päivitä testejä, kun muutat toimintaa
   - Pidä CLI:n ohje muutosten mukaisena


### Commit-viestin ja yhdistämisen käytäntö

Käytämme oletusarvoisesti Squash and Merge -yhdistämistapaa. Lopullisen squash-commit-viestin tulee noudattaa seuraavaa muotoa:

```bash
<type>: <description> (#<PR number>)
```

Sallitut tyypit:
- `Docs` — dokumentaatiopäivitykset
- `Build` — koontijärjestelmä, riippuvuudet, asetukset/CI
- `Core` — ydintoiminnot ja ominaisuudet (esim. `src/co_op_translator/core`)

Esimerkkejä:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

Huomioita:
- PR-otsikoihin lisätään usein etuliite automaattisesti tunnisteiden perusteella; tarkista, että luotu etuliite on oikein.

### PR-otsikon muoto

Käytä selkeitä ja ytimekkäitä otsikoita. Suosi samaa rakennetta kuin lopullisessa squash-commitissa:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## Vianmääritys

- Yleisiä ongelmia ja ratkaisuja: `docs/troubleshooting.md`
- Tuetut kielet ja huomioita (mukaan lukien fontit/tunnetut ongelmat): `docs/supported-languages.md`
- Jos muistikirjoissa on linkkiongelmia, suorita uudelleen: `migrate-links -l "all" -y`

## Huomioita agenteille

- Suosi Poetrya toistettavien ympäristöjen luomiseen; muussa tapauksessa käytä `requirements.txt`.
- Kun kutsut CLI-työkaluja CI:ssä, välitä vaaditut salaisuudet ympäristömuuttujina tai `.env` injektoinnin kautta.
- Monorepojen käyttäjille tämä arkisto toimii itsenäisenä pakettina; alapakettien koordinointia ei tarvita.

- Moniarkkitehtuuria koskevat ohjeet: säilytä `linux/arm64` ARM-käyttäjien ollessa (Apple Silicon/ARM-palvelimet) kohderyhmänä; muussa tapauksessa `linux/amd64` riittää yksinkertaisuuden vuoksi.
- Ohjaa käyttäjät Dockerin pika-aloitusohjeeseen kohdassa `README.md` kun he haluavat käyttää konttia; sisällytä Bash- ja PowerShell-versiot lainausmerkkien eroavaisuuksien vuoksi.
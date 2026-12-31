# AGENTS.md

## Prehľad projektu

Co‑op Translator je nástroj príkazového riadka v jazyku Python a pracovný postup GitHub Actions, ktorý prekladá súbory Markdown, poznámkové bloky Jupyter a text v obrázkoch do viacerých jazykov. Výstupy ukladá do priečinkov podľa jazykov a synchronizuje preklady so zdrojovým obsahom. Projekt je štruktúrovaný ako knižnica spravovaná nástrojom Poetry s vstupnými bodmi CLI.

### Prehľad architektúry

- Vstupné body CLI (`translate`, `migrate-links`, `evaluate`) spúšťajú jednotné CLI, ktoré smeruje požiadavky na preklad, migráciu odkazov a vyhodnocovanie.
- Načítavač konfigurácie načíta `.env` a automaticky rozpozná poskytovateľa LLM (Azure OpenAI alebo OpenAI) a v prípade požiadavky aj nakonfigurovaného poskytovateľa prekladu obrázkov.
- Jadro prekladu spracúva Markdown a poznámkové bloky; kanál počítačového videnia extrahuje text z obrázkov, keď sa používa `-img` .
- Výstupy sa ukladajú do `translations/<lang>/` pre text a `translated_images/` pre obrázky pri zachovaní pôvodnej štruktúry.

### Kľúčové technológie a frameworky

- Python 3.11–3.14, Poetry na správu balíkov
- CLI: `click`
- LLM/Súpravy SDK pre AI: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- Počítačové videnie: Azure AI Vision, Document Intelligence Read alebo Azure OpenAI
- HTTP a údaje: `httpx`, `pydantic`
- Práca s obrázkami: `pillow`, `opencv-python`, `matplotlib`
- Nástroje: `pytest`, `black`, `ruff`

## Príkazy na nastavenie

### Požiadavky

- Python 3.11–3.14
- Predplatné Azure (voliteľné, pre služby Azure AI)
- Prístup na internet pre LLM/rozhrania API počítačového videnia (napr. Azure OpenAI/OpenAI, Azure AI Vision)

### Možnosť A: Poetry (odporúčané)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### Možnosť B: pip/venv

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

## Používanie pre koncových používateľov

### Docker (publikovaný obraz)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

Poznámky:
- Predvolený vstupný bod je `translate`. Prepíšte ho pomocou `--entrypoint migrate-links` na migráciu odkazov.
- Ak chcete anonymné sťahovanie, nastavte viditeľnosť balíka GHCR na Public.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### Konfigurácia prostredia

Vytvorte súbor `.env` v koreňovom priečinku úložiska a zadajte prihlasovacie údaje/koncové body pre vybraný jazykový model a (prípadne) službu počítačového videnia. Informácie o nastavení konkrétnych poskytovateľov nájdete v `docs/azure-ai-setup.md`.

### Požadované premenné prostredia

Musí byť nakonfigurovaný aspoň jeden poskytovateľ LLM. Ak chcete prekladať obrázky, nakonfigurujte poskytovateľa počítačového videnia.

- Azure OpenAI (preklad textu):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (alternatíva na preklad textu):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (voliteľné)
  - `OPENAI_CHAT_MODEL_ID` (povinné pri použití poskytovateľa OpenAI)
  - `OPENAI_BASE_URL` (voliteľné; predvolená hodnota je `https://api.openai.com/v1`)

- Pri používaní vyberte poskytovateľa prekladu obrázkov `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (predvolený) používa GPT-6.1 Terra v Azure OpenAI na rozpoznávanie aj preklad. Vyžaduje vstup obrázka, režim JSON a nízku úroveň uvažovania. V tomto režime vynechajte samostatné prihlasovacie údaje OCR.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` vyberie Document Intelligence Read (`2024-11-30`). Iba explicitné `azure_computer_vision` používa zastaranú službu Image Analysis.
  - `AZURE_AI_SERVICE_API_KEY` (uprednostňované) alebo staršie `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

Príklad `.env` úryvok:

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

Poznámky:

- Nástroj automaticky rozpozná dostupného poskytovateľa LLM; nakonfigurujte Azure OpenAI alebo OpenAI.
- Samostatné OCR vyžaduje obe premenné `AZURE_AI_SERVICE_API_KEY` a `AZURE_AI_SERVICE_ENDPOINT`.
- CLI zobrazí zrozumiteľnú chybu, ak chýbajú povinné premenné.

## Pracovný postup vývoja

- Zdrojový kód sa nachádza v `src/co_op_translator`; testy v `tests/`.
- Hlavné CLI (inštalované prostredníctvom vstupných bodov):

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

Ďalšie informácie o používaní nájdete v `docs/`.

## Pokyny na testovanie

Testy spúšťajte z koreňového priečinka úložiska. Niektoré testy môžu vyžadovať prihlasovacie údaje k API; v prípade potreby ich vynechajte.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

Voliteľné pokrytie testami (vyžaduje `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## Pokyny pre štýl kódu

- Formátovač: Black (nakonfigurovaný v `pyproject.toml`, dĺžka riadka 88)
- Linter: Ruff (nakonfigurovaný v `pyproject.toml`, dĺžka riadka 120)
- Kontrola typov: mypy (konfigurácia je k dispozícii; zapnite ju, ak je nástroj nainštalovaný)

Príkazy:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Zdrojový kód Pythonu ukladajte do `src/`, testy do `tests/`a uprednostňujte explicitné importy v rámci menného priestoru balíka (`co_op_translator.*`).

## Zostavenie a nasadenie

Artefakty zostavenia sa publikujú do `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

Automatizáciu prostredníctvom GitHub Actions možno použiť; pozrite si:

- `docs/github-actions.md`

### Obraz kontajnera (GHCR)

- Oficiálny obraz: `ghcr.io/azure/co-op-translator:<tag>`
- Značky: `latest` (na main), sémantické značky, ako napríklad `vX.Y.Z`, a značka `sha` značka
- Viac architektúr: `linux/amd64, linux/arm64` podporované cez Buildx
- Vzor Dockerfile: zostavte kolesá závislostí v prostredí builder (pomocou `build-essential` a `python3-dev`) a nainštalujte ich z lokálneho úložiska kolies v prostredí runtime (`pip install --no-index --find-links=/wheels`)
- Pracovný postup: `.github/workflows/docker-publish.yml` zostavuje a odosiela obrazy do GHCR

## Bezpečnostné aspekty

- Kľúče API a koncové body uchovávajte v `.env` alebo v úložisku tajomstiev CI; nikdy neukladajte tajomstvá do úložiska.
- Na preklad obrázkov použite prihlasovacie údaje vybraného poskytovateľa počítačového videnia.
- Overte kvóty poskytovateľa/a limity požiadaviek pri spúšťaní veľkých dávok prekladov.

## Pokyny pre žiadosti o stiahnutie

### Pred odoslaním

1. **Otestujte svoje zmeny:**
   - Spustite celé dotknuté poznámkové bloky
   - Overte, že sa všetky bunky vykonajú bez chýb
   - Skontrolujte, či sú výstupy vhodné

2. **Aktualizácie dokumentácie:**
   - Aktualizujte `README.md` pri pridávaní nových konceptov
   - Pri zložitom kóde pridajte do poznámkových blokov komentáre
   - Uistite sa, že bunky Markdown vysvetľujú účel

3. **Zmeny súborov:**
   - Neodosielajte `.env` súbory (použite `.env.example`)
   - Neodosielajte `venv/` ani `__pycache__/` priečinky
   - Ponechajte výstupy poznámkových blokov, ak ilustrujú koncepty
   - Odstráňte dočasné súbory a záložné poznámkové bloky (`*-backup.ipynb`)

4. **Štýl a formátovanie:**
   - Dodržiavajte pokyny pre štýl a formátovanie
   - Spustite `poetry run black .` a `poetry run ruff check .` na kontrolu problémov so štýlom a formátovaním

5. **Pridajte/aktualizujte testy a pomocníka CLI:**
   - Pri zmene správania pridajte alebo aktualizujte testy
   - Dbajte na to, aby pomocník CLI zodpovedal zmenám


### Správa potvrdenia a stratégia zlučovania

Ako predvolenú stratégiu používame Squash and Merge. Záverečná správa squash potvrdenia by mala mať tento formát:

```bash
<type>: <description> (#<PR number>)
```

Povolené typy:
- `Docs` — aktualizácie dokumentácie
- `Build` — systém zostavovania, závislosti, konfigurácia/CI
- `Core` — základné funkcie a vlastnosti (napr. `src/co_op_translator/core`)

Príklady:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

Poznámky:
- Názvy PR sa často automaticky dopĺňajú podľa štítkov; overte, či je vytvorený prefix správny.

### Formát názvu PR

Používajte jasné a stručné názvy. Uprednostňujte rovnakú štruktúru ako pri záverečnom squash potvrdení:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## Ladenie a riešenie problémov

- Bežné problémy a riešenia: `docs/troubleshooting.md`
- Podporované jazyky a poznámky (vrátane písiem/známe problémy): `docs/supported-languages.md`
- Ak sa vyskytnú problémy s odkazmi v poznámkových blokoch, spustite znova: `migrate-links -l "all" -y`

## Poznámky pre agentov

- V záujme reprodukovateľných prostredí uprednostňujte Poetry; v opačnom prípade použite `requirements.txt`.
- Pri spúšťaní CLI v CI zadajte požadované tajomstvá prostredníctvom premenných prostredia alebo `.env` vloženia.
- Pre používateľov monorepozitára funguje toto úložisko ako samostatný balík; koordinácia podbalíkov nie je potrebná.

- Pokyny pre viac architektúr: ponechajte `linux/arm64` ak sú používateľmi ARM (Apple Silicon/servery ARM) cieľovou platformou; inak postačuje iba `linux/amd64` kvôli jednoduchosti.
- Používateľov, ktorí uprednostňujú kontajnery, odkážte na Docker Quick Start v `README.md` ; uveďte varianty pre Bash aj PowerShell, pretože sa líši spôsob zápisu úvodzoviek.
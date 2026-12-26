# AGENTS.md

## Přehled projektu

Co‑op Translator je nástroj příkazového řádku v Pythonu a workflow GitHub Actions, který překládá soubory Markdown, notebooky Jupyter a text v obrázcích do více jazyků. Výstupy ukládá do složek určených pro jednotlivé jazyky a udržuje překlady synchronizované se zdrojovým obsahem. Projekt je uspořádán jako knihovna spravovaná pomocí Poetry s vstupními body CLI.

### Přehled architektury

- Vstupní body CLI (`translate`, `migrate-links`, `evaluate`) vyvolávají jednotné CLI, které předává řízení překladům, migraci odkazů a vyhodnocování.
- Načítání konfigurace čte `.env` a automaticky rozpozná poskytovatele LLM (Azure OpenAI nebo OpenAI) a na vyžádání nakonfigurovaného poskytovatele překladu obrázků.
- Jádro překladu zpracovává Markdown a notebooky; obrazový proces extrahuje text z obrázků, když se používá `-img` .
- Výstupy jsou uspořádány do `translations/<lang>/` pro text a `translated_images/` pro obrázky při zachování původní struktury.

### Klíčové technologie a frameworky

- Python 3.11–3.14, Poetry pro správu balíčků
- CLI: `click`
- LLM/Sady SDK pro AI: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- Vize: Azure AI Vision, Document Intelligence Read nebo Azure OpenAI
- HTTP a data: `httpx`, `pydantic`
- Zpracování obrázků: `pillow`, `opencv-python`, `matplotlib`
- Nástroje: `pytest`, `black`, `ruff`

## Příkazy pro nastavení

### Požadavky

- Python 3.11–3.14
- Předplatné Azure (volitelné, pro služby Azure AI)
- Přístup k internetu pro LLM/rozhraní API Vision (např. Azure OpenAI/OpenAI, Azure AI Vision)

### Možnost A: Poetry (doporučeno)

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

## Použití pro koncové uživatele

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
- Výchozí vstupní bod je `translate`. Přepište jej pomocí `--entrypoint migrate-links` pro migraci odkazů.
- Pro anonymní stahování zajistěte, aby byla viditelnost balíčku GHCR nastavena na Public.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### Konfigurace prostředí

Vytvořte soubor `.env` v kořenovém adresáři úložiště a zadejte přihlašovací údaje/koncové body pro zvolený jazykový model a (volitelně) službu vize. Nastavení konkrétních poskytovatelů najdete v `docs/azure-ai-setup.md`.

### Požadované proměnné prostředí

Musí být nakonfigurován alespoň jeden poskytovatel LLM. Pro překlad obrázků nakonfigurujte poskytovatele vize.

- Azure OpenAI (překlad textu):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (alternativa pro překlad textu):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (volitelné)
  - `OPENAI_CHAT_MODEL_ID` (povinné při použití poskytovatele OpenAI)
  - `OPENAI_BASE_URL` (volitelné; výchozí hodnota je `https://api.openai.com/v1`)

- Při použití zvolte poskytovatele překladu obrázků `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (výchozí) pro rozpoznávání i překlad používá GPT-6.1 Terra v Azure OpenAI. Vyžaduje obrazový vstup, režim JSON a nízkou míru uvažování. V tomto režimu vynechte samostatné přihlašovací údaje OCR.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` vybere Document Intelligence Read (`2024-11-30`). Pouze výslovné nastavení `azure_computer_vision` používá zastaralou funkci Image Analysis.
  - `AZURE_AI_SERVICE_API_KEY` (upřednostňováno) nebo starší `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

Příklad `.env` ukázka:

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

- Nástroj automaticky rozpozná dostupného poskytovatele LLM; nakonfigurujte buď Azure OpenAI, nebo OpenAI.
- Samostatné OCR vyžaduje obojí `AZURE_AI_SERVICE_API_KEY` a `AZURE_AI_SERVICE_ENDPOINT`.
- CLI zobrazí srozumitelnou chybu, pokud chybí požadované proměnné.

## Vývojový workflow

- Zdrojový kód se nachází v `src/co_op_translator`; testy v `tests/`.
- Hlavní rozhraní CLI (instalovaná prostřednictvím vstupních bodů):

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

Další dokumentaci k použití najdete v `docs/`.

## Pokyny k testování

Testy spouštějte z kořenového adresáře úložiště. Některé testy mohou vyžadovat přihlašovací údaje k API; v případě potřeby je přeskočte.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

Volitelné pokrytí (vyžaduje `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## Pokyny ke stylu kódu

- Formátovač: Black (nakonfigurovaný v `pyproject.toml`, délka řádku 88)
- Linter: Ruff (nakonfigurovaný v `pyproject.toml`, délka řádku 120)
- Kontrola typů: mypy (konfigurace je k dispozici; povolte ji, pokud je nainstalována)

Příkazy:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Uspořádejte zdrojové soubory Pythonu do `src/`, testy do `tests/`, a upřednostňujte explicitní importy v rámci jmenného prostoru balíčku (`co_op_translator.*`).

## Sestavení a nasazení

Artefakty sestavení se publikují do `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

Je podporována automatizace prostřednictvím GitHub Actions; viz:

- `docs/github-actions.md`

### Obraz kontejneru (GHCR)

- Oficiální obraz: `ghcr.io/azure/co-op-translator:<tag>`
- Značky: `latest` (na main), sémantické značky jako `vX.Y.Z`a také značka `sha` tag
- Více architektur: `linux/amd64, linux/arm64` podporováno prostřednictvím Buildx
- Vzor Dockerfile: sestavení kol závislostí ve fázi builder (s `build-essential` a `python3-dev`) a instalace z místního úložiště kol ve fázi runtime (`pip install --no-index --find-links=/wheels`)
- Workflow: `.github/workflows/docker-publish.yml` sestavuje a odesílá obrazy do GHCR

## Bezpečnostní hlediska

- Uchovávejte klíče API a koncové body v `.env` nebo v úložišti tajných údajů CI; nikdy tajné údaje nevkládejte do verzovacího systému.
- Pro překlad obrázků používejte přihlašovací údaje zvoleného poskytovatele vize.
- Ověřte kvóty poskytovatele/a limity četnosti při spouštění rozsáhlých dávek překladů.

## Pokyny pro žádosti o začlenění změn

### Před odesláním

1. **Otestujte své změny:**
   - Spusťte všechny dotčené notebooky
   - Ověřte, že se všechny buňky spouštějí bez chyb
   - Zkontrolujte, zda jsou výstupy vhodné

2. **Aktualizace dokumentace:**
   - Aktualizujte `README.md` při přidávání nových konceptů
   - U složitého kódu přidejte do notebooků komentáře
   - Zajistěte, aby buňky Markdown vysvětlovaly svůj účel

3. **Změny souborů:**
   - Nezahrnujte do potvrzení `.env` soubory (použijte `.env.example`)
   - Nezařazujte do potvrzení `venv/` ani `__pycache__/` adresáře
   - Výstupy notebooků ponechte, pokud ilustrují koncepty
   - Odstraňte dočasné soubory a záložní notebooky (`*-backup.ipynb`)

4. **Styl a formátování:**
   - Dodržujte pokyny pro styl a formátování
   - Spusťte `poetry run black .` a `poetry run ruff check .` ke kontrole problémů se stylem a formátováním

5. **Přidání/aktualizace testů a nápovědy CLI:**
   - Při změně chování přidejte nebo aktualizujte testy
   - Zajistěte, aby nápověda CLI odpovídala změnám


### Zpráva o potvrzení změn a strategie slučování

Jako výchozí způsob používáme Squash and Merge. Zpráva výsledného squash potvrzení změn by měla mít tento formát:

```bash
<type>: <description> (#<PR number>)
```

Povolené typy:
- `Docs` — aktualizace dokumentace
- `Build` — systém sestavení, závislosti, konfigurace/CI
- `Core` — základní funkce a vlastnosti (např. `src/co_op_translator/core`)

Příklady:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

Poznámky:
- Názvy žádostí o začlenění změn se často automaticky doplňují podle štítků; ověřte, že vygenerovaná předpona je správná.

### Formát názvu žádosti o začlenění změn

Používejte jasné a stručné názvy. Upřednostňujte stejnou strukturu jako u výsledného squash potvrzení změn:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## Ladění a řešení problémů

- Časté problémy a jejich řešení: `docs/troubleshooting.md`
- Podporované jazyky a poznámky (včetně písem/známé problémy): `docs/supported-languages.md`
- Při potížích s odkazy v noteboocích spusťte znovu: `migrate-links -l "all" -y`

## Poznámky pro agenty

- Pro reprodukovatelná prostředí upřednostňujte Poetry; jinak použijte `requirements.txt`.
- Při spouštění CLI v CI předávejte požadované tajné údaje prostřednictvím proměnných prostředí nebo `.env` vkládání.
- Pro uživatele monorepozitářů funguje toto úložiště jako samostatný balíček; není nutné koordinovat dílčí balíčky.

- Pokyny pro více architektur: ponechte `linux/arm64` pokud jsou uživateli zařízení ARM (Apple Silicon/servery ARM) cílovou skupinou; jinak `linux/amd64` pro jednoduchost postačí pouze.
- Uživatelům, kteří upřednostňují použití kontejneru, doporučte Docker Quick Start v `README.md` ; kvůli rozdílům v uvozování uveďte varianty pro Bash i PowerShell.
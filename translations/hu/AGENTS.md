# AGENTS.md

## A projekt áttekintése

A Co‑op Translator egy Python-parancssori eszköz és GitHub Actions-munkafolyamat, amely Markdown-fájlokat, Jupyter-notebookokat és képeken található szöveget fordít több nyelvre. A kimeneteket nyelvspecifikus mappákba rendezi, és a fordításokat szinkronban tartja a forrástartalommal. A projekt Poetry által kezelt könyvtárként épül fel, CLI-belépési pontokkal.

### Architektúra áttekintése

- CLI-belépési pontok (`translate`, `migrate-links`, `evaluate`) egységes CLI-t hívnak meg, amely a fordítási, hivatkozás-migrációs és kiértékelési folyamatokat indítja el.
- A konfigurációbetöltő beolvassa `.env` és automatikusan felismeri az LLM-szolgáltatót (Azure OpenAI vagy OpenAI) és igény esetén a konfigurált képfordítási szolgáltatót is.
- A fordítási mag kezeli a Markdown-fájlokat és a notebookokat; a képfeldolgozó folyamat képekből nyer ki szöveget, amikor `-img` van használatban.
- A kimenetek a következőkbe vannak rendezve: `translations/<lang>/` a szövegekhez, illetve `translated_images/` a képekhez, az eredeti struktúra megőrzésével.

### Főbb technológiák és keretrendszerek

- Python 3.11–3.14, Poetry a csomagkezeléshez
- CLI: `click`
- LLM/AI SDK-k: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- Látás: Azure AI Vision, Document Intelligence Read vagy Azure OpenAI
- HTTP és adatok: `httpx`, `pydantic`
- Képkezelés: `pillow`, `opencv-python`, `matplotlib`
- Eszközök: `pytest`, `black`, `ruff`

## Telepítési parancsok

### Előfeltételek

- Python 3.11–3.14
- Azure-előfizetés (nem kötelező, Azure AI-szolgáltatások használatához)
- Internet-hozzáférés az LLM-/és Vision API-khoz (például Azure OpenAI/OpenAI, Azure AI Vision)

### A lehetőség: Poetry (ajánlott)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### B lehetőség: pip/venv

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

## Végfelhasználói használat

### Docker (közzétett lemezkép)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

Megjegyzések:
- Az alapértelmezett belépési pont a `translate`. Felülbírálás ezzel: `--entrypoint migrate-links` a hivatkozások migrálásához.
- Névtelen letöltésekhez állítsa a GHCR-csomag láthatóságát Public értékre.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### Környezeti konfiguráció

Hozzon létre egy `.env` fájlt a tároló gyökérkönyvtárában, és adja meg a hitelesítő adatokat/a kiválasztott nyelvi modell végpontjaihoz és (igény szerint a) látásszolgáltatáshoz. A szolgáltatóspecifikus beállításokért lásd: `docs/azure-ai-setup.md`.

### Szükséges környezeti változók

Legalább egy LLM-szolgáltatót konfigurálni kell. Képek fordításához konfiguráljon egy látásszolgáltatót.

- Azure OpenAI (szövegfordítás):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (alternatíva a szövegfordításhoz):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (nem kötelező)
  - `OPENAI_CHAT_MODEL_ID` (az OpenAI-szolgáltató használatakor kötelező)
  - `OPENAI_BASE_URL` (nem kötelező; alapértelmezés szerint `https://api.openai.com/v1`)

- Válasszon képfordítási szolgáltatót a következő használatakor: `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (alapértelmezett) az Azure OpenAI GPT-6.1 Terra modelljét használja mind a felismeréshez, mind a fordításhoz. Ehhez képbemenet, JSON-mód és alacsony következtetési erőfeszítés szükséges. Ebben az üzemmódban hagyja ki a külön OCR-hitelesítő adatokat.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` a Document Intelligence Read szolgáltatást választja (`2024-11-30`). Csak kifejezett `azure_computer_vision` használja az elavult Image Analysis-t.
  - `AZURE_AI_SERVICE_API_KEY` (előnyben részesített) vagy örökölt `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

Példa `.env` részlet:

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

Megjegyzések:

- Az eszköz automatikusan felismeri az elérhető LLM-szolgáltatót; konfigurálja az Azure OpenAI vagy az OpenAI egyikét.
- A külön OCR-hez mindkettő szükséges: `AZURE_AI_SERVICE_API_KEY` és `AZURE_AI_SERVICE_ENDPOINT`.
- A CLI egyértelmű hibát jelez, ha hiányoznak a kötelező változók.

## Fejlesztési munkafolyamat

- A forráskód helye: `src/co_op_translator`a teszteké: `tests/`.
- Elsődleges CLI-k (belépési pontokon keresztül telepítve):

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

További használati dokumentációért lásd: `docs/`.

## Tesztelési útmutató

A teszteket a tároló gyökérkönyvtárából futtassa. Egyes tesztekhez API-hitelesítő adatok szükségesek lehetnek; szükség esetén hagyja ki ezeket.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

Opcionális lefedettség (szükséges hozzá: `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## Kódstílus-irányelvek

- Formázó: Black (konfigurálva itt: `pyproject.toml`, 88-as sorhossz)
- Lintelő: Ruff (konfigurálva itt: `pyproject.toml`, 120-as sorhossz)
- Típusellenőrzés: mypy (a konfiguráció rendelkezésre áll; engedélyezze, ha telepítve van)

Parancsok:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

A Python-forrásokat rendezze ide: `src/`a teszteket pedig ide: `tests/`, és részesítse előnyben a csomagnévtéren belüli, explicit importálást (`co_op_translator.*`).

## Összeállítás és telepítés

Az összeállítási artefaktumok közzététele itt történik: `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

A GitHub Actions-en keresztüli automatizálás támogatott; lásd:

- `docs/github-actions.md`

### Konténerkép (GHCR)

- Hivatalos lemezkép: `ghcr.io/azure/co-op-translator:<tag>`
- Címkék: `latest` (a main ágon)szemantikus címkék, például `vX.Y.Z`és egy `sha` címke
- Több architektúra: `linux/amd64, linux/arm64` Buildx használatával támogatott
- Dockerfile-minta: a függőségi wheel-csomagok összeállítása a builder szakaszban (a következővel: `build-essential` és `python3-dev`) majd telepítés a helyi wheelhouse-ból a futtatási szakaszban (`pip install --no-index --find-links=/wheels`)
- Munkafolyamat: `.github/workflows/docker-publish.yml` összeállítja a képet, és feltölti a GHCR-be

## Biztonsági megfontolások

- Az API-kulcsokat és végpontokat tartsa itt: `.env` vagy a CI titokkezelőjében; soha ne véglegesítsen titkokat.
- Képfordításhoz a kiválasztott látásszolgáltató hitelesítő adatait használja.
- Ellenőrizze a szolgáltatói kvótákat/és sebességkorlátokat nagy fordítási kötegek futtatásakor.

## Pull requestekre vonatkozó irányelvek

### Beküldés előtt

1. **Tesztelje a módosításait:**
   - Futtassa le teljes egészében az érintett notebookokat
   - Ellenőrizze, hogy minden cella hiba nélkül végrehajtódik-e
   - Győződjön meg arról, hogy a kimenetek megfelelőek

2. **Dokumentáció frissítései:**
   - Frissítse a `README.md` új fogalmak hozzáadásakor
   - Összetett kód esetén fűzzön megjegyzéseket a notebookokhoz
   - Gondoskodjon arról, hogy a Markdown-cellák ismertessék a céljukat

3. **Fájlmódosítások:**
   - Ne véglegesítsen `.env` fájlokat (használjon `.env.example`)
   - Ne véglegesítsen `venv/` vagy `__pycache__/` könyvtárakat
   - Tartsa meg a notebookok kimeneteit, ha azok fogalmakat szemléltetnek
   - Távolítsa el az ideiglenes fájlokat és biztonsági mentési notebookokat (`*-backup.ipynb`)

4. **Stílus és formázás:**
   - Kövesse a stílusra és formázásra vonatkozó irányelveket
   - Futtassa a `poetry run black .` és a `poetry run ruff check .` programot a stílus- és formázási problémák ellenőrzéséhez

5. **Adjon hozzá/teszteket, és frissítse a CLI súgóját:**
   - Viselkedésmódosítás esetén adjon hozzá vagy frissítsen teszteket
   - A CLI súgóját igazítsa a módosításokhoz


### Véglegesítési üzenet és egyesítési stratégia

Alapértelmezés szerint a Squash and Merge módszert használjuk. A végleges squash-commit üzenetének az alábbi formát kell követnie:

```bash
<type>: <description> (#<PR number>)
```

Engedélyezett típusok:
- `Docs` — dokumentációs frissítések
- `Build` — összeállítási rendszer, függőségek, konfiguráció/CI
- `Core` — alapvető funkciók és képességek (például `src/co_op_translator/core`)

Példák:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

Megjegyzések:
- A PR-címek gyakran automatikusan kapnak előtagot a címkék alapján; ellenőrizze, hogy a létrehozott előtag helyes-e.

### PR-cím formátuma

Használjon világos, tömör címeket. Lehetőleg kövesse a végleges squash-commit szerkezetét:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## Hibakeresés és hibaelhárítás

- Gyakori problémák és megoldások: `docs/troubleshooting.md`
- Támogatott nyelvek és megjegyzések (a betűkészleteket is beleértve/ismert problémák): `docs/supported-languages.md`
- Notebookokban előforduló hivatkozási problémák esetén futtassa újra: `migrate-links -l "all" -y`

## Megjegyzések az ügynökök számára

- Az ismételhető környezetekhez részesítse előnyben a Poetry használatát; ellenkező esetben használja a `requirements.txt`.
- CI-ben CLI-k meghívásakor a szükséges titkokat környezeti változókon vagy `.env` beadásán keresztül adja meg.
- Monorepo-felhasználók számára ez a tároló önálló csomagként működik; nincs szükség az alcsomagok összehangolására.

- Többarchitektúrás útmutatás: tartsa meg a `linux/arm64` értéket, ha ARM-felhasználók (Apple Silicon rendszereken/vagy ARM-kiszolgálókon) is célközönség; ellenkező esetben a `linux/amd64` kizárólagos használata is megfelelő az egyszerűség kedvéért.
- Irányítsa a felhasználókat a Docker gyorsindítási útmutatójához itt: `README.md` ha konténeres használatot részesítenek előnyben; az idézőjelek kezelésének különbségei miatt mellékeljen Bash- és PowerShell-változatot is.
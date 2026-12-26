# AGENTS.md

## Prezentarea proiectului

Co‑op Translator este un instrument Python pentru linia de comandă și un flux de lucru GitHub Actions care traduce fișiere Markdown, notebook-uri Jupyter și text din imagini în mai multe limbi. Organizează rezultatele în directoare specifice fiecărei limbi și menține traducerile sincronizate cu conținutul sursă. Proiectul este structurat ca o bibliotecă gestionată cu Poetry, cu puncte de intrare CLI.

### Prezentarea arhitecturii

- Puncte de intrare CLI (`translate`, `migrate-links`, `evaluate`) apelează un CLI unificat care gestionează fluxurile de traducere, migrare a linkurilor și evaluare.
- Încărcătorul de configurare citește `.env` și detectează automat furnizorul LLM (Azure OpenAI sau OpenAI) și, dacă se solicită, furnizorul configurat pentru traducerea imaginilor.
- Componenta centrală de traducere gestionează Markdown și notebook-uri; fluxul de procesare vizuală extrage textul din imagini atunci când se folosește `-img` .
- Rezultatele sunt organizate în `translations/<lang>/` pentru text și `translated_images/` pentru imagini, păstrând structura originală.

### Tehnologii și cadre de lucru cheie

- Python 3.11–3.14, Poetry pentru gestionarea pachetelor
- CLI: `click`
- LLM/SDK-uri AI: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- Procesare vizuală: Azure AI Vision, Document Intelligence Read sau Azure OpenAI
- HTTP și date: `httpx`, `pydantic`
- Procesarea imaginilor: `pillow`, `opencv-python`, `matplotlib`
- Instrumente: `pytest`, `black`, `ruff`

## Comenzi de configurare

### Cerințe preliminare

- Python 3.11–3.14
- Abonament Azure (opțional, pentru serviciile Azure AI)
- Acces la internet pentru LLM/API-uri Vision (de exemplu, Azure OpenAI/OpenAI, Azure AI Vision)

### Opțiunea A: Poetry (recomandată)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### Opțiunea B: pip/venv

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

## Utilizarea de către utilizatorii finali

### Docker (imagine publicată)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

Note:
- Punctul de intrare implicit este `translate`. Suprascrieți cu `--entrypoint migrate-links` pentru migrarea linkurilor.
- Asigurați-vă că vizibilitatea pachetului GHCR este Public, pentru a permite extragerile anonime.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### Configurarea mediului

Creați un fișier `.env` în rădăcina depozitului și furnizați acreditările/și punctele finale pentru modelul lingvistic ales și (opțional) serviciul de procesare vizuală. Pentru configurarea specifică fiecărui furnizor, consultați `docs/azure-ai-setup.md`.

### Variabile de mediu obligatorii

Trebuie configurat cel puțin un furnizor LLM. Pentru traducerea imaginilor, configurați un furnizor de procesare vizuală.

- Azure OpenAI (traducerea textului):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (alternativă pentru traducerea textului):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (opțional)
  - `OPENAI_CHAT_MODEL_ID` (obligatoriu la utilizarea furnizorului OpenAI)
  - `OPENAI_BASE_URL` (opțional; valoarea implicită este `https://api.openai.com/v1`)

- Alegeți un furnizor pentru traducerea imaginilor atunci când utilizați `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (implicit) folosește GPT-6.1 Terra pe Azure OpenAI atât pentru recunoaștere, cât și pentru traducere. Necesită intrare de tip imagine, modul JSON și un efort redus de raționare. În acest mod, omiteți acreditările OCR separate.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` selectează Document Intelligence Read (`2024-11-30`). Numai valoarea explicită `azure_computer_vision` utilizează Image Analysis, care este depreciat.
  - `AZURE_AI_SERVICE_API_KEY` (preferată) sau cea veche `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

Exemplu `.env` fragment:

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

Note:

- Instrumentul detectează automat furnizorul LLM disponibil; configurați fie Azure OpenAI, fie OpenAI.
- OCR-ul separat necesită ambele variabile `AZURE_AI_SERVICE_API_KEY` și `AZURE_AI_SERVICE_ENDPOINT`.
- CLI va afișa o eroare clară dacă lipsesc variabile obligatorii.

## Fluxul de lucru pentru dezvoltare

- Codul sursă se află în `src/co_op_translator`; testele, în `tests/`.
- CLI-uri principale (instalate prin punctele de intrare):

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

Consultați documentația suplimentară de utilizare în `docs/`.

## Instrucțiuni de testare

Rulați testele din rădăcina depozitului. Unele teste pot necesita acreditări API; omiteți-le când este necesar.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

Acoperirea opțională a codului (necesită `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## Ghid de stil al codului

- Formatare: Black (configurat în `pyproject.toml`, lungime de linie 88)
- Linter: Ruff (configurat în `pyproject.toml`, lungime de linie 120)
- Verificarea tipurilor: mypy (configurație prezentă; activați-o dacă este instalată)

Comenzi:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Organizați sursele Python în `src/`, testele în `tests/`și preferați importurile explicite în spațiul de nume al pachetului (`co_op_translator.*`).

## Compilare și implementare

Artefactele de compilare sunt publicate în `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

Este acceptată automatizarea prin GitHub Actions; consultați:

- `docs/github-actions.md`

### Imagine container (GHCR)

- Imagine oficială: `ghcr.io/azure/co-op-translator:<tag>`
- Etichete: `latest` (pe main), etichete semantice precum `vX.Y.Z`, și o etichetă `sha` etichetă
- Multi-arhitectură: `linux/amd64, linux/arm64` acceptată prin Buildx
- Model Dockerfile: compilați roțile de dependențe în etapa builder (cu `build-essential` și `python3-dev`) și instalați din depozitul local de roți în etapa runtime (`pip install --no-index --find-links=/wheels`)
- Flux de lucru: `.github/workflows/docker-publish.yml` compilează și publică în GHCR

## Aspecte de securitate

- Păstrați cheile API și punctele finale în `.env` sau în seiful de secrete al CI; nu includeți niciodată secretele în commit.
- Pentru traducerea imaginilor, utilizați acreditările furnizorului de procesare vizuală selectat.
- Validați cotele furnizorului/și limitele de solicitări atunci când rulați loturi mari de traduceri.

## Ghid pentru solicitările de integrare

### Înainte de trimitere

1. **Testați modificările:**
   - Rulați complet notebook-urile afectate
   - Verificați dacă toate celulele se execută fără erori
   - Verificați dacă rezultatele sunt adecvate

2. **Actualizări ale documentației:**
   - Actualizați `README.md` dacă adăugați concepte noi
   - Adăugați comentarii în notebook-uri pentru codul complex
   - Asigurați-vă că celulele Markdown explică scopul

3. **Modificări ale fișierelor:**
   - Evitați să includeți în commit `.env` fișiere (utilizați `.env.example`)
   - Nu includeți în commit `venv/` sau `__pycache__/` directoare
   - Păstrați rezultatele notebook-urilor atunci când ilustrează concepte
   - Eliminați fișierele temporare și copiile de siguranță ale notebook-urilor (`*-backup.ipynb`)

4. **Stil și formatare:**
   - Respectați recomandările de stil și formatare
   - Rulați `poetry run black .` și `poetry run ruff check .` pentru a verifica problemele de stil și formatare

5. **Adăugați/actualizați testele și ajutorul CLI:**
   - Adăugați sau actualizați testele atunci când modificați comportamentul
   - Păstrați ajutorul CLI în concordanță cu modificările


### Mesajul de commit și strategia de îmbinare

Folosim Squash and Merge în mod implicit. Mesajul final al commitului squash trebuie să respecte formatul următor:

```bash
<type>: <description> (#<PR number>)
```

Tipuri permise:
- `Docs` — actualizări ale documentației
- `Build` — sistemul de compilare, dependențe, configurare/CI
- `Core` — funcționalitate și caracteristici de bază (de exemplu, `src/co_op_translator/core`)

Exemple:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

Note:
- Titlurile PR-urilor primesc adesea automat un prefix pe baza etichetelor; verificați dacă prefixul generat este corect.

### Formatul titlului PR

Folosiți titluri clare și concise. Preferați aceeași structură ca în mesajul final al commitului squash:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## Depanare și rezolvarea problemelor

- Probleme frecvente și soluții: `docs/troubleshooting.md`
- Limbi acceptate și note (inclusiv fonturile/probleme cunoscute): `docs/supported-languages.md`
- Pentru probleme cu linkurile din notebook-uri, rulați din nou: `migrate-links -l "all" -y`

## Note pentru agenți

- Preferați Poetry pentru medii reproductibile; în caz contrar, utilizați `requirements.txt`.
- La invocarea CLI-urilor în CI, furnizați secretele necesare prin variabile de mediu sau prin `.env` injectare.
- Pentru utilizatorii de monorepo, acest depozit funcționează ca un pachet independent; nu este necesară coordonarea cu subpachete.

- Recomandări pentru multi-arhitectură: păstrați `linux/arm64` atunci când utilizatorii ARM (Apple Silicon/serverele ARM) sunt vizate; în caz contrar, este suficient doar `linux/amd64` pentru simplitate.
- Îndrumați utilizatorii către Docker Quick Start din `README.md` atunci când preferă utilizarea containerelor; includeți variante pentru Bash și PowerShell, din cauza diferențelor de escapare a ghilimelelor.
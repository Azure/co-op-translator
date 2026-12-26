# AGENTS.md

## Panoramica del progetto

Co‑op Translator è uno strumento da riga di comando Python e un workflow di GitHub Actions che traduce file Markdown, notebook Jupyter e testo nelle immagini in più lingue. Organizza i risultati in cartelle specifiche per lingua e mantiene le traduzioni sincronizzate con i contenuti sorgente. Il progetto è strutturato come libreria gestita con Poetry, con punti di ingresso CLI.

### Panoramica dell’architettura

- Punti di ingresso CLI (`translate`, `migrate-links`, `evaluate`) invocano una CLI unificata che instrada i flussi di traduzione, migrazione dei link e valutazione.
- Il caricatore di configurazione legge `.env` e rileva automaticamente il provider LLM (Azure OpenAI o OpenAI) e, se richiesto, il provider di traduzione delle immagini configurato.
- Il nucleo di traduzione gestisce Markdown e notebook; la pipeline di visione estrae il testo dalle immagini quando viene utilizzato `-img` .
- I risultati sono organizzati in `translations/<lang>/` per il testo e `translated_images/` per le immagini, preservando la struttura originale.

### Tecnologie e framework principali

- Python 3.11–3.14, Poetry per la creazione dei pacchetti
- CLI: `click`
- LLM/SDK AI: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- Visione: Azure AI Vision, Document Intelligence Read o Azure OpenAI
- HTTP e dati: `httpx`, `pydantic`
- Imaging: `pillow`, `opencv-python`, `matplotlib`
- Strumenti: `pytest`, `black`, `ruff`

## Comandi di configurazione

### Prerequisiti

- Python 3.11–3.14
- Abbonamento Azure (facoltativo, per i servizi Azure AI)
- Accesso a Internet per le API LLM/e Vision (ad es., Azure OpenAI/OpenAI, Azure AI Vision)

### Opzione A: Poetry (consigliata)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### Opzione B: pip/venv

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

## Utilizzo da parte degli utenti finali

### Docker (immagine pubblicata)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

Note:
- Il punto di ingresso predefinito è `translate`. Sostituiscilo con `--entrypoint migrate-links` per la migrazione dei link.
- Assicurati che la visibilità del pacchetto GHCR sia impostata su Public per consentire i pull anonimi.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### Configurazione dell’ambiente

Crea un file `.env` nella radice del repository e fornisci le credenziali/e gli endpoint per il modello linguistico scelto e, (facoltativamente,) il servizio di visione. Per la configurazione specifica del provider, consulta `docs/azure-ai-setup.md`.

### Variabili di ambiente obbligatorie

Deve essere configurato almeno un provider LLM. Per la traduzione delle immagini, configura un provider di visione.

- Azure OpenAI (traduzione del testo):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (alternativa per la traduzione del testo):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (facoltativo)
  - `OPENAI_CHAT_MODEL_ID` (obbligatorio quando si usa il provider OpenAI)
  - `OPENAI_BASE_URL` (facoltativo; il valore predefinito è `https://api.openai.com/v1`)

- Scegli un provider di traduzione delle immagini quando usi `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (predefinito) usa GPT-6.1 Terra su Azure OpenAI sia per il riconoscimento che per la traduzione. Richiede input di immagini, modalità JSON e un basso livello di ragionamento. In questa modalità, ometti le credenziali OCR separate.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` seleziona Document Intelligence Read (`2024-11-30`). Solo `azure_computer_vision` esplicito utilizza Image Analysis deprecato.
  - `AZURE_AI_SERVICE_API_KEY` (preferito) o legacy `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

Esempio `.env` frammento:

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

- Lo strumento rileva automaticamente il provider LLM disponibile; configura Azure OpenAI oppure OpenAI.
- L’OCR separato richiede entrambi `AZURE_AI_SERVICE_API_KEY` e `AZURE_AI_SERVICE_ENDPOINT`.
- La CLI mostrerà un errore chiaro se mancano variabili obbligatorie.

## Workflow di sviluppo

- Il codice sorgente si trova in `src/co_op_translator`; i test in `tests/`.
- CLI principali (installate tramite punti di ingresso):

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

Consulta la documentazione aggiuntiva sull’utilizzo in `docs/`.

## Istruzioni per i test

Esegui i test dalla radice del repository. Alcuni test potrebbero richiedere credenziali API; saltali se necessario.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

Copertura facoltativa (richiede `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## Linee guida per lo stile del codice

- Formattatore: Black (configurato in `pyproject.toml`, lunghezza riga 88)
- Lint: Ruff (configurato in `pyproject.toml`, lunghezza riga 120)
- Controllo dei tipi: mypy (configurazione presente; abilitala se installata)

Comandi:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Organizza il codice sorgente Python in `src/`, i test in `tests/`e preferisci import espliciti all’interno dello spazio dei nomi del pacchetto (`co_op_translator.*`).

## Build e distribuzione

Gli artefatti di build vengono pubblicati su `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

È supportata l’automazione tramite GitHub Actions; consulta:

- `docs/github-actions.md`

### Immagine container (GHCR)

- Immagine ufficiale: `ghcr.io/azure/co-op-translator:<tag>`
- Tag: `latest` (su main), tag semantici come `vX.Y.Z`e un tag `sha` tag
- Multiarchitettura: `linux/amd64, linux/arm64` supportata tramite Buildx
- Modello Dockerfile: crea le wheel delle dipendenze nell’immagine builder (con `build-essential` e `python3-dev`) installa dal wheelhouse locale nell’immagine runtime (`pip install --no-index --find-links=/wheels`)
- Workflow: `.github/workflows/docker-publish.yml` crea e pubblica le immagini su GHCR

## Considerazioni sulla sicurezza

- Conserva le chiavi API e gli endpoint in `.env` o nell’archivio dei segreti della CI; non eseguire mai il commit di segreti.
- Per la traduzione delle immagini, usa le credenziali del provider di visione selezionato.
- Verifica le quote del provider/e i limiti di frequenza quando esegui batch di traduzione di grandi dimensioni.

## Linee guida per le pull request

### Prima dell’invio

1. **Testa le modifiche:**
   - Esegui completamente i notebook interessati
   - Verifica che tutte le celle vengano eseguite senza errori
   - Controlla che i risultati siano appropriati

2. **Aggiornamenti della documentazione:**
   - Aggiorna `README.md` se aggiungi nuovi concetti
   - Aggiungi commenti nei notebook per il codice complesso
   - Assicurati che le celle Markdown spieghino lo scopo

3. **Modifiche ai file:**
   - Evita di eseguire il commit di file `.env` file (usa `.env.example`)
   - Non eseguire il commit di `venv/` o delle `__pycache__/` directory
   - Mantieni i risultati dei notebook quando illustrano concetti
   - Rimuovi i file temporanei e i notebook di backup (`*-backup.ipynb`)

4. **Stile e formattazione:**
   - Segui le linee guida di stile e formattazione
   - Esegui `poetry run black .` e `poetry run ruff check .` per verificare la presenza di problemi di stile e formattazione

5. **Aggiungi/aggiorna i test e la guida della CLI:**
   - Aggiungi o aggiorna i test quando modifichi il comportamento
   - Mantieni la guida della CLI coerente con le modifiche


### Messaggio di commit e strategia di merge

Usiamo Squash and Merge come impostazione predefinita. Il messaggio finale del commit squash deve seguire questo formato:

```bash
<type>: <description> (#<PR number>)
```

Tipi consentiti:
- `Docs` — aggiornamenti della documentazione
- `Build` — sistema di build, dipendenze, configurazione/CI
- `Core` — funzionalità e caratteristiche principali (ad es., `src/co_op_translator/core`)

Esempi:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

Note:
- I titoli delle PR spesso ricevono automaticamente un prefisso in base alle etichette; verifica che il prefisso generato sia corretto.

### Formato del titolo della PR

Usa titoli chiari e concisi. Preferisci la stessa struttura del commit squash finale:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## Debug e risoluzione dei problemi

- Problemi comuni e relative soluzioni: `docs/troubleshooting.md`
- Lingue supportate e note (inclusi i font/problemi noti): `docs/supported-languages.md`
- Per problemi con i link nei notebook, esegui nuovamente: `migrate-links -l "all" -y`

## Note per gli agenti

- Preferisci Poetry per ambienti riproducibili; altrimenti usa `requirements.txt`.
- Quando invochi le CLI in CI, fornisci i segreti obbligatori tramite variabili d’ambiente o `.env` iniezione.
- Per chi utilizza il monorepo, questo repository funziona come pacchetto autonomo; non è necessario coordinare sottopacchetti.

- Indicazioni per la multiarchitettura: mantieni `linux/arm64` quando gli utenti ARM (Apple Silicon/server ARM) sono un obiettivo; altrimenti `linux/amd64` solo è accettabile per semplicità.
- Indirizza gli utenti a Docker Quick Start in `README.md` quando preferiscono utilizzare i container; includi le varianti Bash e PowerShell a causa delle differenze nelle virgolette.
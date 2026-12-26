# AGENTS.md

## Projektübersicht

Co-op Translator ist ein Python-Befehlszeilentool und ein GitHub-Actions-Workflow, der Markdown-Dateien, Jupyter-Notebooks und Bildtext in mehrere Sprachen übersetzt. Die Ausgaben werden in sprachspezifischen Ordnern organisiert und die Übersetzungen mit dem Quellinhalt synchron gehalten. Das Projekt ist als Poetry-verwaltete Bibliothek mit CLI-Einstiegspunkten strukturiert.

### Architekturübersicht

- CLI-Einstiegspunkte (`translate`, `migrate-links`, `evaluate`) rufen eine einheitliche CLI auf, die Übersetzungs-, Linkmigrations- und Evaluierungsabläufe steuert.
- Der Konfigurationslader liest `.env` und erkennt den LLM-Anbieter automatisch (Azure OpenAI oder OpenAI) und bei Bedarf den konfigurierten Bildübersetzungsanbieter.
- Der Übersetzungskern verarbeitet Markdown und Notebooks; die Bildverarbeitungspipeline extrahiert Text aus Bildern, wenn `-img` verwendet wird.
- Die Ausgaben werden organisiert in `translations/<lang>/` für Text und `translated_images/` für Bilder, wobei die ursprüngliche Struktur erhalten bleibt.

### Wichtige Technologien und Frameworks

- Python 3.11–3.14, Poetry für die Paketverwaltung
- CLI: `click`
- LLM/KI-SDKs: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- Bildverarbeitung: Azure AI Vision, Document Intelligence Read oder Azure OpenAI
- HTTP und Daten: `httpx`, `pydantic`
- Bildverarbeitung: `pillow`, `opencv-python`, `matplotlib`
- Werkzeuge: `pytest`, `black`, `ruff`

## Einrichtungsbefehle

### Voraussetzungen

- Python 3.11–3.14
- Azure-Abonnement (optional, für Azure-KI-Dienste)
- Internetzugang für LLM/Vision-APIs (z. B. Azure OpenAI/OpenAI, Azure AI Vision)

### Option A: Poetry (empfohlen)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### Option B: pip/venv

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

## Verwendung durch Endnutzer

### Docker (veröffentlichtes Image)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

Hinweise:
- Der standardmäßige Einstiegspunkt ist `translate`. Überschreiben Sie ihn mit `--entrypoint migrate-links` für die Linkmigration.
- Stellen Sie sicher, dass das GHCR-Paket öffentlich sichtbar ist, damit es anonym abgerufen werden kann.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### Umgebungskonfiguration

Erstellen Sie eine `.env` Datei im Stammverzeichnis des Repositorys und geben Sie Zugangsdaten sowie Endpunkte an/für das gewählte Sprachmodell und (optional) den Vision-Dienst. Eine anbieterspezifische Einrichtung finden Sie unter `docs/azure-ai-setup.md`.

### Erforderliche Umgebungsvariablen

Mindestens ein LLM-Anbieter muss konfiguriert sein. Für die Bildübersetzung muss ein Vision-Anbieter konfiguriert werden.

- Azure OpenAI (Textübersetzung):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (Alternative für Textübersetzung):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (optional)
  - `OPENAI_CHAT_MODEL_ID` (erforderlich bei Verwendung des OpenAI-Anbieters)
  - `OPENAI_BASE_URL` (optional; standardmäßig `https://api.openai.com/v1`)

- Wählen Sie bei Verwendung von `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (Standard) verwendet GPT-6.1 Terra auf Azure OpenAI sowohl für die Erkennung als auch für die Übersetzung. Dafür sind Bildeingabe, JSON-Modus und ein geringer Aufwand für Schlussfolgerungen erforderlich. Lassen Sie in diesem Modus die separaten OCR-Zugangsdaten weg.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` wählt Document Intelligence Read aus (`2024-11-30`). Nur die explizite Verwendung von `azure_computer_vision` verwendet das veraltete Image Analysis.
  - `AZURE_AI_SERVICE_API_KEY` (bevorzugt) oder das ältere `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

Beispiel `.env` Codeausschnitt:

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

Hinweise:

- Das Tool erkennt den verfügbaren LLM-Anbieter automatisch; konfigurieren Sie entweder Azure OpenAI oder OpenAI.
- Für separate OCR sind sowohl `AZURE_AI_SERVICE_API_KEY` als auch `AZURE_AI_SERVICE_ENDPOINT`.
- erforderlich. Die CLI gibt eine verständliche Fehlermeldung aus, wenn erforderliche Variablen fehlen.

## Entwicklungsablauf

- Der Quellcode befindet sich unter `src/co_op_translator`; Tests unter `tests/`.
- Primäre CLIs (über Einstiegspunkte installiert):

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

Weitere Anwendungsdokumentation finden Sie unter `docs/`.

## Anweisungen zum Testen

Führen Sie Tests im Stammverzeichnis des Repositorys aus. Für einige Tests sind möglicherweise API-Zugangsdaten erforderlich; überspringen Sie diese Tests bei Bedarf.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

Optionale Abdeckung (erfordert `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## Richtlinien für den Codestil

- Formatierer: Black (konfiguriert in `pyproject.toml`, Zeilenlänge 88)
- Linter: Ruff (konfiguriert in `pyproject.toml`, Zeilenlänge 120)
- Typprüfungen: mypy (Konfiguration vorhanden; bei Installation aktivieren)

Befehle:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Organisieren Sie Python-Quelldateien unter `src/`, Tests unter `tests/`und bevorzugen Sie explizite Importe innerhalb des Paketnamensraums (`co_op_translator.*`).

## Build und Bereitstellung

Build-Artefakte werden veröffentlicht unter `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

Automatisierung mit GitHub Actions wird unterstützt; siehe:

- `docs/github-actions.md`

### Container-Image (GHCR)

- Offizielles Image: `ghcr.io/azure/co-op-translator:<tag>`
- Tags: `latest` (auf main), semantische Tags wie `vX.Y.Z`und ein `sha` Tag
- Multi-Architektur: `linux/amd64, linux/arm64` wird über Buildx unterstützt
- Dockerfile-Muster: Abhängigkeitspakete im Builder erstellen (mit `build-essential` und `python3-dev`) und zur Installation im Runtime-Image aus dem lokalen Wheelhouse verwenden (`pip install --no-index --find-links=/wheels`)
- Workflow: `.github/workflows/docker-publish.yml` erstellt Builds und überträgt sie an GHCR

## Sicherheitsaspekte

- Bewahren Sie API-Schlüssel und Endpunkte in `.env` oder in Ihrem CI-Geheimnisspeicher auf; committen Sie niemals Geheimnisse.
- Verwenden Sie für die Bildübersetzung Zugangsdaten für den ausgewählten Vision-Anbieter.
- Überprüfen Sie die Kontingente des Anbieters/und Ratenbegrenzungen bei der Ausführung großer Übersetzungsstapel.

## Richtlinien für Pull Requests

### Vor dem Einreichen

1. **Testen Sie Ihre Änderungen:**
   - Führen Sie betroffene Notebooks vollständig aus
   - Überprüfen Sie, dass alle Zellen fehlerfrei ausgeführt werden
   - Prüfen Sie, ob die Ausgaben angemessen sind

2. **Dokumentationsaktualisierungen:**
   - Aktualisieren Sie `README.md` beim Hinzufügen neuer Konzepte
   - Fügen Sie bei komplexem Code Kommentare in Notebooks hinzu
   - Stellen Sie sicher, dass Markdown-Zellen den Zweck erläutern

3. **Dateiänderungen:**
   - Vermeiden Sie es, `.env` Dateien zu committen (verwenden Sie `.env.example`)
   - Committen Sie nicht `venv/` oder `__pycache__/` Verzeichnisse
   - Behalten Sie Notebook-Ausgaben bei, wenn sie Konzepte veranschaulichen
   - Entfernen Sie temporäre Dateien und Sicherungskopien von Notebooks (`*-backup.ipynb`)

4. **Stil und Formatierung:**
   - Befolgen Sie die Richtlinien zu Stil und Formatierung
   - Führen Sie `poetry run black .` und `poetry run ruff check .` aus, um Probleme mit Stil und Formatierung zu überprüfen

5. **Ergänzen Sie/aktualisieren Sie Tests und die CLI-Hilfe:**
   - Fügen Sie Tests hinzu oder aktualisieren Sie sie, wenn sich das Verhalten ändert
   - Halten Sie die CLI-Hilfe mit den Änderungen konsistent


### Commit-Nachricht und Merge-Strategie

Standardmäßig verwenden wir Squash and Merge. Die endgültige Squash-Commit-Nachricht sollte folgendem Muster entsprechen:

```bash
<type>: <description> (#<PR number>)
```

Zulässige Typen:
- `Docs` — Dokumentationsaktualisierungen
- `Build` — Build-System, Abhängigkeiten, Konfiguration/CI
- `Core` — Kernfunktionalität und Features (z. B. `src/co_op_translator/core`)

Beispiele:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

Hinweise:
- PR-Titel erhalten häufig anhand von Labels automatisch ein Präfix; überprüfen Sie, ob das generierte Präfix korrekt ist.

### Format des PR-Titels

Verwenden Sie klare, prägnante Titel. Bevorzugen Sie dieselbe Struktur wie bei der endgültigen Squash-Commit-Nachricht:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## Fehlerbehebung und Problemlösung

- Häufige Probleme und Lösungen: `docs/troubleshooting.md`
- Unterstützte Sprachen und Hinweise (einschließlich Schriftarten/bekannte Probleme): `docs/supported-languages.md`
- Führen Sie bei Linkproblemen in Notebooks Folgendes erneut aus: `migrate-links -l "all" -y`

## Hinweise für Agents

- Bevorzugen Sie Poetry für reproduzierbare Umgebungen; andernfalls verwenden Sie `requirements.txt`.
- Wenn Sie CLIs in CI aufrufen, stellen Sie erforderliche Geheimnisse über Umgebungsvariablen oder `.env` Einspeisung bereit.
- Für Monorepo-Nutzer fungiert dieses Repository als eigenständiges Paket; eine Koordination mit Unterpaketen ist nicht erforderlich.

- Hinweise zur Multi-Architektur: Behalten Sie `linux/arm64` bei, wenn ARM-Nutzer (mit Apple Silicon/oder ARM-Server) eine Zielgruppe sind; andernfalls `linux/amd64` reicht aus Gründen der Einfachheit nur
- Verweisen Sie Nutzer auf Docker Quick Start in `README.md` wenn sie lieber Container verwenden; fügen Sie aufgrund von Unterschieden beim Quoting Varianten für Bash und PowerShell hinzu.
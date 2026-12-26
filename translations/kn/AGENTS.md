# AGENTS.md

## ಯೋಜನೆಯ ಅವಲೋಕನ

Co‑op Translator ಎಂಬುದು Markdown ಫೈಲ್‌ಗಳು, Jupyter ನೋಟ್‌ಬುಕ್‌ಗಳು ಮತ್ತು ಚಿತ್ರಗಳಲ್ಲಿನ ಪಠ್ಯವನ್ನು ಹಲವು ಭಾಷೆಗಳಿಗೆ ಅನುವಾದಿಸುವ Python ಕಮಾಂಡ್-ಲೈನ್ ಸಾಧನ ಮತ್ತು GitHub Actions ವರ್ಕ್‌ಫ್ಲೋ ಆಗಿದೆ. ಇದು ಔಟ್‌ಪುಟ್‌ಗಳನ್ನು ಭಾಷೆ-ನಿರ್ದಿಷ್ಟ ಫೋಲ್ಡರ್‌ಗಳಲ್ಲಿ ವ್ಯವಸ್ಥಿತಗೊಳಿಸುತ್ತದೆ ಮತ್ತು ಅನುವಾದಗಳನ್ನು ಮೂಲ ವಿಷಯದೊಂದಿಗೆ ಸಿಂಕ್ರೊನೈಸ್ ಆಗಿರಿಸುತ್ತದೆ. ಈ ಯೋಜನೆಯು Poetry ಮೂಲಕ ನಿರ್ವಹಿಸಲಾದ ಲೈಬ್ರರಿಯಾಗಿದ್ದು, CLI ಪ್ರವೇಶ ಬಿಂದುಗಳನ್ನು ಹೊಂದಿದೆ.

### ಆರ್ಕಿಟೆಕ್ಚರ್ ಅವಲೋಕನ

- CLI ಪ್ರವೇಶ ಬಿಂದುಗಳು (`translate`, `migrate-links`, `evaluate`) ಅನುವಾದ, ಲಿಂಕ್ ವಲಸೆ ಮತ್ತು ಮೌಲ್ಯಮಾಪನ ಪ್ರಕ್ರಿಯೆಗಳನ್ನು ನಿರ್ವಹಿಸುವ ಏಕೀಕೃತ CLI ಅನ್ನು ಕರೆಯಿರಿ.
- ಸಂರಚನಾ ಲೋಡರ್ ಓದುತ್ತದೆ `.env` ಮತ್ತು LLM ಪೂರೈಕೆದಾರರನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಪತ್ತೆಹಚ್ಚುತ್ತದೆ (Azure OpenAI ಅಥವಾ OpenAI) ಮತ್ತು, ವಿನಂತಿಸಿದರೆ, ಸಂರಚಿಸಲಾದ ಚಿತ್ರ ಅನುವಾದ ಪೂರೈಕೆದಾರರನ್ನು.
- ಅನುವಾದದ ಕೋರ್ Markdown ಮತ್ತು ನೋಟ್‌ಬುಕ್‌ಗಳನ್ನು ನಿರ್ವಹಿಸುತ್ತದೆ; ಯಾವಾಗ ಚಿತ್ರಗಳಿಂದ ಪಠ್ಯವನ್ನು ಹೊರತೆಗೆಯಲು ದೃಷ್ಟಿ ಪೈಪ್‌ಲೈನ್ ಬಳಸಲಾಗುತ್ತದೆ `-img` ಅನ್ನು ಬಳಸಲಾಗುತ್ತದೆ.
- ಔಟ್‌ಪುಟ್‌ಗಳನ್ನು ವ್ಯವಸ್ಥಿತಗೊಳಿಸಲಾಗುತ್ತದೆ `translations/<lang>/` ಪಠ್ಯಕ್ಕಾಗಿ ಮತ್ತು `translated_images/` ಚಿತ್ರಗಳಿಗಾಗಿ, ಮೂಲ ರಚನೆಯನ್ನು ಉಳಿಸಿಕೊಂಡು.

### ಪ್ರಮುಖ ತಂತ್ರಜ್ಞಾನಗಳು ಮತ್ತು ಫ್ರೇಮ್‌ವರ್ಕ್‌ಗಳು

- Python 3.11–3.14, ಪ್ಯಾಕೇಜಿಂಗ್‌ಗಾಗಿ Poetry
- CLI: `click`
- LLM/AI SDKಗಳು: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- ದೃಷ್ಟಿ: Azure AI Vision, Document Intelligence Read ಅಥವಾ Azure OpenAI
- HTTP ಮತ್ತು ಡೇಟಾ: `httpx`, `pydantic`
- ಚಿತ್ರ ನಿರ್ವಹಣೆ: `pillow`, `opencv-python`, `matplotlib`
- ಸಾಧನಗಳು: `pytest`, `black`, `ruff`

## ಸೆಟಪ್ ಆಜ್ಞೆಗಳು

### ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

- Python 3.11–3.14
- Azure ಚಂದಾದಾರಿಕೆ (ಐಚ್ಛಿಕ, Azure AI ಸೇವೆಗಳಿಗಾಗಿ)
- LLM ಗಾಗಿ ಇಂಟರ್ನೆಟ್ ಸಂಪರ್ಕ/Vision APIಗಳು (ಉದಾ., Azure OpenAI/OpenAI, Azure AI Vision)

### ಆಯ್ಕೆ A: Poetry (ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### ಆಯ್ಕೆ B: pip/venv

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

## ಅಂತಿಮ ಬಳಕೆದಾರರ ಬಳಕೆ

### Docker (ಪ್ರಕಟಿತ ಇಮೇಜ್)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

ಟಿಪ್ಪಣಿಗಳು:
- ಪೂರ್ವನಿಯೋಜಿತ ಪ್ರವೇಶ ಬಿಂದುವು `translate`. ಇದನ್ನು ಬದಲಿಸಲು ಬಳಸಿ `--entrypoint migrate-links` ಲಿಂಕ್ ವಲಸೆಗಾಗಿ.
- ಅನಾಮಧೇಯ ಪುಲ್‌ಗಳಿಗೆ GHCR ಪ್ಯಾಕೇಜ್‌ನ ಗೋಚರತೆಯನ್ನು Public ಎಂದು ಹೊಂದಿಸಿರುವುದನ್ನು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### ಪರಿಸರ ಸಂರಚನೆ

ರಚಿಸಿ `.env` ರೆಪೊಸಿಟರಿಯ ಮೂಲದಲ್ಲಿ ಫೈಲ್ ಮತ್ತು ರುಜುವಾತುಗಳನ್ನು ಒದಗಿಸಿ/ನೀವು ಆಯ್ಕೆ ಮಾಡಿದ ಭಾಷಾ ಮಾದರಿಯ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳು ಮತ್ತು (ಐಚ್ಛಿಕವಾಗಿ) ದೃಷ್ಟಿ ಸೇವೆಗಾಗಿ. ಪೂರೈಕೆದಾರ-ನಿರ್ದಿಷ್ಟ ಸೆಟಪ್‌ಗಾಗಿ ನೋಡಿ `docs/azure-ai-setup.md`.

### ಅಗತ್ಯವಿರುವ ಪರಿಸರ ಚರಗಳು

ಕನಿಷ್ಠ ಒಂದು LLM ಪೂರೈಕೆದಾರವನ್ನು ಸಂರಚಿಸಿರಬೇಕು. ಚಿತ್ರ ಅನುವಾದಕ್ಕಾಗಿ ದೃಷ್ಟಿ ಪೂರೈಕೆದಾರರನ್ನು ಸಂರಚಿಸಿ.

- Azure OpenAI (ಪಠ್ಯ ಅನುವಾದ):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (ಪಠ್ಯ ಅನುವಾದಕ್ಕೆ ಪರ್ಯಾಯ):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (ಐಚ್ಛಿಕ)
  - `OPENAI_CHAT_MODEL_ID` (OpenAI ಪೂರೈಕೆದಾರವನ್ನು ಬಳಸುವಾಗ ಅಗತ್ಯವಿದೆ)
  - `OPENAI_BASE_URL` (ಐಚ್ಛಿಕ; ಪೂರ್ವನಿಯೋಜಿತವಾಗಿ ಹೊಂದಿಸಲಾಗುತ್ತದೆ `https://api.openai.com/v1`)

- ಬಳಸುವಾಗ ಚಿತ್ರ ಅನುವಾದ ಪೂರೈಕೆದಾರರನ್ನು ಆಯ್ಕೆಮಾಡಿ `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (ಪೂರ್ವನಿಯೋಜಿತ) ಗುರುತಿಸುವಿಕೆ ಮತ್ತು ಅನುವಾದ ಎರಡಕ್ಕೂ Azure OpenAI ನಲ್ಲಿ GPT-6.1 Terra ಅನ್ನು ಬಳಸುತ್ತದೆ. ಇದಕ್ಕೆ ಚಿತ್ರ ಇನ್‌ಪುಟ್, JSON ಮೋಡ್ ಮತ್ತು ಕಡಿಮೆ ತಾರ್ಕಿಕ ಪ್ರಯತ್ನದ ಮಟ್ಟ ಅಗತ್ಯವಿದೆ. ಈ ಮೋಡ್‌ನಲ್ಲಿ ಪ್ರತ್ಯೇಕ OCR ರುಜುವಾತುಗಳನ್ನು ನೀಡಬೇಡಿ.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` Document Intelligence Read ಅನ್ನು ಆಯ್ಕೆಮಾಡುತ್ತದೆ (`2024-11-30`). ಸ್ಪಷ್ಟವಾಗಿ ಮಾತ್ರ `azure_computer_vision` ಹಳೆಯದಾಗಿರುವ Image Analysis ಅನ್ನು ಬಳಸುತ್ತದೆ.
  - `AZURE_AI_SERVICE_API_KEY` (ಆದ್ಯತೆಯ ಆಯ್ಕೆ) ಅಥವಾ ಹಳೆಯದಾದ `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

ಉದಾಹರಣೆ `.env` ಸ್ನಿಪೆಟ್:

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

ಟಿಪ್ಪಣಿಗಳು:

- ಸಾಧನವು ಲಭ್ಯವಿರುವ LLM ಪೂರೈಕೆದಾರರನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಪತ್ತೆಹಚ್ಚುತ್ತದೆ; Azure OpenAI ಅಥವಾ OpenAI ಅನ್ನು ಸಂರಚಿಸಿ.
- ಪ್ರತ್ಯೇಕ OCR ಗೆ ಎರಡೂ ಅಗತ್ಯವಿದೆ `AZURE_AI_SERVICE_API_KEY` ಮತ್ತು `AZURE_AI_SERVICE_ENDPOINT`.
- ಅಗತ್ಯವಿರುವ ಚರಗಳು ಇಲ್ಲದಿದ್ದರೆ CLI ಸ್ಪಷ್ಟ ದೋಷವನ್ನು ತೋರಿಸುತ್ತದೆ.

## ಅಭಿವೃದ್ಧಿ ವರ್ಕ್‌ಫ್ಲೋ

- ಮೂಲ ಕೋಡ್ ಇರುವ ಸ್ಥಳ `src/co_op_translator`; ಪರೀಕ್ಷೆಗಳು ಇಲ್ಲಿ `tests/`.
- ಪ್ರಮುಖ CLIಗಳು (ಪ್ರವೇಶ ಬಿಂದುಗಳ ಮೂಲಕ ಸ್ಥಾಪಿಸಲಾಗುತ್ತದೆ):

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

ಹೆಚ್ಚುವರಿ ಬಳಕೆಯ ದಾಖಲೆಗಳಿಗಾಗಿ ನೋಡಿ `docs/`.

## ಪರೀಕ್ಷಾ ಸೂಚನೆಗಳು

ರೆಪೊಸಿಟರಿಯ ಮೂಲದಿಂದ ಪರೀಕ್ಷೆಗಳನ್ನು ಚಲಾಯಿಸಿ. ಕೆಲವು ಪರೀಕ್ಷೆಗಳಿಗೆ API ರುಜುವಾತುಗಳು ಬೇಕಾಗಬಹುದು; ಅಗತ್ಯವಿದ್ದರೆ ಅವುಗಳನ್ನು ಬಿಟ್ಟುಬಿಡಿ.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

ಐಚ್ಛಿಕ ಕವರೇಜ್ (ಗೆ ಅಗತ್ಯವಿದೆ `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## ಕೋಡ್ ಶೈಲಿ ಮಾರ್ಗಸೂಚಿಗಳು

- ಫಾರ್ಮ್ಯಾಟರ್: Black (ಇಲ್ಲಿ ಸಂರಚಿಸಲಾಗಿದೆ `pyproject.toml`, ಸಾಲಿನ ಉದ್ದ 88)
- ಲಿಂಟರ್: Ruff (ಇಲ್ಲಿ ಸಂರಚಿಸಲಾಗಿದೆ `pyproject.toml`, ಸಾಲಿನ ಉದ್ದ 120)
- ಟೈಪ್ ಪರಿಶೀಲನೆಗಳು: mypy (ಸಂರಚನೆ ಇದೆ; ಸ್ಥಾಪಿಸಿದ್ದರೆ ಸಕ್ರಿಯಗೊಳಿಸಿ)

ಆಜ್ಞೆಗಳು:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Python ಮೂಲ ಫೈಲ್‌ಗಳನ್ನು ಇಲ್ಲಿ ವ್ಯವಸ್ಥಿತಗೊಳಿಸಿ `src/`, ಪರೀಕ್ಷೆಗಳನ್ನು ಇಲ್ಲಿ ಇರಿಸಿ `tests/`, ಮತ್ತು ಪ್ಯಾಕೇಜ್ ನೇಮ್‌ಸ್ಪೇಸ್‌ನೊಳಗೆ ಸ್ಪಷ್ಟ ಆಮದುಗಳಿಗೆ ಆದ್ಯತೆ ನೀಡಿ (`co_op_translator.*`).

## ಬಿಲ್ಡ್ ಮತ್ತು ನಿಯೋಜನೆ

ಬಿಲ್ಡ್ ಕಲಾಕೃತಿಗಳನ್ನು ಇಲ್ಲಿ ಪ್ರಕಟಿಸಲಾಗುತ್ತದೆ `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

GitHub Actions ಮೂಲಕ ಸ್ವಯಂಚಾಲಿತಗೊಳಿಸುವಿಕೆ ಬೆಂಬಲಿತವಾಗಿದೆ; ನೋಡಿ:

- `docs/github-actions.md`

### ಕಂಟೇನರ್ ಇಮೇಜ್ (GHCR)

- ಅಧಿಕೃತ ಇಮೇಜ್: `ghcr.io/azure/co-op-translator:<tag>`
- ಟ್ಯಾಗ್‌ಗಳು: `latest` (main ನಲ್ಲಿ)ಇಂತಹ ಸೆಮ್ಯಾಂಟಿಕ್ ಟ್ಯಾಗ್‌ಗಳು `vX.Y.Z`ಮತ್ತು ಒಂದು `sha` ಟ್ಯಾಗ್
- ಬಹು-ಆರ್ಕ್: `linux/amd64, linux/arm64` Buildx ಮೂಲಕ ಬೆಂಬಲಿತವಾಗಿದೆ
- Dockerfile ಮಾದರಿ: ಬಿಲ್ಡರ್‌ನಲ್ಲಿ ಅವಲಂಬನೆಗಳ ವೀಲ್‌ಗಳನ್ನು ನಿರ್ಮಿಸಿ (ಇದನ್ನು ಬಳಸಿ `build-essential` ಮತ್ತು `python3-dev`) ರನ್‌ಟೈಮ್‌ನಲ್ಲಿ ಸ್ಥಳೀಯ wheelhouse ನಿಂದ ಸ್ಥಾಪಿಸಿ (`pip install --no-index --find-links=/wheels`)
- ವರ್ಕ್‌ಫ್ಲೋ: `.github/workflows/docker-publish.yml` GHCR ಗೆ ಬಿಲ್ಡ್ ಮಾಡಿ ಪುಶ್ ಮಾಡುತ್ತದೆ

## ಭದ್ರತಾ ಪರಿಗಣನೆಗಳು

- API ಕೀಗಳು ಮತ್ತು ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳನ್ನು ಇಲ್ಲಿ ಇರಿಸಿ `.env` ಅಥವಾ ನಿಮ್ಮ CI ರಹಸ್ಯಗಳ ಸಂಗ್ರಹದಲ್ಲಿ ಇರಿಸಿ; ರಹಸ್ಯಗಳನ್ನು ಎಂದಿಗೂ ಕಮಿಟ್ ಮಾಡಬೇಡಿ.
- ಚಿತ್ರ ಅನುವಾದಕ್ಕಾಗಿ, ಆಯ್ಕೆಮಾಡಿದ ದೃಷ್ಟಿ ಪೂರೈಕೆದಾರರ ರುಜುವಾತುಗಳನ್ನು ಬಳಸಿ.
- ಪೂರೈಕೆದಾರರ ಕೋಟಾಗಳನ್ನು ಪರಿಶೀಲಿಸಿ/ದೊಡ್ಡ ಅನುವಾದ ಬ್ಯಾಚ್‌ಗಳನ್ನು ಚಲಾಯಿಸುವಾಗ ದರ ಮಿತಿಗಳನ್ನು ಪರಿಶೀಲಿಸಿ.

## ಪುಲ್ ರಿಕ್ವೆಸ್ಟ್ ಮಾರ್ಗಸೂಚಿಗಳು

### ಸಲ್ಲಿಸುವ ಮೊದಲು

1. **ನಿಮ್ಮ ಬದಲಾವಣೆಗಳನ್ನು ಪರೀಕ್ಷಿಸಿ:**
   - ಪರಿಣಾಮಿತ ನೋಟ್‌ಬುಕ್‌ಗಳನ್ನು ಸಂಪೂರ್ಣವಾಗಿ ಚಲಾಯಿಸಿ
   - ಎಲ್ಲಾ ಸೆಲ್‌ಗಳು ದೋಷಗಳಿಲ್ಲದೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತವೆಯೇ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ
   - ಔಟ್‌ಪುಟ್‌ಗಳು ಸೂಕ್ತವಾಗಿವೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ

2. **ದಾಖಲೆಗಳ ನವೀಕರಣಗಳು:**
   - ನವೀಕರಿಸಿ `README.md` ಹೊಸ ಪರಿಕಲ್ಪನೆಗಳನ್ನು ಸೇರಿಸಿದರೆ
   - ಸಂಕೀರ್ಣ ಕೋಡ್‌ಗಾಗಿ ನೋಟ್‌ಬುಕ್‌ಗಳಲ್ಲಿ ಕಾಮೆಂಟ್‌ಗಳನ್ನು ಸೇರಿಸಿ
   - Markdown ಸೆಲ್‌ಗಳು ಉದ್ದೇಶವನ್ನು ವಿವರಿಸುವುದನ್ನು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ

3. **ಫೈಲ್ ಬದಲಾವಣೆಗಳು:**
   - ಕಮಿಟ್ ಮಾಡುವುದನ್ನು ತಪ್ಪಿಸಿ `.env` ಫೈಲ್‌ಗಳನ್ನು (ಬಳಸಿ `.env.example`)
   - ಕಮಿಟ್ ಮಾಡಬೇಡಿ `venv/` ಅಥವಾ `__pycache__/` ಡೈರೆಕ್ಟರಿಗಳನ್ನು
   - ಪರಿಕಲ್ಪನೆಗಳನ್ನು ವಿವರಿಸುವಾಗ ನೋಟ್‌ಬುಕ್ ಔಟ್‌ಪುಟ್‌ಗಳನ್ನು ಉಳಿಸಿಕೊಳ್ಳಿ
   - ತಾತ್ಕಾಲಿಕ ಫೈಲ್‌ಗಳು ಮತ್ತು ಬ್ಯಾಕಪ್ ನೋಟ್‌ಬುಕ್‌ಗಳನ್ನು ತೆಗೆದುಹಾಕಿ (`*-backup.ipynb`)

4. **ಶೈಲಿ ಮತ್ತು ಫಾರ್ಮ್ಯಾಟಿಂಗ್:**
   - ಶೈಲಿ ಮತ್ತು ಫಾರ್ಮ್ಯಾಟಿಂಗ್ ಮಾರ್ಗಸೂಚಿಗಳನ್ನು ಅನುಸರಿಸಿ
   - ಚಲಾಯಿಸಿ `poetry run black .` ಮತ್ತು `poetry run ruff check .` ಶೈಲಿ ಹಾಗೂ ಫಾರ್ಮ್ಯಾಟಿಂಗ್ ಸಮಸ್ಯೆಗಳಿವೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಲು

5. **ಸೇರಿಸಿ/ಪರೀಕ್ಷೆಗಳು ಮತ್ತು CLI ಸಹಾಯವನ್ನು ನವೀಕರಿಸಿ:**
   - ವರ್ತನೆಯನ್ನು ಬದಲಾಯಿಸುವಾಗ ಪರೀಕ್ಷೆಗಳನ್ನು ಸೇರಿಸಿ ಅಥವಾ ನವೀಕರಿಸಿ
   - ಬದಲಾವಣೆಗಳಿಗೆ ಅನುಗುಣವಾಗಿ CLI ಸಹಾಯವನ್ನು ಇರಿಸಿ


### ಕಮಿಟ್ ಸಂದೇಶ ಮತ್ತು ವಿಲೀನ ತಂತ್ರ

ನಾವು ಪೂರ್ವನಿಯೋಜಿತವಾಗಿ Squash and Merge ಬಳಸುತ್ತೇವೆ. ಅಂತಿಮ squash ಕಮಿಟ್ ಸಂದೇಶವು ಈ ಮಾದರಿಯನ್ನು ಅನುಸರಿಸಬೇಕು:

```bash
<type>: <description> (#<PR number>)
```

ಅನುಮತಿಸಲಾದ ಪ್ರಕಾರಗಳು:
- `Docs` — ದಾಖಲೆಗಳ ನವೀಕರಣಗಳು
- `Build` — ಬಿಲ್ಡ್ ವ್ಯವಸ್ಥೆ, ಅವಲಂಬನೆಗಳು, ಸಂರಚನೆ/CI
- `Core` — ಕೋರ್ ಕಾರ್ಯಕ್ಷಮತೆ ಮತ್ತು ವೈಶಿಷ್ಟ್ಯಗಳು (ಉದಾ., `src/co_op_translator/core`)

ಉದಾಹರಣೆಗಳು:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

ಟಿಪ್ಪಣಿಗಳು:
- ಲೇಬಲ್‌ಗಳ ಆಧಾರದ ಮೇಲೆ PR ಶೀರ್ಷಿಕೆಗಳಿಗೆ ಆಗಾಗ್ಗೆ ಸ್ವಯಂಚಾಲಿತ ಪೂರ್ವಪ್ರತ್ಯಯ ಸೇರಿಸಲಾಗುತ್ತದೆ; ರಚಿಸಲಾದ ಪೂರ್ವಪ್ರತ್ಯಯ ಸರಿಯಾಗಿದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ.

### PR ಶೀರ್ಷಿಕೆಯ ಸ್ವರೂಪ

ಸ್ಪಷ್ಟ, ಸಂಕ್ಷಿಪ್ತ ಶೀರ್ಷಿಕೆಗಳನ್ನು ಬಳಸಿ. ಅಂತಿಮ squash ಕಮಿಟ್‌ನ ಅದೇ ರಚನೆಗೆ ಆದ್ಯತೆ ನೀಡಿ:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## ಡಿಬಗ್ ಮಾಡುವುದು ಮತ್ತು ದೋಷನಿವಾರಣೆ

- ಸಾಮಾನ್ಯ ಸಮಸ್ಯೆಗಳು ಮತ್ತು ಪರಿಹಾರಗಳು: `docs/troubleshooting.md`
- ಬೆಂಬಲಿತ ಭಾಷೆಗಳು ಮತ್ತು ಟಿಪ್ಪಣಿಗಳು (ಫಾಂಟ್‌ಗಳನ್ನು ಒಳಗೊಂಡಂತೆ/ತಿಳಿದಿರುವ ಸಮಸ್ಯೆಗಳು): `docs/supported-languages.md`
- ನೋಟ್‌ಬುಕ್‌ಗಳಲ್ಲಿನ ಲಿಂಕ್ ಸಮಸ್ಯೆಗಳಿಗಾಗಿ, ಮರುಚಲಾಯಿಸಿ: `migrate-links -l "all" -y`

## ಏಜೆಂಟ್‌ಗಳಿಗಾಗಿ ಟಿಪ್ಪಣಿಗಳು

- ಪುನರುತ್ಪಾದಿಸಬಹುದಾದ ಪರಿಸರಗಳಿಗಾಗಿ Poetry ಗೆ ಆದ್ಯತೆ ನೀಡಿ; ಇಲ್ಲದಿದ್ದರೆ ಬಳಸಿ `requirements.txt`.
- CI ಯಲ್ಲಿ CLIಗಳನ್ನು ಕರೆಯುವಾಗ, ಅಗತ್ಯವಿರುವ ರಹಸ್ಯಗಳನ್ನು ಪರಿಸರ ಚರಗಳು ಅಥವಾ `.env` ಇಂಜೆಕ್ಷನ್ ಮೂಲಕ ಒದಗಿಸಿ.
- ಮೊನೊರೆಪೊ ಬಳಕೆದಾರರಿಗೆ, ಈ ರೆಪೊ ಸ್ವತಂತ್ರ ಪ್ಯಾಕೇಜ್ ಆಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ; ಉಪ-ಪ್ಯಾಕೇಜ್‌ಗಳ ನಡುವೆ ಸಮನ್ವಯ ಅಗತ್ಯವಿಲ್ಲ.

- ಬಹು-ಆರ್ಕ್ ಮಾರ್ಗದರ್ಶನ: ಇದನ್ನು ಇರಿಸಿ `linux/arm64` ARM ಬಳಕೆದಾರರು (Apple Silicon/ARM ಸರ್ವರ್‌ಗಳು) ಗುರಿಯಾಗಿರುವಾಗ; ಇಲ್ಲದಿದ್ದರೆ `linux/amd64` ಸರಳತೆಗಾಗಿ ಮಾತ್ರ ಸಾಕಾಗುತ್ತದೆ.
- ಬಳಕೆದಾರರು ಕಂಟೇನರ್ ಬಳಸಲು ಬಯಸಿದಾಗ, ಅವರನ್ನು Docker Quick Start ಗೆ ನಿರ್ದೇಶಿಸಿ `README.md` ಕಂಟೇನರ್ ಬಳಕೆಗೆ ಆದ್ಯತೆ ನೀಡುವವರಿಗೆ; ಉಲ್ಲೇಖ ಚಿಹ್ನೆಗಳ ವ್ಯತ್ಯಾಸಗಳಿಂದಾಗಿ Bash ಮತ್ತು PowerShell ರೂಪಾಂತರಗಳನ್ನೂ ಸೇರಿಸಿ.
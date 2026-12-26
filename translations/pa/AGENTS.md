# AGENTS.md

## ਪ੍ਰੋਜੈਕਟ ਬਾਰੇ ਸੰਖੇਪ ਜਾਣਕਾਰੀ

Co‑op Translator ਇੱਕ Python ਕਮਾਂਡ-ਲਾਈਨ ਟੂਲ ਅਤੇ GitHub Actions ਵਰਕਫਲੋ ਹੈ, ਜੋ Markdown ਫ਼ਾਈਲਾਂ, Jupyter ਨੋਟਬੁੱਕਾਂ ਅਤੇ ਚਿੱਤਰਾਂ ਦੇ ਪਾਠ ਦਾ ਕਈ ਭਾਸ਼ਾਵਾਂ ਵਿੱਚ ਅਨੁਵਾਦ ਕਰਦਾ ਹੈ। ਇਹ ਆਉਟਪੁੱਟਾਂ ਨੂੰ ਭਾਸ਼ਾ-ਵਿਸ਼ੇਸ਼ ਫੋਲਡਰਾਂ ਵਿੱਚ ਵਿਵਸਥਿਤ ਕਰਦਾ ਹੈ ਅਤੇ ਅਨੁਵਾਦਾਂ ਨੂੰ ਸਰੋਤ ਸਮੱਗਰੀ ਨਾਲ ਸਮਕਾਲੀ ਰੱਖਦਾ ਹੈ। ਇਹ ਪ੍ਰੋਜੈਕਟ Poetry-ਪ੍ਰਬੰਧਿਤ ਲਾਇਬ੍ਰੇਰੀ ਵਜੋਂ ਬਣਾਇਆ ਗਿਆ ਹੈ, ਜਿਸ ਵਿੱਚ CLI ਐਂਟਰੀ ਪੁਆਇੰਟ ਹਨ।

### ਆਰਕੀਟੈਕਚਰ ਦੀ ਝਲਕ

- CLI ਐਂਟਰੀ ਪੁਆਇੰਟ (`translate`, `migrate-links`, `evaluate`) ਅਨੁਵਾਦ, ਲਿੰਕ ਮਾਈਗ੍ਰੇਸ਼ਨ ਅਤੇ ਮੁਲਾਂਕਣ ਪ੍ਰਕਿਰਿਆਵਾਂ ਨੂੰ ਚਲਾਉਣ ਵਾਲਾ ਇਕਜੁੱਟ CLI ਵਰਤਦੇ ਹਨ।
- ਕੌਂਫਿਗਰੇਸ਼ਨ ਲੋਡਰ ਪੜ੍ਹਦਾ ਹੈ `.env` ਅਤੇ LLM ਪ੍ਰਦਾਤਾ ਦੀ ਆਪਣੇ ਆਪ ਪਛਾਣ ਕਰਦਾ ਹੈ (Azure OpenAI ਜਾਂ OpenAI) ਅਤੇ, ਜੇ ਬੇਨਤੀ ਕੀਤੀ ਜਾਵੇ, ਤਾਂ ਕੌਂਫਿਗਰ ਕੀਤੇ ਚਿੱਤਰ ਅਨੁਵਾਦ ਪ੍ਰਦਾਤਾ ਦੀ ਵੀ।
- ਅਨੁਵਾਦ ਕੋਰ Markdown ਅਤੇ ਨੋਟਬੁੱਕਾਂ ਸੰਭਾਲਦਾ ਹੈ; ਵਿਜ਼ਨ ਪਾਈਪਲਾਈਨ ਚਿੱਤਰਾਂ ਤੋਂ ਪਾਠ ਕੱਢਦੀ ਹੈ, ਜਦੋਂ `-img` ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ।
- ਆਉਟਪੁੱਟਾਂ ਨੂੰ `translations/<lang>/` ਪਾਠ ਲਈ ਅਤੇ `translated_images/` ਚਿੱਤਰਾਂ ਲਈ ਵਿਵਸਥਿਤ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਮੂਲ ਬਣਤਰ ਬਰਕਰਾਰ ਰਹਿੰਦੀ ਹੈ।

### ਮੁੱਖ ਤਕਨਾਲੋਜੀਆਂ ਅਤੇ ਫਰੇਮਵਰਕ

- ਪੈਕੇਜਿੰਗ ਲਈ Python 3.11–3.14, Poetry
- CLI: `click`
- LLM/AI SDKs: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- ਵਿਜ਼ਨ: Azure AI Vision, Document Intelligence Read, ਜਾਂ Azure OpenAI
- HTTP ਅਤੇ ਡਾਟਾ: `httpx`, `pydantic`
- ਚਿੱਤਰ ਪ੍ਰੋਸੈਸਿੰਗ: `pillow`, `opencv-python`, `matplotlib`
- ਟੂਲਿੰਗ: `pytest`, `black`, `ruff`

## ਸੈੱਟਅੱਪ ਕਮਾਂਡਾਂ

### ਪੂਰਵ-ਲੋੜਾਂ

- Python 3.11–3.14
- Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ (Azure AI ਸੇਵਾਵਾਂ ਲਈ ਵਿਕਲਪਿਕ)
- LLM ਲਈ ਇੰਟਰਨੈੱਟ ਪਹੁੰਚ/ਵਿਜ਼ਨ API (ਜਿਵੇਂ, Azure OpenAI/OpenAI, Azure AI Vision)

### ਵਿਕਲਪ A: Poetry (ਸਿਫ਼ਾਰਸ਼ੀ)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### ਵਿਕਲਪ B: pip/venv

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

## ਅੰਤਿਮ-ਵਰਤੋਂਕਾਰ ਲਈ ਵਰਤੋਂ

### Docker (ਪ੍ਰਕਾਸ਼ਿਤ ਇਮੇਜ)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

ਨੋਟ:
- ਮੂਲ ਐਂਟਰੀਪੁਆਇੰਟ ਹੈ `translate`. ਇਸਨੂੰ ਬਦਲਣ ਲਈ ਵਰਤੋ `--entrypoint migrate-links` ਲਿੰਕ ਮਾਈਗ੍ਰੇਸ਼ਨ ਲਈ।
- ਯਕੀਨੀ ਬਣਾਓ ਕਿ GHCR ਪੈਕੇਜ ਦੀ ਦਿੱਖ Public ਹੋਵੇ, ਤਾਂ ਜੋ ਬਿਨਾਂ ਪ੍ਰਮਾਣੀਕਰਨ ਦੇ pull ਕੀਤਾ ਜਾ ਸਕੇ।

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### ਵਾਤਾਵਰਣ ਕੌਂਫਿਗਰੇਸ਼ਨ

ਇੱਕ `.env` ਫ਼ਾਈਲ ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਰੂਟ ਵਿੱਚ ਬਣਾਓ ਅਤੇ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਦਿਓ/ਆਪਣੇ ਚੁਣੇ ਹੋਏ ਭਾਸ਼ਾ ਮਾਡਲ ਲਈ ਐਂਡਪੁਆਇੰਟ ਅਤੇ (ਵਿਕਲਪਿਕ ਤੌਰ 'ਤੇ) ਵਿਜ਼ਨ ਸੇਵਾ। ਪ੍ਰਦਾਤਾ-ਵਿਸ਼ੇਸ਼ ਸੈੱਟਅੱਪ ਲਈ ਵੇਖੋ `docs/azure-ai-setup.md`.

### ਲੋੜੀਂਦੇ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ

ਘੱਟੋ-ਘੱਟ ਇੱਕ LLM ਪ੍ਰਦਾਤਾ ਕੌਂਫਿਗਰ ਕਰਨਾ ਲਾਜ਼ਮੀ ਹੈ। ਚਿੱਤਰ ਅਨੁਵਾਦ ਲਈ, ਇੱਕ ਵਿਜ਼ਨ ਪ੍ਰਦਾਤਾ ਕੌਂਫਿਗਰ ਕਰੋ।

- Azure OpenAI (ਪਾਠ ਅਨੁਵਾਦ):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (ਪਾਠ ਅਨੁਵਾਦ ਦਾ ਵਿਕਲਪ):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (ਵਿਕਲਪਿਕ)
  - `OPENAI_CHAT_MODEL_ID` (OpenAI ਪ੍ਰਦਾਤਾ ਵਰਤਣ ਵੇਲੇ ਲਾਜ਼ਮੀ)
  - `OPENAI_BASE_URL` (ਵਿਕਲਪਿਕ; ਮੂਲ ਰੂਪ ਵਿੱਚ ਇਹ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ `https://api.openai.com/v1`)

- ਵਰਤਦੇ ਸਮੇਂ ਚਿੱਤਰ ਅਨੁਵਾਦ ਪ੍ਰਦਾਤਾ ਚੁਣੋ `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (ਮੂਲ) Azure OpenAI 'ਤੇ GPT-6.1 Terra ਦੀ ਵਰਤੋਂ ਪਛਾਣ ਅਤੇ ਅਨੁਵਾਦ ਦੋਵਾਂ ਲਈ ਕਰਦਾ ਹੈ। ਇਸ ਲਈ ਚਿੱਤਰ ਇਨਪੁੱਟ, JSON ਮੋਡ ਅਤੇ ਘੱਟ ਰੀਜ਼ਨਿੰਗ ਪੱਧਰ ਲੋੜੀਂਦੇ ਹਨ। ਇਸ ਮੋਡ ਵਿੱਚ ਵੱਖਰੇ OCR ਪ੍ਰਮਾਣ-ਪੱਤਰ ਨਾ ਦਿਓ।
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` Document Intelligence Read ਚੁਣਦਾ ਹੈ (`2024-11-30`). ਸਿਰਫ਼ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਚੁਣਿਆ `azure_computer_vision` ਪੁਰਾਣੇ Image Analysis ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ।
  - `AZURE_AI_SERVICE_API_KEY` (ਤਰਜੀਹੀ) ਜਾਂ ਪੁਰਾਣਾ `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

ਉਦਾਹਰਨ `.env` ਸਨਿੱਪਟ:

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

ਨੋਟ:

- ਟੂਲ ਉਪਲਬਧ LLM ਪ੍ਰਦਾਤਾ ਦੀ ਆਪਣੇ ਆਪ ਪਛਾਣ ਕਰਦਾ ਹੈ; Azure OpenAI ਜਾਂ OpenAI ਵਿੱਚੋਂ ਕਿਸੇ ਇੱਕ ਨੂੰ ਕੌਂਫਿਗਰ ਕਰੋ।
- ਵੱਖਰੇ OCR ਲਈ ਦੋਵੇਂ ਲੋੜੀਂਦੇ ਹਨ `AZURE_AI_SERVICE_API_KEY` ਅਤੇ `AZURE_AI_SERVICE_ENDPOINT`.
- ਲੋੜੀਂਦੇ ਵੇਰੀਏਬਲ ਗੁੰਮ ਹੋਣ 'ਤੇ CLI ਸਪਸ਼ਟ ਗਲਤੀ ਦਿਖਾਏਗਾ।

## ਵਿਕਾਸ ਕਾਰਜ-ਪ੍ਰਵਾਹ

- ਸਰੋਤ ਕੋਡ ਇੱਥੇ ਹੈ `src/co_op_translator`; ਟੈਸਟ ਇੱਥੇ ਹਨ `tests/`.
- ਮੁੱਖ CLI (ਐਂਟਰੀ ਪੁਆਇੰਟਾਂ ਰਾਹੀਂ ਇੰਸਟਾਲ ਕੀਤੇ ਜਾਂਦੇ ਹਨ):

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

ਵਾਧੂ ਵਰਤੋਂ ਦਸਤਾਵੇਜ਼ ਇੱਥੇ ਵੇਖੋ `docs/`.

## ਟੈਸਟਿੰਗ ਹਦਾਇਤਾਂ

ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਰੂਟ ਤੋਂ ਟੈਸਟ ਚਲਾਓ। ਕੁਝ ਟੈਸਟਾਂ ਲਈ API ਪ੍ਰਮਾਣ-ਪੱਤਰ ਲੋੜੀਂਦੇ ਹੋ ਸਕਦੇ ਹਨ; ਲੋੜ ਪੈਣ 'ਤੇ ਉਹਨਾਂ ਨੂੰ ਛੱਡ ਦਿਓ।

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

ਵਿਕਲਪਿਕ ਕਵਰੇਜ (ਲੋੜੀਂਦਾ ਹੈ `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## ਕੋਡ ਸ਼ੈਲੀ ਸੰਬੰਧੀ ਦਿਸ਼ਾ-ਨਿਰਦੇਸ਼

- ਫਾਰਮੈਟਰ: Black (ਵਿੱਚ ਕੌਂਫਿਗਰ ਕੀਤਾ ਗਿਆ `pyproject.toml`, ਲਾਈਨ ਦੀ ਲੰਬਾਈ 88)
- ਲਿੰਟਰ: Ruff (ਵਿੱਚ ਕੌਂਫਿਗਰ ਕੀਤਾ ਗਿਆ `pyproject.toml`, ਲਾਈਨ ਦੀ ਲੰਬਾਈ 120)
- ਟਾਈਪ ਜਾਂਚ: mypy (ਕੌਂਫਿਗਰੇਸ਼ਨ ਮੌਜੂਦ ਹੈ; ਜੇ ਇੰਸਟਾਲ ਹੋਵੇ ਤਾਂ ਇਸਨੂੰ ਚਾਲੂ ਕਰੋ)

ਕਮਾਂਡਾਂ:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Python ਸਰੋਤਾਂ ਨੂੰ ਇੱਥੇ ਵਿਵਸਥਿਤ ਕਰੋ `src/`, ਟੈਸਟਾਂ ਨੂੰ ਇੱਥੇ `tests/`, ਅਤੇ ਪੈਕੇਜ ਨੇਮਸਪੇਸ ਅੰਦਰ ਸਪਸ਼ਟ ਇੰਪੋਰਟਾਂ ਨੂੰ ਤਰਜੀਹ ਦਿਓ (`co_op_translator.*`).

## ਬਿਲਡ ਅਤੇ ਡਿਪਲੌਇਮੈਂਟ

ਬਿਲਡ ਆਰਟੀਫੈਕਟ ਇੱਥੇ ਪ੍ਰਕਾਸ਼ਿਤ ਕੀਤੇ ਜਾਂਦੇ ਹਨ `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

GitHub Actions ਰਾਹੀਂ ਆਟੋਮੇਸ਼ਨ ਸਮਰਥਿਤ ਹੈ; ਵੇਖੋ:

- `docs/github-actions.md`

### ਕੰਟੇਨਰ ਇਮੇਜ (GHCR)

- ਅਧਿਕਾਰਤ ਇਮੇਜ: `ghcr.io/azure/co-op-translator:<tag>`
- ਟੈਗ: `latest` (main 'ਤੇ), ਅਰਥਪੂਰਨ ਟੈਗ ਜਿਵੇਂ `vX.Y.Z`, ਅਤੇ ਇੱਕ `sha` ਟੈਗ
- ਮਲਟੀ-ਆਰਕੀਟੈਕਚਰ: `linux/amd64, linux/arm64` Buildx ਰਾਹੀਂ ਸਮਰਥਿਤ
- Dockerfile ਦਾ ਤਰੀਕਾ: ਬਿਲਡਰ ਵਿੱਚ ਨਿਰਭਰਤਾ ਵਾਲੇ wheels ਬਣਾਓ (ਨਾਲ `build-essential` ਅਤੇ `python3-dev`) ਰਨਟਾਈਮ ਵਿੱਚ ਸਥਾਨਕ wheelhouse ਤੋਂ ਇੰਸਟਾਲ ਕਰੋ (`pip install --no-index --find-links=/wheels`)
- ਵਰਕਫਲੋ: `.github/workflows/docker-publish.yml` GHCR 'ਤੇ ਬਿਲਡ ਕਰਦਾ ਅਤੇ ਪੁਸ਼ ਕਰਦਾ ਹੈ

## ਸੁਰੱਖਿਆ ਸੰਬੰਧੀ ਵਿਚਾਰ

- API ਕੁੰਜੀਆਂ ਅਤੇ ਐਂਡਪੁਆਇੰਟ ਇੱਥੇ ਰੱਖੋ `.env` ਜਾਂ ਆਪਣੇ CI secrets ਸਟੋਰ ਵਿੱਚ; secrets ਕਦੇ ਵੀ commit ਨਾ ਕਰੋ।
- ਚਿੱਤਰ ਅਨੁਵਾਦ ਲਈ, ਚੁਣੇ ਹੋਏ ਵਿਜ਼ਨ ਪ੍ਰਦਾਤਾ ਦੇ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਵਰਤੋ।
- ਪ੍ਰਦਾਤਾ ਦੀਆਂ ਕੋਟਾਵਾਂ ਦੀ ਜਾਂਚ ਕਰੋ/ਵੱਡੇ ਅਨੁਵਾਦ ਬੈਚ ਚਲਾਉਂਦੇ ਸਮੇਂ ਦਰ ਸੀਮਾਵਾਂ ਦੀ ਵੀ ਜਾਂਚ ਕਰੋ।

## Pull Request ਲਈ ਦਿਸ਼ਾ-ਨਿਰਦੇਸ਼

### ਸਪੁਰਦ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ

1. **ਆਪਣੀਆਂ ਤਬਦੀਲੀਆਂ ਦੀ ਜਾਂਚ ਕਰੋ:**
   - ਪ੍ਰਭਾਵਿਤ ਨੋਟਬੁੱਕਾਂ ਨੂੰ ਪੂਰੀ ਤਰ੍ਹਾਂ ਚਲਾਓ
   - ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਸਾਰੇ ਸੈੱਲ ਬਿਨਾਂ ਗਲਤੀਆਂ ਦੇ ਚੱਲਦੇ ਹਨ
   - ਜਾਂਚੋ ਕਿ ਆਉਟਪੁੱਟ ਢੁਕਵੇਂ ਹਨ

2. **ਦਸਤਾਵੇਜ਼ਾਂ ਵਿੱਚ ਅੱਪਡੇਟ:**
   - ਅੱਪਡੇਟ ਕਰੋ `README.md` ਜੇ ਨਵੇਂ ਸੰਕਲਪ ਸ਼ਾਮਲ ਕਰ ਰਹੇ ਹੋ
   - ਜਟਿਲ ਕੋਡ ਲਈ ਨੋਟਬੁੱਕਾਂ ਵਿੱਚ ਟਿੱਪਣੀਆਂ ਸ਼ਾਮਲ ਕਰੋ
   - ਯਕੀਨੀ ਬਣਾਓ ਕਿ Markdown ਸੈੱਲ ਆਪਣਾ ਮਕਸਦ ਸਮਝਾਉਂਦੇ ਹਨ

3. **ਫ਼ਾਈਲਾਂ ਵਿੱਚ ਤਬਦੀਲੀਆਂ:**
   - commit ਕਰਨ ਤੋਂ ਬਚੋ `.env` ਫ਼ਾਈਲਾਂ (ਵਰਤੋ `.env.example`)
   - ਇਹ commit ਨਾ ਕਰੋ `venv/` ਜਾਂ `__pycache__/` ਡਾਇਰੈਕਟਰੀਆਂ
   - ਜਦੋਂ ਨੋਟਬੁੱਕ ਆਉਟਪੁੱਟ ਸੰਕਲਪ ਸਮਝਾਉਂਦੇ ਹੋਣ, ਤਾਂ ਉਹਨਾਂ ਨੂੰ ਬਰਕਰਾਰ ਰੱਖੋ
   - ਅਸਥਾਈ ਫ਼ਾਈਲਾਂ ਅਤੇ ਬੈਕਅੱਪ ਨੋਟਬੁੱਕਾਂ ਹਟਾਓ (`*-backup.ipynb`)

4. **ਸ਼ੈਲੀ ਅਤੇ ਫਾਰਮੈਟਿੰਗ:**
   - ਸ਼ੈਲੀ ਅਤੇ ਫਾਰਮੈਟਿੰਗ ਦੇ ਦਿਸ਼ਾ-ਨਿਰਦੇਸ਼ਾਂ ਦੀ ਪਾਲਣਾ ਕਰੋ
   - ਚਲਾਓ `poetry run black .` ਅਤੇ `poetry run ruff check .` ਸ਼ੈਲੀ ਅਤੇ ਫਾਰਮੈਟਿੰਗ ਸੰਬੰਧੀ ਸਮੱਸਿਆਵਾਂ ਦੀ ਜਾਂਚ ਕਰਨ ਲਈ

5. **ਸ਼ਾਮਲ ਕਰੋ/ਟੈਸਟਾਂ ਅਤੇ CLI ਮਦਦ ਨੂੰ ਅੱਪਡੇਟ ਕਰੋ:**
   - ਵਿਹਾਰ ਬਦਲਣ ਵੇਲੇ ਟੈਸਟ ਸ਼ਾਮਲ ਕਰੋ ਜਾਂ ਅੱਪਡੇਟ ਕਰੋ
   - CLI ਮਦਦ ਨੂੰ ਤਬਦੀਲੀਆਂ ਨਾਲ ਇਕਸਾਰ ਰੱਖੋ


### ਕਮਿਟ ਸੁਨੇਹਾ ਅਤੇ ਮਰਜ ਰਣਨੀਤੀ

ਅਸੀਂ ਮੂਲ ਰੂਪ ਵਿੱਚ Squash and Merge ਵਰਤਦੇ ਹਾਂ। ਅੰਤਿਮ squash ਕਮਿਟ ਸੁਨੇਹਾ ਇਸ ਫਾਰਮੈਟ ਅਨੁਸਾਰ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ:

```bash
<type>: <description> (#<PR number>)
```

ਮਨਜ਼ੂਰਸ਼ੁਦਾ ਕਿਸਮਾਂ:
- `Docs` — ਦਸਤਾਵੇਜ਼ਾਂ ਦੇ ਅੱਪਡੇਟ
- `Build` — ਬਿਲਡ ਸਿਸਟਮ, ਨਿਰਭਰਤਾਵਾਂ, ਕੌਂਫਿਗਰੇਸ਼ਨ/CI
- `Core` — ਮੁੱਖ ਕਾਰਜਸ਼ੀਲਤਾ ਅਤੇ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ (ਜਿਵੇਂ, `src/co_op_translator/core`)

ਉਦਾਹਰਨਾਂ:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

ਨੋਟ:
- PR ਸਿਰਲੇਖਾਂ ਵਿੱਚ ਅਕਸਰ ਲੇਬਲਾਂ ਦੇ ਆਧਾਰ 'ਤੇ ਆਪਣੇ ਆਪ ਅਗੇਤਰ ਜੋੜਿਆ ਜਾਂਦਾ ਹੈ; ਜਾਂਚੋ ਕਿ ਬਣਾਇਆ ਗਿਆ ਅਗੇਤਰ ਸਹੀ ਹੈ।

### PR ਸਿਰਲੇਖ ਦਾ ਫਾਰਮੈਟ

ਸਪਸ਼ਟ ਅਤੇ ਸੰਖੇਪ ਸਿਰਲੇਖ ਵਰਤੋ। ਅੰਤਿਮ squash ਕਮਿਟ ਵਾਲੀ ਬਣਤਰ ਨੂੰ ਤਰਜੀਹ ਦਿਓ:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## ਡੀਬੱਗਿੰਗ ਅਤੇ ਸਮੱਸਿਆ-ਨਿਪਟਾਰਾ

- ਆਮ ਸਮੱਸਿਆਵਾਂ ਅਤੇ ਹੱਲ: `docs/troubleshooting.md`
- ਸਮਰਥਿਤ ਭਾਸ਼ਾਵਾਂ ਅਤੇ ਨੋਟ (ਫੌਂਟਾਂ ਸਮੇਤ/ਜਾਣੀਆਂ ਸਮੱਸਿਆਵਾਂ): `docs/supported-languages.md`
- ਨੋਟਬੁੱਕਾਂ ਵਿੱਚ ਲਿੰਕ ਸੰਬੰਧੀ ਸਮੱਸਿਆਵਾਂ ਲਈ, ਮੁੜ ਚਲਾਓ: `migrate-links -l "all" -y`

## ਏਜੰਟਾਂ ਲਈ ਨੋਟ

- ਦੁਹਰਾਏ ਜਾ ਸਕਣ ਵਾਲੇ ਵਾਤਾਵਰਣਾਂ ਲਈ Poetry ਨੂੰ ਤਰਜੀਹ ਦਿਓ; ਨਹੀਂ ਤਾਂ ਵਰਤੋ `requirements.txt`.
- CI ਵਿੱਚ CLI ਚਲਾਉਂਦੇ ਸਮੇਂ, ਲੋੜੀਂਦੇ secrets ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲਾਂ ਰਾਹੀਂ ਦਿਓ ਜਾਂ `.env` ਇੰਜੈਕਸ਼ਨ ਵਰਤੋ।
- ਮੋਨੋ-ਰਿਪੋ ਖਪਤਕਾਰਾਂ ਲਈ, ਇਹ ਰਿਪੋ ਇੱਕ ਸੁਤੰਤਰ ਪੈਕੇਜ ਵਜੋਂ ਕੰਮ ਕਰਦਾ ਹੈ; ਉਪ-ਪੈਕੇਜਾਂ ਵਿਚਕਾਰ ਤਾਲਮੇਲ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ।

- ਮਲਟੀ-ਆਰਕੀਟੈਕਚਰ ਲਈ ਦਿਸ਼ਾ-ਨਿਰਦੇਸ਼: ਇਹ ਰੱਖੋ `linux/arm64` ਜਦੋਂ ARM ਵਰਤੋਂਕਾਰ (Apple Silicon/ARM ਸਰਵਰ) ਨਿਸ਼ਾਨਾ ਹੋਣ; ਨਹੀਂ ਤਾਂ `linux/amd64` ਸਾਦਗੀ ਲਈ ਹੀ ਕਾਫ਼ੀ ਹੈ।
- ਜਦੋਂ ਵਰਤੋਂਕਾਰ ਕੰਟੇਨਰ ਵਰਤਣਾ ਚਾਹੁੰਦੇ ਹੋਣ, ਤਾਂ ਉਹਨਾਂ ਨੂੰ Docker Quick Start ਵੱਲ ਭੇਜੋ `README.md` ; ਕੋਟ ਕਰਨ ਦੇ ਫ਼ਰਕਾਂ ਕਾਰਨ Bash ਅਤੇ PowerShell ਦੋਵਾਂ ਦੇ ਰੂਪ ਸ਼ਾਮਲ ਕਰੋ।
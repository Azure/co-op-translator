# AGENTS.md

## Nchịkọta Project

Co-op Translator na Python command-line tool ati GitHub Actions workflow wey dey translate Markdown files, Jupyter notebooks, ati text wey dey inside images go plenty languages. E dey arrange outputs for folders wey follow each language, and e dey keep translations in sync with source content. Dem build di project as library wey Poetry dey manage, and e get CLI entry points.

### Nchịkọta architecture

- CLI entry points (`translate`, `migrate-links`, `evaluate`) wey dey call one CLI wey dey dispatch go translation, link migration, ati evaluation flows.
- Configuration loader dey read `.env` ati dey automatically detect LLM provider (Azure OpenAI or OpenAI) ati, if dem request am, di image translation provider wey dem configure.
- Translation core dey handle Markdown ati notebooks; di vision pipeline dey extract text from images wen dem use `-img` .
- Dem dey arrange outputs for `translations/<lang>/` for text ati `translated_images/` for images, while dem dey preserve di original structure.

### Main technologies ati frameworks

- Python 3.11–3.14, Poetry for packaging
- CLI: `click`
- LLM/AI SDKs: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- Vision: Azure AI Vision, Document Intelligence Read, or Azure OpenAI
- HTTP ati data: `httpx`, `pydantic`
- Image processing: `pillow`, `opencv-python`, `matplotlib`
- Tools: `pytest`, `black`, `ruff`

## Commands for Setup

### Wetin you need first

- Python 3.11–3.14
- Azure subscription (optional, for Azure AI services)
- Internet access for LLM/Vision APIs (for example, Azure OpenAI/OpenAI, Azure AI Vision)

### Option A: Poetry (na di one we recommend)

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

## How End Users Go Use Am

### Docker (image wey dem publish)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

Notes:
- Default entrypoint na `translate`. Use `--entrypoint migrate-links` instead for link migration.
- Make sure say GHCR package visibility na Public so anybody fit pull am without login.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### Environment configuration

Make one `.env` file for di repository root, then put credentials/endpoints for di language model wey you choose and (if you want) vision service. To set up specific providers, see `docs/azure-ai-setup.md`.

### Environment Variables Wey Dem Need

You gats configure at least one LLM provider. For image translation, configure one vision provider.

- Azure OpenAI (text translation):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (another option for text translation):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (optional)
  - `OPENAI_CHAT_MODEL_ID` (dem need am wen you dey use OpenAI provider)
  - `OPENAI_BASE_URL` (optional; e dey use `https://api.openai.com/v1`)

- Choose one image translation provider wen you dey use `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (default) e dey use GPT-6.1 Terra for Azure OpenAI for both recognition ati translation. E need image input, JSON mode ati low reasoning effort. No include separate OCR credentials for dis mode.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` e dey choose Document Intelligence Read (`2024-11-30`). Na explicit `azure_computer_vision` e dey use Image Analysis wey dem don deprecate.
  - `AZURE_AI_SERVICE_API_KEY` (na di preferred option) or di old `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

Example `.env` snippet:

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

Notes:

- Di tool dey automatically detect di LLM provider wey dey available; configure either Azure OpenAI or OpenAI.
- Separate OCR need both `AZURE_AI_SERVICE_API_KEY` ati `AZURE_AI_SERVICE_ENDPOINT`.
- Di CLI go show clear error if any variable wey dem need no dey.

## Development Workflow

- Source code dey inside `src/co_op_translator`; tests dey inside `tests/`.
- Main CLIs (wey dem install through entry points):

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

See more usage docs for `docs/`.

## Testing Instructions

Run tests from di repository root. Some tests fit need API credentials; skip dem if e necessary.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

Optional coverage (need `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## Code Style Guidelines

- Formatter: Black (dem configure am inside `pyproject.toml`, line length na 88)
- Linter: Ruff (dem configure am inside `pyproject.toml`, line length na 120)
- Type checks: mypy (configuration dey; turn am on if e don install)

Commands:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Arrange Python source files inside `src/`, tests inside `tests/`, and prefer explicit imports inside di package namespace (`co_op_translator.*`).

## Build ati Deployment

Dem dey publish build artifacts to `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

GitHub Actions dey support automation; see:

- `docs/github-actions.md`

### Container Image (GHCR)

- Official image: `ghcr.io/azure/co-op-translator:<tag>`
- Tags: `latest` (for main), semantic tags like `vX.Y.Z`, and one `sha` tag
- Multi-arch: `linux/amd64, linux/arm64` Buildx dey support am
- Dockerfile pattern: build dependency wheels for builder (wey get `build-essential` ati `python3-dev`) then install from local wheelhouse for runtime (`pip install --no-index --find-links=/wheels`)
- Workflow: `.github/workflows/docker-publish.yml` dey build ati push go GHCR

## Security Considerations

- Keep API keys ati endpoints for `.env` or your CI secrets store; no ever commit secrets.
- For image translation, use credentials for di vision provider wey you select.
- Check provider quotas/rate limits wen you dey run plenty translation batches.

## Guidelines for Pull Request

### Before You Submit

1. **Test your changes:**
   - Run all di notebooks wey di changes affect
   - Check say all cells run without errors
   - Make sure say di outputs make sense

2. **Documentation updates:**
   - Update `README.md` if you add new concepts
   - Add comments for notebooks to explain complex code
   - Make sure say markdown cells explain wetin dem dey do

3. **File changes:**
   - No commit `.env` files (use `.env.example`)
   - No commit `venv/` or `__pycache__/` directories
   - Keep notebook outputs wen dem dey show concepts
   - Remove temporary files ati backup notebooks (`*-backup.ipynb`)

4. **Style ati formatting:**
   - Follow di style ati formatting guidelines
   - Run `poetry run black .` ati `poetry run ruff check .` to check for style ati formatting problems

5. **Add/update tests ati CLI help:**
   - Add or update tests wen you change how e dey behave
   - Make CLI help match di changes


### Commit message ati merge strategy

We dey use Squash and Merge as di default. Di final squash commit message gats follow dis format:

```bash
<type>: <description> (#<PR number>)
```

Types wey dem allow:
- `Docs` — documentation updates
- `Build` — build system, dependencies, configuration/CI
- `Core` — core functionality ati features (for example, `src/co_op_translator/core`)

Examples:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

Notes:
- Dem often dey add prefix to PR titles automatically based on labels; check say di generated prefix correct.

### PR Title Format

Use clear, short titles. Prefer di same structure as di final squash commit:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## Debugging ati Troubleshooting

- Common problems ati how to fix dem: `docs/troubleshooting.md`
- Languages wey dem support ati notes (including fonts/known issues): `docs/supported-languages.md`
- For link problems inside notebooks, run am again: `migrate-links -l "all" -y`

## Notes for Agents

- Prefer Poetry so environment go dey reproducible; if not, use `requirements.txt`.
- Wen you dey run CLIs for CI, provide secrets wey dem need through environment variables or `.env` injection.
- For people wey dey use monorepo, dis repo dey work as standalone package; no need coordinate sub-packages.

- Guidance for multi-arch: keep `linux/arm64` wen ARM users (Apple Silicon/ARM servers) na target; if not `linux/amd64` alone dey okay for simplicity.
- Direct users go Docker Quick Start for `README.md` wen dem prefer to use container; include Bash ati PowerShell versions because quoting dey different.
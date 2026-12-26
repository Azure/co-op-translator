# AGENTS.md

## പ്രോജക്റ്റിന്റെ അവലോകനം

Co‑op Translator എന്നത് Markdown ഫയലുകൾ, Jupyter നോട്ട്ബുക്കുകൾ, ചിത്രങ്ങളിലെ എഴുത്ത് എന്നിവ ഒന്നിലധികം ഭാഷകളിലേക്ക് വിവർത്തനം ചെയ്യുന്ന Python കമാൻഡ്-ലൈൻ ഉപകരണവും GitHub Actions വർക്ക്ഫ്ലോയുമാണ്. ഭാഷകൾക്കായി പ്രത്യേക ഫോൾഡറുകളിൽ ഔട്ട്പുട്ടുകൾ ക്രമീകരിക്കുകയും വിവർത്തനങ്ങളെ സോഴ്‌സ് ഉള്ളടക്കവുമായി സമന്വയിപ്പിച്ച് നിലനിർത്തുകയും ചെയ്യുന്നു. Poetry നിയന്ത്രിക്കുന്ന ലൈബ്രറിയായാണ് പ്രോജക്റ്റ് ക്രമീകരിച്ചിരിക്കുന്നത്; CLI എൻട്രി പോയിന്റുകളും ഇതിലുണ്ട്.

### ആർക്കിടെക്ചർ അവലോകനം

- CLI എൻട്രി പോയിന്റുകൾ (`translate`, `migrate-links`, `evaluate`) വിവർത്തനം, ലിങ്ക് മൈഗ്രേഷൻ, മൂല്യനിർണയം എന്നിവയ്ക്കായി ഏകീകൃത CLI പ്രവർത്തിപ്പിക്കുന്നു.
- ക്രമീകരണ ലോഡർ വായിക്കുന്നത് `.env` LLM ദാതാവിനെ സ്വയമേവ തിരിച്ചറിയുന്നു (Azure OpenAI അല്ലെങ്കിൽ OpenAI) അഭ്യർത്ഥിച്ചാൽ, ക്രമീകരിച്ച ചിത്ര വിവർത്തന ദാതാവിനെയും തിരിച്ചറിയുന്നു.
- വിവർത്തന കോർ Markdown-ഉം നോട്ട്ബുക്കുകളും കൈകാര്യം ചെയ്യുന്നു; `-img` ഉപയോഗിക്കുമ്പോൾ വിഷൻ പൈപ്പ്‌ലൈൻ ചിത്രങ്ങളിൽ നിന്ന് എഴുത്ത് എടുക്കുന്നു.
- ഔട്ട്പുട്ടുകൾ ക്രമീകരിക്കുന്നത് `translations/<lang>/` എഴുത്തിനായി `translated_images/` ചിത്രങ്ങൾക്കായി; യഥാർത്ഥ ഘടന അതേപടി നിലനിർത്തുന്നു.

### പ്രധാന സാങ്കേതികവിദ്യകളും ഫ്രെയിംവർക്കുകളും

- Python 3.11–3.14, പാക്കേജിംഗിനായി Poetry
- CLI: `click`
- LLM/AI SDK-കൾ: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- വിഷൻ: Azure AI Vision, Document Intelligence Read, അല്ലെങ്കിൽ Azure OpenAI
- HTTP-യും ഡാറ്റയും: `httpx`, `pydantic`
- ഇമേജിംഗ്: `pillow`, `opencv-python`, `matplotlib`
- ടൂളിംഗ്: `pytest`, `black`, `ruff`

## സജ്ജീകരണ കമാൻഡുകൾ

### മുൻവ്യവസ്ഥകൾ

- Python 3.11–3.14
- Azure സബ്‌സ്‌ക്രിപ്ഷൻ (Azure AI സേവനങ്ങൾക്കായി ഐച്ഛികം)
- LLM-നായി ഇന്റർനെറ്റ് ആക്‌സസ്/വിഷൻ API-കൾ (ഉദാ., Azure OpenAI/OpenAI, Azure AI Vision)

### ഓപ്ഷൻ A: Poetry (ശുപാർശ ചെയ്യുന്നത്)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### ഓപ്ഷൻ B: pip/venv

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

## അന്തിമ ഉപയോക്തൃ ഉപയോഗം

### Docker (പ്രസിദ്ധീകരിച്ച ഇമേജ്)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

കുറിപ്പുകൾ:
- സ്ഥിരസ്ഥിതി എൻട്രി പോയിന്റ് ഇതാണ് `translate`ഇതുപയോഗിച്ച് മാറ്റിസ്ഥാപിക്കുക `--entrypoint migrate-links` ലിങ്ക് മൈഗ്രേഷനായി.
- അജ്ഞാതമായി പാക്കേജുകൾ പുൾ ചെയ്യാൻ GHCR പാക്കേജിന്റെ ദൃശ്യപരത Public ആണെന്ന് ഉറപ്പാക്കുക.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### പരിസ്ഥിതി ക്രമീകരണം

ഒരു `.env` ഫയൽ റിപ്പോസിറ്ററിയുടെ റൂട്ട് ഫോൾഡറിൽ സൃഷ്ടിച്ച് ക്രെഡൻഷ്യലുകൾ നൽകുക/തിരഞ്ഞെടുത്ത ഭാഷാ മോഡലിനുള്ള എൻഡ്‌പോയിന്റുകളും (ഐച്ഛികമായി) വിഷൻ സേവനവും. ഓരോ ദാതാവിനുമുള്ള സജ്ജീകരണത്തിന് കാണുക `docs/azure-ai-setup.md`.

### ആവശ്യമായ പരിസ്ഥിതി വേരിയബിളുകൾ

കുറഞ്ഞത് ഒരു LLM ദാതാവെങ്കിലും ക്രമീകരിച്ചിരിക്കണം. ചിത്ര വിവർത്തനത്തിന് ഒരു വിഷൻ ദാതാവും ക്രമീകരിക്കുക.

- Azure OpenAI (എഴുത്ത് വിവർത്തനം):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (എഴുത്ത് വിവർത്തനത്തിനുള്ള മറ്റൊരു മാർഗം):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (ഐച്ഛികം)
  - `OPENAI_CHAT_MODEL_ID` (OpenAI ദാതാവ് ഉപയോഗിക്കുമ്പോൾ ആവശ്യമാണ്)
  - `OPENAI_BASE_URL` (ഐച്ഛികം; സ്ഥിരസ്ഥിതിയായി ഉപയോഗിക്കുന്നത് `https://api.openai.com/v1`)

- ഉപയോഗിക്കുമ്പോൾ ഒരു ചിത്ര വിവർത്തന ദാതാവിനെ തിരഞ്ഞെടുക്കുക `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (സ്ഥിരസ്ഥിതി) Azure OpenAI-യിലെ GPT-6.1 Terra തിരിച്ചറിയലിനും വിവർത്തനത്തിനും ഉപയോഗിക്കുന്നു. ഇതിന് ചിത്ര ഇൻപുട്ട്, JSON മോഡ്, കുറഞ്ഞ റീസണിംഗ് ശ്രമം എന്നിവ ആവശ്യമാണ്. ഈ മോഡിൽ പ്രത്യേകം OCR ക്രെഡൻഷ്യലുകൾ ഒഴിവാക്കുക.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` Document Intelligence Read തിരഞ്ഞെടുക്കുന്നു (`2024-11-30`). വ്യക്തമായി മാത്രം `azure_computer_vision` കാലഹരണപ്പെട്ട Image Analysis ഉപയോഗിക്കുന്നു.
  - `AZURE_AI_SERVICE_API_KEY` (ശുപാർശ ചെയ്യുന്നത്) അല്ലെങ്കിൽ പഴയ പതിപ്പ് `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

ഉദാഹരണം `.env` സ്നിപ്പെറ്റ്:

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

കുറിപ്പുകൾ:

- ലഭ്യമായ LLM ദാതാവിനെ ഉപകരണം സ്വയമേവ തിരിച്ചറിയുന്നു; Azure OpenAI അല്ലെങ്കിൽ OpenAI ക്രമീകരിക്കുക.
- പ്രത്യേക OCR-ന് രണ്ടും ആവശ്യമാണ് `AZURE_AI_SERVICE_API_KEY` ഉം `AZURE_AI_SERVICE_ENDPOINT`.
- ആവശ്യമായ വേരിയബിളുകൾ ഇല്ലെങ്കിൽ CLI വ്യക്തമായ പിശക് നൽകും.

## വികസന വർക്ക്ഫ്ലോ

- സോഴ്‌സ് കോഡ് ഇവിടെ സൂക്ഷിച്ചിരിക്കുന്നു `src/co_op_translator`; ടെസ്റ്റുകൾ ഇവിടെ `tests/`.
- പ്രധാന CLI-കൾ (എൻട്രി പോയിന്റുകൾ വഴി ഇൻസ്റ്റാൾ ചെയ്തത്):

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

കൂടുതൽ ഉപയോഗരേഖകൾ കാണുക `docs/`.

## ടെസ്റ്റിംഗ് നിർദ്ദേശങ്ങൾ

റിപ്പോസിറ്ററിയുടെ റൂട്ട് ഫോൾഡറിൽ നിന്ന് ടെസ്റ്റുകൾ പ്രവർത്തിപ്പിക്കുക. ചില ടെസ്റ്റുകൾക്ക് API ക്രെഡൻഷ്യലുകൾ ആവശ്യമായേക്കാം; ആവശ്യമായപ്പോൾ അവ ഒഴിവാക്കുക.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

ഐച്ഛിക കവറേജ് (ആവശ്യമാണ് `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## കോഡ് ശൈലി മാർഗ്ഗനിർദ്ദേശങ്ങൾ

- ഫോർമാറ്റർ: Black (ക്രമീകരിച്ചിരിക്കുന്നത് `pyproject.toml`ൽ, വരിയുടെ നീളം 88)
- ലിന്റർ: Ruff (ക്രമീകരിച്ചിരിക്കുന്നത് `pyproject.toml`ൽ, വരിയുടെ നീളം 120)
- ടൈപ്പ് പരിശോധനകൾ: mypy (ക്രമീകരണം നിലവിലുണ്ട്; ഇൻസ്റ്റാൾ ചെയ്തിട്ടുണ്ടെങ്കിൽ പ്രവർത്തനക്ഷമമാക്കുക)

കമാൻഡുകൾ:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Python സോഴ്‌സുകൾ ഇവിടെ ക്രമീകരിക്കുക `src/`ടെസ്റ്റുകൾ ഇവിടെ `tests/`കൂടാതെ പാക്കേജ് നെയിംസ്‌പെയ്‌സിനുള്ളിൽ വ്യക്തമായ ഇറക്കുമതികൾക്ക് മുൻഗണന നൽകുക (`co_op_translator.*`).

## ബിൽഡും വിന്യാസവും

ബിൽഡ് ആർട്ടിഫാക്റ്റുകൾ ഇവിടെ പ്രസിദ്ധീകരിക്കുന്നു `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

GitHub Actions വഴിയുള്ള ഓട്ടോമേഷൻ പിന്തുണയ്ക്കുന്നു; കാണുക:

- `docs/github-actions.md`

### കണ്ടെയ്‌നർ ഇമേജ് (GHCR)

- ഔദ്യോഗിക ഇമേജ്: `ghcr.io/azure/co-op-translator:<tag>`
- ടാഗുകൾ: `latest` (main-ൽ)semantic ടാഗുകൾ, ഉദാഹരണത്തിന് `vX.Y.Z`കൂടാതെ ഒരു `sha` ടാഗ്
- മൾട്ടി-ആർക്ക്: `linux/amd64, linux/arm64` Buildx വഴി പിന്തുണയ്ക്കുന്നു
- Dockerfile മാതൃക: ബിൽഡർ ഘട്ടത്തിൽ ഡിപെൻഡൻസി വീലുകൾ നിർമ്മിക്കുക (ഉപയോഗിച്ച് `build-essential` ഉം `python3-dev`) റൺടൈമിൽ ലോക്കൽ വീൽഹൗസിൽ നിന്ന് ഇൻസ്റ്റാൾ ചെയ്യുക (`pip install --no-index --find-links=/wheels`)
- വർക്ക്ഫ്ലോ: `.github/workflows/docker-publish.yml` GHCR-ലേക്ക് ബിൽഡ് ചെയ്ത് പുഷ് ചെയ്യുന്നു

## സുരക്ഷാ പരിഗണനകൾ

- API കീകളും എൻഡ്‌പോയിന്റുകളും ഇവിടെ സൂക്ഷിക്കുക `.env` അല്ലെങ്കിൽ നിങ്ങളുടെ CI സീക്രട്ട് സ്റ്റോറിൽ; സീക്രറ്റുകൾ ഒരിക്കലും കമ്മിറ്റ് ചെയ്യരുത്.
- ചിത്ര വിവർത്തനത്തിന്, തിരഞ്ഞെടുത്ത വിഷൻ ദാതാവിന്റെ ക്രെഡൻഷ്യലുകൾ ഉപയോഗിക്കുക.
- ദാതാവിന്റെ ക്വാട്ടകൾ പരിശോധിക്കുക/വലിയ വിവർത്തന ബാച്ചുകൾ പ്രവർത്തിപ്പിക്കുമ്പോൾ നിരക്ക് പരിധികളും പരിശോധിക്കുക.

## പുൾ റിക്വസ്റ്റ് മാർഗ്ഗനിർദ്ദേശങ്ങൾ

### സമർപ്പിക്കുന്നതിന് മുമ്പ്

1. **നിങ്ങളുടെ മാറ്റങ്ങൾ പരീക്ഷിക്കുക:**
   - മാറ്റം വരുത്തിയ നോട്ട്ബുക്കുകൾ മുഴുവനായി പ്രവർത്തിപ്പിക്കുക
   - എല്ലാ സെല്ലുകളും പിശകുകളില്ലാതെ പ്രവർത്തിക്കുന്നുവെന്ന് ഉറപ്പാക്കുക
   - ഔട്ട്പുട്ടുകൾ അനുയോജ്യമാണെന്ന് പരിശോധിക്കുക

2. **ഡോക്യുമെന്റേഷൻ അപ്‌ഡേറ്റുകൾ:**
   - അപ്‌ഡേറ്റ് ചെയ്യുക `README.md` പുതിയ ആശയങ്ങൾ ചേർക്കുമ്പോൾ
   - സങ്കീർണ്ണമായ കോഡിനായി നോട്ട്ബുക്കുകളിൽ കമന്റുകൾ ചേർക്കുക
   - Markdown സെല്ലുകൾ അവയുടെ ഉദ്ദേശ്യം വിശദീകരിക്കുന്നുവെന്ന് ഉറപ്പാക്കുക

3. **ഫയൽ മാറ്റങ്ങൾ:**
   - കമ്മിറ്റ് ചെയ്യുന്നത് ഒഴിവാക്കുക `.env` ഫയലുകൾ (ഉപയോഗിക്കുക `.env.example`)
   - കമ്മിറ്റ് ചെയ്യരുത് `venv/` അല്ലെങ്കിൽ `__pycache__/` ഡയറക്ടറികൾ
   - ആശയങ്ങൾ വ്യക്തമാക്കുന്ന നോട്ട്ബുക്ക് ഔട്ട്പുട്ടുകൾ നിലനിർത്തുക
   - താൽക്കാലിക ഫയലുകളും ബാക്കപ്പ് നോട്ട്ബുക്കുകളും നീക്കം ചെയ്യുക (`*-backup.ipynb`)

4. **ശൈലിയും ഫോർമാറ്റിംഗും:**
   - ശൈലി, ഫോർമാറ്റിംഗ് മാർഗ്ഗനിർദ്ദേശങ്ങൾ പാലിക്കുക
   - പ്രവർത്തിപ്പിക്കുക `poetry run black .` ഉം `poetry run ruff check .` ശൈലിയിലെയും ഫോർമാറ്റിംഗിലെയും പ്രശ്നങ്ങൾ പരിശോധിക്കാൻ

5. **ചേർക്കുക/ടെസ്റ്റുകളും CLI സഹായവും അപ്‌ഡേറ്റ് ചെയ്യുക:**
   - പെരുമാറ്റത്തിൽ മാറ്റം വരുത്തുമ്പോൾ ടെസ്റ്റുകൾ ചേർക്കുകയോ അപ്‌ഡേറ്റ് ചെയ്യുകയോ ചെയ്യുക
   - മാറ്റങ്ങൾക്കനുസരിച്ച് CLI സഹായം പുതുക്കി നിലനിർത്തുക


### കമ്മിറ്റ് സന്ദേശവും ലയന തന്ത്രവും

സ്ഥിരസ്ഥിതിയായി Squash and Merge ആണ് ഞങ്ങൾ ഉപയോഗിക്കുന്നത്. അന്തിമ സ്ക്വാഷ് കമ്മിറ്റ് സന്ദേശം താഴെപ്പറയുന്ന മാതൃക പിന്തുടരണം:

```bash
<type>: <description> (#<PR number>)
```

അനുവദനീയമായ തരങ്ങൾ:
- `Docs` — ഡോക്യുമെന്റേഷൻ അപ്‌ഡേറ്റുകൾ
- `Build` — ബിൽഡ് സിസ്റ്റം, ഡിപെൻഡൻസികൾ, ക്രമീകരണം/CI
- `Core` — പ്രധാന പ്രവർത്തനക്ഷമതയും സവിശേഷതകളും (ഉദാ., `src/co_op_translator/core`)

ഉദാഹരണങ്ങൾ:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

കുറിപ്പുകൾ:
- ലേബലുകളെ അടിസ്ഥാനമാക്കി PR ശീർഷകങ്ങൾക്ക് പലപ്പോഴും സ്വയം പ്രിഫിക്സ് ചേർക്കാറുണ്ട്; സൃഷ്ടിച്ച പ്രിഫിക്സ് ശരിയാണെന്ന് ഉറപ്പാക്കുക.

### PR ശീർഷകത്തിന്റെ ഫോർമാറ്റ്

വ്യക്തവും സംക്ഷിപ്തവുമായ ശീർഷകങ്ങൾ ഉപയോഗിക്കുക. അന്തിമ സ്ക്വാഷ് കമ്മിറ്റിന്റെ അതേ ഘടനയ്ക്ക് മുൻഗണന നൽകുക:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## ഡീബഗ്ഗിംഗും പ്രശ്നപരിഹാരവും

- പൊതുവായ പ്രശ്നങ്ങളും പരിഹാരങ്ങളും: `docs/troubleshooting.md`
- പിന്തുണയ്ക്കുന്ന ഭാഷകളും കുറിപ്പുകളും (ഫോണ്ടുകൾ ഉൾപ്പെടെ/അറിയപ്പെടുന്ന പ്രശ്നങ്ങൾ): `docs/supported-languages.md`
- നോട്ട്ബുക്കുകളിലെ ലിങ്ക് പ്രശ്നങ്ങൾക്ക്, വീണ്ടും പ്രവർത്തിപ്പിക്കുക: `migrate-links -l "all" -y`

## ഏജന്റുമാർക്കുള്ള കുറിപ്പുകൾ

- പുനരുത്പാദിപ്പിക്കാവുന്ന പരിസ്ഥിതികൾക്കായി Poetry-ക്ക് മുൻഗണന നൽകുക; അല്ലാത്തപക്ഷം ഉപയോഗിക്കുക `requirements.txt`.
- CI-യിൽ CLI-കൾ പ്രവർത്തിപ്പിക്കുമ്പോൾ, ആവശ്യമായ സീക്രറ്റുകൾ പരിസ്ഥിതി വേരിയബിളുകൾ വഴിയോ `.env` ഇൻജക്ഷൻ വഴിയോ നൽകുക.
- മോണോറെപ്പോ ഉപയോക്താക്കൾക്കായി, ഈ റിപ്പോ ഒരു സ്വതന്ത്ര പാക്കേജായാണ് പ്രവർത്തിക്കുന്നത്; സബ്-പാക്കേജുകൾ തമ്മിലുള്ള ഏകോപനം ആവശ്യമില്ല.

- മൾട്ടി-ആർക്ക് മാർഗ്ഗനിർദ്ദേശം: നിലനിർത്തുക `linux/arm64` ARM ഉപയോക്താക്കൾ (Apple Silicon/ARM സെർവറുകൾ) ലക്ഷ്യമാണെങ്കിൽ; അല്ലാത്തപക്ഷം `linux/amd64` ലളിതത്വത്തിനായി മാത്രം മതിയാകും.
- Docker Quick Start-ലേക്ക് ഉപയോക്താക്കളെ നയിക്കുക `README.md` കണ്ടെയ്‌നർ ഉപയോഗത്തിന് മുൻഗണന നൽകുന്നവർക്ക്; ക്വോട്ടിംഗ് വ്യത്യാസങ്ങൾ കാരണം Bash, PowerShell വകഭേദങ്ങളും ഉൾപ്പെടുത്തുക.
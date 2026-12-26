# AGENTS.md

## திட்டத்தின் மேலோட்டம்

Co‑op Translator என்பது Markdown கோப்புகள், Jupyter நோட்புக்குகள் மற்றும் படங்களில் உள்ள உரையைப் பல மொழிகளில் மொழிபெயர்க்கும் Python கட்டளைவரி கருவியும் GitHub Actions பணிச்செயல்முறையும் ஆகும். வெளியீடுகளை மொழிக்கேற்ப கோப்புறைகளில் ஒழுங்குபடுத்தி, மொழிபெயர்ப்புகளை மூல உள்ளடக்கத்துடன் ஒத்திசைவில் வைத்திருக்கிறது. Poetry மூலம் நிர்வகிக்கப்படும் நூலகமாகவும் CLI நுழைவுப் புள்ளிகளுடனும் திட்டம் கட்டமைக்கப்பட்டுள்ளது.

### கட்டமைப்பின் மேலோட்டம்

- CLI நுழைவுப் புள்ளிகள் (`translate`, `migrate-links`, `evaluate`) மொழிபெயர்ப்பு, இணைப்பு இடமாற்றம் மற்றும் மதிப்பீட்டுப் பணிச்செயல்முறைகளுக்குப் பணிகளைப் பகிரும் ஒருங்கிணைந்த CLI-ஐ அழைக்கின்றன.
- கட்டமைப்பு ஏற்றி `.env` ஐப் படித்து, LLM வழங்குநரையும் தானாகக் கண்டறிகிறது (Azure OpenAI அல்லது OpenAI) மேலும், கோரப்பட்டால், அமைக்கப்பட்ட பட மொழிபெயர்ப்பு வழங்குநரையும் கண்டறிகிறது.
- மொழிபெயர்ப்பு மையம் Markdown மற்றும் நோட்புக்குகளைக் கையாள்கிறது; படங்களில் உள்ள உரையைப் பிரித்தெடுக்க பார்வைக் குழாய் `-img` பயன்படுத்தப்படுகிறது.
- வெளியீடுகள் `translations/<lang>/` உரை உள்ளடக்கத்திற்கும் `translated_images/` படங்களுக்கும் என ஒழுங்குபடுத்தப்பட்டு, அசல் கட்டமைப்பு பாதுகாக்கப்படுகிறது.

### முக்கிய தொழில்நுட்பங்களும் கட்டமைப்புகளும்

- Python 3.11–3.14, தொகுப்பாக்கத்திற்கு Poetry
- CLI: `click`
- LLM/AI SDK-கள்: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- பார்வை: Azure AI Vision, Document Intelligence Read அல்லது Azure OpenAI
- HTTP மற்றும் தரவு: `httpx`, `pydantic`
- படமாக்கல்: `pillow`, `opencv-python`, `matplotlib`
- கருவிகள்: `pytest`, `black`, `ruff`

## அமைவு கட்டளைகள்

### முன்தேவைகள்

- Python 3.11–3.14
- Azure சந்தா (விருப்பத்தேர்வு; Azure AI சேவைகளுக்குத் தேவை)
- LLM-க்கான இணைய அணுகல்/பார்வை API-கள் (எ.கா., Azure OpenAI/OpenAI, Azure AI Vision)

### விருப்பம் A: Poetry (பரிந்துரைக்கப்படுகிறது)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### விருப்பம் B: pip/venv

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

## இறுதிப் பயனர் பயன்பாடு

### Docker (வெளியிடப்பட்ட படிமம்)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

குறிப்புகள்:
- இயல்புநிலை நுழைவுப் புள்ளி `translate`. இதை `--entrypoint migrate-links` இணைப்பு இடமாற்றத்திற்காக மேலெழுதவும்.
- அநாமதேயமாகப் பதிவிறக்க GHCR தொகுப்பின் தெரிவுநிலை Public என அமைக்கப்பட்டிருப்பதை உறுதிப்படுத்தவும்.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### சுற்றுச்சூழல் கட்டமைப்பு

ஒரு `.env` கோப்பை களஞ்சியத்தின் மூலக் கோப்புறையில் உருவாக்கி, நற்சான்றிதழ்களை வழங்கவும்/தேர்ந்தெடுத்த மொழி மாதிரிக்கான முடிவுநிலைகளையும் (விருப்பமாக) பார்வைச் சேவையையும் அமைக்கவும். வழங்குநர் சார்ந்த அமைவுக்கு, இதைப் பார்க்கவும் `docs/azure-ai-setup.md`.

### தேவையான சுற்றுச்சூழல் மாறிகள்

குறைந்தது ஒரு LLM வழங்குநரையாவது அமைக்க வேண்டும். பட மொழிபெயர்ப்பிற்கு, ஒரு பார்வை வழங்குநரை அமைக்கவும்.

- Azure OpenAI (உரை மொழிபெயர்ப்பு):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (உரை மொழிபெயர்ப்பிற்கான மாற்று):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (விருப்பத்தேர்வு)
  - `OPENAI_CHAT_MODEL_ID` (OpenAI வழங்குநரைப் பயன்படுத்தும்போது தேவை)
  - `OPENAI_BASE_URL` (விருப்பத்தேர்வு; இயல்புநிலை `https://api.openai.com/v1`)

- பயன்படுத்தும்போது பட மொழிபெயர்ப்பு வழங்குநரைத் தேர்ந்தெடுக்கவும் `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (இயல்புநிலை) Azure OpenAI-இல் GPT-6.1 Terra-ஐ உரை அடையாளம் காணவும் மொழிபெயர்க்கவும் பயன்படுத்துகிறது. இதற்கு பட உள்ளீடு, JSON பயன்முறை மற்றும் குறைந்த பகுத்தறிவு முயற்சி தேவை. இந்தப் பயன்முறையில் தனி OCR நற்சான்றிதழ்களைத் தவிர்க்கவும்.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` Document Intelligence Read-ஐத் தேர்ந்தெடுக்கிறது (`2024-11-30`). வெளிப்படையாகத் தேர்ந்தெடுத்தால் மட்டுமே `azure_computer_vision` நீக்கப்பட்டுவரும் Image Analysis-ஐப் பயன்படுத்துகிறது.
  - `AZURE_AI_SERVICE_API_KEY` (விரும்பத்தக்கது) அல்லது மரபுவழி `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

எடுத்துக்காட்டு `.env` துணுக்குரை:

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

குறிப்புகள்:

- கருவி கிடைக்கக்கூடிய LLM வழங்குநரைத் தானாகக் கண்டறியும்; Azure OpenAI அல்லது OpenAI ஆகியவற்றில் ஒன்றை அமைக்கவும்.
- தனி OCR-க்கு இரண்டும் தேவை `AZURE_AI_SERVICE_API_KEY` மற்றும் `AZURE_AI_SERVICE_ENDPOINT`.
- தேவையான மாறிகள் இல்லாவிட்டால் CLI தெளிவான பிழையை எழுப்பும்.

## மேம்பாட்டுப் பணிச்செயல்முறை

- மூலக் குறியீடு இங்கு உள்ளது `src/co_op_translator`; சோதனைகள் இங்கு உள்ளன `tests/`.
- முதன்மை CLI-கள் (நுழைவுப் புள்ளிகள் வழியாக நிறுவப்படும்):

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

கூடுதல் பயன்பாட்டு ஆவணங்களை இங்கு பார்க்கவும் `docs/`.

## சோதனை வழிமுறைகள்

களஞ்சியத்தின் மூலக் கோப்புறையிலிருந்து சோதனைகளை இயக்கவும். சில சோதனைகளுக்கு API நற்சான்றிதழ்கள் தேவைப்படலாம்; தேவைப்பட்டால் அவற்றைத் தவிர்க்கவும்.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

விருப்பத்தேர்வு கவரேஜ் (இதற்கு `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## குறியீட்டு பாணி வழிகாட்டுதல்கள்

- வடிவமைப்பி: Black (இதில் அமைக்கப்பட்டுள்ளது `pyproject.toml`, வரி நீளம் 88)
- லின்டர்: Ruff (இதில் அமைக்கப்பட்டுள்ளது `pyproject.toml`, வரி நீளம் 120)
- வகைச் சரிபார்ப்புகள்: mypy (அமைவு உள்ளது; நிறுவப்பட்டிருந்தால் இயக்கவும்)

கட்டளைகள்:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Python மூலக் கோப்புகளை இங்கு ஒழுங்குபடுத்தவும் `src/`, சோதனைகளை இங்கு ஒழுங்குபடுத்தவும் `tests/`, மேலும் தொகுப்பின் பெயர்வெளிக்குள் வெளிப்படையான இறக்குமதிகளைப் பயன்படுத்தவும் (`co_op_translator.*`).

## உருவாக்கமும் வெளியீடும்

உருவாக்கப்பட்ட கலைப்பொருட்கள் இங்கு வெளியிடப்படுகின்றன `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

GitHub Actions வழியாகத் தானியக்கம் ஆதரிக்கப்படுகிறது; பார்க்கவும்:

- `docs/github-actions.md`

### கொள்கலன் படிமம் (GHCR)

- அதிகாரப்பூர்வ படிமம்: `ghcr.io/azure/co-op-translator:<tag>`
- குறிச்சொற்கள்: `latest` (main கிளையில்)semantic குறிச்சொற்கள், எடுத்துக்காட்டாக `vX.Y.Z`, மற்றும் ஒரு `sha` குறிச்சொல்
- பல கட்டமைப்புகளுக்கான ஆதரவு: `linux/amd64, linux/arm64` Buildx வழியாக ஆதரிக்கப்படுகிறது
- Dockerfile முறை: உருவாக்குநர் கட்டத்தில் சார்பு wheel-களை உருவாக்கவும் (உடன் `build-essential` மற்றும் `python3-dev`) இயக்கநேரக் கட்டத்தில் உள்ளூர் wheelhouse-இலிருந்து நிறுவவும் (`pip install --no-index --find-links=/wheels`)
- பணிச்செயல்முறை: `.github/workflows/docker-publish.yml` GHCR-க்கு உருவாக்கி அனுப்புகிறது

## பாதுகாப்புக் கருத்துகள்

- API விசைகளையும் முடிவுநிலைகளையும் இங்கு வைத்திருக்கவும் `.env` அல்லது உங்கள் CI ரகசியங்கள் சேமிப்பகத்தில் வைக்கவும்; ரகசியங்களை ஒருபோதும் commit செய்யாதீர்கள்.
- பட மொழிபெயர்ப்பிற்கு, தேர்ந்தெடுத்த பார்வை வழங்குநருக்கான நற்சான்றிதழ்களைப் பயன்படுத்தவும்.
- வழங்குநரின் ஒதுக்கீடுகளைச் சரிபார்க்கவும்/பெரிய மொழிபெயர்ப்புத் தொகுப்புகளை இயக்கும்போது வீத வரம்புகளையும் சரிபார்க்கவும்.

## Pull Request வழிகாட்டுதல்கள்

### சமர்ப்பிக்கும் முன்

1. **உங்கள் மாற்றங்களைச் சோதிக்கவும்:**
   - பாதிக்கப்பட்ட நோட்புக்குகளை முழுமையாக இயக்கவும்
   - எல்லா கலங்களும் பிழையின்றி இயங்குகின்றனவா எனச் சரிபார்க்கவும்
   - வெளியீடுகள் பொருத்தமானவையா எனப் பார்க்கவும்

2. **ஆவணப் புதுப்பிப்புகள்:**
   - புதுப்பிக்கவும் `README.md` புதிய கருத்துகளைச் சேர்த்தால்
   - சிக்கலான குறியீட்டிற்கு நோட்புக்குகளில் கருத்துரைகளைச் சேர்க்கவும்
   - Markdown கலங்கள் நோக்கத்தை விளக்குவதை உறுதிப்படுத்தவும்

3. **கோப்பு மாற்றங்கள்:**
   - commit செய்வதைத் தவிர்க்கவும் `.env` கோப்புகளை (பயன்படுத்தவும் `.env.example`)
   - commit செய்யாதீர்கள் `venv/` அல்லது `__pycache__/` கோப்புறைகளை
   - கருத்துகளை விளக்கும் நோட்புக் வெளியீடுகளைப் பாதுகாக்கவும்
   - தற்காலிகக் கோப்புகளையும் காப்பு நோட்புக்குகளையும் நீக்கவும் (`*-backup.ipynb`)

4. **பாணியும் வடிவமைப்பும்:**
   - பாணி மற்றும் வடிவமைப்பு வழிகாட்டுதல்களைப் பின்பற்றவும்
   - இயக்கவும் `poetry run black .` மற்றும் `poetry run ruff check .` பாணி, வடிவமைப்புச் சிக்கல்களைச் சரிபார்க்க

5. **சேர்க்கவும்/சோதனைகளையும் CLI உதவியையும் புதுப்பிக்கவும்:**
   - செயல்பாட்டை மாற்றும்போது சோதனைகளைச் சேர்க்கவும் அல்லது புதுப்பிக்கவும்
   - மாற்றங்களுக்கேற்ப CLI உதவியைச் சீராக வைத்திருக்கவும்


### Commit செய்தி மற்றும் merge உத்தி

இயல்புநிலையாக Squash and Merge முறையைப் பயன்படுத்துகிறோம். இறுதி squash commit செய்தி பின்வரும் வடிவத்தைப் பின்பற்ற வேண்டும்:

```bash
<type>: <description> (#<PR number>)
```

அனுமதிக்கப்பட்ட வகைகள்:
- `Docs` — ஆவணப் புதுப்பிப்புகள்
- `Build` — உருவாக்க அமைப்பு, சார்புகள், கட்டமைப்பு/CI
- `Core` — மையச் செயல்பாடுகள் மற்றும் அம்சங்கள் (எ.கா., `src/co_op_translator/core`)

எடுத்துக்காட்டுகள்:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

குறிப்புகள்:
- PR தலைப்புகளில் பெரும்பாலும் லேபிள்களின் அடிப்படையில் முன்னொட்டு தானாகச் சேர்க்கப்படும்; உருவாக்கப்பட்ட முன்னொட்டு சரியானதா எனச் சரிபார்க்கவும்.

### PR தலைப்பு வடிவம்

தெளிவான, சுருக்கமான தலைப்புகளைப் பயன்படுத்தவும். இறுதி squash commit-இன் அதே கட்டமைப்பை விரும்பவும்:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## பிழைத்திருத்தமும் சிக்கல் தீர்த்தலும்

- பொதுவான சிக்கல்களும் தீர்வுகளும்: `docs/troubleshooting.md`
- ஆதரிக்கப்படும் மொழிகளும் குறிப்புகளும் (எழுத்துருக்கள் உட்பட/தெரிந்த சிக்கல்கள்): `docs/supported-languages.md`
- நோட்புக்குகளில் இணைப்புச் சிக்கல்கள் இருந்தால், மீண்டும் இயக்கவும்: `migrate-links -l "all" -y`

## முகவர்களுக்கான குறிப்புகள்

- மீண்டும் உருவாக்கக்கூடிய சூழல்களுக்கு Poetry-ஐ விரும்பவும்; இல்லையெனில் பயன்படுத்தவும் `requirements.txt`.
- CI-இல் CLI-களை அழைக்கும்போது, தேவையான ரகசியங்களைச் சுற்றுச்சூழல் மாறிகள் வழியாகவோ `.env` உட்செலுத்தல் வழியாகவோ வழங்கவும்.
- monorepo பயனர்களுக்கு, இந்தக் களஞ்சியம் தனித்த தொகுப்பாகச் செயல்படுகிறது; துணைத் தொகுப்புகளுக்கு இடையிலான ஒருங்கிணைப்பு தேவையில்லை.

- பல கட்டமைப்புகளுக்கான வழிகாட்டுதல்: இதை வைத்திருக்கவும் `linux/arm64` ARM பயனர்கள் (Apple Silicon/ARM சேவையகங்கள்) இலக்காக இருந்தால்; இல்லையெனில் `linux/amd64` எளிமைக்காக மட்டும் ஏற்றுக்கொள்ளத்தக்கது.
- கொள்கலனைப் பயன்படுத்த விரும்பும் பயனர்களுக்கு Docker Quick Start-ஐச் சுட்டிக்காட்டவும் `README.md` மேற்கோள் குறியீட்டில் உள்ள வேறுபாடுகள் காரணமாக Bash மற்றும் PowerShell வகைகளையும் சேர்க்கவும்.
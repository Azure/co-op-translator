# AGENTS.md

## ప్రాజెక్ట్ అవలోకనం

Co‑op Translator అనేది Markdown ఫైళ్లు, Jupyter నోట్‌బుక్‌లు మరియు చిత్రాల్లోని వచనాన్ని అనేక భాషల్లోకి అనువదించే Python కమాండ్-లైన్ సాధనం మరియు GitHub Actions వర్క్‌ఫ్లో. ఇది అవుట్‌పుట్‌లను భాషల వారీ ఫోల్డర్‌లలో నిర్వహిస్తూ, అనువాదాలను మూల కంటెంట్‌తో సమకాలీకరించి ఉంచుతుంది. ఈ ప్రాజెక్ట్ Poetry ద్వారా నిర్వహించబడే లైబ్రరీగా, CLI ఎంట్రీ పాయింట్‌లతో నిర్మించబడింది.

### ఆర్కిటెక్చర్ అవలోకనం

- CLI ఎంట్రీ పాయింట్‌లు (`translate`, `migrate-links`, `evaluate`) అనువాదం, లింక్‌ల మార్పిడి, మూల్యాంకన ప్రక్రియలను నిర్వహించే ఏకీకృత CLIని ప్రారంభిస్తాయి.
- కాన్ఫిగరేషన్ లోడర్ `.env` ని చదివి, LLM ప్రొవైడర్‌ను స్వయంచాలకంగా గుర్తిస్తుంది (Azure OpenAI లేదా OpenAI) మరియు, అభ్యర్థించినట్లయితే, కాన్ఫిగర్ చేసిన చిత్ర అనువాద ప్రొవైడర్‌ను కూడా గుర్తిస్తుంది.
- అనువాద కోర్ Markdown మరియు నోట్‌బుక్‌లను నిర్వహిస్తుంది; `-img` ను ఉపయోగించినప్పుడు విజన్ పైప్‌లైన్ చిత్రాల్లోని వచనాన్ని వెలికితీస్తుంది.
- అవుట్‌పుట్‌లు `translations/<lang>/` లో వచనం కోసం, `translated_images/` లో చిత్రాల కోసం నిర్వహించబడతాయి; అసలు నిర్మాణం అలాగే ఉంటుంది.

### ముఖ్యమైన సాంకేతికతలు మరియు ఫ్రేమ్‌వర్క్‌లు

- Python 3.11–3.14, ప్యాకేజింగ్ కోసం Poetry
- CLI: `click`
- LLM/AI SDKలు: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- విజన్: Azure AI Vision, Document Intelligence Read లేదా Azure OpenAI
- HTTP మరియు డేటా: `httpx`, `pydantic`
- చిత్రీకరణ: `pillow`, `opencv-python`, `matplotlib`
- సాధనాలు: `pytest`, `black`, `ruff`

## సెటప్ ఆదేశాలు

### ముందస్తు అవసరాలు

- Python 3.11–3.14
- Azure సబ్‌స్క్రిప్షన్ (Azure AI సేవల కోసం ఐచ్ఛికం)
- LLM కోసం ఇంటర్నెట్ యాక్సెస్/విజన్ APIలు (ఉదా., Azure OpenAI/OpenAI, Azure AI Vision)

### ఎంపిక A: Poetry (సిఫార్సు చేయబడింది)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### ఎంపిక B: pip/venv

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

## తుది వినియోగదారు వినియోగం

### Docker (ప్రచురించిన ఇమేజ్)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

గమనికలు:
- డిఫాల్ట్ ఎంట్రీ పాయింట్ `translate`గా ఉంటుంది. దీనిని `--entrypoint migrate-links` తో లింక్‌ల మార్పిడి కోసం భర్తీ చేయండి.
- అనామకంగా పుల్ చేయడానికి GHCR ప్యాకేజీ దృశ్యత Publicగా ఉందని నిర్ధారించండి.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### పర్యావరణ కాన్ఫిగరేషన్

సృష్టించి, `.env` రిపాజిటరీ రూట్‌లో ఫైల్‌ను ఉంచి, ఆధార వివరాలను అందించండి/మీరు ఎంచుకున్న భాషా మోడల్ మరియు (ఐచ్ఛికంగా) విజన్ సేవ కోసం ఎండ్‌పాయింట్‌లు. ప్రొవైడర్-నిర్దిష్ట సెటప్ కోసం చూడండి `docs/azure-ai-setup.md`.

### అవసరమైన పర్యావరణ వేరియబుల్‌లు

కనీసం ఒక LLM ప్రొవైడర్‌ను తప్పనిసరిగా కాన్ఫిగర్ చేయాలి. చిత్ర అనువాదం కోసం, విజన్ ప్రొవైడర్‌ను కాన్ఫిగర్ చేయండి.

- Azure OpenAI (వచన అనువాదం):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (వచన అనువాదానికి ప్రత్యామ్నాయం):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (ఐచ్ఛికం)
  - `OPENAI_CHAT_MODEL_ID` (OpenAI ప్రొవైడర్‌ను ఉపయోగించినప్పుడు తప్పనిసరి)
  - `OPENAI_BASE_URL` (ఐచ్ఛికం; డిఫాల్ట్‌గా `https://api.openai.com/v1`)

- ఉపయోగిస్తున్నప్పుడు చిత్ర అనువాద ప్రొవైడర్‌ను ఎంచుకోండి `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (డిఫాల్ట్) గుర్తింపు మరియు అనువాదం రెండింటికీ Azure OpenAIలో GPT-6.1 Terraను ఉపయోగిస్తుంది. దీనికి చిత్ర ఇన్‌పుట్, JSON మోడ్, తక్కువ రీజనింగ్ ఎఫర్ట్ అవసరం. ఈ మోడ్‌లో ప్రత్యేక OCR ఆధార వివరాలను వదిలేయండి.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` Document Intelligence Readను ఎంచుకుంటుంది (`2024-11-30`). స్పష్టంగా `azure_computer_vision` పాతబడిన Image Analysisను ఉపయోగిస్తుంది.
  - `AZURE_AI_SERVICE_API_KEY` (ప్రాధాన్యమైనది) లేదా పాతది `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

ఉదాహరణ `.env` కోడ్ స్నిపెట్:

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

గమనికలు:

- సాధనం అందుబాటులో ఉన్న LLM ప్రొవైడర్‌ను స్వయంచాలకంగా గుర్తిస్తుంది; Azure OpenAI లేదా OpenAIలో ఏదో ఒకదాన్ని కాన్ఫిగర్ చేయండి.
- ప్రత్యేక OCRకు రెండూ అవసరం `AZURE_AI_SERVICE_API_KEY` మరియు `AZURE_AI_SERVICE_ENDPOINT`.
- అవసరమైన వేరియబుల్‌లు లేనప్పుడు CLI స్పష్టమైన లోపాన్ని చూపిస్తుంది.

## అభివృద్ధి వర్క్‌ఫ్లో

- సోర్స్ కోడ్ ఇక్కడ ఉంది `src/co_op_translator`; పరీక్షలు ఇక్కడ ఉన్నాయి `tests/`.
- ప్రధాన CLIలు (ఎంట్రీ పాయింట్‌ల ద్వారా ఇన్‌స్టాల్ చేయబడతాయి):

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

అదనపు వినియోగ పత్రాల కోసం చూడండి `docs/`.

## పరీక్షల సూచనలు

రిపాజిటరీ రూట్ నుంచి పరీక్షలను అమలు చేయండి. కొన్ని పరీక్షలకు API ఆధార వివరాలు అవసరం కావచ్చు; అవసరమైతే వాటిని దాటవేయండి.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

ఐచ్ఛిక కవరేజ్ (కు అవసరం `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## కోడ్ శైలి మార్గదర్శకాలు

- ఫార్మాటర్: Black (లో కాన్ఫిగర్ చేయబడింది `pyproject.toml`, లైన్ పొడవు 88)
- లింటర్: Ruff (లో కాన్ఫిగర్ చేయబడింది `pyproject.toml`, లైన్ పొడవు 120)
- టైప్ తనిఖీలు: mypy (కాన్ఫిగరేషన్ ఉంది; ఇన్‌స్టాల్ అయి ఉంటే ప్రారంభించండి)

ఆదేశాలు:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Python సోర్స్ ఫైళ్లను ఇక్కడ నిర్వహించండి `src/`, పరీక్షలను ఇక్కడ నిర్వహించండి `tests/`, అలాగే ప్యాకేజీ నేమ్‌స్పేస్‌లో స్పష్టమైన దిగుమతులకు ప్రాధాన్యత ఇవ్వండి (`co_op_translator.*`).

## బిల్డ్ మరియు డిప్లాయ్‌మెంట్

బిల్డ్ ఆర్టిఫాక్ట్‌లు ఇక్కడ ప్రచురించబడతాయి `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

GitHub Actions ద్వారా ఆటోమేషన్‌కు మద్దతు ఉంది; చూడండి:

- `docs/github-actions.md`

### కంటైనర్ ఇమేజ్ (GHCR)

- అధికారిక ఇమేజ్: `ghcr.io/azure/co-op-translator:<tag>`
- ట్యాగ్‌లు: `latest` (mainలో)వంటి సెమాంటిక్ ట్యాగ్‌లు `vX.Y.Z`మరియు `sha` ట్యాగ్
- మల్టీ-ఆర్క్: `linux/amd64, linux/arm64` Buildx ద్వారా మద్దతు ఉంది
- Dockerfile నమూనా: బిల్డర్‌లో డిపెండెన్సీ వీల్స్‌ను బిల్డ్ చేయండి (తో `build-essential` మరియు `python3-dev`) రన్‌టైమ్‌లో స్థానిక వీల్‌హౌస్ నుంచి ఇన్‌స్టాల్ చేయండి (`pip install --no-index --find-links=/wheels`)
- వర్క్‌ఫ్లో: `.github/workflows/docker-publish.yml` GHCRకు బిల్డ్ చేసి పుష్ చేస్తుంది

## భద్రతా అంశాలు

- API కీలు మరియు ఎండ్‌పాయింట్‌లను `.env` లేదా మీ CI సీక్రెట్స్ స్టోర్‌లో ఉంచండి; సీక్రెట్‌లను ఎప్పుడూ కమిట్ చేయవద్దు.
- చిత్ర అనువాదం కోసం, ఎంచుకున్న విజన్ ప్రొవైడర్‌కు సంబంధించిన ఆధార వివరాలను ఉపయోగించండి.
- ప్రొవైడర్ కోటాలను ధృవీకరించండి/పెద్ద అనువాద బ్యాచ్‌లను అమలు చేసేటప్పుడు రేట్ పరిమితులను కూడా పరిశీలించండి.

## పుల్ రిక్వెస్ట్ మార్గదర్శకాలు

### సమర్పించే ముందు

1. **మీ మార్పులను పరీక్షించండి:**
   - ప్రభావితమైన నోట్‌బుక్‌లను పూర్తిగా అమలు చేయండి
   - అన్ని సెల్‌లు లోపాలు లేకుండా అమలవుతున్నాయని నిర్ధారించండి
   - అవుట్‌పుట్‌లు తగినవిగా ఉన్నాయో తనిఖీ చేయండి

2. **డాక్యుమెంటేషన్ నవీకరణలు:**
   - నవీకరించండి `README.md` కొత్త భావనలు జోడిస్తే
   - సంక్లిష్ట కోడ్ కోసం నోట్‌బుక్‌లలో వ్యాఖ్యలు జోడించండి
   - Markdown సెల్‌లు వాటి ఉద్దేశాన్ని వివరిస్తున్నాయని నిర్ధారించండి

3. **ఫైల్ మార్పులు:**
   - కమిట్ చేయకుండా ఉండండి `.env` ఫైళ్లను (ఉపయోగించండి `.env.example`)
   - కమిట్ చేయవద్దు `venv/` లేదా `__pycache__/` డైరెక్టరీలను
   - భావనలను వివరించడానికి ఉపయోగపడితే నోట్‌బుక్ అవుట్‌పుట్‌లను అలాగే ఉంచండి
   - తాత్కాలిక ఫైళ్లు, బ్యాకప్ నోట్‌బుక్‌లను తొలగించండి (`*-backup.ipynb`)

4. **శైలి మరియు ఫార్మాటింగ్:**
   - శైలి, ఫార్మాటింగ్ మార్గదర్శకాలను అనుసరించండి
   - అమలు చేయండి `poetry run black .` మరియు `poetry run ruff check .` శైలి, ఫార్మాటింగ్ సమస్యలను తనిఖీ చేయడానికి

5. **జోడించండి/పరీక్షలు మరియు CLI సహాయాన్ని నవీకరించండి:**
   - ప్రవర్తనను మార్చినప్పుడు పరీక్షలను జోడించండి లేదా నవీకరించండి
   - మార్పులకు అనుగుణంగా CLI సహాయాన్ని ఉంచండి


### కమిట్ సందేశం మరియు విలీన వ్యూహం

మేము డిఫాల్ట్‌గా Squash and Mergeను ఉపయోగిస్తాము. తుది స్క్వాష్ కమిట్ సందేశం ఈ నమూనాను అనుసరించాలి:

```bash
<type>: <description> (#<PR number>)
```

అనుమతించబడిన రకాలు:
- `Docs` — డాక్యుమెంటేషన్ నవీకరణలు
- `Build` — బిల్డ్ సిస్టమ్, డిపెండెన్సీలు, కాన్ఫిగరేషన్/CI
- `Core` — ప్రధాన కార్యాచరణ మరియు ఫీచర్‌లు (ఉదా., `src/co_op_translator/core`)

ఉదాహరణలు:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

గమనికలు:
- లేబుల్‌ల ఆధారంగా PR శీర్షికలకు తరచుగా స్వయంచాలకంగా ప్రిఫిక్స్ జోడించబడుతుంది; రూపొందించిన ప్రిఫిక్స్ సరైనదని నిర్ధారించండి.

### PR శీర్షిక ఆకృతి

స్పష్టమైన, సంక్షిప్తమైన శీర్షికలను ఉపయోగించండి. తుది స్క్వాష్ కమిట్‌లోని నిర్మాణానికే ప్రాధాన్యత ఇవ్వండి:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## డీబగ్గింగ్ మరియు సమస్య పరిష్కారం

- సాధారణ సమస్యలు మరియు పరిష్కారాలు: `docs/troubleshooting.md`
- మద్దతు ఉన్న భాషలు మరియు గమనికలు (ఫాంట్‌లతో సహా/తెలిసిన సమస్యలు): `docs/supported-languages.md`
- నోట్‌బుక్‌లలో లింక్ సమస్యల కోసం మళ్లీ అమలు చేయండి: `migrate-links -l "all" -y`

## ఏజెంట్‌ల కోసం గమనికలు

- పునరుత్పత్తి చేయగల ఎన్విరాన్‌మెంట్‌ల కోసం Poetryకి ప్రాధాన్యత ఇవ్వండి; లేకపోతే ఉపయోగించండి `requirements.txt`.
- CIలో CLIలను ప్రారంభించేటప్పుడు, అవసరమైన సీక్రెట్‌లను ఎన్విరాన్‌మెంట్ వేరియబుల్‌ల ద్వారా లేదా `.env` ఇంజెక్షన్ ద్వారా అందించండి.
- మోనోరెపో వినియోగదారుల కోసం, ఈ రిపాజిటరీ స్వతంత్ర ప్యాకేజీగా పనిచేస్తుంది; సబ్-ప్యాకేజీల మధ్య సమన్వయం అవసరం లేదు.

- మల్టీ-ఆర్క్ మార్గదర్శకం: `linux/arm64` ARM వినియోగదారులు (Apple Silicon/ARM సర్వర్‌లు) లక్ష్యంగా ఉన్నప్పుడు మాత్రమే ఉంచండి; లేకపోతే `linux/amd64` సరళత కోసం మాత్రమే సరిపోతుంది.
- కంటైనర్ వినియోగాన్ని ఇష్టపడేవారికి Docker Quick Startను సూచించండి `README.md` ; కోటేషన్ భేదాల కారణంగా Bash, PowerShell రూపాంతరాలను చేర్చండి.
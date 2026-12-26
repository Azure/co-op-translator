# AGENTS.md

## प्रकल्पाचा आढावा

Co‑op Translator हे Python कमांड-लाइन साधन आणि GitHub Actions वर्कफ्लो आहे. हे Markdown फाइल्स, Jupyter नोटबुक आणि प्रतिमांमधील मजकूर अनेक भाषांमध्ये अनुवादित करते. हे आउटपुट भाषा-विशिष्ट फोल्डरमध्ये व्यवस्थित ठेवते आणि अनुवाद स्रोत मजकुराशी समक्रमित ठेवते. हा प्रकल्प Poetry-व्यवस्थापित लायब्ररी म्हणून CLI एंट्री पॉइंट्ससह रचलेला आहे.

### आर्किटेक्चरचा आढावा

- CLI एंट्री पॉइंट्स (`translate`, `migrate-links`, `evaluate`) अनुवाद, लिंक स्थलांतर आणि मूल्यमापन प्रक्रिया चालवणारे एकत्रित CLI सुरू करतात.
- कॉन्फिगरेशन लोडर `.env` वाचतो आणि LLM प्रदाता आपोआप ओळखतो (Azure OpenAI किंवा OpenAI) आणि, विनंती केल्यास, कॉन्फिगर केलेला प्रतिमा अनुवाद प्रदाता.
- अनुवाद कोअर Markdown आणि नोटबुक हाताळतो; जेव्हा `-img` वापरले जाते, तेव्हा व्हिजन पाइपलाइन प्रतिमांमधून मजकूर काढते.
- आउटपुट यामध्ये व्यवस्थित ठेवले जातात `translations/<lang>/` मजकुरासाठी आणि `translated_images/` प्रतिमांसाठी, मूळ रचना जतन करून.

### मुख्य तंत्रज्ञान आणि फ्रेमवर्क

- Python 3.11–3.14, पॅकेजिंगसाठी Poetry
- CLI: `click`
- LLM/AI SDKs: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- व्हिजन: Azure AI Vision, Document Intelligence Read किंवा Azure OpenAI
- HTTP आणि डेटा: `httpx`, `pydantic`
- प्रतिमा प्रक्रिया: `pillow`, `opencv-python`, `matplotlib`
- साधने: `pytest`, `black`, `ruff`

## सेटअप कमांड्स

### पूर्वअटी

- Python 3.11–3.14
- Azure सदस्यता (Azure AI सेवांसाठी ऐच्छिक)
- LLM साठी इंटरनेट प्रवेश/व्हिजन API (उदा., Azure OpenAI/OpenAI, Azure AI Vision)

### पर्याय A: Poetry (शिफारस केलेले)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### पर्याय B: pip/venv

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

## अंतिम वापरकर्त्यांसाठी वापर

### Docker (प्रकाशित प्रतिमा)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

टीपा:
- डीफॉल्ट एंट्री पॉइंट आहे `translate`. याने ओव्हरराइड करा `--entrypoint migrate-links` लिंक स्थलांतरासाठी.
- निनावी पुलसाठी GHCR पॅकेजची दृश्यमानता Public असल्याची खात्री करा.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### पर्यावरण कॉन्फिगरेशन

तयार करा `.env` रिपॉझिटरीच्या रूटमध्ये फाइल आणि क्रेडेन्शियल्स द्या/तुमच्या निवडलेल्या भाषा मॉडेलसाठी एंडपॉइंट्स आणि (ऐच्छिकपणे) व्हिजन सेवा. प्रदात्यानुसार सेटअपसाठी, पहा `docs/azure-ai-setup.md`.

### आवश्यक पर्यावरण चल

किमान एक LLM प्रदाता कॉन्फिगर केलेला असणे आवश्यक आहे. प्रतिमा अनुवादासाठी, व्हिजन प्रदाता कॉन्फिगर करा.

- Azure OpenAI (मजकूर अनुवाद):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (मजकूर अनुवादाचा पर्याय):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (ऐच्छिक)
  - `OPENAI_CHAT_MODEL_ID` (OpenAI प्रदाता वापरताना आवश्यक)
  - `OPENAI_BASE_URL` (ऐच्छिक; डीफॉल्ट आहे `https://api.openai.com/v1`)

- वापरताना प्रतिमा अनुवाद प्रदाता निवडा `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (डीफॉल्ट) ओळख आणि अनुवाद या दोन्हींसाठी Azure OpenAI वरील GPT-6.1 Terra वापरते. यासाठी प्रतिमा इनपुट, JSON मोड आणि कमी reasoning effort आवश्यक आहे. या मोडमध्ये स्वतंत्र OCR क्रेडेन्शियल्स देऊ नका.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` Document Intelligence Read निवडते (`2024-11-30`). केवळ स्पष्टपणे निवडल्यास `azure_computer_vision` कालबाह्य Image Analysis वापरते.
  - `AZURE_AI_SERVICE_API_KEY` (प्राधान्याने वापरावे) किंवा जुने `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

उदाहरण `.env` कोड तुकडा:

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

टीपा:

- हे साधन उपलब्ध LLM प्रदाता आपोआप ओळखते; Azure OpenAI किंवा OpenAI यांपैकी एक कॉन्फिगर करा.
- स्वतंत्र OCR साठी दोन्ही आवश्यक आहेत `AZURE_AI_SERVICE_API_KEY` आणि `AZURE_AI_SERVICE_ENDPOINT`.
- आवश्यक चल नसल्यास CLI स्पष्ट त्रुटी दाखवेल.

## विकास कार्यप्रवाह

- स्रोत कोड येथे आहे `src/co_op_translator`; चाचण्या येथे आहेत `tests/`.
- मुख्य CLIs (एंट्री पॉइंट्सद्वारे स्थापित केलेले):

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

अतिरिक्त वापर दस्तऐवज येथे पहा `docs/`.

## चाचणी सूचना

रिपॉझिटरीच्या रूटमधून चाचण्या चालवा. काही चाचण्यांसाठी API क्रेडेन्शियल्स आवश्यक असू शकतात; गरजेनुसार त्या वगळा.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

ऐच्छिक कव्हरेज (यासाठी आवश्यक आहे `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## कोड शैली मार्गदर्शक तत्त्वे

- फॉरमॅटर: Black (यामध्ये कॉन्फिगर केलेले `pyproject.toml`, ओळीची लांबी 88)
- लिंटर: Ruff (यामध्ये कॉन्फिगर केलेले `pyproject.toml`, ओळीची लांबी 120)
- टाइप तपासणी: mypy (कॉन्फिगरेशन उपलब्ध; स्थापित असल्यास सक्षम करा)

कमांड्स:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Python स्रोत यामध्ये व्यवस्थित ठेवा `src/`, चाचण्या यामध्ये ठेवा `tests/`, आणि पॅकेज नेमस्पेसमध्ये स्पष्ट imports ला प्राधान्य द्या (`co_op_translator.*`).

## बिल्ड आणि डिप्लॉयमेंट

बिल्ड आर्टिफॅक्ट्स येथे प्रकाशित केले जातात `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

GitHub Actions द्वारे ऑटोमेशन समर्थित आहे; पहा:

- `docs/github-actions.md`

### कंटेनर प्रतिमा (GHCR)

- अधिकृत प्रतिमा: `ghcr.io/azure/co-op-translator:<tag>`
- टॅग्स: `latest` (main वर), semantic tags जसे `vX.Y.Z`, आणि एक `sha` टॅग
- मल्टी-आर्किटेक्चर: `linux/amd64, linux/arm64` Buildx द्वारे समर्थित
- Dockerfile पद्धत: बिल्डरमध्ये डिपेंडन्सी व्हील्स तयार करा (यासह `build-essential` आणि `python3-dev`) आणि रनटाइममध्ये स्थानिक wheelhouse मधून स्थापित करा (`pip install --no-index --find-links=/wheels`)
- वर्कफ्लो: `.github/workflows/docker-publish.yml` GHCR वर बिल्ड करून पुश करते

## सुरक्षा विचार

- API की आणि एंडपॉइंट्स येथे ठेवा `.env` किंवा तुमच्या CI secrets store मध्ये; secrets कधीही कमिट करू नका.
- प्रतिमा अनुवादासाठी, निवडलेल्या व्हिजन प्रदात्याची क्रेडेन्शियल्स वापरा.
- प्रदात्याच्या कोट्यांची पडताळणी करा/मोठ्या अनुवाद बॅचेस चालवताना दर मर्यादा तपासा.

## पुल रिक्वेस्ट मार्गदर्शक तत्त्वे

### सबमिट करण्यापूर्वी

1. **तुमचे बदल तपासा:**
   - संबंधित नोटबुक पूर्णपणे चालवा
   - सर्व सेल त्रुटींशिवाय चालतात याची पडताळणी करा
   - आउटपुट योग्य आहेत याची खात्री करा

2. **दस्तऐवजीकरण अद्यतने:**
   - अद्यतनित करा `README.md` नवीन संकल्पना जोडल्यास
   - गुंतागुंतीच्या कोडसाठी नोटबुकमध्ये टिप्पण्या जोडा
   - Markdown सेलमध्ये उद्देश स्पष्ट केला आहे याची खात्री करा

3. **फाइलमधील बदल:**
   - कमिट करणे टाळा `.env` फाइल्स (वापरा `.env.example`)
   - कमिट करू नका `venv/` किंवा `__pycache__/` डिरेक्टरीज
   - नोटबुक आउटपुट संकल्पना स्पष्ट करत असल्यास ते जतन करा
   - तात्पुरत्या फाइल्स आणि बॅकअप नोटबुक काढून टाका (`*-backup.ipynb`)

4. **शैली आणि स्वरूपन:**
   - शैली आणि स्वरूपन मार्गदर्शक तत्त्वांचे पालन करा
   - चालवा `poetry run black .` आणि `poetry run ruff check .` शैली आणि स्वरूपनातील समस्या तपासण्यासाठी

5. **जोडा/चाचण्या आणि CLI मदत अद्यतनित करा:**
   - वर्तन बदलताना चाचण्या जोडा किंवा अद्यतनित करा
   - बदलांशी सुसंगत CLI मदत ठेवा


### कमिट संदेश आणि मर्ज धोरण

डीफॉल्ट म्हणून आम्ही Squash and Merge वापरतो. अंतिम squash commit संदेशाचे स्वरूप असे असावे:

```bash
<type>: <description> (#<PR number>)
```

मान्य प्रकार:
- `Docs` — दस्तऐवजीकरण अद्यतने
- `Build` — बिल्ड प्रणाली, अवलंबित्वे, कॉन्फिगरेशन/CI
- `Core` — मुख्य कार्यक्षमता आणि वैशिष्ट्ये (उदा., `src/co_op_translator/core`)

उदाहरणे:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

टीपा:
- लेबल्सनुसार PR शीर्षकांना अनेकदा आपोआप उपसर्ग जोडला जातो; तयार केलेला उपसर्ग योग्य आहे याची खात्री करा.

### PR शीर्षकाचे स्वरूप

स्पष्ट आणि संक्षिप्त शीर्षके वापरा. अंतिम squash commit प्रमाणेच रचनेला प्राधान्य द्या:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## डीबगिंग आणि समस्यानिवारण

- सामान्य समस्या आणि उपाय: `docs/troubleshooting.md`
- समर्थित भाषा आणि टिपा (फॉन्टसह/ज्ञात समस्या): `docs/supported-languages.md`
- नोटबुकमधील लिंक समस्यांसाठी, पुन्हा चालवा: `migrate-links -l "all" -y`

## एजंट्ससाठी टिपा

- पुनरुत्पादनीय वातावरणांसाठी Poetry ला प्राधान्य द्या; अन्यथा वापरा `requirements.txt`.
- CI मध्ये CLIs चालवताना, आवश्यक secrets पर्यावरण चलांद्वारे किंवा `.env` इंजेक्शनद्वारे द्या.
- मोनोरेपो वापरकर्त्यांसाठी, ही रिपॉझिटरी स्वतंत्र पॅकेज म्हणून काम करते; सब-पॅकेज समन्वयाची आवश्यकता नाही.

- मल्टी-आर्किटेक्चरसाठी मार्गदर्शन: ठेवा `linux/arm64` जेव्हा ARM वापरकर्ते (Apple Silicon/ARM सर्व्हर) लक्ष्य असतील; अन्यथा `linux/amd64` साधेपणासाठी एवढेच पुरेसे आहे.
- वापरकर्त्यांना Docker Quick Start कडे निर्देशित करा `README.md` जेव्हा ते कंटेनर वापरण्यास प्राधान्य देतात; कोटेशनमधील फरकांमुळे Bash आणि PowerShell या दोन्ही आवृत्त्या समाविष्ट करा.
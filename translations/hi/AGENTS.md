# AGENTS.md

## परियोजना का अवलोकन

Co‑op Translator एक Python कमांड-लाइन टूल और GitHub Actions वर्कफ़्लो है, जो Markdown फ़ाइलों, Jupyter नोटबुक और छवियों के पाठ का कई भाषाओं में अनुवाद करता है। यह आउटपुट को भाषा-विशिष्ट फ़ोल्डरों में व्यवस्थित करता है और अनुवादों को स्रोत सामग्री के साथ सिंक्रनाइज़ रखता है। यह परियोजना Poetry-प्रबंधित लाइब्रेरी के रूप में संरचित है, जिसमें CLI एंट्री पॉइंट हैं।

### आर्किटेक्चर का अवलोकन

- CLI एंट्री पॉइंट (`translate`, `migrate-links`, `evaluate`) एकीकृत CLI चलाएँ, जो अनुवाद, लिंक माइग्रेशन और मूल्यांकन प्रक्रियाओं को संचालित करता है।
- कॉन्फ़िगरेशन लोडर पढ़ता है `.env` और LLM प्रदाता का स्वतः पता लगाता है (Azure OpenAI या OpenAI) और अनुरोध किए जाने पर कॉन्फ़िगर किए गए छवि-अनुवाद प्रदाता का भी।
- अनुवाद का मुख्य भाग Markdown और नोटबुक संभालता है; विज़न पाइपलाइन छवियों से पाठ निकालती है, जब `-img` का उपयोग किया जाता है।
- आउटपुट व्यवस्थित किए जाते हैं `translations/<lang>/` पाठ के लिए `translated_images/` और छवियों के लिए, मूल संरचना को बनाए रखते हुए।

### प्रमुख तकनीकें और फ़्रेमवर्क

- Python 3.11–3.14, पैकेजिंग के लिए Poetry
- CLI: `click`
- LLM/AI SDK: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- विज़न: Azure AI Vision, Document Intelligence Read या Azure OpenAI
- HTTP और डेटा: `httpx`, `pydantic`
- इमेजिंग: `pillow`, `opencv-python`, `matplotlib`
- टूलिंग: `pytest`, `black`, `ruff`

## सेटअप कमांड

### आवश्यकताएँ

- Python 3.11–3.14
- Azure सदस्यता (Azure AI सेवाओं के लिए वैकल्पिक)
- LLM के लिए इंटरनेट एक्सेस/विज़न API (उदाहरण के लिए, Azure OpenAI/OpenAI, Azure AI Vision)

### विकल्प A: Poetry (अनुशंसित)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### विकल्प B: pip/venv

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

## अंतिम उपयोगकर्ता के लिए उपयोग

### Docker (प्रकाशित इमेज)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

टिप्पणियाँ:
- डिफ़ॉल्ट एंट्री पॉइंट है `translate`इसे इससे बदलें `--entrypoint migrate-links` लिंक माइग्रेशन के लिए।
- बिना प्रमाणीकरण वाले डाउनलोड के लिए सुनिश्चित करें कि GHCR पैकेज की दृश्यता Public हो।

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### पर्यावरण कॉन्फ़िगरेशन

बनाएँ `.env` रिपॉज़िटरी के रूट में फ़ाइल और क्रेडेंशियल दें/अपने चुने हुए भाषा मॉडल के एंडपॉइंट और (वैकल्पिक रूप से) विज़न सेवा के लिए। प्रदाता-विशिष्ट सेटअप हेतु देखें `docs/azure-ai-setup.md`.

### आवश्यक पर्यावरण चर

कम-से-कम एक LLM प्रदाता कॉन्फ़िगर होना चाहिए। छवि-अनुवाद के लिए, विज़न प्रदाता कॉन्फ़िगर करें।

- Azure OpenAI (पाठ अनुवाद):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (पाठ अनुवाद का विकल्प):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (वैकल्पिक)
  - `OPENAI_CHAT_MODEL_ID` (OpenAI प्रदाता का उपयोग करते समय आवश्यक)
  - `OPENAI_BASE_URL` (वैकल्पिक; डिफ़ॉल्ट है `https://api.openai.com/v1`)

- उपयोग करते समय छवि-अनुवाद प्रदाता चुनें `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (डिफ़ॉल्ट) पहचान और अनुवाद, दोनों के लिए Azure OpenAI पर GPT-6.1 Terra का उपयोग करता है। इसके लिए छवि इनपुट, JSON मोड और कम तर्क-प्रयास की आवश्यकता होती है। इस मोड में अलग OCR क्रेडेंशियल न दें।
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` Document Intelligence Read चुनता है (`2024-11-30`)। केवल स्पष्ट रूप से चुना गया `azure_computer_vision` पुराने Image Analysis का उपयोग करता है।
  - `AZURE_AI_SERVICE_API_KEY` (बेहतर) या पुराना `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

उदाहरण `.env` स्निपेट:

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

टिप्पणियाँ:

- टूल उपलब्ध LLM प्रदाता का स्वतः पता लगाता है; Azure OpenAI या OpenAI में से किसी एक को कॉन्फ़िगर करें।
- अलग OCR के लिए दोनों आवश्यक हैं `AZURE_AI_SERVICE_API_KEY` और `AZURE_AI_SERVICE_ENDPOINT`.
- आवश्यक चर मौजूद न होने पर CLI स्पष्ट त्रुटि देगा।

## विकास कार्यप्रवाह

- स्रोत कोड यहाँ है `src/co_op_translator`; परीक्षण यहाँ हैं `tests/`.
- मुख्य CLI (एंट्री पॉइंट के ज़रिए इंस्टॉल किए गए):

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

अतिरिक्त उपयोग दस्तावेज़ यहाँ देखें `docs/`.

## परीक्षण निर्देश

रिपॉज़िटरी के रूट से परीक्षण चलाएँ। कुछ परीक्षणों के लिए API क्रेडेंशियल की आवश्यकता हो सकती है; ज़रूरत पड़ने पर उन्हें छोड़ दें।

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

वैकल्पिक कवरेज (के लिए आवश्यक है `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## कोड शैली संबंधी दिशानिर्देश

- फ़ॉर्मैटर: Black (में कॉन्फ़िगर किया गया `pyproject.toml`, पंक्ति की लंबाई 88)
- लिंटर: Ruff (में कॉन्फ़िगर किया गया `pyproject.toml`, पंक्ति की लंबाई 120)
- टाइप जाँच: mypy (कॉन्फ़िगरेशन मौजूद है; इंस्टॉल होने पर सक्षम करें)

कमांड:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Python स्रोतों को यहाँ व्यवस्थित करें `src/`, परीक्षणों को यहाँ `tests/`, और पैकेज नेमस्पेस के भीतर स्पष्ट इम्पोर्ट को प्राथमिकता दें (`co_op_translator.*`).

## बिल्ड और परिनियोजन

बिल्ड आर्टिफ़ैक्ट यहाँ प्रकाशित किए जाते हैं `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

GitHub Actions के ज़रिए स्वचालन समर्थित है; देखें:

- `docs/github-actions.md`

### कंटेनर इमेज (GHCR)

- आधिकारिक इमेज: `ghcr.io/azure/co-op-translator:<tag>`
- टैग: `latest` (main पर)सिमेंटिक टैग, जैसे `vX.Y.Z`, और एक `sha` टैग
- मल्टी-आर्किटेक्चर: `linux/amd64, linux/arm64` Buildx के ज़रिए समर्थित
- Dockerfile पैटर्न: बिल्डर में निर्भरता व्हील बनाएँ (के साथ `build-essential` और `python3-dev`) रनटाइम में स्थानीय व्हीलहाउस से इंस्टॉल करें (`pip install --no-index --find-links=/wheels`)
- वर्कफ़्लो: `.github/workflows/docker-publish.yml` GHCR पर बिल्ड और पुश करता है

## सुरक्षा संबंधी विचार

- API कुंजियाँ और एंडपॉइंट यहाँ रखें `.env` या अपने CI सीक्रेट स्टोर में; सीक्रेट कभी कमिट न करें।
- छवि-अनुवाद के लिए, चुने गए विज़न प्रदाता के क्रेडेंशियल इस्तेमाल करें।
- प्रदाता कोटा की पुष्टि करें/बड़े अनुवाद बैच चलाते समय दर सीमाओं की भी जाँच करें।

## पुल रिक्वेस्ट दिशानिर्देश

### सबमिट करने से पहले

1. **अपने बदलावों का परीक्षण करें:**
   - प्रभावित नोटबुक को शुरू से अंत तक चलाएँ
   - सत्यापित करें कि सभी सेल बिना त्रुटियों के चलते हैं
   - जाँचें कि आउटपुट उपयुक्त हैं

2. **दस्तावेज़ीकरण अपडेट:**
   - अपडेट करें `README.md` यदि नई अवधारणाएँ जोड़ रहे हों
   - जटिल कोड के लिए नोटबुक में टिप्पणियाँ जोड़ें
   - सुनिश्चित करें कि Markdown सेल अपना उद्देश्य स्पष्ट करते हैं

3. **फ़ाइल में बदलाव:**
   - कमिट करने से बचें `.env` फ़ाइलें (इस्तेमाल करें `.env.example`)
   - कमिट न करें `venv/` या `__pycache__/` डायरेक्टरी
   - जब नोटबुक आउटपुट अवधारणाएँ समझाने में मदद करें, तो उन्हें बनाए रखें
   - अस्थायी फ़ाइलें और बैकअप नोटबुक हटाएँ (`*-backup.ipynb`)

4. **शैली और फ़ॉर्मैटिंग:**
   - शैली और फ़ॉर्मैटिंग संबंधी दिशानिर्देशों का पालन करें
   - चलाएँ `poetry run black .` और `poetry run ruff check .` शैली तथा फ़ॉर्मैटिंग संबंधी समस्याएँ जाँचने के लिए

5. **जोड़ें/परीक्षण और CLI सहायता अपडेट करें:**
   - व्यवहार बदलते समय परीक्षण जोड़ें या अपडेट करें
   - बदलावों के अनुरूप CLI सहायता बनाए रखें


### कमिट संदेश और मर्ज रणनीति

हम डिफ़ॉल्ट रूप से Squash and Merge का उपयोग करते हैं। अंतिम squash कमिट संदेश का प्रारूप यह होना चाहिए:

```bash
<type>: <description> (#<PR number>)
```

अनुमत प्रकार:
- `Docs` — दस्तावेज़ीकरण अपडेट
- `Build` — बिल्ड सिस्टम, निर्भरताएँ, कॉन्फ़िगरेशन/CI
- `Core` — मुख्य कार्यक्षमता और सुविधाएँ (उदाहरण के लिए, `src/co_op_translator/core`)

उदाहरण:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

टिप्पणियाँ:
- PR शीर्षकों में अक्सर लेबल के आधार पर अपने-आप उपसर्ग जुड़ जाता है; जाँचें कि बनाया गया उपसर्ग सही है।

### PR शीर्षक का प्रारूप

स्पष्ट और संक्षिप्त शीर्षक इस्तेमाल करें। अंतिम squash कमिट जैसी ही संरचना को प्राथमिकता दें:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## डीबगिंग और समस्या निवारण

- आम समस्याएँ और समाधान: `docs/troubleshooting.md`
- समर्थित भाषाएँ और टिप्पणियाँ (फ़ॉन्ट सहित/ज्ञात समस्याएँ): `docs/supported-languages.md`
- नोटबुक में लिंक संबंधी समस्याओं के लिए, दोबारा चलाएँ: `migrate-links -l "all" -y`

## एजेंट के लिए टिप्पणियाँ

- पुनरुत्पादित किए जा सकने वाले वातावरण के लिए Poetry को प्राथमिकता दें; अन्यथा उपयोग करें `requirements.txt`.
- CI में CLI चलाते समय, आवश्यक सीक्रेट पर्यावरण चर या `.env` इंजेक्शन के ज़रिए दें।
- मोनोरेपो उपभोक्ताओं के लिए, यह रिपॉज़िटरी एक स्वतंत्र पैकेज की तरह काम करती है; सब-पैकेजों के बीच समन्वय की आवश्यकता नहीं है।

- मल्टी-आर्किटेक्चर मार्गदर्शन: बनाए रखें `linux/arm64` जब ARM उपयोगकर्ता (Apple Silicon/ARM सर्वर) लक्षित हों; अन्यथा `linux/amd64` सादगी के लिए केवल इतना स्वीकार्य है।
- कंटेनर का उपयोग पसंद करने वाले उपयोगकर्ताओं को Docker Quick Start पर भेजें `README.md` ; उद्धरण चिह्नों के अंतर के कारण Bash और PowerShell, दोनों के संस्करण शामिल करें।
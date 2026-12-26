# AGENTS.md

## परियोजनाको परिचय

Co‑op Translator Python कमान्ड-लाइन उपकरण र GitHub Actions कार्यप्रवाह हो, जसले Markdown फाइलहरू, Jupyter नोटबुकहरू र छविमा भएको पाठलाई धेरै भाषामा अनुवाद गर्छ। यसले आउटपुटहरूलाई भाषा-विशिष्ट फोल्डरहरूमा व्यवस्थित गर्छ र अनुवादहरूलाई स्रोत सामग्रीसँग सिङ्क्रोनाइज राख्छ। यो परियोजना Poetry द्वारा व्यवस्थापन गरिने लाइब्रेरीका रूपमा संरचित छ र यसमा CLI प्रवेश-बिन्दुहरू छन्।

### आर्किटेक्चरको अवलोकन

- CLI प्रवेश-बिन्दुहरू (`translate`, `migrate-links`, `evaluate`) अनुवाद, लिङ्क स्थानान्तरण र मूल्याङ्कन कार्यप्रवाहहरूमा पठाउने एकीकृत CLI चलाउनुहोस्।
- कन्फिगरेसन लोडरले `.env` पढ्छ र LLM प्रदायक स्वतः पहिचान गर्छ (Azure OpenAI वा OpenAI) र, अनुरोध गरिएको भए, कन्फिगर गरिएको छवि अनुवाद प्रदायक पनि पहिचान गर्छ।
- अनुवादको मुख्य भागले Markdown र नोटबुकहरू सम्हाल्छ; प्रयोग गर्दा भिजन पाइपलाइनले छविहरूबाट पाठ निकाल्छ `-img` प्रयोग गरिन्छ।
- आउटपुटहरू यसरी व्यवस्थित गरिन्छन् `translations/<lang>/` पाठका लागि र `translated_images/` छविहरूका लागि, मूल संरचना जोगाउँदै।

### मुख्य प्रविधि र फ्रेमवर्कहरू

- प्याकेजिङका लागि Python 3.11–3.14, Poetry
- CLI: `click`
- LLM/AI SDK हरू: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- भिजन: Azure AI Vision, Document Intelligence Read, वा Azure OpenAI
- HTTP र डेटा: `httpx`, `pydantic`
- छवि प्रशोधन: `pillow`, `opencv-python`, `matplotlib`
- उपकरणहरू: `pytest`, `black`, `ruff`

## सेटअप कमान्डहरू

### पूर्वापेक्षाहरू

- Python 3.11–3.14
- Azure सदस्यता (Azure AI सेवाहरूका लागि वैकल्पिक)
- LLM का लागि इन्टरनेट पहुँच/भिजन API हरू (जस्तै, Azure OpenAI/OpenAI, Azure AI Vision)

### विकल्प A: Poetry (सिफारिस गरिएको)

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

## अन्तिम प्रयोगकर्ताका लागि प्रयोग

### Docker (प्रकाशित छवि)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

टिप्पणीहरू:
- पूर्वनिर्धारित प्रवेश-बिन्दु हो `translate`। यसलाई ओभरराइड गर्न प्रयोग गर्नुहोस् `--entrypoint migrate-links` लिङ्क स्थानान्तरणका लागि।
- गुमनाम रूपमा पुल गर्न सकिने गरी GHCR प्याकेजको दृश्यता Public छ भन्ने सुनिश्चित गर्नुहोस्।

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### वातावरण कन्फिगरेसन

एउटा `.env` फाइल रिपोजिटरीको मूल फोल्डरमा सिर्जना गर्नुहोस् र प्रमाणपत्रहरू दिनुहोस्/आफूले रोजेको भाषा मोडेलका लागि अन्तबिन्दुहरू र (वैकल्पिक रूपमा) भिजन सेवाका लागि। प्रदायक-विशिष्ट सेटअप हेर्नुहोस् `docs/azure-ai-setup.md`.

### आवश्यक वातावरणीय चरहरू

कम्तीमा एउटा LLM प्रदायक कन्फिगर हुनुपर्छ। छवि अनुवादका लागि भिजन प्रदायक कन्फिगर गर्नुहोस्।

- Azure OpenAI (पाठ अनुवाद):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (पाठ अनुवादको विकल्प):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (वैकल्पिक)
  - `OPENAI_CHAT_MODEL_ID` (OpenAI प्रदायक प्रयोग गर्दा आवश्यक)
  - `OPENAI_BASE_URL` (वैकल्पिक; पूर्वनिर्धारित रूपमा प्रयोग हुन्छ `https://api.openai.com/v1`)

- प्रयोग गर्दा छवि अनुवाद प्रदायक छान्नुहोस् `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (पूर्वनिर्धारित) Azure OpenAI मा GPT-6.1 Terra प्रयोग गरी पहिचान र अनुवाद दुवै गर्छ। यसका लागि छवि इनपुट, JSON मोड र कम reasoning effort आवश्यक हुन्छ। यो मोडमा छुट्टै OCR प्रमाणपत्रहरू नदिनुहोस्।
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` Document Intelligence Read चयन गर्छ (`2024-11-30`)। स्पष्ट रूपमा `azure_computer_vision` ले अब प्रयोग नगरिने Image Analysis प्रयोग गर्छ।
  - `AZURE_AI_SERVICE_API_KEY` (प्राथमिकतामा राखिएको) वा पुरानो `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

उदाहरण `.env` कोड अंश:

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

टिप्पणीहरू:

- उपकरणले उपलब्ध LLM प्रदायक स्वतः पहिचान गर्छ; Azure OpenAI वा OpenAI मध्ये कुनै एक कन्फिगर गर्नुहोस्।
- छुट्टै OCR का लागि दुवै आवश्यक छन् `AZURE_AI_SERVICE_API_KEY` र `AZURE_AI_SERVICE_ENDPOINT`.
- आवश्यक चरहरू नभएमा CLI ले स्पष्ट त्रुटि देखाउनेछ।

## विकास कार्यप्रवाह

- स्रोत कोड यहाँ छ `src/co_op_translator`; परीक्षणहरू यहाँ छन् `tests/`.
- मुख्य CLI हरू (प्रवेश-बिन्दुहरूद्वारा स्थापना गरिन्छन्):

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

थप प्रयोगसम्बन्धी कागजातहरू यहाँ हेर्नुहोस् `docs/`.

## परीक्षणसम्बन्धी निर्देशनहरू

रिपोजिटरीको मूल फोल्डरबाट परीक्षण चलाउनुहोस्। केही परीक्षणका लागि API प्रमाणपत्रहरू आवश्यक पर्न सक्छन्; आवश्यक परे ती परीक्षणहरू छोड्नुहोस्।

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

वैकल्पिक coverage (का लागि आवश्यक हुन्छ `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## कोड शैलीसम्बन्धी निर्देशिका

- फर्म्याटर: Black (मा कन्फिगर गरिएको `pyproject.toml`, पङ्क्तिको लम्बाइ 88)
- लिन्टर: Ruff (मा कन्फिगर गरिएको `pyproject.toml`, पङ्क्तिको लम्बाइ 120)
- प्रकार जाँच: mypy (कन्फिगरेसन उपलब्ध छ; स्थापना गरिएको भए सक्षम गर्नुहोस्)

कमान्डहरू:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Python स्रोतहरू यहाँ व्यवस्थित गर्नुहोस् `src/`, परीक्षणहरू यहाँ `tests/`र प्याकेज नेमस्पेसभित्र स्पष्ट आयातलाई प्राथमिकता दिनुहोस् (`co_op_translator.*`).

## निर्माण र परिनियोजन

निर्माण सामग्रीहरू यहाँ प्रकाशित गरिन्छन् `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

GitHub Actions मार्फत स्वचालन समर्थित छ; हेर्नुहोस्:

- `docs/github-actions.md`

### कन्टेनर छवि (GHCR)

- आधिकारिक छवि: `ghcr.io/azure/co-op-translator:<tag>`
- ट्यागहरू: `latest` (main मा)जस्ता semantic ट्यागहरू `vX.Y.Z`र एउटा `sha` ट्याग
- बहु-आर्किटेक्चर: `linux/amd64, linux/arm64` Buildx मार्फत समर्थित
- Dockerfile ढाँचा: builder मा निर्भरता wheel हरू निर्माण गर्नुहोस् (सहित `build-essential` र `python3-dev`) runtime मा स्थानीय wheelhouse बाट स्थापना गर्नुहोस् (`pip install --no-index --find-links=/wheels`)
- कार्यप्रवाह: `.github/workflows/docker-publish.yml` GHCR मा निर्माण गर्छ र पुश गर्छ

## सुरक्षा विचारहरू

- API कुञ्जीहरू र अन्तबिन्दुहरू यहाँ राख्नुहोस् `.env` वा आफ्नो CI गोप्य सामग्री भण्डारमा राख्नुहोस्; गोप्य सामग्री कहिल्यै कमिट नगर्नुहोस्।
- छवि अनुवादका लागि चयन गरिएको भिजन प्रदायकका प्रमाणपत्रहरू प्रयोग गर्नुहोस्।
- प्रदायकका कोटा जाँच्नुहोस्/ठूला अनुवाद ब्याच चलाउँदा अनुरोध दरका सीमाहरू जाँच्नुहोस्।

## पुल अनुरोधसम्बन्धी निर्देशिका

### पेश गर्नुअघि

1. **आफ्ना परिवर्तनहरू परीक्षण गर्नुहोस्:**
   - सम्बन्धित नोटबुकहरू पूरा चलाउनुहोस्
   - सबै सेल त्रुटिविना चलेको पुष्टि गर्नुहोस्
   - आउटपुटहरू उपयुक्त छन् कि छैनन् जाँच्नुहोस्

2. **कागजात अद्यावधिकहरू:**
   - अद्यावधिक गर्नुहोस् `README.md` नयाँ अवधारणा थप्दा
   - जटिल कोडका लागि नोटबुकमा टिप्पणीहरू थप्नुहोस्
   - Markdown सेलहरूले उद्देश्य स्पष्ट पारेका छन् भन्ने सुनिश्चित गर्नुहोस्

3. **फाइल परिवर्तनहरू:**
   - कमिट नगर्नुहोस् `.env` फाइलहरू (प्रयोग गर्नुहोस् `.env.example`)
   - कमिट नगर्नुहोस् `venv/` वा `__pycache__/` डाइरेक्टरीहरू
   - अवधारणा देखाउन उपयोगी भए नोटबुक आउटपुटहरू राख्नुहोस्
   - अस्थायी फाइलहरू र ब्याकअप नोटबुकहरू हटाउनुहोस् (`*-backup.ipynb`)

4. **शैली र फर्म्याटिङ:**
   - शैली र फर्म्याटिङसम्बन्धी निर्देशिकाहरू पालना गर्नुहोस्
   - चलाउनुहोस् `poetry run black .` र `poetry run ruff check .` शैली र फर्म्याटिङका समस्या जाँच्न

5. **थप्नुहोस्/परीक्षणहरू र CLI मद्दत अद्यावधिक गर्नुहोस्:**
   - व्यवहार परिवर्तन गर्दा परीक्षणहरू थप्नुहोस् वा अद्यावधिक गर्नुहोस्
   - CLI मद्दतलाई परिवर्तनहरूसँग मिल्दो राख्नुहोस्


### कमिट सन्देश र मर्ज रणनीति

हामी पूर्वनिर्धारित रूपमा Squash and Merge प्रयोग गर्छौँ। अन्तिम squash कमिट सन्देश यस ढाँचाअनुसार हुनुपर्छ:

```bash
<type>: <description> (#<PR number>)
```

अनुमत प्रकारहरू:
- `Docs` — कागजात अद्यावधिकहरू
- `Build` — निर्माण प्रणाली, निर्भरताहरू, कन्फिगरेसन/CI
- `Core` — मुख्य कार्यक्षमता र सुविधाहरू (जस्तै, `src/co_op_translator/core`)

उदाहरणहरू:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

टिप्पणीहरू:
- लेबलका आधारमा PR शीर्षकहरूमा प्रायः स्वतः उपसर्ग थपिन्छ; बनेको उपसर्ग सही छ भनी जाँच्नुहोस्।

### PR शीर्षकको ढाँचा

स्पष्ट र संक्षिप्त शीर्षकहरू प्रयोग गर्नुहोस्। अन्तिम squash कमिटकै संरचनालाई प्राथमिकता दिनुहोस्:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## डिबगिङ र समस्या निवारण

- सामान्य समस्या र समाधानहरू: `docs/troubleshooting.md`
- समर्थित भाषाहरू र टिप्पणीहरू (फन्टहरूसहित/ज्ञात समस्याहरू): `docs/supported-languages.md`
- नोटबुकमा लिङ्कसम्बन्धी समस्या आएमा फेरि चलाउनुहोस्: `migrate-links -l "all" -y`

## एजेन्टहरूका लागि टिप्पणीहरू

- पुनरुत्पादन गर्न मिल्ने वातावरणका लागि Poetry प्रयोग गर्नुहोस्; अन्यथा प्रयोग गर्नुहोस् `requirements.txt`.
- CI मा CLI चलाउँदा आवश्यक गोप्य सामग्री वातावरणीय चरहरू वा `.env` इन्जेक्सनमार्फत उपलब्ध गराउनुहोस्।
- मोनोरेपो प्रयोगकर्ताहरूका लागि, यो रिपोजिटरी स्वतन्त्र प्याकेजका रूपमा काम गर्छ; उप-प्याकेजहरूबीच समन्वय आवश्यक छैन।

- बहु-आर्किटेक्चरसम्बन्धी निर्देशन: `linux/arm64` ARM प्रयोगकर्ताहरू (Apple Silicon/ARM सर्भरहरू) लक्षित छन् भने राख्नुहोस्; अन्यथा `linux/amd64` सरलताका लागि मात्र पर्याप्त हुन्छ।
- कन्टेनर प्रयोग गर्न चाहने प्रयोगकर्ताहरूलाई Docker Quick Start मा पठाउनुहोस् `README.md` ; उद्धरण चिह्नसम्बन्धी भिन्नताका कारण Bash र PowerShell दुवैका रूपहरू समावेश गर्नुहोस्।
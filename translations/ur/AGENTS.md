# AGENTS.md

## منصوبے کا جائزہ

Co-op Translator ایک Python کمانڈ لائن ٹول اور GitHub Actions ورک فلو ہے، جو Markdown فائلوں، Jupyter نوٹ بکس اور تصاویر کے متن کو متعدد زبانوں میں ترجمہ کرتا ہے۔ یہ نتائج کو زبان کے لحاظ سے مخصوص فولڈرز میں منظم کرتا ہے اور ترجموں کو ماخذ کے مواد کے ساتھ ہم آہنگ رکھتا ہے۔ یہ منصوبہ Poetry کے زیرِ انتظام لائبریری کے طور پر تشکیل دیا گیا ہے، جس میں CLI انٹری پوائنٹس شامل ہیں۔

### آرکیٹیکچر کا جائزہ

- CLI انٹری پوائنٹس (`translate`, `migrate-links`, `evaluate`) ایک متحد CLI کو چلائیں، جو ترجمے، لنکس کی منتقلی اور جانچ کے عمل کی طرف بھیجتا ہے۔
- ترتیبات لوڈر `.env` کو پڑھتا ہے اور خودکار طور پر LLM فراہم کنندہ کا پتا لگاتا ہے (Azure OpenAI یا OpenAI) اور، اگر درخواست کی جائے، تو ترتیب شدہ تصویری ترجمے کا فراہم کنندہ بھی۔
- ترجمے کا بنیادی نظام Markdown اور نوٹ بکس کو سنبھالتا ہے؛ بصری پائپ لائن تصاویر سے متن نکالتی ہے جب `-img` استعمال کیا جائے۔
- نتائج کو `translations/<lang>/` متن کے لیے `translated_images/` اور تصاویر کے لیے میں منظم کیا جاتا ہے، جبکہ اصل ساخت برقرار رہتی ہے۔

### اہم ٹیکنالوجیز اور فریم ورکس

- Python 3.11–3.14، پیکجنگ کے لیے Poetry
- CLI: `click`
- LLM/AI SDKs: Azure OpenAI، OpenAI، Semantic Kernel، Microsoft Agent Framework
- بصری نظام: Azure AI Vision، Document Intelligence Read، یا Azure OpenAI
- HTTP اور ڈیٹا: `httpx`, `pydantic`
- امیجنگ: `pillow`, `opencv-python`, `matplotlib`
- ٹولنگ: `pytest`, `black`, `ruff`

## سیٹ اپ کے کمانڈز

### پیشگی تقاضے

- Python 3.11–3.14
- Azure سبسکرپشن (Azure AI سروسز کے لیے اختیاری)
- LLM کے لیے انٹرنیٹ تک رسائی/Vision APIs (مثلاً Azure OpenAI/OpenAI، Azure AI Vision)

### آپشن A: Poetry (تجویز کردہ)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### آپشن B: pip/venv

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

## صارفین کے لیے استعمال

### Docker (شائع کردہ امیج)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

نوٹس:
- طے شدہ انٹری پوائنٹ `translate`۔ اسے `--entrypoint migrate-links` لنکس کی منتقلی کے لیے استعمال کریں۔
- یقینی بنائیں کہ GHCR پیکیج کی مرئیت Public ہو تاکہ کوئی بھی لاگ اِن کے بغیر اسے حاصل کر سکے۔

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### ماحولیاتی ترتیبات

ایک `.env` فائل ریپوزٹری کی جڑ میں بنائیں اور اسناد فراہم کریں/اپنے منتخب کردہ لینگویج ماڈل اور (اختیاری طور پر) ویژن سروس کے لیے اینڈ پوائنٹس۔ فراہم کنندہ کے لحاظ سے مخصوص سیٹ اپ کے لیے دیکھیں `docs/azure-ai-setup.md`.

### ماحولیاتی متغیرات جو درکار ہیں

کم از کم ایک LLM فراہم کنندہ ترتیب دیا جانا چاہیے۔ تصویری ترجمے کے لیے، ویژن فراہم کنندہ ترتیب دیں۔

- Azure OpenAI (متن کے ترجمے):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (متن کے ترجمے کا متبادل):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (اختیاری)
  - `OPENAI_CHAT_MODEL_ID` (OpenAI فراہم کنندہ استعمال کرتے وقت ضروری)
  - `OPENAI_BASE_URL` (اختیاری؛ طے شدہ قدر `https://api.openai.com/v1`)

- تصویری ترجمے کا فراہم کنندہ منتخب کریں، جب `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (طے شدہ) Azure OpenAI پر GPT-6.1 Terra کو شناخت اور ترجمے، دونوں کے لیے استعمال کرتا ہے۔ اس کے لیے تصویری اِن پٹ، JSON موڈ اور کم استدلالی کوشش درکار ہیں۔ اس موڈ میں الگ OCR اسناد شامل نہ کریں۔
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` Document Intelligence Read منتخب کرتا ہے (`2024-11-30`)۔ صرف واضح طور پر منتخب کردہ `azure_computer_vision` متروک Image Analysis استعمال کرتا ہے۔
  - `AZURE_AI_SERVICE_API_KEY` (ترجیحی) یا پرانا `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

مثال `.env` کا اقتباس:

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

نوٹس:

- یہ ٹول دستیاب LLM فراہم کنندہ کا خودکار پتا لگاتا ہے؛ Azure OpenAI یا OpenAI میں سے کسی ایک کو ترتیب دیں۔
- الگ OCR کے لیے دونوں `AZURE_AI_SERVICE_API_KEY` اور `AZURE_AI_SERVICE_ENDPOINT`.
- درکار ہیں۔ اگر ضروری متغیرات موجود نہ ہوں تو CLI واضح خرابی دکھائے گا۔

## ترقیاتی ورک فلو

- ماخذ کوڈ یہاں موجود ہے `src/co_op_translator`؛ ٹیسٹ یہاں `tests/`.
- بنیادی CLIs (انٹری پوائنٹس کے ذریعے نصب کیے جاتے ہیں):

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

استعمال کی اضافی دستاویزات یہاں دیکھیں `docs/`.

## ٹیسٹنگ کی ہدایات

ریپوزٹری کی جڑ سے ٹیسٹ چلائیں۔ بعض ٹیسٹوں کے لیے API اسناد درکار ہو سکتی ہیں؛ ضرورت پڑنے پر انہیں چھوڑ دیں۔

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

اختیاری کووریج (درکار ہے `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## کوڈ کے انداز سے متعلق رہنما اصول

- فارمیٹر: Black (میں ترتیب دیا گیا `pyproject.toml`، سطر کی لمبائی 88)
- لِنٹر: Ruff (میں ترتیب دیا گیا `pyproject.toml`، سطر کی لمبائی 120)
- ٹائپ چیکس: mypy (ترتیب موجود ہے؛ نصب ہو تو فعال کریں)

کمانڈز:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Python ماخذ کو یہاں منظم کریں `src/`، ٹیسٹس یہاں `tests/`، اور پیکیج کے نام کی جگہ میں واضح imports کو ترجیح دیں (`co_op_translator.*`).

## تعمیر اور تعیناتی

تعمیر کے آثار یہاں شائع کیے جاتے ہیں `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

GitHub Actions کے ذریعے خودکاری معاونت یافتہ ہے؛ دیکھیں:

- `docs/github-actions.md`

### کنٹینر امیج (GHCR)

- سرکاری امیج: `ghcr.io/azure/co-op-translator:<tag>`
- ٹیگز: `latest` (main پر)semantic ٹیگز جیسے `vX.Y.Z`، اور ایک `sha` ٹیگ
- متعدد آرکیٹیکچرز: `linux/amd64, linux/arm64` Buildx کے ذریعے معاونت یافتہ
- Dockerfile کا طریقۂ کار: بلڈر میں انحصارات کے وہیلز بنائیں (کے ساتھ `build-essential` اور `python3-dev`) رن ٹائم میں مقامی wheelhouse سے انسٹال کریں (`pip install --no-index --find-links=/wheels`)
- ورک فلو: `.github/workflows/docker-publish.yml` GHCR پر تعمیر اور پش کرتا ہے

## سیکیورٹی کے تحفظات

- API کیز اور اینڈ پوائنٹس یہاں رکھیں `.env` یا اپنے CI کے رازوں کے ذخیرے میں؛ رازوں کو کبھی commit نہ کریں۔
- تصویری ترجمے کے لیے، منتخب کردہ ویژن فراہم کنندہ کی اسناد استعمال کریں۔
- فراہم کنندہ کے کوٹے کی توثیق کریں/ترجمے کے بڑے بیچ چلاتے وقت شرح کی حدود کی بھی توثیق کریں۔

## پل ریکویسٹ کے رہنما اصول

### جمع کرانے سے پہلے

1. **اپنی تبدیلیوں کی جانچ کریں:**
   - متاثرہ نوٹ بکس کو مکمل طور پر چلائیں
   - تصدیق کریں کہ تمام سیلز بغیر خرابی کے چلتے ہیں
   - یقینی بنائیں کہ نتائج موزوں ہیں

2. **دستاویزات کی تازہ کاری:**
   - اپ ڈیٹ کریں `README.md` اگر نئے تصورات شامل کر رہے ہوں
   - پیچیدہ کوڈ کے لیے نوٹ بکس میں تبصرے شامل کریں
   - یقینی بنائیں کہ Markdown سیلز مقصد واضح کریں

3. **فائلوں میں تبدیلیاں:**
   - commit کرنے سے گریز کریں `.env` فائلوں کو (استعمال کریں `.env.example`)
   - commit نہ کریں `venv/` یا `__pycache__/` ڈائریکٹریز کو
   - جب نوٹ بک کے نتائج تصورات کی وضاحت کرتے ہوں تو انہیں برقرار رکھیں
   - عارضی فائلیں اور بیک اپ نوٹ بکس ہٹا دیں (`*-backup.ipynb`)

4. **انداز اور فارمیٹنگ:**
   - انداز اور فارمیٹنگ کے رہنما اصولوں پر عمل کریں
   - چلائیں `poetry run black .` اور `poetry run ruff check .` انداز اور فارمیٹنگ کے مسائل کی جانچ کے لیے

5. **شامل کریں/ٹیسٹس اور CLI مدد کو اپ ڈیٹ کریں:**
   - طرزِ عمل تبدیل کرتے وقت ٹیسٹس شامل کریں یا اپ ڈیٹ کریں
   - CLI مدد کو تبدیلیوں کے مطابق رکھیں


### کمیٹ پیغام اور مرج کی حکمتِ عملی

ہم طے شدہ طور پر Squash and Merge استعمال کرتے ہیں۔ حتمی squash commit پیغام کا فارمیٹ یہ ہونا چاہیے:

```bash
<type>: <description> (#<PR number>)
```

مجاز اقسام:
- `Docs` — دستاویزات کی تازہ کاریاں
- `Build` — تعمیر کا نظام، انحصارات، ترتیبات/CI
- `Core` — بنیادی فعالیت اور خصوصیات (مثلاً، `src/co_op_translator/core`)

مثالیں:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

نوٹس:
- PR کے عنوانات پر اکثر لیبلز کی بنیاد پر خودکار سابقہ لگ جاتا ہے؛ تصدیق کریں کہ تیار کردہ سابقہ درست ہے۔

### PR کے عنوان کا فارمیٹ

واضح اور مختصر عنوانات استعمال کریں۔ حتمی squash commit جیسی ساخت کو ترجیح دیں:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## ڈیبگنگ اور مسائل کا ازالہ

- عام مسائل اور ان کے حل: `docs/troubleshooting.md`
- معاونت یافتہ زبانیں اور نوٹس (بشمول فونٹس/معلوم مسائل): `docs/supported-languages.md`
- نوٹ بکس میں لنکس کے مسائل کے لیے، دوبارہ چلائیں: `migrate-links -l "all" -y`

## ایجنٹس کے لیے نوٹس

- قابلِ تکرار ماحول کے لیے Poetry کو ترجیح دیں؛ بصورتِ دیگر استعمال کریں `requirements.txt`.
- CI میں CLIs چلاتے وقت، ضروری راز ماحولیاتی متغیرات کے ذریعے فراہم کریں یا `.env` انجیکشن۔
- مونو ریپو استعمال کرنے والوں کے لیے، یہ ریپو ایک خودمختار پیکیج کے طور پر کام کرتا ہے؛ ذیلی پیکیجز کے درمیان ہم آہنگی درکار نہیں۔

- متعدد آرکیٹیکچرز کے لیے رہنمائی: برقرار رکھیں `linux/arm64` جب ARM صارفین (Apple Silicon/ARM سرورز) ہدف ہوں؛ بصورتِ دیگر `linux/amd64` سادگی کے لیے صرف کافی ہے۔
- صارفین کو Docker Quick Start کی طرف رہنمائی کریں `README.md` جب وہ کنٹینر استعمال کرنا پسند کریں؛ اقتباس کے فرق کے باعث Bash اور PowerShell دونوں صورتیں شامل کریں۔
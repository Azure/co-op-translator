# AGENTS.md

## প্রকল্পের সারসংক্ষেপ

Co‑op Translator হলো একটি Python কমান্ড-লাইন টুল এবং GitHub Actions ওয়ার্কফ্লো, যা Markdown ফাইল, Jupyter নোটবুক এবং ছবির লেখা একাধিক ভাষায় অনুবাদ করে। এটি ভাষাভিত্তিক ফোল্ডারে আউটপুট সাজায় এবং অনুবাদগুলোকে উৎসের বিষয়বস্তুর সঙ্গে সামঞ্জস্যপূর্ণ রাখে। প্রকল্পটি Poetry-পরিচালিত লাইব্রেরি হিসেবে গঠিত, যার CLI এন্ট্রি পয়েন্ট রয়েছে।

### স্থাপত্যের সংক্ষিপ্ত বিবরণ

- CLI এন্ট্রি পয়েন্ট (`translate`, `migrate-links`, `evaluate`) একটি সমন্বিত CLI চালু করে, যা অনুবাদ, লিংক স্থানান্তর এবং মূল্যায়নের প্রক্রিয়াগুলো পরিচালনা করে।
- কনফিগারেশন লোডার পড়ে `.env` এবং স্বয়ংক্রিয়ভাবে LLM প্রদানকারী শনাক্ত করে (Azure OpenAI বা OpenAI) এবং অনুরোধ করা হলে কনফিগার করা ছবি অনুবাদ প্রদানকারীও শনাক্ত করে।
- অনুবাদ কোর Markdown ও নোটবুক নিয়ে কাজ করে; যখন `-img` ব্যবহার করা হয়, তখন ভিশন পাইপলাইন ছবি থেকে লেখা বের করে।
- আউটপুটগুলো সাজানো হয় `translations/<lang>/` লেখার জন্য এবং `translated_images/` ছবির জন্য, মূল কাঠামো অক্ষুণ্ণ রেখে।

### প্রধান প্রযুক্তি ও ফ্রেমওয়ার্ক

- Python 3.11–3.14, প্যাকেজিংয়ের জন্য Poetry
- CLI: `click`
- LLM/AI SDK: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- ভিশন: Azure AI Vision, Document Intelligence Read, অথবা Azure OpenAI
- HTTP ও ডেটা: `httpx`, `pydantic`
- ইমেজিং: `pillow`, `opencv-python`, `matplotlib`
- টুলিং: `pytest`, `black`, `ruff`

## সেটআপ কমান্ড

### পূর্বশর্ত

- Python 3.11–3.14
- Azure সাবস্ক্রিপশন (Azure AI পরিষেবার জন্য ঐচ্ছিক)
- LLM-এর জন্য ইন্টারনেট সংযোগ/ভিশন API (যেমন, Azure OpenAI/OpenAI, Azure AI Vision)

### বিকল্প A: Poetry (প্রস্তাবিত)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### বিকল্প B: pip/venv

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

## শেষ ব্যবহারকারীর ব্যবহার

### Docker (প্রকাশিত ইমেজ)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

দ্রষ্টব্য:
- ডিফল্ট এন্ট্রি পয়েন্ট হলো `translate`এটি দিয়ে ওভাররাইড করুন `--entrypoint migrate-links` লিংক স্থানান্তরের জন্য।
- নাম প্রকাশ না করে পুল করার জন্য GHCR প্যাকেজের দৃশ্যমানতা Public আছে কি না নিশ্চিত করুন।

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### পরিবেশ কনফিগারেশন

একটি `.env` ফাইল রিপোজিটরির রুটে তৈরি করুন এবং পরিচয়পত্র দিন/আপনার নির্বাচিত ভাষা মডেলের এন্ডপয়েন্ট এবং (ঐচ্ছিকভাবে) ভিশন পরিষেবার জন্য। প্রদানকারী-নির্দিষ্ট সেটআপের জন্য দেখুন `docs/azure-ai-setup.md`.

### প্রয়োজনীয় পরিবেশ ভেরিয়েবল

অন্তত একটি LLM প্রদানকারী কনফিগার করতে হবে। ছবি অনুবাদের জন্য একটি ভিশন প্রদানকারী কনফিগার করুন।

- Azure OpenAI (লেখা অনুবাদ):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (লেখা অনুবাদের বিকল্প):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (ঐচ্ছিক)
  - `OPENAI_CHAT_MODEL_ID` (OpenAI প্রদানকারী ব্যবহার করলে প্রয়োজনীয়)
  - `OPENAI_BASE_URL` (ঐচ্ছিক; ডিফল্ট হলো `https://api.openai.com/v1`)

- ব্যবহারের সময় একটি ছবি অনুবাদ প্রদানকারী নির্বাচন করুন `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (ডিফল্ট) Azure OpenAI-তে GPT-6.1 Terra ব্যবহার করে শনাক্তকরণ ও অনুবাদ—দুটিই করা হয়। এর জন্য ছবির ইনপুট, JSON মোড এবং কম reasoning effort প্রয়োজন। এই মোডে আলাদা OCR পরিচয়পত্র দেওয়ার দরকার নেই।
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` Document Intelligence Read নির্বাচন করে (`2024-11-30`)শুধু স্পষ্টভাবে `azure_computer_vision` অপ্রচলিত Image Analysis ব্যবহার করে।
  - `AZURE_AI_SERVICE_API_KEY` (পছন্দনীয়) অথবা পুরোনো `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

উদাহরণ `.env` স্নিপেট:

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

দ্রষ্টব্য:

- টুলটি উপলভ্য LLM প্রদানকারী স্বয়ংক্রিয়ভাবে শনাক্ত করে; Azure OpenAI অথবা OpenAI—যেকোনো একটি কনফিগার করুন।
- আলাদা OCR-এর জন্য দুটিই প্রয়োজন `AZURE_AI_SERVICE_API_KEY` এবং `AZURE_AI_SERVICE_ENDPOINT`.
- প্রয়োজনীয় ভেরিয়েবল অনুপস্থিত থাকলে CLI স্পষ্ট ত্রুটি দেখাবে।

## উন্নয়ন কার্যপ্রবাহ

- সোর্স কোড রয়েছে `src/co_op_translator`-এর অধীনে; টেস্ট রয়েছে `tests/`.
- প্রধান CLI (এন্ট্রি পয়েন্টের মাধ্যমে ইনস্টল করা হয়):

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

অতিরিক্ত ব্যবহারের নথি দেখুন `docs/`.

## পরীক্ষার নির্দেশাবলি

রিপোজিটরির রুট থেকে টেস্ট চালান। কিছু টেস্টের জন্য API পরিচয়পত্র লাগতে পারে; প্রয়োজনে সেগুলো এড়িয়ে যান।

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

ঐচ্ছিক কভারেজ (প্রয়োজন `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## কোড স্টাইল নির্দেশিকা

- ফরম্যাটার: Black (এতে কনফিগার করা হয়েছে `pyproject.toml`, লাইনের দৈর্ঘ্য ৮৮)
- লিন্টার: Ruff (এতে কনফিগার করা হয়েছে `pyproject.toml`, লাইনের দৈর্ঘ্য ১২০)
- টাইপ পরীক্ষা: mypy (কনফিগারেশন রয়েছে; ইনস্টল করা থাকলে চালু করুন)

কমান্ড:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Python সোর্স সাজান `src/`-এর অধীনে, টেস্ট সাজান `tests/`-এর অধীনে এবং প্যাকেজ নেমস্পেসের মধ্যে স্পষ্ট import-কে অগ্রাধিকার দিন (`co_op_translator.*`).

## বিল্ড ও ডিপ্লয়মেন্ট

বিল্ড আর্টিফ্যাক্ট প্রকাশ করা হয় `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

GitHub Actions-এর মাধ্যমে স্বয়ংক্রিয়করণ সমর্থিত; দেখুন:

- `docs/github-actions.md`

### কনটেইনার ইমেজ (GHCR)

- অফিশিয়াল ইমেজ: `ghcr.io/azure/co-op-translator:<tag>`
- ট্যাগ: `latest` (main-এ)এর মতো সেম্যান্টিক ট্যাগ `vX.Y.Z`এবং একটি `sha` ট্যাগ
- মাল্টি-আর্কিটেকচার: `linux/amd64, linux/arm64` Buildx-এর মাধ্যমে সমর্থিত
- Dockerfile-এর ধরন: builder-এ নির্ভরতার wheel তৈরি করুন (ব্যবহার করে `build-essential` এবং `python3-dev`) runtime-এ স্থানীয় wheelhouse থেকে ইনস্টল করুন (`pip install --no-index --find-links=/wheels`)
- ওয়ার্কফ্লো: `.github/workflows/docker-publish.yml` GHCR-এ বিল্ড করে পুশ করে

## নিরাপত্তা বিবেচনা

- API কী এবং এন্ডপয়েন্ট রাখুন `.env` অথবা আপনার CI সিক্রেট স্টোরে; কখনোই সিক্রেট কমিট করবেন না।
- ছবি অনুবাদের জন্য নির্বাচিত ভিশন প্রদানকারীর পরিচয়পত্র ব্যবহার করুন।
- প্রদানকারীর কোটা যাচাই করুন/বড় অনুবাদ ব্যাচ চালানোর সময় রেট লিমিটও যাচাই করুন।

## পুল রিকোয়েস্ট নির্দেশিকা

### জমা দেওয়ার আগে

1. **আপনার পরিবর্তন পরীক্ষা করুন:**
   - প্রভাবিত নোটবুকগুলো সম্পূর্ণভাবে চালান
   - যাচাই করুন যে সব সেল ত্রুটি ছাড়াই চলে
   - আউটপুটগুলো উপযুক্ত কি না পরীক্ষা করুন

2. **ডকুমেন্টেশন হালনাগাদ:**
   - হালনাগাদ করুন `README.md` নতুন ধারণা যোগ করলে
   - জটিল কোডের জন্য নোটবুকে মন্তব্য যোগ করুন
   - Markdown সেলগুলোতে উদ্দেশ্য ব্যাখ্যা করা হয়েছে কি না নিশ্চিত করুন

3. **ফাইলের পরিবর্তন:**
   - কমিট করা এড়িয়ে চলুন `.env` ফাইল (ব্যবহার করুন `.env.example`)
   - কমিট করবেন না `venv/` অথবা `__pycache__/` ডিরেক্টরি
   - ধারণা বোঝাতে সহায়ক হলে নোটবুকের আউটপুট রেখে দিন
   - অস্থায়ী ফাইল ও ব্যাকআপ নোটবুক সরিয়ে ফেলুন (`*-backup.ipynb`)

4. **স্টাইল ও ফরম্যাটিং:**
   - স্টাইল ও ফরম্যাটিং নির্দেশিকা অনুসরণ করুন
   - চালান `poetry run black .` এবং `poetry run ruff check .` স্টাইল ও ফরম্যাটিংয়ের সমস্যা আছে কি না যাচাই করতে

5. **যোগ করুন/টেস্ট ও CLI সহায়তা হালনাগাদ করুন:**
   - আচরণ পরিবর্তন করলে টেস্ট যোগ করুন বা হালনাগাদ করুন
   - পরিবর্তনের সঙ্গে সামঞ্জস্য রেখে CLI সহায়তা রাখুন


### কমিট বার্তা ও মার্জ কৌশল

আমরা ডিফল্ট হিসেবে Squash and Merge ব্যবহার করি। চূড়ান্ত squash কমিট বার্তাটি নিচের ধরন অনুসরণ করবে:

```bash
<type>: <description> (#<PR number>)
```

অনুমোদিত ধরন:
- `Docs` — ডকুমেন্টেশনের হালনাগাদ
- `Build` — বিল্ড সিস্টেম, নির্ভরতা, কনফিগারেশন/CI
- `Core` — মূল কার্যকারিতা ও বৈশিষ্ট্য (যেমন, `src/co_op_translator/core`)

উদাহরণ:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

দ্রষ্টব্য:
- লেবেলের ভিত্তিতে PR শিরোনামে প্রায়ই স্বয়ংক্রিয়ভাবে উপসর্গ যোগ হয়; তৈরি হওয়া উপসর্গটি সঠিক কি না যাচাই করুন।

### PR শিরোনামের বিন্যাস

স্পষ্ট ও সংক্ষিপ্ত শিরোনাম ব্যবহার করুন। চূড়ান্ত squash কমিটের মতো একই কাঠামো পছন্দ করুন:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## ডিবাগিং ও সমস্যা সমাধান

- সাধারণ সমস্যা ও সমাধান: `docs/troubleshooting.md`
- সমর্থিত ভাষা ও নোট (ফন্টসহ/পরিচিত সমস্যা): `docs/supported-languages.md`
- নোটবুকের লিংক সমস্যা হলে আবার চালান: `migrate-links -l "all" -y`

## এজেন্টদের জন্য নোট

- পুনরুৎপাদনযোগ্য পরিবেশের জন্য Poetry-কে অগ্রাধিকার দিন; অন্যথায় ব্যবহার করুন `requirements.txt`.
- CI-তে CLI চালানোর সময় পরিবেশ ভেরিয়েবল বা `.env` ইনজেকশনের মাধ্যমে প্রয়োজনীয় সিক্রেট দিন।
- মনোরেপো ব্যবহারকারীদের জন্য, এই রিপোজিটরি স্বতন্ত্র প্যাকেজ হিসেবে কাজ করে; সাব-প্যাকেজগুলোর মধ্যে সমন্বয়ের প্রয়োজন নেই।

- মাল্টি-আর্কিটেকচার নির্দেশিকা: রাখুন `linux/arm64` যখন ARM ব্যবহারকারীরা (Apple Silicon/ARM সার্ভার) লক্ষ্য হয়; অন্যথায় `linux/amd64` সরলতার জন্য শুধু এটিই যথেষ্ট।
- যারা কনটেইনার ব্যবহার পছন্দ করেন, তাদের Docker Quick Start দেখান `README.md` উদ্ধৃতি চিহ্ন ব্যবহারের পার্থক্যের কারণে Bash ও PowerShell—দুই ধরনের উদাহরণই দিন।
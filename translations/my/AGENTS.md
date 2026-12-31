# AGENTS.md

## ပရောဂျက်အကျဉ်းချုပ်

Co‑op Translator သည် Markdown ဖိုင်များ၊ Jupyter notebook များနှင့် ပုံများရှိ စာသားများကို ဘာသာစကားအများအပြားသို့ ဘာသာပြန်ပေးသည့် Python command-line tool နှင့် GitHub Actions workflow ဖြစ်သည်။ ၎င်းသည် ရလဒ်များကို ဘာသာစကားအလိုက် ဖိုင်တွဲများတွင် စုစည်းပြီး ဘာသာပြန်ချက်များကို မူရင်းအကြောင်းအရာနှင့် တစ်ပြိုင်တည်းဖြစ်နေစေသည်။ ပရောဂျက်ကို Poetry ဖြင့် စီမံထားသော library အဖြစ် ဖွဲ့စည်းထားပြီး CLI entry point များ ပါဝင်သည်။

### ဗိသုကာဒီဇိုင်း အကျဉ်းချုပ်

- CLI entry point များ (`translate`, `migrate-links`, `evaluate`) ဘာသာပြန်ခြင်း၊ လင့်ခ်ရွှေ့ပြောင်းခြင်းနှင့် အကဲဖြတ်ခြင်းလုပ်ငန်းစဉ်များကို စီမံပေးသည့် တစ်စုတစ်စည်းတည်းသော CLI ကို ခေါ်ယူပါ။
- ဖွဲ့စည်းမှုပုံစံကို ဖတ်ယူပြီး `.env` LLM ပံ့ပိုးပေးသူကို အလိုအလျောက် ရှာဖွေသတ်မှတ်သည် (Azure OpenAI သို့မဟုတ် OpenAI) တောင်းဆိုပါက သတ်မှတ်ထားသော ပုံဘာသာပြန်ပေးသည့် ပံ့ပိုးသူကိုလည်း ရှာဖွေသတ်မှတ်သည်။
- ဘာသာပြန်ခြင်းအဓိကအစိတ်အပိုင်းသည် Markdown နှင့် notebook များကို ကိုင်တွယ်သည်။ ထို့အပြင် `-img` ကို အသုံးပြုသည့်အခါ
- ရလဒ်များကို `translations/<lang>/` စာသားအတွက် `translated_images/` ပုံများအတွက် ဖိုင်တွဲများတွင် မူရင်းဖွဲ့စည်းပုံအတိုင်း စီစဉ်သိမ်းဆည်းသည်။

### အဓိကနည်းပညာများနှင့် framework များ

- Python 3.11–3.14၊ package ပြုလုပ်ရန် Poetry
- CLI: `click`
- LLM/AI SDK များ: Azure OpenAI၊ OpenAI၊ Semantic Kernel၊ Microsoft Agent Framework
- ပုံမြင်မှု: Azure AI Vision၊ Document Intelligence Read သို့မဟုတ် Azure OpenAI
- HTTP နှင့် ဒေတာ: `httpx`, `pydantic`
- ပုံရိပ်ဖော်ခြင်း: `pillow`, `opencv-python`, `matplotlib`
- ကိရိယာများ: `pytest`, `black`, `ruff`

## တပ်ဆင်မှုဆိုင်ရာ command များ

### ကြိုတင်လိုအပ်ချက်များ

- Python 3.11–3.14
- Azure subscription (Azure AI ဝန်ဆောင်မှုများအတွက် ရွေးချယ်နိုင်သည်)
- LLM/Vision API များအတွက် အင်တာနက်ချိတ်ဆက်မှု (ဥပမာ၊ Azure OpenAI/OpenAI၊ Azure AI Vision)

### ရွေးချယ်စရာ A: Poetry (အကြံပြုထားသည်)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### ရွေးချယ်စရာ B: pip/venv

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

## အသုံးပြုသူများအတွက် အသုံးပြုပုံ

### Docker (ထုတ်ဝေထားသော image)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

မှတ်ချက်များ:
- ပုံမှန် entrypoint သည် `translate`ဖြစ်သည်။ ၎င်းကို `--entrypoint migrate-links` လင့်ခ်ရွှေ့ပြောင်းခြင်းအတွက် အစားထိုးသတ်မှတ်ပါ။
- အမည်မဖော်ဘဲ pull လုပ်နိုင်ရန် GHCR package ကို Public အဖြစ် မြင်နိုင်ကြောင်း သေချာပါစေ။

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### ပတ်ဝန်းကျင်ဖွဲ့စည်းမှု

ဖန်တီးပါ `.env` repository ၏ root တွင် ဖိုင်တစ်ခုဖန်တီးပြီး အထောက်အထားအချက်အလက်များကို ထည့်ပေးပါ/သင်ရွေးချယ်ထားသော ဘာသာစကားမော်ဒယ်အတွက် endpoint များနှင့် (ရွေးချယ်နိုင်သော) ပုံမြင်မှုဝန်ဆောင်မှု။ ပံ့ပိုးသူအလိုက် တပ်ဆင်ပုံကို သိရှိရန် ကြည့်ပါ `docs/azure-ai-setup.md`.

### လိုအပ်သော ပတ်ဝန်းကျင် variable များ

အနည်းဆုံး LLM ပံ့ပိုးပေးသူတစ်ခုကို ပြင်ဆင်သတ်မှတ်ရမည်။ ပုံဘာသာပြန်ရန်အတွက် ပုံမြင်မှု ပံ့ပိုးပေးသူကို ပြင်ဆင်သတ်မှတ်ပါ။

- Azure OpenAI (စာသားဘာသာပြန်ခြင်း):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (စာသားဘာသာပြန်ခြင်းအတွက် အခြားရွေးချယ်စရာ):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (ရွေးချယ်နိုင်သည်)
  - `OPENAI_CHAT_MODEL_ID` (OpenAI ပံ့ပိုးပေးသူကို အသုံးပြုသည့်အခါ လိုအပ်သည်)
  - `OPENAI_BASE_URL` (ရွေးချယ်နိုင်သည်၊ ပုံမှန်တန်ဖိုးမှာ `https://api.openai.com/v1`)

- အသုံးပြုသည့်အခါ ပုံဘာသာပြန်ပေးသည့် ပံ့ပိုးသူကို ရွေးချယ်ပါ `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (ပုံမှန်) Azure OpenAI ပေါ်ရှိ GPT-6.1 Terra ကို စာသားသိမှတ်ခြင်းနှင့် ဘာသာပြန်ခြင်းနှစ်မျိုးစလုံးအတွက် အသုံးပြုသည်။ ၎င်းသည် ပုံထည့်သွင်းမှု၊ JSON mode နှင့် reasoning effort နည်းပါးမှုတို့ကို လိုအပ်သည်။ ဤ mode တွင် သီးခြား OCR အထောက်အထားအချက်အလက်များကို မထည့်ပါနှင့်။
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` Document Intelligence Read ကို ရွေးချယ်သည် (`2024-11-30`)ကိုသာ အတိအလင်း သတ်မှတ်ပါက `azure_computer_vision` ခေတ်မမီတော့သော Image Analysis ကို အသုံးပြုသည်။
  - `AZURE_AI_SERVICE_API_KEY` (ပိုမိုနှစ်သက်ဖွယ်) သို့မဟုတ် အဟောင်း `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

ဥပမာ `.env` အတိုအထွာ:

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

မှတ်ချက်များ:

- ကိရိယာသည် ရရှိနိုင်သော LLM ပံ့ပိုးပေးသူကို အလိုအလျောက် ရှာဖွေသတ်မှတ်သည်။ Azure OpenAI သို့မဟုတ် OpenAI တစ်ခုခုကို ပြင်ဆင်သတ်မှတ်ပါ။
- သီးခြား OCR အတွက် `AZURE_AI_SERVICE_API_KEY` နှင့် `AZURE_AI_SERVICE_ENDPOINT`.
- လိုအပ်သော variable များ ပျောက်နေပါက CLI သည် ရှင်းလင်းသော အမှားသတင်းကို ပြသမည်။

## ဖွံ့ဖြိုးတိုးတက်ရေး လုပ်ငန်းစဉ်

- မူရင်းကုဒ်ကို အောက်တွင် ထားရှိသည် `src/co_op_translator`; စမ်းသပ်မှုများကို အောက်တွင် ထားရှိသည် `tests/`.
- အဓိက CLI များ (entry point များမှတစ်ဆင့် ထည့်သွင်းထားသည်):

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

အသုံးပြုပုံဆိုင်ရာ အခြားစာရွက်စာတမ်းများကို ကြည့်ပါ `docs/`.

## စမ်းသပ်မှု လုပ်ဆောင်ရန် ညွှန်ကြားချက်များ

repository ၏ root မှ စမ်းသပ်မှုများကို လုပ်ဆောင်ပါ။ အချို့စမ်းသပ်မှုများအတွက် API အထောက်အထားအချက်အလက် လိုအပ်နိုင်သည်။ လိုအပ်ပါက ထိုစမ်းသပ်မှုများကို ကျော်ပါ။

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

ရွေးချယ်နိုင်သော coverage (လိုအပ်သည် `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## ကုဒ်စတိုင် လမ်းညွှန်ချက်များ

- ဖော်မတ်ချကိရိယာ: Black (တွင် ပြင်ဆင်သတ်မှတ်ထားသည် `pyproject.toml`၊ စာကြောင်းအရှည် 88)
- Lint ကိရိယာ: Ruff (တွင် ပြင်ဆင်သတ်မှတ်ထားသည် `pyproject.toml`၊ စာကြောင်းအရှည် 120)
- အမျိုးအစားစစ်ဆေးခြင်း: mypy (ဖွဲ့စည်းမှုပုံစံ ရှိသည်; ထည့်သွင်းထားပါက ဖွင့်ပါ)

Command များ:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Python မူရင်းကုဒ်များကို အောက်တွင် စုစည်းပါ `src/`၊ စမ်းသပ်မှုများကို အောက်တွင် စုစည်းပါ `tests/`၊ package namespace အတွင်းတွင် တိကျပြတ်သားသော import များကို ဦးစားပေးပါ (`co_op_translator.*`).

## တည်ဆောက်ခြင်းနှင့် ဖြန့်ချိခြင်း

တည်ဆောက်ထားသော artifact များကို အောက်တွင် ထုတ်ဝေသည် `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

GitHub Actions မှတစ်ဆင့် အလိုအလျောက်လုပ်ဆောင်မှုကို ပံ့ပိုးထားသည်။ ကြည့်ရန်:

- `docs/github-actions.md`

### Container image (GHCR)

- တရားဝင် image: `ghcr.io/azure/co-op-translator:<tag>`
- Tag များ: `latest` (main ပေါ်တွင်)၊ semantic tag များဖြစ်သည့် `vX.Y.Z`နှင့် `sha` tag
- Multi-arch: `linux/amd64, linux/arm64` Buildx မှတစ်ဆင့် ပံ့ပိုးထားသည်
- Dockerfile ပုံစံ: builder အတွင်း dependency wheel များကို တည်ဆောက်ပါ (ဖြင့် `build-essential` နှင့် `python3-dev`) runtime အတွင်းရှိ local wheelhouse မှ ထည့်သွင်းပါ (`pip install --no-index --find-links=/wheels`)
- Workflow: `.github/workflows/docker-publish.yml` GHCR သို့ တည်ဆောက်ပြီး push လုပ်သည်

## လုံခြုံရေးဆိုင်ရာ ထည့်သွင်းစဉ်းစားချက်များ

- API key များနှင့် endpoint များကို `.env` သို့မဟုတ် CI secrets store တွင် ထားရှိပါ။ လျှို့ဝှက်အချက်အလက်များကို commit မလုပ်ပါနှင့်။
- ပုံဘာသာပြန်ခြင်းအတွက် ရွေးချယ်ထားသော ပုံမြင်မှု ပံ့ပိုးပေးသူ၏ အထောက်အထားအချက်အလက်များကို အသုံးပြုပါ။
- ပံ့ပိုးပေးသူ၏ quota များကို စစ်ဆေးပါ/ဘာသာပြန်မှုအများအပြားကို တစ်ပြိုင်နက်လုပ်ဆောင်သည့်အခါ rate limit များကို စစ်ဆေးပါ။

## Pull Request လမ်းညွှန်ချက်များ

### မတင်သွင်းမီ

1. **သင်၏ ပြောင်းလဲမှုများကို စမ်းသပ်ပါ:**
   - သက်ဆိုင်ရာ notebook များကို အစအဆုံး လုပ်ဆောင်ပါ
   - cell အားလုံးသည် အမှားမရှိဘဲ လုပ်ဆောင်ကြောင်း အတည်ပြုပါ
   - ရလဒ်များ သင့်လျော်ကြောင်း စစ်ဆေးပါ

2. **စာရွက်စာတမ်းများကို အပ်ဒိတ်လုပ်ခြင်း:**
   - အပ်ဒိတ်လုပ်ပါ `README.md` အယူအဆအသစ်များ ထည့်သွင်းပါက
   - ရှုပ်ထွေးသောကုဒ်အတွက် notebook များတွင် မှတ်ချက်များ ထည့်ပါ
   - Markdown cell များတွင် ရည်ရွယ်ချက်ကို ရှင်းပြထားကြောင်း သေချာပါစေ

3. **ဖိုင်ပြောင်းလဲမှုများ:**
   - commit လုပ်ခြင်းကို ရှောင်ပါ `.env` ဖိုင်များ (အသုံးပြုပါ `.env.example`)
   - commit မလုပ်ပါနှင့် `venv/` သို့မဟုတ် `__pycache__/` ဖိုင်တွဲများ
   - အယူအဆများကို ရှင်းလင်းပြသသည့်အခါ notebook ရလဒ်များကို ထားရှိပါ
   - ယာယီဖိုင်များနှင့် အရန် notebook များကို ဖယ်ရှားပါ (`*-backup.ipynb`)

4. **စတိုင်နှင့် ဖော်မတ်ချခြင်း:**
   - စတိုင်နှင့် ဖော်မတ်ချခြင်းဆိုင်ရာ လမ်းညွှန်ချက်များကို လိုက်နာပါ
   - လုပ်ဆောင်ပါ `poetry run black .` နှင့် `poetry run ruff check .` စတိုင်နှင့် ဖော်မတ်ချမှုဆိုင်ရာ ပြဿနာများကို စစ်ဆေးရန်

5. **ထည့်ပါ/စမ်းသပ်မှုများနှင့် CLI အကူအညီကို အပ်ဒိတ်လုပ်ပါ:**
   - လုပ်ဆောင်ပုံကို ပြောင်းလဲသည့်အခါ စမ်းသပ်မှုများကို ထည့်ပါ သို့မဟုတ် အပ်ဒိတ်လုပ်ပါ
   - CLI အကူအညီစာသားသည် ပြောင်းလဲမှုများနှင့် ကိုက်ညီနေစေပါ


### Commit message နှင့် merge နည်းဗျူဟာ

ပုံမှန်အားဖြင့် Squash and Merge ကို အသုံးပြုသည်။ နောက်ဆုံး squash commit message သည် အောက်ပါပုံစံကို လိုက်နာရမည်:

```bash
<type>: <description> (#<PR number>)
```

ခွင့်ပြုထားသော အမျိုးအစားများ:
- `Docs` — စာရွက်စာတမ်းများ အပ်ဒိတ်လုပ်ခြင်း
- `Build` — build စနစ်၊ dependency များ၊ ဖွဲ့စည်းမှုပုံစံ/CI
- `Core` — အဓိကလုပ်ဆောင်ချက်များနှင့် အင်္ဂါရပ်များ (ဥပမာ၊ `src/co_op_translator/core`)

ဥပမာများ:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

မှတ်ချက်များ:
- PR ခေါင်းစဉ်များကို label များအပေါ်မူတည်၍ အလိုအလျောက် prefix ထည့်လေ့ရှိသည်။ ဖန်တီးထားသော prefix မှန်ကန်ကြောင်း စစ်ဆေးပါ။

### PR ခေါင်းစဉ်ပုံစံ

ရှင်းလင်းပြီး တိုတောင်းသော ခေါင်းစဉ်များကို အသုံးပြုပါ။ နောက်ဆုံး squash commit နှင့် တူညီသော ဖွဲ့စည်းပုံကို ဦးစားပေးပါ:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## အမှားရှာဖွေခြင်းနှင့် ဖြေရှင်းခြင်း

- အဖြစ်များသော ပြဿနာများနှင့် ဖြေရှင်းနည်းများ: `docs/troubleshooting.md`
- ပံ့ပိုးထားသော ဘာသာစကားများနှင့် မှတ်ချက်များ (ဖောင့်များအပါအဝင်/သိရှိထားသော ပြဿနာများ): `docs/supported-languages.md`
- Notebook များရှိ လင့်ခ်ပြဿနာများအတွက် ထပ်မံလုပ်ဆောင်ပါ: `migrate-links -l "all" -y`

## Agent များအတွက် မှတ်ချက်များ

- ထပ်တလဲလဲတည်ဆောက်နိုင်သော environment များအတွက် Poetry ကို ဦးစားပေးပါ။ မဟုတ်ပါက အသုံးပြုပါ `requirements.txt`.
- CI တွင် CLI များကို ခေါ်သည့်အခါ လိုအပ်သော secret များကို environment variable များမှတစ်ဆင့် သို့မဟုတ် `.env` ထည့်သွင်းပေးပါ။
- monorepo အသုံးပြုသူများအတွက် ဤ repository သည် သီးခြား package အဖြစ် လုပ်ဆောင်သည်။ sub-package များအကြား ညှိနှိုင်းရန် မလိုအပ်ပါ။

- Multi-arch လမ်းညွှန်ချက်: ထားရှိပါ `linux/arm64` ARM အသုံးပြုသူများ (Apple Silicon/ARM server များ) ပစ်မှတ်ဖြစ်ပါက၊ မဟုတ်လျှင် `linux/amd64` ရိုးရှင်းမှုအတွက် တစ်ခုတည်းကိုသာ အသုံးပြုခြင်း လက်ခံနိုင်သည်။
- Docker အသုံးပြုလိုသူများအား Docker Quick Start ကို ညွှန်ပြပါ `README.md` ကိုးကားအမှတ်အသားကွာခြားမှုကြောင့် Bash နှင့် PowerShell ပုံစံနှစ်မျိုးလုံး ထည့်သွင်းပါ။
# AGENTS.md

## ទិដ្ឋភាពទូទៅនៃគម្រោង

Co‑op Translator គឺជាឧបករណ៍បន្ទាត់ពាក្យបញ្ជា Python និងលំហូរការងារ GitHub Actions ដែលបកប្រែឯកសារ Markdown សៀវភៅកត់ត្រា Jupyter និងអត្ថបទក្នុងរូបភាពទៅជាភាសាច្រើន។ វារៀបចំលទ្ធផលនៅក្នុងថតតាមភាសា និងធ្វើឱ្យការបកប្រែស្របតាមខ្លឹមសារប្រភព។ គម្រោងនេះមានរចនាសម្ព័ន្ធជាបណ្ណាល័យដែលគ្រប់គ្រងដោយ Poetry ជាមួយចំណុចចូល CLI។

### ទិដ្ឋភាពទូទៅនៃស្ថាបត្យកម្ម

- ចំណុចចូល CLI (`translate`, `migrate-links`, `evaluate`) ហៅ CLI រួមមួយ ដែលបញ្ជូនទៅកាន់លំហូរការងារបកប្រែ ផ្លាស់ប្តូរតំណ និងវាយតម្លៃ។
- កម្មវិធីផ្ទុកការកំណត់រចនាសម្ព័ន្ធអាន `.env` និងរកឃើញអ្នកផ្តល់សេវា LLM ដោយស្វ័យប្រវត្តិ (Azure OpenAI ឬ OpenAI) ហើយប្រសិនបើបានស្នើ វាក៏ប្រើអ្នកផ្តល់សេវាបកប្រែរូបភាពដែលបានកំណត់រចនាសម្ព័ន្ធផងដែរ។
- ស្នូលបកប្រែដោះស្រាយ Markdown និងសៀវភៅកត់ត្រា; ខ្សែដំណើរការចក្ខុវិស័យស្រង់អត្ថបទពីរូបភាព នៅពេល `-img` ត្រូវបានប្រើ។
- លទ្ធផលត្រូវបានរៀបចំជា `translations/<lang>/` សម្រាប់អត្ថបទ និង `translated_images/` សម្រាប់រូបភាព ដោយរក្សារចនាសម្ព័ន្ធដើម។

### បច្ចេកវិទ្យា និងក្របខ័ណ្ឌសំខាន់ៗ

- Python 3.11–3.14, Poetry សម្រាប់ការវេចខ្ចប់
- CLI៖ `click`
- LLM/SDK សម្រាប់ AI៖ Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- ចក្ខុវិស័យ៖ Azure AI Vision, Document Intelligence Read ឬ Azure OpenAI
- HTTP និងទិន្នន័យ៖ `httpx`, `pydantic`
- ដំណើរការរូបភាព៖ `pillow`, `opencv-python`, `matplotlib`
- ឧបករណ៍៖ `pytest`, `black`, `ruff`

## ពាក្យបញ្ជារៀបចំ

### តម្រូវការជាមុន

- Python 3.11–3.14
- ការជាវ Azure (ជាជម្រើស សម្រាប់សេវា Azure AI)
- ការចូលប្រើអ៊ីនធឺណិតសម្រាប់/API ចក្ខុវិស័យ (ឧទាហរណ៍៖ Azure OpenAI/OpenAI, Azure AI Vision)

### ជម្រើស A៖ Poetry (ណែនាំ)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### ជម្រើស B៖ pip/venv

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

## ការប្រើប្រាស់សម្រាប់អ្នកប្រើប្រាស់ចុងក្រោយ

### Docker (រូបភាពដែលបានបោះពុម្ពផ្សាយ)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

ចំណាំ៖
- ចំណុចចូលលំនាំដើមគឺ `translate`។ ប្តូរជំនួសដោយ `--entrypoint migrate-links` សម្រាប់ការផ្លាស់ប្តូរតំណ។
- ត្រូវប្រាកដថាការមើលឃើញកញ្ចប់ GHCR ត្រូវបានកំណត់ជា Public ដើម្បីអាចទាញយកដោយមិនបញ្ចេញឈ្មោះ។

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### ការកំណត់រចនាសម្ព័ន្ធបរិស្ថាន

បង្កើតឯកសារ `.env` នៅក្នុងថតឫសរបស់ឃ្លាំង ហើយផ្តល់ព័ត៌មានសម្ងាត់/និងចំណុចបញ្ចប់សម្រាប់ម៉ូដែលភាសាដែលអ្នកជ្រើសរើស និង (ជាជម្រើស) សេវាចក្ខុវិស័យ។ សម្រាប់ការរៀបចំតាមអ្នកផ្តល់សេវា សូមមើល `docs/azure-ai-setup.md`.

### អថេរបរិស្ថានដែលត្រូវការ

ត្រូវកំណត់រចនាសម្ព័ន្ធអ្នកផ្តល់សេវា LLM យ៉ាងហោចណាស់មួយ។ សម្រាប់ការបកប្រែរូបភាព ត្រូវកំណត់រចនាសម្ព័ន្ធអ្នកផ្តល់សេវាចក្ខុវិស័យ។

- Azure OpenAI (ការបកប្រែអត្ថបទ):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (ជម្រើសជំនួសសម្រាប់ការបកប្រែអត្ថបទ):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (ជាជម្រើស)
  - `OPENAI_CHAT_MODEL_ID` (ត្រូវការនៅពេលប្រើអ្នកផ្តល់សេវា OpenAI)
  - `OPENAI_BASE_URL` (ជាជម្រើស; លំនាំដើមគឺ `https://api.openai.com/v1`)

- ជ្រើសរើសអ្នកផ្តល់សេវាបកប្រែរូបភាពនៅពេលប្រើ `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (លំនាំដើម) ប្រើ GPT-6.1 Terra នៅលើ Azure OpenAI សម្រាប់ទាំងការសម្គាល់ និងការបកប្រែ។ វាតម្រូវឱ្យមានធាតុបញ្ចូលជារូបភាព របៀប JSON និងការប្រឹងប្រែងគិតពិចារណាកម្រិតទាប។ នៅក្នុងរបៀបនេះ សូមកុំបញ្ចូលព័ត៌មានសម្ងាត់ OCR ដាច់ដោយឡែក។
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` ជ្រើសរើស Document Intelligence Read (`2024-11-30`). `azure_computer_vision` ប្រើ Image Analysis ដែលលែងត្រូវបានណែនាំ។
  - `AZURE_AI_SERVICE_API_KEY` (ដែលណែនាំ) ឬចាស់ `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

ឧទាហរណ៍ `.env` កូដគំរូ៖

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

ចំណាំ៖

- ឧបករណ៍រកឃើញអ្នកផ្តល់សេវា LLM ដែលមានដោយស្វ័យប្រវត្តិ; កំណត់រចនាសម្ព័ន្ធ Azure OpenAI ឬ OpenAI មួយក្នុងចំណោមពីរ។
- OCR ដាច់ដោយឡែកត្រូវការទាំង `AZURE_AI_SERVICE_API_KEY` និង `AZURE_AI_SERVICE_ENDPOINT`.
- CLI នឹងបង្ហាញកំហុសច្បាស់លាស់ ប្រសិនបើអថេរដែលត្រូវការបាត់។

## លំហូរការងារអភិវឌ្ឍន៍

- កូដប្រភពស្ថិតនៅក្នុង `src/co_op_translator`; តេស្តស្ថិតនៅក្នុង `tests/`.
- CLI ចម្បង (បានដំឡើងតាមរយៈចំណុចចូល):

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

មើលឯកសារណែនាំបន្ថែមអំពីការប្រើប្រាស់នៅក្នុង `docs/`.

## សេចក្តីណែនាំអំពីការធ្វើតេស្ត

ដំណើរការតេស្តពីថតឫសរបស់ឃ្លាំង។ តេស្តខ្លះអាចត្រូវការព័ត៌មានសម្ងាត់ API; រំលងវានៅពេលចាំបាច់។

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

ការគ្របដណ្តប់កូដជាជម្រើស (ត្រូវការ `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## គោលការណ៍រចនាប័ទ្មកូដ

- កម្មវិធីធ្វើទ្រង់ទ្រាយ៖ Black (បានកំណត់រចនាសម្ព័ន្ធនៅក្នុង `pyproject.toml`, ប្រវែងបន្ទាត់ 88)
- កម្មវិធីពិនិត្យកំហុស៖ Ruff (បានកំណត់រចនាសម្ព័ន្ធនៅក្នុង `pyproject.toml`, ប្រវែងបន្ទាត់ 120)
- ការត្រួតពិនិត្យប្រភេទ៖ mypy (មានការកំណត់រចនាសម្ព័ន្ធ; បើកប្រើប្រសិនបើបានដំឡើង)

ពាក្យបញ្ជា៖

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

រៀបចំកូដប្រភព Python នៅក្នុង `src/`, តេស្តនៅក្នុង `tests/`, ហើយចូលចិត្តប្រើការនាំចូលច្បាស់លាស់នៅក្នុង namespace របស់កញ្ចប់ (`co_op_translator.*`).

## ការបង្កើត និងការដាក់ឱ្យប្រើប្រាស់

ឯកសារសម្រាប់ដាក់ឱ្យប្រើប្រាស់ត្រូវបានបោះពុម្ពផ្សាយទៅកាន់ `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

គាំទ្រស្វ័យប្រវត្តិកម្មតាមរយៈ GitHub Actions; មើល៖

- `docs/github-actions.md`

### រូបភាព Container (GHCR)

- រូបភាពផ្លូវការ៖ `ghcr.io/azure/co-op-translator:<tag>`
- ស្លាក៖ `latest` (នៅលើ main), ស្លាកតាម semantic ដូចជា `vX.Y.Z`, និងស្លាក `sha` មួយ
- ពហុស្ថាបត្យកម្ម៖ `linux/amd64, linux/arm64` គាំទ្រតាមរយៈ Buildx
- គំរូ Dockerfile៖ បង្កើត wheel សម្រាប់ dependency នៅក្នុង builder (ជាមួយ `build-essential` និង `python3-dev`) ហើយដំឡើងពី wheelhouse ក្នុងស្រុកនៅក្នុង runtime (`pip install --no-index --find-links=/wheels`)
- លំហូរការងារ៖ `.github/workflows/docker-publish.yml` បង្កើត និងរុញទៅ GHCR

## ការពិចារណាផ្នែកសុវត្ថិភាព

- រក្សាសោ API និងចំណុចបញ្ចប់នៅក្នុង `.env` ឬឃ្លាំងសម្ងាត់ CI របស់អ្នក; កុំដាក់បញ្ចូលព័ត៌មានសម្ងាត់ទៅក្នុងកូដឡើយ។
- សម្រាប់ការបកប្រែរូបភាព ប្រើព័ត៌មានសម្ងាត់សម្រាប់អ្នកផ្តល់សេវាចក្ខុវិស័យដែលបានជ្រើសរើស។
- ផ្ទៀងផ្ទាត់កូតារបស់អ្នកផ្តល់សេវា/និងកម្រិតកំណត់អត្រា នៅពេលដំណើរការការបកប្រែជាបាច់ធំៗ។

## គោលការណ៍សម្រាប់ Pull Request

### មុនពេលដាក់ស្នើ

1. **សាកល្បងការផ្លាស់ប្តូររបស់អ្នក:**
   - ដំណើរការសៀវភៅកត់ត្រាដែលរងផលប៉ះពាល់ទាំងស្រុង
   - ផ្ទៀងផ្ទាត់ថាក្រឡាទាំងអស់ដំណើរការដោយគ្មានកំហុស
   - ពិនិត្យថាលទ្ធផលសមស្រប

2. **ការធ្វើបច្ចុប្បន្នភាពឯកសារ:**
   - ធ្វើបច្ចុប្បន្នភាព `README.md` ប្រសិនបើបន្ថែមគំនិតថ្មី
   - បន្ថែមមតិយោបល់ក្នុងសៀវភៅកត់ត្រាសម្រាប់កូដស្មុគស្មាញ
   - ធានាថាក្រឡា Markdown ពន្យល់ពីគោលបំណង

3. **ការផ្លាស់ប្តូរឯកសារ:**
   - ជៀសវាងការដាក់បញ្ចូលឯកសារ `.env` ទៅក្នុង commit (ប្រើ `.env.example`)
   - កុំដាក់បញ្ចូល `venv/` ឬ `__pycache__/` ថត
   - រក្សាទុកលទ្ធផលសៀវភៅកត់ត្រា នៅពេលវាបង្ហាញគំនិត
   - លុបឯកសារបណ្តោះអាសន្ន និងសៀវភៅកត់ត្រាបម្រុងទុក (`*-backup.ipynb`)

4. **រចនាប័ទ្ម និងការធ្វើទ្រង់ទ្រាយ:**
   - អនុវត្តតាមគោលការណ៍ណែនាំអំពីរចនាប័ទ្ម និងការធ្វើទ្រង់ទ្រាយ
   - ដំណើរការ `poetry run black .` និង `poetry run ruff check .` ដើម្បីពិនិត្យមើលបញ្ហារចនាប័ទ្ម និងការធ្វើទ្រង់ទ្រាយ

5. **បន្ថែម/ធ្វើបច្ចុប្បន្នភាពតេស្ត និងជំនួយ CLI:**
   - បន្ថែម ឬធ្វើបច្ចុប្បន្នភាពតេស្ត នៅពេលផ្លាស់ប្តូរឥរិយាបថ
   - រក្សាជំនួយ CLI ឱ្យស្របតាមការផ្លាស់ប្តូរ


### សារប្តេជ្ញាកូដ និងយុទ្ធសាស្ត្របញ្ចូល

យើងប្រើ Squash and Merge ជាលំនាំដើម។ សារប្តេជ្ញាកូដ squash ចុងក្រោយគួរតែអនុវត្តតាម៖

```bash
<type>: <description> (#<PR number>)
```

ប្រភេទដែលអនុញ្ញាត៖
- `Docs` — ការធ្វើបច្ចុប្បន្នភាពឯកសារ
- `Build` — ប្រព័ន្ធបង្កើត ការពឹងផ្អែក ការកំណត់រចនាសម្ព័ន្ធ/CI
- `Core` — មុខងារស្នូល និងលក្ខណៈពិសេស (ឧទាហរណ៍៖ `src/co_op_translator/core`)

ឧទាហរណ៍៖
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

ចំណាំ៖
- ចំណងជើង PR ជាញឹកញាប់ត្រូវបានបន្ថែមបុព្វបទដោយស្វ័យប្រវត្តិដោយផ្អែកលើស្លាក; ផ្ទៀងផ្ទាត់ថាបុព្វបទដែលបានបង្កើតត្រឹមត្រូវ។

### ទម្រង់ចំណងជើង PR

ប្រើចំណងជើងច្បាស់លាស់ និងខ្លី។ ចូលចិត្តរចនាសម្ព័ន្ធដូចគ្នានឹងសារប្តេជ្ញាកូដ squash ចុងក្រោយ៖
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## ការបំបាត់កំហុស និងការដោះស្រាយបញ្ហា

- បញ្ហាទូទៅ និងដំណោះស្រាយ៖ `docs/troubleshooting.md`
- ភាសាដែលគាំទ្រ និងចំណាំ (រួមទាំងពុម្ពអក្សរ/បញ្ហាដែលដឹងរួច): `docs/supported-languages.md`
- សម្រាប់បញ្ហាតំណនៅក្នុងសៀវភៅកត់ត្រា សូមដំណើរការម្តងទៀត៖ `migrate-links -l "all" -y`

## ចំណាំសម្រាប់ Agent

- ចូលចិត្តប្រើ Poetry សម្រាប់បរិស្ថានដែលអាចបង្កើតឡើងវិញបាន; បើមិនដូច្នោះទេ ប្រើ `requirements.txt`.
- នៅពេលហៅ CLI ក្នុង CI ផ្តល់ព័ត៌មានសម្ងាត់ដែលត្រូវការតាមរយៈអថេរបរិស្ថាន ឬ `.env` ការបញ្ចូល។
- សម្រាប់អ្នកប្រើប្រាស់ monorepo ឃ្លាំងនេះដើរតួជាកញ្ចប់ឯករាជ្យ; មិនចាំបាច់សម្របសម្រួលកញ្ចប់រងទេ។

- ការណែនាំអំពីពហុស្ថាបត្យកម្ម៖ រក្សា `linux/arm64` នៅពេលអ្នកប្រើ ARM (Apple Silicon/ម៉ាស៊ីនមេ ARM) ជាគោលដៅ; បើមិនដូច្នោះទេ `linux/amd64` តែមួយគឺអាចទទួលយកបាន ដើម្បីឱ្យកាន់តែសាមញ្ញ។
- ណែនាំអ្នកប្រើទៅកាន់ Docker Quick Start នៅក្នុង `README.md` នៅពេលពួកគេចូលចិត្តប្រើ container; រួមបញ្ចូលកំណែ Bash និង PowerShell ដោយសារភាពខុសគ្នានៃការដកស្រង់តួអក្សរ។
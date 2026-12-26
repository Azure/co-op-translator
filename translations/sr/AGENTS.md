# AGENTS.md

## Преглед пројекта

Co‑op Translator је алат командне линије за Python и радни ток GitHub Actions-а који преводи Markdown датотеке, Jupyter бележнице и текст на сликама на више језика. Организује излазе у фасцикле специфичне за језик и одржава преводе синхронизованим са изворним садржајем. Пројекат је организован као библиотека којом управља Poetry, са улазним тачкама CLI-ја.

### Преглед архитектуре

- Улазне тачке CLI-ја (`translate`, `migrate-links`, `evaluate`) позивају обједињени CLI који усмерава на токове за превођење, миграцију веза и евалуацију.
- Учитавач конфигурације чита `.env` и аутоматски открива добављача LLM-а (Azure OpenAI или OpenAI) и, ако је затражено, конфигурисаног добављача за превођење слика.
- Језгро за превођење обрађује Markdown и бележнице; цевовод за вид извлачи текст из слика када се користи `-img` .
- Излази су организовани у `translations/<lang>/` за текст и `translated_images/` за слике, уз очување изворне структуре.

### Кључне технологије и оквири

- Python 3.11–3.14, Poetry за паковање
- CLI: `click`
- LLM/SDK-ови за вештачку интелигенцију: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- Вид: Azure AI Vision, Document Intelligence Read или Azure OpenAI
- HTTP и подаци: `httpx`, `pydantic`
- Обрада слика: `pillow`, `opencv-python`, `matplotlib`
- Алати: `pytest`, `black`, `ruff`

## Команде за подешавање

### Предуслови

- Python 3.11–3.14
- Azure претплата (опционо, за Azure AI услуге)
- Приступ интернету за LLM/API-је за вид (нпр. Azure OpenAI/OpenAI, Azure AI Vision)

### Опција А: Poetry (препоручено)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### Опција Б: pip/venv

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

## Употреба за крајње кориснике

### Docker (објављена слика)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

Напомене:
- Подразумевана улазна тачка је `translate`. Замените је помоћу `--entrypoint migrate-links` за миграцију веза.
- Уверите се да је видљивост пакета GHCR постављена на Public ради анонимног преузимања.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### Конфигурација окружења

Направите `.env` датотеку у корену спремишта и наведите акредитиве/крајње тачке за изабрани језички модел и (опционо) услугу вида. За подешавање специфично за добављача погледајте `docs/azure-ai-setup.md`.

### Обавезне променљиве окружења

Мора бити конфигурисан најмање један добављач LLM-а. За превођење слика конфигуришите добављача вида.

- Azure OpenAI (превођење текста):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (алтернатива за превођење текста):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (опционо)
  - `OPENAI_CHAT_MODEL_ID` (обавезно када се користи добављач OpenAI)
  - `OPENAI_BASE_URL` (опционо; подразумевано је `https://api.openai.com/v1`)

- Изаберите добављача за превођење слика када користите `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (подразумевано) користи GPT-6.1 Terra на Azure OpenAI-ју за препознавање и превођење. Захтева улазну слику, JSON режим и мало уложеног напора у закључивање. У овом режиму изоставите засебне OCR акредитиве.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` бира Document Intelligence Read (`2024-11-30`). Само изричито `azure_computer_vision` користи застарели Image Analysis.
  - `AZURE_AI_SERVICE_API_KEY` (препоручено) или застарели `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

Пример `.env` исечка:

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

Напомене:

- Алат аутоматски открива доступног добављача LLM-а; конфигуришите Azure OpenAI или OpenAI.
- За одвојени OCR потребни су и `AZURE_AI_SERVICE_API_KEY` и `AZURE_AI_SERVICE_ENDPOINT`.
- CLI ће приказати јасну грешку ако недостају обавезне променљиве.

## Ток рада за развој

- Изворни код се налази у `src/co_op_translator`; тестови у `tests/`.
- Примарни CLI-ји (инсталирани преко улазних тачака):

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

Додатну документацију о употреби потражите у `docs/`.

## Упутства за тестирање

Покрените тестове из корена спремишта. Неки тестови могу захтевати API акредитиве; по потреби их прескочите.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

Опциона покривеност (захтева `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## Смернице за стил кода

- Форматер: Black (конфигурисан у `pyproject.toml`, дужина реда 88)
- Линтер: Ruff (конфигурисан у `pyproject.toml`, дужина реда 120)
- Провера типова: mypy (конфигурација је присутна; омогућите је ако је инсталирана)

Команде:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Организујте изворне датотеке за Python у `src/`, тестове у `tests/`, и дајте предност експлицитним увозима унутар именског простора пакета (`co_op_translator.*`).

## Изградња и испорука

Артефакти изградње се објављују у `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

Подржана је аутоматизација помоћу GitHub Actions-а; погледајте:

- `docs/github-actions.md`

### Слика контејнера (GHCR)

- Званична слика: `ghcr.io/azure/co-op-translator:<tag>`
- Ознаке: `latest` (на main грани), семантичке ознаке као што су `vX.Y.Z`и `sha` ознака
- Више архитектура: `linux/amd64, linux/arm64` подржано преко Buildx-а
- Образац Dockerfile-а: изградите точкове зависности у градитељу (са `build-essential` и `python3-dev`) и инсталирајте их из локалног складишта точкова у окружењу за извршавање (`pip install --no-index --find-links=/wheels`)
- Радни ток: `.github/workflows/docker-publish.yml` изграђује и шаље у GHCR

## Безбедносна разматрања

- Чувајте API кључеве и крајње тачке у `.env` или складишту тајни вашег CI-ја; никада не комитујте тајне.
- За превођење слика користите акредитиве за изабраног добављача вида.
- Проверите квоте добављача/и ограничења брзине приликом покретања великих група превода.

## Смернице за захтеве за повлачење

### Пре слања

1. **Тестирајте измене:**
   - Покрените све измењене бележнице
   - Проверите да ли се све ћелије извршавају без грешака
   - Проверите да ли су излази одговарајући

2. **Ажурирања документације:**
   - Ажурирајте `README.md` ако додајете нове појмове
   - Додајте коментаре у бележнице за сложен код
   - Проверите да ли Markdown ћелије објашњавају сврху

3. **Измене датотека:**
   - Избегавајте комитовање `.env` датотека (користите `.env.example`)
   - Немојте комитовати `venv/` или `__pycache__/` фасцикле
   - Задржите излазе бележница када приказују концепте
   - Уклоните привремене датотеке и резервне копије бележница (`*-backup.ipynb`)

4. **Стил и форматирање:**
   - Пратите смернице за стил и форматирање
   - Покрените `poetry run black .` и `poetry run ruff check .` да бисте проверили проблеме са стилом и форматирањем

5. **Додајте/ажурирајте тестове и помоћ CLI-ја:**
   - Додајте или ажурирајте тестове при промени понашања
   - Ускладите помоћ CLI-ја са изменама


### Порука комита и стратегија спајања

Подразумевано користимо Squash and Merge. Коначна squash порука комита треба да прати овај формат:

```bash
<type>: <description> (#<PR number>)
```

Дозвољени типови:
- `Docs` — ажурирања документације
- `Build` — систем изградње, зависности, конфигурација/CI
- `Core` — основна функционалност и могућности (нпр. `src/co_op_translator/core`)

Примери:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

Напомене:
- Наслови PR-ова се често аутоматски допуњују префиксом на основу ознака; проверите да ли је генерисани префикс исправан.

### Формат наслова PR-а

Користите јасне и сажете наслове. Дајте предност истој структури као у коначној squash поруци комита:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## Отклањање грешака и решавање проблема

- Чести проблеми и решења: `docs/troubleshooting.md`
- Подржани језици и напомене (укључујући фонтове/познати проблеми): `docs/supported-languages.md`
- За проблеме са везама у бележницама, поново покрените: `migrate-links -l "all" -y`

## Напомене за агенте

- Дајте предност Poetry-ју за поновљива окружења; у супротном користите `requirements.txt`.
- Приликом позивања CLI-ја у CI-ју, проследите обавезне тајне преко променљивих окружења или `.env` убризгавања.
- За кориснике монорепозиторијума, ово спремиште функционише као самосталан пакет; није потребно координисање подпакета.

- Смернице за више архитектура: задржите `linux/arm64` када су корисници ARM-а (Apple Silicon-а/ARM сервера) циљна група; у супротном `linux/amd64` је прихватљиво ради једноставности.
- Упутите кориснике на Docker Quick Start у `README.md` када желе да користе контејнер; укључите варијанте за Bash и PowerShell због разлика у навођењу аргумената.
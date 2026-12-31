# AGENTS.md

## Общ преглед на проекта

Co‑op Translator е инструмент на Python за команден ред и работен процес в GitHub Actions, който превежда Markdown файлове, Jupyter notebooks и текст в изображения на множество езици. Той организира резултатите в папки според езика и поддържа преводите синхронизирани с изходното съдържание. Проектът е структуриран като библиотека, управлявана с Poetry, с входни точки за CLI.

### Общ преглед на архитектурата

- Входни точки за CLI (`translate`, `migrate-links`, `evaluate`) извикват единен CLI, който насочва към процесите за превод, мигриране на връзки и оценяване.
- Зареждащият конфигурацията чете `.env` и открива автоматично доставчика на LLM (Azure OpenAI или OpenAI) както и конфигурирания доставчик за превод на изображения, ако е заявен.
- Основният модул за превод обработва Markdown и notebooks; конвейерът за обработка на изображения извлича текст от изображения, когато се използва `-img` .
- Резултатите се организират в `translations/<lang>/` за текст и `translated_images/` за изображения, като се запазва първоначалната структура.

### Основни технологии и рамки

- Python 3.11–3.14, Poetry за управление на пакети
- CLI: `click`
- LLM/SDK за ИИ: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- Компютърно зрение: Azure AI Vision, Document Intelligence Read или Azure OpenAI
- HTTP и данни: `httpx`, `pydantic`
- Обработка на изображения: `pillow`, `opencv-python`, `matplotlib`
- Инструменти: `pytest`, `black`, `ruff`

## Команди за настройка

### Предварителни изисквания

- Python 3.11–3.14
- Абонамент за Azure (по избор, за услугите на Azure AI)
- Достъп до интернет за API на LLM/и компютърно зрение (напр. Azure OpenAI/OpenAI, Azure AI Vision)

### Вариант A: Poetry (препоръчителен)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### Вариант B: pip/venv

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

## Използване от крайни потребители

### Docker (публикуван образ)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

Бележки:
- Входната точка по подразбиране е `translate`. Заменете я с `--entrypoint migrate-links` за мигриране на връзки.
- Уверете се, че видимостта на пакета GHCR е Public, за да може да бъде изтеглян анонимно.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### Конфигуриране на средата

Създайте файл `.env` в основната папка на хранилището и въведете идентификационните данни/и крайните точки за избрания езиков модел и (по избор) услугата за компютърно зрение. За настройка според конкретния доставчик вижте `docs/azure-ai-setup.md`.

### Задължителни променливи на средата

Трябва да бъде конфигуриран поне един доставчик на LLM. За превод на изображения конфигурирайте доставчик на компютърно зрение.

- Azure OpenAI (превод на текст):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (алтернатива за превод на текст):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (по избор)
  - `OPENAI_CHAT_MODEL_ID` (задължително при използване на доставчика OpenAI)
  - `OPENAI_BASE_URL` (по избор; стойността по подразбиране е `https://api.openai.com/v1`)

- Изберете доставчик за превод на изображения, когато използвате `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (по подразбиране) използва GPT-6.1 Terra в Azure OpenAI както за разпознаване, така и за превод. Необходими са входно изображение, режим JSON и ниско ниво на усилие при разсъждение. В този режим не предоставяйте отделни идентификационни данни за OCR.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` избира Document Intelligence Read (`2024-11-30`). Само изричният избор на `azure_computer_vision` използва остарелия Image Analysis.
  - `AZURE_AI_SERVICE_API_KEY` (за предпочитане) или наследеното `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

Примерен `.env` откъс:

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

Бележки:

- Инструментът автоматично открива наличния доставчик на LLM; конфигурирайте Azure OpenAI или OpenAI.
- За отделния OCR са необходими и двете стойности `AZURE_AI_SERVICE_API_KEY` и `AZURE_AI_SERVICE_ENDPOINT`.
- CLI ще изведе ясна грешка, ако липсват задължителни променливи.

## Работен процес за разработка

- Изходният код се намира в `src/co_op_translator`; тестовете — в `tests/`.
- Основни CLI инструменти (се инсталират чрез входни точки):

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

Допълнителни указания за употреба вижте в `docs/`.

## Инструкции за тестване

Изпълнявайте тестовете от основната папка на хранилището. За някои тестове може да са нужни идентификационни данни за API; пропускайте ги, ако е необходимо.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

Незадължителното покритие на кода (изисква `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## Правила за стила на кода

- Форматиране: Black (конфигуриран в `pyproject.toml`, дължина на реда 88)
- Линтер: Ruff (конфигуриран в `pyproject.toml`, дължина на реда 120)
- Проверка на типовете: mypy (конфигурацията е налична; активирайте, ако е инсталиран)

Команди:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Организирайте изходния код на Python в `src/`, тестовете — в `tests/`, и предпочитайте изрични импортирания в рамките на пространството от имена на пакета (`co_op_translator.*`).

## Компилация и внедряване

Артефактите за компилация се публикуват в `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

Поддържа се автоматизация чрез GitHub Actions; вижте:

- `docs/github-actions.md`

### Образ на контейнер (GHCR)

- Официален образ: `ghcr.io/azure/co-op-translator:<tag>`
- Етикети: `latest` (за main), семантични етикети като `vX.Y.Z`и етикет `sha` за
- Поддръжка на множество архитектури: `linux/amd64, linux/arm64` поддържа се чрез Buildx
- Dockerfile шаблон: изградете колелата на зависимостите във фазата builder (с `build-essential` и `python3-dev`) инсталирайте от локалното хранилище с колела във фазата runtime (`pip install --no-index --find-links=/wheels`)
- Работен процес: `.github/workflows/docker-publish.yml` компилира и изпраща към GHCR

## Съображения за сигурността

- Съхранявайте API ключовете и крайните точки в `.env` или в хранилището с тайни на CI; никога не предавайте тайни в хранилището.
- За превод на изображения използвайте идентификационни данни за избрания доставчик на компютърно зрение.
- Проверявайте квотите на доставчика/и ограниченията за честотата на заявките при изпълнение на големи партиди за превод.

## Указания за заявки за сливане

### Преди изпращане

1. **Тествайте промените си:**
   - Изпълнете изцяло засегнатите notebooks
   - Проверете дали всички клетки се изпълняват без грешки
   - Уверете се, че резултатите са подходящи

2. **Актуализации на документацията:**
   - Актуализирайте `README.md` при добавяне на нови понятия
   - Добавяйте коментари към notebooks за сложен код
   - Уверете се, че клетките с Markdown обясняват предназначението си

3. **Промени във файловете:**
   - Избягвайте предаването на `.env` файлове (използвайте `.env.example`)
   - Не предавайте `venv/` или `__pycache__/` папки
   - Запазвайте резултатите от notebooks, когато илюстрират понятия
   - Премахвайте временните файлове и резервните копия на notebooks (`*-backup.ipynb`)

4. **Стил и форматиране:**
   - Следвайте указанията за стил и форматиране
   - Изпълнете `poetry run black .` и `poetry run ruff check .` за да проверите за проблеми със стила и форматирането

5. **Добавете/актуализирайте тестовете и помощта за CLI:**
   - Добавяйте или актуализирайте тестове при промяна на поведението
   - Поддържайте помощта за CLI в съответствие с промените


### Съобщение за commit и стратегия за сливане

По подразбиране използваме Squash and Merge. Съобщението за крайния squash commit трябва да следва този формат:

```bash
<type>: <description> (#<PR number>)
```

Разрешени типове:
- `Docs` — актуализации на документацията
- `Build` — система за компилация, зависимости, конфигурация/CI
- `Core` — основна функционалност и възможности (напр. `src/co_op_translator/core`)

Примери:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

Бележки:
- Заглавията на PR често получават автоматично добавен префикс въз основа на етикетите; проверете дали генерираният префикс е правилен.

### Формат на заглавието на PR

Използвайте ясни и кратки заглавия. Предпочитайте същата структура като при крайния squash commit:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## Отстраняване на грешки и неизправности

- Често срещани проблеми и решения: `docs/troubleshooting.md`
- Поддържани езици и бележки (включително шрифтове/известни проблеми): `docs/supported-languages.md`
- При проблеми с връзките в notebooks изпълнете отново: `migrate-links -l "all" -y`

## Бележки за агентите

- За възпроизводими среди предпочитайте Poetry; в противен случай използвайте `requirements.txt`.
- Когато изпълнявате CLI инструменти в CI, предоставяйте необходимите тайни чрез променливи на средата или `.env` инжектиране.
- За потребителите на монорепозитории това хранилище служи като самостоятелен пакет; не е необходима координация между подпакети.

- Указания за множество архитектури: запазвайте `linux/arm64` когато потребителите на ARM (Apple Silicon/ARM сървъри) са целева платформа; в противен случай `linux/amd64` е достатъчно само за простота.
- Насочвайте потребителите към Docker Quick Start в `README.md` ако предпочитат използване на контейнер; включвайте варианти за Bash и PowerShell поради разликите в кавичките.
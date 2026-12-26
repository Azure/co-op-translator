# AGENTS.md

## Огляд проєкту

Co‑op Translator — це інструмент командного рядка на Python і робочий процес GitHub Actions, який перекладає файли Markdown, блокноти Jupyter і текст на зображеннях багатьма мовами. Він упорядковує результати в папках для відповідних мов і синхронізує переклади з вихідним вмістом. Проєкт структуровано як бібліотеку, якою керує Poetry, з точками входу CLI.

### Огляд архітектури

- Точки входу CLI (`translate`, `migrate-links`, `evaluate`) викликають уніфікований CLI, який запускає процеси перекладу, міграції посилань та оцінювання.
- Завантажувач конфігурації читає `.env` і автоматично визначає постачальника LLM (Azure OpenAI або OpenAI) а за потреби — налаштованого постачальника перекладу зображень.
- Ядро перекладу обробляє Markdown і блокноти; конвеєр комп’ютерного зору витягує текст із зображень, коли використовується `-img` використовується.
- Результати впорядковано в `translations/<lang>/` для тексту та `translated_images/` для зображень зі збереженням початкової структури.

### Основні технології та фреймворки

- Python 3.11–3.14, Poetry для пакування
- CLI: `click`
- LLM/SDK для ШІ: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- Комп’ютерний зір: Azure AI Vision, Document Intelligence Read або Azure OpenAI
- HTTP і дані: `httpx`, `pydantic`
- Обробка зображень: `pillow`, `opencv-python`, `matplotlib`
- Інструменти: `pytest`, `black`, `ruff`

## Команди налаштування

### Попередні вимоги

- Python 3.11–3.14
- Підписка Azure (необов’язково, для служб Azure AI)
- Доступ до Інтернету для API LLM/і комп’ютерного зору (наприклад, Azure OpenAI/OpenAI, Azure AI Vision)

### Варіант A: Poetry (рекомендовано)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### Варіант B: pip/venv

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

## Використання кінцевими користувачами

### Docker (опублікований образ)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

Примітки:
- Точка входу за замовчуванням — `translate`. Перевизначте її за допомогою `--entrypoint migrate-links` для міграції посилань.
- Переконайтеся, що видимість пакета GHCR встановлено як Public, щоб його можна було отримувати анонімно.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### Налаштування середовища

Створіть файл `.env` у кореневій папці репозиторію та вкажіть облікові дані/кінцеві точки для вибраної мовної моделі та (за бажанням) службу комп’ютерного зору. Інструкції з налаштування для конкретних постачальників наведено в `docs/azure-ai-setup.md`.

### Обов’язкові змінні середовища

Потрібно налаштувати щонайменше одного постачальника LLM. Для перекладу зображень налаштуйте постачальника комп’ютерного зору.

- Azure OpenAI (переклад тексту):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (альтернативний варіант для перекладу тексту):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (необов’язково)
  - `OPENAI_CHAT_MODEL_ID` (обов’язково під час використання постачальника OpenAI)
  - `OPENAI_BASE_URL` (необов’язково; за замовчуванням використовується `https://api.openai.com/v1`)

- Виберіть постачальника перекладу зображень під час використання `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (за замовчуванням) використовує GPT-6.1 Terra в Azure OpenAI і для розпізнавання, і для перекладу. Для цього потрібні вхідне зображення, режим JSON і низький рівень зусиль міркування. У цьому режимі окремі облікові дані OCR не потрібні.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` вибирає Document Intelligence Read (`2024-11-30`). Лише явне `azure_computer_vision` використовує застарілий Image Analysis.
  - `AZURE_AI_SERVICE_API_KEY` (рекомендовано) або застарілий `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

Приклад `.env` фрагмент:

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

Примітки:

- Інструмент автоматично визначає доступного постачальника LLM; налаштуйте Azure OpenAI або OpenAI.
- Для окремого OCR потрібні обидва значення `AZURE_AI_SERVICE_API_KEY` і `AZURE_AI_SERVICE_ENDPOINT`.
- CLI видасть зрозумілу помилку, якщо бракуватиме обов’язкових змінних.

## Робочий процес розробки

- Вихідний код міститься в `src/co_op_translator`; тести — у `tests/`.
- Основні CLI (встановлюються через точки входу):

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

Додаткові інструкції з використання див. у `docs/`.

## Інструкції з тестування

Запускайте тести з кореневої папки репозиторію. Для деяких тестів можуть знадобитися облікові дані API; за потреби пропускайте їх.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

Необов’язкове покриття коду (потребує `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## Правила стилю коду

- Форматувач: Black (налаштований у `pyproject.toml`, довжина рядка — 88)
- Лінтер: Ruff (налаштований у `pyproject.toml`, довжина рядка — 120)
- Перевірка типів: mypy (конфігурація наявна; увімкніть, якщо встановлено)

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

Розміщуйте вихідний код Python у `src/`, тести — у `tests/`, а в межах простору імен пакета надавайте перевагу явним імпортам (`co_op_translator.*`).

## Збирання та розгортання

Артефакти збирання публікуються в `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

Підтримується автоматизація за допомогою GitHub Actions; див.:

- `docs/github-actions.md`

### Образ контейнера (GHCR)

- Офіційний образ: `ghcr.io/azure/co-op-translator:<tag>`
- Теги: `latest` (для main), семантичні теги, як-от `vX.Y.Z`, а також тег `sha` тег
- Кілька архітектур: `linux/amd64, linux/arm64` підтримуються через Buildx
- Шаблон Dockerfile: збирання коліс залежностей у середовищі builder (за допомогою `build-essential` та `python3-dev`) і встановлення з локального сховища коліс у середовищі runtime (`pip install --no-index --find-links=/wheels`)
- Робочий процес: `.github/workflows/docker-publish.yml` збирає образ і надсилає його до GHCR

## Питання безпеки

- Зберігайте ключі API та кінцеві точки в `.env` або у сховищі секретів CI; ніколи не додавайте секрети до репозиторію.
- Для перекладу зображень використовуйте облікові дані вибраного постачальника комп’ютерного зору.
- Перевіряйте квоти постачальників/і обмеження частоти запитів під час виконання великих пакетів перекладу.

## Правила для запитів на злиття

### Перш ніж надсилати

1. **Протестуйте свої зміни:**
   - Повністю запустіть відповідні блокноти
   - Переконайтеся, що всі комірки виконуються без помилок
   - Перевірте, чи результати є належними

2. **Оновлення документації:**
   - Оновіть `README.md` якщо додаєте нові поняття
   - Додайте в блокноти коментарі до складного коду
   - Переконайтеся, що комірки Markdown пояснюють призначення

3. **Зміни у файлах:**
   - Не додавайте до комітів `.env` файли (використовуйте `.env.example`)
   - Не додавайте до комітів `venv/` або `__pycache__/` папки
   - Залишайте результати виконання блокнотів, якщо вони демонструють поняття
   - Видаляйте тимчасові файли та резервні копії блокнотів (`*-backup.ipynb`)

4. **Стиль і форматування:**
   - Дотримуйтеся правил стилю та форматування
   - Запустіть `poetry run black .` і `poetry run ruff check .` щоб перевірити стиль і форматування

5. **Додавайте/оновлюйте тести та довідку CLI:**
   - Додавайте або оновлюйте тести, якщо змінюється поведінка
   - Підтримуйте довідку CLI у відповідності зі змінами


### Повідомлення коміту та стратегія злиття

За замовчуванням ми використовуємо Squash and Merge. Підсумкове повідомлення зведеного коміту має відповідати такому формату:

```bash
<type>: <description> (#<PR number>)
```

Дозволені типи:
- `Docs` — оновлення документації
- `Build` — система збирання, залежності, конфігурація/CI
- `Core` — основні функції та можливості (наприклад, `src/co_op_translator/core`)

Приклади:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

Примітки:
- До заголовків PR часто автоматично додається префікс на основі міток; перевірте, чи згенеровано правильний префікс.

### Формат заголовка PR

Використовуйте чіткі та лаконічні заголовки. Бажано дотримуватися тієї самої структури, що й у підсумковому зведеному коміті:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## Налагодження та усунення несправностей

- Поширені проблеми та способи їх вирішення: `docs/troubleshooting.md`
- Підтримувані мови та примітки (зокрема шрифти/відомі проблеми): `docs/supported-languages.md`
- Щоб усунути проблеми з посиланнями в блокнотах, запустіть ще раз: `migrate-links -l "all" -y`

## Примітки для агентів

- Для відтворюваних середовищ надавайте перевагу Poetry; інакше використовуйте `requirements.txt`.
- Під час виклику CLI у CI передавайте потрібні секрети через змінні середовища або `.env` ін’єкцію.
- Для користувачів монорепозиторіїв цей репозиторій є автономним пакетом; координація з підпакетами не потрібна.

- Рекомендації щодо кількох архітектур: залишайте `linux/arm64` якщо орієнтуєтеся на користувачів ARM (Apple Silicon/сервери ARM) є цільовими платформами; інакше `linux/amd64` достатньо лише для простоти.
- Спрямовуйте користувачів до Docker Quick Start у `README.md` якщо вони віддають перевагу використанню контейнерів; додавайте варіанти для Bash і PowerShell через відмінності в екрануванні лапок.
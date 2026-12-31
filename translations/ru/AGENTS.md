# AGENTS.md

## Обзор проекта

Co‑op Translator — это инструмент командной строки на Python и рабочий процесс GitHub Actions для перевода файлов Markdown, блокнотов Jupyter и текста на изображениях на несколько языков. Результаты размещаются в папках для каждого языка, а переводы синхронизируются с исходным содержимым. Проект организован как библиотека под управлением Poetry с точками входа CLI.

### Обзор архитектуры

- Точки входа CLI (`translate`, `migrate-links`, `evaluate`) вызывают унифицированный CLI, который направляет выполнение в процессы перевода, миграции ссылок и оценки.
- Загрузчик конфигурации считывает `.env` и автоматически определяет поставщика LLM (Azure OpenAI или OpenAI) и, если запрошено, настроенного поставщика перевода изображений.
- Ядро перевода обрабатывает Markdown и блокноты; конвейер компьютерного зрения извлекает текст из изображений, если используется `-img` .
- Результаты размещаются в `translations/<lang>/` для текста и `translated_images/` для изображений с сохранением исходной структуры.

### Ключевые технологии и фреймворки

- Python 3.11–3.14, Poetry для управления пакетами
- CLI: `click`
- LLM/SDK для ИИ: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- Компьютерное зрение: Azure AI Vision, Document Intelligence Read или Azure OpenAI
- HTTP и данные: `httpx`, `pydantic`
- Работа с изображениями: `pillow`, `opencv-python`, `matplotlib`
- Инструменты: `pytest`, `black`, `ruff`

## Команды настройки

### Предварительные требования

- Python 3.11–3.14
- Подписка Azure (необязательно, для служб Azure AI)
- Доступ к интернету для LLM/API компьютерного зрения (например, Azure OpenAI/OpenAI, Azure AI Vision)

### Вариант A: Poetry (рекомендуется)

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

## Использование конечными пользователями

### Docker (опубликованный образ)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

Примечания:
- Точка входа по умолчанию — `translate`. Переопределите с помощью `--entrypoint migrate-links` для миграции ссылок.
- Убедитесь, что видимость пакета GHCR установлена как Public, чтобы разрешить анонимную загрузку.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### Настройка окружения

Создайте файл `.env` в корне репозитория и укажите учетные данные/и конечные точки для выбранной языковой модели и (при необходимости) службы компьютерного зрения. Инструкции по настройке конкретных поставщиков см. в разделе `docs/azure-ai-setup.md`.

### Обязательные переменные окружения

Необходимо настроить как минимум одного поставщика LLM. Для перевода изображений настройте поставщика компьютерного зрения.

- Azure OpenAI (перевод текста):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (альтернативный поставщик для перевода текста):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (необязательно)
  - `OPENAI_CHAT_MODEL_ID` (обязательно при использовании поставщика OpenAI)
  - `OPENAI_BASE_URL` (необязательно; по умолчанию используется `https://api.openai.com/v1`)

- Выберите поставщика перевода изображений при использовании `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (по умолчанию) использует GPT-6.1 Terra в Azure OpenAI и для распознавания, и для перевода. Требуются входные данные в виде изображения, режим JSON и низкий уровень рассуждений. В этом режиме отдельные учетные данные OCR не нужны.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` выбирает Document Intelligence Read (`2024-11-30`). Только явное указание `azure_computer_vision` использует устаревший Image Analysis.
  - `AZURE_AI_SERVICE_API_KEY` (предпочтительно) или устаревший вариант `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

Пример `.env` фрагмент кода:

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

Примечания:

- Инструмент автоматически определяет доступного поставщика LLM; настройте Azure OpenAI или OpenAI.
- Для отдельного OCR требуются оба параметра `AZURE_AI_SERVICE_API_KEY` и `AZURE_AI_SERVICE_ENDPOINT`.
- Если обязательные переменные отсутствуют, CLI выдаст понятную ошибку.

## Рабочий процесс разработки

- Исходный код находится в `src/co_op_translator`; тесты — в `tests/`.
- Основные CLI (устанавливаются через точки входа):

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

Дополнительную документацию по использованию см. в `docs/`.

## Инструкции по тестированию

Запускайте тесты из корня репозитория. Для некоторых тестов могут потребоваться учетные данные API; при необходимости пропускайте их.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

Покрытие кода — необязательно (требует `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## Рекомендации по стилю кода

- Форматтер: Black (настроен в `pyproject.toml`, длина строки — 88 символов)
- Линтер: Ruff (настроен в `pyproject.toml`, длина строки — 120 символов)
- Проверка типов: mypy (конфигурация имеется; включите при наличии)

Команды:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Размещайте исходный код Python в `src/`тесты — в `tests/`и предпочитайте явные импорты внутри пространства имен пакета (`co_op_translator.*`).

## Сборка и развертывание

Артефакты сборки публикуются в `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

Поддерживается автоматизация с помощью GitHub Actions; см.:

- `docs/github-actions.md`

### Образ контейнера (GHCR)

- Официальный образ: `ghcr.io/azure/co-op-translator:<tag>`
- Теги: `latest` (для ветки main), семантические теги, например `vX.Y.Z`, а также тег `sha` тега
- Несколько архитектур: `linux/amd64, linux/arm64` поддерживаются с помощью Buildx
- Шаблон Dockerfile: соберите колеса зависимостей на этапе builder (с помощью `build-essential` и `python3-dev`) установите их из локального каталога wheelhouse на этапе runtime (`pip install --no-index --find-links=/wheels`)
- Рабочий процесс: `.github/workflows/docker-publish.yml` собирает образ и отправляет его в GHCR

## Рекомендации по безопасности

- Храните ключи API и конечные точки в `.env` или в хранилище секретов CI; никогда не добавляйте секреты в репозиторий.
- Для перевода изображений используйте учетные данные выбранного поставщика компьютерного зрения.
- Проверяйте квоты поставщика/и ограничения частоты запросов при запуске больших пакетов переводов.

## Рекомендации по запросам на включение изменений

### Перед отправкой

1. **Протестируйте изменения:**
   - Полностью выполните затронутые блокноты
   - Убедитесь, что все ячейки выполняются без ошибок
   - Проверьте, что результаты корректны

2. **Обновление документации:**
   - Обновите `README.md` при добавлении новых понятий
   - Добавляйте в блокноты комментарии к сложному коду
   - Убедитесь, что ячейки Markdown объясняют назначение

3. **Изменения файлов:**
   - Не добавляйте в коммит `.env` файлы (используйте `.env.example`)
   - Не добавляйте в коммит `venv/` или `__pycache__/` каталоги
   - Сохраняйте результаты выполнения блокнотов, если они иллюстрируют понятия
   - Удаляйте временные файлы и резервные копии блокнотов (`*-backup.ipynb`)

4. **Стиль и форматирование:**
   - Следуйте рекомендациям по стилю и форматированию
   - Запустите `poetry run black .` и `poetry run ruff check .` для проверки стиля и форматирования

5. **Добавляйте/обновляйте тесты и справку CLI:**
   - Добавляйте или обновляйте тесты при изменении поведения
   - Поддерживайте справку CLI в соответствии с изменениями


### Формат сообщения коммита и стратегия слияния

По умолчанию мы используем стратегию Squash and Merge. Итоговое сообщение объединенного коммита должно соответствовать формату:

```bash
<type>: <description> (#<PR number>)
```

Допустимые типы:
- `Docs` — обновления документации
- `Build` — система сборки, зависимости, конфигурация/CI
- `Core` — основные возможности и функциональность (например, `src/co_op_translator/core`)

Примеры:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

Примечания:
- Заголовки PR часто автоматически получают префикс на основе меток; проверьте правильность созданного префикса.

### Формат заголовка PR

Используйте ясные и краткие заголовки. По возможности следуйте той же структуре, что и в итоговом объединенном коммите:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## Отладка и устранение неполадок

- Распространенные проблемы и решения: `docs/troubleshooting.md`
- Поддерживаемые языки и примечания (включая шрифты/известные проблемы): `docs/supported-languages.md`
- При проблемах со ссылками в блокнотах повторно запустите: `migrate-links -l "all" -y`

## Примечания для агентов

- Для воспроизводимых окружений отдавайте предпочтение Poetry; в противном случае используйте `requirements.txt`.
- При вызове CLI в CI передавайте обязательные секреты через переменные окружения или `.env` посредством внедрения.
- Для пользователей монорепозиториев этот репозиторий является самостоятельным пакетом; координация с подпакетами не требуется.

- Рекомендации для нескольких архитектур: сохраняйте `linux/arm64` если пользователи ARM (Apple Silicon/серверы ARM) являются целевой платформой; в противном случае `linux/amd64` достаточно для простоты.
- Если пользователи предпочитают контейнеры, направляйте их к краткому руководству по Docker в `README.md` ; из-за различий в обработке кавычек приводите варианты для Bash и PowerShell.
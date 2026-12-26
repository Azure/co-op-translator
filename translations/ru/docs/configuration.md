# Настройка

Для Co-op Translator требуется как минимум один провайдер языковой модели. Для перевода изображений также требуется [провайдер изображений](#azure-ai-vision).

Настройки считываются из переменных среды. Для локальных проектов поместите их в `.env` файл в корне проекта.

Инструкции по настройке ресурсов Azure см. в разделе [Настройка Azure AI](azure-ai-setup.md).

## Настройка локальной среды выполнения

Перед локальным запуском CLI используйте виртуальное окружение. Co-op Translator поддерживает Python версий с 3.11 по 3.14.

Для обычного использования CLI установите опубликованный пакет в виртуальное окружение:

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install co-op-translator
translate --help
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install co-op-translator
translate --help
```

### Разработка репозитория

Для разработки репозитория вместо этого установите зависимости из корневой папки проекта:

```bash
poetry install
poetry run translate --help
```

После установки CLI настройте одного провайдера языковой модели в `.env`.

## Выбор провайдера

Инструмент автоматически определяет провайдеры в следующем порядке:

1. Azure OpenAI
2. OpenAI
3. Anthropic

Для перевода требуются учетные данные провайдера, за исключением предварительных операций, таких как `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`; операции `run_review` являются детерминированными операциями обслуживания и не требуют учетных данных провайдера.

## Бэкенд клиента модели

Начиная с Co-op Translator 0.22.0, Azure OpenAI, OpenAI и Anthropic по умолчанию используют Microsoft Agent Framework. Для обычного использования настраивать бэкенд не требуется.

Для совместимости временно сохраняется поддержка Semantic Kernel. Чтобы явно выбрать его, задайте:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Использование Semantic Kernel сопровождается предупреждением об устаревании. Планируется сделать Semantic Kernel необязательной зависимостью в версии 0.23.0 и удалить интеграцию в версии 0.24.0 — в зависимости от результатов проверки совместимости и отзывов пользователей. Для Anthropic требуется `agent-framework`; явный выбор `semantic-kernel` при использовании Anthropic приводит к ошибке конфигурации. Недопустимые значения вызывают ошибку при инициализации переводчика, использующего провайдера, а не приводят к незаметному переходу на другой вариант. Следите за ходом внедрения и сообщайте о препятствиях в [задаче GitHub #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

Используйте Azure OpenAI, если ваша модель развернута в Azure AI Foundry или Azure OpenAI Service.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Перед началом перевода проверка подключения использует конечную точку, ключ API, версию API и имя развертывания.

## OpenAI

Используйте OpenAI для прямых вызовов API OpenAI.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` обязателен, поскольку переводчику нужно явно указать чат-модель для вызовов API.

Оставьте `OPENAI_ORG_ID` и `OPENAI_BASE_URL` не заданными, чтобы использовать настройки по умолчанию. Добавьте идентификатор организации, только если он требуется вашей учетной записи, а базовый URL — только при использовании пользовательской конечной точки. Не копируйте значения-заполнители для необязательных настроек.

## Anthropic Claude

Используйте Anthropic для прямых вызовов API Claude. Создайте [ключ API Anthropic](https://platform.claude.com/docs/en/get-started) и выберите поддерживаемый [идентификатор модели Claude](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` и `ANTHROPIC_MODEL` обязательны. Указывать `CO_OP_TRANSLATOR_MODEL_CLIENT`не нужно; Agent Framework используется по умолчанию.

Оставьте `ANTHROPIC_BASE_URL` не заданным для API Anthropic. Задавайте его только при использовании пользовательской конечной точки.

`ANTHROPIC_MAX_TOKENS` по умолчанию равно `8192`, чтобы оставить запас для скриптов с высокой плотностью токенов, например на мейтей-майек. Уменьшите значение, если ваша модель или совместимая с Anthropic конечная точка ограничивает объем вывода меньшим значением.

## Azure AI Vision

Для перевода изображений по умолчанию используется [GPT-6.1 Terra в Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Используется чат-развертывание Terra или, если выбрана другая текстовая модель, развертывание с именем `gpt-6.1-terra`. Задайте `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` для пользовательского развертывания. Отдельные ключи OCR не меняют настройку по умолчанию.

Для отдельного OCR настройте Document Intelligence Read наряду с используемым провайдером обработки текста (Azure OpenAI, OpenAI или Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

Для устаревшего провайдера требуется `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. Microsoft прекратит поддержку Image Analysis 4.0 **25 сентября 2028 года**. [Ознакомьтесь с инструкциями по миграции](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Если выбран перевод изображений с помощью `-img`, `images=True`, либо не задан фильтр типа содержимого, инструмент проверяет настройки Vision перед началом перевода.

## Несколько наборов учетных данных

Уровень конфигурации поддерживает несколько наборов учетных данных: добавляйте к переменным суффикс с одним и тем же индексом:

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"

AZURE_OPENAI_API_KEY_2="..."
AZURE_OPENAI_ENDPOINT_2="https://<resource-2>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_2="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_2="<deployment-2>"
AZURE_OPENAI_API_VERSION_2="2024-12-01-preview"
```

Каждый набор должен быть полным. Перед продолжением перевода проверка работоспособности выбирает подходящий набор.

OpenAI и Anthropic поддерживают то же соглашение о суффиксах. Используйте один и тот же суффикс для каждой переменной набора учетных данных, включая необязательные значения, такие как `OPENAI_BASE_URL_1` или `ANTHROPIC_BASE_URL_1`.

## Требования команд

| Команда или API | Требуется LLM | Требуется Vision | Примечания |
| --- | --- | --- | --- |
| `translate -md` | Да | Нет | Переводит только Markdown. |
| `translate -nb` | Да | Нет | Переводит только блокноты. |
| `translate -img` | Да | Да | Переводит только изображения. |
| `translate` без флагов типа | Да | Да | В режиме по умолчанию обрабатываются Markdown, блокноты и изображения. |
| `evaluate` | Да | Нет | Использует оценку с помощью LLM, если не `--fast` выбран. |
| `migrate-links` | Нет | Нет | Выполняет локальную миграцию ссылок без вызова провайдера. |
| `co-op-review` | Нет | Нет | Выполняет детерминированные проверки структуры перевода, актуальности, Markdown, блокнотов и локальных ссылок. |
| `run_translation(markdown=True)` | Да | Нет | Программный перевод Markdown. |
| `run_translation(images=True)` | Да | Да | Программный перевод изображений. |
| `run_review(...)` | Нет | Нет | Программная детерминированная проверка. |

## Выходные каталоги

Каталог вывода перевода текста по умолчанию:

```text
translations/<language-code>/<source-relative-path>
```

Каталог вывода переведенных изображений по умолчанию:

```text
translated_images/<language-code>/<source-relative-path>
```

В Python API эти каталоги можно переопределить с помощью `translations_dir` и `image_dir`.
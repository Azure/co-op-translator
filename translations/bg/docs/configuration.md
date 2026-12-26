# Конфигуриране

Co-op Translator изисква един доставчик на езиков модел. За превод на изображения е необходим и [доставчик на изображения](#azure-ai-vision).

Конфигурацията се чете от променливи на средата. За локални проекти ги поставете във `.env` файл в основната директория на проекта.

За настройване на ресурс в Azure вижте [Настройване на Azure AI](azure-ai-setup.md).

## Настройване на локалната среда за изпълнение

Използвайте виртуална среда, преди да стартирате CLI локално. Co-op Translator поддържа Python от 3.11 до 3.14.

За обичайна употреба на CLI инсталирайте публикувания пакет във виртуална среда:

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

### Разработване на хранилището

За разработване на хранилището инсталирайте зависимостите от основната директория на проекта:

```bash
poetry install
poetry run translate --help
```

След като CLI е наличен, конфигурирайте един доставчик на езиков модел в `.env`.

## Избор на доставчик

Инструментът автоматично открива доставчиците в следния ред:

1. Azure OpenAI
2. OpenAI
3. Anthropic

За превод са необходими идентификационни данни за доставчика, с изключение на предварителни прегледи като `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`, както и `run_review` са детерминистични операции по поддръжка и не изискват идентификационни данни за доставчика.

## Бекенд за клиент на модел

От Co-op Translator 0.22.0 нататък Azure OpenAI, OpenAI и Anthropic използват Microsoft Agent Framework по подразбиране. За обичайна употреба не е необходима настройка на бекенд.

Semantic Kernel остава временно наличен за съвместимост. За да го изберете изрично, задайте:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Използването на Semantic Kernel извежда предупреждение за остаряване. Предвижда се пакетът да премести Semantic Kernel в незадължителна зависимост във версия 0.23.0 и да премахне интеграцията във версия 0.24.0, в зависимост от резултатите за съвместимост и обратната връзка от потребителите. Anthropic изисква `agent-framework`; изричният избор на `semantic-kernel` с Anthropic води до грешка в конфигурацията. Невалидните стойности предизвикват грешка при инициализиране на преводача с доставчик, вместо безшумно да се използва резервен вариант. Следете внедряването и докладвайте пречките в [проблем в GitHub #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

Използвайте Azure OpenAI, когато моделът ви е внедрен в Azure AI Foundry или Azure OpenAI Service.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Преди началото на превода проверката на свързаността използва крайната точка, API ключа, версията на API и името на внедряването.

## OpenAI

Използвайте OpenAI при директно извикване на OpenAI API.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` е задължителен, защото преводачът се нуждае от изрично зададен чат модел за API извикванията.

Оставете `OPENAI_ORG_ID` и `OPENAI_BASE_URL` незададени за настройката по подразбиране. Добавете идентификатор на организация само ако акаунтът ви се нуждае от такъв, а базов URL адрес — само ако използвате персонализирана крайна точка. Не копирайте примерни стойности за незадължителните настройки.

## Anthropic Claude

Използвайте Anthropic при директно извикване на Claude API. Създайте [API ключ за Anthropic](https://platform.claude.com/docs/en/get-started) и изберете поддържан [идентификатор на модел Claude](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` и `ANTHROPIC_MODEL` са задължителни. Не е необходимо да задавате `CO_OP_TRANSLATOR_MODEL_CLIENT`; Agent Framework е бекендът по подразбиране.

Оставете `ANTHROPIC_BASE_URL` незададен за Anthropic API. Задайте го само при използване на персонализирана крайна точка.

`ANTHROPIC_MAX_TOKENS` по подразбиране е `8192`, което оставя място за скриптове с висока плътност на токените, като например Meitei Mayek. Намалете стойността, ако моделът ви или съвместимата с Anthropic крайна точка ограничава изхода до по-малък размер.

## Azure AI Vision

Преводът на изображения използва по подразбиране [GPT-6.1 Terra в Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Използва чат внедряването Terra или, при друг текстов модел, внедряването с име `gpt-6.1-terra`. Задайте `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` за персонализирано внедряване. Отделните OCR ключове не променят настройката по подразбиране.

За отделен OCR конфигурирайте Document Intelligence Read заедно със съществуващия си доставчик на текст (Azure OpenAI, OpenAI или Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

Остарелият доставчик изисква `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. Microsoft ще прекрати Image Analysis 4.0 на **25 септември 2028 г.**. [Прегледайте стъпките за миграция](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Ако е избран превод на изображения с `-img`, `images=True`, или ако няма филтър за типа съдържание, инструментът проверява конфигурацията на Vision преди началото на превода.

## Няколко набора от идентификационни данни

Слоят за конфигуриране поддържа няколко набора от идентификационни данни, като към променливите се добавя един и същ суфикс с индекс:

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

Всеки набор трябва да е пълен. Проверката на състоянието избира работещ набор, преди да продължи преводът.

OpenAI и Anthropic поддържат същата конвенция за суфикси. Използвайте един и същ суфикс за всяка променлива в набора от идентификационни данни, включително за незадължителни стойности като `OPENAI_BASE_URL_1` или `ANTHROPIC_BASE_URL_1`.

## Изисквания към командите

| Команда или API | Изисква LLM | Изисква Vision | Бележки |
| --- | --- | --- | --- |
| `translate -md` | Да | Не | Превежда само Markdown. |
| `translate -nb` | Да | Не | Превежда само бележници. |
| `translate -img` | Да | Да | Превежда само изображения. |
| `translate` без флагове за тип | Да | Да | Режимът по подразбиране включва Markdown, бележници и изображения. |
| `evaluate` | Да | Не | Използва оценяване от LLM, освен ако не е избрано `--fast` . |
| `migrate-links` | Не | Не | Извършва локална миграция на връзки без извиквания към доставчик. |
| `co-op-review` | Не | Не | Изпълнява детерминистични проверки на структурата на превода, актуалността, Markdown, бележниците и локалните връзки. |
| `run_translation(markdown=True)` | Да | Не | Програматичен превод на Markdown. |
| `run_translation(images=True)` | Да | Да | Програматичен превод на изображения. |
| `run_review(...)` | Не | Не | Програматичен детерминистичен преглед. |

## Изходни директории

Изход по подразбиране за превод на текст:

```text
translations/<language-code>/<source-relative-path>
```

Изход по подразбиране за преведени изображения:

```text
translated_images/<language-code>/<source-relative-path>
```

Python API може да замени тези директории с `translations_dir` и `image_dir`.
# Конфігурація

Co-op Translator потребує одного постачальника мовної моделі. Для перекладу зображень також потрібен [постачальник зображень](#azure-ai-vision).

Налаштування зчитуються зі змінних середовища. Для локальних проєктів розмістіть їх у `.env` файлі в кореневому каталозі проєкту.

Щоб налаштувати ресурс Azure, див. [Налаштування Azure AI](azure-ai-setup.md).

## Налаштування локального середовища виконання

Перш ніж запускати CLI локально, використовуйте віртуальне середовище. Co-op Translator підтримує Python версій від 3.11 до 3.14.

Для звичайного використання CLI встановіть опублікований пакет у віртуальне середовище:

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

### Розробка репозиторію

Для розробки репозиторію встановіть залежності безпосередньо з кореневого каталогу проєкту:

```bash
poetry install
poetry run translate --help
```

Коли CLI стане доступним, налаштуйте одного постачальника мовної моделі в `.env`.

## Вибір постачальника

Інструмент автоматично визначає постачальників у такому порядку:

1. Azure OpenAI
2. OpenAI
3. Anthropic

Для перекладу потрібні облікові дані постачальника, за винятком попередніх переглядів, як-от `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`, а `run_review` — це детерміновані операції обслуговування, для яких облікові дані постачальника не потрібні.

## Бекенд клієнта моделі

Починаючи з Co-op Translator 0.22.0, Azure OpenAI, OpenAI та Anthropic за замовчуванням використовують Microsoft Agent Framework. Для звичайного використання налаштовувати бекенд не потрібно.

Semantic Kernel тимчасово залишається доступним для сумісності. Щоб явно вибрати його, встановіть:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Використання Semantic Kernel супроводжується попередженням про застарівання. Згідно з планом, у версії 0.23.0 Semantic Kernel стане необов’язковою залежністю, а у версії 0.24.0 інтеграцію буде вилучено; це залежить від результатів перевірки сумісності та відгуків користувачів. Для Anthropic потрібен `agent-framework`; явний вибір `semantic-kernel` з Anthropic призводить до помилки конфігурації. Недійсні значення спричиняють помилку під час ініціалізації перекладача, що використовує постачальника, а не непомітне повернення до значень за замовчуванням. Стежте за перебігом розгортання та повідомляйте про перешкоди в [проблемі на GitHub #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

Використовуйте Azure OpenAI, якщо вашу модель розгорнуто в Azure AI Foundry або Azure OpenAI Service.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Перш ніж розпочати переклад, перевірка підключення використовує кінцеву точку, ключ API, версію API та назву розгортання.

## OpenAI

Використовуйте OpenAI, якщо напряму викликаєте API OpenAI.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` є обов’язковим, оскільки перекладачу потрібна явно вказана чат-модель для викликів API.

Залиште `OPENAI_ORG_ID` і `OPENAI_BASE_URL` не заданими для стандартного налаштування. Додавайте ідентифікатор організації, лише якщо він потрібен вашому обліковому запису, а базову URL-адресу — лише за використання власної кінцевої точки. Не копіюйте шаблонні значення необов’язкових параметрів.

## Anthropic Claude

Використовуйте Anthropic, якщо напряму викликаєте API Claude. Створіть [ключ API Anthropic](https://platform.claude.com/docs/en/get-started) і виберіть підтримуваний [ідентифікатор моделі Claude](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` і `ANTHROPIC_MODEL` є обов’язковими. Налаштовувати `CO_OP_TRANSLATOR_MODEL_CLIENT`не потрібно: Agent Framework є бекендом за замовчуванням.

Залиште `ANTHROPIC_BASE_URL` не заданим для API Anthropic. Задавайте його лише за використання власної кінцевої точки.

`ANTHROPIC_MAX_TOKENS` за замовчуванням дорівнює `8192`, що залишає місце для скриптів із високою щільністю токенів, як-от Meitei Mayek. Зменште це значення, якщо ваша модель або сумісна з Anthropic кінцева точка обмежує обсяг вихідних даних меншим значенням.

## Azure AI Vision

Для перекладу зображень за замовчуванням використовується [GPT-6.1 Terra в Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Використовується розгортання чату Terra або, для іншої текстової моделі, розгортання з назвою `gpt-6.1-terra`. Задайте `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` для власного розгортання. Окремі ключі OCR не змінюють значення за замовчуванням.

Щоб використовувати окремий OCR, налаштуйте Document Intelligence Read разом із наявним постачальником тексту (Azure OpenAI, OpenAI або Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

Для застарілого постачальника потрібен `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. Microsoft припинить підтримку Image Analysis 4.0 **25 вересня 2028 року**. [Перегляньте кроки переходу](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Якщо вибрано переклад зображень із `-img`, `images=True`, або не встановлено фільтр за типом вмісту, інструмент перевіряє конфігурацію Vision до початку перекладу.

## Кілька наборів облікових даних

Рівень конфігурації підтримує кілька наборів облікових даних: додавайте до змінних суфікси з однаковим індексом:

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

Кожен набір має бути повним. Перш ніж продовжити переклад, перевірка працездатності вибирає робочий набір.

OpenAI та Anthropic підтримують таку саму домовленість щодо суфіксів. Зберігайте однаковий суфікс у всіх змінних набору облікових даних, зокрема в необов’язкових значеннях, як-от `OPENAI_BASE_URL_1` або `ANTHROPIC_BASE_URL_1`.

## Вимоги до команд

| Команда або API | Потрібна LLM | Потрібен Vision | Примітки |
| --- | --- | --- | --- |
| `translate -md` | Так | Ні | Перекладає лише Markdown. |
| `translate -nb` | Так | Ні | Перекладає лише блокноти. |
| `translate -img` | Так | Так | Перекладає лише зображення. |
| `translate` без прапорців типу | Так | Так | У режимі за замовчуванням обробляються файли Markdown, блокноти та зображення. |
| `evaluate` | Так | Ні | Використовує оцінювання LLM, якщо не вибрано `--fast` . |
| `migrate-links` | Ні | Ні | Виконує локальне перенесення посилань без викликів постачальника. |
| `co-op-review` | Ні | Ні | Виконує детерміновані перевірки структури перекладу, актуальності, Markdown, блокнотів і локальних посилань. |
| `run_translation(markdown=True)` | Так | Ні | Програмний переклад Markdown. |
| `run_translation(images=True)` | Так | Так | Програмний переклад зображень. |
| `run_review(...)` | Ні | Ні | Програмний детермінований аналіз. |

## Каталоги виводу

Каталог виводу перекладу тексту за замовчуванням:

```text
translations/<language-code>/<source-relative-path>
```

Каталог виводу перекладених зображень за замовчуванням:

```text
translated_images/<language-code>/<source-relative-path>
```

API Python дає змогу змінити ці каталоги за допомогою `translations_dir` і `image_dir`.
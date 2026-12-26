# Сервер MCP

Co-op Translator містить сервер Model Context Protocol для агентів, редакторів і клієнтів, сумісних із MCP.

Для стандартного локального налаштування користувачам не потрібно вручну запускати окремий сервер. Вони налаштовують свій клієнт MCP, а клієнт запускає `co-op-translator-mcp` автоматично через `stdio` коли йому потрібні інструменти Co-op Translator.

Якщо ви обираєте між CLI, Python API та MCP, почніть із [Виберіть свій робочий процес](workflows.md).

Використовуйте MCP, якщо агент або редактор має безпосередньо викликати Co-op Translator:

| Мета користувача | Інструменти MCP |
| --- | --- |
| Перекласти один документ Markdown, блокнот або зображення | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| Перекласти вміст Markdown або блокнота за допомогою моделі агента-хоста | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Переписати посилання у перекладеному Markdown або блокноті після вибору шляху виведення | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Перекласти весь репозиторій, як у CLI | `run_translation`, `translate_project` |
| Перевірити перекладений результат без облікових даних LLM | `run_review` |
| Переглянути можливості та стан середовища | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

Сервер MCP обгортає той самий публічний Python API, описаний у [Python API](api.md). Інструменти, що використовують провайдерів, працюють із тими самими налаштованими провайдерами, що й CLI та Python API. Інструменти за допомогою агента готують фрагменти для перекладу агентом-хостом MCP, а потім використовують Co-op Translator для відновлення кінцевого Markdown або блокнота.

## Крок 1: установіть і налаштуйте Co-op Translator

Установіть Co-op Translator у середовищі Python, яке використовуватиме ваш клієнт MCP:

```bash
pip install co-op-translator
```

Для локальної розробки з цього репозиторію встановіть пакет у редагованому режимі:

```bash
pip install -e .
```

Виберіть режим перекладу, який використовуватиме ваш клієнт MCP:

| Режим | Для чого використовувати | Облікові дані |
| --- | --- | --- |
| На основі провайдера | виклики Co-op Translator `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, або `run_translation`. | Для перекладу потрібен Azure OpenAI, OpenAI або Anthropic. Для перекладу зображень також потрібен провайдер обробки зображень. |
| За допомогою агента | Агент-хост MCP перекладає фрагменти, повернуті `start_markdown_agent_translation` або `start_notebook_agent_translation`. | Для фрагментів Markdown або блокнота облікові дані провайдера LLM у Co-op Translator не потрібні. Переклад зображень поки що не підтримується в режимі за допомогою агента. |

Якщо ви починаєте з перекладу Markdown або блокнотів в агенті, наприклад Codex чи Claude Code, почніть із режиму за допомогою агента. Використовуйте режим на основі провайдера, якщо хочете, щоб Co-op Translator сам викликав налаштованих вами провайдерів, якщо перекладаєте зображення або якщо перекладаєте на рівні репозиторію, як у CLI.

Налаштуйте одного провайдера для робочих процесів на основі провайдера:

```bash
# Azure OpenAI
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# Or OpenAI
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"

# Or Anthropic
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

За замовчуванням для зображень використовується [GPT-6.1 Terra в Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Щоб замість цього використовувати окреме OCR, налаштуйте Document Intelligence Read так:

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! примітка
    Режим за допомогою агента наразі охоплює Markdown і клітинки Markdown у блокнотах. Для перекладу зображень і надалі використовується конвеєр обробки зображень на основі провайдера з вибраним провайдером обробки зображень.

## Крок 2: налаштуйте клієнт MCP

Для стандартного локального `stdio` налаштування додайте Co-op Translator до конфігурації клієнта MCP. Клієнт автоматично запускатиме й зупинятиме процес.

Конфігурація встановленого пакета:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "co-op-translator-mcp",
      "args": []
    }
  }
}
```

Конфігурація вихідного коду у Windows:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "C:\\Users\\you\\dev\\co-op-translator\\.venv\\Scripts\\python.exe",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "C:\\Users\\you\\dev\\co-op-translator"
    }
  }
}
```

Конфігурація вихідного коду в macOS або Linux:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "/Users/you/dev/co-op-translator/.venv/bin/python",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "/Users/you/dev/co-op-translator"
    }
  }
}
```

Після зміни конфігурації клієнта MCP перезапустіть або перезавантажте клієнт, щоб він виявив новий сервер.

## Крок 3: перевірте сервер у клієнті

Попросіть клієнт MCP показати список доступних інструментів або спочатку викличте одну з допоміжних функцій лише для читання:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

Корисні початкові перевірки:

| Інструмент | Що перевірити |
| --- | --- |
| `get_api_overview` | Підтверджує, що сервер доступний, і показує доступні робочі процеси. |
| `list_supported_languages` | Підтверджує, що мовні дані пакета можна завантажити. |
| `get_configuration_status` | Підтверджує доступність провайдерів LLM і Vision, не розкриваючи секретних значень. |

## Крок 4: виберіть робочий процес

### Переклад окремих файлів або документів

Використовуйте інструменти обробки вмісту на основі провайдера, якщо клієнт MCP уже має вміст документа або шлях до зображення, а Co-op Translator має викликати налаштованих провайдерів перекладу.

Для Markdown:

1. Викличте `translate_markdown_content` із `document`, `language_code`і за потреби `source_path`.
2. Якщо перекладений результат буде записано в структуру виведення Co-op Translator, викличте `rewrite_markdown_paths`.
3. Нехай клієнт запише або поверне остаточний `content`.

Для блокнотів:

1. Викличте `translate_notebook_content` із JSON блокнота та `language_code`.
2. Викличте `rewrite_notebook_paths` якщо потрібно скоригувати посилання в перекладеному блокноті відповідно до цільового шляху.
3. Запишіть або поверніть остаточний JSON блокнота.

Для зображень:

1. Викличте `translate_image_content` із `image_path`, `language_code`і необов’язковим `root_dir` або `fast_mode`.
2. Прочитайте повернуті `data_base64` і `mime_type`.
3. Якщо `output_path` вказано, перекладене зображення також зберігається за цим шляхом.

Інструменти обробки вмісту не виконують пошук у проєкті, оновлення метаданих, додавання застережень або автоматичне переписування шляхів. Якщо потрібно, щоб агент-хост перекладав фрагменти Markdown або блокнота без облікових даних провайдера LLM у Co-op Translator, скористайтеся наведеним нижче робочим процесом за допомогою агента.

### Переклад за допомогою моделі агента-хоста

Використовуйте інструменти за допомогою агента, якщо хочете, щоб текст перекладав агент-хост MCP, наприклад асистент із програмування, а не налаштовувати провайдера LLM для Co-op Translator.

У чат-клієнті MCP зазвичай не потрібно самостійно писати JSON для інструментів. Попросіть агента скористатися робочим процесом за допомогою агента:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

Для блокнотів використовуйте такий самий шаблон:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

Якщо ваш клієнт MCP підтримує запити сервера, використовуйте `agent_assisted_markdown_translation_prompt` щоб клієнт завантажив ті самі інструкції робочого процесу.

Для Markdown:

1. Викличте `start_markdown_agent_translation` із `document`, `language_code`і за потреби `source_path`.
2. Перекладіть кожен повернутий фрагмент в агенті-хості, дотримуючись `prompt`.
3. Викличте `finish_markdown_agent_translation` з вихідним `job` і перекладеними фрагментами, використовуючи `chunk_id` і `translated_text`.
4. Якщо вміст буде записано за шляхом перекладеного цільового файлу, викличте `rewrite_markdown_paths`.

Для блокнотів:

1. Викличте `start_notebook_agent_translation` із JSON блокнота та `language_code`.
2. Перекладіть кожен повернутий фрагмент в агенті-хості.
3. Викличте `finish_notebook_agent_translation` з вихідним `job` і перекладеними фрагментами.
4. Викличте `rewrite_notebook_paths` якщо потрібно скоригувати посилання в перекладеному блокноті відповідно до цільового шляху.

Інструменти за допомогою агента не викликають налаштованого провайдера LLM із Co-op Translator. За переклад повернутих фрагментів відповідає агент-хост. Co-op Translator виконує поділ Markdown на фрагменти, збереження заповнювачів, відновлення frontmatter, заміну клітинок блокнота та нормалізацію після перекладу.

### Переклад усього репозиторію

Використовуйте `run_translation` коли користувач хоче, щоб Co-op Translator працював як `translate` CLI.

За замовчуванням переклад репозиторію виконується в режимі `dry_run=true` щоб агент міг перевірити обсяг робіт до зміни файлів:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

Результат `run_translation` містить масив `events` із версійованими подіями
`co-op.translation.event.v1` перебігу виконання. Клієнтам MCP слід використовувати такі поля, як
як `type`, `stage_key`, `completed`, `total`і `current_path` замість
аналізу перехопленого тексту консолі. Передайте `json_events_path` щоб також записати ці події
у файл NDJSON.

Щоб дозволити записування, викликач має встановити обидва параметри `dry_run=false` і `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` надається як псевдонім сумісності для `run_translation`.

### Перевірка перекладеного результату

Використовуйте `run_review` для детермінованих перевірок, які не потребують облікових даних LLM або Vision:

!!! примітка «Бета»
    MCP надає бета-версію `run_review` API. Він безпечний для перевірки в режимі лише для читання, але перевірки та схеми проблем можуть змінюватися.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

Результат містить перехоплений текстовий вивід і структурований підсумок перевірки, якщо він доступний.

## Запуск сервера вручну

Запуск вручну призначений переважно для налагодження або транспортів, які працюють як довготривалі сервери.

Налагодження стандартного сервера stdio:

```bash
co-op-translator-mcp
```

Запуск із вихідного коду:

```bash
python -m co_op_translator.mcp.server
```

Запуск довготривалого сервера HTTP або SSE:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

Для локальних інтеграцій із редакторами й агентами віддавайте перевагу конфігурації `stdio` під керуванням клієнта з кроку 2.

## Інструменти

| Інструмент | Призначення | Записує файли |
| --- | --- | --- |
| `translate_markdown_content` | Перекладає рядок Markdown. | Ні |
| `translate_notebook_content` | Перекладає клітинки Markdown у JSON блокнота. | Ні |
| `translate_image_content` | Перекладає текст на одному зображенні й повертає дані зображення у форматі base64. | Необов’язково, лише якщо `output_path` вказано |
| `start_markdown_agent_translation` | Готує фрагменти Markdown для перекладу агентом-хостом без облікових даних провайдера LLM у Co-op Translator. | Ні |
| `finish_markdown_agent_translation` | Відновлює Markdown із фрагментів, перекладених агентом-хостом. | Ні |
| `start_notebook_agent_translation` | Готує фрагменти клітинок Markdown у блокноті для перекладу агентом-хостом. | Ні |
| `finish_notebook_agent_translation` | Відновлює JSON блокнота з фрагментів, перекладених агентом-хостом. | Ні |
| `rewrite_markdown_paths` | Переписує шляхи в основному тексті Markdown і frontmatter для перекладеного цільового файлу. | Ні |
| `rewrite_notebook_paths` | Переписує шляхи в клітинках Markdown блокнота. | Ні |
| `run_translation` | Запускає переклад на рівні проєкту, як у CLI. | Так, якщо `dry_run=false` і `confirm_write=true` |
| `translate_project` | Псевдонім сумісності для `run_translation`. | Так, якщо `dry_run=false` і `confirm_write=true` |
| `run_review` | Запускає детерміновані перевірки. | Ні |
| `get_configuration_status` | Повідомляє про налаштованих провайдерів LLM і Vision, не розкриваючи секретів. | Ні |
| `list_supported_languages` | Показує підтримувані коди цільових мов. | Ні |
| `get_api_overview` | Описує доступні робочі процеси та інструменти MCP. | Ні |

## Ресурси

| URI ресурсу | Призначення |
| --- | --- |
| `co-op://api` | Огляд робочих процесів та інструментів у форматі JSON. |
| `co-op://supported-languages` | Список підтримуваних кодів мов у форматі JSON. |
| `co-op://configuration` | Зведення доступності провайдерів у форматі JSON без секретів. |

## Запити

| Запит | Призначення |
| --- | --- |
| `translate_markdown_document_prompt` | Проводить клієнт MCP через переклад вмісту й необов’язкове переписування шляхів. |
| `agent_assisted_markdown_translation_prompt` | Проводить клієнт MCP через переклад Markdown агентом-хостом без облікових даних провайдера LLM у Co-op Translator. |
| `translate_repository_prompt` | Проводить клієнт MCP через пробний переклад репозиторію перед внесенням змін. |

## Приклади для копіювання та вставлення

Переклад вмісту Markdown:

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Hello\n\nWelcome to the course.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

Переписування посилань у перекладеному Markdown:

```json
{
  "tool": "rewrite_markdown_paths",
  "arguments": {
    "content": "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
    "source_path": "docs/guide.md",
    "target_path": "translations/ko/docs/guide.md",
    "policy": {
      "language_code": "ko",
      "root_dir": ".",
      "translations_dir": "translations",
      "translated_images_dir": "translated_images",
      "translation_types": ["markdown", "images"]
    }
  }
}
```

Переклад Markdown за допомогою моделі агента-хоста:

```json
{
  "tool": "start_markdown_agent_translation",
  "arguments": {
    "document": "# Hello\n\nUse `pip install` to get started.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

Після того як агент-хост перекладе кожен повернутий фрагмент, завершіть завдання, передавши повний об’єкт `job` повернутий методом `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

Попередній перегляд перекладу репозиторію:

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": "ko",
    "root_dir": ".",
    "markdown": true,
    "dry_run": true
  }
}
```

## Усунення несправностей

| Проблема | Що спробувати |
| --- | --- |
| Клієнт MCP не може знайти `co-op-translator-mcp`. | Використовуйте абсолютний шлях до виконуваного файлу Python і `["-m", "co_op_translator.mcp.server"]` конфігурацію вихідного коду. |
| Сервер відображається у списку, але переклад не працює. | Викличте `get_configuration_status` і переконайтеся, що провайдер LLM доступний. |
| Потрібен переклад Markdown або блокнота без облікових даних провайдера. | Використовуйте `start_markdown_agent_translation` / `finish_markdown_agent_translation` або відповідні інструменти для блокнотів, щоб агент-хост переклав фрагменти. |
| Не вдається перекласти зображення. | Перевірте облікові дані вибраного провайдера обробки зображень і викличте `get_configuration_status`. |
| Переклад репозиторію не записує файли. | Установіть `dry_run=false` і `confirm_write=true` лише після явного схвалення користувача. |
| Зміни конфігурації клієнта не відображаються. | Перезапустіть або перезавантажте клієнт MCP. |

## Примітки щодо безпеки

- Виклики інструментів MCP контролюються моделлю хост-застосунку, тому за замовчуванням переклад репозиторію виконується в режимі попереднього перегляду без записування змін.
- Повний переклад репозиторію може створити, оновити або видалити багато файлів. Вимагайте явного схвалення користувача, перш ніж установлювати `confirm_write=true`.
- Інструмент перевірки стану конфігурації ніколи не повертає ключі API, кінцеві точки чи інші секретні значення.
- Переклад зображень повертає дані зображення у форматі base64. Великі зображення можуть призводити до великих відповідей інструмента.
- Інструменти за участю агента надсилають вихідні фрагменти й запити до хоста MCP. Використовуйте їх лише з вмістом, який користувач не проти надіслати агентській моделі цього хоста.
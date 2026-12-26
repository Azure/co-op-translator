# Команди робочого процесу

Виконуйте команди в середовищі Python проєкту та з кореневого каталогу вихідного коду,
якщо не вказано інший кореневий каталог. Замініть приклади мов на вибрані
користувачем.

## Переклад і синхронізація репозиторію

Для Markdown і ноутбуків у стандартному `translations/<lang>/` форматі:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

Використовуйте лише `-md` якщо ноутбуки не входять до обсягу робіт. Без прапорця типу вмісту
переклад охоплює зображення та потребує налаштування Vision.
CLI перевірки аналізує Markdown і ноутбуки разом; використовуйте `run_review` з
явно вказаними типами, якщо потрібна вужча перевірка. Під час виявлення помилок перевірка повертає ненульовий код завершення
або генерує `RuntimeError` через Python. Перегляньте
повідомлені проблеми, перш ніж вважати це помилкою виконання.

Друга команда виконує запити до провайдера та записує файли. Звичайна оркестрація
також може оновлювати таблиці мов у README, переносити застарілі мовні каталоги та
видаляти осиротілі переклади. Перегляньте підсумкові зміни. `-y` вимикає інтерактивні
підказки; це не розширює надані користувачем дозволи.

Структурований перебіг виконання використовує `co-op.translation.event.v1`. Перегляньте `type`, `stage_key`,
`language`, `current_path`, `completed`, а `total` за наявності. Кількість залежить від етапу. Перегляньте помилки й підсумковий звіт перевірки, а не лише останню подію.
не записує файл подій.
`--dry-run` Для користувацьких форматів використовуйте публічний API. Це працює без залежності від новіших прапорців CLI для каталогу виводу:

Уважно перевіряйте користувацькі формати: якщо діагностика розглядає згенеровані переклади
як вихідні файли, перш ніж тлумачити кількість, перевірте виявлення файлів і виключення.

```python
from co_op_translator.api import run_review, run_translation

settings = dict(
    language_codes="ko ja",
    root_dir="./docs",
    translations_dir="i18n",
    markdown=True,
)
run_translation(**settings, dry_run=True)
# After checking the preview, run these in the same environment:
run_translation(**settings, json_events_path="translation-events.ndjson")
run_translation(**settings, dry_run=True)
run_review(**settings)
```

Не видаляйте переклади й не вимикайте цілий клас попереджень, щоб перевірка пройшла.
Для наявного MCP викликайте
з тими самими параметрами та

. Щоб виконати вже авторизовану роботу, задайте `run_translation` і
`dry_run=true`. Перегляньте `dry_run=false` , а також
`confirm_write=true`. Після цього використовуйте `ok`, `error`. Назви інструментів можуть мати простір імен, специфічний для хоста. `events`Markdown за допомогою агента `run_review`
Публічний API Python і MCP використовують однаковий контракт підготовки

## завершення. У разі використання Python

збережіть завдання та перекладені фрагменти як UTF-8 JSON поза каталогом пошуку вихідного коду, якщо/різні команди мають спільно використовувати стан. Не зберігайте стан завдання лише в пам’яті
між процесами оболонки.
і
вище — це вихідний текст і фактичні переклади, надані агентом хоста. Це не автоматичний цикл

```python
from co_op_translator.api import (
    start_markdown_agent_translation,
    finish_markdown_agent_translation,
)

job = start_markdown_agent_translation(
    document=source_text,
    language_code="ko",
    source_path="docs/guide.md",
)
# Read job["chunks"]. Translate each chunk["source"] using chunk["prompt"].
# Keep every placeholder exactly as returned. Use chunk["id"] as chunk_id.
translated_chunks = [
    {"chunk_id": chunk_id, "translated_text": translated_text}
    for chunk_id, translated_text in completed_translations
]
result = finish_markdown_agent_translation(job, translated_chunks)
# Inspect result["warnings"], then use result["content"].
```

`source_text` викликів провайдера. Якщо цільовий формат змінює відносні шляхи, викликайте `completed_translations` перед збереженням і перевірте переписані приклади коду:
У разі використання MCP надішліть повний оригінал
і перекладені фрагменти до `rewrite_markdown_paths`
, а потім запишіть повернений

```python
from co_op_translator.api import rewrite_markdown_paths

content = rewrite_markdown_paths(
    result["content"],
    source_path="docs/guide.md",
    target_path="translations/ko/docs/guide.md",
    policy={
        "language_code": "ko",
        "root_dir": ".",
        "translations_dir": "translations",
        "translation_types": ["markdown"],
    },
)
```

Ноутбуки за допомогою агента `job` Натомість використовуйте
`finish_markdown_agent_translation`і `content`.

## . Перекладіть

повернуті фрагменти комірок Markdown. Збережіть ідентифікатори комірок, код, результати, кількість виконань `start_notebook_agent_translation(notebook, language_code, source_path)` і метадані ноутбука. Для змінених шляхів використовуйте
`finish_notebook_agent_translation(job, translated_chunks)` .
Результат завершення зберігає рядок JSON у
; у Markdown використовується `rewrite_notebook_paths` . Перегляньте
, розберіть JSON ноутбука `result["notebook"]`і порівняйте комірки, що не містять Markdown, із джерелом.
Налаштування та актуальна довідка `result["content"]`Використовуйте наявну конфігурацію. Для пакетної обробки репозиторію потрібні облікові дані Azure OpenAI, OpenAI або `result["warnings"]`Anthropic; для тексту на зображеннях додатково потрібен Azure AI Vision. Режим
агента хоста, описаний вище, не використовує облікові дані цих провайдерів.

## Налаштування провайдера

API Python
Налаштування та інструменти MCP
Довідка CLI

- [Якщо поведінка відрізняється, перегляньте довідку встановленої версії та ці матеріали.](https://azure.github.io/co-op-translator/configuration/)
- [x](https://azure.github.io/co-op-translator/api/)
- [x](https://azure.github.io/co-op-translator/mcp/)
- [x](https://azure.github.io/co-op-translator/cli/)

x
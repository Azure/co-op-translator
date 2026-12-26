# Команды рабочего процесса

Запускайте команды в среде Python проекта и из корня исходного кода,
если явно не указан другой корень. Замените языки в примере на выбранные
пользователем.

## Перевод и синхронизация репозитория

Для Markdown и ноутбуков в стандартной `translations/<lang>/` структуре:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

Используйте только `-md` для ноутбуков, если они не входят в область задачи. Без флага типа содержимого
перевод включает изображения и требует настройки Vision.
CLI проверки одновременно проверяет Markdown и ноутбуки; используйте `run_review` с
явно указанными типами, если нужна более узкая проверка. При обнаружении ошибок проверка возвращает ненулевой код завершения
или вызывает `RuntimeError` через Python. Прежде чем считать это сбоем выполнения, изучите
указанные проблемы.

Вторая команда обращается к провайдеру и записывает файлы. Обычная оркестрация
также может обновлять таблицы языков в README, переносить устаревшие папки языков и
удалять осиротевшие переводы. Проверьте итоговый diff. `-y` отключает интерактивные
запросы; это не расширяет разрешения пользователя.

Для структурированного отслеживания хода выполнения используйте `co-op.translation.event.v1`. Читайте `type`, `stage_key`,
`language`, `current_path`, `completed`, а также `total` , если они есть. Счётчики относятся к
конкретным этапам. Проверяйте ошибки и итоговый отчёт проверки, а не только последнее событие.
`--dry-run` не записывает файл событий.

Для пользовательских структур используйте публичный API. Это работает без зависимости от более новых
флагов CLI для выходной директории:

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

Внимательно проверяйте пользовательские структуры: если диагностика считает сгенерированные переводы
исходными файлами, изучите правила обнаружения файлов и исключения, прежде чем интерпретировать их количество.
Не удаляйте переводы и не подавляйте целый класс предупреждений ради успешной проверки.

Для существующего MCP вызовите `run_translation` с теми же настройками и
`dry_run=true`. Чтобы выполнить уже разрешённую работу, задайте `dry_run=false` и
`confirm_write=true`. Проверьте `ok`, `error`и `events`. После этого используйте `run_review`
. Имена инструментов могут иметь пространство имён, зависящее от хоста.

## Перевод Markdown с помощью агента

Публичный API Python и MCP используют один и тот же контракт prepare/finish. В Python
сохраните задание и переведённые фрагменты в формате JSON с кодировкой UTF-8 вне области сканирования исходников, если
разные команды должны совместно использовать состояние. Не храните состояние задания только в памяти
между процессами оболочки.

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

`source_text` и `completed_translations` выше являются исходным текстом и фактическими
переводами, предоставленными агентом хоста. Это не автоматический цикл обращений к провайдеру.
Если в целевом документе меняются относительные пути, вызовите `rewrite_markdown_paths`
перед сохранением и проверьте переписанные примеры кода:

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

В MCP передайте полный исходный текст `job` и переведённые фрагменты в
`finish_markdown_agent_translation`, а затем запишите возвращённый результат `content`.

## Перевод ноутбуков с помощью агента

Используйте `start_notebook_agent_translation(notebook, language_code, source_path)` и
`finish_notebook_agent_translation(job, translated_chunks)` вместо этого. Переведите
возвращённые фрагменты ячеек Markdown. Сохраните идентификаторы ячеек, код, результаты выполнения, счётчики запусков
и метаданные ноутбука. Для изменённых путей используйте `rewrite_notebook_paths` .
Результат finish сохраняет строку JSON в `result["notebook"]`; для Markdown используется
. Проверьте `result["content"]`, разберите JSON ноутбука `result["warnings"]`и сравните ячейки, отличные от Markdown, с исходным документом.
и сравните ячейки, отличные от Markdown, с исходным документом.

## Конфигурация и актуальная справка

Используйте существующую конфигурацию. Для пакетной обработки репозитория нужны учётные данные Azure OpenAI, OpenAI или
Anthropic; для текста на изображениях дополнительно требуется Azure AI Vision. В описанном выше режиме агента хоста
эти учётные данные провайдера не используются.

- [Настройка провайдера](https://azure.github.io/co-op-translator/configuration/)
- [API Python](https://azure.github.io/co-op-translator/api/)
- [Настройка MCP и инструменты](https://azure.github.io/co-op-translator/mcp/)
- [Справка по CLI](https://azure.github.io/co-op-translator/cli/)

Если поведение отличается, обратитесь к справке установленной версии и этим материалам.
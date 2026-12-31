# Команди за работния процес

Изпълнявайте командите със средата на Python на проекта и от корена на изходния код,
освен ако не е зададен изрично друг корен. Заменете примерните езици с
избраните от потребителя.

## Превод и синхронизация на хранилището

За Markdown и ноутбуци в подразбиращото се `translations/<lang>/` оформление:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

Използвайте само `-md` когато ноутбуците са извън обхвата. Без флаг за типа на съдържанието
преводът включва изображения и изисква конфигурация на Vision.
CLI инструментът за преглед проверява Markdown и ноутбуци заедно; използвайте `run_review` с
изрично зададени типове, когато е необходим по-ограничен преглед. При открити грешки прегледът връща ненулев код за изход
или предизвиква `RuntimeError` при използване през Python. Проверете
съобщените проблеми, преди да приемете, че изпълнението е неуспешно.

Втората команда изпраща заявки към доставчика и записва файлове. Обичайната оркестрация
може също да актуализира таблиците с езиците в README, да мигрира старите езикови папки и
да почисти осиротелите преводи. Проверете окончателния diff. `-y` премахва интерактивните
подкани; това не разширява разрешенията на потребителя.

Структурираните данни за напредъка използват `co-op.translation.event.v1`. Прочетете `type`, `stage_key`,
`language`, `current_path`, `completed`и `total` когато са налични. Броевете са
специфични за етапа. Проверете грешките и окончателния преглед, а не само последното събитие.
`--dry-run` не записва файл със събития.

За персонализирани оформления използвайте публичния API. Това работи, без да се налага да разчитате на по-нови
флагове на CLI за директорията на изходните файлове:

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

Проверявайте внимателно персонализираните оформления: ако диагностиката третира генерираните преводи
като изходни файлове, проверете откриването и изключенията, преди да тълкувате броя.
Не изтривайте преводи и не заглушавайте цял клас предупреждения само за да премине прегледът.

За съществуващ MCP извикайте `run_translation` със същите настройки и
`dry_run=true`. За да изпълните вече разрешената работа, задайте `dry_run=false` и
`confirm_write=true`. Проверете `ok`, `error`и `events`. Използвайте `run_review`
след това. Имената на инструментите може да имат пространство от имена, специфично за хост приложението.

## Markdown с помощта на агент

Публичният API на Python и MCP използват един и същ договор за подготовка и/завършване. При използване на Python
запишете заданието и преведените фрагменти като UTF-8 JSON извън сканираната директория с изходния код, ако
настройките трябва да се споделят между отделни команди. Не съхранявайте състоянието на заданието само в паметта
между процеси на shell.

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

`source_text` и `completed_translations` по-горе са изходният текст и действителните
преводи, предоставени от хост агента. Те не задействат автоматичен цикъл на заявки към доставчик.
Ако целевият път променя относителните пътища, извикайте `rewrite_markdown_paths`
преди записването и проверете пренаписаните примери с код:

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

При използване на MCP изпратете пълния оригинален текст `job` и преведените фрагменти към
`finish_markdown_agent_translation`, след което запишете върнатия `content`.

## Ноутбуци с помощта на агент

Използвайте `start_notebook_agent_translation(notebook, language_code, source_path)` и
`finish_notebook_agent_translation(job, translated_chunks)` вместо това. Преведете
върнатите фрагменти от Markdown клетки. Запазете идентификаторите на клетките, кода, резултатите, броя изпълнения и метаданните на ноутбука. Използвайте
за променените пътища. `rewrite_notebook_paths` Резултатът от завършването съхранява JSON низа в
; за Markdown `result["notebook"]`се използва
. Проверете `result["content"]`, анализирайте JSON на ноутбука `result["warnings"]`и сравнете клетките, които не са в Markdown, с изходния файл.
Конфигурация и актуална справка

## Използвайте съществуващата конфигурация. За пакетна обработка на хранилището са необходими идентификационни данни за Azure OpenAI, OpenAI или

Anthropic; за текст в изображения е необходима и Azure AI Vision. Режимът на хост агента, описан по-горе,
не използва тези идентификационни данни за доставчици.
Конфигурация на доставчиците

- [API на Python](https://azure.github.io/co-op-translator/configuration/)
- [Настройка и инструменти на MCP](https://azure.github.io/co-op-translator/api/)
- [Справочник за CLI](https://azure.github.io/co-op-translator/mcp/)
- [Ако поведението се различава, проверете помощната информация за инсталираната версия и тези справочници.](https://azure.github.io/co-op-translator/cli/)

Обърнете се към помощната информация за инсталираната версия и тези справочници, когато поведението се различава.
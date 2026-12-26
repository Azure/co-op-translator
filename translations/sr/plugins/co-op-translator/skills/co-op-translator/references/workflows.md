# Команде радног тока

Покрећите команде у Python окружењу пројекта и из корена изворног кода,
осим ако није изричито наведена другачија основна фасцикла. Замените примере језика
избором корисника.

## Превођење и синхронизација репозиторијума

За Markdown и бележнице у подразумеваном `translations/<lang>/` распореду:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

Користите само `-md` када бележнице нису обухваћене. Без заставице за тип садржаја,
превођење обухвата слике и захтева конфигурацију Vision-а.
CLI за преглед заједно проверава Markdown и бележнице; користите `run_review` са
изричитим типовима када је потребан ужи преглед. Преглед враћа ненулти излазни
статус или изазива `RuntimeError` кроз Python, када пронађе грешке. Прегледајте
пријављене проблеме пре него што ово сматрате неуспехом извршавања.

Друга команда позива добављача и записује датотеке. Уобичајена оркестрација
може и да ажурира README табеле језика, мигрира застареле фасцикле језика и
уклони преостале преводе. Прегледајте коначни diff. `-y` уклања интерактивне
упите; не проширује овлашћења корисника.

Структурирани напредак користи `co-op.translation.event.v1`. Прочитајте `type`, `stage_key`,
`language`, `current_path`, `completed`, као и `total` када постоји. Бројеви су специфични за
фазу. Прегледајте грешке и коначни извештај прегледа, а не само последњи догађај.
`--dry-run` не записује датотеку догађаја.

За прилагођене распореде користите јавни API. Ово функционише без ослањања на новије
CLI заставице за излазни директоријум:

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

Пажљиво прегледајте прилагођене распореде: ако дијагностика сматра генерисане преводе
изворним датотекама, проверите откривање и изузимања пре тумачења броја.
Немојте брисати преводе нити потискивати целу класу упозорења да би преглед прошао.

За постојећи MCP позовите `run_translation` са истим подешавањима и
`dry_run=true`да бисте извршили већ одобрени рад, поставите `dry_run=false` и
`confirm_write=true`Прегледајте `ok`, `error`, као и `events`. Након тога користите `run_review`
. Имена алата могу имати именски простор специфичан за хост.

## Markdown уз помоћ агента

Јавни Python API и MCP користе исти уговор о припреми/завршетку. Када користите Python,
сачувајте посао и преведене делове као UTF-8 JSON изван скенираног изворног кода ако
различите команде треба да деле стање. Не чувајте стање посла само у меморији
између процеса љуске.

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

`source_text` и `completed_translations` изнад су извор и стварни преводи које је обезбедио агент хоста. Они нису аутоматска петља добављача
документима. Ако одредиште мења релативне путање, позовите
пре чувања и прегледајте преписане примере кода: `rewrite_markdown_paths`
Са MCP-ом пошаљите цео оригинални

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

и преведене делове у `job` , а затим запишите враћени
`finish_markdown_agent_translation`, па `content`.

## Бележнице уз помоћ агента

Уместо тога користите `start_notebook_agent_translation(notebook, language_code, source_path)` и
`finish_notebook_agent_translation(job, translated_chunks)` . Преведите
враћене делове Markdown ћелија. Сачувајте ID-ове ћелија, код, излазе, бројеве извршавања
и метаподатке бележнице. Користите `rewrite_notebook_paths` за измењене путање.
Резултат завршетка чува JSON ниску у `result["notebook"]`; Markdown
користи `result["content"]`. Прегледајте `result["warnings"]`, рашчланите JSON бележнице
и упоредите ћелије које нису у Markdown формату са извором.

## Конфигурација и актуелна документација

Користите постојећу конфигурацију. За групне операције над репозиторијумом потребни су акредитиви за Azure OpenAI, OpenAI или
Anthropic; за текст на сликама потребан је и Azure AI Vision. Режим агента хоста
приказан изнад не користи акредитиве тих добављача.

- [Конфигурација добављача](https://azure.github.io/co-op-translator/configuration/)
- [Python API](https://azure.github.io/co-op-translator/api/)
- [Подешавање и алати за MCP](https://azure.github.io/co-op-translator/mcp/)
- [Референца за CLI](https://azure.github.io/co-op-translator/cli/)

Када се понашање разликује, погледајте помоћ инсталиране верзије и ове референце.
# Python API

Стабилни јавни Python API извози се из `co_op_translator.api`. Већина интеграција користи један од ових радних токова:

| Сценарио | Користите ово када | Главни API-ји |
| --- | --- | --- |
| Преведите појединачне датотеке или документе | Ваша апликација чита изворни садржај, позива Co-op Translator ради превођења и одлучује где ће сачувати резултат. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Припремите садржај за превођење помоћу агента домаћина | Ваш MCP хост или модел апликације преводиће делове, док ће Co-op Translator обавити њихово дељење и поновно састављање. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Преведите цело спремиште | Желите да се Python API понаша као CLI и обрађује откривање, путање излаза, метаподатке, чишћење и уписивање. | `run_translation` |

Већина модула нижег нивоа у `core`, `config`, `review`, као и `utils` представљају детаље имплементације које користе ове улазне тачке API-ја.

MCP клијенти користе исти јавни API преко [MCP сервера](mcp.md). Користите ову страницу када директно позивате Python, а водич за MCP када Co-op Translator нудите агенту или уређивачу. Ако бирате између CLI-ја, Python API-ја и MCP-а, почните од странице [Изаберите радни ток](workflows.md).

## Први ток рада са API-јјем

Почните овде ако позивате Co-op Translator из Python кода:

1. Конфигуришите LLM провајдера као што је описано у одељку [Конфигурација](configuration.md), осим ако само припремате Markdown или notebook делове за превођење помоћу агента домаћина.
2. Одлучите да ли ваша апликација управља улазно-излазним операцијама над датотекама I/O.
3. Користите API-је за садржај када ваша апликација чита и уписује појединачне датотеке.
4. Користите `run_translation` када Co-op Translator треба да обради спремиште као CLI.
5. Користите `run_review` након превођења ако су вам потребне детерминистичке провере у аутоматизацији.

| Циљ | API од ког почети |
| --- | --- |
| Преведите један Markdown низ или датотеку | `translate_markdown_content` |
| Преведите један notebook садржај | `translate_notebook_content` |
| Преведите једну слику | `translate_image_content` |
| Нека агент домаћин преводи Markdown или notebook делове | `start_markdown_agent_translation` или `start_notebook_agent_translation` |
| Препишите преведене везе након избора путање излаза | `rewrite_markdown_paths` или `rewrite_notebook_paths` |
| Преведите цело спремиште | `run_translation` |
| Прегледајте преведени излаз | `run_review` |

## Сценарио 1: Превођење појединачних датотека или докумената

Користите овај радни ток када већ имате датотеку, садржај уређивача, notebook садржај, MCP захтев или улаз из прилагођеног цевовода. Ваш код управља улазно-излазним операцијама над датотекама I/O:

1. Прочитајте изворни садржај.
2. Позовите API за превођење садржаја.
3. Опционално позовите API за преписивање путања ако ће преведени садржај бити уписан у фасциклу за преводе пројекта.
4. Сачувајте или вратите резултат из своје апликације.

API-ји за превођење садржаја не откривају пројекте, не уписују метаподатке, не додају одрицања од одговорности и не преписују аутоматски везе.

### Markdown датотека

```python
import asyncio
from pathlib import Path

from co_op_translator.api import (
    rewrite_markdown_paths,
    translate_markdown_content,
)


async def main() -> None:
    source_path = Path("docs/guide.md")
    target_path = Path("translations/ko/docs/guide.md")

    translated = await translate_markdown_content(
        source_path.read_text(encoding="utf-8"),
        "ko",
        {"source_path": source_path},
    )

    rewritten = rewrite_markdown_paths(
        translated,
        source_path=source_path,
        target_path=target_path,
        policy={
            "language_code": "ko",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["markdown", "images"],
        },
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

Ако се преведени Markdown неће налазити у структури пројекта Co-op Translator-а, прескочите `rewrite_markdown_paths` и директно сачувајте преведени низ.

### Notebook датотека

```python
import asyncio
from pathlib import Path

from co_op_translator.api import (
    rewrite_notebook_paths,
    translate_notebook_content,
)


async def main() -> None:
    source_path = Path("docs/tutorial.ipynb")
    target_path = Path("translations/ja/docs/tutorial.ipynb")

    translated_json = await translate_notebook_content(
        source_path.read_text(encoding="utf-8"),
        "ja",
        {"source_path": source_path},
    )

    rewritten_json = rewrite_notebook_paths(
        translated_json,
        source_path=source_path,
        target_path=target_path,
        policy={
            "language_code": "ja",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["notebook", "images"],
        },
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten_json, encoding="utf-8")


asyncio.run(main())
```

`translate_notebook_content` преводи Markdown ћелије и чува ћелије које нису у формату Markdown. Преписивање путања примењује се само на Markdown ћелије.

### Датотека слике

```python
from pathlib import Path

from co_op_translator.api import translate_image_content

source_path = Path("docs/images/hero.png")
target_path = Path("translated_images/fr/hero.png")

translated_image = translate_image_content(
    source_path,
    "fr",
    {
        "root_dir": ".",
        "fast_mode": False,
    },
)

target_path.parent.mkdir(parents=True, exist_ok=True)
translated_image.save(target_path)
```

`translate_image_content` чита изворну слику и враћа приказани `PIL.Image.Image`. Не уписује метаподатке преведене слике.

## Сценарио 2: Превођење целог спремишта

Користите овај радни ток када желите да се Python API понаша као `translate` CLI. `run_translation` открива подржане датотеке, преводи изабране типове садржаја, преписује путање, уписује излазне датотеке, ажурира метаподатке и обавља задатке одржавања превода, као што је чишћење.

`run_translation` је препоручена улазна тачка за оркестрацију пројекта. `translate_project` се извози као псеудоним за компатибилност са истим понашањем.

Преведите Markdown датотеке у тренутном спремишту на корејски и јапански:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

Преведите само notebook датотеке из одређеног корена пројекта:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

Прегледајте обим превода без уписивања датотека:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

Користите изричита подешавања извора, излаза, откривања и контекста за покретање агента:

```python
run_translation(
    language_codes="ko ja",
    source="docs",
    output="docs/i18n",
    include=["guides/**/*.md"],
    exclude=["archive/**"],
    markdown=True,
    context_file="translation-context.md",
    dry_run=True,
    plan_json_path="artifacts/translation-plan.json",
)
```

`source` и `output` су псеудоними за `root_dir` и `translations_dir`.
Заједнички механизам за разрешавање путања аутоматски искључује излазни директоријум смештен унутар
изворног директоријума. Контекстуални низ или UTF-8 датотека контекста умеће се после
обавезних правила за очување синтаксе, а пре изворног садржаја.

Преводите текстуалне датотеке паралелно унутар сваке фазе превођења:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` мора бити позитиван цео број, а подразумевана вредност је `1`. Ограничава број активних послова превођења
датотека/и језика, укључујући застареле преводе и језике који имају само README датотеку.
Постојећа истовременост обраде слика остаје непромењена, а корени и групе се и даље обрађују
секвенцијално. Изаберите ограничење које одговара квотама вашег провајдера; ово није
ограничивач броја захтева у минути. Резултати остају повезани са одговарајућим паром
датотеке/и језика чак и када се послови заврше другачијим редоследом.

Бележите структуриране догађаје о напретку ради интеграције:

```python
from co_op_translator.api import TranslationEvent, run_translation


def on_event(event: TranslationEvent) -> None:
    payload = event.to_dict()
    # Store payload in your job-event table or stream it to your UI.


run_translation(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    progress_callback=on_event,
)
```

Догађаји користе верзионисану шему `co-op.translation.event.v1`. Интеграције треба да
се ослањају на стабилна поља као што су `type` и `stage_key`, а не на текст конзоле намењен кориснику
или `stage_label`. Сваки догађај садржи `schema`, `type`,
`run_id`, као и `timestamp`; поља специфична за тип укључују датотеку и језик,
блок и покушај поновног покретања, напредак фазе, процене и коначне бројеве преведених и
неуспешно обрађених ставки. Догађаји не садрже акредитиве провајдера, упите нити
садржај преведених докумената.

Када је `plan_json_path` подешено, план користи
`co-op.translation.plan.v1`. Бележи разрешене путање, обрасце укључивања и искључивања,
језике, нове/застареле/и тренутне парове датотека и језика, процене и
да ли је потребан приступ провајдеру. План са више корена садржи `plans`
низ записа за сваки корен.

Преведите више корена садржаја једним позивом:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

Упишите преводе у изричито наведене излазне групе:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ja",
    markdown=True,
    groups=[
        ("./course-a", "./localized/course-a"),
        ("./course-b", "./localized/course-b"),
    ],
)
```

Користите резервисано место по језику ако сваки језик треба да има угнежђени поддиректоријум:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    groups=[
        ("./course", "./translations/<lang>/course"),
    ],
)
```

Ако ниједно од подешавања `markdown`, `notebook`, нити `images` није задато, API преводи све подржане типове: Markdown, notebook датотеке и слике.

<a id="configure-markdown-recovery-models"></a>

**Конфигуришите резервне моделе за Markdown**

Проследите имена распоређивања из првог конфигурисаног ресурса Azure OpenAI да бисте изабрали
примарни и резервни модел за покретање превођења у Python-у.

```python
from co_op_translator.api import MarkdownModelOptions, run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    markdown_models=MarkdownModelOptions(
        primary_deployment="markdown-primary",
        recovery_deployment="markdown-recovery",
        max_recovery_calls=20,
    ),
)
```

Ако примарно распоређивање два пута не прође провере излаза за део текста, Co-op
Translator једном користи резервно распоређивање за тај део. Ако је преводилац
потврдио почетак дела, шаље само део који недостаје. Ограничење важи
за све датотеке и групе у овом покретању. Када је затражено више језика,
ограничење се равномерно дели, а додатни позиви додељују се редом којим су
језици затражени. Ако је број језика већи од ограничења, сваки језик
може да искористи један позив докле год у покретању има преосталих позива.

Када провера положаја веза или кода не успе, поновни покушај преводи изменљиве
текстуалне фрагменте, поново их саставља у изворном Markdown-у и проверава
резултат. Када је за Markdown изричито подешено усмеравање модела, провера чува
првобитни редослед заштићених ознака веза и кода у сваком реду и одбацује нови
Markdown код уметнут изван тих ознака.

### Очувајте прихваћене људске измене помоћу провајдера стања превода

Подразумевано, Co-op Translator наставља рад на нивоу датотеке. Довршене датотеке са
одговарајућим хешевима извора се прескачу, а неуспеле датотеке поново се обрађују при следећем
покретању. Када Markdown извор застари, цео преведени фајл се поново генерише.
Трајно сачувано стање за наставак рада на нивоу блока тренутно није доступно. Хостоване
интеграције могу опционо да проследе `TranslationStateProvider` како би сачувале људске
измене у изворним блоковима који се нису променили.

Провајдер испоручује последњи прихваћени пар изворног и/циљног текста и бележи сваки нови
кандидат. За прихватање је одговорна интеграција — на пример,
након спајања захтева за повлачење превода:

```python
from pathlib import Path

from co_op_translator.api import (
    TranslationBaseline,
    TranslationUpdate,
    run_translation,
)


class DatabaseTranslationState:
    def load_baseline(
        self,
        *,
        source_path: Path,
        translation_path: Path,
        language_code: str,
    ) -> TranslationBaseline | None:
        row = load_accepted_translation(
            source_path=source_path,
            translation_path=translation_path,
            language_code=language_code,
        )
        if row is None:
            return None
        return TranslationBaseline(
            source_text=row.source_text,
            target_text=row.target_text,
            revision=row.accepted_revision,
        )

    def record_candidate(
        self,
        *,
        source_path: Path,
        translation_path: Path,
        language_code: str,
        source_text: str,
        target_text: str,
        update: TranslationUpdate,
    ) -> None:
        save_translation_candidate(
            source_path=source_path,
            translation_path=translation_path,
            language_code=language_code,
            source_text=source_text,
            target_text=target_text,
            mode=update.mode,
            fallback_reason=update.fallback_reason,
        )


run_translation(
    language_codes="ko",
    root_dir="./course",
    markdown=True,
    translation_state_provider=DatabaseTranslationState(),
)
```

За Markdown датотеке са важећом прихваћеном основном верзијом, Co-op Translator поравнава
блокове Markdown-а највишег нивоа. Непромењени изворни блокови поново користе тренутне преведене
блокове, укључујући измене које су унели људи; измењени или додати изворни блокови шаљу се
на превођење; обрисани изворни блокови се уклањају. Ако је поравнање двосмислено,
ако се структура циљног текста променила, ако превод блока није важећи или ако основна верзија
није доступна, Co-op Translator безбедно прелази на постојећи поступак
превођења целе датотеке.

Овај API чува стање превода докумената, а не вишејезичну меморију фраза или
сегмената између докумената. Тренутно се примењује на превођење Markdown пројеката.
Понашање за notebook датотеке и слике остаје непромењено. Прослеђивање опције `update=True`
и даље захтева потпуну регенерацију.

Ако једна или више датотека не могу да се преведу, `run_translation` након завршетка радног тока пројекта покреће се
`PartialTranslationError` уместо да се
пријави успешно покретање са недостајућим излазом. Њена поља `translated`, `failed`,
и `errors` описују делимични резултат. Интеграције треба да задрже
претходно прихваћено стање превода за неуспешне датотеке.

## Прегледајте преведени излаз

`run_review` покреће детерминистичке провере превода без LLM или Vision акредитива.

!!! напомена „Бета“
    `run_review` је бета API за детерминистички преглед. Не позива провајдере модела нити уписује датотеке, али шеме провера и проблема могу да се мењају.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

Након превођења само README датотека, користите исти опсег за преглед:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` прегледа само `README.md` у оквиру сваког конфигурисаног изворног корена,
укључујући прилагођене `groups` и излазне директоријуме. Остали документи и угнежђене
README датотеке се искључују. Ако недостаје изворна README датотека, покреће се `ValueError`; неуспешне
провере превода покрећу `RuntimeError`.

Прегледајте само датотеке измењене у односу на основну референцу и испишите излаз у формату GitHub Flavored Markdown:

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    changed_from="origin/main",
    output_format="github",
)
```

## Примери API-ја за копирање и лепљење

Преведите Markdown садржај без уписивања датотека:

```python
import asyncio

from co_op_translator.api import translate_markdown_content


async def main() -> None:
    translated = await translate_markdown_content(
        "# Hello\n\nWelcome to the course.",
        "ko",
    )
    print(translated)


asyncio.run(main())
```

Превођење Markdown-а штити ограђени, увучени и уметнути код, HTTP(S) URL-ове,
одредишта фрагмената GitHub-а, одредишта Markdown веза и слика, као и
`href`/`src` HTML атрибуте пре слања текста моделу. Видљиве ознаке веза,
HTML текст и околни прозни садржај остају преводиви. Називе променљивих окружења,
команде љуске, путање датотека и програмске идентификаторе ставите у кодне
распоне или дајте изричита упутства за очување преко `context` или
`context_file`.

Преведите и препишите Markdown везе:

```python
import asyncio

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


async def main() -> None:
    translated = await translate_markdown_content(
        "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
        "ko",
        {"source_path": "docs/guide.md"},
    )
    rewritten = rewrite_markdown_paths(
        translated,
        source_path="docs/guide.md",
        target_path="translations/ko/docs/guide.md",
        policy={
            "language_code": "ko",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["markdown", "images"],
        },
    )
    print(rewritten)


asyncio.run(main())
```

Преведите спремиште из Python-а:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

Преведите више корена:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=[
        "./docs",
        "./labs",
    ],
)
```

Очувајте термине из речника:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    markdown=True,
    glossaries=[
        "Co-op Translator",
        "Azure AI Foundry",
        "GitHub Actions",
    ],
)
```

## Јавне улазне тачке

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    finish_markdown_agent_translation,
    finish_notebook_agent_translation,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    start_markdown_agent_translation,
    start_notebook_agent_translation,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

::: co_op_translator.api.translate_markdown_content

::: co_op_translator.api.translate_notebook_content

::: co_op_translator.api.translate_image_content

::: co_op_translator.api.start_markdown_agent_translation

::: co_op_translator.api.finish_markdown_agent_translation

::: co_op_translator.api.start_notebook_agent_translation

::: co_op_translator.api.finish_notebook_agent_translation

::: co_op_translator.api.rewrite_markdown_paths

::: co_op_translator.api.rewrite_notebook_paths

::: co_op_translator.api.MarkdownTranslationOptions

::: co_op_translator.api.NotebookTranslationOptions

::: co_op_translator.api.ImageTranslationOptions

::: co_op_translator.api.TranslationBaseline

::: co_op_translator.api.TranslationStateProvider

::: co_op_translator.api.TranslationUpdate

::: co_op_translator.api.run_translation

::: co_op_translator.api.translate_project

::: co_op_translator.api.run_review

## API-ји за превођење садржаја

API-ји за превођење садржаја намењени су интеграцијама које већ имају садржај у меморији, као што су проширење уређивача, MCP алат, обрађивач notebook датотека или прилагођени цевовод.

| Функција | Улаз | Излаз | Датотека I/O | Напомене |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | Не | Асинхроно. Преводи само Markdown садржај. Не преписује везе, не уписује метаподатке нити додаје одрицања од одговорности. |
| `translate_notebook_content` | Notebook JSON `str` или `dict` | Notebook JSON `str` | Не | Асинхроно. Преводи Markdown ћелије и чува ћелије које нису у формату Markdown. Не преписује везе, не уписује метаподатке нити додаје одрицања од одговорности. |
| `translate_image_content` | Путања слике | `PIL.Image.Image` | Чита само изворну слику | Синхроно. Издваја и преводи текст са слике, а затим враћа приказану слику. Не чува метаподатке преведене слике. |

`translate_markdown_content` и `translate_notebook_content` прихватају опциони `source_path` преко својих опција. Путања се прослеђује преводиоцу као контекст; позиваоци су и даље одговорни за сва пројектно специфична прилагођавања путање након превођења.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

Исте опције могу се проследити и као речници:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## API-ји за превођење уз помоћ агента

API-ји за превођење уз помоћ агента не позивају конфигурисаног LLM добављача из Co-op Translator-а. Они припремају делове Markdown-а или бележнице које ће превести агент домаћин, а затим од преведених делова поново састављају коначни садржај.

| Функција | Намена |
| --- | --- |
| `start_markdown_agent_translation` | Враћа самосталан Markdown задатак са деловима, упутствима и стањем потребним за поновно састављање. |
| `finish_markdown_agent_translation` | Поново саставља Markdown из задатка и делова које је превео агент домаћин. |
| `start_notebook_agent_translation` | Враћа задатак за бележницу са деловима Markdown ћелија за превођење агента домаћина. |
| `finish_notebook_agent_translation` | Поново саставља JSON бележнице уз очување ћелија кода, излаза и метаподатака. |

Овај ток рада је првенствено намењен MCP домаћинима. Ако вам је потребно превођење продукционог спремишта при коме Co-op Translator управља позивима добављача, користите `translate_markdown_content`, `translate_notebook_content`, или `run_translation`.

## API-ји за преписивање путања

API-ји за преписивање путања не обављају превођење. Они ажурирају везе и путање у frontmatter-у након што позиваоци утврде изворну путању, преведену циљну путању и структуру пројекта.

| Функција | Обухват | Напомене |
| --- | --- | --- |
| `rewrite_markdown_paths` | Тело Markdown документа и frontmatter | Преписује Markdown везе и подржана поља путања у frontmatter-у за преведени циљ. |
| `rewrite_notebook_paths` | Markdown ћелије у JSON бележнице | Примењује преписивање Markdown путања на сваку Markdown ћелију, а ћелије које нису Markdown оставља непромењене. |

Аргумент `policy` може бити речник са следећим пољима:

| Поље | Обавезно | Намена |
| --- | --- | --- |
| `language_code` | Да | Код циљног језика, на пример `"ko"` или `"pt-BR"`. |
| `root_dir` | Не | Коренски директоријум изворног пројекта. Подразумевана вредност је `"."`. |
| `translations_dir` | Не | Излазни директоријум за преведени текст. Подразумевана вредност је `translations` унутар `root_dir`. |
| `translated_images_dir` | Не | Излазни директоријум за преведене слике. Подразумевана вредност је `translated_images` унутар `root_dir`. |
| `translation_types` | Не | Омогућене врсте превођења. Подразумевано су омогућени Markdown, бележнице и слике. |
| `lang_subdir` | Не | Опциони поддиректоријум унутар сваког директоријума за језик. |

## Параметри превођења пројекта

| Параметар | Тип | Подразумевано | Намена |
| --- | --- | --- | --- |
| `language_codes` | `str` | Обавезно | Кодови циљних језика раздвојени размаком, на пример `"ko ja fr"`, или `"all"`. Алијасни кодови се нормализују у канонске вредности BCP 47. |
| `root_dir` | `str` | `"."` | Коренски директоријум пројекта за један циљ превођења. Занемарује се када су наведени `root_dirs` или `groups` . |
| `source` | `str \| Path \| None` | `None` | Алијас за `root_dir` за један циљ превођења. |
| `update` | `bool` | `False` | Обриши и поново направи постојеће преводе за изабране језике. |
| `images` | `bool` | `False` | Укључи превођење слика помоћу [конфигурисаног добављача](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Укључи превођење Markdown-а. |
| `notebook` | `bool` | `False` | Укључи превођење Jupyter бележница. |
| `debug` | `bool` | `False` | Омогући евидентирање отклањања грешака. |
| `save_logs` | `bool` | `False` | Чувај датотеке евиденције нивоа DEBUG у основном `logs/` директоријуму. |
| `yes` | `bool` | `True` | Аутоматски потврђуј упите за програмску употребу и употребу у CI окружењу. |
| `add_disclaimer` | `bool` | `False` | Додај одрицања одговорности за машинско превођење у преведене Markdown документе и бележнице. |
| `translations_dir` | `str \| None` | `None` | Прилагођени излазни директоријум за преведени текст. Релативне путање се разрешавају у односу на сваки коренски директоријум. |
| `output` | `str \| Path \| None` | `None` | Алијас за `translations_dir`. |
| `image_dir` | `str \| None` | `None` | Прилагођени излазни директоријум за преведене слике. Релативне путање се разрешавају у односу на сваки коренски директоријум. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Више коренских директоријума који деле иста подешавања излаза. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Експлицитни `(root_dir, translations_dir)` парови. Имају предност над `root_dirs`. |
| `repo_url` | `str \| None` | `None` | URL спремишта који се користи при приказивању упутстава за језичку табелу у README-у. |
| `glossaries` | `Iterable[str] \| None` | `None` | Термини из речника које треба сачувати током превођења. Дупликати и празни термини се нормализују. |
| `dry_run` | `bool` | `False` | Процени обим превођења и прикажи преглед понашања при миграцији без уписивања датотека. |
| `concurrency` | `int` | `1` | Максималан број истовремених превода текстуалних датотека по језику/у свакој фази. Мора бити позитиван цео број; не мења паралелност обраде слика. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Опциони називи Azure имплементација и буџет за обнављање Markdown делова који важи за цело покретање. |
| `include` | `Iterable[str] \| None` | `None` | Укључи изворне путање које одговарају било ком наведеном обрасцу glob. |
| `exclude` | `Iterable[str] \| None` | `None` | Искључи изворне путање које одговарају било ком наведеном обрасцу glob. Разрешено излазно стабло се увек искључује ако се налази унутар изворног стабла. |
| `context` | `str \| None` | `None` | Терминолошке и стилске смернице које се примењују након обавезних синтаксичких правила. |
| `context_file` | `str \| Path \| None` | `None` | UTF-8 датотека која садржи контекст за превођење. Када је подешен и `context` , садржај датотеке се додаје иза њега. |
| `progress_callback` | `Callable \| None` | `None` | Прима објекте `co-op.translation.event.v1` . |
| `json_events_path` | `str \| Path \| None` | `None` | Записује догађаје напретка у формату NDJSON. Онемогућено током пробног покретања. |
| `plan_json_path` | `str \| Path \| None` | `None` | Записује план `co-op.translation.plan.v1` , укључујући и током пробног покретања. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | Опциони адаптер за чување прихваћене основне верзије и кандидата ради постепених ажурирања Markdown-а. Ако се изостави, задржава се постојеће понашање са целом датотеком. |

## Параметри прегледа

`run_review` намерно одражава потпис функције `run_translation` кад год је то могуће, како би аутоматизација могла да прелази између токова рада за превођење и преглед уз минимално гранање.

| Параметар | Тип | Подразумевано | Намена |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | Језички директоријуми за преглед. Прихватају се ниске раздвојене размаком и итерабилни објекти. `"all"` прегледа све пронађене језике превода. |
| `root_dir` | `str` | `"."` | Коренски директоријум пројекта за један циљ прегледа. Занемарује се када су наведени `root_dirs` или `groups` . |
| `markdown` | `bool` | `False` | Укључи изворне Markdown и MDX датотеке. |
| `notebook` | `bool` | `False` | Укључи изворне датотеке Jupyter бележница. |
| `images` | `bool` | `False` | Резервисано ради усклађености са опцијама превођења. Референце веза ка сликама проверавају се из Markdown-а. |
| `translations_dir` | `str \| None` | `None` | Прилагођени излазни директоријум за преведени текст. Релативне путање се разрешавају у односу на сваки коренски директоријум. |
| `include` | `Iterable[str] \| None` | `None` | Укључи изворне путање које одговарају било ком наведеном обрасцу glob. |
| `exclude` | `Iterable[str] \| None` | `None` | Искључи изворне путање које одговарају било ком наведеном обрасцу glob. Угнежђено излазно стабло се аутоматски искључује. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Више коренских директоријума који деле иста подешавања излаза. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Експлицитни `(root_dir, translations_dir)` парови. Имају предност над `root_dirs`. |
| `changed_from` | `str \| None` | `None` | Git референца којом се преглед ограничава на изворне датотеке које су измењене. |
| `readme_only` | `bool` | `False` | Прегледај само `README.md` у оквиру сваког изворног коренског директоријума. Ако изворни README недостаје, јавља се грешка `ValueError`. |
| `output_format` | `str` | `"text"` | Излазни формат прегледа. Подржане вредности су `"text"`, `"github"`, и `"json"`. |
| `fail_on_warnings` | `bool` | `False` | Третирај упозорења као грешке, поред постојећих грешака. |
| `debug` | `bool` | `False` | Омогући евидентирање отклањања грешака. |
| `save_logs` | `bool` | `False` | Чувај датотеке евиденције нивоа DEBUG у основном `logs/` директоријуму. |

Ако ништа од `markdown`, `notebook`, или `images` није подешено, API прегледа Markdown, бележнице и референце веза ка сликама када је то применљиво. Преглед не позива LLM добављача и не захтева API кључеве.

Излаз JSON прегледа користи `co-op.translation.verification.v1`. Приказује
разрешене изворне датотеке и језике, статус и број проблема, логичке вредности за
свежину извора, структуру Markdown-а, привидну потпуност, заштићене
литерале и везе, а затим структурисане записе о проблемима. Откривање недостајућих блокова,
дуплираних блокова и сумњиво непреведеног текста користи детерминистичке
хеуристике. Ове провере означавају вероватна оштећења или изостављања; оне не мере
језичку исправност нити стилски квалитет.

## Захтеви за конфигурацију

API-ји за превођење који користе добављача захтевају конфигурацију добављача пре превођења:

- За превођење Markdown-а и бележница потребан је LLM добављач. Конфигуришите Azure OpenAI, OpenAI или Anthropic.
- За превођење слика користи се [конфигурисани добављач слика](configuration.md#azure-ai-vision).
- `run_translation` обављају се лагане провере повезаности пре него што започне превођење пројекта.
- API-ји за превођење уз помоћ агента `start_*_agent_translation` и `finish_*_agent_translation` не позивају LLM добављаче Co-op Translator-а. Апликација домаћин или MCP агент преводи припремљене делове.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, и `run_review` су детерминистички и не захтевају акредитиве добављача.

Обавезне Azure OpenAI променљиве:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Обавезне OpenAI променљиве:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

Обавезне Anthropic променљиве:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` и `ANTHROPIC_MAX_TOKENS` су опционе. Microsoft Agent Framework је подразумевани клијент модела за све добављаче почев од Co-op Translator 0.22.0. Семантички кернел (Semantic Kernel) и даље може привремено да се изабере помоћу `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, али се тиме генерише упозорење о застаревању; погледајте [конфигурацију](configuration.md#model-client-backend) за план постепеног уклањања.

Подразумевано, за слике се користи [GPT-6.1 Terra на Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Да бисте уместо тога користили засебан OCR, конфигуришите Document Intelligence Read на следећи начин.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` детерминистичан је и не захтева конфигурацију LLM-а или Azure AI Vision-а.

## Напомене о понашању

- API-ји за превођење садржаја држе превођење одвојеним од преобликовања путања пројекта. Позовите `rewrite_markdown_paths` или `rewrite_notebook_paths` изричито када је потребно прилагодити везе релативне у односу на пројекат циљној локацији у преведеном садржају.
- API-ји за оркестрацију пројеката додају пројектно понашање око превођења садржаја, укључујући откривање датотека, уписивање, преобликовање путања, метаподатке, чишћење и опционална одрицања одговорности.
- `run_translation` приказује напредак и резимее процена преко истог извештавача заснованог на Rich-у који користи CLI. Неинтерактивни излаз прелази на обичан текст.
- `dry_run=True` израчунава процене користећи виртуелна ажурирања README-ја, али не уписује README нити датотеке превода.
- `groups` се обрађују секвенцијално. Пре почетка рада приказује се једна збирна процена.
- Када је изабрано превођење слика, недостатак конфигурације Vision-а изазива грешку пре почетка превођења.
- Постојеће фасцикле језика засноване на алијасима се откривају и могу да се мигрирају на канонске називе фасцикли језика током извршавања.
- `run_review` не успева ако недостају преведене датотеке, ако недостају или су застарели метаподаци превода, ако је неисправан frontmatter Markdown-а/блокове кода и неважећи JSON преведених notebook датотека.
- `run_review` пријављује недостајуће локалне циљеве Markdown и сликовних веза као упозорења подразумевано.

## Интерни ток позива

API делегира на исту основну имплементацију коју користи CLI:

Превођење:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`или `translate_image_content` за превођење у меморији.
2. `co_op_translator.api.translation.rewrite_markdown_paths` или `rewrite_notebook_paths` за накнадну обраду путања по изричитом захтеву.
3. `co_op_translator.api.translation.run_translation` за потпуну оркестрацију пројекта.
4. `co_op_translator.config.Config`, `LLMConfig`и `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Усмерени миксини за превођење пројеката за Markdown, notebook датотеке и слике.
8. Преводиоци за Markdown, notebook датотеке, текст и слике у `co_op_translator.core`.

Преглед:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. Детерминистичке провере у `co_op_translator.review.checks`

Следеће класе су корисне за одржаваоце, али се не извозе као стабилан API на нивоу пакета.

| Класа | Модул | Одговорност |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | Координише превођење на нивоу пројекта, управљање директоријумима, нормализацију метаподатака по језику и делегирање преводиоцима за Markdown, notebook датотеке и слике. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Обавља асинхрону обраду датотека за Markdown, notebook датотеке, слике, откривање застарелих датотека и ажурирање метаподатака превода. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Оркестрира читање Markdown датотека, превођење садржаја, преобликовање путања, метаподатке, одрицања одговорности и уписивање. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | Оркестрира читање notebook датотека, превођење Markdown ћелија, преобликовање путања, метаподатке, одрицања одговорности и уписивање. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | Оркестрира откривање изворних слика, превођење слика, излазне путање, метаподатке и уписивање. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | Проналази парове преведених Markdown датотека, процењује квалитет превода и чита метаподатке о поузданости за токове рада поправке са ниским нивоом поузданости. |
| `ReviewRunner` | `co_op_translator.review.runner` | Координише детерминистичке провере прегледа изворних датотека, циљних језика и конфигурисаних корена превода. |
| `ReviewTarget` | `co_op_translator.review.targets` | Описује изворни корен и директоријум излазних превода који се прегледа за тај корен. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | Открива застареле фасцикле језика засноване на алијасима и припрема планове миграције на канонске фасцикле BCP 47. |
| `Config` | `co_op_translator.config.base_config` | Учитава `.env` датотеке и проверава да ли су конфигурисани обавезни LLM и опционални Vision провајдери. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Аутоматски открива Azure OpenAI, OpenAI или Anthropic, проверава обавезне променљиве окружења и покреће провере повезаности провајдера. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | Открива изабраног провајдера слика и покреће провере повезаности за превођење слика. |
# Python API

Стабилният публичен Python API се експортира от `co_op_translator.api`. Повечето интеграции използват един от следните начини на работа:

| Сценарий | Кога да го използвате | Основни API |
| --- | --- | --- |
| Превод на отделни файлове или документи | Приложението ви чете изходното съдържание, извиква Co-op Translator за превод и избира къде да запише резултата. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Подготовка на съдържание за превод от хост-агент | Вашият MCP хост или модел на приложението ще превежда фрагментите, а Co-op Translator ще се погрижи за разделянето на фрагменти и сглобяването им. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Превод на цяло хранилище | Искате Python API да работи като CLI и да се справя с откриването на файлове, пътищата за изход, метаданните, почистването и записването. | `run_translation` |

Повечето нисконивови модули в `core`, `config`, `review`, както и `utils` са подробности по реализацията, използвани от тези входни точки на API.

MCP клиентите използват същия публичен API чрез [MCP сървъра](mcp.md). Използвайте тази страница, когато извиквате Python директно, а ръководството за MCP — когато предоставяте Co-op Translator на агент или редактор. Ако се колебаете между CLI, Python API и MCP, започнете с [Избор на работен процес](workflows.md).

## Първи стъпки с API

Започнете оттук, ако извиквате Co-op Translator от Python код:

1. Конфигурирайте доставчик на LLM, както е описано в [Конфигурация](configuration.md), освен ако не подготвяте само фрагменти от Markdown или notebook за превод от хост-агент.
2. Решете дали приложението ви управлява файловия вход/и изхода.
3. Използвайте API за съдържание, когато приложението ви чете и записва отделни файлове.
4. Използвайте `run_translation` , когато Co-op Translator трябва да обработи хранилище като CLI.
5. Използвайте `run_review` след превода, ако се нуждаете от детерминистични проверки в автоматизацията.

| Цел | API, с което да започнете |
| --- | --- |
| Превод на низ или файл с Markdown | `translate_markdown_content` |
| Превод на съдържание на notebook | `translate_notebook_content` |
| Превод на изображение | `translate_image_content` |
| Превод на фрагменти от Markdown или notebook от хост-агент | `start_markdown_agent_translation` или `start_notebook_agent_translation` |
| Пренаписване на преведените връзки след избора на изходен път | `rewrite_markdown_paths` или `rewrite_notebook_paths` |
| Превод на цялото хранилище | `run_translation` |
| Проверка на преведения изход | `run_review` |

## Сценарий 1: Превод на отделни файлове или документи

Използвайте този работен процес, когато вече разполагате с файл, буфер на редактора, съдържание на notebook, MCP заявка или входни данни от персонализиран конвейер. Вашият код управлява файловия вход/и изхода:

1. Прочетете изходното съдържание.
2. Извикайте API за превод на съдържание.
3. По избор извикайте API за пренаписване на пътища, ако преведеното съдържание ще бъде записано в папка за превод на проект.
4. Запишете или върнете резултата от приложението си.

API за превод на съдържание не откриват проекти, не записват метаданни, не добавят откази от отговорност и не пренаписват връзки автоматично.

### Markdown файл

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

Ако преведеният Markdown няма да се намира в структура на проект Co-op Translator, пропуснете `rewrite_markdown_paths` и запишете преведения низ директно.

### Notebook файл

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

`translate_notebook_content` превежда Markdown клетките и запазва клетките, които не са Markdown. Пренаписване на пътища се прилага само към Markdown клетките.

### Файл с изображение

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

`translate_image_content` чита изходното изображение и връща рендериран `PIL.Image.Image`. Не записва метаданни за преведеното изображение.

## Сценарий 2: Превод на цялото хранилище

Използвайте този работен процес, когато искате Python API да работи като `translate` CLI. `run_translation` открива поддържаните файлове, превежда избраните типове съдържание, пренаписва пътищата, записва изходните файлове, актуализира метаданните и изпълнява задачи по поддръжката на превода, като например почистване.

`run_translation` е предпочитаната входна точка за оркестриране на проекти. `translate_project` се експортира като псевдоним за съвместимост със същото поведение.

Преведете Markdown файловете в текущото хранилище на корейски и японски:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

Преведете само notebook файловете от конкретна основна папка на проекта:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

Прегледайте обема на превода, без да записвате файлове:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

Задайте изрично източника, изхода, настройките за откриване и контекста за изпълнение от агент:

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

`source` и `output` са псевдоними на `root_dir` и `translations_dir`.
Общият разрешител на пътища автоматично изключва изходна папка, вложена
в източника. Контекстен низ или UTF-8 файл с контекст се вмъква след
задължителните правила за запазване на синтаксиса и преди изходното съдържание.

Превеждайте текстови файлове едновременно във всеки етап на превода:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` трябва да е положително цяло число; стойността по подразбиране е `1`. То ограничава броя на активните
файл–език/задачи, включително остарелите преводи и езиците само за README.
Изображенията запазват съществуващата си степен на едновременност, а кореновите папки и групите продължават да се изпълняват
последователно. Изберете ограничение, което отговаря на квотите на вашия доставчик; това не е ограничител на заявките
в минута. Резултатите остават свързани със съответната входна двойка
файл–/език, дори когато задачите завършват извън реда си.

Записвайте структурирани събития за напредъка на интеграция:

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

Събитията използват версионираната схема `co-op.translation.event.v1`. Интеграциите трябва да
разчитат на стабилни полета, като `type` и `stage_key`, а не на предназначения за потребителя
текст на конзолата или `stage_label`. Всяко събитие съдържа `schema`, `type`,
`run_id`и `timestamp`; специфичните за типа полета включват файл и език,
блок и опит за повторение, напредък на етапа, оценки, както и крайните бройки на преведените и
неуспешните файлове. Събитията не съдържат идентификационни данни на доставчика, подкани или
съдържание на преведени документи.

Когато е зададено `plan_json_path` , планът използва
`co-op.translation.plan.v1`. В него се записват разрешените пътища, шаблоните за включване и изключване,
езиците, новите/и остарелите/текущи двойки файл–език, оценките и
дали е необходим достъп до доставчика. Планът за множество коренови папки съдържа `plans`
масив от записи за всяка коренова папка.

Преведете няколко корена на съдържание с едно извикване:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

Записвайте преводите в изрично зададени изходни групи:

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

Използвайте заместител за всеки език, когато всеки език трябва да съдържа вложена поддиректория:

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

Ако не е зададено нито едно от `markdown`, `notebook`, нито `images` , API превежда всички поддържани типове: Markdown, notebook и изображения.

<a id="configure-markdown-recovery-models"></a>

**Конфигуриране на резервни модели за Markdown**

Подайте имената на внедряванията от първия конфигуриран ресурс Azure OpenAI, за да изберете
основен и резервен модел за изпълнение на превода в Python.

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

Ако внедряването на основния модел се провали два пъти при проверките на резултата от фрагмент, Co-op
Translator използва резервното внедряване веднъж за този фрагмент. Ако преводачът
е проверил началото на фрагмента, се изпраща само липсващата част. Бюджетът
се прилага за всички файлове и групи в това изпълнение. Когато са заявени няколко езика,
бюджетът се разпределя поравно, а допълнителните извиквания се задават според
реда на заявките. Ако броят на езиците надвишава бюджета, всеки език
може да използва едно извикване, докато в изпълнението има наличен бюджет.

Когато проверката на разположението на връзките или кода е неуспешна, повторният опит превежда редактируемите
текстови фрагменти, сглобява ги отново в оригиналния Markdown и проверява
резултата. При изрично маршрутизиране на Markdown към модел проверката запазва
първоначалния ред на защитените маркери за връзки и код на всеки ред и отхвърля нов
Markdown код, добавен извън тези маркери.

### Запазване на приети човешки редакции чрез доставчик на състоянието на превода

По подразбиране Co-op Translator възобновява работата на ниво файл. Завършените файлове със
съвпадащи хешове на източника се пропускат, а неуспешните файлове се опитват отново при следващото
изпълнение. Когато Markdown източникът е остарял, целият преведен файл се генерира отново.
Постоянно съхранявано състояние за възобновяване на ниво блок понастоящем не е налично. Хостваните
интеграции могат по избор да подадат `TranslationStateProvider` за запазване на човешките
редакции в изходните блокове, които не са се променили.

Доставчикът предоставя последната приета двойка източник–/цел и записва всеки нов
кандидат. Приемането остава отговорност на интеграцията — например
след сливане на заявка за изтегляне на превод:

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

За Markdown файлове с валидна приета базова версия Co-op Translator съгласува
блоковете от Markdown на най-горно ниво. Непроменените изходни блокове използват отново текущите преведени
блокове, включително редакциите на хора; променените или добавените изходни блокове се изпращат
за превод; изтритите изходни блокове се премахват. Ако съгласуването е нееднозначно,
структурата на целевия текст се е променила, преводът на блок е невалиден или няма налична базова версия,
Co-op Translator безопасно преминава към съществуващия път за превод на
целия файл.

Този API съхранява състояние на превод на документ, а не памет за превод на фрази или
сегменти между документи. Понастоящем се прилага към превод на Markdown
проекти. Поведението при notebook и изображения не се променя. Подаването на `update=True`
все пак изисква пълно генериране отново.

Ако преводът на един или повече файлове е неуспешен, `run_translation` извежда
`PartialTranslationError` след приключване на работния процес на проекта, вместо да
отчете успешно изпълнение с липсващ изход. Полетата `translated`, `failed`,
и `errors` описват частичния резултат. Интеграциите трябва да запазят
предишното прието състояние на превода за неуспешните файлове.

## Проверка на преведения изход

`run_review` изпълнява детерминистични проверки на превода без идентификационни данни за LLM или Vision.

!!! бележка "Бета"
    `run_review` е бета API за детерминистична проверка. Той не извиква доставчици на модели и не записва файлове, но проверките и схемите за проблеми може да се променят.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

След превод само на README файловете използвайте същия обхват за проверката:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` проверява само `README.md` във всяка конфигурирана основна папка на източника,
включително персонализираните `groups` и изходните папки. Други документи и вложени
файлове README се изключват. Ако изходният README липсва, се извежда `ValueError`; неуспешните
проверки на превода извеждат `RuntimeError`.

Проверете само файловете, променени спрямо базов ref, и покажете резултата във форматирането на GitHub:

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

## Примери за API за копиране и поставяне

Превод на Markdown съдържание без записване във файлове:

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

Преводът на Markdown защитава оградения, отстъпения и вграден код, HTTP(S) URL адреси,
фрагментните адреси на GitHub, адресите на връзки и изображения в Markdown и HTML атрибутите, преди да изпрати текста към модела. Видимите
`href`/`src` етикети на връзките, HTML текстът и околният текст остават преводими. Поставяйте имената на променливите на средата,
командите на обвивката, файловите пътища и програмните идентификатори в кодови
фрагменти или давайте изрични указания за запазването им чрез
или `context` Превод и пренаписване на Markdown връзки:
`context_file`.

Превод на хранилище от Python:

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

Превод на няколко корена:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

Запазване на термините от глосара:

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

Публични входни точки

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

## API за превод на съдържание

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

## API за превод на съдържание

API за превод на съдържание са предназначени за интеграции, които вече разполагат със съдържанието в паметта, например разширение за редактор, MCP инструмент, обработчик на notebook или персонализиран конвейер.

| Функция | Вход | Изход | Файлов/вход/изход | Бележки |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | Не | Асинхронен. Превежда само Markdown съдържание. Не пренаписва връзки, не записва метаданни и не добавя откази от отговорност. |
| `translate_notebook_content` | JSON на notebook `str` или `dict` | JSON на notebook `str` | Не | Асинхронен. Превежда Markdown клетките и запазва клетките, които не са Markdown. Не пренаписва връзки, не записва метаданни и не добавя откази от отговорност. |
| `translate_image_content` | Път до изображението | `PIL.Image.Image` | Чете само изходното изображение | Синхронно. Извлича и превежда текста от изображението, след което връща визуализирано изображение. Не записва метаданни за преведеното изображение. |

`translate_markdown_content` и `translate_notebook_content` приемат незадължителен `source_path` чрез своите опции. Пътят се предава на преводача като контекст; отговорността за всяко специфично за проекта пренаписване на пътя след превода остава на извикващите.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

Същите опции могат да се предават и като речници:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## API за превод с помощта на агент

API с помощта на агент не извикват конфигурирания LLM доставчик от Co-op Translator. Те подготвят фрагменти Markdown или notebook за превод от хост агент, след което възстановяват окончателното съдържание от преведените фрагменти.

| Функция | Предназначение |
| --- | --- |
| `start_markdown_agent_translation` | Връща самостоятелно задание Markdown с фрагменти, подкани и състояние за възстановяване. |
| `finish_markdown_agent_translation` | Възстановява Markdown от задание и фрагменти, преведени от хост агент. |
| `start_notebook_agent_translation` | Връща задание за notebook с фрагменти от Markdown клетки за превод от хост агент. |
| `finish_notebook_agent_translation` | Възстановява JSON на notebook, като запазва клетките с код, изходите и метаданните. |

Този работен процес е предназначен основно за MCP хостове. Ако ви е необходим превод на производствено хранилище, при който Co-op Translator управлява извикванията към доставчика, използвайте `translate_markdown_content`, `translate_notebook_content`, или `run_translation`.

## API за пренаписване на пътища

API за пренаписване на пътища не извършват превод. Те актуализират връзките и пътищата във frontmatter, след като извикващите знаят изходния път, пътя на преведената цел и структурата на проекта.

| Функция | Обхват | Бележки |
| --- | --- | --- |
| `rewrite_markdown_paths` | Тяло и frontmatter на Markdown | Пренаписва връзките в Markdown и поддържаните полета за пътища във frontmatter за преведената цел. |
| `rewrite_notebook_paths` | Markdown клетки в JSON на notebook | Прилага пренаписване на пътища Markdown към всяка Markdown клетка и оставя клетките, които не са Markdown, непроменени. |

Аргументът `policy` може да бъде речник със следните полета:

| Поле | Задължително | Предназначение |
| --- | --- | --- |
| `language_code` | Да | Код на целевия език, например `"ko"` или `"pt-BR"`. |
| `root_dir` | Не | Коренова директория на изходния проект. По подразбиране е `"."`. |
| `translations_dir` | Не | Изходна директория за текстов превод. По подразбиране е `translations` в `root_dir`. |
| `translated_images_dir` | Не | Изходна директория за преведените изображения. По подразбиране е `translated_images` в `root_dir`. |
| `translation_types` | Не | Разрешени типове превод. По подразбиране: Markdown, notebook и изображения. |
| `lang_subdir` | Не | Незадължителна поддиректория във всяка езикова папка. |

## Параметри за превод на проект

| Параметър | Тип | По подразбиране | Предназначение |
| --- | --- | --- | --- |
| `language_codes` | `str` | Задължително | Кодове на целевите езици, разделени с интервали, например `"ko ja fr"`, или `"all"`. Псевдонимните кодове се нормализират до каноничните стойности BCP 47. |
| `root_dir` | `str` | `"."` | Коренова директория на проект за една цел на превода. Игнорира се, когато са зададени `root_dirs` или `groups` . |
| `source` | `str \| Path \| None` | `None` | Псевдоним за `root_dir` за една цел на превода. |
| `update` | `bool` | `False` | Изтрива и създава наново съществуващите преводи за избраните езици. |
| `images` | `bool` | `False` | Включва превода на изображения чрез [конфигурирания доставчик](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Включва превода на Markdown. |
| `notebook` | `bool` | `False` | Включва превода на Jupyter notebook. |
| `debug` | `bool` | `False` | Активира регистрирането за отстраняване на грешки. |
| `save_logs` | `bool` | `False` | Записва файлове с журнал на ниво DEBUG в основната `logs/` директория. |
| `yes` | `bool` | `True` | Потвърждава автоматично подканите при програмна употреба и използване в CI. |
| `add_disclaimer` | `bool` | `False` | Добавя откази от отговорност за машинния превод към преведените Markdown и notebook файлове. |
| `translations_dir` | `str \| None` | `None` | Потребителска изходна директория за текстови преводи. Относителните пътища се разрешават спрямо всяка коренова директория. |
| `output` | `str \| Path \| None` | `None` | Псевдоним за `translations_dir`. |
| `image_dir` | `str \| None` | `None` | Потребителска изходна директория за преведените изображения. Относителните пътища се разрешават спрямо всяка коренова директория. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Няколко коренови директории с едни и същи настройки за изход. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Изрични `(root_dir, translations_dir)` двойки. Имат предимство пред `root_dirs`. |
| `repo_url` | `str \| None` | `None` | URL адрес на хранилището, използван при визуализиране на указанията за езиковата таблица в README. |
| `glossaries` | `Iterable[str] \| None` | `None` | Термини от речник, които трябва да се запазят при превода. Дубликатите и празните термини се нормализират. |
| `dry_run` | `bool` | `False` | Оценява обема на превода и визуализира поведението при миграция, без да записва файлове. |
| `concurrency` | `int` | `1` | Максимален брой едновременно обрабатывани текстови файлове/превода на езици във всеки етап. Трябва да е положително цяло число; не променя паралелизма при обработка на изображения. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Незадължителни имена на внедрявания Azure и общ бюджет за изпълнението за възстановяване на фрагменти Markdown. |
| `include` | `Iterable[str] \| None` | `None` | Включва изходни пътища, съвпадащи с който и да е зададен шаблон glob. |
| `exclude` | `Iterable[str] \| None` | `None` | Изключва изходни пътища, съвпадащи с който и да е зададен шаблон glob. Разрешеното дърво на изхода винаги се изключва, когато е вложено в изходната директория. |
| `context` | `str \| None` | `None` | Указания за терминология и стил, прилагани след задължителните правила за синтаксис. |
| `context_file` | `str \| Path \| None` | `None` | Файл в UTF-8, съдържащ контекст за превода. Когато е зададен и `context` съдържанието на файла се добавя след него. |
| `progress_callback` | `Callable \| None` | `None` | Приема обекти `co-op.translation.event.v1` . |
| `json_events_path` | `str \| Path \| None` | `None` | Записва събития за напредъка във формат NDJSON. Изключено при пробно изпълнение. |
| `plan_json_path` | `str \| Path \| None` | `None` | Записва `co-op.translation.plan.v1` план, включително при пробно изпълнение. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | Незадължителен адаптер за съхраняване на приетата базова версия и кандидат-версията за инкрементални актуализации на Markdown. Ако се пропусне, се запазва съществуващото поведение за целия файл. |

## Параметри за проверка

`run_review` умишлено отразява `run_translation` сигнатурата, когато е възможно, така че автоматизацията да може да превключва между работните процеси за превод и проверка с минимално разклоняване на логиката.

| Параметър | Тип | По подразбиране | Предназначение |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | Папки на целевите езици за проверка. Приемат се низове, разделени с интервали, и итерируеми обекти. `"all"` проверява всички открити езици на превод. |
| `root_dir` | `str` | `"."` | Коренова директория на проект за една цел на проверката. Игнорира се, когато са зададени `root_dirs` или `groups` . |
| `markdown` | `bool` | `False` | Включва изходни файлове Markdown и MDX. |
| `notebook` | `bool` | `False` | Включва изходни файлове на Jupyter notebook. |
| `images` | `bool` | `False` | Запазено за съответствие с опциите за превод. Връзките към изображения се проверяват от Markdown. |
| `translations_dir` | `str \| None` | `None` | Потребителска изходна директория за текстови преводи. Относителните пътища се разрешават спрямо всяка коренова директория. |
| `include` | `Iterable[str] \| None` | `None` | Включва изходни пътища, съвпадащи с който и да е зададен шаблон glob. |
| `exclude` | `Iterable[str] \| None` | `None` | Изключва изходни пътища, съвпадащи с който и да е зададен шаблон glob. Вложеното изходно дърво се изключва автоматично. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Няколко коренови директории с едни и същи настройки за изход. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Изрични `(root_dir, translations_dir)` двойки. Имат предимство пред `root_dirs`. |
| `changed_from` | `str \| None` | `None` | Git ref, използван за ограничаване на проверката до променените изходни файлове. |
| `readme_only` | `bool` | `False` | Проверява само `README.md` във всяка изходна коренова директория. Ако липсва изходен README, се генерира грешка `ValueError`. |
| `output_format` | `str` | `"text"` | Формат на резултата от проверката. Поддържаните стойности са `"text"`, `"github"`, и `"json"`. |
| `fail_on_warnings` | `bool` | `False` | Третира предупрежденията като неуспешни резултати, наред с грешките. |
| `debug` | `bool` | `False` | Активира регистрирането за отстраняване на грешки. |
| `save_logs` | `bool` | `False` | Записва файлове с журнал на ниво DEBUG в основната `logs/` директория. |

Ако не са зададени нито `markdown`, `notebook`, нито `images` , API проверява Markdown, notebook и препратките към изображения, когато е приложимо. Проверка не извиква LLM доставчик и не изисква API ключове.

Изходът от JSON проверката използва `co-op.translation.verification.v1`. Той отчита
разрешените изходни файлове и езици, състоянието и броя на проблемите, булеви стойности за
актуалността на източника, структурата на Markdown, привидната пълнота, защитените
литерали и връзките, последвани от структурирани записи за проблемите. Откриването на липсващи
блокове, дублирани блокове и подозрителен непреведен текст използва детерминистични
евристики. Тези проверки сигнализират за вероятни повреди или пропуски; те не измерват
езиковата коректност или качеството на стила.

## Изисквания за конфигурацията

API за превод, използващи доставчик, изискват конфигуриран доставчик преди превода:

- За превод на Markdown и notebook е необходим LLM доставчик. Конфигурирайте Azure OpenAI, OpenAI или Anthropic.
- За превод на изображения се използва [конфигурираният доставчик на изображения](configuration.md#azure-ai-vision).
- `run_translation` изпълняват леки проверки на свързаността преди началото на превода на проекта.
- API с помощта на агент `start_*_agent_translation` и `finish_*_agent_translation` не извикват LLM доставчиците на Co-op Translator. Хост приложението или MCP агентът превежда подготвените фрагменти.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, и `run_review` са детерминистични и не изискват идентификационни данни на доставчик.

Задължителни променливи за Azure OpenAI:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Задължителни променливи за OpenAI:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

Задължителни променливи за Anthropic:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` и `ANTHROPIC_MAX_TOKENS` не са задължителни. Microsoft Agent Framework е клиентът на модел по подразбиране за всички доставчици, считано от Co-op Translator 0.22.0. Semantic Kernel все още може временно да бъде избран чрез `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, но това извежда предупреждение за оттегляне; вижте [конфигурацията](configuration.md#model-client-backend) за плана за поетапно премахване.

По подразбиране изображенията използват [GPT-6.1 Terra в Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). За да използвате отделен OCR вместо това, конфигурирайте Document Intelligence Read по следния начин.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` е детерминистичен и не изисква конфигурация на LLM или Azure AI Vision.

## Бележки за поведението

- API-тата за превод на съдържание отделят превода от пренаписването на пътищата в проекта. Извиквайте `rewrite_markdown_paths` или `rewrite_notebook_paths` изрично, когато е необходимо коригиране на връзките спрямо проекта в преведеното съдържание за целево местоположение.
- API-тата за оркестриране на проекти добавят поведение на ниво проект към превода на съдържание, включително откриване на файлове, запис, пренаписване на пътища, метаданни, почистване и незадължителни откази от отговорност.
- `run_translation` извежда отчети за напредъка и обобщения на прогнозите чрез същия инструмент за отчитане, базиран на Rich, който използва CLI. При неинтерактивен изход се използва обикновен текст.
- `dry_run=True` изчислява прогнозите чрез виртуални актуализации на README, но не записва README или файловете с преводи.
- `groups` се обработват последователно. Преди започване на работата се отпечатва една обща прогноза.
- Когато е избран превод на изображения, липсващата конфигурация на Vision води до грешка преди началото на превода.
- Съществуващите папки за езици, базирани на псевдоними, се откриват и могат да бъдат мигрирани към канонични имена на папки за езици като част от изпълнението.
- `run_review` се проваля при липсващи преведени файлове, липсващи или остарели метаданни за превода, невалидни заглавни метаданни на Markdown/кодови блокове и невалиден JSON на преведени бележници.
- `run_review` по подразбиране съобщава като предупреждения за липсващи цели на локални връзки към Markdown и изображения.

## Вътрешен път на извикванията

API делегира към същата основна реализация, която използва CLI:

Превод:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, или `translate_image_content` за превод в паметта.
2. `co_op_translator.api.translation.rewrite_markdown_paths` или `rewrite_notebook_paths` за изрична последваща обработка на пътищата.
3. `co_op_translator.api.translation.run_translation` за цялостно оркестриране на проекта.
4. `co_op_translator.config.Config`, `LLMConfig`, и `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Специализирани миксини за превод на проекти за Markdown, бележници и изображения.
8. Преводачи за Markdown, бележници, текст и изображения в `co_op_translator.core`.

Преглед:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. Детерминистични проверки в `co_op_translator.review.checks`

Следните класове са полезни за поддържащите проекта, но не се експортират като част от стабилния API на ниво пакет.

| Клас | Модул | Отговорност |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | Координира превода на ниво проект, управлението на директории, нормализирането на метаданните за всеки език и делегирането към преводачите за Markdown, бележници и изображения. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Извършва асинхронната обработка на файлове за Markdown, бележници, изображения, откриване на остарели преводи и актуализиране на метаданните за превода. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Оркестрира четенето на Markdown файлове, превода на съдържание, пренаписването на пътища, метаданните, отказите от отговорност и записването. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | Оркестрира четенето на файлове с бележници, превода на Markdown клетки, пренаписването на пътища, метаданните, отказите от отговорност и записването. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | Оркестрира откриването на изходни изображения, превода на изображения, изходните пътища, метаданните и записването. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | Намира двойки преведени Markdown файлове, оценява качеството на превода и чете метаданни за увереност за работни потоци за корекция с ниска увереност. |
| `ReviewRunner` | `co_op_translator.review.runner` | Координира детерминистичните проверки при преглед на изходни файлове, целеви езици и конфигурирани коренови директории за преводи. |
| `ReviewTarget` | `co_op_translator.review.targets` | Описва коренова директория на източника и директорията за изходни преводи, преглеждана за тази коренова директория. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | Открива наследени папки за езици с псевдоними и подготвя планове за миграция към канонични папки по BCP 47. |
| `Config` | `co_op_translator.config.base_config` | Зарежда `.env` файлове и проверява дали задължителните LLM доставчици и незадължителните Vision доставчици са конфигурирани. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Открива автоматично Azure OpenAI, OpenAI или Anthropic, валидира задължителните променливи на средата и проверява свързаността с доставчика. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | Открива избрания доставчик на услуги за изображения и проверява свързаността за превод на изображения. |
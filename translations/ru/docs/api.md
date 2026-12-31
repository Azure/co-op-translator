# API Python

Стабильный публичный API Python экспортируется из `co_op_translator.api`. Большинство интеграций используют один из следующих сценариев:

| Сценарий | Когда использовать | Основные API |
| --- | --- | --- |
| Перевести отдельные файлы или документы | Ваше приложение читает исходное содержимое, вызывает Co-op Translator для перевода и решает, куда сохранить результат. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Подготовить содержимое для перевода агентом хоста | Ваш хост MCP или модель приложения будет переводить фрагменты, а Co-op Translator займётся их разбиением и сборкой. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Перевести весь репозиторий | Вы хотите, чтобы API Python работал как CLI и выполнял поиск файлов, определение путей вывода, обработку метаданных, очистку и запись. | `run_translation` |

Большинство низкоуровневых модулей в `core`, `config`, `review`, а также `utils` — это детали реализации, используемые этими точками входа API.

Клиенты MCP используют тот же публичный API через [сервер MCP](mcp.md). Используйте эту страницу при прямом вызове из Python, а руководство по MCP — если предоставляете Co-op Translator агенту или редактору. Если вы выбираете между CLI, API Python и MCP, начните со страницы [Выбор сценария работы](workflows.md).

## Начальный сценарий работы с API

Начните отсюда, если вызываете Co-op Translator из кода Python:

1. Настройте поставщика LLM, как описано в разделе [Настройка](configuration.md), если только вы не подготавливаете фрагменты Markdown или блокнота для перевода агентом хоста.
2. Решите, отвечает ли ваше приложение за файловый ввод/вывод.
3. Используйте API содержимого, если ваше приложение читает и записывает отдельные файлы.
4. Используйте `run_translation` , если Co-op Translator должен обрабатывать репозиторий так же, как CLI.
5. Используйте `run_review` после перевода, если вам нужны детерминированные проверки в автоматизации.

| Цель | С чего начать в API |
| --- | --- |
| Перевести строку или файл Markdown | `translate_markdown_content` |
| Перевести данные блокнота | `translate_notebook_content` |
| Перевести изображение | `translate_image_content` |
| Поручить агенту хоста перевод фрагментов Markdown или блокнота | `start_markdown_agent_translation` или `start_notebook_agent_translation` |
| Переписать переведённые ссылки после выбора пути вывода | `rewrite_markdown_paths` или `rewrite_notebook_paths` |
| Перевести весь репозиторий | `run_translation` |
| Проверить результат перевода | `run_review` |

## Сценарий 1. Перевод отдельных файлов или документов

Используйте этот сценарий, если у вас уже есть файл, буфер редактора, данные блокнота, запрос MCP или входные данные пользовательского конвейера. Ваш код отвечает за файловый ввод/и вывод:

1. Прочитайте исходное содержимое.
2. Вызовите API перевода содержимого.
3. При необходимости вызовите API переписывания путей, если переведённое содержимое будет записано в папку переводов проекта.
4. Сохраните или верните результат из своего приложения.

API перевода содержимого не выполняют поиск файлов проекта, не записывают метаданные, не добавляют оговорки и не переписывают ссылки автоматически.

### Файл Markdown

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

Если переведённый Markdown не будет находиться в структуре проекта Co-op Translator, пропустите `rewrite_markdown_paths` и сохраните переведённую строку напрямую.

### Файл блокнота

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

`translate_notebook_content` переводит ячейки Markdown и сохраняет ячейки других типов без изменений. Переписывание путей применяется только к ячейкам Markdown.

### Файл изображения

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

`translate_image_content` считывает исходное изображение и возвращает отрисованный вариант `PIL.Image.Image`. Метаданные переведённого изображения не записываются.

## Сценарий 2. Перевод всего репозитория

Используйте этот сценарий, если хотите, чтобы API Python работал так же, как `translate` CLI. `run_translation` выполняет поиск поддерживаемых файлов, переводит выбранные типы содержимого, переписывает пути, записывает выходные файлы, обновляет метаданные и выполняет задачи обслуживания перевода, например очистку.

`run_translation` — предпочтительная точка входа для оркестрации проекта. `translate_project` экспортируется как псевдоним совместимости с таким же поведением.

Переведите файлы Markdown в текущем репозитории на корейский и японский языки:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

Переведите только блокноты из указанного корня проекта:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

Оцените объём перевода без записи файлов:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

Задайте явные источники, выходные данные, параметры поиска и контекст для запуска агента:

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

`source` и `output` — это псевдонимы для `root_dir` и `translations_dir`.
Общий преобразователь путей автоматически исключает выходную папку, вложенную
в исходную. Строка контекста или файл контекста в кодировке UTF-8 вставляется после
обязательных правил сохранения синтаксиса и перед исходным содержимым.

Переводите текстовые файлы параллельно на каждом этапе перевода:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` должно быть положительным целым числом; значение по умолчанию — `1`. Оно ограничивает число одновременно обрабатываемых заданий
файл/язык, включая устаревшие переводы и языки, для которых переводится только README.
Для изображений сохраняется прежний уровень параллелизма, а корни и группы по-прежнему обрабатываются
последовательно. Выберите ограничение с учётом квот поставщика; это не ограничитель
числа запросов в минуту. Результаты сопоставляются с входными парами
файл/язык, даже если задания завершаются не по порядку.

Записывайте структурированные события выполнения для интеграции:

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

События используют версионируемую схему `co-op.translation.event.v1`. Интеграциям следует
опираться на стабильные поля, например `type` и `stage_key`, а не на текст
консоли, предназначенный для пользователей, или `stage_label`. Каждое событие содержит `schema`, `type`,
`run_id`и `timestamp`; поля, зависящие от типа события, включают файл и язык,
блок повторной попытки и номер попытки, ход выполнения этапов, оценки, а также итоговое число переведённых и
неудачно обработанных элементов. События не содержат учётных данных поставщика, запросов к модели или
содержимого переведённых документов.

Когда задано `plan_json_path` , план использует
`co-op.translation.plan.v1`. В нём записываются разрешённые пути, шаблоны включения и исключения,
языки, новые/и устаревшие/пары файл-язык, оценки и
сведения о необходимости доступа к поставщику. План с несколькими корнями содержит `plans`
массив записей для каждого корня.

Переведите несколько корней содержимого за один вызов:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

Записывайте переводы в явно заданные выходные группы:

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

Используйте шаблон с указанием языка, если для каждого языка нужна вложенная поддиректория:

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

Если не заданы `markdown`, `notebook`, или `images` , API переводит все поддерживаемые типы: Markdown, блокноты и изображения.

<a id="configure-markdown-recovery-models"></a>

**Настройка моделей для восстановления Markdown**

Передайте имена развёртываний из первого настроенного ресурса Azure OpenAI, чтобы выбрать
основную и резервную модели для запуска перевода на Python.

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

Если основное развёртывание дважды не проходит проверки результата фрагмента, Co-op
Translator один раз использует для этого фрагмента резервное развёртывание. Если переводчик
проверил начало фрагмента, он отправит только недостающую часть. Бюджет
распределяется на все файлы и группы в этом запуске. Если запрошено несколько языков,
бюджет делится поровну, а дополнительные вызовы распределяются в порядке
запроса. Если число языков превышает бюджет, для каждого языка
можно выполнить один вызов, пока в запуске остаётся бюджет.

Если проверка расположения ссылок или кода завершается ошибкой, при повторной попытке переводятся редактируемые
текстовые фрагменты, затем они собираются в исходном Markdown и проверяются.
При явной маршрутизации моделей Markdown проверка сохраняет исходный
порядок защищённых маркеров ссылок и кода в каждой строке и отклоняет новый
код Markdown, добавленный вне этих маркеров.

### Сохранение принятых человеком правок с помощью поставщика состояния перевода

По умолчанию Co-op Translator возобновляет работу на уровне файлов. Завершённые файлы с
совпадающими хешами источника пропускаются, а обработка файлов с ошибками повторяется при следующем
запуске. Если исходный Markdown устарел, весь переведённый файл создаётся заново.
Сохранение состояния возобновления на уровне блоков пока недоступно. Хостируемые
интеграции могут при необходимости передать `TranslationStateProvider` , чтобы сохранить человеческие
правки в исходных блоках, которые не менялись.

Поставщик предоставляет последнюю принятую пару «исходный текст —/перевод» и записывает каждый новый
вариант. За принятие отвечает интеграция — например,
после слияния запроса на включение перевода:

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

Для файлов Markdown с допустимой принятой базовой версией Co-op Translator сопоставляет
блоки верхнего уровня Markdown. Для неизменившихся блоков исходного текста используются текущие переведённые
блоки, включая внесённые людьми правки; изменившиеся или добавленные блоки исходного текста отправляются
на перевод; удалённые блоки исходного текста удаляются. Если сопоставление неоднозначно,
структура перевода изменилась, перевод блока некорректен или базовая версия
недоступна, Co-op Translator безопасно возвращается к существующему процессу
перевода всего файла.

Этот API хранит состояние перевода документов, а не общую для документов память переводов фраз или
сегментов. Сейчас он применяется к переводу проектов Markdown.
Поведение для блокнотов и изображений не меняется. Передача `update=True`
по-прежнему приводит к полной генерации.

Если не удалось перевести один или несколько файлов, `run_translation` выдаёт исключение
`PartialTranslationError` после завершения процесса перевода проекта, а не
сообщает об успешном запуске с отсутствующими результатами. Его поля `translated`, `failed`,
и `errors` описывают частичный результат. Интеграциям следует сохранять
предыдущее принятое состояние перевода для файлов, обработка которых завершилась ошибкой.

## Проверка переведённого содержимого

`run_review` выполняет детерминированные проверки перевода без учётных данных LLM или Vision.

!!! примечание «Бета»
    `run_review` — это бета-версия API детерминированной проверки. Она не вызывает поставщиков моделей и не записывает файлы, однако схемы проверок и замечаний могут меняться.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

После перевода только README используйте для проверки ту же область действия:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` проверяет только `README.md` в каждом настроенном корне источника,
включая пользовательские файлы `groups` и выходные папки. Остальные документы и вложенные
файлы README исключаются. Если исходный README отсутствует, возникает ошибка `ValueError`; ошибки
проверок перевода вызывают исключение `RuntimeError`.

Проверяйте только файлы, изменённые относительно базовой ссылки, и выводите результат в формате GitHub:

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

## Примеры API для копирования и вставки

Переведите содержимое Markdown без записи файлов:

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

При переводе Markdown защищаются блоки кода с ограничителями, с отступами и встроенные, HTTP(S) URL-адреса,
якоря GitHub во фрагментах ссылок, адреса ссылок и изображений Markdown, а также атрибуты HTML перед отправкой текста модели. Видимые подписи ссылок,
`href`/`src` текст HTML и окружающий текст остаются доступными для перевода. Помещайте имена переменных среды,
команды оболочки, пути к файлам и идентификаторы программ в блоки кода
или задавайте явные инструкции по сохранению с помощью
или `context` .
`context_file`.

Переведите Markdown и перепишите ссылки:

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

Переведите репозиторий из Python:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

Переведите несколько корней:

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

Сохраняйте термины глоссария:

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

## Публичные точки входа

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

## API перевода содержимого

API перевода содержимого предназначены для интеграций, в которых содержимое уже загружено в память, например для расширения редактора, инструмента MCP, обработчика блокнотов или пользовательского конвейера.

| Функция | Входные данные | Выходные данные | Файловый ввод/вывод | Примечания |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | Нет | Асинхронный. Переводит только содержимое Markdown. Не переписывает ссылки, не записывает метаданные и не добавляет оговорки. |
| `translate_notebook_content` | JSON блокнота `str` или `dict` | JSON блокнота `str` | Нет | Асинхронный. Переводит ячейки Markdown и сохраняет ячейки других типов без изменений. Не переписывает ссылки, не записывает метаданные и не добавляет оговорки. |
| `translate_image_content` | Путь к изображению | `PIL.Image.Image` | Читает только исходное изображение | Синхронно. Извлекает и переводит текст на изображении, а затем возвращает обработанное изображение. Метаданные переведённого изображения не сохраняются. |

`translate_markdown_content` и `translate_notebook_content` принимают необязательный параметр `source_path` через свои параметры. Путь передаётся переводчику как контекст; вызывающие стороны сами отвечают за переписывание пути с учётом особенностей проекта после перевода.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

Те же параметры можно передавать в виде словарей:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## API перевода с помощью агента

API с помощью агента не вызывают настроенного поставщика LLM из Co-op Translator. Они подготавливают фрагменты Markdown или блокнотов для перевода агентом хост-приложения, а затем собирают итоговое содержимое из переведённых фрагментов.

| Функция | Назначение |
| --- | --- |
| `start_markdown_agent_translation` | Возвращает автономное задание Markdown с фрагментами, подсказками и состоянием для сборки. |
| `finish_markdown_agent_translation` | Собирает Markdown из задания и фрагментов, переведённых агентом хост-приложения. |
| `start_notebook_agent_translation` | Возвращает задание для блокнота с фрагментами ячеек Markdown для перевода агентом хост-приложения. |
| `finish_notebook_agent_translation` | Собирает JSON блокнота, сохраняя ячейки кода, результаты и метаданные. |

Этот процесс в основном предназначен для хостов MCP. Если требуется перевод репозитория для рабочей среды, при котором Co-op Translator управляет вызовами поставщика, используйте `translate_markdown_content`, `translate_notebook_content`, или `run_translation`.

## API переписывания путей

API переписывания путей не выполняют перевод. Они обновляют ссылки и пути во frontmatter после того, как вызывающая сторона определит исходный путь, путь переведённого целевого файла и структуру проекта.

| Функция | Область действия | Примечания |
| --- | --- | --- |
| `rewrite_markdown_paths` | Тело Markdown и frontmatter | Переписывает ссылки Markdown и поддерживаемые поля путей во frontmatter для переведённого целевого файла. |
| `rewrite_notebook_paths` | Ячейки Markdown в JSON блокнота | Применяет переписывание путей Markdown к каждой ячейке Markdown и оставляет ячейки других типов без изменений. |

Аргумент `policy` может быть словарём со следующими полями:

| Поле | Обязательное | Назначение |
| --- | --- | --- |
| `language_code` | Да | Код целевого языка, например `"ko"` или `"pt-BR"`. |
| `root_dir` | Нет | Корневая папка исходного проекта. По умолчанию `"."`. |
| `translations_dir` | Нет | Каталог вывода текстового перевода. По умолчанию `translations` внутри `root_dir`. |
| `translated_images_dir` | Нет | Каталог вывода переведённых изображений. По умолчанию `translated_images` внутри `root_dir`. |
| `translation_types` | Нет | Включённые типы перевода. По умолчанию — Markdown, блокноты и изображения. |
| `lang_subdir` | Нет | Необязательный подкаталог в каждой папке языка. |

## Параметры перевода проекта

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `language_codes` | `str` | Обязательный | Коды целевых языков, разделённые пробелами, например `"ko ja fr"`, или `"all"`Коды-алиасы нормализуются до канонических значений BCP 47. |
| `root_dir` | `str` | `"."` | Корневая папка проекта для одной цели перевода. Игнорируется, если указаны `root_dirs` или `groups` . |
| `source` | `str \| Path \| None` | `None` | Алиас для `root_dir` для одной цели перевода. |
| `update` | `bool` | `False` | Удалить и заново создать существующие переводы для выбранных языков. |
| `images` | `bool` | `False` | Включить перевод изображений с помощью [настроенного поставщика](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Включить перевод Markdown. |
| `notebook` | `bool` | `False` | Включить перевод блокнотов Jupyter. |
| `debug` | `bool` | `False` | Включить ведение журнала отладки. |
| `save_logs` | `bool` | `False` | Сохранять файлы журнала уровня DEBUG в корневом `logs/` каталоге. |
| `yes` | `bool` | `True` | Автоматически подтверждать запросы при программном использовании и в CI. |
| `add_disclaimer` | `bool` | `False` | Добавлять отказ от ответственности за машинный перевод в переведённые документы Markdown и блокноты. |
| `translations_dir` | `str \| None` | `None` | Пользовательский каталог вывода текстового перевода. Относительные пути разрешаются относительно каждой корневой папки. |
| `output` | `str \| Path \| None` | `None` | Алиас для `translations_dir`. |
| `image_dir` | `str \| None` | `None` | Пользовательский каталог вывода переведённых изображений. Относительные пути разрешаются относительно каждой корневой папки. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Несколько корневых папок с одинаковыми настройками вывода. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Явные `(root_dir, translations_dir)` пары. Имеет приоритет над `root_dirs`. |
| `repo_url` | `str \| None` | `None` | URL репозитория, используемый при формировании рекомендаций по таблице языков README. |
| `glossaries` | `Iterable[str] \| None` | `None` | Термины глоссария, которые нужно сохранять без изменений при переводе. Повторяющиеся и пустые термины нормализуются. |
| `dry_run` | `bool` | `False` | Оценить объём перевода и предварительно просмотреть поведение миграции, не записывая файлы. |
| `concurrency` | `int` | `1` | Максимальное количество одновременно обрабатываемых текстовых файлов/переводов на язык в рамках каждого этапа. Должно быть положительным целым числом; не влияет на параллелизм обработки изображений. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Необязательные имена развёртываний Azure и общий бюджет запуска для восстановления фрагментов Markdown. |
| `include` | `Iterable[str] \| None` | `None` | Включить исходные пути, соответствующие любому из заданных шаблонов glob. |
| `exclude` | `Iterable[str] \| None` | `None` | Исключить исходные пути, соответствующие любому из заданных шаблонов glob. Итоговое дерево вывода всегда исключается, если оно вложено в исходную папку. |
| `context` | `str \| None` | `None` | Рекомендации по терминологии и стилю, применяемые после обязательных правил синтаксиса. |
| `context_file` | `str \| Path \| None` | `None` | Файл UTF-8 с контекстом перевода. Если также задан параметр `context` , содержимое файла добавляется после него. |
| `progress_callback` | `Callable \| None` | `None` | Получает `co-op.translation.event.v1` объекты. |
| `json_events_path` | `str \| Path \| None` | `None` | Записывает события выполнения в формате NDJSON. Отключено при пробном запуске. |
| `plan_json_path` | `str \| Path \| None` | `None` | Записывает план `co-op.translation.plan.v1` , в том числе при пробном запуске. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | Необязательный адаптер сохранения принятой базовой версии и кандидата для инкрементальных обновлений Markdown. Если его не указывать, сохраняется существующее поведение с обработкой всего файла. |

## Параметры проверки

`run_review` намеренно по возможности повторяет `run_translation` сигнатуру, чтобы автоматизация могла переключаться между процессами перевода и проверки с минимальным количеством условных ветвлений.

| Параметр | Тип | По умолчанию | Назначение |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | Папки целевых языков для проверки. Допускаются строки с разделением пробелами и итерируемые объекты. `"all"` проверяет все обнаруженные языки перевода. |
| `root_dir` | `str` | `"."` | Корневая папка проекта для одной цели проверки. Игнорируется, если указаны `root_dirs` или `groups` . |
| `markdown` | `bool` | `False` | Включить исходные файлы Markdown и MDX. |
| `notebook` | `bool` | `False` | Включить исходные файлы блокнотов Jupyter. |
| `images` | `bool` | `False` | Зарезервировано для соответствия параметрам перевода. Ссылки на изображения проверяются в Markdown. |
| `translations_dir` | `str \| None` | `None` | Пользовательский каталог вывода текстового перевода. Относительные пути разрешаются относительно каждой корневой папки. |
| `include` | `Iterable[str] \| None` | `None` | Включить исходные пути, соответствующие любому из заданных шаблонов glob. |
| `exclude` | `Iterable[str] \| None` | `None` | Исключить исходные пути, соответствующие любому из заданных шаблонов glob. Вложенное дерево вывода исключается автоматически. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Несколько корневых папок с одинаковыми настройками вывода. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Явные `(root_dir, translations_dir)` пары. Имеет приоритет над `root_dirs`. |
| `changed_from` | `str \| None` | `None` | Ссылка Git, ограничивающая проверку изменёнными исходными файлами. |
| `readme_only` | `bool` | `False` | Проверять только `README.md` в каждой корневой папке исходников. Если исходный README отсутствует, возникает ошибка `ValueError`. |
| `output_format` | `str` | `"text"` | Формат вывода проверки. Поддерживаемые значения: `"text"`, `"github"`, и `"json"`. |
| `fail_on_warnings` | `bool` | `False` | Считать предупреждения ошибками наряду с ошибками. |
| `debug` | `bool` | `False` | Включить ведение журнала отладки. |
| `save_logs` | `bool` | `False` | Сохранять файлы журнала уровня DEBUG в корневом `logs/` каталоге. |

Если не задан ни один из параметров `markdown`, `notebook`, или `images` , API проверяет Markdown, блокноты и ссылки на изображения, где это применимо. Проверка не вызывает поставщика LLM и не требует ключей API.

Для вывода проверки в формате JSON используется `co-op.translation.verification.v1`. В отчёте указаны
разрешённые исходные файлы и языки, количество статусов и проблем, логические значения для
актуальности исходников, структуры Markdown, предполагаемой полноты, защищённых
литералов и ссылок, а также структурированные записи о проблемах. Для обнаружения отсутствующих блоков,
дублирующихся блоков и подозрительно непереведённого текста используются детерминированные
эвристики. Эти проверки выявляют вероятные повреждения или пропуски, но не оценивают
лингвистическую корректность или качество стиля.

## Требования к конфигурации

Для перевода с помощью поставщика необходимо настроить его перед началом перевода:

- Для перевода Markdown и блокнотов требуется поставщик LLM. Настройте Azure OpenAI, OpenAI или Anthropic.
- Для перевода изображений используется [настроенный поставщик обработки изображений](configuration.md#azure-ai-vision).
- `run_translation` перед началом перевода проекта выполняет облегчённые проверки подключения.
- API перевода с помощью агента `start_*_agent_translation` и `finish_*_agent_translation` не вызывают поставщиков LLM Co-op Translator. Подготовленные фрагменты переводит хост-приложение или агент MCP.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, а `run_review` являются детерминированными и не требуют учётных данных поставщика.

Обязательные переменные Azure OpenAI:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Обязательные переменные OpenAI:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

Обязательные переменные Anthropic:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` и `ANTHROPIC_MAX_TOKENS` необязательны. Начиная с Co-op Translator 0.22.0, Microsoft Agent Framework является клиентом модели по умолчанию для всех поставщиков. Временно по-прежнему можно выбрать Semantic Kernel с помощью `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, однако это вызовет предупреждение об устаревании; план поэтапного удаления описан в разделе [конфигурации](configuration.md#model-client-backend) .

По умолчанию для изображений используется [GPT-6.1 Terra в Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Чтобы вместо этого использовать отдельный OCR, настройте Document Intelligence Read следующим образом.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` является детерминированным и не требует настройки LLM или Azure AI Vision.

## Примечания о поведении

- API перевода содержимого отделяют перевод от переписывания путей проекта. Вызывайте `rewrite_markdown_paths` или `rewrite_notebook_paths` явно, если в переведённом содержимом нужно скорректировать ссылки относительно проекта для целевого расположения.
- API оркестрации проектов добавляют к переводу содержимого поведение уровня проекта, включая поиск файлов, запись, переписывание путей, метаданные, очистку и необязательные уведомления об отказе от ответственности.
- `run_translation` выводит сводки о ходе выполнения и оценке с помощью того же средства отчётности на базе Rich, что и CLI. Неинтерактивный вывод представляется обычным текстом.
- `dry_run=True` вычисляет оценки с помощью виртуальных обновлений README, но не записывает README или файлы перевода.
- `groups` обрабатываются последовательно. Перед началом работы выводится единая совокупная оценка.
- Если выбран перевод изображений, отсутствие конфигурации Vision вызывает ошибку до начала перевода.
- Существующие папки языков с псевдонимами обнаруживаются; в рамках запуска их можно переименовать в папки с каноническими именами языков.
- `run_review` завершается ошибкой при отсутствии переведённых файлов, отсутствии или устаревании метаданных перевода, некорректном frontmatter Markdown/блоках кода и некорректном JSON переведённых ноутбуков.
- `run_review` по умолчанию сообщает об отсутствующих целевых локальных ссылках на Markdown и изображения как о предупреждениях.

## Внутренний путь вызовов

API делегирует работу той же базовой реализации, что используется в CLI:

Перевод:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, или `translate_image_content` для перевода в памяти.
2. `co_op_translator.api.translation.rewrite_markdown_paths` или `rewrite_notebook_paths` для явной постобработки путей.
3. `co_op_translator.api.translation.run_translation` для полной оркестрации проекта.
4. `co_op_translator.config.Config`, `LLMConfig`, и `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Специализированные примеси для перевода проектов: Markdown, ноутбуков и изображений.
8. Переводчики Markdown, ноутбуков, текстов и изображений в `co_op_translator.core`.

Проверка:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. Детерминированные проверки в `co_op_translator.review.checks`

Следующие классы полезны для сопровождающих, но не входят в стабильный API на уровне пакета.

| Класс | Модуль | Назначение |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | Координирует перевод на уровне проекта, управление каталогами, нормализацию метаданных для каждого языка и делегирование переводчикам Markdown, ноутбуков и изображений. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Выполняет асинхронную обработку файлов Markdown, ноутбуков и изображений, выявляет устаревшие данные и обновляет метаданные перевода. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Оркестрирует чтение файлов Markdown, перевод содержимого, переписывание путей, работу с метаданными и уведомлениями об отказе от ответственности, а также запись файлов. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | Оркестрирует чтение файлов ноутбуков, перевод ячеек Markdown, переписывание путей, работу с метаданными и уведомлениями об отказе от ответственности, а также запись файлов. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | Оркестрирует поиск исходных изображений, перевод изображений, определение выходных путей, работу с метаданными и запись файлов. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | Находит пары переведённых файлов Markdown, оценивает качество перевода и считывает метаданные уверенности для рабочих процессов исправления переводов с низкой уверенностью. |
| `ReviewRunner` | `co_op_translator.review.runner` | Координирует детерминированные проверки в рамках анализа исходных файлов, целевых языков и настроенных корневых каталогов переводов. |
| `ReviewTarget` | `co_op_translator.review.targets` | Описывает корневой исходный каталог и выходной каталог переводов, проверяемый для этого корневого каталога. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | Обнаруживает устаревшие папки языков с псевдонимами и подготавливает планы миграции на канонические папки BCP 47. |
| `Config` | `co_op_translator.config.base_config` | Загружает `.env` файлы и проверяет, настроены ли обязательные провайдеры LLM и необязательные провайдеры Vision. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Автоматически определяет Azure OpenAI, OpenAI или Anthropic, проверяет наличие обязательных переменных среды и выполняет проверки подключения к провайдерам. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | Определяет выбранного провайдера обработки изображений и выполняет проверки подключения для перевода изображений. |
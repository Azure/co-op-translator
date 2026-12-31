# Python API

Стабільний публічний API Python експортується з `co_op_translator.api`. Більшість інтеграцій використовують один із цих сценаріїв:

| Сценарій | Коли використовувати | Основні API |
| --- | --- | --- |
| Перекласти окремі файли або документи | Ваша програма читає вихідний вміст, викликає Co-op Translator для перекладу й вирішує, де зберегти результат. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Підготувати вміст для перекладу агентом-хостом | Ваш MCP-хост або модель програми перекладатиме фрагменти, а Co-op Translator відповідатиме за поділ на фрагменти та збирання. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Перекласти весь репозиторій | Ви хочете, щоб Python API працював як CLI та обробляв пошук файлів, шляхи виведення, метадані, очищення й запис. | `run_translation` |

Більшість низькорівневих модулів у `core`, `config`, `review`, а також `utils` — це деталі реалізації, які використовуються цими точками входу API.

Клієнти MCP використовують той самий публічний API через [сервер MCP](mcp.md). Використовуйте цю сторінку, якщо безпосередньо викликаєте Python, а посібник MCP — якщо надаєте Co-op Translator агенту чи редактору. Якщо ви обираєте між CLI, Python API та MCP, почніть із розділу [Вибір сценарію](workflows.md).

## Перший сценарій роботи з API

Почніть тут, якщо викликаєте Co-op Translator із коду Python:

1. Налаштуйте постачальника LLM, як описано в розділі [Конфігурація](configuration.md), якщо тільки ви не готуєте фрагменти Markdown або блокнота для перекладу агентом-хостом.
2. Вирішіть, чи ваша програма відповідає за файлове введення/виведення.
3. Використовуйте API вмісту, якщо ваша програма читає та записує окремі файли.
4. Використовуйте `run_translation` , якщо Co-op Translator має обробити репозиторій так само, як CLI.
5. Використовуйте `run_review` після перекладу, якщо вам потрібні детерміновані перевірки в автоматизації.

| Мета | З якого API почати |
| --- | --- |
| Перекласти один рядок або файл Markdown | `translate_markdown_content` |
| Перекласти дані одного блокнота | `translate_notebook_content` |
| Перекласти одне зображення | `translate_image_content` |
| Доручити агенту-хосту переклад фрагментів Markdown або блокнота | `start_markdown_agent_translation` або `start_notebook_agent_translation` |
| Переписати посилання в перекладі після вибору шляху виведення | `rewrite_markdown_paths` або `rewrite_notebook_paths` |
| Перекласти весь репозиторій | `run_translation` |
| Перевірити перекладений результат | `run_review` |

## Сценарій 1: переклад окремих файлів або документів

Використовуйте цей сценарій, якщо у вас уже є файл, буфер редактора, дані блокнота, запит MCP або вхідні дані власного конвеєра. Ваша програма відповідає за файлове введення/виведення:

1. Прочитайте вихідний вміст.
2. Викличте API перекладу вмісту.
3. За потреби викличте API переписування шляхів, якщо перекладений вміст буде записано до папки перекладу проєкту.
4. Збережіть або поверніть результат із вашої програми.

API перекладу вмісту не шукають файли проєкту, не записують метадані, не додають застереження й не переписують посилання автоматично.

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

Якщо перекладений Markdown не зберігатиметься в структурі проєкту Co-op Translator, пропустіть `rewrite_markdown_paths` і збережіть перекладений рядок безпосередньо.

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

`translate_notebook_content` перекладає клітинки Markdown і зберігає клітинки інших типів без змін. Переписування шляхів застосовується лише до клітинок Markdown.

### Файл зображення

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

`translate_image_content` зчитує вихідне зображення та повертає відрендерений `PIL.Image.Image`. Метадані перекладеного зображення не записуються.

## Сценарій 2: переклад усього репозиторію

Використовуйте цей сценарій, якщо хочете, щоб Python API працював як `translate` CLI. `run_translation` виявляє підтримувані файли, перекладає вибрані типи вмісту, переписує шляхи, записує вихідні файли, оновлює метадані та виконує завдання з обслуговування перекладу, як-от очищення.

`run_translation` є рекомендованою точкою входу для оркестрації проєкту. `translate_project` експортується як псевдонім для сумісності з такою самою поведінкою.

Перекладіть файли Markdown у поточному репозиторії корейською та японською мовами:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

Перекладіть лише блокноти з указаного кореневого каталогу проєкту:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

Оцініть обсяг перекладу, не записуючи файли:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

Укажіть джерело, вихідні дані, параметри пошуку та контекст для запуску агента:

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

`source` і `output` є псевдонімами для `root_dir` і `translations_dir`.
Спільний механізм визначення шляхів автоматично виключає вихідний каталог, вкладений
у вихідний. Рядок контексту або файл контексту UTF-8 вставляється після
обов’язкових правил збереження синтаксису та перед вихідним вмістом.

Перекладайте текстові файли паралельно в межах кожного етапу перекладу:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` має бути додатним цілим числом; типове значення — `1`. Він обмежує кількість активних
файлових/мовних завдань, зокрема застарілих перекладів і мов, для яких перекладається лише README.
Зображення й далі обробляються з наявним рівнем паралельності, а кореневі каталоги та групи, як і раніше, виконуються
послідовно. Виберіть обмеження, яке відповідає квотам вашого постачальника; це не обмежувач
кількості запитів за хвилину. Результати залишаються пов’язаними з відповідними вхідними
файлово-/мовними парами, навіть якщо завдання завершуються не по порядку.

Записуйте структуровані події перебігу для інтеграції:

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

Події використовують версійовану схему `co-op.translation.event.v1`. Інтеграціям слід
спиратися на стабільні поля, як-от `type` і `stage_key`, а не на текст
консолі, призначений для користувачів, чи `stage_label`. Кожна подія містить `schema`, `type`,
`run_id`, а також `timestamp`; типоспецифічні поля містять файл і мову,
блок повторної спроби та номер спроби, перебіг етапу, оцінки, а також остаточну кількість перекладених і
невдалих елементів. Події не містять облікових даних постачальника, запитів або
вмісту перекладених документів.

Якщо `plan_json_path` встановлено, план використовує
`co-op.translation.plan.v1`. Він фіксує визначені шляхи, шаблони включення та виключення,
мови, нові,/застарілі й/актуальні пари файл-мова, оцінки та відомості про
необхідність доступу до постачальника. План із кількома кореневими каталогами містить `plans`
масив записів для кожного кореневого каталогу.

Перекладіть кілька кореневих каталогів вмісту за один виклик:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

Записуйте переклади в явно задані вихідні групи:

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

Використовуйте заповнювач для кожної мови, якщо в кожній мові має бути вкладений підкаталог:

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

Якщо не задано жодного з параметрів `markdown`, `notebook`, або `images` , API перекладає всі підтримувані типи: Markdown, блокноти та зображення.

<a id="configure-markdown-recovery-models"></a>

**Налаштування моделей відновлення Markdown**

Передайте назви розгортань із першого налаштованого ресурсу Azure OpenAI, щоб вибрати
основну модель і модель відновлення для запуску перекладу Python.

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

Якщо основне розгортання двічі не проходить перевірку результату фрагмента, Co-op
Translator один раз використовує для цього фрагмента резервне розгортання. Якщо перекладач
перевірив початок фрагмента, він надсилає лише відсутню частину. Ліміт
застосовується до всіх файлів і груп у цьому запуску. Якщо запитано кілька мов,
ліміт розподіляється порівну, а додаткові виклики призначаються в порядку
запитів. Якщо мов більше, ніж доступних викликів, кожна мова може отримати
один виклик, поки в запуску залишаються доступні виклики.

Якщо перевірка розташування посилань або коду завершується помилкою, повторна спроба перекладає редаговані
текстові фрагменти, збирає їх у початковому Markdown і перевіряє
результат. За явної маршрутизації моделей Markdown перевірка зберігає
початковий порядок захищених маркерів посилань і коду в кожному рядку та відхиляє нові
фрагменти коду Markdown, додані поза цими маркерами.

### Збереження прийнятих людських правок за допомогою постачальника стану перекладу

Типово Co-op Translator відновлює роботу на рівні файлів. Завершені файли з
відповідними хешами джерела пропускаються, а невдалі файли повторно обробляються під час наступного
запуску. Якщо вихідний файл Markdown застарів, увесь перекладений файл створюється заново.
Збереження стану відновлення на рівні блоків наразі недоступне. Інтеграції з хостингом
можуть за потреби передати `TranslationStateProvider` , щоб зберігати людські
правки у вихідних блоках, які не змінювалися.

Постачальник надає останню прийняту пару джерело—/переклад і записує кожен новий
кандидат. За прийняття відповідає інтеграція — наприклад,
після злиття запиту на внесення змін із перекладом:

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

Для файлів Markdown із чинною прийнятою базовою версією Co-op Translator вирівнює
блоки Markdown верхнього рівня. Незмінені вихідні блоки повторно використовують поточні перекладені
блоки, зокрема людські правки; змінені або додані вихідні блоки передаються
на переклад; видалені вихідні блоки вилучаються. Якщо вирівнювання неоднозначне,
структура перекладу змінилася, переклад блоку некоректний або базова версія
недоступна, Co-op Translator безпечно повертається до наявного способу
перекладу всього файлу.

Цей API зберігає стан перекладу документів, а не пам’ять перекладів фраз чи
сегментів між документами. Наразі він застосовується до перекладу проєктів
Markdown. Поведінка для блокнотів і зображень не змінюється. Передавання `update=True`
і далі означає запит на повне створення перекладу заново.

Якщо один або кілька файлів не вдається перекласти, `run_translation` викликає помилку
`PartialTranslationError` після завершення робочого процесу проєкту, а не
повідомляє про успішний запуск із відсутніми результатами. Поля `translated`, `failed`,
і `errors` описують частковий результат. Інтеграціям слід зберігати
попередній прийнятий стан перекладу для файлів, обробка яких завершилася невдало.

## Перевірка перекладеного результату

`run_review` виконує детерміновані перевірки перекладу без облікових даних LLM або Vision.

!!! примітка «Бета»
    `run_review` — це бета-версія API детермінованої перевірки. Вона не викликає постачальників моделей і не записує файли, але схеми перевірок і проблем можуть змінюватися.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

Після перекладу лише README використовуйте для перевірки ту саму область охоплення:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` перевіряє лише `README.md` у кожному налаштованому вихідному кореневому каталозі,
зокрема власні `groups` і вихідні каталоги. Інші документи та вкладені
файли README виключаються. Якщо вихідного README немає, виникає помилка `ValueError`; невдалі
перевірки перекладу викликають помилку `RuntimeError`.

Перевірте лише файли, змінені відносно базового посилання, і виведіть результат у форматі GitHub:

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

## Приклади API для копіювання та вставлення

Перекладіть вміст Markdown без запису файлів:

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

Під час перекладу Markdown захищаються блоки коду з огорожею, відступами та вбудовані фрагменти коду, HTTP(S) URL-адреси,
якорі фрагментів GitHub, адреси посилань і зображень Markdown, а також атрибути HTML перед надсиланням тексту моделі. Видимі підписи посилань,
`href`/`src` текст HTML і навколишній текст залишаються придатними для перекладу. Розміщуйте назви змінних середовища, команди оболонки, шляхи до файлів і програмні ідентифікатори у фрагментах коду
, або надайте явні вказівки щодо збереження через
чи
Перекладіть і перепишіть посилання Markdown: `context` Перекладіть репозиторій із Python:
`context_file`.

Перекладіть кілька кореневих каталогів:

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

Збережіть терміни глосарія:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

Публічні точки входу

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

Приклади API для копіювання та вставлення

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

## Публічні точки входу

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

## API перекладу вмісту

API перекладу вмісту призначені для інтеграцій, які вже мають вміст у пам’яті, наприклад розширення редактора, інструмента MCP, обробника блокнотів або власного конвеєра.

| Функція | Вхідні дані | Вихідні дані | Файлове введення/виведення | Примітки |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | Ні | Асинхронно. Перекладає лише вміст Markdown. Не переписує посилання, не записує метадані й не додає застереження. |
| `translate_notebook_content` | JSON блокнота `str` або `dict` | JSON блокнота `str` | Ні | Асинхронно. Перекладає клітинки Markdown і зберігає клітинки інших типів без змін. Не переписує посилання, не записує метадані й не додає застереження. |
| `translate_image_content` | Шлях до зображення | `PIL.Image.Image` | Читає лише вихідне зображення | Синхронно витягує текст із зображення, перекладає його, а потім повертає відрендерене зображення. Не зберігає метадані перекладеного зображення. |

`translate_markdown_content` і `translate_notebook_content` приймають необов’язковий параметр `source_path` у своїх параметрах. Шлях передається перекладачеві як контекст; після перекладу викликачі самостійно відповідають за будь-яке переписування шляхів, специфічне для проєкту.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

Ті самі параметри можна передати у вигляді словників:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## API перекладу за допомогою агента

API перекладу за допомогою агента не викликають налаштованого постачальника LLM із Co-op Translator. Вони готують фрагменти Markdown або ноутбука для перекладу хост-агентом, а потім відновлюють кінцевий вміст із перекладених фрагментів.

| Функція | Призначення |
| --- | --- |
| `start_markdown_agent_translation` | Повертає самодостатнє завдання Markdown із фрагментами, підказками та станом відновлення. |
| `finish_markdown_agent_translation` | Відновлює Markdown із завдання та фрагментів, перекладених хост-агентом. |
| `start_notebook_agent_translation` | Повертає завдання для ноутбука з фрагментами клітинок Markdown для перекладу хост-агентом. |
| `finish_notebook_agent_translation` | Відновлює JSON ноутбука, зберігаючи клітинки коду, результати та метадані. |

Цей процес призначено переважно для хостів MCP. Якщо потрібен переклад репозиторію для production, де Co-op Translator керує викликами постачальника, скористайтеся `translate_markdown_content`, `translate_notebook_content`, або `run_translation`.

## API переписування шляхів

API переписування шляхів не виконують переклад. Вони оновлюють посилання та шляхи у frontmatter після того, як викликачам відомі вихідний шлях, шлях перекладеного файлу та структура проєкту.

| Функція | Область дії | Примітки |
| --- | --- | --- |
| `rewrite_markdown_paths` | Тіло Markdown і frontmatter | Переписує посилання Markdown і підтримувані поля шляхів у frontmatter для перекладеного цільового файлу. |
| `rewrite_notebook_paths` | Клітинки Markdown у JSON ноутбука | Застосовує переписування шляхів Markdown до кожної клітинки Markdown і залишає клітинки інших типів без змін. |

Аргумент `policy` може бути словником із такими полями:

| Поле | Обов’язкове | Призначення |
| --- | --- | --- |
| `language_code` | Так | Код цільової мови, наприклад `"ko"` або `"pt-BR"`. |
| `root_dir` | Ні | Коренева папка вихідного проєкту. За замовчуванням — `"."`. |
| `translations_dir` | Ні | Каталог виводу перекладу тексту. За замовчуванням — `translations` у `root_dir`. |
| `translated_images_dir` | Ні | Каталог виводу перекладених зображень. За замовчуванням — `translated_images` у `root_dir`. |
| `translation_types` | Ні | Увімкнені типи перекладу. За замовчуванням — Markdown, ноутбуки та зображення. |
| `lang_subdir` | Ні | Необов’язкова підпапка в кожній папці мови. |

## Параметри перекладу проєкту

| Параметр | Тип | За замовчуванням | Призначення |
| --- | --- | --- | --- |
| `language_codes` | `str` | Обов’язково | Коди цільових мов, розділені пробілами, наприклад `"ko ja fr"`, або `"all"`. Коди-аліаси нормалізуються до канонічних значень BCP 47. |
| `root_dir` | `str` | `"."` | Коренева папка проєкту для однієї цілі перекладу. Ігнорується, якщо задано `root_dirs` або `groups` . |
| `source` | `str \| Path \| None` | `None` | Аліас для `root_dir` для однієї цілі перекладу. |
| `update` | `bool` | `False` | Видалити та повторно створити наявні переклади для вибраних мов. |
| `images` | `bool` | `False` | Включити переклад зображень із [налаштованим постачальником](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Включити переклад Markdown. |
| `notebook` | `bool` | `False` | Включити переклад ноутбуків Jupyter. |
| `debug` | `bool` | `False` | Увімкнути журналювання налагодження. |
| `save_logs` | `bool` | `False` | Зберігати файли журналу рівня DEBUG у кореневому каталозі `logs/` . |
| `yes` | `bool` | `True` | Автоматично підтверджувати запити для програмного використання та CI. |
| `add_disclaimer` | `bool` | `False` | Додавати застереження про машинний переклад до перекладених файлів Markdown і ноутбуків. |
| `translations_dir` | `str \| None` | `None` | Власний каталог виводу перекладу тексту. Відносні шляхи розв’язуються відносно кожної кореневої папки. |
| `output` | `str \| Path \| None` | `None` | Аліас для `translations_dir`. |
| `image_dir` | `str \| None` | `None` | Власний каталог виводу перекладених зображень. Відносні шляхи розв’язуються відносно кожної кореневої папки. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Кілька кореневих папок зі спільними параметрами виводу. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Явні `(root_dir, translations_dir)` пари. Мають пріоритет над `root_dirs`. |
| `repo_url` | `str \| None` | `None` | URL репозиторію, який використовується під час формування рекомендацій щодо мовної таблиці README. |
| `glossaries` | `Iterable[str] \| None` | `None` | Терміни глосарію, які слід зберігати під час перекладу. Дублікати та порожні терміни нормалізуються. |
| `dry_run` | `bool` | `False` | Оцінити обсяг перекладу та переглянути поведінку міграції, не записуючи файли. |
| `concurrency` | `int` | `1` | Максимальна кількість одночасних перекладів текстових файлів/для кожного етапу. Має бути додатним цілим числом; не змінює паралельність обробки зображень. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Необов’язкові назви розгортань Azure і бюджет на весь запуск для відновлення фрагментів Markdown. |
| `include` | `Iterable[str] \| None` | `None` | Включати вихідні шляхи, що відповідають будь-якому із заданих шаблонів glob. |
| `exclude` | `Iterable[str] \| None` | `None` | Виключати вихідні шляхи, що відповідають будь-якому із заданих шаблонів glob. Розв’язане дерево виводу завжди виключається, якщо воно вкладене у вихідну папку. |
| `context` | `str \| None` | `None` | Рекомендації щодо термінології та стилю, які застосовуються після обов’язкових правил синтаксису. |
| `context_file` | `str \| Path \| None` | `None` | Файл UTF-8 із контекстом перекладу. Якщо також задано `context` , вміст файлу додається після нього. |
| `progress_callback` | `Callable \| None` | `None` | Отримує об’єкти `co-op.translation.event.v1` . |
| `json_events_path` | `str \| Path \| None` | `None` | Записує події перебігу у форматі NDJSON. Вимкнено під час пробного запуску. |
| `plan_json_path` | `str \| Path \| None` | `None` | Записує `co-op.translation.plan.v1` план, зокрема під час пробного запуску. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | Необов’язковий адаптер збереження прийнятого базового варіанта та кандидата для інкрементальних оновлень Markdown. Якщо його не вказати, зберігається наявна поведінка з обробкою всього файла. |

## Параметри перевірки

`run_review` навмисно максимально точно відповідає `run_translation` сигнатурі, щоб автоматизація могла перемикатися між процесами перекладу та перевірки з мінімальною кількістю розгалужень.

| Параметр | Тип | За замовчуванням | Призначення |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | Папки цільових мов для перевірки. Приймаються рядки з розділенням пробілами та ітеровані об’єкти. `"all"` перевіряє всі виявлені мови перекладу. |
| `root_dir` | `str` | `"."` | Коренева папка проєкту для однієї цілі перевірки. Ігнорується, якщо задано `root_dirs` або `groups` . |
| `markdown` | `bool` | `False` | Включити вихідні файли Markdown і MDX. |
| `notebook` | `bool` | `False` | Включити вихідні файли ноутбуків Jupyter. |
| `images` | `bool` | `False` | Зарезервовано для сумісності з параметрами перекладу. Посилання на зображення перевіряються в Markdown. |
| `translations_dir` | `str \| None` | `None` | Власний каталог виводу перекладу тексту. Відносні шляхи розв’язуються відносно кожної кореневої папки. |
| `include` | `Iterable[str] \| None` | `None` | Включати вихідні шляхи, що відповідають будь-якому із заданих шаблонів glob. |
| `exclude` | `Iterable[str] \| None` | `None` | Виключати вихідні шляхи, що відповідають будь-якому із заданих шаблонів glob. Вкладене дерево виводу виключається автоматично. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Кілька кореневих папок зі спільними параметрами виводу. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Явні `(root_dir, translations_dir)` пари. Мають пріоритет над `root_dirs`. |
| `changed_from` | `str \| None` | `None` | Посилання Git, яке використовується для обмеження перевірки зміненими вихідними файлами. |
| `readme_only` | `bool` | `False` | Перевіряти лише `README.md` у кожній вихідній кореневій папці. Якщо вихідний README відсутній, виникає помилка `ValueError`. |
| `output_format` | `str` | `"text"` | Формат виводу перевірки. Підтримувані значення: `"text"`, `"github"`, і `"json"`. |
| `fail_on_warnings` | `bool` | `False` | Вважати попередження помилками, окрім власне помилок. |
| `debug` | `bool` | `False` | Увімкнути журналювання налагодження. |
| `save_logs` | `bool` | `False` | Зберігати файли журналу рівня DEBUG у кореневому каталозі `logs/` . |

Якщо не задано жодного з параметрів `markdown`, `notebook`, або `images` , API перевіряє Markdown, ноутбуки та посилання на зображення, де це застосовно. Перевірка не викликає постачальника LLM і не потребує ключів API.

Для виводу перевірки у форматі JSON використовується `co-op.translation.verification.v1`. У ньому зазначено
розв’язані вихідні файли та мови, кількість статусів і проблем, логічні значення для
актуальності джерела, структури Markdown, імовірної повноти, захищених
літералів і посилань, а також структуровані записи про проблеми. Виявлення відсутніх блоків,
дубльованих блоків і підозрілих неперекладених фрагментів прози спирається на детерміновані
евристики. Ці перевірки сигналізують про ймовірні пошкодження або пропуски, але не оцінюють
мовну точність чи якість стилю.

## Вимоги до конфігурації

Для перекладу через постачальника потрібно налаштувати його перед початком перекладу:

- Для перекладу Markdown і ноутбуків потрібен постачальник LLM. Налаштуйте Azure OpenAI, OpenAI або Anthropic.
- Для перекладу зображень використовується [налаштований постачальник зображень](configuration.md#azure-ai-vision).
- `run_translation` виконує легкі перевірки підключення перед початком перекладу проєкту.
- API перекладу за допомогою агента `start_*_agent_translation` та `finish_*_agent_translation` не викликають постачальників LLM Co-op Translator. Хост-застосунок або агент MCP перекладає підготовлені фрагменти.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, а `run_review` є детермінованими й не потребують облікових даних постачальника.

Обов’язкові змінні Azure OpenAI:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Обов’язкові змінні OpenAI:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

Обов’язкові змінні Anthropic:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` і `ANTHROPIC_MAX_TOKENS` необов’язкові. Починаючи з Co-op Translator 0.22.0, Microsoft Agent Framework є клієнтом моделі за замовчуванням для всіх постачальників. Semantic Kernel і надалі можна тимчасово вибрати за допомогою `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, але це спричинить попередження про застарілу функцію; дивіться [конфігурацію](configuration.md#model-client-backend) щодо поетапного плану вилучення.

За замовчуванням для зображень використовується [GPT-6.1 Terra на Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Щоб натомість використовувати окреме OCR, налаштуйте Document Intelligence Read, як описано нижче.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` є детермінованим і не потребує налаштування LLM або Azure AI Vision.

## Примітки щодо поведінки

- API перекладу вмісту відокремлюють переклад від переписування шляхів у проєкті. Викликайте `rewrite_markdown_paths` або `rewrite_notebook_paths` окремо, якщо потрібно скоригувати посилання відносно проєкту в перекладеному вмісті відповідно до цільового розташування.
- API оркестрації проєктів додають до перекладу вмісту функції роботи з проєктом, зокрема пошук файлів, запис, переписування шляхів, метадані, очищення та необов’язкові застереження.
- `run_translation` виводить перебіг виконання та зведення оцінок за допомогою того самого засобу звітування на базі Rich, що й CLI. Для неінтерактивного виводу використовується звичайний текст.
- `dry_run=True` обчислює оцінки з використанням віртуальних оновлень README, але не записує README чи файли перекладу.
- `groups` обробляються послідовно. Перед початком роботи виводиться одна загальна оцінка.
- Якщо вибрано переклад зображень, відсутність конфігурації Vision спричиняє помилку до початку перекладу.
- Наявні мовні папки, створені на основі псевдонімів, виявляються; під час виконання їх можна перенести до папок із канонічними назвами мов.
- `run_review` повідомляє про помилку, якщо відсутні перекладені файли, метадані перекладу відсутні або застарілі, некоректні початкові дані Markdown/блоки коду та некоректний JSON перекладеного ноутбука.
- `run_review` за замовчуванням повідомляє попередженнями про відсутні цільові файли локальних посилань Markdown і зображень.

## Внутрішній шлях викликів

API делегує роботу тій самій базовій реалізації, що й CLI:

Переклад:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, або `translate_image_content` для перекладу в пам’яті.
2. `co_op_translator.api.translation.rewrite_markdown_paths` або `rewrite_notebook_paths` для явної постобробки шляхів.
3. `co_op_translator.api.translation.run_translation` для повної оркестрації проєкту.
4. `co_op_translator.config.Config`, `LLMConfig`, і `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Спеціалізовані домішки для перекладу проєктів: Markdown, ноутбуків і зображень.
8. Перекладачі Markdown, ноутбуків, тексту й зображень у `co_op_translator.core`.

Перевірка:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. Детерміновані перевірки в `co_op_translator.review.checks`

Наведені нижче класи корисні для супровідників, але не є частиною стабільного API на рівні пакета.

| Клас | Модуль | Призначення |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | Координує переклад на рівні проєкту, керування каталогами, нормалізацію метаданих для кожної мови та делегування перекладачам Markdown, ноутбуків і зображень. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Виконує асинхронну обробку файлів Markdown, ноутбуків і зображень, виявлення застарілих даних та оновлення метаданих перекладу. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Оркеструє читання файлів Markdown, переклад вмісту, переписування шляхів, роботу з метаданими, застереженнями та запис файлів. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | Оркеструє читання файлів ноутбуків, переклад клітинок Markdown, переписування шляхів, роботу з метаданими, застереженнями та запис файлів. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | Оркеструє пошук вихідних зображень, їх переклад, визначення вихідних шляхів, роботу з метаданими та запис файлів. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | Знаходить пари перекладених файлів Markdown, оцінює якість перекладу та зчитує метадані впевненості для робочих процесів виправлення перекладів із низькою впевненістю. |
| `ReviewRunner` | `co_op_translator.review.runner` | Координує детерміновані перевірки під час рецензування вихідних файлів, цільових мов і налаштованих кореневих каталогів перекладу. |
| `ReviewTarget` | `co_op_translator.review.targets` | Описує кореневий каталог джерела та каталог виводу перекладу, що перевіряється для цього кореневого каталогу. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | Виявляє застарілі мовні папки з назвами-псевдонімами та готує плани перенесення до папок із канонічними назвами BCP 47. |
| `Config` | `co_op_translator.config.base_config` | Завантажує `.env` файли та перевіряє, чи налаштовано обов’язкові провайдери LLM і необов’язкові провайдери Vision. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Автоматично виявляє Azure OpenAI, OpenAI або Anthropic, перевіряє обов’язкові змінні середовища та виконує перевірки підключення до провайдера. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | Виявляє вибраного провайдера обробки зображень і виконує перевірки підключення для перекладу зображень. |
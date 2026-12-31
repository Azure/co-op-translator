# ממשק ה-Python

ממשק ה-Python הציבורי והיציב מיוצא מתוך `co_op_translator.api`. רוב האינטגרציות משתמשות באחד מתהליכי העבודה הבאים:

| תרחיש | מתי להשתמש | ממשקי API עיקריים |
| --- | --- | --- |
| תרגום קבצים או מסמכים בודדים | האפליקציה שלכם קוראת את תוכן המקור, קוראת ל-Co-op Translator כדי לתרגם ומחליטה היכן לשמור את התוצאה. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| הכנת תוכן לתרגום באמצעות סוכן מארח | מארח ה-MCP או מודל האפליקציה שלכם יתרגם מקטעים, בעוד Co-op Translator יטפל בחלוקה למקטעים ובשחזור. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| תרגום מאגר שלם | אתם רוצים שממשק ה-Python יתנהג כמו ה-CLI ויטפל באיתור, בנתיבי פלט, במטא-נתונים, בניקוי ובכתיבה. | `run_translation` |

רוב המודולים ברמה נמוכה יותר תחת `core`, `config`, `review`, וכן `utils` הם פרטי מימוש שבהם משתמשות נקודות הכניסה האלה.

לקוחות MCP משתמשים באותו ממשק API ציבורי דרך [שרת MCP](mcp.md). השתמשו בדף זה כשאתם קוראים ל-Python ישירות, ובמדריך MCP כשאתם חושפים את Co-op Translator לסוכן או לעורך. אם אתם מתלבטים בין CLI, ממשק Python ו-MCP, התחילו ב- [בחירת תהליך העבודה](workflows.md).

## תהליך API ראשוני

התחילו כאן אם אתם קוראים ל-Co-op Translator מקוד Python:

1. הגדירו ספק LLM כמתואר ב- [תצורה](configuration.md), אלא אם אתם רק מכינים מקטעי Markdown או מחברת לתרגום בידי סוכן מארח.
2. החליטו אם האפליקציה שלכם אחראית על קלט/ופלט.
3. השתמשו בממשקי API של תוכן כשהאפליקציה שלכם קוראת וכותבת קבצים בודדים.
4. השתמשו ב- `run_translation` כשהמטרה היא ש-Co-op Translator יעבד מאגר כמו ה-CLI.
5. השתמשו ב- `run_review` אחרי התרגום אם דרושות לכם בדיקות דטרמיניסטיות באוטומציה.

| מטרה | ממשק API להתחלה |
| --- | --- |
| תרגום מחרוזת או קובץ Markdown יחיד | `translate_markdown_content` |
| תרגום מטען של מחברת אחת | `translate_notebook_content` |
| תרגום תמונה אחת | `translate_image_content` |
| מתן אפשרות לסוכן מארח לתרגם מקטעי Markdown או מחברת | `start_markdown_agent_translation` או `start_notebook_agent_translation` |
| שכתוב קישורים מתורגמים לאחר בחירת נתיב פלט | `rewrite_markdown_paths` או `rewrite_notebook_paths` |
| תרגום מאגר שלם | `run_translation` |
| בדיקת פלט מתורגם | `run_review` |

## תרחיש 1: תרגום קבצים או מסמכים בודדים

השתמשו בתהליך הזה כשכבר יש לכם קובץ, מאגר נתונים של עורך, מטען של מחברת, בקשת MCP או קלט של צינור עיבוד מותאם אישית. הקוד שלכם אחראי על קלט/ופלט:

1. קראו את תוכן המקור.
2. קראו לממשק API לתרגום תוכן.
3. אם התוכן המתורגם יישמר בתיקיית תרגום של פרויקט, אפשר לקרוא גם לממשק API לשכתוב נתיבים.
4. שמרו או החזירו את התוצאה מהאפליקציה שלכם.

ממשקי ה-API לתרגום תוכן אינם מאתרים פרויקטים, אינם כותבים מטא-נתונים, אינם מוסיפים כתבי ויתור ואינם משכתבים קישורים באופן אוטומטי.

### קובץ Markdown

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

אם ה-Markdown המתורגם לא יישמר במבנה של פרויקט Co-op Translator, דלגו על `rewrite_markdown_paths` ושמרו את המחרוזת המתורגמת ישירות.

### קובץ מחברת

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

`translate_notebook_content` מתרגם תאי Markdown ומשמר תאים שאינם Markdown. שכתוב נתיבים חל רק על תאי Markdown.

### קובץ תמונה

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

`translate_image_content` קורא את תמונת המקור ומחזיר תמונה מרונדרת מסוג `PIL.Image.Image`. הוא אינו כותב מטא-נתונים של תמונה מתורגמת.

## תרחיש 2: תרגום מאגר שלם

השתמשו בתהליך הזה כשאתם רוצים שממשק ה-Python יתנהג כמו ה- `translate` CLI. `run_translation` מאתר קבצים נתמכים, מתרגם סוגי תוכן שנבחרו, משכתב נתיבים, כותב קובצי פלט, מעדכן מטא-נתונים ומבצע משימות תחזוקה של התרגום, כגון ניקוי.

`run_translation` היא נקודת הכניסה המועדפת לתזמור פרויקטים. `translate_project` מיוצא ככינוי תאימות בעל אותה התנהגות.

תרגום קובצי Markdown במאגר הנוכחי לקוריאנית וליפנית:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

תרגום מחברות בלבד מתוך שורש פרויקט מסוים:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

תצוגה מקדימה של היקף התרגום בלי לכתוב קבצים:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

הגדרת מקור, פלט, איתור והקשר מפורשים להרצת סוכן:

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

`source` ו- `output` הם כינויים של `root_dir` ושל `translations_dir`.
פותר הנתיבים המשותף מחריג אוטומטית תיקיית פלט המקוננת
בתוך המקור. מחרוזת הקשר או קובץ הקשר בקידוד UTF-8 מוכנסים אחרי
כללי שימור התחביר המחייבים ולפני תוכן המקור.

תרגום קובצי טקסט במקביל בכל שלב תרגום:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` חייב להיות מספר שלם חיובי, וברירת המחדל היא `1`. הוא מגביל את מספר משימות
הקובץ/והשפה הפעילות, כולל תרגומים מיושנים ושפות שבהן מתורגם README בלבד.
תמונות שומרות על המקביליות הקיימת שלהן, והשורשים והקבוצות עדיין רצים
ברצף. בחרו מגבלה שמתאימה למכסות של הספק שלכם; זו אינה הגבלת קצב של
בקשות לדקה. התוצאות נשארות משויכות לצמד הקובץ והשפה שלהן גם כשהמשימות
של הקובץ/מסתיימות שלא לפי הסדר.

רישום אירועי התקדמות מובְנים לצורך אינטגרציה:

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

האירועים משתמשים בסכימה עם גרסאות `co-op.translation.event.v1`. על האינטגרציות
להסתמך על שדות יציבים כגון `type` ו- `stage_key`, ולא על טקסט
הקונסולה שמיועד למשתמש או על `stage_label`. כל אירוע כולל `schema`, `type`,
`run_id`, וכן `timestamp`; השדות הייחודיים לסוג כוללים קובץ ושפה,
מקטע וניסיון חוזר, התקדמות שלבים, הערכות ומספרי התרגומים הסופיים והכושלים.
האירועים אינם מכילים פרטי גישה של ספק, הנחיות או
תוכן מסמכים מתורגמים.

כאשר `plan_json_path` מוגדר, התוכנית משתמשת ב-
`co-op.translation.plan.v1`. היא מתעדת נתיבים שנפתרו, תבניות הכללה והחרגה, שפות, צמדים חדשים של
קובץ/מיושנים/ונוכחיים של קובץ ושפה, הערכות, וכן
האם נדרשת גישה לספק. תוכנית מרובת שורשים מכילה `plans`
מערך של רשומות, אחת לכל שורש.

תרגום של כמה שורשי תוכן בקריאה אחת:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

כתיבת תרגומים לקבוצות פלט מפורשות:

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

שימוש במציין מיקום לפי שפה, כשכל שפה צריכה להכיל תיקיית משנה מקוננת:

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

אם אף אחד מאלה `markdown`, `notebook`, או `images` לא מוגדר, ה-API מתרגם את כל הסוגים הנתמכים: Markdown, מחברות ותמונות.

<a id="configure-markdown-recovery-models"></a>

**הגדרת מודלי שחזור ל-Markdown**

העבירו שמות פריסה ממשאב Azure OpenAI הראשון שהוגדר, כדי לבחור
מודל ראשי ומודל שחזור להרצת תרגום ב-Python.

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

אם הפריסה הראשית נכשלת פעמיים בבדיקות הפלט של המקטע, Co-op
Translator משתמש בפריסת השחזור פעם אחת עבור אותו מקטע. אם המתרגם
אימת את תחילת המקטע, הוא שולח רק את החלק החסר. התקציב
חל על כל הקבצים והקבוצות בהרצה הזאת. כשמתבקשות כמה שפות,
התקציב מחולק ביניהן באופן שווה, והשיחות הנוספות מוקצות לפי
סדר הבקשות. אם מספר השפות עולה על התקציב, כל שפה יכולה להשתמש
בשיחה אחת, כל עוד נותר תקציב להרצה.

כאשר אימות מיקום של קישורים או קוד נכשל, הניסיון החוזר מתרגם מקטעי
טקסט הניתנים לעריכה, מרכיב אותם מחדש ב-Markdown המקורי ומאמת את
התוצאה. בניתוב מפורש של מודלי Markdown, האימות שומר על
הסדר המקורי של סמני הקישורים והקוד המוגנים בכל שורה ודוחה קוד Markdown חדש
שהוכנס מחוץ לסמנים האלה.

### שימור עריכות אנושיות שאושרו באמצעות ספק מצב תרגום

כברירת מחדל, Co-op Translator ממשיך ברמת הקובץ. מדלגים על קבצים שהושלמו
ושגיבובי המקור שלהם תואמים, וקבצים שנכשלו מנוסחים מחדש בהרצה הבאה.
כשמקור Markdown אינו עדכני, הקובץ המתורגם כולו נוצר מחדש.
כרגע אין תמיכה במצב המשך שמור ברמת המקטע. אינטגרציות מתארחות
יכולות להעביר באופן אופציונלי `TranslationStateProvider` כדי לשמר עריכות אנושיות
במקטעי מקור שלא השתנו.

הספק מספק את צמד המקור והיעד האחרון שאושר/ומתעד כל מועמד חדש. האישור נותר באחריות האינטגרציה — למשל,
לאחר מיזוג בקשת משיכה של תרגום:
למשל:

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

עבור קובצי Markdown עם קו בסיס מאושר ותקף, Co-op Translator מיישר
בלוקים ברמה העליונה של Markdown. בלוקי מקור שלא השתנו משתמשים מחדש בבלוקים
המתורגמים הנוכחיים, כולל עריכות שבוצעו בידי אנשים; בלוקי מקור ששונו או נוספו נשלחים
לתרגום; בלוקי מקור שנמחקו מוסרים. אם היישור אינו חד-משמעי,
מבנה היעד השתנה, תרגום של בלוק אינו תקף או שאין קו בסיס
זמין, Co-op Translator חוזר בבטחה למסלול הקיים של תרגום הקובץ כולו.
מסלול תרגום של הקובץ כולו.

ה-API הזה מאחסן מצב תרגום של מסמכים, ולא זיכרון תרגום משותף בין מסמכים של
ביטויים או מקטעים. כרגע הוא חל על תרגום פרויקטים של Markdown.
ההתנהגות של מחברות ותמונות אינה משתנה. העברת `update=True`
עדיין מבקשת יצירה מחדש של הקובץ כולו.

אם לא ניתן לתרגם קובץ אחד או יותר, `run_translation` מעלה
`PartialTranslationError` לאחר שתהליך העבודה של הפרויקט מסתיים, במקום
לדווח על הרצה מוצלחת עם פלט חסר. השדות `translated`, `failed`,
ו- `errors` מתארים את התוצאה החלקית. על האינטגרציות לשמור את מצב התרגום
הקודם שאושר עבור קבצים שנכשלו.

## בדיקת הפלט המתורגם

`run_review` מריץ בדיקות תרגום דטרמיניסטיות ללא פרטי גישה ל-LLM או ל-Vision.

!!! הערת "בטא"
    `run_review` הוא API בטא לבדיקה דטרמיניסטית. הוא אינו קורא לספקי מודלים או כותב קבצים, אך בדיקות וסכימות של בעיות עשויות להשתנות.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

לאחר תרגום README בלבד, השתמשו באותו היקף לבדיקה:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` בודק רק `README.md` תחת כל שורש מקור מוגדר,
כולל `groups` ותיקיות פלט מותאמות אישית. מסמכים אחרים וקובצי README
מקוננים אינם נכללים. היעדר README של מקור גורם להעלאת `ValueError`; בדיקות
תרגום שנכשלות גורמות להעלאת `RuntimeError`.

בדיקת קבצים שהשתנו בלבד ביחס להפניית בסיס והדפסת פלט בסגנון GitHub:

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

## דוגמאות API להעתקה ולהדבקה

תרגום תוכן Markdown ללא כתיבה לקובץ:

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

תרגום Markdown מגן על קוד מגודר, מוזח ומוטבע, על(S) כתובות URL,
יעדי מקטע של GitHub, יעדי קישורים ותמונות ב-Markdown, ותכונות HTML, לפני שליחת הטקסט למודל. תוויות קישורים גלויות,
`href`/`src` טקסט HTML וטקסט רגיל מסביב נשארים ניתנים לתרגום. מקמו שמות משתני סביבה,
פקודות מעטפת, נתיבי קבצים ומזהי תכנות במקטעי קוד, או ספקו הנחיות מפורשות לשימור באמצעות
או
הנחיות שימור מפורשות דרך `context` או
`context_file`.

תרגום ושכתוב של קישורי Markdown:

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

תרגום מאגר באמצעות Python:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

תרגום של כמה שורשים:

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

שימור מונחים במילון מונחים:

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

## נקודות כניסה ציבוריות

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

## ממשקי API לתרגום תוכן

ממשקי API לתרגום תוכן מיועדים לאינטגרציות שכבר יש להן תוכן בזיכרון, כגון הרחבת עורך, כלי MCP, מעבד מחברות או צינור עיבוד מותאם אישית.

| פונקציה | קלט | פלט | קלט//פלט | הערות |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | לא | אסינכרוני. מתרגם תוכן Markdown בלבד. הוא אינו משכתב קישורים, כותב מטא-נתונים או מוסיף כתבי ויתור. |
| `translate_notebook_content` | JSON של מחברת `str` או `dict` | JSON של מחברת `str` | לא | אסינכרוני. מתרגם תאי Markdown ומשמר תאים שאינם Markdown. הוא אינו משכתב קישורים, כותב מטא-נתונים או מוסיף כתבי ויתור. |
| `translate_image_content` | נתיב תמונה | `PIL.Image.Image` | קורא את תמונת המקור בלבד | סינכרוני. מחלץ את הטקסט מהתמונה ומתרגם אותו, ואז מחזיר תמונה מרונדרת. הוא אינו שומר מטא־נתונים של התמונה המתורגמת. |

`translate_markdown_content` וכן `translate_notebook_content` מקבלים ארגומנט אופציונלי מסוג `source_path` דרך האפשרויות שלהם. הנתיב מועבר למתרגם כהקשר; המתקשרים אחראים להחיל כל שינוי נתיב ספציפי לפרויקט לאחר התרגום.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

אפשר להעביר את אותן האפשרויות גם כמילונים:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## ממשקי API לתרגום בסיוע סוכן

ממשקי API בסיוע סוכן אינם קוראים לספק ה־LLM המוגדר דרך Co-op Translator. הם מכינים מקטעי Markdown או מחברת לתרגום בידי סוכן מארח, ואז מרכיבים מחדש את התוכן הסופי מתוך המקטעים המתורגמים.

| פונקציה | מטרה |
| --- | --- |
| `start_markdown_agent_translation` | מחזירה משימת Markdown עצמאית הכוללת מקטעים, הנחיות ומצב להרכבה מחדש. |
| `finish_markdown_agent_translation` | מרכיבה מחדש Markdown מתוך משימה ומקטעים שתורגמו בידי סוכן מארח. |
| `start_notebook_agent_translation` | מחזירה משימת מחברת עם מקטעי תאי Markdown לתרגום בידי סוכן מארח. |
| `finish_notebook_agent_translation` | מרכיבה מחדש JSON של מחברת תוך שמירה על תאי קוד, פלטים ומטא־נתונים. |

תהליך העבודה הזה מיועד בעיקר למארחי MCP. אם דרוש לכם תרגום של מאגר בסביבת ייצור, כאשר Co-op Translator מנהל את הקריאות לספק, השתמשו ב־ `translate_markdown_content`, `translate_notebook_content`, או ב־ `run_translation`.

## ממשקי API לשכתוב נתיבים

ממשקי API לשכתוב נתיבים אינם מבצעים תרגום. הם מעדכנים קישורים ונתיבים ב־frontmatter לאחר שהמתקשרים יודעים מהו נתיב המקור, נתיב היעד המתורגם ומבנה הפרויקט.

| פונקציה | תחום | הערות |
| --- | --- | --- |
| `rewrite_markdown_paths` | גוף Markdown ו־frontmatter | משכתב קישורי Markdown ושדות נתיב נתמכים ב־frontmatter עבור יעד מתורגם. |
| `rewrite_notebook_paths` | תאי Markdown ב־JSON של מחברת | מחיל שכתוב נתיבים של Markdown על כל תא Markdown ומשאיר תאים שאינם Markdown ללא שינוי. |

הארגומנט `policy` יכול להיות מילון עם השדות הבאים:

| שדה | חובה | מטרה |
| --- | --- | --- |
| `language_code` | כן | קוד שפת היעד, כגון `"ko"` או `"pt-BR"`. |
| `root_dir` | לא | שורש פרויקט המקור. ברירת המחדל היא `"."`. |
| `translations_dir` | לא | ספריית הפלט של תרגומי טקסט. ברירת המחדל היא `translations` בתוך `root_dir`. |
| `translated_images_dir` | לא | ספריית הפלט של תמונות מתורגמות. ברירת המחדל היא `translated_images` בתוך `root_dir`. |
| `translation_types` | לא | סוגי התרגום הפעילים. ברירת המחדל היא Markdown, מחברות ותמונות. |
| `lang_subdir` | לא | תת־ספרייה אופציונלית בתוך כל תיקיית שפה. |

## פרמטרים לתרגום פרויקט

| פרמטר | סוג | ברירת מחדל | מטרה |
| --- | --- | --- | --- |
| `language_codes` | `str` | חובה | קודי שפות יעד מופרדים ברווחים, כגון `"ko ja fr"`, או `"all"`. קודי כינוי מנורמלים לערכי BCP 47 קנוניים. |
| `root_dir` | `str` | `"."` | שורש הפרויקט עבור יעד תרגום יחיד. מתעלמים ממנו כאשר מסופקים `root_dirs` או `groups` . |
| `source` | `str \| Path \| None` | `None` | כינוי עבור `root_dir` עבור יעד תרגום יחיד. |
| `update` | `bool` | `False` | מוחק ויוצר מחדש תרגומים קיימים עבור השפות שנבחרו. |
| `images` | `bool` | `False` | כולל תרגום תמונות באמצעות הספק [שהוגדר](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | כולל תרגום Markdown. |
| `notebook` | `bool` | `False` | כולל תרגום מחברות Jupyter. |
| `debug` | `bool` | `False` | מפעיל רישום ביומן לצורכי איתור באגים. |
| `save_logs` | `bool` | `False` | שומר קובצי יומן ברמת DEBUG תחת ספריית השורש `logs/` . |
| `yes` | `bool` | `True` | מאשר הנחיות באופן אוטומטי לשימוש תכנותי וב־CI. |
| `add_disclaimer` | `bool` | `False` | מוסיף הסתייגויות לגבי תרגום מכונה ל־Markdown ולמחברות מתורגמים. |
| `translations_dir` | `str \| None` | `None` | ספריית פלט מותאמת אישית לתרגומי טקסט. נתיבים יחסיים נפתרים ביחס לכל שורש. |
| `output` | `str \| Path \| None` | `None` | כינוי עבור `translations_dir`. |
| `image_dir` | `str \| None` | `None` | ספריית פלט מותאמת אישית לתמונות מתורגמות. נתיבים יחסיים נפתרים ביחס לכל שורש. |
| `root_dirs` | `Iterable[str] \| None` | `None` | שורשים מרובים החולקים את אותן הגדרות פלט. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | זוגות מפורשים של `(root_dir, translations_dir)` . מקבלים עדיפות על פני `root_dirs`. |
| `repo_url` | `str \| None` | `None` | כתובת URL של המאגר, המשמשת בעת עיבוד הנחיות לטבלת השפות ב־README. |
| `glossaries` | `Iterable[str] \| None` | `None` | מונחים ממילון מונחים שיש לשמר במהלך התרגום. כפילויות ומונחים ריקים מנורמלים. |
| `dry_run` | `bool` | `False` | מעריך את היקף התרגום ומציג תצוגה מקדימה של התנהגות ההעברה בלי לכתוב קבצים. |
| `concurrency` | `int` | `1` | מספר מרבי של תרגומי קובצי טקסט ושפה/בו־זמנית בכל שלב. חייב להיות מספר שלם חיובי; אינו משנה את המקביליות של התמונות. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | שמות פריסה אופציונליים של Azure ותקציב לכל הריצה לשחזור מקטעי Markdown. |
| `include` | `Iterable[str] \| None` | `None` | כולל נתיבי מקור שתואמים לאחד מדפוסי glob שסופקו. |
| `exclude` | `Iterable[str] \| None` | `None` | מחריג נתיבי מקור שתואמים לאחד מדפוסי glob שסופקו. עץ הפלט שנפתר מוחרג תמיד אם הוא נמצא בתוך המקור. |
| `context` | `str \| None` | `None` | הנחיות למונחים ולסגנון המוחלות לאחר כללי התחביר המחייבים. |
| `context_file` | `str \| Path \| None` | `None` | קובץ UTF-8 המכיל הקשר לתרגום. כאשר מוגדר גם `context` תוכן הקובץ מצורף אחריו. |
| `progress_callback` | `Callable \| None` | `None` | מקבל אובייקטי `co-op.translation.event.v1` . |
| `json_events_path` | `str \| Path \| None` | `None` | כותב אירועי התקדמות בפורמט NDJSON. מושבת בהרצה יבשה. |
| `plan_json_path` | `str \| Path \| None` | `None` | כותב תוכנית `co-op.translation.plan.v1` , גם במהלך הרצה יבשה. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | מתאם אופציונלי לשמירת קו בסיס מאושר ומועמדים עבור עדכוני Markdown מצטברים. השמטתו משמרת את ההתנהגות הקיימת של טיפול בקובץ המלא. |

## פרמטרים לסקירה

`run_review` משקף בכוונה את חתימת `run_translation` במידת האפשר, כדי שאפשר יהיה לעבור באמצעות אוטומציה בין תהליכי עבודה של תרגום ושל סקירה עם הסתעפות מינימלית.

| פרמטר | סוג | ברירת מחדל | מטרה |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | תיקיות שפות היעד לסקירה. מחרוזות המופרדות ברווחים ואוספים מתקבלים. `"all"` סוקר את כל שפות התרגום שהתגלו. |
| `root_dir` | `str` | `"."` | שורש הפרויקט עבור יעד סקירה יחיד. מתעלמים ממנו כאשר מסופקים `root_dirs` או `groups` . |
| `markdown` | `bool` | `False` | כולל קובצי מקור של Markdown ו־MDX. |
| `notebook` | `bool` | `False` | כולל קובצי מקור של מחברות Jupyter. |
| `images` | `bool` | `False` | שמור לתאימות עם אפשרויות התרגום. הפניות לתמונות בקישורים נבדקות מתוך Markdown. |
| `translations_dir` | `str \| None` | `None` | ספריית פלט מותאמת אישית לתרגומי טקסט. נתיבים יחסיים נפתרים ביחס לכל שורש. |
| `include` | `Iterable[str] \| None` | `None` | כולל נתיבי מקור שתואמים לאחד מדפוסי glob שסופקו. |
| `exclude` | `Iterable[str] \| None` | `None` | מחריג נתיבי מקור שתואמים לאחד מדפוסי glob שסופקו. עץ הפלט הפנימי מוחרג אוטומטית. |
| `root_dirs` | `Iterable[str] \| None` | `None` | שורשים מרובים החולקים את אותן הגדרות פלט. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | זוגות מפורשים של `(root_dir, translations_dir)` . מקבלים עדיפות על פני `root_dirs`. |
| `changed_from` | `str \| None` | `None` | הפניית Git המשמשת להגבלת הסקירה לקובצי מקור שהשתנו. |
| `readme_only` | `bool` | `False` | סקור רק את `README.md` תחת כל שורש מקור. היעדר README במקור גורם להעלאת `ValueError`. |
| `output_format` | `str` | `"text"` | פורמט פלט הסקירה. הערכים הנתמכים הם `"text"`, `"github"`, וכן `"json"`. |
| `fail_on_warnings` | `bool` | `False` | התייחס לאזהרות כאל כשלים בנוסף לשגיאות. |
| `debug` | `bool` | `False` | הפעל רישום ביומן לצורכי איתור באגים. |
| `save_logs` | `bool` | `False` | שמור קובצי יומן ברמת DEBUG תחת ספריית השורש `logs/` . |

אם אף אחד מאלה `markdown`, `notebook`, או `images` אינו מוגדר, ה־API סוקר Markdown, מחברות והפניות לקישורי תמונות, היכן שהדבר רלוונטי. הסקירה אינה קוראת לספק LLM ואינה דורשת מפתחות API.

פלט הסקירה בפורמט JSON משתמש ב־ `co-op.translation.verification.v1`. הוא מדווח על
קובצי המקור והשפות שנפתרו, מצב ומספרי בעיות, ערכים בוליאניים המציינים אם
המקור עדכני, מבנה Markdown תקין, התוכן שלם לכאורה, המחרוזות המוגנות
והקישורים תקינים, ולאחר מכן רשומות בעיות מובְנות. זיהוי של בלוקים חסרים,
בלוקים כפולים וקטעי פרוזה חשודים שלא תורגמו מתבסס על היוריסטיקות
דטרמיניסטיות. הבדיקות האלה מסמנות נזק או השמטות אפשריים; הן אינן מודדות
נכונות לשונית או איכות סגנונית.

## דרישות תצורה

ממשקי API לתרגום הנשענים על ספק דורשים הגדרה של הספק לפני התרגום:

- תרגום Markdown ומחברות דורש ספק LLM. יש להגדיר את Azure OpenAI, את OpenAI או את Anthropic.
- תרגום תמונות משתמש בספק התמונות [שהוגדר](configuration.md#azure-ai-vision).
- `run_translation` מבצע בדיקות קישוריות קלות לפני תחילת תרגום הפרויקט.
- ממשקי API בסיוע סוכן `start_*_agent_translation` ו־ `finish_*_agent_translation` אינם קוראים לספקי ה־LLM של Co-op Translator. יישום המארח או סוכן MCP מתרגם את המקטעים שהוכנו.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, וכן `run_review` הם דטרמיניסטיים ואינם דורשים פרטי גישה לספק.

משתני Azure OpenAI הנדרשים:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

משתני OpenAI הנדרשים:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

משתני Anthropic הנדרשים:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` ו־ `ANTHROPIC_MAX_TOKENS` הם אופציונליים. Microsoft Agent Framework הוא לקוח המודל המוגדר כברירת מחדל עבור כל הספקים החל מ־Co-op Translator 0.22.0. עדיין אפשר לבחור זמנית ב־Semantic Kernel באמצעות `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, אך פעולה זו תפיק אזהרת הוצאה משימוש; ראו את [התצורה](configuration.md#model-client-backend) לתוכנית ההסרה המדורגת.

תמונות משתמשות כברירת מחדל ב־ [GPT-6.1 Terra ב־Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). כדי להשתמש ב־OCR נפרד במקום זאת, הגדירו את Document Intelligence Read כך.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` הוא דטרמיניסטי ואינו דורש הגדרה של LLM או Azure AI Vision.

## הערות על ההתנהגות

- ממשקי ה-API לתרגום תוכן מפרידים בין התרגום לבין שינוי נתיבי הפרויקט. יש לקרוא `rewrite_markdown_paths` או `rewrite_notebook_paths` במפורש כאשר יש להתאים קישורים יחסיים לפרויקט למיקום יעד עבור תוכן מתורגם.
- ממשקי ה-API לתזמור פרויקטים מוסיפים לתרגום התוכן התנהגות הקשורה לפרויקט, לרבות איתור קבצים, כתיבה, שינוי נתיבים, מטא-נתונים, ניקוי והוספת כתבי ויתור אופציונליים.
- `run_translation` מדפיסה סיכומי התקדמות והערכות באמצעות אותו מדווח מבוסס Rich שבו משתמש ה-CLI. פלט שאינו אינטראקטיבי עובר לטקסט פשוט.
- `dry_run=True` מחשבת הערכות באמצעות עדכונים וירטואליים של README, אך אינה כותבת את ה-README או את קובצי התרגום.
- `groups` מעובדים בזה אחר זה. הערכה מצטברת אחת מודפסת לפני תחילת העבודה.
- כאשר נבחר תרגום תמונות, היעדר הגדרות Vision גורם לשגיאה לפני תחילת התרגום.
- תיקיות שפה קיימות המבוססות על כינויים מזוהות, וניתן להעבירן לשמות תיקיות שפה קנוניים כחלק מהריצה.
- `run_review` נכשלת כאשר חסרים קובצי תרגום, חסרים מטא-נתוני תרגום או שהם מיושנים, או כאשר כותרת Markdown פגומה/בלוקי קוד, וכן JSON לא תקין של מחברות מתורגמות.
- `run_review` מדווחת כברירת מחדל כאזהרות על יעדי קישורים מקומיים חסרים של Markdown ותמונות.

## נתיב הקריאה הפנימי

ה-API מאציל את העבודה לאותה מימוש ליבה שמשמש את ה-CLI:

תרגום:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`או `translate_image_content` לתרגום בזיכרון.
2. `co_op_translator.api.translation.rewrite_markdown_paths` או `rewrite_notebook_paths` לעיבוד מפורש לאחר שינוי הנתיבים.
3. `co_op_translator.api.translation.run_translation` לתזמור מלא של הפרויקט.
4. `co_op_translator.config.Config`, `LLMConfig`וכן `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. מיקסינים ממוקדים לתרגום פרויקטים של Markdown, מחברות ותמונות.
8. מתרגמי Markdown, מחברות, טקסט ותמונות תחת `co_op_translator.core`.

סקירה:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. בדיקות דטרמיניסטיות תחת `co_op_translator.review.checks`

המחלקות הבאות שימושיות למתחזקים, אך אינן מיוצאות כחלק מהממשק היציב ברמת החבילה.

| מחלקה | מודול | תחום אחריות |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | מתאמת תרגום ברמת הפרויקט, ניהול תיקיות, נרמול מטא-נתונים לכל שפה והעברה למתרגמי Markdown, מחברות ותמונות. |
| `TranslationManager` | `co_op_translator.core.project.translation` | מבצעת את עבודת עיבוד הקבצים האסינכרונית עבור Markdown, מחברות ותמונות, זיהוי תוכן מיושן ועדכון מטא-נתוני תרגום. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | מתזמרת קריאת קובצי Markdown, תרגום תוכן, שינוי נתיבים, מטא-נתונים, כתבי ויתור וכתיבה. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | מתזמרת קריאת קובצי מחברות, תרגום תאי Markdown, שינוי נתיבים, מטא-נתונים, כתבי ויתור וכתיבה. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | מתזמרת איתור תמונות מקור, תרגום תמונות, נתיבי פלט, מטא-נתונים וכתיבה. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | מאתרת זוגות של קובצי Markdown מתורגמים, מעריכה את איכות התרגום וקוראת מטא-נתונים של רמת ביטחון עבור תהליכי תיקון של רמת ביטחון נמוכה. |
| `ReviewRunner` | `co_op_translator.review.runner` | מתאמת בדיקות סקירה דטרמיניסטיות בין קובצי מקור, שפות יעד ושורשי תרגום מוגדרים. |
| `ReviewTarget` | `co_op_translator.review.targets` | מתארת שורש מקור ואת תיקיית הפלט של התרגום הנסקרת עבור אותו שורש. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | מזהה תיקיות שפה ישנות המבוססות על כינויים ומכינה תוכניות להעברתן לתיקיות קנוניות לפי BCP 47. |
| `Config` | `co_op_translator.config.base_config` | טוענת `.env` קבצים ובודקת אם ספקי ה-LLM הנדרשים וספקי Vision האופציונליים מוגדרים. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | מזהה אוטומטית את Azure OpenAI, את OpenAI או את Anthropic, מאמתת את משתני הסביבה הנדרשים ומריצה בדיקות קישוריות לספק. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | מזהה את ספק התמונות שנבחר ומריצה בדיקות קישוריות עבור תרגום תמונות. |
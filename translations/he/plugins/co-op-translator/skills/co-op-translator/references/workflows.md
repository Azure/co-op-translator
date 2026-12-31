# פקודות זרימת עבודה

הריצו פקודות באמצעות סביבת Python של הפרויקט ומתיקיית המקור,
אלא אם צוין במפורש שורש אחר. החליפו את השפות שבדוגמה בשפות שה
משתמש בחר.

## תרגום וסנכרון של המאגר

עבור Markdown ומחברות בפריסת ברירת המחדל `translations/<lang>/` פריסה:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

השתמשו רק `-md` כאשר מחברות אינן בתחום ההיקף. ללא דגל של סוג תוכן,
התרגום כולל תמונות ומחייב הגדרה של Vision.
ממשק שורת הפקודה לסקירה בודק יחד קובצי Markdown ומחברות; השתמשו ב `run_review` עם
סוגים מפורשים כאשר נדרשת סקירה ממוקדת יותר. הסקירה מחזירה קוד יציאה שאינו אפס
או מעלה `RuntimeError` באמצעות Python, כאשר היא מוצאת שגיאות. בדקו
את הבעיות שדווחו לפני שתתייחסו לכך כאל כשל בביצוע.

הפקודה השנייה מבצעת קריאות לספק וכותבת קבצים. התזמור הרגיל
עשוי גם לעדכן טבלאות שפות ב-README, להעביר תיקיות שפה מדור קודם, ול
נקות תרגומים יתומים. בדקו את ההבדלים הסופיים. `-y` מסיר
הנחיות אינטראקטיביות; הוא אינו מרחיב את הרשאת המשתמש.

ההתקדמות המובנית משתמשת ב `co-op.translation.event.v1`קראו את `type`, `stage_key`,
`language`, `current_path`, `completed`ואת `total` כאשר הם קיימים. הספירות הן
ספציפיות לשלב. בדקו את השגיאות ואת הסקירה הסופית, ולא רק את האירוע האחרון.
`--dry-run` אינו כותב קובץ אירועים.

עבור פריסות מותאמות אישית, השתמשו ב-API הציבורי. כך תוכלו לפעול בלי להסתמך על דגלי שורת פקודה חדשים יותר של תיקיית הפלט:
עבור פריסות מותאמות אישית, השתמשו ב-API הציבורי. כך תוכלו לפעול בלי להסתמך על דגלי שורת פקודה חדשים יותר של תיקיית הפלט:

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

בדקו בקפידה פריסות מותאמות אישית: אם אבחון מתייחס לתרגומים שנוצרו כאל קובצי מקור, בדקו את מנגנוני הגילוי וההחרגה לפני פירוש הספירה.
אל תמחקו תרגומים ואל תשתיקו מחלקת אזהרות שלמה כדי שהסקירה תעבור.
אל תמחקו תרגומים ואל תשתיקו מחלקת אזהרות שלמה כדי שהסקירה תעבור.

עבור MCP קיים, קראו ל `run_translation` עם אותן הגדרות, ואת
`dry_run=true`כדי לבצע עבודה שכבר אושרה, הגדירו `dry_run=false` ואת
`confirm_write=true`בדקו את `ok`, `error`ואת `events`השתמשו ב `run_review`
לאחר מכן. ייתכן שלשמות הכלים תהיה מרחב שמות ייחודי למארח.

## Markdown בסיוע סוכן

ה-API הציבורי של Python ו-MCP משתמשים באותו חוזה של הכנה/וסיום. ב-Python,
שמרו את המשימה ואת מקטעי התרגום כ-JSON בקידוד UTF-8 מחוץ לסריקת המקור, אם
פקודות נפרדות צריכות לשתף מצב. אל תשמרו את מצב המשימה בזיכרון בלבד
בין תהליכי מעטפת.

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

`source_text` ו `completed_translations` לעיל הם המקורות והתרגומים בפועל
שסיפק סוכן המארח. הם אינם מחזור אוטומטי מול ספק. אם נתיב היעד משנה נתיבים יחסיים, קראו ל
לפני השמירה ובדקו את דוגמאות הקוד שנכתבו מחדש: `rewrite_markdown_paths`
לפני השמירה ובדקו את דוגמאות הקוד שנכתבו מחדש:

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

עם MCP, שלחו את המקור המלא `job` ואת מקטעי התרגום אל
`finish_markdown_agent_translation`ולאחר מכן כתבו את הערך שהוחזר `content`.

## מחברות בסיוע סוכן

השתמשו ב `start_notebook_agent_translation(notebook, language_code, source_path)` וב
`finish_notebook_agent_translation(job, translated_chunks)` במקום זאת. תרגמו את
מקטעי תאי Markdown שהוחזרו. שמרו על מזהי התאים, הקוד, הפלטים, מספרי הביצועים והמטא-נתונים של המחברת. השתמשו ב
עבור נתיבים שהשתנו. `rewrite_notebook_paths` עבור נתיבים שהשתנו.
תוצאת הסיום שומרת את מחרוזת ה-JSON ב `result["notebook"]`; Markdown
משתמש ב `result["content"]`בדקו את `result["warnings"]`פענחו את ה-JSON של המחברת
והשוו בין התאים שאינם Markdown לבין המקור.

## הגדרות ומקורות עזר עדכניים

השתמשו בהגדרות הקיימות. אצוות של מאגר דורשות פרטי גישה ל-Azure OpenAI, ל-OpenAI או ל-Anthropic; טקסט בתמונות דורש בנוסף Azure AI Vision. מצב סוכן המארח שלמעלה
אינו משתמש בפרטי הגישה של הספקים האלה.
אינו משתמש בפרטי הגישה של הספקים האלה.

- [הגדרות ספקים](https://azure.github.io/co-op-translator/configuration/)
- [API של Python](https://azure.github.io/co-op-translator/api/)
- [הגדרה וכלים של MCP](https://azure.github.io/co-op-translator/mcp/)
- [מדריך עזר לשורת הפקודה](https://azure.github.io/co-op-translator/cli/)

עיינו בעזרה של הגרסה המותקנת ובמקורות העזר האלה כאשר ההתנהגות שונה.
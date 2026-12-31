# בחרו את זרימת העבודה שלכם

אפשר להשתמש ב-Co-op Translator בשלוש דרכים: באמצעות CLI, ממשק ה-API של Python ושרת MCP. לכולם אותן יכולות תרגום, אך כל אחד מתאים לזרימת עבודה אחרת.

היעזרו בדף הזה כדי להחליט מאיפה להתחיל.

**אם אתם עורכים תרגומים ידנית:** תהליכי העבודה המוגדרים כברירת מחדל של CLI ושל Actions מתרגמים מחדש במלואם קובצי מקור שהשתנו, ולכן הניסוח שלכם בקבצים האלה עלול להידרס. בדקו את ההבדלים לפני אישור עדכון. כדי לשמר ברמת בלוקים ב-Markdown עריכות שאושרו, השתמשו ברכיב האופציונלי [ספק מצב התרגום של Python API](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## החלטה מהירה

| אם ברצונכם... | השתמשו ב | התחילו כאן |
| --- | --- | --- |
| לתרגם או לסקור מאגר ממסוף | CLI | [מדריך עזר ל-CLI](cli.md) |
| להוסיף תרגום לסקריפט Python, לשירות, למחברת או למשימת CI | Python API | [Python API](api.md) |
| לאפשר לסוכן AI לתרגם או לסנכרן תיעוד של מאגר | כישור לסוכן | [זרימת עבודה של סוכן AI](agents.md) |
| לאפשר לעורך או ללקוח תואם MCP להפעיל כלי תרגום | שרת MCP | [שרת MCP](mcp.md) |
| לתרגם מסמך Markdown, מחברת או תמונה יחידים שהיישום שלכם כבר טען | Python API או שרת MCP | [Python API](api.md) או [שרת MCP](mcp.md) |
| לתרגם מאגר שלם עם תיקיות פלט ומטא-נתונים סטנדרטיים | CLI או `run_translation` | [מדריך עזר ל-CLI](cli.md) או [Python API](api.md) |

## מתי להשתמש ב-CLI

בחרו ב-CLI כאשר אדם או משימת CI מפעילים את תרגום המאגר מתוך מעטפת פקודה.

CLI הוא הדרך הישירה ביותר כשברצונכם ש-Co-op Translator יאתר קובצי פרויקט, ייצור פלטים מתורגמים, ישמר את מבנה הפרויקט, יעדכן מטא-נתונים ויפעיל פקודות סקירה.

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

בדוגמה הזו מתורגמים קובצי Markdown ומחברות. הוסיפו `-img` רק לאחר הגדרה של [ספק תמונות](configuration.md#azure-ai-vision). להרצה ראשונה של Markdown בלבד, פעלו לפי [התרגום הראשון שלכם](first-translation.md).

מתאים במיוחד כאשר:

- אתם מתרגמים מאגר מתוך המסוף שלכם.
- אתם רוצים פקודה שניתן להריץ שוב ושוב בתהליכי CI או בהפצה.
- אתם רוצים גילוי פרויקטים מובנה, נתיבי פלט, מטא-נתונים, ניקוי וסקירה.
- אתם מעדיפים ממשק פקודות על פני כתיבת קוד Python.

## מתי להשתמש ב-Python API

בחרו ב-Python API כאשר הקוד שלכם אמור לשלוט בזרימת העבודה.

ה-API שימושי ליישומים, לסקריפטים לאוטומציה, למחברות, לשירותים ולצינורות עיבוד מותאמים אישית. הוא מאפשר לקרוא לממשקי API ברמה נמוכה לתרגום תוכן בקבצים נפרדים, או להריץ את אותו תהליך תזמור ברמת המאגר שמשמש את ה-CLI.

תרגמו מסמך Markdown יחיד והחליטו היכן לשמור אותו:

```python
import asyncio
from pathlib import Path

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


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
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

הריצו תרגום של מאגר מתוך Python:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    notebook=True,
    images=False,
    dry_run=True,
)
```

מתאים במיוחד כאשר:

- היישום שלכם כבר קורא קבצים, מאגרי נתונים בזיכרון, מחברות או נתוני תמונה בצורת בתים.
- אתם זקוקים לאימות, לאחסון, לרישום ביומן, לניסיונות חוזרים או לתהליכי אישור מותאמים אישית.
- אתם רוצים לתרגם מסמך, מחברת או תמונה יחידים בלי לעבד מאגר שלם.
- אתם רוצים לתרגם מאגר, אך מתוך אוטומציה ב-Python ולא באמצעות פקודה במעטפת.

## מתי להשתמש בשרת MCP

בחרו בשרת MCP כאשר סוכן, עורך או לקוח תואם MCP אמורים להפעיל את הכלים של Co-op Translator.

בהגדרה המקומית הרגילה, המשתמש אינו צריך להפעיל ולהשאיר שרת פועל ידנית. לקוח ה-MCP מפעיל את `co-op-translator-mcp` דרך `stdio` כשנחוצים לו הכלים.

דוגמאות לבקשות משתמש שסוכן יכול לטפל בהן:

- "תרגם את קובץ ה-Markdown הזה לקוריאנית ושמור על תקינות הקישורים."
- "תרגם את קובץ ה-Markdown הזה לקוריאנית באמצעות זרימת העבודה של MCP בסיוע סוכן, והשתמש במודל משלך עבור מקטעי התרגום."
- "תרגם את המחברת הזו לקוריאנית, שמור על תאי הקוד והשתמש ב-Co-op Translator MCP כדי לשחזר את המחברת."
- "תרגם את הטקסט שבתמונה הזו ליפנית ושמור את התוצאה."
- "בצע הרצת ניסיון של תרגום המאגר לספרדית ואמור לי מה ישתנה."
- "בדוק אם פלט התרגום לקוריאנית מעודכן."

עבור Markdown ומחברות, MCP יכול לפעול בשני מצבים:

| מצב | מתי להשתמש | כלים עיקריים |
| --- | --- | --- |
| בסיוע סוכן | סוכן המארח של MCP אמור לתרגם את המקטעים באמצעות המודל שלו, ללא פרטי כניסה לספק LLM של Co-op Translator. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| מבוסס ספק | Co-op Translator אמור לקרוא ישירות ל-Azure OpenAI, ל-OpenAI או ל-Anthropic. | `translate_markdown_content`, `translate_notebook_content` |

מבנה קריאה לכלי Markdown של MCP המבוסס על ספק:

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Setup\n\nInstall Co-op Translator first.",
    "language_code": "ko",
    "options": {
      "source_path": "docs/setup.md"
    }
  }
}
```

מבנה קריאה לכלי תמונות של MCP:

```json
{
  "tool": "translate_image_content",
  "arguments": {
    "image_path": "assets/architecture.png",
    "language_code": "ko",
    "output_path": "translated_images/ko/assets/architecture.png"
  }
}
```

כברירת מחדל, תרגום מאגר דרך MCP מתבצע בהרצת ניסיון:

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": ["ko"],
    "translate_markdown": true,
    "translate_notebooks": true,
    "translate_images": false,
    "dry_run": true
  }
}
```

מתאים במיוחד כאשר:

- אתם רוצים תהליכי תרגום בשפה טבעית בתוך סוכן או עורך.
- אתם רוצים לתרגם Markdown או מחברת, כאשר מודל סוכן המארח מתרגם מקטעים שהוכנו מראש.
- אתם רוצים שהסוכן יתרגם תוכן נבחר במקום מאגר שלם.
- אתם רוצים שלב אישור לפני כתיבה לכל המאגר.
- אתם רוצים ממשק אחד שמספק כלי Markdown, מחברות, תמונות, סקירה ושכתוב נתיבים.

## איך הם משתלבים זה בזה

CLI הוא ברירת המחדל הטובה ביותר לבני אדם שמתרגמים מאגרים. Python API הוא הבחירה הטובה ביותר כאשר הקוד שלכם מנהל את זרימת העבודה. שרת MCP הוא הבחירה הטובה ביותר כאשר סוכן או עורך מנהלים את זרימת העבודה.

כל שלוש הדרכים משתמשות באותו API ציבורי של Co-op Translator, כך שתוכלו להתחיל ב-CLI, להוסיף אוטומציה באמצעות Python בהמשך, ולחשוף את אותן היכולות ללקוחות MCP כשתזדקקו לזרימות עבודה שמופעלות בידי סוכן.
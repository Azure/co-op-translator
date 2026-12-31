# מדריך למתחזק

הדף הזה מסכם כיצד ה-API, ה-CLI ואתר התיעוד מחוברים זה לזה.

## גבול ה-API הציבורי

ה-API היציב של Python מיוצא מתוך:

```python
co_op_translator.api
```

ה-API הציבורי מאורגן לפי עזרי תרגום תוכן, עזרי שכתוב נתיבים, תזמור פרויקטים וסקירה:

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

`TranslationStateProvider` משמש כגבול ההתמדה עבור אינטגרציות מתארחות.
עליו לשמור מועמדים שנוצרו בנפרד מקווי הבסיס שאושרו, כדי ש
תרגום שלא מוזג לא יהפוך למקור האמת.

בעת הוספת ממשקי API ציבוריים חדשים, יש לעדכן את:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- בדיקות ה-API הרלוונטיות תחת `tests/co_op_translator/`כגון `test_api.py` או `test_review_api.py`

יש להימנע מתיעוד של `core` מודולים כממשקי API יציבים, אלא אם הפרויקט מתכוון לתמוך בהם ישירות.

## נקודות כניסה של ה-CLI

החבילה מגדירה את סקריפטי Poetry הבאים:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` מבצע ניתוב לפי שם הסקריפט:

- `translate` קורא ל- `co_op_translator.cli.translate.translate_command`
- `evaluate` קורא ל- `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` קורא ל- `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` קורא ל- `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` עוקף את `__main__.py` וקורא ל- `co_op_translator.mcp.server:main` ישירות.

בעת הוספה או שינוי של אפשרויות CLI, יש לעדכן את:

- ה- `src/co_op_translator/cli/*.py` הפקודה הרלוונטית
- `docs/cli.md`
- בדיקות הקשורות ל-CLI, אם ההתנהגות משתנה

## שרת MCP

שרת MCP ממומש בתוך:

```python
co_op_translator.mcp.server
```

השרת עוטף במכוון את ה-API הציבורי של Python במקום לקרוא למודולים ברמה נמוכה יותר `core` . יש לשמור על הגבול הזה כדי שלקוחות MCP, משתמשי Python וה-CLI יתנהגו באופן זהה.

בעת הוספה או שינוי של כלי MCP, יש לעדכן את:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` אם משתנה פני השטח של ה-API הציבורי

כלי תרגום המאגר ניתנים להפעלה באמצעות מודל דרך MCP ויכולים לכתוב לקבצים רבים. יש להשאיר את `dry_run=True` כברירת המחדל ולדרוש את `confirm_write=True` לפני תרגום פרויקט שאינו במצב יבש.

## תהליך התרגום

תהליך תרגום הפרויקט ברמה הגבוהה הוא:

1. ניתוח ארגומנטים של CLI או פרמטרים של API.
2. אימות הגדרות ה-LLM באמצעות `LLMConfig`.
3. אימות ספק התמונות שהוגדר, כאשר נבחר תרגום תמונות.
4. נרמול קודי שפה.
5. זיהוי כינויים ישנים לתיקיות שפה.
6. הערכת היקף התרגום.
7. עדכון השפה ב-README/ומקטעי הקורס, כאשר הדבר רלוונטי.
8. האצלת תרגום הפרויקט אל `ProjectTranslator`.
9. `ProjectTranslator` מאציל את עיבוד הקבצים אל `TranslationManager`.

`TranslationManager` מורכב משילובים ממוקדים לפי סוג קובץ:

- `ProjectMarkdownTranslationMixin` מטפל בקריאת קובצי Markdown, בתרגום תוכן, בשכתוב נתיבים, במטא-נתונים, בהסתייגויות ובכתיבה.
- `ProjectNotebookTranslationMixin` מטפל בקריאת קובצי מחברת, בתרגום תאי Markdown, בשכתוב נתיבים, במטא-נתונים, בהסתייגויות ובכתיבה.
- `ProjectImageTranslationMixin` מטפל באיתור תמונות ובהפקת טקסט/ותרגומו, בכתיבת תמונות מרונדרות ובמטא-נתונים.

ממשקי ה-API של התוכן ברמה הנמוכה מדלגים על תהליך העבודה של הפרויקט:

1. `translate_markdown_content` וגם `translate_notebook_content` מתרגמים תוכן בזיכרון בלבד.
2. `translate_image_content` מתרגם טקסט בתמונה יחידה ומחזיר אובייקט תמונה מרונדר.
3. `rewrite_markdown_paths` וגם `rewrite_notebook_paths` הם עזרי עיבוד לאחר מפורשים. הם אינם מבצעים תרגום או כתיבה לפרויקט.

## תהליך הסקירה

תהליך הסקירה הדטרמיניסטי הוא:

1. ניתוח ארגומנטים של CLI או פרמטרים של API.
2. נרמול קודי השפה המבוקשים.
3. יצירת יעד סקירה אחד או יותר מתוך `root_dir`, `root_dirs`, או `groups`.
4. הגבלת קובצי המקור באופן אופציונלי באמצעות `--changed-from`.
5. הרצת בדיקות דטרמיניסטיות למבנה, לעדכניות התרגום, לתקינות Markdown ולקישורים מקומיים/ולנתיבי תמונות.
6. הדפסת פלט טקסטואלי או Markdown בסגנון GitHub.
7. יציאה עם כישלון כאשר נמצאות שגיאות בסקירה.

תהליך הסקירה אינו דורש מפתחות API ונשאר זמין לבדיקות מקומיות או ל-CI אופציונלי של צרכנים. המאגר הזה אינו מריץ `co-op-review` באופן אוטומטי בכל בקשת משיכה.

## עדכון תלויות מוצמדות

לאחר שינוי תלות בתוך `pyproject.toml`, יש להריץ את `poetry lock` וליצור מחדש את שני הייצואים באמצעות `poetry-plugin-export`. יש לשמור את גיבובי SHA-256.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

יש להשאיר את `az-ai-healthcheck[vision]` ואת `pyjwt[crypto]` בתוך `requirements.txt` אם המייצא משמיט את השמות הנוספים. יש להריץ את `python -m pytest tests/test_dependency_manifests.py` כדי לבדוק את הגרסאות, הגיבובים והתוספות מול קובץ הנעילה.

לסביבות הבנייה, התיעוד והאתחול של Poetry יש קובצי `requirements-*.in` נפרדים. כדי לרענן אחד מהם, יש להריץ את הפקודה שבכותרת המתאימה `.txt` באמצעות `--upgrade`. משימת ה-fuzz משתמשת בגלגלת Linux x86-64 עבור Python 3.12 בתוך `requirements-fuzz.txt`.

## אתר התיעוד

הגדרות אתר התיעוד נמצאות בתוך:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

תיקיית `docs/` היא המקור הקנוני לתיעוד. אין להוסיף מדריכים חדשים למשתמשי הקצה מחוץ לתיקייה הזאת, אלא אם הפרויקט מוסיף במכוון משטח תיעוד מפורסם נוסף.

בנייה מקומית:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

תצוגה מקדימה מקומית:

```bash
python -m mkdocs serve
```

האתר שנוצר נכתב אל `site/`, תיקייה שמתעלמים ממנה ב-git.

## תהליך העבודה של GitHub Pages

`.github/workflows/docs.yml` בונה את האתר בבקשות משיכה ומפרסם אותו בדחיפות אל `main`.

תהליך העבודה מתקין את:

```bash
pip install --require-hashes -r requirements-docs.txt
```

תהליך העבודה של התיעוד מתקין רק את שרשרת הכלים לתיעוד. `mkdocs.yml` מצביע `mkdocstrings` אל `src/` כדי שניתן יהיה לרנדר דפי API מתוך עץ המקור בלי להתקין את מלוא קבוצת התלויות בזמן ריצה. אם תיעוד API עתידי יצריך ייבוא של ספקי זמן ריצה אופציונליים במהלך הבנייה, יש לעדכן גם את `.github/workflows/docs.yml` וגם את המדריך הזה יחד.

## רף האיכות של התיעוד

לפני מיזוג שינויים בתיעוד, יש להריץ:

```bash
python -m mkdocs build --strict
git diff --check
```

יש להשתמש בבניות קפדניות כדי שקישורים שבורים, ערכי ניווט לא תקינים ובעיות ברינדור API יתגלו מוקדם.
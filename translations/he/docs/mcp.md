# שרת MCP

Co-op Translator כולל שרת Model Context Protocol לסוכנים, לעורכים וללקוחות התואמים ל-MCP.

בהגדרה המקומית המוגדרת כברירת מחדל, המשתמשים אינם צריכים להפעיל שרת נפרד באופן ידני. הם מגדירים את לקוח ה-MCP שלהם, והלקוח מפעיל את `co-op-translator-mcp` באופן אוטומטי באמצעות `stdio` כאשר הוא זקוק לכלים של Co-op Translator.

אם אתם מתלבטים בין CLI, ‏Python API ו-MCP, התחילו ב- [בחירת תהליך העבודה](workflows.md).

השתמשו ב-MCP כאשר סוכן או עורך צריכים לקרוא ישירות ל-Co-op Translator:

| מטרת המשתמש | כלי MCP |
| --- | --- |
| תרגום מסמך Markdown, מחברת או תמונה אחת | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| תרגום תוכן Markdown או מחברת באמצעות מודל הסוכן המארח | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| שכתוב קישורים ב-Markdown או במחברת המתורגמים לאחר בחירת נתיב הפלט | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| תרגום מאגר שלם כמו באמצעות CLI | `run_translation`, `translate_project` |
| סקירת פלט מתורגם ללא פרטי גישה ל-LLM | `run_review` |
| בדיקת יכולות ומצב הסביבה | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

שרת MCP עוטף את אותו Python API ציבורי שמתועד ב- [Python API](api.md). כלים המשתמשים בספקים משתמשים באותם ספקים שהוגדרו עבור CLI ו-Python API. כלים בסיוע סוכן מכינים מקטעים לתרגום בידי סוכן מארח ה-MCP, ולאחר מכן משתמשים ב-Co-op Translator כדי לשחזר את קובץ ה-Markdown או המחברת הסופיים.

## שלב 1: התקנה והגדרה של Co-op Translator

התקינו את Co-op Translator בסביבת Python שבה ישתמש לקוח ה-MCP שלכם:

```bash
pip install co-op-translator
```

לפיתוח מקומי מתוך המאגר הזה, התקינו את החבילה במצב עריכה:

```bash
pip install -e .
```

בחרו את מצב התרגום שבו ישתמש לקוח ה-MCP שלכם:

| מצב | מתי להשתמש | פרטי גישה |
| --- | --- | --- |
| מבוסס ספקים | Co-op Translator קורא ל- `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, או ל- `run_translation`. | התרגום מחייב שימוש ב-Azure OpenAI, ‏OpenAI או Anthropic. תרגום תמונות מחייב גם ספק תמונות. |
| בסיוע סוכן | סוכן מארח ה-MCP מתרגם מקטעים שמוחזרים על ידי `start_markdown_agent_translation` או `start_notebook_agent_translation`. | אין צורך בפרטי גישה לספקי LLM של Co-op Translator עבור מקטעי Markdown או מחברות. מצב בסיוע סוכן עדיין אינו תומך בתרגום תמונות. |

אם אתם מתחילים בתרגום Markdown או מחברות בתוך סוכן כגון Codex או Claude Code, התחילו במצב בסיוע סוכן. השתמשו במצב מבוסס ספקים כאשר אתם רוצים ש-Co-op Translator עצמו יקרא לספקים שהגדרתם, כשאתם מתרגמים תמונות, או כשאתם מבצעים תרגום ברמת המאגר כמו באמצעות CLI.

הגדירו ספק אחד לתהליכי עבודה מבוססי ספקים:

```bash
# Azure OpenAI
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# Or OpenAI
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"

# Or Anthropic
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

ברירת המחדל לתמונות היא [GPT-6.1 Terra ב-Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). כדי להשתמש בנפרד ב-OCR, הגדירו את Document Intelligence Read כך.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! הערה
    מצב בסיוע סוכן תומך כרגע ב-Markdown ובתאי Markdown במחברות. תרגום תמונות עדיין משתמש בצינור התרגום מבוסס הספקים, עם ספק התמונות שנבחר.

## שלב 2: הגדרת לקוח ה-MCP

להגדרה המקומית הרגילה של `stdio` הוסיפו את Co-op Translator לתצורת לקוח ה-MCP שלכם. הלקוח יפעיל ויעצור את התהליך באופן אוטומטי.

תצורה של חבילה מותקנת:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "co-op-translator-mcp",
      "args": []
    }
  }
}
```

תצורה של עותק מקור ב-Windows:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "C:\\Users\\you\\dev\\co-op-translator\\.venv\\Scripts\\python.exe",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "C:\\Users\\you\\dev\\co-op-translator"
    }
  }
}
```

תצורה של עותק מקור ב-macOS או Linux:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "/Users/you/dev/co-op-translator/.venv/bin/python",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "/Users/you/dev/co-op-translator"
    }
  }
}
```

לאחר שינוי תצורת לקוח ה-MCP, הפעילו מחדש את הלקוח או טענו אותו מחדש כדי שיוכל לזהות את השרת החדש.

## שלב 3: אימות השרת בלקוח

בקשו מלקוח ה-MCP להציג את הכלים הזמינים, או הפעילו תחילה אחת מפונקציות העזר לקריאה בלבד:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

בדיקות ראשוניות שימושיות:

| כלי | מה לבדוק |
| --- | --- |
| `get_api_overview` | מאשר שהשרת נגיש ומציג את תהליכי העבודה הזמינים. |
| `list_supported_languages` | מאשר שניתן לטעון את נתוני השפות של החבילה. |
| `get_configuration_status` | מאשר את זמינותם של ספקי LLM וראייה ממוחשבת בלי לחשוף ערכים סודיים. |

## שלב 4: בחירת תהליך עבודה

### תרגום של קבצים או מסמכים בודדים

השתמשו בכלי תוכן מבוססי ספקים כאשר ללקוח ה-MCP כבר יש את תוכן המסמך או את נתיב התמונה, ו-Co-op Translator אמור לקרוא לספקי התרגום שהוגדרו.

עבור Markdown:

1. קראו ל- `translate_markdown_content` עם `document`, `language_code`, ואפשר גם ל- `source_path`.
2. אם התוצאה המתורגמת תיכתב בפריסת פלט של Co-op Translator, קראו ל- `rewrite_markdown_paths`.
3. תנו ללקוח לכתוב או להחזיר את ה- `content`.

עבור מחברות:

1. קראו ל- `translate_notebook_content` עם JSON של מחברת ו- `language_code`.
2. קראו ל- `rewrite_notebook_paths` אם יש להתאים את הקישורים במחברת המתורגמת לנתיב יעד.
3. כתבו או החזירו את JSON הסופי של המחברת.

עבור תמונות:

1. קראו ל- `translate_image_content` עם `image_path`, `language_code`, ואפשר גם `root_dir` או `fast_mode`.
2. קראו את ה- `data_base64` שהוחזר ואת `mime_type`.
3. אם `output_path` סופק, התמונה המתורגמת תישמר גם בנתיב הזה.

כלי התוכן אינם מבצעים גילוי פרויקטים, עדכון מטא-נתונים, הוספת כתבי ויתור או שכתוב אוטומטי של נתיבים. אם אתם רוצים שהסוכן המארח יתרגם מקטעי Markdown או מחברות ללא פרטי גישה לספק LLM של Co-op Translator, השתמשו בתהליך העבודה בסיוע סוכן שלהלן.

### תרגום באמצעות מודל הסוכן המארח

השתמשו בכלים בסיוע סוכן כאשר אתם רוצים שסוכן מארח ה-MCP, כגון עוזר תכנות, יפיק את הטקסט המתורגם במקום להגדיר ספק LLM עבור Co-op Translator.

בלקוח MCP מבוסס צ'אט, בדרך כלל אין צורך לכתוב בעצמכם JSON של כלי. בקשו מהסוכן להשתמש בתהליך העבודה בסיוע סוכן:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

עבור מחברות, השתמשו באותה תבנית:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

אם לקוח ה-MCP שלכם תומך בהנחיות שרת, השתמשו ב- `agent_assisted_markdown_translation_prompt` כדי שהלקוח יטען את הוראות תהליך העבודה הזה.

עבור Markdown:

1. קראו ל- `start_markdown_agent_translation` עם `document`, `language_code`, ואפשר גם ל- `source_path`.
2. תרגמו כל מקטע שהוחזר באמצעות הסוכן המארח, בהתאם ל- `prompt`.
3. קראו ל- `finish_markdown_agent_translation` עם ה- `job` המקורי והמקטעים המתורגמים באמצעות `chunk_id` ו- `translated_text`.
4. אם התוכן ייכתב בנתיב יעד מתורגם, קראו ל- `rewrite_markdown_paths`.

עבור מחברות:

1. קראו ל- `start_notebook_agent_translation` עם JSON של מחברת ו- `language_code`.
2. תרגמו כל מקטע שהוחזר באמצעות הסוכן המארח.
3. קראו ל- `finish_notebook_agent_translation` עם ה- `job` המקורי והמקטעים המתורגמים.
4. קראו ל- `rewrite_notebook_paths` אם יש להתאים את הקישורים במחברת המתורגמת לנתיב היעד.

כלים בסיוע סוכן אינם קוראים לספק ה-LLM שהוגדר באמצעות Co-op Translator. האחריות לתרגום המקטעים שהוחזרו מוטלת על הסוכן המארח. Co-op Translator מטפל בחלוקת Markdown למקטעים, בשימור מצייני מקום, בשחזור frontmatter, בהחלפת תאים במחברות ובנרמול לאחר התרגום.

### תרגום מאגר שלם

השתמשו ב- `run_translation` כאשר המשתמש רוצה ש-Co-op Translator יתנהג כמו `translate` CLI.

ברירת המחדל של תרגום מאגר היא `dry_run=true` כדי שסוכן יוכל לבדוק את היקף העבודה לפני שינוי קבצים:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

תוצאת ה- `run_translation` כוללת מערך `events` עם אירועי התקדמות שמספרי הגרסה שלהם מצוינים. לקוחות MCP צריכים להשתמש בשדות כגון
`co-op.translation.event.v1` ו-
במקום `type`, `stage_key`, `completed`, `total`ו- `current_path` במקום
לנתח טקסט שנלכד מהמסוף. העבירו `json_events_path` כדי לכתוב גם את האירועים האלה
לקובץ NDJSON.

כדי לאפשר כתיבה, על הקורא להגדיר גם את `dry_run=false` וגם את `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` נחשף ככינוי תאימות עבור `run_translation`.

### סקירת פלט מתורגם

השתמשו ב- `run_review` לבדיקות דטרמיניסטיות שאינן מחייבות פרטי גישה ל-LLM או לראייה ממוחשבת:

!!! הערה "בטא"
    MCP חושף את ה-API `run_review` בגרסת בטא. הוא בטוח לתהליכי עבודה של סקירה לקריאה בלבד, אך בדיקות הסקירה וסכמות הבעיות עשויות להשתנות.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

התוצאה כוללת פלט טקסט שנלכד וסיכום סקירה מובנה, כאשר הוא זמין.

## הפעלות ידניות של השרת

הפעלות ידניות מיועדות בעיקר לניפוי באגים או לתעבורות שפועלות כמו שרתים ממושכים.

ניפוי באגים בשרת stdio המוגדר כברירת מחדל:

```bash
co-op-translator-mcp
```

הפעלה מתוך עותק מקור:

```bash
python -m co_op_translator.mcp.server
```

הפעלה של שרת HTTP או SSE ממושך:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

לשילובים מקומיים עם עורכים וסוכנים, העדיפו את תצורת ה- `stdio` המנוהלת על ידי הלקוח שבשלב 2.

## כלים

| כלי | מטרה | כותב קבצים |
| --- | --- | --- |
| `translate_markdown_content` | תרגום מחרוזת Markdown. | לא |
| `translate_notebook_content` | תרגום תאי Markdown ב-JSON של מחברת. | לא |
| `translate_image_content` | תרגום טקסט בתמונה אחת והחזרת נתוני התמונה בקידוד base64. | אופציונלי, רק כאשר `output_path` סופק |
| `start_markdown_agent_translation` | הכנת מקטעי Markdown לתרגום בידי הסוכן המארח, ללא פרטי גישה ל-LLM של Co-op Translator. | לא |
| `finish_markdown_agent_translation` | שחזור Markdown ממקטעים שהסוכן המארח תרגם. | לא |
| `start_notebook_agent_translation` | הכנת מקטעי תאי Markdown במחברת לתרגום בידי הסוכן המארח. | לא |
| `finish_notebook_agent_translation` | שחזור JSON של מחברת ממקטעים שהסוכן המארח תרגם. | לא |
| `rewrite_markdown_paths` | שכתוב נתיבים בגוף Markdown וב-frontmatter עבור יעד מתורגם. | לא |
| `rewrite_notebook_paths` | שכתוב נתיבים בתוך תאי Markdown במחברת. | לא |
| `run_translation` | הפעלת תרגום ברמת הפרויקט כמו באמצעות CLI. | כן, כאשר `dry_run=false` ו- `confirm_write=true` |
| `translate_project` | כינוי תאימות עבור `run_translation`. | כן, כאשר `dry_run=false` ו- `confirm_write=true` |
| `run_review` | הפעלת בדיקות סקירה דטרמיניסטיות. | לא |
| `get_configuration_status` | דיווח על ספקי LLM וראייה ממוחשבת שהוגדרו, בלי לחשוף סודות. | לא |
| `list_supported_languages` | הצגת קודי שפות היעד הנתמכות. | לא |
| `get_api_overview` | תיאור תהליכי העבודה והכלים הזמינים ב-MCP. | לא |

## משאבים

| URI של משאב | מטרה |
| --- | --- |
| `co-op://api` | סקירת JSON של תהליכי עבודה וכלים. |
| `co-op://supported-languages` | רשימת JSON של קודי השפות הנתמכות. |
| `co-op://configuration` | סיכום JSON של זמינות ספקים, ללא סודות. |

## הנחיות

| הנחיה | מטרה |
| --- | --- |
| `translate_markdown_document_prompt` | הדרכת לקוח MCP בתרגום תוכן ובשכתוב נתיבים אופציונלי. |
| `agent_assisted_markdown_translation_prompt` | הדרכת לקוח MCP בתרגום Markdown באמצעות סוכן מארח, ללא פרטי גישה לספקי LLM של Co-op Translator. |
| `translate_repository_prompt` | הדרכת לקוח MCP בתרגום מאגר שמתחיל בהפעלה יבשה. |

## דוגמאות להעתקה ולהדבקה

תרגום תוכן Markdown:

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Hello\n\nWelcome to the course.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

שכתוב קישורים ב-Markdown המתורגם:

```json
{
  "tool": "rewrite_markdown_paths",
  "arguments": {
    "content": "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
    "source_path": "docs/guide.md",
    "target_path": "translations/ko/docs/guide.md",
    "policy": {
      "language_code": "ko",
      "root_dir": ".",
      "translations_dir": "translations",
      "translated_images_dir": "translated_images",
      "translation_types": ["markdown", "images"]
    }
  }
}
```

תרגום Markdown באמצעות מודל הסוכן המארח:

```json
{
  "tool": "start_markdown_agent_translation",
  "arguments": {
    "document": "# Hello\n\nUse `pip install` to get started.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

לאחר שהסוכן המארח יתרגם כל מקטע שהוחזר, השלימו את המשימה באמצעות אובייקט ה- `job` המלא שהוחזר על ידי `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

תצוגה מקדימה של תרגום מאגר:

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": "ko",
    "root_dir": ".",
    "markdown": true,
    "dry_run": true
  }
}
```

## פתרון בעיות

| בעיה | מה כדאי לנסות |
| --- | --- |
| לקוח ה-MCP אינו מוצא את `co-op-translator-mcp`. | השתמשו בנתיב המוחלט לקובץ ההפעלה של Python וב- `["-m", "co_op_translator.mcp.server"]` בתצורת עותק המקור. |
| השרת מופיע ברשימה, אך התרגום נכשל. | קראו ל- `get_configuration_status` ואשרו שספק LLM זמין. |
| נדרש תרגום Markdown או מחברות ללא פרטי גישה לספק. | השתמשו ב- `start_markdown_agent_translation` / `finish_markdown_agent_translation` או במקבילות למחברות, כדי שהסוכן המארח יתרגם את המקטעים. |
| תרגום תמונות נכשל. | בדקו את פרטי הגישה של ספק התמונות שנבחר וקראו ל- `get_configuration_status`. |
| תרגום המאגר אינו כותב קבצים. | הגדירו את `dry_run=false` ואת `confirm_write=true` רק לאחר אישור מפורש של המשתמש. |
| שינויים בתצורת הלקוח אינם מופיעים. | הפעילו מחדש את לקוח ה-MCP או טענו אותו מחדש. |

## הערות בטיחות

- קריאות לכלי MCP נשלטות על ידי המודל באפליקציה המארחת, ולכן תרגום מאגר מתבצע במצב הפעלה יבשה כברירת מחדל.
- תרגום של מאגר שלם יכול ליצור, לעדכן או להסיר קבצים רבים. יש לדרוש אישור מפורש מהמשתמש לפני הגדרת `confirm_write=true`.
- כלי מצב התצורה לעולם אינו מחזיר מפתחות API, נקודות קצה או ערכים סודיים אחרים.
- תרגום תמונות מחזיר נתוני תמונה בקידוד base64. תמונות גדולות עלולות ליצור תגובות גדולות מהכלי.
- כלים בסיוע סוכן מחזירים מקטעי מקור והנחיות למארח MCP. יש להשתמש בהם רק עם תוכן שהמשתמש מסכים לשלוח למודל הסוכן של אותו מארח.
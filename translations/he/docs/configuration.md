# תצורה

Co-op Translator דורש ספק מודל שפה אחד. תרגום תמונות דורש גם [ספק תמונות](#azure-ai-vision).

התצורה נקראת ממשתני סביבה. בפרויקטים מקומיים, יש למקם אותם בקובץ `.env` בשורש הפרויקט.

להגדרת משאבי Azure, ראו [הגדרת Azure AI](azure-ai-setup.md).

## הגדרת סביבת הריצה המקומית

השתמשו בסביבה וירטואלית לפני הרצת ה-CLI באופן מקומי. Co-op Translator תומך ב-Python מגרסה 3.11 עד 3.14.

לשימוש רגיל ב-CLI, התקינו את החבילה שפורסמה בתוך סביבה וירטואלית:

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install co-op-translator
translate --help
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install co-op-translator
translate --help
```

### פיתוח המאגר

לפיתוח המאגר, התקינו את התלויות משורש הפרויקט במקום זאת:

```bash
poetry install
poetry run translate --help
```

לאחר שה-CLI זמין, הגדירו ספק מודל שפה אחד ב- `.env`.

## בחירת ספק

הכלי מזהה ספקים אוטומטית לפי הסדר הבא:

1. Azure OpenAI
2. OpenAI
3. Anthropic

לתרגום נדרשים פרטי גישה של ספק, למעט תצוגות מקדימות כגון `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`, וכן `run_review` הן פעולות תחזוקה דטרמיניסטיות ואינן דורשות פרטי גישה של ספק.

## תשתית לקוח המודל

החל מ-Co-op Translator 0.22.0, ‏Azure OpenAI,‏ OpenAI ו-Anthropic משתמשים כברירת מחדל ב-Microsoft Agent Framework. אין צורך בהגדרת תשתית לשימוש רגיל.

Semantic Kernel עדיין זמין באופן זמני לצורכי תאימות. כדי לבחור בו במפורש, הגדירו:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

שימוש ב-Semantic Kernel מציג אזהרת הוצאה משימוש. מתוכנן להעביר את Semantic Kernel לתלות אופציונלית בגרסה 0.23.0 ולהסיר את האינטגרציה בגרסה 0.24.0, בכפוף לתוצאות התאימות ולמשוב המשתמשים. Anthropic דורש `agent-framework`; בחירה מפורשת ב- `semantic-kernel` עם Anthropic נכשלת עם שגיאת תצורה. ערכים לא תקינים גורמים לכשל במהלך אתחול המתרגם הנתמך בספק, במקום לחזור בשקט לברירת מחדל. עקבו אחר ההשקה ודווחו על חסמים ב- [בעיה ב-GitHub #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

השתמשו ב-Azure OpenAI כשהמודל שלכם נפרס ב-Azure AI Foundry או ב-Azure OpenAI Service.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

בדיקת הקישוריות משתמשת בנקודת הקצה, במפתח ה-API, בגרסת ה-API ובשם הפריסה לפני תחילת התרגום.

## OpenAI

השתמשו ב-OpenAI כשאתם קוראים ישירות ל-API של OpenAI.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` נדרש, כי המתרגם זקוק למודל צ'אט מפורש עבור קריאות API.

השאירו את `OPENAI_ORG_ID` ואת `OPENAI_BASE_URL` ללא הגדרה לצורך הגדרת ברירת המחדל. הוסיפו מזהה ארגון רק אם החשבון שלכם זקוק לו, או כתובת URL בסיסית רק כשמשתמשים בנקודת קצה מותאמת אישית. אל תעתיקו ערכי מציין מיקום עבור הגדרות אופציונליות.

## Anthropic Claude

השתמשו ב-Anthropic כשאתם קוראים ישירות ל-API של Claude. צרו [מפתח API של Anthropic](https://platform.claude.com/docs/en/get-started) ובחרו [מזהה מודל Claude](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` ו- `ANTHROPIC_MODEL` נדרשים. אין צורך להגדיר את `CO_OP_TRANSLATOR_MODEL_CLIENT`; ‏Agent Framework הוא תשתית ברירת המחדל.

השאירו את `ANTHROPIC_BASE_URL` ללא הגדרה עבור ה-API של Anthropic. הגדירו אותו רק כשמשתמשים בנקודת קצה מותאמת אישית.

`ANTHROPIC_MAX_TOKENS` ברירת המחדל היא `8192`, וכך נשאר מקום לסקריפטים עתירי אסימונים כגון Meitei Mayek. הפחיתו את הערך אם המודל שלכם או נקודת קצה תואמת Anthropic מגבילים את הפלט לערך נמוך יותר.

## Azure AI Vision

תרגום תמונות משתמש כברירת מחדל ב- [GPT-6.1 Terra ב-Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). הוא משתמש בפריסת הצ'אט של Terra, או, עבור מודל טקסט אחר, בפריסה בשם `gpt-6.1-terra`. הגדירו את `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` עבור פריסה מותאמת אישית. מפתחות OCR נפרדים אינם משנים את ברירת המחדל.

עבור OCR נפרד, הגדירו את Document Intelligence Read לצד ספק הטקסט הקיים שלכם ((Azure OpenAI,‏ OpenAI או Anthropic)).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

הספק מדור קודם דורש `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. Microsoft תפרוש מ-Image Analysis 4.0 ב- **25 בספטמבר 2028**. [עיינו בשלבי ההעברה](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

אם נבחר תרגום תמונות עם `-img`, `images=True`, או ללא מסנן סוג תוכן, הכלי מאמת את תצורת Vision לפני תחילת התרגום.

## כמה קבוצות של פרטי גישה

שכבת התצורה תומכת בכמה קבוצות של פרטי גישה באמצעות הוספת אותו אינדקס כסיומת למשתנים:

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"

AZURE_OPENAI_API_KEY_2="..."
AZURE_OPENAI_ENDPOINT_2="https://<resource-2>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_2="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_2="<deployment-2>"
AZURE_OPENAI_API_VERSION_2="2024-12-01-preview"
```

כל קבוצה חייבת להיות מלאה. בדיקת התקינות בוחרת קבוצה פעילה לפני המשך התרגום.

OpenAI ו-Anthropic תומכים באותה מוסכמת סיומות. הקפידו שכל המשתנים בקבוצת פרטי גישה ישתמשו באותה סיומת, כולל ערכים אופציונליים כגון `OPENAI_BASE_URL_1` או `ANTHROPIC_BASE_URL_1`.

## דרישות הפקודות

| פקודה או API | נדרש LLM | נדרש Vision | הערות |
| --- | --- | --- | --- |
| `translate -md` | כן | לא | מתרגם קובצי Markdown בלבד. |
| `translate -nb` | כן | לא | מתרגם מחברות בלבד. |
| `translate -img` | כן | כן | מתרגם תמונות בלבד. |
| `translate` ללא דגלי סוג | כן | כן | מצב ברירת המחדל כולל Markdown, מחברות ותמונות. |
| `evaluate` | כן | לא | משתמש בהערכה באמצעות LLM אלא אם `--fast` נבחר. |
| `migrate-links` | לא | לא | מבצע העברה מקומית של קישורים ללא קריאות לספק. |
| `co-op-review` | לא | לא | מריץ בדיקות דטרמיניסטיות של מבנה התרגום, עדכניות, Markdown, מחברות וקישורים מקומיים. |
| `run_translation(markdown=True)` | כן | לא | תרגום Markdown באמצעות API. |
| `run_translation(images=True)` | כן | כן | תרגום תמונות באמצעות API. |
| `run_review(...)` | לא | לא | סקירה דטרמיניסטית באמצעות API. |

## ספריות פלט

פלט ברירת המחדל של תרגום טקסט:

```text
translations/<language-code>/<source-relative-path>
```

פלט ברירת המחדל של תמונות מתורגמות:

```text
translated_images/<language-code>/<source-relative-path>
```

אפשר לעקוף את הספריות האלה באמצעות ממשק ה-API של Python עם `translations_dir` ו- `image_dir`.
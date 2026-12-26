# AGENTS.md

## סקירת הפרויקט

Co‑op Translator הוא כלי שורת פקודה ב-Python וזרימת עבודה של GitHub Actions, שמתרגמים קובצי Markdown, מחברות Jupyter וטקסט שבתמונות למספר שפות. הוא מארגן את הפלט בתיקיות ייעודיות לכל שפה ושומר על סנכרון התרגומים עם תוכן המקור. הפרויקט בנוי כספרייה המנוהלת באמצעות Poetry, עם נקודות כניסה ל-CLI.

### סקירת הארכיטקטורה

- נקודות כניסה ל-CLI (`translate`, `migrate-links`, `evaluate`) מפעילות CLI מאוחד שמנתב לזרימות העבודה של תרגום, העברת קישורים והערכה.
- טוען התצורה קורא את `.env` ומזהה אוטומטית את ספק ה-LLM (Azure OpenAI או OpenAI) ואם התבקש, גם את ספק תרגום התמונות שהוגדר.
- ליבת התרגום מטפלת ב-Markdown ובמחברות; צינור עיבוד הראייה מחלץ טקסט מתמונות כאשר נעשה שימוש ב- `-img` .
- הפלט מאורגן תחת `translations/<lang>/` לטקסט ותחת `translated_images/` לתמונות, תוך שמירה על המבנה המקורי.

### טכנולוגיות ומסגרות עבודה מרכזיות

- Python 3.11–3.14, ‏Poetry לאריזה
- CLI: `click`
- LLM/ערכות SDK של AI: ‏Azure OpenAI, ‏OpenAI, ‏Semantic Kernel, ‏Microsoft Agent Framework
- ראייה ממוחשבת: ‏Azure AI Vision, ‏Document Intelligence Read או Azure OpenAI
- HTTP ונתונים: `httpx`, `pydantic`
- עיבוד תמונות: `pillow`, `opencv-python`, `matplotlib`
- כלי פיתוח: `pytest`, `black`, `ruff`

## פקודות התקנה

### דרישות מקדימות

- Python 3.11–3.14
- מינוי Azure (אופציונלי, עבור שירותי Azure AI)
- גישה לאינטרנט עבור ממשקי ה-API של LLM/ראייה ממוחשבת (לדוגמה, Azure OpenAI/OpenAI, ‏Azure AI Vision)

### אפשרות א׳: Poetry (מומלץ)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### אפשרות ב׳: pip/venv

```bash
# Create & activate virtual environment
python -m venv .venv
# Windows
.venv\\Scripts\\activate
# Linux/macOS
# source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# (Optional) Editable install for local development
pip install -e .
```

## שימוש למשתמשי קצה

### Docker (תמונת מכולה שפורסמה)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

הערות:
- נקודת הכניסה שמוגדרת כברירת מחדל היא `translate`. אפשר לדרוס אותה באמצעות `--entrypoint migrate-links` לצורך העברת קישורים.
- יש לוודא שהחבילה ב-GHCR גלויה לציבור כדי לאפשר משיכה אנונימית.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### הגדרת הסביבה

יוצרים קובץ `.env` בשורש המאגר ומספקים פרטי התחברות/ונקודות קצה עבור מודל השפה שבחרתם, וכן (אופציונלית) שירות ראייה. להגדרה ספציפית לספק, עיינו ב- `docs/azure-ai-setup.md`.

### משתני סביבה נדרשים

יש להגדיר לפחות ספק LLM אחד. לתרגום תמונות, יש להגדיר ספק ראייה.

- Azure OpenAI (תרגום טקסט):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (חלופה לתרגום טקסט):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (אופציונלי)
  - `OPENAI_CHAT_MODEL_ID` (נדרש בעת שימוש בספק OpenAI)
  - `OPENAI_BASE_URL` (אופציונלי; ברירת המחדל היא `https://api.openai.com/v1`)

- בוחרים ספק לתרגום תמונות בעת שימוש ב- `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (ברירת מחדל) משתמש ב-GPT-6.1 Terra ב-Azure OpenAI הן לזיהוי והן לתרגום. נדרשים בו קלט תמונה, מצב JSON ומאמץ הסקה נמוך. במצב זה, אין לספק פרטי התחברות נפרדים ל-OCR.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` בוחר ב-Document Intelligence Read (`2024-11-30`). רק בחירה מפורשת ב- `azure_computer_vision` משתמש ב-Image Analysis שהוצא משימוש.
  - `AZURE_AI_SERVICE_API_KEY` (מועדף) או במצב מדור קודם `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

דוגמה `.env` קטע:

```bash
# Custom Terra deployment for image translation
AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME="<your-terra-deployment>"

# Azure OpenAI (primary option)
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<your-azure-openai>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# OpenAI (alternative option)
OPENAI_API_KEY="..."
OPENAI_ORG_ID="..."            # optional
OPENAI_CHAT_MODEL_ID="gpt-4o"   # required when using OpenAI
OPENAI_BASE_URL="https://api.openai.com/v1" # optional
```

הערות:

- הכלי מזהה אוטומטית את ספק ה-LLM הזמין; יש להגדיר את Azure OpenAI או את OpenAI.
- OCR נפרד דורש גם את `AZURE_AI_SERVICE_API_KEY` וגם את `AZURE_AI_SERVICE_ENDPOINT`.
- ה-CLI יציג שגיאה ברורה אם חסרים משתנים נדרשים.

## תהליך העבודה לפיתוח

- קוד המקור נמצא תחת `src/co_op_translator`; הבדיקות נמצאות תחת `tests/`.
- ממשקי ה-CLI העיקריים (מותקנים באמצעות נקודות כניסה):

```bash
# Translate content to one or more languages (space‑separated codes)
translate -l "fr es de"

# Restrict by content type
translate -l "ja" -md            # only Markdown
translate -l "ko" -nb            # only notebooks
translate -l "zh" -md -img       # Markdown + images

# Update links in previously translated notebooks/Markdown
migrate-links -l "all" -y
```

מסמכי שימוש נוספים מופיעים ב- `docs/`.

## הוראות לבדיקות

מריצים את הבדיקות משורש המאגר. בדיקות מסוימות עשויות לדרוש פרטי התחברות ל-API; אפשר לדלג עליהן לפי הצורך.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

כיסוי בדיקות אופציונלי (דורש `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## הנחיות לסגנון קוד

- מעצב קוד: Black (מוגדר ב- `pyproject.toml`, אורך שורה 88)
- בודק קוד: Ruff (מוגדר ב- `pyproject.toml`, אורך שורה 120)
- בדיקות טיפוסים: mypy (קובץ תצורה קיים; יש להפעיל אם מותקן)

פקודות:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

יש לארגן את קובצי המקור של Python תחת `src/`, את הבדיקות תחת `tests/`, ולהעדיף ייבוא מפורש בתוך מרחב השמות של החבילה (`co_op_translator.*`).

## בנייה ופריסה

תוצרי הבנייה מתפרסמים ב- `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

יש תמיכה באוטומציה באמצעות GitHub Actions; ראו:

- `docs/github-actions.md`

### תמונת מכולה (GHCR)

- התמונה הרשמית: `ghcr.io/azure/co-op-translator:<tag>`
- תגיות: `latest` (בענף main), תגיות סמנטיות כגון `vX.Y.Z`, וגם תגית `sha` של
- ריבוי ארכיטקטורות: `linux/amd64, linux/arm64` נתמך באמצעות Buildx
- תבנית Dockerfile: בניית גלגלי תלות בשלב הבנייה (עם `build-essential` ו- `python3-dev`) והתקנה מתוך מאגר הגלגלים המקומי בשלב הריצה (`pip install --no-index --find-links=/wheels`)
- זרימת העבודה: `.github/workflows/docker-publish.yml` בונה ודוחפת אל GHCR

## שיקולי אבטחה

- יש לשמור מפתחות API ונקודות קצה ב- `.env` או במאגר הסודות של ה-CI; לעולם אין להעלות סודות למאגר.
- לתרגום תמונות, יש להשתמש בפרטי התחברות של ספק הראייה שנבחר.
- יש לאמת את מכסות הספק/ואת מגבלות קצב הבקשות בעת הרצת אצוות תרגום גדולות.

## הנחיות לבקשות משיכה

### לפני הגשה

1. **יש לבדוק את השינויים:**
   - להריץ את המחברות שהושפעו עד תום
   - לוודא שכל התאים פועלים ללא שגיאות
   - לבדוק שהפלטים מתאימים

2. **עדכוני תיעוד:**
   - יש לעדכן את `README.md` אם מוסיפים מושגים חדשים
   - יש להוסיף הערות במחברות עבור קוד מורכב
   - יש לוודא שתאי Markdown מסבירים את מטרתם

3. **שינויים בקבצים:**
   - יש להימנע מהעלאת קובצי `.env` למאגר (יש להשתמש ב- `.env.example`)
   - אין להעלות למאגר `venv/` או תיקיות `__pycache__/` למאגר
   - יש להשאיר פלטים של מחברות כאשר הם מדגימים מושגים
   - יש להסיר קבצים זמניים ומחברות גיבוי (`*-backup.ipynb`)

4. **סגנון ועיצוב:**
   - יש לפעול לפי הנחיות הסגנון והעיצוב
   - יש להריץ את `poetry run black .` ואת `poetry run ruff check .` כדי לבדוק בעיות סגנון ועיצוב

5. **יש להוסיף/לעדכן בדיקות ועזרה של CLI:**
   - יש להוסיף או לעדכן בדיקות בעת שינוי התנהגות
   - יש לוודא שעזרת ה-CLI תואמת לשינויים


### הודעת קומיט ואסטרטגיית מיזוג

כברירת מחדל, אנו משתמשים ב-Squash and Merge. הודעת הקומיט הסופית לאחר כיווץ צריכה להיות לפי התבנית:

```bash
<type>: <description> (#<PR number>)
```

סוגים מותרים:
- `Docs` — עדכוני תיעוד
- `Build` — מערכת בנייה, תלויות, תצורה/CI
- `Core` — פונקציונליות ותכונות ליבה (לדוגמה, `src/co_op_translator/core`)

דוגמאות:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

הערות:
- כותרות של בקשות משיכה מקבלות לעיתים קרובות קידומת אוטומטית על סמך התוויות; יש לוודא שהקידומת שנוצרה נכונה.

### תבנית כותרת לבקשת משיכה

יש להשתמש בכותרות ברורות ותמציתיות. מומלץ להעדיף את המבנה של הודעת הקומיט הסופית לאחר הכיווץ:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## ניפוי שגיאות ופתרון בעיות

- בעיות נפוצות ופתרונות: `docs/troubleshooting.md`
- שפות נתמכות והערות (כולל גופנים/בעיות ידועות): `docs/supported-languages.md`
- לפתרון בעיות בקישורים במחברות, יש להריץ שוב: `migrate-links -l "all" -y`

## הערות לסוכנים

- מומלץ להשתמש ב-Poetry לסביבות הניתנות לשחזור; אחרת, השתמשו ב- `requirements.txt`.
- בעת הפעלת ממשקי CLI ב-CI, יש לספק סודות נדרשים באמצעות משתני סביבה או `.env` הזרקה.
- לצרכני מונוריפו, המאגר הזה מתפקד כחבילה עצמאית; אין צורך בתיאום בין תתי-חבילות.

- הנחיות לריבוי ארכיטקטורות: יש להשאיר את `linux/arm64` כאשר משתמשי ARM (של Apple Silicon/שרתי ARM) הם קהל יעד; אחרת, `linux/amd64` בלבד מספיק לשם פשטות.
- יש להפנות משתמשים למדריך ההתחלה המהירה של Docker שב- `README.md` כאשר הם מעדיפים שימוש במכולות; יש לכלול גרסאות Bash ו-PowerShell בשל הבדלי ציטוט.
# GitHub Actions

השתמשו ב-GitHub Actions כשברצונכם שמאגר יתרגם אוטומטית תיעוד שהשתנה ויפתח בקשת משיכה עם הפלטים שנוצרו.

התחילו בהגדרה הסטנדרטית `GITHUB_TOKEN` כולל למאגרי ארגון שבהם המדיניות מתירה זאת. ראו [הגדרת GitHub App](#github-app-setup) כאשר הארגון שלכם דורש זהות של App או כשדרושות לכם הפעלות אוטומטיות של תהליכי עבודה בהמשך השרשרת.

**עריכות אנושיות:** תהליכי העבודה האלה מתרגמים מחדש במלואם קובצי מקור שהשתנו ועלולים להחליף ניסוחים שנערכו בתרגומים שלהם. בדקו כל בקשת משיכה לפני המיזוג. שימור עריכות שאושרו ברמת בלוקי Markdown מחייב אינטגרציה מותאמת אישית עם [ספק מצב התרגום של Python API](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## בקשת המשיכה הראשונה שלכם לתרגום README

התחילו עם קובץ `README.md` אחד בשורש ועם שפת יעד אחת. תהליך העבודה הזה מתרגם Markdown בלבד, ולכן Azure AI Vision אינו נדרש.

1. העתיקו את [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([הציגו את התבנית ב-GitHub](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) אל `.github/workflows/translate-readme.yml` המאגר שברצונכם לתרגם, ושמרו אותה בענף ברירת המחדל של אותו מאגר. התבנית משתמשת בפעולת השורש ב- `Azure/co-op-translator@main`, שמתקינה את ה-CLI מאותה הפניה למקור. הצמידו אותה ל-commit שנבדק כדי להבטיח הרצות שניתן לשחזר.
2. פתחו את **Actions > Translate README > Run workflow**, בחרו שפה והשאירו את האפשרות **תצוגה מקדימה בלבד** מסומנת. בדקו את אומדן האסימונים בשלב התצוגה המקדימה. התצוגה המקדימה אינה קוראת לספקי מודלים, כותבת תרגומים או יוצרת בקשת משיכה.
3. הוסיפו את הסודות עבור ספק [טקסט אחד](#prerequisites)והפעילו את האפשרות **אפשר ל-GitHub Actions ליצור ולאשר בקשות משיכה** תחת **Settings > Actions > General**. התבנית מבקשת את ההרשאות `contents: write` וגם `pull-requests: write` עבור המשימה שלה; אין צורך לשנות את הרשאות ברירת המחדל עבור כל תהליכי העבודה. אם מדיניות הארגון חוסמת הרשאות אלה או את ההגדרה הזו, בקשו ממנהל מערכת מידע על [GitHub App](#github-app-setup).
4. הריצו שוב את תהליך העבודה כשהאפשרות **תצוגה מקדימה בלבד** אינה מסומנת. הוא מציג תצוגה מקדימה, מתרגם ומריץ את `co-op-review --readme-only`, ויוצר או מעדכן בקשת משיכה לתרגום רק לאחר שהתרגום והבדיקה מסתיימים בהצלחה. סיכום תהליך העבודה כולל קישור לבקשת המשיכה.
5. בדקו את הניסוח ואת שינויי הקבצים בבקשת המשיכה, ואז מזגו אותה כשאתם מוכנים. תהליך העבודה אינו מבצע מיזוג אוטומטי.

בקשת המשיכה מכילה רק את `translations/<language>/README.md` ואת קובץ המטא-נתונים של השפה שלו. קובץ ה-README המקורי נשאר ללא שינוי, וקישורים למסמכים אחרים ממשיכים להפנות למסמכי המקור. גוף בקשת המשיכה מפרט את הקבצים שהשתנו ואת תוצאות הבדיקה המבנית. אם התרגום או הבדיקה נכשלים, בדקו את סיכום תהליך העבודה ואת יומני השלב שנכשל; לא נוצרת בקשת משיכה. אם אין שינויים, אין צורך בבקשת משיכה חדשה.

**הערה לארגונים ול-CI:** GitHub App הוא אופציונלי, ולא דרישה לבעלות של ארגון. עם `GITHUB_TOKEN`, תהליכי עבודה של בקשות משיכה לפתיחה, לעדכון או לפתיחה מחדש של בקשת משיכה דורשים ממשתמש בעל הרשאת כתיבה לבחור באפשרות **אישור הפעלת תהליכי עבודה**. תהליכי עבודה של Push אינם מופעלים באמצעות האסימון הזה. לקבלת מידע על CI לא מאויש בהמשך השרשרת, ראו [הגדרת GitHub App](#github-app-setup) ואת [כללי ההפעלה של תהליכי העבודה](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## דרישות מוקדמות

לפני יצירת תהליך העבודה, הגדירו את סודות שירות ה-AI הדרושים להרצת התרגום שלכם.

תרגום טקסט דורש ספק אחד של מודל שפה:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, ובנוסף אפשר גם `OPENAI_ORG_ID` ו- `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, ובנוסף אפשר גם `ANTHROPIC_BASE_URL`

תרגום תמונות משתמש כברירת מחדל ב-GPT-6.1 Terra. [בדקו את שלבי המעבר](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) לפני שדרוג תהליכי עבודה שאינם כוללים את `CO_OP_TRANSLATOR_VISION_PROVIDER`. הגדירו את הספק בשלב התרגום, באמצעות `env` כדי להחליף אותו.

- `azure_document_intelligence` uses `AZURE_AI_SERVICE_API_KEY` וגם `AZURE_AI_SERVICE_ENDPOINT` את הסודות לצד ספק הטקסט שלכם.
- `azure_openai` (ברירת המחדל) משתמש בסודות Azure OpenAI שלמעלה. הגדירו את `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` עבור פריסת Terra מותאמת אישית, נפרדת ממודל הצ'אט.
- `azure_computer_vision` הוצא משימוש. Image Analysis 4.0 יפרוש ב-25 בספטמבר 2028.

ראו את [הגדרות](configuration.md) ואת [הגדרת Azure AI](azure-ai-setup.md) לפרטים על הגדרה מקומית.

## הגדרה סטנדרטית

לאחר שתנסו את תהליך העבודה של README, השתמשו בהגדרה הזו כדי לתרגם קובצי Markdown במאגר למספר שפות. היא מריצה בדיקת Markdown לפני פתיחת בקשת משיכה ואינה דורשת Azure AI Vision.

### שלב 1: הוספת סודות למאגר

במאגר היעד שלכם, פתחו את **Settings** > **Secrets and variables** > **Actions**, ולאחר מכן הוסיפו את סודות הספק שבהם תהליך העבודה שלכם ישתמש.

![בחרו בסודות Actions](../../../docs/assets/github-actions/select-setting-action.png)

### שלב 2: הפעלת הרשאות תהליך העבודה

פתחו את **Settings** > **Actions** > **General**.

תחת **הרשאות תהליך העבודה**:

1. הפעילו את האפשרות **אפשר ל-GitHub Actions ליצור ולאשר בקשות משיכה**.
2. שמרו את ההגדרה.

המשימה שלהלן מבקשת במפורש את ההרשאות `contents: write` וגם `pull-requests: write` . השאירו את הרשאות ברירת המחדל של תהליך העבודה במאגר ללא שינוי. אם מדיניות הארגון חוסמת יצירת בקשות משיכה, בקשו ממנהל מערכת מידע על [GitHub App](#github-app-setup).

### שלב 3: הוספת תהליך העבודה

צרו את הקובץ `.github/workflows/co-op-translator.yml`:

```yaml
name: Co-op Translator

on:
  push:
    branches:
      - main

jobs:
  co-op-translator:
    runs-on: ubuntu-latest
    env:
      TARGET_LANGUAGES: "es fr de"

    permissions:
      contents: write
      pull-requests: write

    steps:
      - name: Checkout repository
        uses: actions/checkout@v4
        with:
          fetch-depth: 0

      - name: Set up Python
        uses: actions/setup-python@v7
        with:
          python-version: "3.11"

      - name: Install Co-op Translator
        run: |
          python -m pip install --upgrade pip
          pip install co-op-translator

      - name: Run Co-op Translator
        env:
          PYTHONIOENCODING: utf-8
          AZURE_OPENAI_API_KEY: ${{ secrets.AZURE_OPENAI_API_KEY }}
          AZURE_OPENAI_ENDPOINT: ${{ secrets.AZURE_OPENAI_ENDPOINT }}
          AZURE_OPENAI_MODEL_NAME: ${{ secrets.AZURE_OPENAI_MODEL_NAME }}
          AZURE_OPENAI_CHAT_DEPLOYMENT_NAME: ${{ secrets.AZURE_OPENAI_CHAT_DEPLOYMENT_NAME }}
          AZURE_OPENAI_API_VERSION: ${{ secrets.AZURE_OPENAI_API_VERSION }}
          OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
          OPENAI_ORG_ID: ${{ secrets.OPENAI_ORG_ID }}
          OPENAI_CHAT_MODEL_ID: ${{ secrets.OPENAI_CHAT_MODEL_ID }}
          OPENAI_BASE_URL: ${{ secrets.OPENAI_BASE_URL }}
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
          ANTHROPIC_MODEL: ${{ secrets.ANTHROPIC_MODEL }}
          ANTHROPIC_BASE_URL: ${{ secrets.ANTHROPIC_BASE_URL }}
        run: |
          translate -l "$TARGET_LANGUAGES" -md -y

      - name: Review Markdown translations
        run: |
          python - <<'PY'
          import os
          from co_op_translator.api import run_review

          run_review(
              language_codes=os.environ["TARGET_LANGUAGES"].split(),
              markdown=True,
              notebook=False,
              output_format="github",
          )
          PY

      - name: Create Pull Request with translations
        uses: peter-evans/create-pull-request@v5
        with:
          token: ${{ secrets.GITHUB_TOKEN }}
          commit-message: "Update translations via Co-op Translator"
          title: "Update translations via Co-op Translator"
          body: |
            This PR updates translations for recent changes to the main branch.
            Markdown structure, freshness, and local links were reviewed.
            Review translation wording before merging.

            Generated by Co-op Translator.
          branch: update-translations
          base: main
          labels: translation, automated-pr
          delete-branch: true
          add-paths: |
            translations/
```

שנו `TARGET_LANGUAGES` לשפות הדרושות לפרויקט שלכם. הבדיקה משתמשת ב-Python API כדי לבדוק Markdown בלבד, בהתאם לשלב התרגום. שגיאת תרגום או בדיקה עוצרת את המשימה לפני יצירת בקשת משיכה. תהליך העבודה אינו ממזג את בקשת המשיכה באופן אוטומטי. עבור מאגרים גדולים, הוסיפו מסנן `paths:` תחת `on.push` כך שתהליך העבודה יופעל רק כאשר התיעוד משתנה.

### אופציונלי: מחברות ותמונות

עבור מחברות, הוסיפו `-nb` לפקודת התרגום והגדירו את `notebook=True` בשלב הבדיקה. עבור טקסט בתמונות, העבירו את בורר [הספק ואת הסודות הנדרשים](#prerequisites) בשלב התרגום, הוסיפו את `env`, הוסיפו `-img` לפקודה, והוסיפו את `translated_images/` לשלב בקשת המשיכה של `add-paths`. בדקו חזותית תמונות מתורגמות; הבדיקה הדטרמיניסטית אינה מאשרת את טקסט התמונה או את הדיוק הלשוני.

## הגדרת GitHub App

השתמשו ב-GitHub App מאושר כאשר הארגון שלכם דורש זהות של App, או כאשר בקשת המשיכה שנוצרה צריכה להפעיל CI בהמשך השרשרת ללא שלב `GITHUB_TOKEN` האישור. App אינו עוקף את מדיניות הארגון; מנהלי המערכת עדיין שולטים בהתקנה ובהרשאות שלו.

### שלב 1: יצירה או התקנה של GitHub App

השתמשו ב-App קיים שסופק על ידי הארגון, אם זמין, או צרו App עם גישת קריאה ו/כתיבה אל **Contents** וגם אל **Pull requests**. התקינו אותו במאגר היעד בכפוף לכל אישור ארגוני נדרש.

שמרו את הפרטים:

- מזהה App
- תוכן המפתח הפרטי

שמרו אותם כסודות של המאגר:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### שלב 2: יצירת אסימון App

הוסיפו את השלב הזה מיד לפני שלב בקשת המשיכה הקיים. עבור תבנית README, השתמשו באותו תנאי הצלחה כדי שתצוגות מקדימות ותרגומים שנכשלו לא יבקשו אסימון App:

```yaml
      - name: Authenticate GitHub App
        id: generate_token
        if: ${{ !inputs.preview && steps.translate.outcome == 'success' && steps.review.outcome == 'success' }}
        uses: actions/create-github-app-token@v2
        with:
          app-id: ${{ secrets.GH_APP_ID }}
          private-key: ${{ secrets.GH_APP_PRIVATE_KEY }}
          permission-contents: write
          permission-pull-requests: write
```

לאחר מכן שנו רק את הקלט של שלב בקשת המשיכה הקיים `token` ל- `${{ steps.generate_token.outputs.token }}`. השאירו ללא שינוי את תנאי ההצלחה שלו, את הענף, את גוף בקשת המשיכה ואת `add-paths` . כברירת מחדל, האסימון מוגבל למאגר הנוכחי. כשמתאימים את ההגדרה הסטנדרטית במקום את תבנית README, השמיטו את `if` שלמעלה: תהליך העבודה הזה משתמש בתנאי ההצלחה המוגדר כברירת מחדל, ולכן יצירת האסימון ויצירת בקשת המשיכה מתבצעות רק לאחר שהתרגום והבדיקה מסתיימים בהצלחה.

ראו את [הפעולה create-github-app-token](https://github.com/actions/create-github-app-token/tree/v2) הרשמית לקבלת מידע על התקנה והרשאות אסימון.

## מגבלות הרצה

לרצים שמתארחים ב-GitHub יש משך זמן מרבי למשימה. מאגרים גדולים או שפות יעד רבות עלולים לחרוג מהמגבלה הזו.

לעומסי עבודה גדולים של תרגום:

- תרגמו פחות שפות בכל הרצה.
- השתמשו בדגלי תוכן כגון `-md`, `-nb`, או `-img`.
- השתמשו ברץ בניהול עצמי כאשר גודל המאגר או זמן ההשהיה של המודל הופכים רצים שמתארחים ב-GitHub ללא אמינים.

## בדיקה ב-CI

השתמשו ב- `co-op-review` כאשר בקשת משיכה צריכה לאמת תרגומים שנוצרו בלי לקרוא לספקי LLM או Vision.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` היא פקודת בדיקה דטרמיניסטית בגרסת בטא. הבדיקות וסכמת הפלט שלה עשויות להשתנות, אך היא נועדה להיות בטוחה ל-CI משום שאינה כותבת קבצים ואינה קוראת לספקי מודלים.
# הגדרת Azure AI

השתמשו במדריך הזה כדי להגדיר את Azure OpenAI לתרגום טקסט ותמונות, או להוסיף שירות OCR נפרד.

## מעבר מ-Azure Vision Image Analysis

!!! warning "Azure Vision Image Analysis 4.0 יוצא משימוש ב-25 בספטמבר 2028"
    Microsoft [הוציאה משימוש את Image Analysis 4.0](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis). הבקשות ייכשלו לאחר מועד היציאה משימוש. כדי להמשיך להשתמש בספק הזה באופן זמני, הגדירו במפורש את `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` ושמרו את פרטי הכניסה של Azure AI Service.

החל מגרסה 0.25.0, ספק שלא הוגדר או שהוגדר כמחרוזת ריקה בוחר ב- **GPT-6.1 Terra ב-Azure OpenAI**. הדבר שולח את התמונה המלאה למשאב Azure OpenAI שהגדרתם, גם אם קיימים מפתחות OCR נפרדים. בדקו את דרישות הטיפול בנתונים ואת הפריסה לפני השדרוג. הדבר משפיע על `translate -img`הרצות ללא דגלי סוג תוכן ועל תהליכי עבודה של API שמתרגמים תמונות. הרצות טקסט בלבד אינן מושפעות.

בחרו אחת מהאפשרויות האלה בקובץ `.env` של הפרויקט או בשלב התרגום `env` ב-GitHub Actions.

| ספק | הגדירו `CO_OP_TRANSLATOR_VISION_PROVIDER` ל | מה לבדוק |
| --- | --- | --- |
| [GPT-6.1 Terra ב-Azure OpenAI](#translate-images-with-azure-openai) | `azure_openai` (ברירת מחדל) | הגדירו את פריסת Terra. אין צורך במפתח OCR נפרד או בנקודת קצה נפרדת. |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | השאירו את מודל הטקסט שלכם. ודאו שהמשאב שמאחורי `AZURE_AI_SERVICE_ENDPOINT` תומך ב-Read ושהמפתח שייך למשאב הזה. |


מדריך ההעברה של [Microsoft ל-OCR](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) מציין את Document Intelligence כחלופה. בדקו את הספק החדש עם תמונה חדשה לפני החלפת תהליך עבודה שלם. אפשר להשתמש שוב בתרגומים קיימים מהמטמון.

## דרישות מקדימות

- מינוי Azure.
- הרשאה ליצור משאבי Azure AI ופריסות מודלים או להשתמש בהם.
- גישה למשאבי Azure הדרושים לספק שבחרתם.

## יצירת פרויקט Azure AI

1. פתחו את [Azure AI Foundry](https://ai.azure.com).
2. צרו פרויקט או בחרו פרויקט קיים.
3. צרו רכזת AI עבור הפרויקט או בחרו רכזת קיימת.
4. לאחר היצירה, פתחו את סקירת הפרויקט.

## פריסת מודל Azure OpenAI

1. בפרויקט, פתחו את **מודלים + נקודות קצה**.
2. בחרו **פריסת מודל**.
3. בחרו ב- `gpt-6.1-terra` לתהליך העבודה של התמונות כברירת מחדל, או במודל המועדף עליכם לטקסט.
4. פרסו את המודל.
5. רשמו את נקודת הקצה, שם הפריסה, שם המודל, מפתח ה-API וגרסת ה-API.

!!! הערה
    גרסת ה-API של Azure OpenAI נפרדת מגרסת המודל שמוצגת ב-Azure AI Foundry. בחרו גרסת API נתמכת עבור הפריסה שלכם.

## תרגום תמונות באמצעות Azure OpenAI

כאשר `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`, תמונות משתמשות בפריסת הצ'אט שלכם. עם מודל טקסט אחר, התמונות משתמשות כברירת מחדל בפריסה בשם `gpt-6.1-terra` באותו משאב Azure. הגדירו את `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` כדי לשנות את אחד השמות. עבור קבוצות פרטי כניסה ממוספרות, השתמשו בסיומת המתאימה, כגון `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`. הגדרה זו לעולם אינה משנה את תרגום הטקסט. Co-op Translator אינו מקים פריסות ואינו מחליף ספקים באופן אוטומטי.

השתמשו בפריסה שתומכת בקלט תמונה, בתגובות מסוג JSON object וברמת מאמץ נמוכה בהסקה, בנקודת הקצה Azure OpenAI v1 Chat Completions. הדוגמה הבאה משתמשת ב-GPT-6.1 Terra. החליפו את שם הפריסה בשם שבחרתם ב-Foundry.

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

הריצו את `translate -l ko -img --root-dir ./sample-images --concurrency 1` על תיקייה קטנה עם תמונות חדשות. תרגומים קיימים נשמרים במטמון לפי המקור, ולכן החלפת ספק בלבד לא מרעננת אותם.

- מצב זה שולח את הפריים הראשון המלא לפריסת Azure OpenAI שהגדרתם. אפשר לדלג על הגדרת OCR נפרדת ולהשמיט את `AZURE_AI_SERVICE_*`. השאירו את גרסת ה-API עבור תצורת Azure OpenAI הרגילה ובדיקת התקינות.
- לאחר בדיקות האתחול, כולל בדיקה עם תמונה קטנה, בקשה אחת לכל תמונה ושפת יעד מחזירה את הטקסט המקורי, את התרגום ואת המלבנים. מעבר לקבוצת פרטי כניסה ממוספרת עשוי להוסיף בקשות. כל פריסה חייבת לתמוך באותן יכולות.
- המעבד משאיר במקומו טקסט שלא השתנה. מלבנים חסרים, לא תקינים או מכווצים, וכן תגובות חלקיות, גורמים לכשל בתמונה לפני השמירה. רשימה ריקה מפורשת משאירה את המקור.
- בדקו את התוצאות לפני הפרסום. תוויות קטנות, טקסט מסובב, משפטים שנשברים בין שורות וסמלים סמוכים עלולים להיות ממוקמים בצורה שגויה, גם כשהמילים נכונות.

## הגדרת OCR נפרד לתמונות

תרגום תמונות מחלץ טקסט ומצולעים בפיקסלים, מתרגם את הטקסט ואז מציג את השורות המתורגמות מחדש בתמונת המקור. הוא אינו יוצר מחדש את התמונה כולה.

לשימוש אופציונלי ב-OCR נפרד, השתמשו ב- **Document Intelligence Read** עם גרסת API `2024-11-30`. השתמשו במשאב Document Intelligence או במשאב Foundry מסוג/Azure AI Services שתומך ב-API הזה. בחרו בו באמצעות `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`. פרטי הכניסה ל-OCR משתמשים באותם משתני `AZURE_AI_SERVICE_*` סביבה שלהלן, כולל קבוצות חלופיות ממוספרות.

תמונות מקור מסוג PNG, JPEG ו-WebP מנורמלות ל-PNG עבור OCR, בלי לשנות את רשת הפיקסלים של המעבד. בדומה למעבד הקיים, מתורגם רק הפריים הראשון של תמונה מונפשת.

בחירה ב-Document Intelligence בודקת ישירות את הקישוריות ל-Read.

בפרויקט Azure AI שלכם, מצאו את מפתח Azure AI Services ואת נקודת הקצה.

![איתור פרטי Azure AI Service](../../../docs/assets/find-azure-ai-info.png)

רשמו:

- נקודת קצה של Azure AI Service
- מפתח API של Azure AI Service

## משתני סביבה

הוסיפו את פרטי הכניסה לקובץ `.env` שלכם או לסודות CI.

```bash
# Separate OCR with Document Intelligence Read
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"

# Example text provider for translating extracted lines
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

אפשר להמשיך להגדיר את מודל הטקסט: Terra הוא דוגמה ולא דרישה קשיחה. כדי להשתמש ב-Luna, הגדירו את משתני המודל והפריסה לפריסת Luna שזמינה לכם. הפריסה שנבחרה חייבת לתמוך בפלט תרגום מובנה ולשמר פלט אחד לכל שורת OCR.

אפשר גם להשאיר את `azure_openai` נבחר ולהגדיר את אותם פרטי כניסה של `AZURE_AI_SERVICE_*` כחלופה. אם Azure OpenAI מחזיר תגובת תמונה לא תקינה או קטועה, Co-op Translator מנסה שוב רק את התמונה והשפה האלה באמצעות Document Intelligence Read, ומתרגם את השורות שחולצו באצוות קטנות. ללא פרטי כניסה ל-OCR, תדווח שגיאת התגובה המקורית.

תחילה הריצו תרגום של תמונה בלבד:

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

תמונות שנכשלו מדווחות ככשלים, עם קוד יציאה שאינו אפס המציין כשל חלקי. הן אינן מוחלפות בעותקים של המקור שנראים כאילו הצליחו, והן ייעשה ניסיון נוסף לתרגמן בהרצה הבאה. תמונות שהתרגום שלהן הצליח אך לא זוהה בהן טקסט עדיין יכולות לשמר את המקור. מטא-נתונים של תמונות שנוצרו לפני תיעוד מפורש של מצב ההצלחה יעובדו מחדש פעם אחת, מכיוון שמטא-נתונים ישנים עשויים לתאר נפילה חזרה לתמונת המקור שנכשלה.

Co-op Translator תומך גם בקבוצות פרטי כניסה חלופיות אופציונליות. שכפלו קבוצת ספק מלאה והוסיפו לה סיומות כגון `_1` או `_2`; כל המשתנים בקבוצה חלופית חייבים להשתמש באותה סיומת.

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## השלבים הבאים

- חזרו אל [התצורה](configuration.md) כדי להגדיר משתני סביבה מקומיים או של CI.
- היעזרו ב- [מדריך ה-CLI](cli.md) לפקודות תרגום.
- השתמשו ב- [GitHub Actions](github-actions.md) כדי להפוך בקשות משיכה של תרגומים לאוטומטיות.
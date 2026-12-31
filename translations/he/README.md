# Co-op Translator

שמרו על תיעוד GitHub רב־לשוני מעודכן ככל שקובצי המקור שלכם מתפתחים.

Co-op Translator מזהה שינויים בתוכן המקור, מעדכן תרגומים מיושנים ומשמר את הקישורים והמבנה של Markdown, מחברות Jupyter ותמונות.

**שימוש בסוכן AI?** התקינו את [היכולת של Co-op Translator](./docs/agents.md) כדי לתרגם תיעוד במאגר, לסנכרן קבצים שהשתנו ולסקור את התוצאות. השתמשו בה כאשר יש צורך בזרימת עבודה חוזרת עבור כמה שפות, מסמכים מקושרים או עדכונים תכופים.

תרגום Markdown ומחברות באמצעות **Azure OpenAI, OpenAI או Anthropic**. ברירת המחדל לתרגום תמונות היא **GPT-6.1 Terra ב-Azure OpenAI**. הוא קורא ומתרגם טקסט בבקשה אחת, ואז המרנדר הקיים מציב אותו על התמונה המקורית. [הגדירו את Terra או בחרו ב-Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

כאשר מוגדרים פרטי הכניסה של Document Intelligence, תגובה לא תקינה של Azure OpenAI לתמונה נשלחת לניסיון חוזר עבור אותה תמונה ושפה, תוך שימוש ב-OCR נפרד ובתרגום טקסט.

> [!WARNING]
> **שדרוג מגרסה 0.24.x** — אם לא נבחר ספק תמונות, הרצות של תמונות שולחות כעת את התמונה המלאה אל Azure OpenAI. הגדירו את פריסת Terra לפני השדרוג, או הגדירו את `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` כדי להשתמש ב-OCR נפרד. כדי לשמור זמנית על הספק הקודם, הגדירו במפורש את `azure_computer_vision` Microsoft תפסיק את התמיכה ב- [Image Analysis 4.0 ב-25 בספטמבר 2028](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). הרצות טקסט בלבד אינן מושפעות.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![חבילת Python](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![מכולה: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![רישיון: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![הורדות חודשיות](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[תחילת העבודה](#get-started)** · **[צפו במאגרים אמיתיים](#see-co-op-translator-in-real-repositories)** · **[קראו את התיעוד](https://azure.github.io/co-op-translator/)**

## צפו בתוצאה ואז נסו בעצמכם

ראו את Co-op Translator בפעולה ב- **AI Agents for Beginners**: אותו מקטע README באנגלית ובקוריאנית.

| אנגלית | קוריאנית |
| --- | --- |
| [![README באנגלית: תחילת העבודה](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![README בקוריאנית: תחילת העבודה](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[מקור באנגלית](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [תרגום לקוריאנית](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[נסו את דוגמת התרגום הקטנה](./docs/first-translation.md)**: הציגו תצוגה מקדימה של שני קובצי Markdown ללא פרטי כניסה, תרגמו אותם, ערכו את המקור ובדקו את הבדלי התרגום ואת תוצאות הסקירה.

ה-CLI מעדכן קבצים שהשתנו ומדלג על תרגומים שלא השתנו.

**עריכה ידנית של תרגומים?** כאשר המקור משתנה, ברירות המחדל של זרימות העבודה ב-CLI וב-Actions מתרגמות מחדש את כל הקובץ המושפע ועלולות לדרוס את הניסוח שלכם. סקרו כל עדכון לפני המיזוג. כדי לשמר עריכות אנושיות שאושרו ברמת בלוק Markdown, נדרש ספק מצב תרגום אופציונלי של [ממשק ה-Python API](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

אינטגרציות Python יכולות לבחור פריסת Azure נפרדת עבור [שחזור Markdown](./docs/api.md#configure-markdown-recovery-models).

## למה Co-op Translator?

התרגום אינו מסתיים כשהמודל מחזיר טקסט. תיעוד במאגר בהיקף גדול צריך להישאר שלם, נגיש לניווט ומסונכרן לאחר כל שינוי במקור.

| הבעיה | איך Co-op Translator עוזר |
| --- | --- |
| תוכן המקור משתנה ללא הרף | גיבובים של קובצי המקור ומטא־נתונים המוגדרים לפי שפה מזהים קבצים מיושנים ומדלגים על תרגומים שלא השתנו. |
| מסמכים ארוכים אינם מתאימים לתגובה אמינה אחת של מודל | Markdown מחולק למקטעים בגודל נוח, עם ניסיון חוזר וחלוקה מחדש למקטעים עבור חלקים שנכשלו. |
| מודלים עלולים לשנות את המבנה או את יעדי הקישורים של Markdown | בדיקות מבנה והגנה מבוססת מנתח משמרות כתובות URL, קוד ומבנה של Markdown. |
| הקישורים צריכים להתאים לעץ המאגר המתורגם | קישורים יחסיים ל-Markdown, למחברות, לתמונות ולקובצי README נכתבים מחדש עבור `translations/<lang>/...`. |
| מאגר מכיל יותר מטקסט רגיל | זרימת עבודה אחת יכולה לטפל ב-Markdown, במחברות Jupyter, בטקסט שבתמונות ובסקירה ברמת המאגר. |

## ראו את Co-op Translator במאגרים אמיתיים

נעשה שימוש ב-Co-op Translator במאגרי למידה בקוד פתוח של Microsoft, המשלבים שיעורים, דוגמאות קוד, קישורים, מחברות ונכסים תומכים.

| מאגר | תרגומים |
| --- | --- |
| [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | [עיון בתרגומים](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | [עיון בתרגומים](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) | [עיון בתרגומים](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>גלו מאגרי למידה רב־לשוניים נוספים של Microsoft</summary>

- [LangChain4j for Beginners](https://github.com/microsoft/LangChain4j-for-Beginners)
- [AZD for Beginners](https://github.com/microsoft/AZD-for-beginners)
- [Edge AI for Beginners](https://github.com/microsoft/edgeai-for-beginners)
- [Building AI Agents from Zero to Production](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [MCP Server and PostgreSQL Sample - Retail Sales Analysis](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [Generative AI for Beginners using .NET](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [Generative AI for Beginners using Java](https://github.com/microsoft/generative-ai-for-beginners-java)
- [ML for Beginners](https://aka.ms/ml-beginners)
- [Data Science for Beginners](https://aka.ms/datascience-beginners)
- [AI for Beginners](https://aka.ms/ai-beginners)
- [Cybersecurity for Beginners](https://github.com/microsoft/Security-101)
- [Web Dev for Beginners](https://aka.ms/webdev-beginners)
- [IoT for Beginners](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## תחילת העבודה

התקינו את Co-op Translator והציגו תצוגה מקדימה של העבודה בלי להגדיר פרטי כניסה של ספק:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

הגדירו [פרטי כניסה של Azure OpenAI,‏ OpenAI או Anthropic](./docs/configuration.md), ואז הריצו את התרגום ואת הסקירה הדטרמיניסטית:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

בהרצה הראשונה, התחילו ב- [בחירת זרימת העבודה](./docs/workflows.md). הוא משווה בין תרגום מקומי, אוטומציה באמצעות Python, GitHub Actions, מכולות ושילוב עם סוכנים או עורכים.

לאתרי תיעוד עם תיקיית תרגום מותאמת אישית, השתמשו ב-
`translate -r docs --translations-dir i18n -l "ko" -md` כדי לכתוב אל
`docs/i18n/ko/`. ראו את [מדריך העזר של CLI](./docs/cli.md#common-examples) לכללי הנתיבים.

לעיבוד קבוצות טקסט גדולות יותר, השתמשו ב- `translate -l "ko ja" -md --concurrency 4` כדי לעבד עד ארבעה תרגומים של קבצים/ושפות בו־זמנית. ברירת המחדל היא אחד. ראו [מקביליות של טקסט](./docs/cli.md#text-concurrency) למידע על ההיקף והשימוש.

רוצים קודם בקשת משיכה עם תרגום? פעלו לפי [בקשת המשיכה הראשונה שלכם לתרגום README](./docs/github-actions.md#your-first-readme-translation-pr): בחרו שפה אחת, הציגו תצוגה מקדימה של העבודה, ואז צרו וסקו תרגום README לפני המיזוג. אין צורך להגדיר שירות תמונות.

## איך זה עובד

1. **תכנון:** סרקו את המאגר, תקננו את קודי השפות וזהו תוכן מקור חדש או מיושן.
2. **תרגום:** עבדו עם Markdown, תאים במחברות וטקסט בתמונות באמצעות ספקים מוגדרים. סוכני מארח MCP יכולים לתרגם מקטעים של Markdown ומחברות.
3. **שימור המבנה:** הגנו על הקוד ועל יעדי כתובות ה-URL, ואז כתבו מחדש נתיבים יחסיים עבור עץ המאגר המתורגם.
4. **מעקב וסקירה:** שמרו מטא־נתונים המוגדרים לפי שפה כדי שהרצות עתידיות יוכלו לדלג על קבצים שלא השתנו ולדווח על תרגומים חסרים, מיושנים או כאלה שמבנם אינו שלם.

התוכן המתורגם נשאר במאגר, שם אפשר לסקור אותו, לנהל גרסאות ולעדכן אותו יחד עם המקור.

קובצי המקור ותאי המחברות משתמשים כעת ב-SHA-256. לאחר השדרוג, מטא־נתונים ישנים של MD5 מסמנים תרגומים כמיושנים פעם אחת. הציגו תצוגה מקדימה של הקבצים המושפעים באמצעות `translate -l "ko" -md --dry-run` לפני הפעלת אצוות תרגום בתשלום.

מטא־נתונים המוגדרים לפי שפה עוקבים אחר עדכניות התרגומים; קראו עוד על [ניהול תרגומים כפריטי תוכנה מנוהלי גרסאות](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## בחרו את הממשק שלכם

| ממשק | מתאים במיוחד ל- | מדריך |
| --- | --- | --- |
| CLI | עבודה מקומית במאגר וסקריפטים | [מדריך עזר של CLI](./docs/cli.md) |
| Python API | יישומים ואוטומציה מותאמת אישית | [Python API](./docs/api.md) |
| שרת MCP | זרימות עבודה של סוכנים ועורכים, כולל תרגום בידי סוכנים מארחים של מקטעי Markdown ומחברות | [שרת MCP](./docs/mcp.md) |
| GitHub Actions | תרגום מאגר ב-CI | [GitHub Actions](./docs/github-actions.md) |
| מכולה | הרצות CLI מבודדות או חוזרות | [הרצה מהירה](#container) |

### מכולה

הרצה מהירה במכולה עם Bash או Zsh:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

הרצה מהירה במכולה עם PowerShell:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## הוצג על ידי Microsoft

- **הסדרה The Future of AI של Microsoft:** [פותחים את הדלת לשיתוף פעולה גלובלי עם Co-op Translator: אוטומציה של תרגומי Markdown ותמונות באמצעות Azure AI Foundry](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **פתחו ב-Microsoft:** [הנגשת תוכן רב־לשוני באמצעות Co-op Translator: מקרה בוחן על Phi-3 Cookbook](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [שליטה רב־לשונית: צללו אל Co-op Translator עם Azure](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![פתחו ב-Microsoft: Co-op Translator ו-Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## מקרי בוחן וצלילות לעומק ההנדסה

### מקרי בוחן

- [אוטומציה של תרגומי Markdown ותמונות באמצעות Co-op Translator: מקרה בוחן של Phi-3 Cookbook](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [תרגום תוכניות הלימודים של AI ו-ML for Beginners בפחות מיום](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### צלילות לעומק ההנדסה

- [חשיבה מחדש על תרגום תיעוד: התייחסות לתרגומים כנכסי תוכנה מנוהלי גרסאות](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [תיקון Markdown פגום בתרגום AI: חיזוק צינור עיבוד לייצור](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## תיעוד

- [אתר התיעוד](https://azure.github.io/co-op-translator/)
- [בחירת זרימת העבודה](./docs/workflows.md)
- [תצורה](./docs/configuration.md)
- [הגדרת Azure AI](./docs/azure-ai-setup.md)
- [מדריך עזר של CLI](./docs/cli.md)
- [Python API](./docs/api.md)
- [שרת MCP](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [תבנית שפות README](./docs/readme-languages-template.md)
- [שפות נתמכות](./docs/supported-languages.md)
- [פתרון בעיות](./docs/troubleshooting.md)

### מדריך ייעודי ל-Microsoft

> [!NOTE]
> למתחזקים של מאגרי “For Beginners” של Microsoft בלבד.

- [עדכון רשימת “other courses”](./docs/microsoft-beginners.md)

## שפות נתמכות ושיבוט המאגר

Co-op Translator תומך ביותר מ-50 קודי שפה ואזור. הרחיבו את המקטע הזה כדי לעיין בקובצי README מתורגמים ולראות כיצד לשכפל את המאגר ללא נכסי תרגום.

<details>
<summary>הצגת השפות הנתמכות והוראות sparse-checkout</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[ערבית](../ar/README.md) | [בנגלית](../bn/README.md) | [בולגרית](../bg/README.md) | [בורמזית (מיאנמר)](../my/README.md) | [סינית (מפושטת)](../zh-CN/README.md) | [סינית (מסורתית, הונג קונג)](../zh-HK/README.md) | [סינית (מסורתית, מקאו)](../zh-MO/README.md) | [סינית (מסורתית, טאיוואן)](../zh-TW/README.md) | [קרואטית](../hr/README.md) | [צ׳כית](../cs/README.md) | [דנית](../da/README.md) | [הולנדית](../nl/README.md) | [אסטונית](../et/README.md) | [פינית](../fi/README.md) | [צרפתית](../fr/README.md) | [גרמנית](../de/README.md) | [יוונית](../el/README.md) | [עברית](./README.md) | [הינדית](../hi/README.md) | [הונגרית](../hu/README.md) | [אינדונזית](../id/README.md) | [איטלקית](../it/README.md) | [יפנית](../ja/README.md) | [קנאדה](../kn/README.md) | [חמרית](../km/README.md) | [קוריאנית](../ko/README.md) | [ליטאית](../lt/README.md) | [מלאית](../ms/README.md) | [מלאיאלאם](../ml/README.md) | [מראטהית](../mr/README.md) | [נפאלית](../ne/README.md) | [פידג׳ין ניגרית](../pcm/README.md) | [נורווגית](../no/README.md) | [פרסית (פארסי)](../fa/README.md) | [פולנית](../pl/README.md) | [פורטוגזית (ברזיל)](../pt-BR/README.md) | [פורטוגזית (פורטוגל)](../pt-PT/README.md) | [פנג׳אבית (גורמוקית)](../pa/README.md) | [רומנית](../ro/README.md) | [רוסית](../ru/README.md) | [סרבית (קירילית)](../sr/README.md) | [סלובקית](../sk/README.md) | [סלובנית](../sl/README.md) | [ספרדית](../es/README.md) | [סווהילית](../sw/README.md) | [שוודית](../sv/README.md) | [טגלוג (פיליפינית)](../tl/README.md) | [טמילית](../ta/README.md) | [טלוגו](../te/README.md) | [תאית](../th/README.md) | [טורקית](../tr/README.md) | [אוקראינית](../uk/README.md) | [אורדו](../ur/README.md) | [וייטנאמית](../vi/README.md)

> **מעדיפים לשכפל באופן מקומי??**
>
> מאגר זה כולל תרגומים ליותר מ־50 שפות, דבר שמגדיל משמעותית את גודל ההורדה. כדי לשכפל ללא התרגומים, השתמשו ב־sparse checkout:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> כך תקבלו את כל הדרוש להשלמת הקורס, בהורדה מהירה הרבה יותר.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## תרומה לפרויקט

מכירים שפה וזיהיתם בעיה בתרגום? [תרמו לראשונה בלי לכתוב קוד](./CONTRIBUTING.md#your-first-contribution-no-coding-required) באמצעות שיתוף דוגמה או סקירת תיקון מוצע.

עיינו בקובץ [CONTRIBUTING.md](./CONTRIBUTING.md) לקבלת הוראות להגדרת סביבת הפיתוח, מוסכמות כתיבת קוד והנחיות לבקשות משיכה.

[![התורמים לפרויקט co-op-translator](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## קוד ההתנהגות

פרויקט זה אימץ את [קוד ההתנהגות של Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/).
למידע נוסף, עיינו ב־ [שאלות הנפוצות על קוד ההתנהגות](https://opensource.microsoft.com/codeofconduct/faq/) או פנו אל [opencode@microsoft.com](mailto:opencode@microsoft.com) אם יש לכם שאלות או הערות נוספות.

## בינה מלאכותית אחראית

Microsoft מחויבת לסייע ללקוחותינו להשתמש במוצרי הבינה המלאכותית שלנו באחריות, לשתף את הלקחים שלנו ולבנות שותפויות המבוססות על אמון באמצעות כלים כגון הערות שקיפות והערכות השפעה. רבים מהמשאבים האלה זמינים ב־ [https://aka.ms/RAI](https://aka.ms/RAI).
הגישה של Microsoft לבינה מלאכותית אחראית מבוססת על עקרונות הבינה המלאכותית שלנו: הוגנות, אמינות ובטיחות, פרטיות ואבטחה, הכלה, שקיפות ואחריותיות.

מודלים גדולים של שפה טבעית, תמונות ודיבור — כמו אלה המשמשים בדוגמה זו — עלולים להתנהג בדרכים לא הוגנות, לא אמינות או פוגעניות, ובכך לגרום נזק. לקבלת מידע על הסיכונים והמגבלות, עיינו ב־ [הערת השקיפות של שירות Azure OpenAI](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) כדי ללמוד על הסיכונים והמגבלות.

הדרך המומלצת לצמצם את הסיכונים האלה היא לכלול בארכיטקטורה שלכם מערכת בטיחות שיכולה לזהות התנהגות מזיקה ולמנוע אותה. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) מספק שכבת הגנה עצמאית, שביכולתה לזהות תוכן מזיק שנוצר בידי משתמשים ובידי בינה מלאכותית ביישומים ובשירותים. Azure AI Content Safety כולל ממשקי API לטקסט ולתמונות, המאפשרים לזהות תוכן מזיק. בנוסף, יש לנו סביבת Content Safety Studio אינטראקטיבית, שבה ניתן לצפות, לחקור ולהתנסות בקוד לדוגמה לזיהוי תוכן מזיק במגוון סוגי מדיה. המסמכים הבאים בנושא [תחילת העבודה המהירה](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) מדריכים אתכם בשליחת בקשות לשירות.

היבט נוסף שיש להביא בחשבון הוא ביצועי היישום הכוללים. ביישומים רב־מודאליים ורב־מודליים, ביצועים פירושם שהמערכת פועלת כפי שאתם והמשתמשים שלכם מצפים, ובכלל זה אינה יוצרת פלטים מזיקים. חשוב להעריך את הביצועים של היישום הכולל שלכם באמצעות מדדים של [איכות יצירה, סיכונים ובטיחות](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

ניתן להעריך את יישום הבינה המלאכותית שלכם בסביבת הפיתוח באמצעות [ערכת ה־SDK של prompt flow](https://microsoft.github.io/promptflow/index.html). בעזרת מערך נתונים לבדיקה או יעד, ניתן למדוד באופן כמותי את התוצרים של יישום הבינה המלאכותית הגנרטיבית שלכם באמצעות מעריכים מובנים או מעריכים מותאמים אישית לבחירתכם. כדי להתחיל להעריך את המערכת באמצעות prompt flow SDK, פעלו לפי [מדריך תחילת העבודה המהירה](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). לאחר הרצת הערכה, תוכלו [להציג את התוצאות באופן חזותי ב־Azure AI Studio](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## סימנים מסחריים

ייתכן שהפרויקט כולל סימנים מסחריים או סמלי לוגו של פרויקטים, מוצרים או שירותים. השימוש המורשה בסימנים המסחריים או בסמלי הלוגו של Microsoft
כפוף להנחיות
[של Microsoft בנוגע לסימנים מסחריים ולמותג](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
השימוש בסימנים מסחריים או בסמלי לוגו של Microsoft בגרסאות שעברו שינוי של פרויקט זה לא יגרום לבלבול או לרושם שגוי כאילו Microsoft נותנת חסות לפרויקט.
כל שימוש בסימנים מסחריים או בסמלי לוגו של צדדים שלישיים כפוף למדיניות של אותם צדדים שלישיים.

## קבלת עזרה

לבעיות בפרויקט, פתחו [בעיה ב־GitHub](https://github.com/Azure/co-op-translator/issues). לשאלות בנושא פיתוח יישומי בינה מלאכותית, היעזרו בערוצי הקהילה של Microsoft Foundry:

[![Discord של Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![פורום המפתחים של Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)
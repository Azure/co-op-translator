# תבנית שפות README

Co-op Translator יכול לתחזק טבלת שפות README עבור מאגרים שמפרסמים תוכן מתורגם.

השתמשו בסמנים שלהלן אם ברצונכם ש-Co-op Translator יחליף את כל המקטע בכל הפעלת תרגום. הסירו את הסמנים אם אתם מעדיפים לתחזק ידנית תת-קבוצה מותאמת אישית.

הייחוס וקישור תחילת העבודה שמופיעים מעל הסמנים הם אופציונליים. הם עוזרים לקוראים להבין כיצד מתוחזקים התרגומים וכיצד לתרגם מאגרים משלהם. השאירו אותם מחוץ לסמנים כדי שעדכוני טבלת השפות ישמרו עליהם. כשמעדכנים מאגר אחר, פעלו לפי הנחיות התרומה שלו ואפשרו למתחזקים שלו להחליט אם לכלול את הטקסט הזה.

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](./README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

> **Prefer to Clone Locally?**
>
> This repository includes many language translations, which can significantly increase download size. To clone without translations, use sparse checkout:
>
> ```bash
> git clone --filter=blob:none --sparse https://github.com/org/repo.git
> cd repo
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```

<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->
````

התאימו אישית במהלך התרגום את כתובת ה-URL של מאגר ה-sparse-checkout:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

אם הסמנים קיימים, Co-op Translator יכול לעדכן את הטבלה שנוצרה כשמוסיפים שפות או משנים אותן.

בקובץ README קיים, אפשר להוסיף מעל סמני טבלת השפות שלו את הייחוס האופציונלי ואת קישור תחילת העבודה, בלי להחליף את קישורי השפות או תוכן אחר. הפנו את הקישורים לשפות הנתמכות אל ה [מדריך השפה העדכני](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).
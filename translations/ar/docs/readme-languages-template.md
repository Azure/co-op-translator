# قالب لغات README

يمكن لـ Co-op Translator الحفاظ على جدول اللغات في README للمستودعات التي تنشر محتوى مترجمًا.

استخدم العلامات أدناه إذا أردت من Co-op Translator استبدال القسم بأكمله في كل مرة تُجرى فيها ترجمة. أزل العلامات إذا كنت تفضّل إدارة مجموعة فرعية مخصّصة يدويًا.

سطر الإسناد ورابط البدء أعلاه العلامات اختياريان. فهما يساعدان القراء على معرفة كيفية صيانة الترجمات وكيفية ترجمة مستودعاتهم. أبقهما خارج العلامات حتى تحافظ تحديثات جدول اللغات عليهما. عند تحديث مستودع آخر، اتبع إرشادات المساهمة الخاصة به ودع القائمين على صيانته يقررون ما إذا كانوا سيضمّنون هذا النص.

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](./README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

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

خصّص عنوان URL لمستودع sparse-checkout أثناء الترجمة:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

إذا كانت العلامات موجودة، يمكن لـ Co-op Translator تحديث الجدول المُنشأ عند إضافة اللغات أو تغييرها.

في README موجود، يمكنك إضافة سطر الإسناد الاختياري ورابط البدء أعلاه علامات جدول اللغات، من دون استبدال روابط اللغات أو أي محتوى آخر. وجّه روابط اللغات المدعومة إلى [دليل اللغة الحالي](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).
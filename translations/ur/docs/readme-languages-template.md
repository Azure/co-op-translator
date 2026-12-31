# README زبانوں کا سانچہ

Co-op Translator ان ذخیروں کے لیے README زبانوں کی ایک جدول برقرار رکھ سکتا ہے جو ترجمہ شدہ مواد شائع کرتے ہیں۔

اگر آپ چاہتے ہیں کہ Co-op Translator ترجمے کے ہر عمل کے دوران پورا سیکشن بدل دے، تو نیچے دیے گئے نشانات استعمال کریں۔ اگر آپ دستی طور پر حسبِ ضرورت ذیلی مجموعہ برقرار رکھنا چاہتے ہیں، تو نشانات ہٹا دیں۔

نشانات کے اوپر موجود حوالہ اور شروعاتی رہنما کا لنک اختیاری ہیں۔ یہ قارئین کو یہ جاننے میں مدد دیتے ہیں کہ ترجمے کیسے برقرار رکھے جاتے ہیں اور وہ اپنے ذخیروں کا ترجمہ کیسے کر سکتے ہیں۔ انہیں نشانات کے باہر رکھیں تاکہ زبانوں کی جدول کی تازہ کاری کے دوران یہ محفوظ رہیں۔ کسی دوسرے ذخیرے کو اپ ڈیٹ کرتے وقت، اس کے تعاون سے متعلق رہنما اصولوں پر عمل کریں اور اس کے منتظمین کو فیصلہ کرنے دیں کہ آیا یہ متن شامل کرنا ہے۔

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](./README.md) | [Vietnamese](../vi/README.md)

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

ترجمے کے دوران sparse-checkout ریپوزٹری کے URL کو حسبِ ضرورت بنائیں:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

اگر نشانات موجود ہوں، تو زبانیں شامل یا تبدیل ہونے پر Co-op Translator تیار کردہ جدول کو اپ ڈیٹ کر سکتا ہے۔

موجودہ README میں، آپ زبانوں کی جدول کے نشانات کے اوپر اختیاری حوالہ اور شروعاتی رہنما کا لنک شامل کر سکتے ہیں، اور اس کے زبانوں کے لنکس یا دیگر مواد کو تبدیل کرنے کی ضرورت نہیں۔ معاون زبانوں کے لنکس اس طرف رکھیں [موجودہ زبان کے رہنما](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).
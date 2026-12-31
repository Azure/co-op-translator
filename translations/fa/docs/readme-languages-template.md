# قالب زبان‌های README

Co-op Translator می‌تواند جدول زبان‌های README را برای مخزن‌هایی که محتوای ترجمه‌شده منتشر می‌کنند، نگهداری کند.

اگر می‌خواهید Co-op Translator در هر نوبت ترجمه کل بخش را جایگزین کند، از نشانگرهای زیر استفاده کنید. اگر ترجیح می‌دهید زیرمجموعه‌ای سفارشی را به‌صورت دستی نگهداری کنید، نشانگرها را حذف کنید.

انتساب و پیوند شروع به کار بالای نشانگرها اختیاری است. این موارد به خوانندگان کمک می‌کنند بفهمند ترجمه‌ها چگونه نگهداری می‌شوند و چگونه مخزن‌های خود را ترجمه کنند. آن‌ها را بیرون از نشانگرها نگه دارید تا به‌روزرسانی‌های جدول زبان، آن‌ها را حفظ کنند. هنگام به‌روزرسانی مخزنی دیگر، از دستورالعمل‌های مشارکت آن پیروی کنید و بگذارید نگهدارندگان آن تصمیم بگیرند که این متن را بگنجانند یا نه.

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](./README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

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

نشانی اینترنتی مخزن sparse-checkout را هنگام ترجمه شخصی‌سازی کنید:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

اگر نشانگرها وجود داشته باشند، Co-op Translator می‌تواند هنگام افزوده یا تغییر شدن زبان‌ها، جدول تولیدشده را به‌روزرسانی کند.

برای یک README موجود، می‌توانید انتساب و پیوند شروع به کار اختیاری را بالای نشانگرهای جدول زبان آن اضافه کنید، بدون آنکه پیوندهای زبان یا محتوای دیگرش را جایگزین کنید. پیوندهای زبان‌های پشتیبانی‌شده را به [راهنمای زبان فعلی](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).
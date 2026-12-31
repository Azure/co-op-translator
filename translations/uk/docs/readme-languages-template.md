# Шаблон мов README

Co-op Translator може підтримувати таблицю мов README для репозиторіїв, у яких публікується перекладений вміст.

Використовуйте наведені нижче маркери, якщо хочете, щоб Co-op Translator повністю замінював цей розділ під час кожного запуску перекладу. Видаліть маркери, якщо хочете вручну підтримувати власну підмножину.

Посилання на джерело та посилання для початку роботи, розміщені над маркерами, необов’язкові. Вони допомагають читачам дізнатися, як підтримуються переклади та як перекладати власні репозиторії. Залишайте їх поза маркерами, щоб оновлення таблиці мов зберігали їх. Під час оновлення іншого репозиторію дотримуйтеся його правил участі та дозвольте його супроводжувачам вирішити, чи додавати цей текст.

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](./README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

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

Під час перекладу персоналізуйте URL репозиторію sparse-checkout:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

Якщо маркери присутні, Co-op Translator може оновлювати згенеровану таблицю, коли додаються або змінюються мови.

Для наявного README ви можете додати необов’язкові посилання на джерело та для початку роботи над маркерами таблиці мов, не замінюючи посилання на мови чи інший вміст. Спрямовуйте посилання на підтримувані мови до [посібника з поточної мови](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).
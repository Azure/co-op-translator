# Шаблон за езици в README

Co-op Translator може да поддържа таблица с езици в README за хранилища, в които се публикува преведено съдържание.

Използвайте маркерите по-долу, ако искате Co-op Translator да заменя целия раздел при всяко изпълнение на превода. Премахнете маркерите, ако предпочитате ръчно да поддържате персонализирано подмножество.

Посочването на авторството и връзката за първи стъпки над маркерите са незадължителни. Те помагат на читателите да разберат как се поддържат преводите и как да превеждат собствените си хранилища. Оставете ги извън маркерите, за да се запазват при актуализиране на таблицата с езици. Когато актуализирате друго хранилище, спазвайте насоките му за приноси и оставете поддържащите го да решат дали да включат този текст.

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](./README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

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

Персонализирайте URL адреса на хранилището за sparse-checkout по време на превода:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

Ако маркерите са налице, Co-op Translator може да актуализира генерираната таблица при добавяне или промяна на езици.

При съществуващ README можете да добавите незадължителното посочване на авторството и връзката за първи стъпки над маркерите на таблицата с езици, без да заменяте връзките към езиците или друго съдържание. Насочете връзките към поддържаните езици към [актуалното ръководство за езиците](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).
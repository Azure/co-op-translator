# Šablóna jazykov README

Co-op Translator dokáže udržiavať tabuľku jazykov README pre úložiská, ktoré zverejňujú preložený obsah.

Ak chcete, aby Co-op Translator pri každom preklade nahradil celú sekciu, použite značky nižšie. Ak chcete ručne udržiavať vlastnú podmnožinu, značky odstráňte.

Uvedenie autorstva a odkaz na začiatok práce nad značkami sú voliteľné. Pomáhajú čitateľom zistiť, ako sa preklady udržiavajú a ako prekladať vlastné úložiská. Ponechajte ich mimo značiek, aby sa pri aktualizácii tabuľky jazykov zachovali. Pri aktualizácii iného úložiska postupujte podľa jeho pokynov pre prispievanie a nechajte jeho správcov rozhodnúť, či tento text zahrnú.

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](./README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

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

Počas prekladu prispôsobte URL úložiska sparse-checkout:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

Ak sú značky prítomné, Co-op Translator môže aktualizovať vygenerovanú tabuľku po pridaní alebo zmene jazykov.

Do existujúceho README môžete nad značky tabuľky jazykov pridať voliteľné uvedenie autorstva a odkaz na začiatok práce bez toho, aby ste nahradili odkazy na jazyky alebo iný obsah. Odkazy na podporované jazyky nasmerujte na [aktuálnu jazykovú príručku](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).
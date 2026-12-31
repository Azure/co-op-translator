# README kalbų šablonas

„Co-op Translator“ gali prižiūrėti README kalbų lentelę saugyklose, kuriose skelbiamas išverstas turinys.

Kai norite, kad „Co-op Translator“ kiekvieno vertimo metu pakeistų visą sekciją, naudokite toliau pateiktus žymeklius. Jei pageidaujate patys prižiūrėti pasirinktinį kalbų poaibį, žymeklius pašalinkite.

Virš žymeklių pateikta informacija apie autorystę ir nuoroda, nuo ko pradėti, yra neprivalomos. Jos padeda skaitytojams sužinoti, kaip prižiūrimi vertimai ir kaip išversti savo saugyklas. Palikite jas už žymeklių ribų, kad atnaujinant kalbų lentelę jos išliktų. Atnaujindami kitą saugyklą, laikykitės jos indėlio teikimo gairių ir leiskite jos prižiūrėtojams nuspręsti, ar įtraukti šį tekstą.

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](./README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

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

Versdami suasmeninkite sparse-checkout saugyklos URL:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

Jei žymekliai yra, „Co-op Translator“ gali atnaujinti sugeneruotą lentelę, kai pridedamos arba pakeičiamos kalbos.

Esamame README galite virš jo kalbų lentelės žymeklių pridėti neprivalomą informaciją apie autorystę ir nuorodą, nuo ko pradėti, nepakeisdami kalbų nuorodų ar kito turinio. Palaikomų kalbų nuorodas nukreipkite į [dabartinį kalbos vadovą](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).
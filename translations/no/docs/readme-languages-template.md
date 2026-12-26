# Mal for README-språk

Co-op Translator kan vedlikeholde en språktabell i README-filer for repositorier som publiserer oversatt innhold.

Bruk markørene nedenfor hvis du vil at Co-op Translator skal erstatte hele delen hver gang en oversettelse kjøres. Fjern markørene hvis du heller vil vedlikeholde et tilpasset utvalg manuelt.

Attribusjonen og lenken for å komme i gang over markørene er valgfrie. De hjelper leserne med å finne ut hvordan oversettelser vedlikeholdes, og hvordan de kan oversette sine egne repositorier. Behold dem utenfor markørene, slik at oppdateringer av språktabellen bevarer dem. Når du oppdaterer et annet repositorium, følger du retningslinjene for bidrag der og lar vedlikeholderne bestemme om de vil inkludere denne teksten.

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](./README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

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

Tilpass URL-en til sparse-checkout-repositoriet under oversettelsen:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

Hvis markørene er til stede, kan Co-op Translator oppdatere den genererte tabellen når språk legges til eller endres.

I en eksisterende README kan du legge til den valgfrie attribusjonen og lenken for å komme i gang over markørene for språktabellen uten å erstatte språklenkene eller annet innhold. Pek lenker for støttede språk til den [gjeldende språkveiledningen](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).
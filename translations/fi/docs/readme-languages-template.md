# README-kielten mallipohja

Co-op Translator voi ylläpitää README-kielitaulukkoa repositorioissa, jotka julkaisevat käännettyä sisältöä.

Käytä alla olevia merkkejä, kun haluat Co-op Translatorin korvaavan koko osion jokaisella käännöskerralla. Poista merkit, jos haluat ylläpitää manuaalisesti mukautettua osajoukkoa.

Merkkien yläpuolella oleva tekijämaininta ja aloitusoppaan linkki ovat valinnaisia. Ne auttavat lukijoita selvittämään, miten käännöksiä ylläpidetään ja miten he voivat kääntää omia repositorioitaan. Pidä ne merkkien ulkopuolella, jotta kielitaulukon päivitykset säilyttävät ne. Kun päivität toista repositoriota, noudata sen osallistumisohjeita ja anna sen ylläpitäjien päättää, haluavatko he sisällyttää tämän tekstin.

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](./README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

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

Mukauta sparse-checkout-repositorion URL-osoite käännöksen aikana:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

Jos merkit ovat mukana, Co-op Translator voi päivittää luodun taulukon, kun kieliä lisätään tai muutetaan.

Jos README on jo olemassa, voit lisätä valinnaisen tekijämaininnan ja aloitusoppaan linkin sen kielitaulukon merkkien yläpuolelle korvaamatta sen kielilinkkejä tai muuta sisältöä. Ohjaa tuettujen kielten linkit [nykyisen kielen oppaaseen](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).
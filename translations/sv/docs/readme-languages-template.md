# README-språkmall

Co-op Translator kan underhålla en språktabell i README-filer för repositorier som publicerar översatt innehåll.

Använd markörerna nedan om du vill att Co-op Translator ska ersätta hela avsnittet vid varje översättningskörning. Ta bort markörerna om du föredrar att själv underhålla en anpassad delmängd.

Upphovsangivelsen och länken för att komma igång ovanför markörerna är valfria. De hjälper läsarna att ta reda på hur översättningarna underhålls och hur de kan översätta sina egna repositorier. Behåll dem utanför markörerna så att uppdateringar av språktabellen bevarar dem. När du uppdaterar ett annat repositorium följer du dess riktlinjer för bidrag och låter dess ansvariga avgöra om den här texten ska tas med.

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](./README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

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

Anpassa URL:en till sparse-checkout-repositoriet under översättningen:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

Om markörerna finns kan Co-op Translator uppdatera den genererade tabellen när språk läggs till eller ändras.

I en befintlig README kan du lägga till den valfria upphovsangivelsen och länken för att komma igång ovanför markörerna för språktabellen utan att ersätta språklänkarna eller annat innehåll. Låt länkarna för språk som stöds leda till den [aktuella språkhandledningen](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).
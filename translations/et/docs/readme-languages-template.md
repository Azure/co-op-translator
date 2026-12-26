# README keelte mall

Co-op Translator saab hallata tõlgitud sisu avaldavate hoidlate README keelte tabelit.

Kasuta allolevaid markereid, kui soovid, et Co-op Translator asendaks iga tõlkekorra ajal kogu jaotise. Kui eelistad käsitsi hallata enda valitud alamhulka, eemalda markerid.

Markerite kohal olev autoriviide ja alustamisjuhendi link on valikulised. Need aitavad lugejatel teada saada, kuidas tõlkeid hallatakse ja kuidas oma hoidlaid tõlkida. Jäta need markeritest väljapoole, et keelte tabeli uuendused säilitaksid need. Teise hoidla uuendamisel järgi selle kaastöö tegemise juhiseid ja lase selle hooldajatel otsustada, kas see tekst lisada.

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](./README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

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

Kohanda tõlkimise ajal sparse-checkout-hoidla URL-i:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

Kui markerid on olemas, saab Co-op Translator keelte lisamisel või muutmisel loodud tabelit uuendada.

Olemasoleva README puhul saad lisada valikulise autoriviite ja alustamisjuhendi lingi keelte tabeli markerite kohale, asendamata keelelinke ega muud sisu. Suuna toetatud keelte lingid [praegusele keelejuhendile](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).
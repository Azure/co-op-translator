# README-sjabloon voor talen

Co-op Translator kan een taaltabel in een README bijhouden voor repositories die vertaalde inhoud publiceren.

Gebruik de onderstaande markeringen als je wilt dat Co-op Translator bij elke vertaalrun de volledige sectie vervangt. Verwijder de markeringen als je liever handmatig een aangepaste selectie bijhoudt.

De bronvermelding en de link om aan de slag te gaan boven de markeringen zijn optioneel. Ze helpen lezers te ontdekken hoe vertalingen worden bijgehouden en hoe ze hun eigen repositories kunnen vertalen. Houd ze buiten de markeringen, zodat updates van de taaltabel behouden blijven. Volg bij het bijwerken van een andere repository de bijdragerichtlijnen ervan en laat de beheerders beslissen of ze deze tekst willen opnemen.

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](./README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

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

Pas tijdens de vertaling de repository-URL voor sparse-checkout aan:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

Als de markeringen aanwezig zijn, kan Co-op Translator de gegenereerde tabel bijwerken wanneer talen worden toegevoegd of gewijzigd.

Bij een bestaande README kun je de optionele bronvermelding en link om aan de slag te gaan boven de markeringen van de taaltabel toevoegen, zonder de taallinks of andere inhoud te vervangen. Verwijs links voor ondersteunde talen naar de [huidige taalgids](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).
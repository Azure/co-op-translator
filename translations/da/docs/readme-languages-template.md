# README-skabelon til sprog

Co-op Translator kan vedligeholde en sprogtabel i README-filen for repositories, der udgiver oversat indhold.

Brug markørerne nedenfor, hvis du vil have Co-op Translator til at erstatte hele afsnittet ved hver oversættelseskørsel. Fjern markørerne, hvis du foretrækker selv at vedligeholde et tilpasset udvalg.

Krediteringen og linket til vejledningen om at komme i gang oven for markørerne er valgfri. De hjælper læsere med at finde ud af, hvordan oversættelser vedligeholdes, og hvordan de kan oversætte deres egne repositories. Behold dem uden for markørerne, så opdateringer af sprogtabellen bevarer dem. Når du opdaterer et andet repository, skal du følge dets retningslinjer for bidrag og lade dets vedligeholdere vælge, om de vil medtage denne tekst.

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](./README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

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

Tilpas URL'en til sparse-checkout-repositoryet under oversættelsen:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

Hvis markørerne er til stede, kan Co-op Translator opdatere den genererede tabel, når sprog tilføjes eller ændres.

I en eksisterende README kan du tilføje den valgfrie kreditering og linket til vejledningen om at komme i gang oven for sprogtabellens markører uden at erstatte sproglinksene eller andet indhold. Lad links til understøttede sprog pege på den [aktuelle sprogvejledning](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).
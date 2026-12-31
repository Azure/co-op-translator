# Šablona jazyků README

Co-op Translator může udržovat jazykovou tabulku README pro repozitáře, které zveřejňují přeložený obsah.

Pokud chcete, aby Co-op Translator při každém spuštění překladu nahradil celou sekci, použijte níže uvedené značky. Pokud chcete část spravovat ručně a ponechat jen vybrané jazyky, značky odstraňte.

Uvedení autorství a odkaz na úvodní informace nad značkami jsou nepovinné. Pomáhají čtenářům zjistit, jak se překlady spravují a jak mohou přeložit vlastní repozitáře. Ponechte je mimo značky, aby aktualizace jazykové tabulky zůstaly zachovány. Při aktualizaci jiného repozitáře se řiďte jeho pravidly pro přispívání a nechte jeho správce rozhodnout, zda tento text zahrnout.

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](./README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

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

Při překladu upravte URL repozitáře sparse-checkout:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

Pokud jsou značky přítomné, může Co-op Translator aktualizovat vygenerovanou tabulku, když jsou přidány nebo změněny jazyky.

Do stávajícího souboru README můžete nad značky jazykové tabulky přidat nepovinné uvedení autorství a odkaz na úvodní informace, aniž byste nahrazovali odkazy na jazyky nebo jiný obsah. Odkazy na podporované jazyky nasměrujte na [aktuálního průvodce jazyky](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).
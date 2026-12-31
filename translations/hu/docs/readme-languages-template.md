# README-nyelvek sablonja

A Co-op Translator képes karbantartani a README nyelvi táblázatát azokban a tárolókban, amelyek lefordított tartalmat tesznek közzé.

Használd az alábbi jelölőket, ha azt szeretnéd, hogy a Co-op Translator minden fordítási futtatáskor lecserélje a teljes szakaszt. Távolítsd el a jelölőket, ha inkább manuálisan szeretnél egyéni részhalmazt fenntartani.

A jelölők fölötti közreműködői megjegyzés és az első lépésekhez vezető hivatkozás nem kötelező. Segítenek az olvasóknak megtudni, hogyan történik a fordítások karbantartása, és hogyan fordíthatják le a saját tárolóikat. Hagyd őket a jelölőkön kívül, hogy a nyelvi táblázat frissítései megőrizzék őket. Másik tároló frissítésekor kövesd annak közreműködési irányelveit, és bízd a karbantartóira annak eldöntését, hogy szerepeljen-e ez a szöveg.

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](./README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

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

Fordítás közben szabd személyre a sparse-checkout tároló URL-jét:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

Ha a jelölők szerepelnek, a Co-op Translator frissítheti a létrehozott táblázatot, amikor új nyelvek kerülnek be, vagy módosulnak a nyelvek.

Meglévő README esetén hozzáadhatod az opcionális közreműködői megjegyzést és az első lépésekhez vezető hivatkozást a nyelvi táblázat jelölői fölé anélkül, hogy lecserélnéd a nyelvi hivatkozásokat vagy más tartalmat. A támogatott nyelvekre mutató hivatkozásokat az [aktuális nyelvi útmutatóra](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).
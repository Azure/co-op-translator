# Șablon pentru limbile README

Co-op Translator poate menține un tabel cu limbile în README pentru depozitele care publică conținut tradus.

Folosiți marcajele de mai jos dacă doriți ca Co-op Translator să înlocuiască întreaga secțiune la fiecare rulare a traducerii. Eliminați marcajele dacă preferați să mențineți manual un subset personalizat.

Mențiunea de atribuire și linkul pentru a începe, aflate deasupra marcajelor, sunt opționale. Acestea îi ajută pe cititori să afle cum sunt întreținute traducerile și cum își pot traduce propriile depozite. Păstrați-le în afara marcajelor, astfel încât actualizările tabelului de limbi să le păstreze. Când actualizați un alt depozit, urmați instrucțiunile acestuia pentru contribuții și lăsați-i pe responsabilii de întreținere să decidă dacă includ acest text.

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](./README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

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

Personalizați URL-ul depozitului sparse-checkout în timpul traducerii:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

Dacă marcajele sunt prezente, Co-op Translator poate actualiza tabelul generat atunci când se adaugă sau se modifică limbi.

Pentru un README existent, puteți adăuga mențiunea de atribuire și linkul opțional pentru a începe deasupra marcajelor tabelului de limbi, fără a înlocui linkurile către limbi sau alt conținut. Direcționați linkurile către limbile acceptate către [ghidul pentru limba curentă](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).
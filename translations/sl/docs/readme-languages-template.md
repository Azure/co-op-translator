# Predloga jezikov README

Co-op Translator lahko vzdržuje tabelo jezikov README za repozitorije, ki objavljajo prevedeno vsebino.

Spodnje označevalnike uporabite, če želite, da Co-op Translator ob vsakem prevajanju zamenja celoten razdelek. Če želite ročno vzdrževati prilagojeno podmnožico, označevalnike odstranite.

Navedba avtorstva in povezava za začetek nad označevalniki nista obvezni. Bralcem pomagata izvedeti, kako se vzdržujejo prevodi in kako lahko prevedejo svoje repozitorije. Pustite ju zunaj označevalnikov, da se ohranita tudi ob posodobitvah tabele jezikov. Pri posodabljanju drugega repozitorija upoštevajte njegova navodila za prispevke in prepustite njegovim vzdrževalcem odločitev, ali bodo to besedilo vključili.

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](./README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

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

Med prevajanjem prilagodite URL repozitorija za sparse checkout:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

Če so označevalniki prisotni, lahko Co-op Translator posodobi ustvarjeno tabelo, ko so dodani ali spremenjeni jeziki.

V obstoječi README lahko nad označevalnike tabele jezikov dodate neobvezno navedbo avtorstva in povezavo za začetek, ne da bi zamenjali povezave do jezikov ali drugo vsebino. Povezave do podprtih jezikov usmerite na [trenutni jezikovni vodnik](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).
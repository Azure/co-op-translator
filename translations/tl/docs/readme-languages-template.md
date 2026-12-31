# Template ng mga Wika ng README

Maaaring panatilihin ng Co-op Translator ang isang talahanayan ng mga wika sa README para sa mga repository na naglalathala ng isinaling nilalaman.

Gamitin ang mga marker sa ibaba kung gusto mong palitan ng Co-op Translator ang buong seksyon sa bawat pagsasagawa ng pagsasalin. Alisin ang mga marker kung mas gusto mong manu-manong panatilihin ang isang pasadyang subset.

Opsyonal ang atribusyon at link para makapagsimula sa itaas ng mga marker. Tinutulungan ng mga ito ang mga mambabasa na malaman kung paano pinananatili ang mga pagsasalin at kung paano isasalin ang sarili nilang mga repository. Panatilihin ang mga ito sa labas ng mga marker upang manatili ang mga ito kapag ina-update ang talahanayan ng mga wika. Kapag nag-a-update ng ibang repository, sundin ang mga alituntunin nito sa kontribusyon at hayaang magpasya ang mga tagapangasiwa nito kung isasama ang tekstong ito.

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](./README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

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

I-personalize ang URL ng repository ng sparse-checkout habang nagsasalin:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

Kung naroon ang mga marker, maaaring i-update ng Co-op Translator ang nabuong talahanayan kapag may idinagdag o binagong mga wika.

Para sa kasalukuyang README, maaari mong idagdag sa itaas ng mga marker ng talahanayan ng mga wika nito ang opsyonal na atribusyon at link para makapagsimula, nang hindi pinapalitan ang mga link nito para sa mga wika o iba pang nilalaman. Ituro ang mga link para sa mga sinusuportahang wika sa [gabay sa kasalukuyang wika](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).
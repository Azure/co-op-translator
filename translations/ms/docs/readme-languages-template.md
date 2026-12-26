# Templat Bahasa README

Co-op Translator boleh menyelenggara jadual bahasa README untuk repositori yang menerbitkan kandungan terjemahan.

Gunakan penanda di bawah jika anda mahu Co-op Translator menggantikan keseluruhan bahagian pada setiap kali terjemahan dijalankan. Buang penanda tersebut jika anda lebih suka menyelenggara subset tersuai secara manual.

Pautan atribusi dan panduan permulaan di atas penanda adalah pilihan. Pautan ini membantu pembaca mengetahui cara terjemahan diselenggara dan cara menterjemahkan repositori mereka sendiri. Kekalkan pautan tersebut di luar penanda supaya kemas kini jadual bahasa mengekalkannya. Apabila mengemas kini repositori lain, ikuti garis panduan sumbangannya dan biarkan penyelenggaranya menentukan sama ada teks ini patut disertakan.

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](./README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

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

Sesuaikan URL repositori sparse-checkout semasa penterjemahan:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

Jika penanda tersedia, Co-op Translator boleh mengemas kini jadual yang dijana apabila bahasa ditambah atau diubah.

Untuk README sedia ada, anda boleh menambah pautan atribusi dan panduan permulaan pilihan di atas penanda jadual bahasanya tanpa menggantikan pautan bahasa atau kandungan lain. Halakan pautan bahasa yang disokong ke [panduan bahasa semasa](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).
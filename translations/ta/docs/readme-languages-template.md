# README மொழிகளுக்கான வார்ப்புரு

மொழிபெயர்க்கப்பட்ட உள்ளடக்கத்தை வெளியிடும் களஞ்சியங்களுக்காக README மொழி அட்டவணையை Co-op Translator பராமரிக்க முடியும்.

ஒவ்வொரு மொழிபெயர்ப்பு இயக்கத்தின்போதும் முழுப் பகுதியையும் Co-op Translator மாற்ற வேண்டும் என விரும்பினால், கீழே உள்ள குறியீடுகளைப் பயன்படுத்தவும். தனிப்பயன் துணைத்தொகுப்பை நீங்களே பராமரிக்க விரும்பினால், குறியீடுகளை அகற்றவும்.

குறியீடுகளுக்கு மேலே உள்ள பங்களிப்பு அங்கீகாரமும் தொடங்குவதற்கான இணைப்பும் விருப்பத்திற்குரியவை. மொழிபெயர்ப்புகள் எவ்வாறு பராமரிக்கப்படுகின்றன, தங்கள் சொந்தக் களஞ்சியங்களை எவ்வாறு மொழிபெயர்ப்பது என்பதை வாசகர்கள் அறிந்துகொள்ள அவை உதவுகின்றன. மொழி அட்டவணை புதுப்பிப்புகள் அவற்றைப் பாதுகாக்கும் வகையில், அவற்றைக் குறியீடுகளுக்கு வெளியே வைக்கவும். மற்றொரு களஞ்சியத்தைப் புதுப்பிக்கும்போது, அதன் பங்களிப்பு வழிகாட்டுதல்களைப் பின்பற்றி, இந்த உரையைச் சேர்ப்பதா என்பதை அதன் பராமரிப்பாளர்களே தீர்மானிக்கட்டும்.

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](./README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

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

மொழிபெயர்ப்பின்போது sparse-checkout களஞ்சிய URL-ஐ தனிப்பயனாக்கவும்:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

குறியீடுகள் இருந்தால், மொழிகள் சேர்க்கப்படும்போதோ மாற்றப்படும்போதோ உருவாக்கப்பட்ட அட்டவணையை Co-op Translator புதுப்பிக்க முடியும்.

ஏற்கெனவே உள்ள README-இல், அதன் மொழி அட்டவணைக் குறியீடுகளுக்கு மேலே விருப்பத்திற்குரிய பங்களிப்பு அங்கீகாரத்தையும் தொடங்குவதற்கான இணைப்பையும் சேர்க்கலாம்; அதன் மொழி இணைப்புகளையோ மற்ற உள்ளடக்கத்தையோ மாற்ற வேண்டியதில்லை. ஆதரிக்கப்படும் மொழிகளுக்கான இணைப்புகளை [தற்போதைய மொழி வழிகாட்டிக்கு](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).
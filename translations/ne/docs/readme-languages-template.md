# README भाषा टेम्प्लेट

Co-op Translator ले अनुवादित सामग्री प्रकाशित गर्ने रिपोजिटरीहरूका लागि README भाषा तालिका कायम राख्न सक्छ।

प्रत्येक अनुवाद चलाउँदा Co-op Translator ले पूरा खण्ड प्रतिस्थापन गरोस् भन्ने चाहनुहुन्छ भने तलका मार्करहरू प्रयोग गर्नुहोस्। आफूले चाहेको केही भाषा मात्र म्यानुअल रूपमा कायम राख्न चाहनुहुन्छ भने मार्करहरू हटाउनुहोस्।

मार्करहरूभन्दा माथिको श्रेय र सुरु गर्ने लिङ्क वैकल्पिक हुन्। तिनले पाठकहरूलाई अनुवादहरू कसरी कायम राखिन्छन् र आफ्नै रिपोजिटरीहरू कसरी अनुवाद गर्ने भन्ने कुरा पत्ता लगाउन मद्दत गर्छन्। भाषा तालिकाका अद्यावधिकहरूले तिनलाई जस्ताको तस्तै राखून् भनेर तिनलाई मार्करहरूबाहिर राख्नुहोस्। अर्को रिपोजिटरी अद्यावधिक गर्दा, त्यसका योगदान दिशानिर्देशहरू पालना गर्नुहोस् र यो पाठ समावेश गर्ने कि नगर्ने निर्णय त्यसका अनुरक्षकहरूलाई गर्न दिनुहोस्।

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](./README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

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

अनुवाद गर्दा sparse-checkout रिपोजिटरीको URL आफूअनुसार मिलाउनुहोस्:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

मार्करहरू छन् भने, भाषाहरू थपिँदा वा परिवर्तन हुँदा Co-op Translator ले उत्पन्न तालिका अद्यावधिक गर्न सक्छ।

पहिलेदेखिको README का लागि, भाषा तालिकाका लिङ्कहरू वा अन्य सामग्री प्रतिस्थापन नगरी त्यसका भाषा-तालिका मार्करहरूमाथि वैकल्पिक श्रेय र सुरु गर्ने लिङ्क थप्न सक्नुहुन्छ। समर्थित भाषाका लिङ्कहरूलाई [हालको भाषा मार्गदर्शिकातर्फ निर्देशित गर्नुहोस्](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).
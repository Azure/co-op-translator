# README भाषाओं का टेम्पलेट

Co-op Translator उन रिपॉज़िटरी के लिए README भाषा तालिका का रखरखाव कर सकता है, जो अनुवादित सामग्री प्रकाशित करती हैं।

जब आप चाहते हैं कि अनुवाद के हर चरण में Co-op Translator पूरे अनुभाग को बदल दे, तो नीचे दिए गए मार्कर इस्तेमाल करें। यदि आप मैन्युअल रूप से कस्टम उपसमुच्चय का रखरखाव करना चाहते हैं, तो मार्कर हटा दें।

मार्कर के ऊपर दिया गया श्रेय और शुरुआत करने का लिंक वैकल्पिक हैं। इनसे पाठकों को यह जानने में मदद मिलती है कि अनुवादों का रखरखाव कैसे किया जाता है और वे अपनी रिपॉज़िटरी का अनुवाद कैसे कर सकते हैं। इन्हें मार्कर के बाहर रखें, ताकि भाषा तालिका के अपडेट इन्हें सुरक्षित रखें। किसी दूसरी रिपॉज़िटरी को अपडेट करते समय, उसके योगदान संबंधी दिशानिर्देशों का पालन करें और उसके अनुरक्षकों को यह तय करने दें कि इस पाठ को शामिल करना है या नहीं।

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](./README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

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

अनुवाद के दौरान sparse-checkout रिपॉज़िटरी URL को अपनी ज़रूरत के अनुसार बदलें:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

यदि मार्कर मौजूद हैं, तो भाषाएँ जोड़े या बदले जाने पर Co-op Translator जनरेट की गई तालिका को अपडेट कर सकता है।

मौजूदा README के लिए, आप उसकी भाषा तालिका के मार्कर के ऊपर वैकल्पिक श्रेय और शुरुआत करने का लिंक जोड़ सकते हैं, बिना उसके भाषा लिंक या अन्य सामग्री को बदले। समर्थित भाषाओं के लिंक को [वर्तमान भाषा मार्गदर्शिका पर](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).
# README भाषांचा साचा

Co-op Translator अनुवादित मजकूर प्रकाशित करणाऱ्या रिपॉझिटरींसाठी README मधील भाषा-तक्ता अद्ययावत ठेवू शकतो.

प्रत्येक अनुवादाच्या वेळी Co-op Translator ने संपूर्ण विभाग बदलावा असे तुम्हाला वाटत असल्यास, खालील मार्कर वापरा. तुम्हाला स्वतःहून निवडक भाषा राखायच्या असल्यास, हे मार्कर काढून टाका.

मार्करच्या वर दिलेला श्रेय-उल्लेख आणि सुरुवात करण्याची लिंक ऐच्छिक आहेत. अनुवाद कसे राखले जातात आणि स्वतःच्या रिपॉझिटरींचे अनुवाद कसे करावेत, हे वाचकांना समजण्यास त्यांची मदत होते. भाषा-तक्त्यातील अद्यतनांमुळे ते बदलले जाणार नाहीत यासाठी त्यांना मार्करच्या बाहेर ठेवा. दुसरी रिपॉझिटरी अद्ययावत करताना, तिच्या योगदानविषयक मार्गदर्शक तत्त्वांचे पालन करा आणि हा मजकूर समाविष्ट करायचा की नाही हे तिच्या देखभालकर्त्यांना ठरवू द्या.

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](./README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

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

अनुवाद करताना sparse-checkout रिपॉझिटरी URL वैयक्तिकृत करा:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

मार्कर असल्यास, भाषा जोडल्या किंवा बदलल्या जातात तेव्हा Co-op Translator तयार केलेला तक्ता अद्ययावत करू शकतो.

आधीपासून असलेल्या README मध्ये, भाषा-तक्त्याच्या मार्करच्या वर ऐच्छिक श्रेय-उल्लेख आणि सुरुवात करण्याची लिंक जोडू शकता; यासाठी त्यातील भाषांच्या लिंक्स किंवा इतर मजकूर बदलण्याची गरज नाही. समर्थित भाषांच्या लिंक्स [सध्याच्या भाषेच्या मार्गदर्शिकेकडे](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).
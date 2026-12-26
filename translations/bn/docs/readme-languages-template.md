# README ভাষার টেমপ্লেট

Co-op Translator অনূদিত কনটেন্ট প্রকাশ করে এমন রিপোজিটরিগুলোর README-তে ভাষার টেবিল রক্ষণাবেক্ষণ করতে পারে।

প্রতিবার অনুবাদ চালানোর সময় Co-op Translator-কে পুরো বিভাগটি প্রতিস্থাপন করতে চাইলে নিচের মার্কারগুলো ব্যবহার করুন। নিজে হাতে পছন্দমতো কিছু ভাষা রাখতে চাইলে মার্কারগুলো সরিয়ে ফেলুন।

মার্কারগুলোর ওপরে থাকা কৃতিত্ব-স্বীকার এবং শুরু করার লিংকটি ঐচ্ছিক। এগুলো পাঠকদের অনুবাদ কীভাবে রক্ষণাবেক্ষণ করা হয় এবং কীভাবে তাঁরা নিজেদের রিপোজিটরি অনুবাদ করতে পারেন, তা জানতে সাহায্য করে। ভাষার টেবিলের আপডেট যাতে এগুলো অক্ষত রাখে, সে জন্য এগুলো মার্কারগুলোর বাইরে রাখুন। অন্য কোনো রিপোজিটরি আপডেট করার সময়, সেটির অবদান রাখার নির্দেশিকা অনুসরণ করুন এবং এই লেখা অন্তর্ভুক্ত করা হবে কি না, তা রক্ষণাবেক্ষণকারীদের সিদ্ধান্ত নিতে দিন।

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](./README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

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

অনুবাদের সময় sparse-checkout রিপোজিটরির URL নিজের মতো করে নির্দিষ্ট করুন:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

মার্কারগুলো থাকলে, ভাষা যোগ করা বা পরিবর্তন করা হলে Co-op Translator তৈরি করা টেবিলটি আপডেট করতে পারে।

বিদ্যমান README-তে, ভাষার লিংক বা অন্য কনটেন্ট প্রতিস্থাপন না করেই ভাষার টেবিলের মার্কারগুলোর ওপরে ঐচ্ছিক কৃতিত্ব-স্বীকার ও শুরু করার লিংক যোগ করতে পারেন। সমর্থিত ভাষার লিংকগুলোকে [বর্তমান ভাষা নির্দেশিকায় নির্দেশ করুন](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).
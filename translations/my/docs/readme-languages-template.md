# README ဘာသာစကားများအတွက် နမူနာပုံစံ

Co-op Translator သည် ဘာသာပြန်ထားသော အကြောင်းအရာများကို ထုတ်ဝေသည့် repository များအတွက် README ဘာသာစကားဇယားကို ထိန်းသိမ်းပေးနိုင်သည်။

ဘာသာပြန်မှုတစ်ကြိမ်စီ လုပ်ဆောင်တိုင်း Co-op Translator က အပိုင်းတစ်ခုလုံးကို အစားထိုးစေလိုပါက အောက်ပါအမှတ်အသားများကို အသုံးပြုပါ။ ကိုယ်တိုင် စိတ်ကြိုက်ရွေးချယ်ထားသော အပိုင်းကို ထိန်းသိမ်းလိုပါက အမှတ်အသားများကို ဖယ်ရှားပါ။

အမှတ်အသားများအပေါ်ရှိ ရည်ညွှန်းဖော်ပြချက်နှင့် စတင်အသုံးပြုရန် လင့်ခ်တို့သည် ရွေးချယ်နိုင်သည်။ ၎င်းတို့က ဘာသာပြန်မှုများကို မည်သို့ထိန်းသိမ်းထားကြောင်းနှင့် မိမိတို့၏ repository များကို မည်သို့ဘာသာပြန်ရမည်ကို စာဖတ်သူများ သိရှိနိုင်ရန် ကူညီပေးသည်။ ဘာသာစကားဇယားကို အပ်ဒိတ်လုပ်သည့်အခါ ၎င်းတို့ကို ထိန်းသိမ်းထားနိုင်ရန် အမှတ်အသားများ၏ အပြင်ဘက်တွင် ထားပါ။ အခြား repository တစ်ခုကို အပ်ဒိတ်လုပ်သည့်အခါ ၎င်း၏ ပံ့ပိုးကူညီမှုဆိုင်ရာ လမ်းညွှန်ချက်များကို လိုက်နာပြီး ဤစာသားကို ထည့်သွင်းမည်၊ မထည့်သွင်းမည်ကို ထို repository ကို ထိန်းသိမ်းသူများအား ဆုံးဖြတ်စေပါ။

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](./README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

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

ဘာသာပြန်နေစဉ် sparse-checkout repository URL ကို စိတ်ကြိုက်ပြင်ဆင်ပါ-

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

အမှတ်အသားများ ရှိနေပါက ဘာသာစကားများ ထပ်ထည့်ခြင်း သို့မဟုတ် ပြောင်းလဲခြင်းရှိသည့်အခါ Co-op Translator က ဖန်တီးထားသော ဇယားကို အပ်ဒိတ်လုပ်နိုင်သည်။

ရှိပြီးသား README တစ်ခုအတွက် ၎င်း၏ ဘာသာစကားဇယား အမှတ်အသားများအပေါ်တွင် ရွေးချယ်နိုင်သော ရည်ညွှန်းဖော်ပြချက်နှင့် စတင်အသုံးပြုရန် လင့်ခ်ကို ၎င်း၏ ဘာသာစကားလင့်ခ်များ သို့မဟုတ် အခြားအကြောင်းအရာများကို အစားမထိုးဘဲ ထည့်နိုင်သည်။ ပံ့ပိုးထားသော ဘာသာစကားလင့်ခ်များကို ညွှန်ပြပါ [လက်ရှိဘာသာစကားလမ်းညွှန်သို့](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).
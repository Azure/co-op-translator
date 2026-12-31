# README ഭാഷകളുടെ ടെംപ്ലേറ്റ്

വിവർത്തനം ചെയ്ത ഉള്ളടക്കം പ്രസിദ്ധീകരിക്കുന്ന റിപ്പോസിറ്ററികൾക്കായി README ഭാഷാ പട്ടിക പരിപാലിക്കാൻ Co-op Translator-ന് കഴിയും.

ഓരോ വിവർത്തന റണ്ണിലും Co-op Translator മുഴുവൻ വിഭാഗവും മാറ്റിസ്ഥാപിക്കണമെന്ന് ആഗ്രഹിക്കുന്നുവെങ്കിൽ, താഴെയുള്ള മാർക്കറുകൾ ഉപയോഗിക്കുക. ഇഷ്ടാനുസൃതമായ ഒരു ഉപസമുച്ചയം സ്വയം പരിപാലിക്കാനാണ് താൽപ്പര്യമെങ്കിൽ മാർക്കറുകൾ നീക്കം ചെയ്യുക.

മാർക്കറുകൾക്ക് മുകളിലുള്ള ആട്രിബ്യൂഷനും തുടക്കക്കാർക്കുള്ള ലിങ്കും ഐച്ഛികമാണ്. വിവർത്തനങ്ങൾ എങ്ങനെ പരിപാലിക്കപ്പെടുന്നു എന്നും സ്വന്തം റിപ്പോസിറ്ററികൾ എങ്ങനെ വിവർത്തനം ചെയ്യാമെന്നും വായനക്കാർക്ക് അറിയാൻ അവ സഹായിക്കുന്നു. ഭാഷാ പട്ടികയിലെ അപ്‌ഡേറ്റുകൾ അവ നിലനിർത്തുന്നതിനായി അവയെ മാർക്കറുകൾക്ക് പുറത്തുവയ്ക്കുക. മറ്റൊരു റിപ്പോസിറ്ററി അപ്‌ഡേറ്റ് ചെയ്യുമ്പോൾ, അതിന്റെ സംഭാവനാ മാർഗ്ഗനിർദ്ദേശങ്ങൾ പാലിക്കുകയും ഈ വാചകം ഉൾപ്പെടുത്തണമോ എന്ന് അതിന്റെ പരിപാലകർ തീരുമാനിക്കട്ടെ.

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](./README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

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

വിവർത്തന വേളയിൽ sparse-checkout റിപ്പോസിറ്ററി URL വ്യക്തിഗതമാക്കുക:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

മാർക്കറുകൾ ഉണ്ടെങ്കിൽ, ഭാഷകൾ ചേർക്കുകയോ മാറ്റുകയോ ചെയ്യുമ്പോൾ സൃഷ്ടിച്ച പട്ടിക അപ്‌ഡേറ്റ് ചെയ്യാൻ Co-op Translator-ന് കഴിയും.

നിലവിലുള്ള ഒരു README-യിൽ, ഭാഷാ പട്ടികയിലെ ലിങ്കുകളോ മറ്റ് ഉള്ളടക്കമോ മാറ്റിസ്ഥാപിക്കാതെ, അതിന്റെ ഭാഷാ പട്ടികാ മാർക്കറുകൾക്ക് മുകളിൽ ഐച്ഛികമായ ആട്രിബ്യൂഷനും തുടക്കക്കാർക്കുള്ള ലിങ്കും ചേർക്കാം. പിന്തുണയ്ക്കുന്ന ഭാഷകളിലേക്കുള്ള ലിങ്കുകൾ താഴെപ്പറയുന്നവയിലേക്ക് നൽകുക [നിലവിലെ ഭാഷാ ഗൈഡ്](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).
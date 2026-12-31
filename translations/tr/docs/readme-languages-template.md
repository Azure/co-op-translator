# README Dilleri Şablonu

Co-op Translator, çevrilmiş içerik yayımlayan depolar için README dil tablosunu güncel tutabilir.

Co-op Translator'ın her çeviri çalıştırmasında bölümün tamamını değiştirmesini istiyorsanız aşağıdaki işaretçileri kullanın. Özel bir alt kümeyi elle yönetmeyi tercih ediyorsanız işaretçileri kaldırın.

İşaretçilerin üzerindeki atıf ve başlangıç bağlantısı isteğe bağlıdır. Okuyucuların çevirilerin nasıl sürdürüldüğünü ve kendi depolarını nasıl çevireceklerini öğrenmelerine yardımcı olur. Dil tablosu güncellemelerinin bunları koruması için işaretçilerin dışında tutun. Başka bir depoyu güncellerken o deponun katkı yönergelerini izleyin ve bu metni ekleyip eklememeye bakım sorumlularının karar vermesine izin verin.

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](./README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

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

Çeviri sırasında sparse-checkout depo URL'sini kişiselleştirin:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

İşaretçiler mevcutsa Co-op Translator, diller eklendiğinde veya değiştirildiğinde oluşturulan tabloyu güncelleyebilir.

Mevcut bir README için, dil bağlantılarını veya diğer içeriğini değiştirmeden, dil tablosu işaretçilerinin üzerine isteğe bağlı atıf ve başlangıç bağlantısını ekleyebilirsiniz. Desteklenen dil bağlantılarını [geçerli dil kılavuzuna](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).
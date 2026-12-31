# เทมเพลตภาษาของ README

Co-op Translator สามารถดูแลตารางภาษาของ README สำหรับที่เก็บข้อมูลที่เผยแพร่เนื้อหาที่แปลแล้วได้

ใช้ตัวทำเครื่องหมายด้านล่างเมื่อต้องการให้ Co-op Translator แทนที่ทั้งส่วนทุกครั้งที่เรียกใช้การแปล ลบตัวทำเครื่องหมายออกหากต้องการดูแลชุดย่อยที่กำหนดเองด้วยตนเอง

ข้อความระบุที่มาและลิงก์เริ่มต้นใช้งานที่อยู่เหนือตัวทำเครื่องหมายเป็นตัวเลือก ซึ่งช่วยให้ผู้อ่านทราบวิธีดูแลการแปลและวิธีแปลที่เก็บข้อมูลของตนเอง โปรดวางข้อความเหล่านี้ไว้นอกตัวทำเครื่องหมาย เพื่อให้การอัปเดตตารางภาษาคงข้อความเหล่านี้ไว้ เมื่อต้องอัปเดตที่เก็บข้อมูลอื่น ให้ปฏิบัติตามแนวทางการมีส่วนร่วมของที่เก็บข้อมูลนั้น และให้ผู้ดูแลเป็นผู้เลือกว่าจะใส่ข้อความนี้หรือไม่

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](./README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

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

ปรับ URL ของที่เก็บข้อมูล sparse-checkout ให้เหมาะสมระหว่างการแปล:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

หากมีตัวทำเครื่องหมาย Co-op Translator จะอัปเดตตารางที่สร้างขึ้นได้เมื่อมีการเพิ่มหรือเปลี่ยนภาษา

สำหรับ README ที่มีอยู่แล้ว คุณสามารถเพิ่มข้อความระบุที่มาและลิงก์เริ่มต้นใช้งานซึ่งเป็นตัวเลือกไว้เหนือตัวทำเครื่องหมายตารางภาษาได้ โดยไม่ต้องแทนที่ลิงก์ภาษาหรือเนื้อหาอื่น ๆ ชี้ลิงก์ภาษาที่รองรับไปยัง [คู่มือภาษาปัจจุบัน](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).
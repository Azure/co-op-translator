# Mẫu ngôn ngữ README

Co-op Translator có thể duy trì bảng ngôn ngữ trong README cho các kho lưu trữ xuất bản nội dung đã dịch.

Hãy sử dụng các dấu mốc bên dưới nếu bạn muốn Co-op Translator thay thế toàn bộ phần này mỗi lần chạy dịch. Xóa các dấu mốc nếu bạn muốn tự duy trì một tập hợp con tùy chỉnh.

Phần ghi công và liên kết bắt đầu sử dụng ở phía trên các dấu mốc là tùy chọn. Chúng giúp người đọc tìm hiểu cách duy trì bản dịch và cách dịch kho lưu trữ của riêng họ. Hãy đặt chúng bên ngoài các dấu mốc để những lần cập nhật bảng ngôn ngữ vẫn giữ lại các nội dung này. Khi cập nhật một kho lưu trữ khác, hãy tuân theo hướng dẫn đóng góp của kho lưu trữ đó và để người duy trì quyết định có đưa phần này vào hay không.

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](./README.md)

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

Cá nhân hóa URL kho lưu trữ sparse-checkout trong quá trình dịch:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

Nếu có các dấu mốc, Co-op Translator có thể cập nhật bảng được tạo khi ngôn ngữ được thêm vào hoặc thay đổi.

Đối với README hiện có, bạn có thể thêm phần ghi công và liên kết bắt đầu sử dụng tùy chọn phía trên các dấu mốc của bảng ngôn ngữ mà không cần thay thế các liên kết ngôn ngữ hoặc nội dung khác. Trỏ các liên kết ngôn ngữ được hỗ trợ đến [hướng dẫn ngôn ngữ hiện tại](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).
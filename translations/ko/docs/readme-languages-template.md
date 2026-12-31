# README 언어 템플릿

Co-op Translator는 번역된 콘텐츠를 게시하는 저장소의 README 언어 표를 관리할 수 있습니다.

번역을 실행할 때마다 Co-op Translator가 섹션 전체를 바꾸도록 하려면 아래 표시자를 사용하세요. 사용자 지정 하위 집합을 직접 관리하려면 표시자를 제거하세요.

표시자 위의 출처 표기와 시작하기 링크는 선택 사항입니다. 이 내용은 독자가 번역을 관리하는 방법과 자신의 저장소를 번역하는 방법을 알아보는 데 도움이 됩니다. 언어 표 업데이트 시 이 내용이 유지되도록 표시자 바깥에 두세요. 다른 저장소를 업데이트할 때는 해당 저장소의 기여 지침을 따르고, 이 내용을 포함할지 여부는 관리자가 결정하도록 하세요.

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](./README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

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

번역할 때 sparse-checkout 저장소 URL을 사용자 지정하세요:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

표시자가 있으면 언어가 추가되거나 변경될 때 Co-op Translator가 생성된 표를 업데이트할 수 있습니다.

기존 README에서는 언어 링크나 기타 콘텐츠를 바꾸지 않고 언어 표 표시자 위에 선택 사항인 출처 표기와 시작하기 링크를 추가할 수 있습니다. 지원되는 언어 링크는 다음을 가리키도록 하세요 [현재 언어 가이드](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).
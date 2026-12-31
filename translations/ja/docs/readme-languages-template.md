# README言語テンプレート

Co-op Translatorは、翻訳コンテンツを公開しているリポジトリのREADME言語テーブルを管理できます。

翻訳を実行するたびにセクション全体をCo-op Translatorで置き換える場合は、以下のマーカーを使用してください。手動で一部のみを管理する場合は、マーカーを削除してください。

マーカーより上にあるクレジット表記と翻訳の始め方へのリンクは任意です。翻訳の管理方法や、自分のリポジトリを翻訳する方法を読者が見つけやすくなります。言語テーブルの更新時にこれらが保持されるよう、マーカーの外に置いてください。別のリポジトリを更新する場合は、そのリポジトリの貢献ガイドラインに従い、このテキストを含めるかどうかはメンテナーに判断してもらってください。

````markdown
### Multi-Language Support

#### Supported by [Co-op Translator](https://github.com/Azure/co-op-translator)

Maintain your own documentation? [Start with one README and one language](https://github.com/Azure/co-op-translator/blob/main/docs/github-actions.md#your-first-readme-translation-pr).

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](./README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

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

翻訳時にsparse-checkoutリポジトリのURLを適宜変更してください:

```bash
translate -l "ko" --repo-url "https://github.com/org/repo.git"
```

マーカーが存在する場合、言語の追加や変更に応じて、Co-op Translatorは生成されたテーブルを更新できます。

既存のREADMEでは、言語テーブルのマーカーを置き換えることなく、その上に任意のクレジット表記と翻訳の始め方へのリンクを追加できます。対応言語へのリンク先には、 [現在の言語ガイドを指定してください。](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).
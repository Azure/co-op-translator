# Microsoft For Beginners リポジトリ

このページは、共有の「その他のコース」READMEセクションを使用する Microsoft「For Beginners」リポジトリのメンテナー向けです。

ほとんどの Co-op Translator ユーザーには、このページは必要ありません。

## 「その他のコース」セクションを自動同期する

README の「その他のコース」セクションを次のマーカーで囲みます。

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

Co-op Translator が CLI または GitHub Actions 経由で実行されるたびに、マーカー間の内容がパッケージ化されたテンプレートに置き換えられます。

## 共有テンプレートを更新する

テンプレートのソースはこちらです。

```text
src/co_op_translator/templates/other_courses.md
```

共有コンテンツを更新するには、次の手順に従います。

1. テンプレートを編集します。
2. Co-op Translator にプルリクエストを作成します。
3. 変更がリリースされたら、対象のリポジトリで Co-op Translator を実行します。

## スパースチェックアウトに関する注意

翻訳済みの出力が多数含まれる大規模なコースリポジトリは、クローンに多くのコストがかかる場合があります。この注意事項を、生成される言語セクションに含めることができます。

```markdown
> **Prefer to Clone Locally?**
>
> This repository includes many language translations, which can significantly increase download size. To clone without translations, use sparse checkout:
>
> ```bash
> git clone --filter=blob:none --sparse https://github.com/org/repo.git
> cd repo
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
```
# 小規模なプロジェクトを翻訳、編集、レビューする

短いMarkdownファイルを2つと、翻訳先の言語を1つ用意して始めましょう。翻訳の保存先、原文を変更したときに起こること、結果の確認方法を見ていきます。

## 記録された結果

この例は2026年9月19日に、Co-op Translator 0.21.0とAzure OpenAIを使用して実行しました (`gpt-5-mini`)。変更していないCLIコマンドはClickの `CliRunner` を通じて、ビルド済みwheelと既存のPython依存関係を使って実行しました。

| 手順 | 結果 |
| --- | --- |
| プレビュー | 終了コード0。モデルによる翻訳は要求されませんでした |
| 初回翻訳 | 終了コード0。27.36秒 |
| 初回レビュー | 終了コード0 |
| READMEを編集してレビュー | 終了コード1。翻訳が古いことを検出 |
| 翻訳を更新 | 終了コード0。22.17秒 |
| 更新後のレビュー | 終了コード0。エラーも警告もありません |
| 変更していないガイド | READMEの更新前後でバイト列が同一 |
| 再実行 | すべての翻訳ファイルのハッシュが同一。終了コード0 |

これらは個々の実行で測定した値であり、性能を保証するものではありません。セットアップ時間は含まず、プロバイダーへの課金額も測定していません。変更のない実行でも、プロバイダーのヘルスチェックが行われる場合があります。

以下を確認してください： [初回翻訳](../../../docs/assets/demo/before.txt), [更新後の翻訳](../../../docs/assets/demo/after.txt), [翻訳の差分全体](../../../docs/assets/demo/update.diff), [古い翻訳のレビュー](../../../docs/assets/demo/review-stale.txt), [最終レビュー](../../../docs/assets/demo/review-after.txt)、および [実行の詳細](../../../docs/assets/demo/results.json)。全ファイルの翻訳では、記録された差分にあるように、ほかの表現も変わることがあります。どちらのテキスト成果物にも、生成された免責事項がそのまま残っています。

人によるレビューは依然として重要です。記録された更新では `[사용 가이드](guide.md)을`が使われていますが、韓国語の助詞は `[사용 가이드](guide.md)를`であるべきです。テキスト成果物では、この出力を編集済みの翻訳として提示せず、そのまま保持します。この表現上の問題があっても、構造に関するレビューは合格します。

## 1. 小さなフォルダーを準備する

Python 3.11～3.14と [仮想環境のセットアップ](configuration.md#local-runtime-setup)を使用してください。以下のバージョン固定は、記録された0.21.0の例を再現するためのもので、新しいプロジェクトに推奨するバージョンではありません。新たにセットアップする場合は、構成ガイドに従ってください。 [エージェントのワークフロー](agents.md) には0.22.0以降が必要です。

この例を再現するには、記録されたバージョンをインストールします。

```bash
python -m pip install co-op-translator==0.21.0
mkdir translation-demo
cd translation-demo
git init
```

ダウンロード [README.txt](../../../docs/assets/demo/README.txt) と [guide.txt](../../../docs/assets/demo/guide.txt) をこのフォルダーに保存し、ファイル名を `README.md` と `guide.md`にします。小さな架空のプロジェクト文書なので、アプリケーションのインストールは不要です。

READMEにはコードブロックと、次へのリンクが含まれています： `guide.md`。最後の文は次のとおりです：

```text
Notes are saved locally.
```

このフォルダーには、これら2つのソース文書だけを置いてください。以降のコマンドはすべて `translation-demo` 内で実行し、BashとPowerShellのどちらでも動作します。

## 2. 認証情報なしでプレビューする

```bash
translate -l "ko" -md --dry-run
```

プレビューでは、モデルを呼び出したり翻訳を書き込んだりせずに、翻訳作業量を見積もります。トークン数の見積もりは、課金額の見積もりではありません。初回実行では、両方のMarkdownファイルが新規作業として検出されるはずです。

## 3. プロバイダーを選んで翻訳する

次の [構成ガイド](configuration.md)に従って、Azure OpenAI、OpenAI、Anthropicのいずれか1つを設定します。OpenAIとAnthropicによるテキスト翻訳には、Azureアカウントは必要ありません。この例では画像サービスも不要です。

ローカルの `.env` ファイルを使う場合は、 `.env` フォルダー内の `.gitignore`に追加してください。翻訳リクエストはプロバイダーのアカウントを使用し、料金が発生する場合があります。

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

次を開きます： `translations/ko/README.md` と `translations/ko/guide.md`。韓国語の表現、コードブロック、翻訳済みREADMEから翻訳済みガイドへのリンクを確認してください。出力の表現はモデルによって異なります。

`co-op-review` では鮮度、構造、ローカルリンクを確認します。検査に合格しても、言語的な正確さが保証されるわけではありません。報告されたエラーがあれば、次に進む前に解決してください。

Gitで成功したベースラインを記録する (必要に応じて、先にGitのユーザー情報を設定してください):

```bash
git add README.md guide.md translations
git commit -m "Record initial Korean translation"
```

## 4. ソースを変更する

で `README.md`を次の内容に置き換えます： `Notes are saved locally.` ：

```text
Notes are saved locally as Markdown files.
```

は変更せずに残します。その後、次を実行します： `guide.md` ：

```bash
co-op-review -l "ko"
translate -l "ko" -md --dry-run
```

レビューではREADMEの翻訳が古いと報告され、失敗を示す終了コードで終了するはずです。これは想定どおりの中間状態です。プレビューでは、変更されたREADMEに対する作業が検出されるはずです。

## 5. 更新して差分を確認する

```bash
translate -l "ko" -md
git diff -- README.md translations/ko/README.md
git diff -- translations/ko/guide.md
co-op-review -l "ko"
```

実際の差分を確認してください。CLIのデフォルトでは変更されたファイルが再翻訳されるため、モデルがそのファイル内のほかの表現も修正する場合があります。変更していないガイドには差分がないはずです。レビューでREADMEが古いと報告されなくなるはずです。ほかの指摘があれば無視せず、原因を調べてください。

人が加えたMarkdownの編集をブロック単位で保持するには、 [Python API](api.md)で任意の翻訳状態プロバイダーを指定する必要があります。このCLIコマンドでは有効になっていません。

## 6. 変更せずに再実行する

更新したソースと翻訳をコミットします：

```bash
git add README.md translations
git commit -m "Update Korean translation after source edit"
translate -l "ko" -md
git diff --exit-code -- translations
```

翻訳が最新で構成に変更がなければ、翻訳ツールはファイルをスキップします。最後のGitコマンドでは差分が出ず、正常終了するはずです。

## 次のステップ

- [READMEだけを翻訳してプルリクエストを作成する](github-actions.md#your-first-readme-translation-pr).
- [CLI、Python API、MCPから選ぶ](workflows.md).
- [コーディングせずに翻訳の問題を報告する](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml).
# AIエージェントでCo-op Translatorを使う

リポジトリのドキュメントを翻訳し、ソースの変更に合わせて最新の状態に保ちます。
Co-op Translatorスキルは、エージェントが対象範囲を確認し、作業をプレビュー
してから翻訳し、結果を確認するための手順を提供します。

## 使用するタイミング

| 依頼内容 | Co-op Translatorを使うべきか |
| --- | --- |
| リンクされたMarkdownのレッスンを複数の言語に翻訳する | はい。リポジトリの構成を維持し、出力を確認できます。 |
| マージ後に既存の翻訳を更新する | はい。欠落ファイルや古くなったファイルを検出し、変更のない翻訳はスキップできます。 |
| コードセルと出力を保ったままノートブックを翻訳する | はい。エージェント支援コンテンツAPI、または設定済みのプロバイダーを使用できます。 |
| モデルを呼び出さずに翻訳の最新状態を確認する | はい。決定論的なレビューを実行できます。 |
| チャットで短い文を1つ翻訳する | 通常、ツールは必要ありません。 |
| リソースバンドル内のアプリケーションUI文字列をローカライズする | そのリソース形式に対応したワークフローを使用してください。 |

ドキュメントのサイズに一律のしきい値はありません。判断の目安となるのは、複数の
ファイルや言語があること、翻訳後もリンクやコードを維持する必要があること、そして繰り返しの
更新があることです。小規模なリポジトリでも同期が役立つ場合があります。

## スキルをインストールする

パッケージは次の場所にあります
[`plugins/co-op-translator`](https://github.com/Azure/co-op-translator/tree/main/plugins/co-op-translator).
ポータブルなプラグインマニフェストと1つのスキルが含まれています。ローカルのファイルとコマンドにアクセスできる
エージェントが必要です。Python、モデルの認証情報、MCPサーバーは同梱されていません。
。

### Codexプラグイン

プラグインを含むチェックアウトから、マーケットプレイスを登録してインストールします:

```bash
codex plugin marketplace add .
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

パッケージが上流のデフォルトブランチで利用可能になった後は、リモートインストールに
次のコマンドを使用できます:

```bash
codex plugin marketplace add Azure/co-op-translator --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
```

sparseパスにより、チェックアウト対象はマーケットプレイスとプラグインのファイルに限定されます。パッケージをデフォルト
`--ref <branch-or-tag>` ブランチに反映される前にテストする場合は、
を追加します。

インストール後、新しいエージェントセッションを開始してください。対応するデスクトップクライアントでは、
リポジトリのマーケットプレイスからも、プラグインブラウザーでプラグインを利用できます。
変更が表示されない場合は、プラグインのドキュメントに記載された方法でクライアントを再読み込みしてください。

### Agent Skillsに対応するその他のクライアント

次の完全な `plugins/co-op-translator/skills/co-op-translator` ディレクトリ
を、クライアントが対応するスキルの保存場所にコピーします。 `references/` と同じ場所に
`SKILL.md`を置いてください。クライアントのインストール手順に従ってください。スキルをリポジトリ内のどこかに置いても、クライアントが読み込むとは限りません。
。

MCPを使用するクライアントでは、既存の [MCPサーバー](mcp.md) が同じ
翻訳APIを提供します。ローカルのPythonコマンドではなくツール呼び出しを使う場合は、
個別に設定してください。

## エージェントに翻訳を依頼する

Codexプラグインを初めて使う場合は、明示的に次のように依頼します:

```text
Use $co-op-translator:co-op-translator to translate this repository's Markdown
docs into Korean and Japanese. Preview the work, run the translation, and check
the results.
```

Codexではプラグインのスキルは `plugin-name:skill-name`として扱われます。単独の
スキルをコピーした場合、その名前は `co-op-translator`です。
クライアントのスキル選択画面に表示される名前を使ってください。

次に、製品名を含めずに依頼してみてください:

```text
The English docs changed after the merge. Sync the existing Korean and Japanese
translations and show any remaining issues.
```

このスキルは暗黙的な呼び出しを許可しています。選択されるかどうかは、
ホスト、依頼内容、ほかに利用可能なスキルによって異なります。インストールするとスキルが
利用可能になりますが、翻訳を依頼するたびに選択されるとは限りません。

## モデル呼び出しを行う主体を選ぶ

| モード | 処理内容 | 認証情報 |
| --- | --- | --- |
| リポジトリ一括処理 | Co-op Translatorがファイルを検出し、プロバイダーを呼び出して、翻訳と最新状態のメタデータを書き込みます。 | [Azure OpenAI、OpenAI、またはAnthropic](configuration.md) |
| エージェント支援コンテンツ | ホストエージェントが用意されたMarkdownまたはノートブックのチャンクを翻訳し、Co-op Translatorがコンテンツを再構成します。 | Co-op Translator専用のLLMキーは不要 |
| レビューまたはドライラン | Co-op Translatorがローカルファイルを確認するか、作業量を見積もります。 | プロバイダーの認証情報は不要 |

エージェントのサブスクリプションでは、リポジトリの一括処理に必要なプロバイダーの認証情報は提供されません。
エージェント支援コンテンツでは、リポジトリ同期用のメタデータは作成されません。
エージェント支援翻訳でも、ホストエージェントのモデル使用量を消費します。
リポジトリの一括処理では、設定済みプロバイダーの料金とクォータが適用されます。レビューと
ドライランでは翻訳モデルを呼び出しませんが、エージェントに実行させると
そのエージェントの利用枠は消費されます。
画像内テキストの翻訳には [設定済みの画像プロバイダー](configuration.md#azure-ai-vision)を使用します。正確な仕様については、 [API](api.md) と [MCPの例](mcp.md) を参照してください。

通常の同期では、古くなったファイルが再翻訳され、承認済みの人手による表現が上書きされる場合があります。
差分を確認してください。承認済みの編集内容を維持するインテグレーションでは、オプションの
翻訳状態プロバイダー [を使用できます。](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## 利用するリポジトリでワークフローを明示する

リポジトリですでにCo-op Translatorを使用している場合は、実際にクライアントが読み込むエージェント向けのガイダンスに、簡単な指示を追加してください。
たとえば、次のようにします:

```text
For repository documentation translation or synchronization, use the
co-op-translator skill when available. Keep our existing source root, language
selection, and output layout. Preview the work, run the authorized translation,
then review freshness and run our documentation checks.
```

これは、そのリポジトリ内での振り分けのヒントです。パッケージをインストールしたり、スキルをグローバルに登録したりするものではありません。
。

## インストール前の見つけやすさ

これらはそれぞれ別の手順です:

1. **プロジェクトを見つける.** 検索可能なドキュメント、パッケージのメタデータ、
   利用するリポジトリからのリンク、公開されたディレクトリ一覧によって、エージェントがCo-op Translatorを見つけられるようになります。
   。
2. **インテグレーションをインストールまたは有効化する.** ユーザーまたはエージェントが、スキルを
   対応するインストール方法で読み込みます。
3. **タスクに応じて選択する.** ホストがスキルの説明を確認し、依頼内容に
   合致する場合に選択できます。

READMEを変更しただけでは、すべてのエージェントがツールを見つけてインストールできるようにはなりません。
リポジトリのマーケットプレイスは配布経路であり、公開ディレクトリ一覧ではありません。
公開ディレクトリへの掲載には、別途申請とレビューが必要です。詳しくは
[プラグインのメンテナンス](agent-plugin-maintenance.md) で、パッケージ化と検証について確認してください。
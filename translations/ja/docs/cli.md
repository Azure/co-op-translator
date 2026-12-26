# CLIリファレンス

Co-op Translator は、次のコマンドラインエントリーポイントをインストールします。

- `translate`
- `evaluate`
- `migrate-links`
- `co-op-review`
- `co-op-translator-mcp`

これらの `translate`, `evaluate`, `migrate-links`および `co-op-review` コマンドは `co_op_translator.__main__`を介してディスパッチされ、呼び出されたスクリプト名に基づいてコマンドの実装が選択されます。MCPサーバーは `co_op_translator.mcp.server` を直接使用します。

CLI、Python API、MCPのどれを使うか迷ったら、まず [ワークフローを選ぶ](workflows.md).

## コンソール出力

対話型ターミナルでは、コマンドヘッダー、進行状況、要約にRich形式を使用します。CI環境および非対話型出力では、自動的にプレーンテキストに切り替わります。

プレーン出力を強制するには `CO_OP_TRANSLATOR_OUTPUT_STYLE=plain` を設定し、Rich出力を強制するには `CO_OP_TRANSLATOR_OUTPUT_STYLE=rich` を設定します。ライブ進行状況バーを抑えつつ要約を表示するには `CO_OP_TRANSLATOR_NO_PROGRESS=1` を設定します。

別のシステムで `translate --json-events progress.ndjson` が必要な場合は
を使用します。CLIは人が読む出力を引き続き表示し、
NDJSONファイルには、バージョン管理された `co-op.translation.event.v1` イベントが記録されます。
などの安定したフィールドと `type`, `stage_key`, `completed`, `total`が含まれます。
`current_path`.

## CLIの初回利用手順

ターミナルからCo-op Translatorを使用する場合は、ここから始めてください。

1. で説明されているようにLLMプロバイダーを設定します。 [設定](configuration.md).
2. 翻訳するコンテンツの種類を選択します。
3. まずはMarkdownのみの翻訳など、対象を絞ったコマンドを実行します。
4. 大規模なリポジトリ変更の前に `--dry-run` を使用します。
5. 翻訳後に `co-op-review` を使用して、構造と最新状態を確認します。

| 目的 | 最初に実行するコマンド |
| --- | --- |
| Markdown文書を翻訳する | `translate -l "ko" -md` |
| ノートブックを翻訳する | `translate -l "ko" -nb` |
| 画像内のテキストを翻訳する | `translate -l "ko" -img` |
| ファイルを書き込まずに作業内容をプレビューする | `translate -l "ko" -md --dry-run` |
| 既存の翻訳を確認する | `co-op-review -l "ko"` |
| ノートブックとMarkdownのリンクを更新する | `migrate-links -l "ko" --dry-run` |
| MCPクライアントにツールを公開する | 直接CLIコマンドを実行する代わりに、 [MCPサーバー](mcp.md) を設定します。 |

## translate

Markdownファイル、ノートブック、画像内のテキストを、1つ以上の対象言語に翻訳します。

```bash
translate -l "ko ja fr"
```

### よくある使用例

Markdownのみを翻訳する：

```bash
translate -l "de" -md
```

ノートブックのみを翻訳する：

```bash
translate -l "zh-CN" -nb
```

ドキュメントの翻訳を次の場所に書き込みます `docs/i18n/<lang>/`:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md
```

`--source` は `--root-dir`の別名であり、 `--output` は
`--translations-dir`の別名です。ソース内にある出力パス（例:
`--source docs --output docs/i18n`）も正しく解決され、自動的に
ソースの検出対象から除外されます。同じパスの扱いは、翻訳、レビュー、リンク移行にも適用されます。画像の出力先は
の配下になります。
`<source>/translated_images/`を指定しない場合、テキストの出力先は `--output`になります。
`<source>/translations/`.

検出範囲を絞り、UTF-8コンテキストファイルからプロジェクト用語を指定します。

```bash
translate --source docs --output docs/i18n -l "ko" -md \
  --include "guides/**/*.md" --exclude "archive/**" \
  --context-file translation-context.md --non-interactive
```

コンテキストは、Co-op Translatorが必須とするMarkdown保護ルールの後に挿入されるため、
コードやリンク先の保持を無効にすることはできません。

Markdownと画像を翻訳する：

```bash
translate -l "pt-BR" -md -img
```

既存の翻訳を削除して再作成する：

```bash
translate -l "ko" -u
```

対話型プロンプトなしで実行する：

```bash
translate -l "ko ja" -md -y
```

ログを保存する：

```bash
translate -l "ko" -s
```

構造化された進行状況イベントを書き込む：

```bash
translate -l "ko ja" -md --json-events progress.ndjson
```

大規模な実行の前に計画を作成する：

```bash
translate --source docs --output docs/i18n -l "ko ja" -md \
  --include "**/*.md" --dry-run --plan-json plan.json
```

実行中に `--dry-run`, `--plan-json` が、要求された出力ファイルのうち唯一
書き込まれるファイルです。プロバイダーの認証情報は必要ありません。

### テキストの並列処理数

複数のテキストファイルと言語の組み合わせを同時に処理するには、 `--concurrency` を使用します。/：

```bash
translate -l "ko ja fr" -md -nb --concurrency 4
```

既定値は `1`で、順次実行されます。値は正の整数である必要があります。この上限は、テキスト処理の各段階における新規および古いMarkdownとノートブックの翻訳、書式設定の再試行、
およびREADMEのみの言語に適用されます。
ファイル内のチャンクとノートブックのセルは、既存の処理順序を維持します。 `--fix`画像翻訳の並列処理数は変わりません。
プロバイダーのリクエスト数とトークン数のクォータに合った値を選びます。
プロバイダーによるリクエスト制限が発生する場合は、値を小さくしてください。この設定は、実行中のファイルと言語のジョブ数を制限します。

1分あたりのリクエスト数ではありません。
はローカルでの推定値にすぎず、/翻訳ワーカーを起動しません。
オプション `--dry-run` オプション
必須

### 説明

| はい | いいえ | 空白区切りの言語コード（例: |
| --- | --- | --- |
| `-l`, `--language-codes` | または | いいえ `"es fr de"`ソースのルート。既定では現在のディレクトリです。 `"all"`. |
| `-r`, `--root-dir`, `--source` | いいえ | ソースパスのうち、このglobに一致するものを含めます。複数のパターンを指定する場合は、繰り返し指定します。 |
| `--translations-dir`, `--output` | いいえ | ソースパスのうち、このglobに一致するものを除外します。複数のパターンを指定する場合は、繰り返し指定します。 `translations`. |
| `--include` | いいえ | 必須の構文保持ルール適用後に適用する、UTF-8形式の用語およびスタイル指示。 |
| `--exclude` | いいえ | 同時に処理するテキストファイルと言語の翻訳数の最大値。正の整数。既定値は |
| `--context-file` | いいえ | 選択した言語の既存の翻訳を削除して再作成します。 |
| `--concurrency` | いいえ | 画像ファイルのみを翻訳します。/いいえ `1`. |
| `-u`, `--update` | Markdownファイルのみを翻訳します。 | いいえ |
| `-img`, `--images` | Jupyterノートブックファイルのみを翻訳します。 | いいえ |
| `-md`, `--markdown` | コンソールでデバッグログを有効にします。 | いいえ |
| `-nb`, `--notebook` | DEBUGレベルのログを次の場所に保存します | いいえ |
| `-d`, `--debug` | 機械可読な翻訳進行状況イベントをNDJSONとして書き込みます。 | いいえ |
| `-s`, `--save-logs` | バージョン管理されたJSON形式の翻訳計画を書き込みます。これは | の実行中も有効です。 `<root-dir>/logs/`. |
| `--json-events` | いいえ | 以前の評価結果に基づき、信頼度の低いMarkdownファイルを再翻訳します。 |
| `--plan-json` | いいえ | の信頼度しきい値。既定値は `--dry-run`. |
| `-x`, `--fix` | いいえ | 機械翻訳に関する免責事項を追加または抑制します。CLIでは既定で有効です。 |
| `-c`, `--min-confidence` | いいえ | 非推奨の高速画像モード。 `--fix`いいえ `0.7`. |
| `--add-disclaimer`, `--no-disclaimer` | プロンプトを自動承認します。CIやエージェント実行で便利です。 | READMEの言語テーブルにあるsparse-checkoutの案内で使用するリポジトリURL。 |
| `-f`, `--fast` | いいえ | などの旧式エイリアスフォルダーを、正規のBCP 47フォルダー名に変更します。 |
| `-y`, `--yes`, `--non-interactive` | いいえ | ファイルを書き込まずに、言語フォルダーの移行と翻訳数の見積もりをプレビューします。 |
| `--repo-url` | 型を示すフラグが指定されていない場合、 | はMarkdown、ノートブック、画像を処理します。画像の翻訳には、既定でAzure OpenAI上のGPT-6.1 Terraを使用します。 |
| `--migrate-language-folders` | Terraを設定するか、別のOCRを選択してください | evaluate `cn` 1つの言語について、翻訳済みMarkdownの品質を評価します。 `tw`警告「実験的」 |
| `--dry-run` | は実験的な機能です。ルールベースおよびLLMベースの品質チェックを使用でき、評価結果は翻訳メタデータに書き込まれます。スコアリングモデルとメタデータの動作は変更される可能性があります。 | よくある使用例 |

信頼度のしきい値を厳しくする： `translate` ルールベースのチェックのみを実行する： [LLMベースのチェックのみを実行する：](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

## オプション

オプション

!!! 必須
    `evaluate` 説明

```bash
evaluate -l "ko"
```

### はい

評価対象の単一言語コード。エイリアスコードは正規化されます。

```bash
evaluate -l "es" -c 0.8
```

いいえ

```bash
evaluate -l "fr" -f
```

プロジェクトのルート。既定では現在のディレクトリです。

```bash
evaluate -l "ja" -D
```

### いいえ

| 信頼度の低い翻訳を一覧表示する際のしきい値。既定値は | いいえ | デバッグログを有効にします。 |
| --- | --- | --- |
| `-l`, `--language-code` | いいえ | DEBUGレベルのログを次の場所に保存します |
| `-r`, `--root-dir` | いいえ | ルールベースの評価のみを実行します。 |
| `-c`, `--min-confidence` | いいえ | LLMベースの評価のみを実行します。 `0.7`. |
| `-d`, `--debug` | 既定では | はルールベースとLLMベースの両方の評価を使用します。結果は翻訳メタデータに書き込まれ、コンソールに要約が表示されます。 |
| `-s`, `--save-logs` | co-op-review | API認証情報なしで、決定論的な翻訳メンテナンスチェックを実行します。 `<root-dir>/logs/`. |
| `-f`, `--fast` | 注記「ベータ」 | はベータ版の決定論的レビューコマンドです。モデルプロバイダーへの呼び出しやファイルへの書き込みは行いませんが、チェック内容と問題出力のスキーマは変更される場合があります。 |
| `-D`, `--deep` | よくある使用例 | 現在のディレクトリから韓国語と日本語の翻訳をレビューする： |

特定のプロジェクトルートをレビューする： `evaluate` READMEのみの翻訳後にREADMEだけをレビューする：

## は他の文書とネストされたREADMEを無視します。ルートの

が見つからない場合は失敗します。

!!! と組み合わせると、
    `co-op-review` ソースファイルが変更された場合にのみREADMEをレビューします。READMEのみの翻訳では、共有セクションのマーカーも含め、ソースのREADMEは変更されません。

```bash
co-op-review -l "ko"
```

### ベース参照と比較して変更されたソースファイルのみをレビューする：

CIサマリー用にGitHub Flavored Markdown形式で出力する：

```bash
co-op-review -l "ko ja"
```

バージョン管理された検証レポートをJSON形式で出力する：

```bash
co-op-review -l "fr" -r ./my-course
```

オプション

```bash
translate -l "ko" --readme-only -y
co-op-review -l "ko" --readme-only --format github
```

`--readme-only` オプション
`README.md` 必須 `--changed-from`説明
いいえ
レビューする言語コード。複数回指定することも、空白区切りで指定することもできます。既定では、検出されたすべての翻訳言語が対象です。

いいえ

```bash
co-op-review -l "ko" --changed-from origin/main
```

ソースのルート。既定では現在のディレクトリです。

```bash
co-op-review -l "ko ja" --changed-from origin/main --format github
```

いいえ

```bash
co-op-review --source docs --output docs/i18n -l "ko" --format json
```

### 翻訳の出力ディレクトリ。既定ではソース配下の

| です。 | いいえ | ソースパスのうち、このglobに一致するものを含めます。複数のパターンを指定する場合は、繰り返し指定します。 |
| --- | --- | --- |
| `-l`, `--language-code` | いいえ | ソースパスのうち、このglobに一致するものを除外します。複数のパターンを指定する場合は、繰り返し指定します。 |
| `-r`, `--root-dir`, `--source` | いいえ | レビュー対象を変更されたソースファイルに限定するために使用するGit参照。 |
| `--translations-dir`, `--output` | いいえ | ルートの `translations` 翻訳のみをレビューします。 |
| `--include` | いいえ | 出力形式: |
| `--exclude` | 、または | 。既定値は |
| `--changed-from` | 翻訳の欠落や古さ、Markdownとノートブックの構造、保護されたコードリテラル、ローカルリンク、欠落または重複した文章ブロック、英語の文章が不自然に変更されていない箇所をチェックします。完全性と未翻訳文章のチェックは決定論的なヒューリスティックであり、疑わしい出力を特定しますが、言語品質を証明するものではありません。リンクの欠落と疑わしい文章は既定で警告となります。構造、最新状態、ブロックの欠落、保護リテラルに関する問題はコマンドを失敗させます。 | co-op-translator-mcp |
| `--readme-only` | エージェント、エディター、およびMCP互換クライアント向けに、Co-op Translator MCPサーバーを実行します。 | 既定のトランスポートは `README.md` です。クライアント設定、ツール、リソース、安全上の注意については、 |
| `--format` | MCPサーバー | ガイドを参照してください。 `text`, `github`オプション `json`オプション `text`. |

`co-op-review` 必須
説明
オプション
必須
説明
オプション
必須

## 説明

オプション

```bash
co-op-translator-mcp
```

必須 `stdio`説明 [オプション](mcp.md) 必須

### 説明

| オプション | 必須 | 説明 |
| --- | --- | --- |
| `--transport` | いいえ | MCPトランスポート： `stdio`, `streamable-http`、または `sse`。デフォルトは `stdio`. |

## migrate-links

翻訳済みのMarkdownファイルを再処理し、翻訳済みのノートブックがある場合は、そのノートブックを指すようにリンクを更新します。

```bash
migrate-links -l "ko ja"
```

### 一般的な例

リンクの更新をプレビュー：

```bash
migrate-links -l "ko" --dry-run
```

確認なしですべての対応言語を処理：

```bash
migrate-links -l "all" -y
```

翻訳済みのノートブックがある場合にのみリンクを書き換える：

```bash
migrate-links -l "ko" --no-fallback-to-original
```

### オプション

| オプション | 必須 | 説明 |
| --- | --- | --- |
| `-l`, `--language-codes` | はい | スペース区切りの言語コード、または `"all"`. |
| `-r`, `--root-dir`, `--source` | いいえ | ソースルート。デフォルトは現在のディレクトリです。 |
| `--translations-dir`, `--output` | いいえ | 翻訳の出力ディレクトリ。デフォルトは `translations` ソース内の |
| `--include` | いいえ | このglobに一致するソースパスを含めます。複数のパターンを指定するには繰り返します。 |
| `--exclude` | いいえ | このglobに一致するソースパスを除外します。複数のパターンを指定するには繰り返します。 |
| `--image-dir` | いいえ | ルートからの相対パスで指定する、翻訳済み画像のディレクトリ。デフォルトは `translated_images`. |
| `--dry-run` | いいえ | 更新を書き込まずに、変更されるファイルを表示します。 |
| `--fallback-to-original`, `--no-fallback-to-original` | いいえ | 翻訳済みノートブックがない場合、元のノートブックへのリンクを使用します。デフォルトで有効です。 |
| `-d`, `--debug` | いいえ | デバッグログを有効にします。 |
| `-s`, `--save-logs` | いいえ | DEBUGレベルのログを次の場所に保存します： `<root-dir>/logs/`. |
| `-y`, `--yes`, `--non-interactive` | いいえ | すべての言語を処理する際、確認プロンプトに自動で同意します。 |

## 機械可読スキーマ

すべてのスキーマ名にはバージョンが付いています。追加フィールドは
バージョン内で導入される場合があります。利用側は認識できないフィールドを無視してください。

- `co-op.translation.plan.v1` 含みます： `source`, `output`, `include`,
  `exclude`, `languages`, `new_files`, `outdated_files`, `current_files`,
  `estimated_words`, `estimated_tokens`、および `api_required`。各ファイル項目
  には `file` と `language`が含まれます。複数ルートのAPIプランでは、個別のプランが
  `plans`.
- `co-op.translation.event.v1` NDJSONの各行に1つのJSONオブジェクトとして記録されます。各イベント
  には `schema`, `type`, `run_id`と `timestamp`が含まれます。 `type`に応じて、
  以下が含まれる場合があります： `file`, `language`, `block`, `attempt`、ステージの進捗、トークン
  と単語数の推定値、または最終的な `translated` と `failed` の件数。イベントに
  認証情報、プロバイダーのシークレット、プロンプト、翻訳済み文書の内容が
  含まれることはありません。
- `co-op.translation.verification.v1` 解決済みのルート、ソースファイル、
  言語、ステータス、問題数、検証結果の真偽値、および問題の記録が含まれます。
  検証結果の真偽値は、ソースの最新性、Markdownの構造、
  完全性のヒューリスティック、保護対象のリテラル、リンクを対象とします。

## 終了コード

自動化向けコマンドは、次のプロセス終了コードを使用します：

| コード | 意味 |
| ---: | --- |
| `0` | 成功。 |
| `1` | 検証レポートの失敗を含む、検証上の指摘事項。 |
| `2` | 他のファイルの処理完了後に発生した、一部の翻訳の失敗。 |
| `3` | 設定またはパスが無効、あるいは必要なプロバイダー設定がありません。 |
| `4` | 致命的な実行エラー。 |

変更のない正常なファイルはソースハッシュを使ってスキップされるため、
中断した実行はファイル単位で再開されます。失敗したファイルは
次回の実行時に再試行されます。ブロック単位で保存される再開状態には現在対応していません。

Markdown翻訳では、モデルを呼び出す前にフェンス付きコード、インデントされたコード、インラインコードを保護します。さらに、HTTP
も保護します。(S) URL、GitHubのフラグメント宛先、Markdownの
リンク先と画像の参照先、および `href`/`src` HTML属性も保護します。人が読める
ラベルや文章は翻訳対象のままです。環境変数名、コマンド、パス、製品名、プログラミング識別子はコードスパン内に置くか、
に保持ルールを明示的に追加してください。
を使って `--context-file`.

## 環境

コマンドでプロバイダーの認証情報が必要な場合は、次のプロバイダー設定のいずれかを構成してください。 `translate --dry-run` および `co-op-review` ではプロバイダーの認証情報は必要ありません：

```bash
# Azure OpenAI
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# Or OpenAI
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"

# Or Anthropic
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

画像のデフォルトは [Azure OpenAI上のGPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)です。別のOCRを使用するには、次のようにDocument Intelligence Readを構成してください。

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

## 出力レイアウト

テキスト翻訳は次の場所に書き込まれます：

```text
translations/<language-code>/<original-path>
```

翻訳済み画像の出力は次の場所に書き込まれます：

```text
translated_images/<language-code>/<original-path>
```

たとえば、 `README.md` と `docs/setup.md` を韓国語に翻訳すると、次のようになります：

```text
translations/ko/README.md
translations/ko/docs/setup.md
```

## CLIのコピー＆ペースト用の例

Markdownを3つの言語に翻訳：

```bash
translate -l "ko ja fr" -md
```

ノートブックのみを翻訳：

```bash
translate -l "zh-CN" -nb
```

画像のみを翻訳：

```bash
translate -l "pt-BR" -img
```

ファイルを書き込まずにMarkdown翻訳をプレビュー：

```bash
translate -l "de es" -md --dry-run
```

信頼度の低いMarkdown翻訳を修正：

```bash
evaluate -l "ko" -c 0.8
translate -l "ko" --fix -c 0.8 -md
```

CIに適したMarkdown翻訳を実行：

```bash
translate -l "ko ja" -md -y -s
```

翻訳済みの出力を確認：

```bash
co-op-review -l "ko ja"
```

リンクの移行をプレビュー：

```bash
migrate-links -l "ko" --dry-run
```
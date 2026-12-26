# MCPサーバー

Co-op Translator には、エージェント、エディター、MCP互換クライアント向けの Model Context Protocol サーバーが含まれています。

既定のローカル設定では、ユーザーが別途サーバーを手動で起動し続ける必要はありません。MCPクライアントを設定すると、クライアントは必要に応じて Co-op Translator のツールを起動 `co-op-translator-mcp` 自動的に `stdio` します。

CLI、Python API、MCPのどれを使うか迷ったら、まず [ワークフローを選ぶ](workflows.md).

エージェントやエディターから Co-op Translator を直接呼び出す場合は、MCPを使用します。

| ユーザーの目的 | MCPツール |
| --- | --- |
| Markdownドキュメント、ノートブック、画像を1つ翻訳する | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| ホストエージェントのモデルを使ってMarkdownまたはノートブックの内容を翻訳する | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| 出力先を選択した後、翻訳済みMarkdownまたはノートブックのリンクを書き換える | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| CLIと同様にリポジトリ全体を翻訳する | `run_translation`, `translate_project` |
| LLMの認証情報なしで翻訳結果を確認する | `run_review` |
| 機能と環境の状態を確認する | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

MCPサーバーは、次のドキュメントに記載された同じ公開Python APIをラップしています。 [Python API](api.md)。プロバイダーを利用するツールは、CLIおよびPython APIと同じ設定済みプロバイダーを使用します。エージェント支援ツールは、MCPホストエージェントが翻訳するチャンクを準備し、その後 Co-op Translator を使って最終的なMarkdownまたはノートブックを再構築します。

## 手順1：Co-op Translatorをインストールして設定する

MCPクライアントが使用するPython環境に Co-op Translator をインストールします。

```bash
pip install co-op-translator
```

このリポジトリからローカル開発する場合は、パッケージを編集可能モードでインストールします。

```bash
pip install -e .
```

MCPクライアントが使用する翻訳モードを選択します。

| モード | 用途 | 認証情報 |
| --- | --- | --- |
| プロバイダー利用 | Co-op Translatorが呼び出す `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`または `run_translation`. | 翻訳には Azure OpenAI、OpenAI、または Anthropic が必要です。画像翻訳には画像プロバイダーも必要です。 |
| エージェント支援 | MCPホストエージェントが、次のツールから返されたチャンクを翻訳します。 `start_markdown_agent_translation` または `start_notebook_agent_translation`. | Markdownまたはノートブックのチャンクには、Co-op TranslatorのLLMプロバイダー認証情報は必要ありません。画像翻訳は、まだエージェント支援モードの対象ではありません。 |

CodexやClaude Codeなどのエージェント内でMarkdownまたはノートブックの翻訳を始める場合は、エージェント支援モードから始めてください。Co-op Translator自体に設定済みプロバイダーを呼び出させたい場合、画像を翻訳する場合、またはCLIのようにリポジトリ単位で翻訳する場合は、プロバイダー利用モードを使用します。

プロバイダー利用のワークフローでは、プロバイダーを1つ設定します。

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

画像の既定値は [Azure OpenAI上のGPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)です。代わりに個別のOCRを使用するには、以下のように Document Intelligence Read を設定します。

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! 注記
    エージェント支援モードが現在対応しているのは、MarkdownとノートブックのMarkdownセルです。画像翻訳では、選択した画像プロバイダーを使うプロバイダー利用型の画像パイプラインが引き続き使用されます。

## 手順2：MCPクライアントを設定する

通常のローカル `stdio` 設定では、MCPクライアントの設定に Co-op Translator を追加します。クライアントがプロセスを自動的に起動および停止します。

インストール済みパッケージの設定：

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "co-op-translator-mcp",
      "args": []
    }
  }
}
```

Windowsでソースチェックアウトを使用する場合の設定：

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "C:\\Users\\you\\dev\\co-op-translator\\.venv\\Scripts\\python.exe",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "C:\\Users\\you\\dev\\co-op-translator"
    }
  }
}
```

macOSまたはLinuxでソースチェックアウトを使用する場合の設定：

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "/Users/you/dev/co-op-translator/.venv/bin/python",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "/Users/you/dev/co-op-translator"
    }
  }
}
```

MCPクライアントの設定を変更した後、新しいサーバーを検出できるように、クライアントを再起動または再読み込みしてください。

## 手順3：クライアントでサーバーを確認する

MCPクライアントに利用可能なツールの一覧を表示させるか、まず読み取り専用ヘルパーのいずれかを呼び出します。

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

最初に確認するとよい項目：

| ツール | 確認内容 |
| --- | --- |
| `get_api_overview` | サーバーに接続できることを確認し、利用可能なワークフローを表示します。 |
| `list_supported_languages` | パッケージ化された言語データを読み込めることを確認します。 |
| `get_configuration_status` | シークレット値を公開せずに、LLMおよびVisionプロバイダーが利用可能か確認します。 |

## 手順4：ワークフローを選択する

### 個別のファイルまたはドキュメントを翻訳する

MCPクライアントがすでにドキュメントの内容または画像のパスを持っており、Co-op Translatorに設定済みの翻訳プロバイダーを呼び出させる場合は、プロバイダー利用型のコンテンツツールを使用します。

Markdownの場合：

1. 呼び出す `translate_markdown_content` を指定し、必要に応じて `document`, `language_code`も指定します。 `source_path`.
2. 翻訳結果を Co-op Translator の出力レイアウトに書き込む場合は、次を呼び出します。 `rewrite_markdown_paths`.
3. 最終結果の書き込みまたは返却は、クライアントに行わせます。 `content`.

ノートブックの場合：

1. 呼び出す `translate_notebook_content` ノートブックJSONとともに指定します。 `language_code`.
2. 翻訳済みノートブックのリンクを対象パスに合わせて調整する必要がある場合は、次を呼び出します。 `rewrite_notebook_paths` 最終的なノートブックJSONを書き込むか、返します。
3. 最終的なノートブックJSONを書き込むか、返します。

画像の場合：

1. 呼び出す `translate_image_content` を指定し、必要に応じて `image_path`, `language_code`または `root_dir` も指定します。 `fast_mode`.
2. 返された `data_base64` を読み取り、 `mime_type`.
3. が指定されていれば `output_path` 翻訳済み画像もそのパスに保存されます。

コンテンツツールは、プロジェクトの検出、メタデータの更新、免責事項の追加、自動的なパス書き換えを行いません。Co-op TranslatorのLLMプロバイダー認証情報なしでホストエージェントにMarkdownまたはノートブックのチャンクを翻訳させる場合は、以下のエージェント支援ワークフローを使用してください。

### ホストエージェントのモデルで翻訳する

Co-op TranslatorにLLMプロバイダーを設定する代わりに、コーディングアシスタントなどのMCPホストエージェントに翻訳文を生成させる場合は、エージェント支援ツールを使用します。

チャットベースのMCPクライアントでは、通常、ツールJSONを自分で記述する必要はありません。エージェントにエージェント支援ワークフローを使うよう依頼します。

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

ノートブックの場合も、同じパターンを使用します。

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

MCPクライアントがサーバープロンプトに対応している場合は、次を使用して `agent_assisted_markdown_translation_prompt` クライアントに同じワークフローの手順を読み込ませます。

Markdownの場合：

1. 呼び出す `start_markdown_agent_translation` を指定し、必要に応じて `document`, `language_code`も指定します。 `source_path`.
2. ホストエージェントで、各チャンクの指示に従って翻訳します。 `prompt`.
3. 呼び出す `finish_markdown_agent_translation` 元の `job` と、次を使って翻訳したチャンクを指定します。 `chunk_id` および `translated_text`.
4. 内容を翻訳先のパスに書き込む場合は、次を呼び出します。 `rewrite_markdown_paths`.

ノートブックの場合：

1. 呼び出す `start_notebook_agent_translation` ノートブックJSONとともに指定します。 `language_code`.
2. ホストエージェントで、各チャンクを翻訳します。
3. 呼び出す `finish_notebook_agent_translation` 元の `job` と翻訳済みチャンクを指定します。
4. 呼び出す `rewrite_notebook_paths` 翻訳済みノートブックのリンクを対象パスに合わせて調整する必要がある場合は、次を呼び出します。

エージェント支援ツールは、Co-op Translatorから設定済みLLMプロバイダーを呼び出しません。返されたチャンクの翻訳はホストエージェントが担当します。Co-op Translatorは、Markdownのチャンク分割、プレースホルダーの保持、frontmatterの再構築、ノートブックセルの置換、翻訳後の正規化を行います。

### リポジトリ全体を翻訳する

ユーザーが Co-op Translator に `run_translation` CLIのように動作させたい場合は、 `translate` を使用します。

リポジトリ翻訳では、既定で `dry_run=true` が使われるため、ファイルを変更する前にエージェントが対象範囲を確認できます。

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

の `run_translation` 結果には、バージョン付きの `events` 配列が含まれ、
`co-op.translation.event.v1` 進捗イベントが記録されます。MCPクライアントでは、次のようなフィールドを使用してください。
例えば `type`, `stage_key`, `completed`, `total`や `current_path` を使用し、次の代わりに
取得したコンソールテキストを解析してください。 `json_events_path` を渡すと、これらのイベントも
NDJSONファイルに書き込まれます。

書き込みを許可するには、呼び出し元が両方を設定する必要があります。 `dry_run=false` および `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` は、互換性のために `run_translation`.

### の別名として公開されています。

LLMまたはVisionの認証情報を必要としない、決定論的な確認には `run_review` を使用します。

!!! 注：「ベータ版」
    MCPではベータ版の `run_review` APIが公開されています。読み取り専用の確認ワークフローで安全に使用できますが、確認項目や問題のスキーマは変更される可能性があります。

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

結果には、取得したテキスト出力と、利用可能な場合は構造化された確認サマリーが含まれます。

## サーバーの手動実行

手動実行は主にデバッグや、長時間稼働するサーバーのように動作するトランスポート向けです。

既定のstdioサーバーをデバッグする：

```bash
co-op-translator-mcp
```

ソースチェックアウトから実行する：

```bash
python -m co_op_translator.mcp.server
```

長時間稼働するHTTPまたはSSEサーバーを実行する：

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

ローカルのエディターやエージェントとの統合では、手順2のクライアント管理型 `stdio` 設定を使用してください。

## ツール

| ツール | 目的 | ファイルへの書き込み |
| --- | --- | --- |
| `translate_markdown_content` | Markdown文字列を翻訳します。 | いいえ |
| `translate_notebook_content` | ノートブックJSON内のMarkdownセルを翻訳します。 | いいえ |
| `translate_image_content` | 1つの画像内のテキストを翻訳し、画像データをbase64で返します。 | 任意。次の場合のみ `output_path` が指定されています |
| `start_markdown_agent_translation` | Co-op TranslatorのLLM認証情報なしでホストエージェントが翻訳できるように、Markdownチャンクを準備します。 | いいえ |
| `finish_markdown_agent_translation` | ホストエージェントが翻訳したチャンクからMarkdownを再構築します。 | いいえ |
| `start_notebook_agent_translation` | ホストエージェントが翻訳できるように、ノートブックのMarkdownセルのチャンクを準備します。 | いいえ |
| `finish_notebook_agent_translation` | ホストエージェントが翻訳したチャンクからノートブックJSONを再構築します。 | いいえ |
| `rewrite_markdown_paths` | 翻訳先に合わせてMarkdown本文とfrontmatterのパスを書き換えます。 | いいえ |
| `rewrite_notebook_paths` | ノートブックのMarkdownセル内のパスを書き換えます。 | いいえ |
| `run_translation` | CLIのようにプロジェクト単位で翻訳を実行します。 | 次の場合ははい `dry_run=false` および `confirm_write=true` |
| `translate_project` | 互換性のための別名 `run_translation`. | 次の場合ははい `dry_run=false` および `confirm_write=true` |
| `run_review` | 決定論的な確認を実行します。 | いいえ |
| `get_configuration_status` | シークレットを公開せずに、設定済みのLLMおよびVisionプロバイダーを報告します。 | いいえ |
| `list_supported_languages` | サポートされている翻訳先言語コードを一覧表示します。 | いいえ |
| `get_api_overview` | 利用可能なMCPワークフローとツールについて説明します。 | いいえ |

## リソース

| リソースURI | 目的 |
| --- | --- |
| `co-op://api` | ワークフローとツールのJSON概要。 |
| `co-op://supported-languages` | サポートされている言語コードのJSON一覧。 |
| `co-op://configuration` | シークレットを含まない、プロバイダーの利用可否をまとめたJSON。 |

## プロンプト

| プロンプト | 目的 |
| --- | --- |
| `translate_markdown_document_prompt` | コンテンツの翻訳と、任意のパス書き換えをMCPクライアントに案内します。 |
| `agent_assisted_markdown_translation_prompt` | Co-op TranslatorのLLMプロバイダー認証情報なしで行う、ホストエージェントによるMarkdown翻訳をMCPクライアントに案内します。 |
| `translate_repository_prompt` | ドライランを先に行うリポジトリ翻訳をMCPクライアントに案内します。 |

## コピーして使える例

Markdownコンテンツを翻訳する：

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Hello\n\nWelcome to the course.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

翻訳済みMarkdownのリンクを書き換える：

```json
{
  "tool": "rewrite_markdown_paths",
  "arguments": {
    "content": "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
    "source_path": "docs/guide.md",
    "target_path": "translations/ko/docs/guide.md",
    "policy": {
      "language_code": "ko",
      "root_dir": ".",
      "translations_dir": "translations",
      "translated_images_dir": "translated_images",
      "translation_types": ["markdown", "images"]
    }
  }
}
```

ホストエージェントのモデルでMarkdownを翻訳する：

```json
{
  "tool": "start_markdown_agent_translation",
  "arguments": {
    "document": "# Hello\n\nUse `pip install` to get started.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

ホストエージェントが返された各チャンクを翻訳した後、完全な `job` オブジェクトを使って処理を完了します。 `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

リポジトリ翻訳をプレビューする：

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": "ko",
    "root_dir": ".",
    "markdown": true,
    "dry_run": true
  }
}
```

## トラブルシューティング

| 問題 | 試すこと |
| --- | --- |
| MCPクライアントが見つけられない `co-op-translator-mcp`. | Python実行ファイルの絶対パスを使用し、 `["-m", "co_op_translator.mcp.server"]` ソースチェックアウトの設定を使用してください。 |
| サーバーは一覧に表示されるが、翻訳に失敗する。 | を呼び出し、LLMプロバイダーが利用可能であることを確認してください。 `get_configuration_status` プロバイダー認証情報なしでMarkdownまたはノートブックを翻訳したい。 |
| を使用する | またはノートブック用の同等のツールを使い、ホストエージェントにチャンクを翻訳させてください。 `start_markdown_agent_translation` / `finish_markdown_agent_translation` 画像の翻訳に失敗する。 |
| 選択した画像プロバイダーの認証情報を確認し、次を呼び出してください。 | リポジトリ翻訳でファイルが書き込まれない。 `get_configuration_status`. |
| を設定し、 | ユーザーが明示的に承認した後にのみ `dry_run=false` を設定してください。 `confirm_write=true` クライアント設定の変更が反映されない。 |
| MCPクライアントを再起動または再読み込みしてください。 | 安全性に関する注意 |

## MCPツールの呼び出しはホストアプリケーションによってモデル制御されるため、リポジトリ翻訳は既定でドライランです。

- MCPツールの呼び出しはホストアプリケーションによってモデル制御されるため、リポジトリ翻訳は既定でドライランです。
- リポジトリ全体の翻訳では、多数のファイルを作成、更新、または削除することがあります。設定を行う前に、ユーザーの明示的な承認を必須にしてください `confirm_write=true`.
- 構成ステータスツールは、APIキー、エンドポイント、その他の秘密値を返しません。
- 画像翻訳では、画像データがbase64形式で返されます。画像が大きいと、ツールの応答も大きくなることがあります。
- エージェント支援ツールは、ソースのチャンクとプロンプトをMCPホストに送信します。ユーザーがそのホストのエージェントモデルへの送信を許可できるコンテンツにのみ使用してください。
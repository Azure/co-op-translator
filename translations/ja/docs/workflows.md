# ワークフローを選ぶ

Co-op Translatorは、CLI、Python API、MCPサーバーの3つの方法で使用できます。どの方法でも同じ翻訳機能を利用できますが、それぞれ適したワークフローが異なります。

どこから始めるかを決める際に、このページを参考にしてください。

**翻訳を手作業で編集する場合:** デフォルトのCLIおよびActionsのワークフローでは、変更されたソースファイル全体を再翻訳するため、それらのファイルに加えた表現が上書きされることがあります。更新を適用する前に差分を確認してください。承認済みの編集をMarkdownのブロック単位で保持するには、オプションの [Python API翻訳状態プロバイダー](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## すばやく選ぶ

| 目的 | 使用するもの | こちらから開始 |
| --- | --- | --- |
| ターミナルからリポジトリを翻訳またはレビューする | CLI | [CLIリファレンス](cli.md) |
| Pythonスクリプト、サービス、ノートブック、またはCIジョブに翻訳機能を追加する | Python API | [Python API](api.md) |
| AIエージェントにリポジトリのドキュメントを翻訳または同期させる | エージェントスキル | [AIエージェントのワークフロー](agents.md) |
| エディターまたはMCP対応クライアントから翻訳ツールを呼び出す | MCPサーバー | [MCPサーバー](mcp.md) |
| アプリですでに読み込んでいるMarkdown文書、ノートブック、または画像を1つ翻訳する | Python APIまたはMCPサーバー | [Python API](api.md) または [MCPサーバー](mcp.md) |
| 標準の出力フォルダーとメタデータを使ってリポジトリ全体を翻訳する | CLIまたは `run_translation` | [CLIリファレンス](cli.md) または [Python API](api.md) |

## CLIを使う場合

人またはCIジョブがシェルからリポジトリの翻訳を実行する場合は、CLIを選んでください。

Co-op Translatorにプロジェクトファイルを検出させ、翻訳済みファイルを作成し、プロジェクトの構成を維持し、メタデータを更新して、レビュー用コマンドを実行させたい場合、CLIが最も直接的な方法です。

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

この例ではMarkdownとノートブックを翻訳します。追加する `-img` 設定を済ませてからにしてください [画像プロバイダー](configuration.md#azure-ai-vision)。Markdownのみを対象とする初回実行については、次の手順に従ってください。 [最初の翻訳](first-translation.md).

適したケース:

- ターミナルからリポジトリを翻訳する。
- CIまたはリリースのワークフローで繰り返し実行できるコマンドが必要である。
- プロジェクトの検出、出力先、メタデータ、クリーンアップ、レビューの各機能を組み込みで利用したい。
- Pythonコードを書くより、コマンドインターフェースを使いたい。

## Python APIを使う場合

独自のコードでワークフローを制御する場合は、Python APIを選んでください。

このAPIは、アプリケーション、自動化スクリプト、ノートブック、サービス、カスタムパイプラインで役立ちます。個々のファイルを対象に低レベルのコンテンツ翻訳APIを呼び出すことも、CLIと同じリポジトリレベルのオーケストレーションを実行することもできます。

Markdown文書を1つ翻訳し、保存先を指定します:

```python
import asyncio
from pathlib import Path

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


async def main() -> None:
    source_path = Path("docs/guide.md")
    target_path = Path("translations/ko/docs/guide.md")

    translated = await translate_markdown_content(
        source_path.read_text(encoding="utf-8"),
        "ko",
        {"source_path": source_path},
    )

    rewritten = rewrite_markdown_paths(
        translated,
        source_path=source_path,
        target_path=target_path,
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

Pythonからリポジトリの翻訳を実行する:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    notebook=True,
    images=False,
    dry_run=True,
)
```

適したケース:

- アプリケーションがすでにファイル、バッファー、ノートブック、または画像データを読み込んでいる。
- 独自の検証、保存、ログ記録、再試行、または承認フローが必要である。
- リポジトリ全体を処理せずに、文書、ノートブック、または画像を1つ翻訳したい。
- リポジトリを翻訳したいが、シェルコマンドではなくPythonによる自動化を使いたい。

## MCPサーバーを使う場合

エージェント、エディター、またはMCP対応クライアントからCo-op Translatorのツールを呼び出す場合は、MCPサーバーを選んでください。

通常のローカル環境では、ユーザーがサーバーを手動で起動したままにしておく必要はありません。MCPクライアントが、ツールを必要としたときに `co-op-translator-mcp` を通じて `stdio` 起動します。

エージェントが対応できるユーザーリクエストの例:

- 「このMarkdownファイルを韓国語に翻訳して、リンクが正しく保たれるようにしてください。」
- 「エージェント支援MCPワークフローを使い、翻訳するチャンクには独自のモデルを使用して、このMarkdownファイルを韓国語に翻訳してください。」
- 「このノートブックを韓国語に翻訳し、コードセルを保持して、Co-op Translator MCPでノートブックを再構築してください。」
- 「この画像内のテキストを日本語に翻訳して、結果を保存してください。」
- スペイン語へのリポジトリ翻訳をドライランし、どのような変更が行われるか教えてください。」
- 「韓国語の翻訳出力が最新かどうか確認してください。」

Markdownとノートブックでは、MCPを2つのモードで使用できます:

| モード | 使用する場面 | 主なツール |
| --- | --- | --- |
| エージェント支援 | MCPホストのエージェントが、Co-op TranslatorのLLMプロバイダーの認証情報を使わずに、独自のモデルでチャンクを翻訳する場合。 | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| プロバイダー経由 | Co-op TranslatorがAzure OpenAI、OpenAI、またはAnthropicを直接呼び出す場合。 | `translate_markdown_content`, `translate_notebook_content` |

MCPのプロバイダー経由Markdownツール呼び出しの形式:

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Setup\n\nInstall Co-op Translator first.",
    "language_code": "ko",
    "options": {
      "source_path": "docs/setup.md"
    }
  }
}
```

MCP画像ツール呼び出しの形式:

```json
{
  "tool": "translate_image_content",
  "arguments": {
    "image_path": "assets/architecture.png",
    "language_code": "ko",
    "output_path": "translated_images/ko/assets/architecture.png"
  }
}
```

MCP経由のリポジトリ翻訳は、デフォルトでドライランになります:

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": ["ko"],
    "translate_markdown": true,
    "translate_notebooks": true,
    "translate_images": false,
    "dry_run": true
  }
}
```

適したケース:

- エージェントまたはエディター内で、自然言語による翻訳ワークフローを使いたい。
- ホストエージェントのモデルで準備済みのチャンクを翻訳する、Markdownまたはノートブックの翻訳を行いたい。
- リポジトリ全体ではなく、選択したコンテンツをエージェントに翻訳させたい。
- リポジトリ全体への書き込みの前に、承認ステップを設けたい。
- Markdown、ノートブック、画像、レビュー、パス書き換えの各ツールを提供する単一のインターフェースを使いたい。

## それぞれの使い分け

人がリポジトリを翻訳する場合は、CLIが最適なデフォルトです。コードがワークフローを管理する場合はPython APIが最適です。エージェントまたはエディターがワークフローを管理する場合は、MCPサーバーが最適です。

3つの方法はすべて同じ公開Co-op Translator APIを使用するため、まずCLIを使い、後からPythonで自動化し、エージェント主導のワークフローが必要になったら同じ機能をMCPクライアントに提供できます。
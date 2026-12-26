# ワークフローコマンド

プロジェクトの Python 環境を使用し、ソースルートからコマンドを実行します。
明示的にルートを指定した場合を除きます。例の言語は
ユーザーが選択したものに置き換えてください。

## リポジトリの翻訳と同期

Markdown とノートブックでデフォルトの `translations/<lang>/` レイアウトを使用する場合：

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

ノートブックが対象外の場合にのみ `-md` を使用します。コンテンツタイプのフラグを指定しない場合、翻訳には画像も含まれ、Vision の設定が必要です。
翻訳には画像も含まれ、Vision の設定が必要です。
レビュー CLI では Markdown とノートブックをまとめてチェックします。より限定的なレビューが必要な場合は `run_review` 明示的なタイプを指定して使用してください。レビューでエラーが見つかると、ゼロ以外の終了
ステータスを返すか、エラーが見つかった場合に
Python 経由で `RuntimeError` を送出します。実行の失敗と判断する前に、報告された問題を確認してください。
実行の失敗と判断する前に、報告された問題を確認してください。

2つ目のコマンドはプロバイダーを呼び出し、ファイルを書き込みます。通常のオーケストレーションでは、
README の言語テーブルの更新、従来形式の言語フォルダーの移行、
孤立した翻訳の削除も行われる場合があります。最終差分を確認してください。 `-y` 対話形式の
プロンプトを省略しますが、ユーザーの承認範囲が拡大するわけではありません。

構造化された進捗情報には `co-op.translation.event.v1`が使用されます。 `type`, `stage_key`,
`language`, `current_path`, `completed`と `total` がある場合は、それらも読み取ってください。件数は
ステージごとに異なります。最後のイベントだけでなく、エラーと最終レビューも確認してください。
`--dry-run` イベントファイルは書き込みません。

カスタムレイアウトでは、パブリック API を使用してください。新しい
CLI の出力ディレクトリフラグに依存せずに使用できます：

```python
from co_op_translator.api import run_review, run_translation

settings = dict(
    language_codes="ko ja",
    root_dir="./docs",
    translations_dir="i18n",
    markdown=True,
)
run_translation(**settings, dry_run=True)
# After checking the preview, run these in the same environment:
run_translation(**settings, json_events_path="translation-events.ndjson")
run_translation(**settings, dry_run=True)
run_review(**settings)
```

診断によって生成された翻訳がソースファイルとして扱われる場合は、
件数を判断する前に、ファイルの検出方法と除外設定を確認してください。
レビューを通すために翻訳を削除したり、警告の種類全体を抑制したりしないでください。

既存の MCP では、 `run_translation` 同じ設定で呼び出し、
`dry_run=true`すでに承認された作業を実行するには、 `dry_run=false` と
`confirm_write=true`を確認し、 `ok`, `error`と `events`を確認してください。その後、 `run_review`
を使用してください。ツール名には、ホスト固有の名前空間が付く場合があります。

## エージェントを利用した Markdown

パブリック Python API と MCP では、同じ prepare/finish コントラクトを使用します。Python では、
別々のコマンド間で状態を共有する必要がある場合は、ジョブと翻訳済みチャンクを UTF-8 の JSON として、ソースのスキャン対象外に保存してください。
シェルプロセス間でジョブの状態をメモリ内だけに保持しないでください。
シェルプロセス間でジョブの状態をメモリ内だけに保持しないでください。

```python
from co_op_translator.api import (
    start_markdown_agent_translation,
    finish_markdown_agent_translation,
)

job = start_markdown_agent_translation(
    document=source_text,
    language_code="ko",
    source_path="docs/guide.md",
)
# Read job["chunks"]. Translate each chunk["source"] using chunk["prompt"].
# Keep every placeholder exactly as returned. Use chunk["id"] as chunk_id.
translated_chunks = [
    {"chunk_id": chunk_id, "translated_text": translated_text}
    for chunk_id, translated_text in completed_translations
]
result = finish_markdown_agent_translation(job, translated_chunks)
# Inspect result["warnings"], then use result["content"].
```

`source_text` および `completed_translations` 上記は、ホストエージェントから提供されたソースと実際の
翻訳です。自動的なプロバイダーループではありません。保存先で相対パスが変わる場合は、
保存前に呼び出し、書き換えられたコード例を確認してください： `rewrite_markdown_paths`
保存前に呼び出し、書き換えられたコード例を確認してください：

```python
from co_op_translator.api import rewrite_markdown_paths

content = rewrite_markdown_paths(
    result["content"],
    source_path="docs/guide.md",
    target_path="translations/ko/docs/guide.md",
    policy={
        "language_code": "ko",
        "root_dir": ".",
        "translations_dir": "translations",
        "translation_types": ["markdown"],
    },
)
```

MCP では、元の内容全体 `job` と翻訳済みチャンクを
`finish_markdown_agent_translation`に送信し、返された `content`.

## エージェントを利用したノートブック

代わりに `start_notebook_agent_translation(notebook, language_code, source_path)` および
`finish_notebook_agent_translation(job, translated_chunks)` を使用してください。返された Markdown セルのチャンクを翻訳します。セル ID、コード、出力、実行回数、ノートブックのメタデータは保持してください。パスが変更された場合は
セル ID、コード、出力、実行回数、ノートブックのメタデータは保持してください。パスが変更された場合は
を使用してください。 `rewrite_notebook_paths` を使用してください。
finish の結果では JSON 文字列が `result["notebook"]`に格納されます。Markdown
では `result["content"]`を使用します。 `result["warnings"]`を確認し、ノートブックの JSON を解析して、Markdown 以外のセルをソースと比較してください。
JSON を解析し、Markdown 以外のセルをソースと比較してください。

## 設定と最新のリファレンス

既存の設定を使用してください。リポジトリのバッチ処理には Azure OpenAI、OpenAI、または Anthropic の認証情報が必要です。
画像内のテキストには、さらに Azure AI Vision が必要です。上記のホストエージェントモードでは、これらのプロバイダー認証情報は使用しません。
上記のホストエージェントモードでは、これらのプロバイダー認証情報は使用しません。

- [プロバイダーの設定](https://azure.github.io/co-op-translator/configuration/)
- [Python API](https://azure.github.io/co-op-translator/api/)
- [MCP のセットアップとツール](https://azure.github.io/co-op-translator/mcp/)
- [CLI リファレンス](https://azure.github.io/co-op-translator/cli/)

動作が異なる場合は、インストール済みバージョンのヘルプとこれらのリファレンスを参照してください。
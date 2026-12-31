# 保守担当者向けガイド

このページでは、API、CLI、ドキュメントサイトがどのように連携しているかをまとめます。

## 公開 API の境界

安定版 Python API は次からエクスポートされます:

```python
co_op_translator.api
```

公開 API は、コンテンツ翻訳ヘルパー、パス書き換えヘルパー、プロジェクトのオーケストレーション、レビューに整理されています:

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

`TranslationStateProvider` はホスト型統合向けの永続化境界です。
生成された候補を承認済みのベースラインと分離しておく必要があります。これにより、
未マージの翻訳が信頼できる情報源になってしまうことを防げます。

新しい公開 API を追加するときは、次を更新してください:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- 関連する API テストを `tests/co_op_translator/`など、 `test_api.py` または `test_review_api.py`

下位レベルの `core` モジュールを、プロジェクトが直接サポートする意図がない限り、安定版 API としてドキュメント化しないでください。

## CLI エントリーポイント

このパッケージでは、次の Poetry スクリプトを定義しています:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` スクリプト名に応じてディスパッチします:

- `translate` を呼び出します `co_op_translator.cli.translate.translate_command`
- `evaluate` を呼び出します `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` を呼び出します `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` を呼び出します `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` を介さずに `__main__.py` を呼び出します `co_op_translator.mcp.server:main` を直接。

CLI オプションを追加または変更するときは、次を更新してください:

- 該当する `src/co_op_translator/cli/*.py` コマンド
- `docs/cli.md`
- 動作が変わる場合は、CLI 関連のテスト

## MCP サーバー

MCP サーバーは次に実装されています:

```python
co_op_translator.mcp.server
```

このサーバーは、下位レベルの `core` モジュールを呼び出すのではなく、意図的に公開 Python API をラップしています。この境界を維持し、MCP クライアント、Python の呼び出し元、CLI が同じ動作を共有できるようにしてください。

MCP ツールを追加または変更するときは、次を更新してください:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` 公開 API の範囲が変わる場合

リポジトリ翻訳ツールは MCP 経由でモデルから呼び出すことができ、多数のファイルを書き換える可能性があります。 `dry_run=True` をデフォルトとして維持し、 `confirm_write=True` ドライランなしでプロジェクトを翻訳する前に必須にしてください。

## 翻訳フロー

プロジェクト翻訳の大まかな流れは次のとおりです:

1. CLI 引数または API パラメーターを解析します。
2. LLM 構成を検証するには `LLMConfig`.
3. 画像翻訳が選択されている場合は、構成済みの画像プロバイダーを検証します。
4. 言語コードを正規化します。
5. 従来の言語フォルダー別名を検出します。
6. 翻訳量を見積もります。
7. 該当する場合は README の言語//
8. プロジェクト翻訳を次に委譲します `ProjectTranslator`.
9. `ProjectTranslator` ファイル処理を次に委譲します `TranslationManager`.

`TranslationManager` は、ファイル種別ごとの役割に特化したミックスインで構成されています:

- `ProjectMarkdownTranslationMixin` Markdown ファイルの読み込み、コンテンツの翻訳、パスの書き換え、メタデータ、免責事項、書き込みを処理します。
- `ProjectNotebookTranslationMixin` ノートブックファイルの読み込み、Markdown セルの翻訳、パスの書き換え、メタデータ、免責事項、書き込みを処理します。
- `ProjectImageTranslationMixin` 画像の検出、テキスト抽出、/翻訳、レンダリング済み画像の書き込み、メタデータを処理します。

下位レベルのコンテンツ API は、プロジェクトのワークフローを実行しません:

1. `translate_markdown_content` と `translate_notebook_content` は、メモリ内のコンテンツのみを翻訳します。
2. `translate_image_content` 1 枚の画像内のテキストを翻訳し、レンダリング済み画像オブジェクトを返します。
3. `rewrite_markdown_paths` と `rewrite_notebook_paths` は、明示的な後処理ヘルパーです。翻訳もプロジェクトへの書き込みも行いません。

## レビューフロー

決定論的なレビューフローは次のとおりです:

1. CLI 引数または API パラメーターを解析します。
2. 要求された言語コードを正規化します。
3. 次から 1 つ以上のレビュー対象を作成します `root_dir`, `root_dirs`、または `groups`.
4. 必要に応じて、次を使ってソースファイルを絞り込みます `--changed-from`.
5. 構造、翻訳の鮮度、Markdown の整合性、ローカルリンクと/画像パスについて決定論的なチェックを実行します。
6. テキストまたは GitHub Flavored Markdown 形式で出力します。
7. レビューエラーが見つかった場合は、失敗として終了します。

レビューフローでは API キーは不要で、ローカルチェックや任意で利用する利用者側の CI でも使用できます。このリポジトリでは、すべてのプルリクエストで `co-op-review` を自動的に実行することはありません。

## 固定バージョンの依存関係を更新する

依存関係を `pyproject.toml`で変更した後、 `poetry lock` を実行し、 `poetry-plugin-export`で両方のエクスポートを再生成します。SHA-256 ハッシュは維持してください。

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

を維持し、 `az-ai-healthcheck[vision]` と `pyjwt[crypto]` を `requirements.txt` エクスポーターが追加の名前を省略する場合は、その中に含めてください。次を実行すると、 `python -m pytest tests/test_dependency_manifests.py` バージョン、ハッシュ、追加項目をロックファイルと照合できます。

ビルド、ドキュメント、Poetry のブートストラップ環境には、それぞれ個別の `requirements-*.in` ファイルがあります。更新するには、対応する `.txt` ヘッダーに記載されたコマンドを `--upgrade`で実行してください。fuzz ジョブでは、Python 3.12 用の Linux x86-64 ホイールを `requirements-fuzz.txt`.

## ドキュメントサイト

ドキュメントサイトの設定は次のとおりです:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

この `docs/` ディレクトリが正式なドキュメントソースです。プロジェクトで別の公開ドキュメント領域を意図的に導入しない限り、このディレクトリの外に新しいエンドユーザー向けガイドを追加しないでください。

ローカルでビルドする:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

ローカルでプレビューする:

```bash
python -m mkdocs serve
```

生成されたサイトは次に書き込まれます `site/`。このディレクトリは git の対象外です。

## GitHub Pages ワークフロー

`.github/workflows/docs.yml` はプルリクエストでサイトをビルドし、次へのプッシュ時にデプロイします `main`.

このワークフローでインストールするもの:

```bash
pip install --require-hashes -r requirements-docs.txt
```

ドキュメントのワークフローでは、ドキュメント用ツールチェーンのみをインストールします。 `mkdocs.yml` を参照し、 `mkdocstrings` を `src/` に向けることで、ランタイム依存関係一式をインストールせずに、ソースツリーから公開 API ページをレンダリングできます。将来、API ドキュメントのビルド中にオプションのランタイムプロバイダーをインポートする必要が生じた場合は、 `.github/workflows/docs.yml` とこのガイドを一緒に更新してください。

## ドキュメントの品質基準

ドキュメントの変更をマージする前に、次を実行してください:

```bash
python -m mkdocs build --strict
git diff --check
```

厳格なビルドを使用し、リンク切れ、無効なナビゲーション項目、API のレンダリング問題を早期に検出できるようにしてください。
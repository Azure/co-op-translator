# AGENTS.md

## プロジェクト概要

Co-op Translator は、Markdown ファイル、Jupyter ノートブック、画像内のテキストを複数の言語に翻訳する Python のコマンドラインツールおよび GitHub Actions ワークフローです。出力を言語ごとのフォルダーに整理し、翻訳をソースコンテンツと同期させます。このプロジェクトは、Poetry で管理されるライブラリとして構成され、CLI エントリーポイントを備えています。

### アーキテクチャの概要

- CLI エントリーポイント (`translate`, `migrate-links`, `evaluate`) 翻訳、リンク移行、評価の各フローに振り分ける統合 CLI を呼び出します。
- 設定ローダーは `.env` を読み込み、LLM プロバイダーを自動検出します (Azure OpenAI または OpenAI) また、指定されている場合は、設定済みの画像翻訳プロバイダーも検出します。
- 翻訳コアは Markdown とノートブックを処理し、次の場合はビジョンパイプラインが画像からテキストを抽出します `-img` が使用されます。
- 出力は次の場所に整理されます `translations/<lang>/` テキスト用の `translated_images/` 画像用のフォルダーに分けられ、元の構造が維持されます。

### 主な技術とフレームワーク

- Python 3.11～3.14、パッケージ管理には Poetry
- CLI: `click`
- LLM/AI SDK: Azure OpenAI、OpenAI、Semantic Kernel、Microsoft Agent Framework
- ビジョン: Azure AI Vision、Document Intelligence Read、または Azure OpenAI
- HTTP とデータ: `httpx`, `pydantic`
- 画像処理: `pillow`, `opencv-python`, `matplotlib`
- ツール: `pytest`, `black`, `ruff`

## セットアップコマンド

### 前提条件

- Python 3.11～3.14
- Azure サブスクリプション (Azure AI サービスを利用する場合は任意)
- LLM 用のインターネットアクセス/Vision API (例: Azure OpenAI/OpenAI、Azure AI Vision)

### 方法 A: Poetry (推奨)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### 方法 B: pip/venv

```bash
# Create & activate virtual environment
python -m venv .venv
# Windows
.venv\\Scripts\\activate
# Linux/macOS
# source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# (Optional) Editable install for local development
pip install -e .
```

## エンドユーザー向けの使い方

### Docker (公開済みイメージ)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

注意:
- デフォルトのエントリーポイントは `translate`です。次のコマンドで上書きします `--entrypoint migrate-links` リンク移行の場合。
- 匿名で pull できるよう、GHCR パッケージの公開範囲を Public にしてください。

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### 環境設定

を作成します `.env` リポジトリのルートにファイルを置き、認証情報を指定してください/選択した言語モデルのエンドポイントと (必要に応じて) ビジョンサービスを設定します。プロバイダー固有の設定については、こちらを参照してください `docs/azure-ai-setup.md`.

### 必須の環境変数

少なくとも1つのLLMプロバイダーを設定する必要があります。画像翻訳を行うには、ビジョンプロバイダーを設定してください。

- Azure OpenAI (テキスト翻訳):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (テキスト翻訳の代替手段):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (任意)
  - `OPENAI_CHAT_MODEL_ID` (OpenAI プロバイダーを使用する場合に必須)
  - `OPENAI_BASE_URL` (任意。デフォルト値は `https://api.openai.com/v1`)

- を使用する場合は、画像翻訳プロバイダーを選択してください `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (デフォルト) Azure OpenAI 上の GPT-6.1 Terra を、認識と翻訳の両方に使用します。画像入力、JSON モード、低い推論負荷が必要です。このモードでは、個別の OCR 認証情報は指定しないでください。
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` Document Intelligence Read を選択します (`2024-11-30`)。明示的に指定した場合のみ `azure_computer_vision` 非推奨の Image Analysis を使用します。
  - `AZURE_AI_SERVICE_API_KEY` (推奨) または従来の `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

例 `.env` スニペット:

```bash
# Custom Terra deployment for image translation
AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME="<your-terra-deployment>"

# Azure OpenAI (primary option)
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<your-azure-openai>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# OpenAI (alternative option)
OPENAI_API_KEY="..."
OPENAI_ORG_ID="..."            # optional
OPENAI_CHAT_MODEL_ID="gpt-4o"   # required when using OpenAI
OPENAI_BASE_URL="https://api.openai.com/v1" # optional
```

注意:

- 利用可能な LLM プロバイダーはツールによって自動検出されます。Azure OpenAI または OpenAI のいずれかを設定してください。
- 個別の OCR には、両方が必要です `AZURE_AI_SERVICE_API_KEY` および `AZURE_AI_SERVICE_ENDPOINT`.
- 必須の変数が不足している場合、CLI は明確なエラーを表示します。

## 開発ワークフロー

- ソースコードは次の場所にあります `src/co_op_translator`、テストは次の場所にあります `tests/`.
- 主な CLI (エントリーポイント経由でインストール):

```bash
# Translate content to one or more languages (space‑separated codes)
translate -l "fr es de"

# Restrict by content type
translate -l "ja" -md            # only Markdown
translate -l "ko" -nb            # only notebooks
translate -l "zh" -md -img       # Markdown + images

# Update links in previously translated notebooks/Markdown
migrate-links -l "all" -y
```

その他の使用方法については、次を参照してください `docs/`.

## テスト手順

リポジトリのルートからテストを実行してください。一部のテストでは API 認証情報が必要になる場合があります。必要に応じて、それらのテストはスキップしてください。

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

任意のカバレッジ計測 (には次が必要です `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## コードスタイルのガイドライン

- フォーマッター: Black (で設定 `pyproject.toml`、行の長さは88)
- リンター: Ruff (で設定 `pyproject.toml`、行の長さは120)
- 型チェック: mypy (設定はあります。インストール済みの場合は有効にしてください)

コマンド:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Python ソースは次の場所に配置してください `src/`、テストは次の場所に配置してください `tests/`パッケージの名前空間内では明示的なインポートを優先してください (`co_op_translator.*`).

## ビルドとデプロイ

ビルド成果物は次の場所に公開されます `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

GitHub Actions による自動化に対応しています。以下を参照してください:

- `docs/github-actions.md`

### コンテナーイメージ (GHCR)

- 公式イメージ: `ghcr.io/azure/co-op-translator:<tag>`
- タグ: `latest` (main 上)などのセマンティックタグ `vX.Y.Z`および `sha` タグ
- マルチアーキテクチャ: `linux/amd64, linux/arm64` Buildx 経由でサポート
- Dockerfile のパターン: builder で依存関係の wheel をビルド (を使用 `build-essential` および `python3-dev`) 実行環境ではローカルの wheelhouse からインストール (`pip install --no-index --find-links=/wheels`)
- ワークフロー: `.github/workflows/docker-publish.yml` GHCR にビルドしてプッシュ

## セキュリティ上の考慮事項

- API キーとエンドポイントは次に保管してください `.env` または CI のシークレットストアに保管してください。シークレットをコミットしてはいけません。
- 画像翻訳には、選択したビジョンプロバイダーの認証情報を使用してください。
- プロバイダーのクォータを確認してください/大量の翻訳を実行する場合は、レート制限にも注意してください。

## プルリクエストのガイドライン

### 提出前に

1. **変更をテストする:**
   - 影響を受けるノートブックを最後まで実行する
   - すべてのセルがエラーなく実行されることを確認する
   - 出力が適切であることを確認する

2. **ドキュメントの更新:**
   - を更新する `README.md` 新しい概念を追加する場合
   - 複雑なコードにはノートブック内にコメントを追加する
   - Markdown セルで目的を説明する

3. **ファイルの変更:**
   - コミットしない `.env` ファイル (を使用する `.env.example`)
   - コミットしない `venv/` または `__pycache__/` ディレクトリ
   - 概念の説明に役立つ場合は、ノートブックの出力を残す
   - 一時ファイルとバックアップのノートブックを削除する (`*-backup.ipynb`)

4. **スタイルと書式:**
   - スタイルと書式のガイドラインに従う
   - を実行し `poetry run black .` および `poetry run ruff check .` スタイルと書式の問題を確認する

5. **追加する/テストと CLI のヘルプを更新する:**
   - 動作を変更する場合は、テストを追加または更新する
   - 変更内容に合わせて CLI のヘルプを更新する


### コミットメッセージとマージ方法

デフォルトでは Squash and Merge を使用します。最終的な squash コミットメッセージは、次の形式にしてください:

```bash
<type>: <description> (#<PR number>)
```

許可されているタイプ:
- `Docs` — ドキュメントの更新
- `Build` — ビルドシステム、依存関係、設定/CI
- `Core` — コア機能と新機能 (例: `src/co_op_translator/core`)

例:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

注意:
- PR タイトルにはラベルに基づいて自動的にプレフィックスが付くことがよくあります。生成されたプレフィックスが正しいことを確認してください。

### PR タイトルの形式

明確で簡潔なタイトルを使用してください。最終的な squash コミットと同じ構成にすることを推奨します:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## デバッグとトラブルシューティング

- よくある問題と解決策: `docs/troubleshooting.md`
- 対応言語と注意事項 (フォントを含む/既知の問題): `docs/supported-languages.md`
- ノートブック内のリンクに問題がある場合は、再実行してください: `migrate-links -l "all" -y`

## エージェント向けの注意事項

- 再現性のある環境には Poetry を推奨します。それ以外の場合は `requirements.txt`.
- CI で CLI を実行するときは、必要なシークレットを環境変数または `.env` 注入によって渡してください。
- モノレポで利用する場合、このリポジトリは独立したパッケージとして機能します。サブパッケージ間の調整は必要ありません。

- マルチアーキテクチャに関する指針: 次を維持してください `linux/arm64` ARM ユーザーが対象の場合 (Apple Silicon/ARM サーバー) も対象とする場合。それ以外では `linux/amd64` のみで簡潔にできます。
- コンテナーの利用を希望するユーザーには、次を案内してください `README.md` Docker Quick Start。引用符の違いを考慮し、Bash 版と PowerShell 版の両方を含めてください。
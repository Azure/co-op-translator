# 設定

Co-op Translatorには1つの言語モデルプロバイダーが必要です。画像翻訳にはさらに [画像プロバイダーが必要です](#azure-ai-vision).

設定は環境変数から読み込まれます。ローカルプロジェクトでは、環境変数を `.env` プロジェクトルートにあるファイルに設定してください

Azureリソースの設定については、 [Azure AI のセットアップ](azure-ai-setup.md).

## ローカル実行環境のセットアップ

CLIをローカルで実行する前に、仮想環境を使用してください。Co-op TranslatorはPython 3.11～3.14をサポートしています。

通常のCLIの使用では、仮想環境内に公開済みパッケージをインストールします。

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install co-op-translator
translate --help
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install co-op-translator
translate --help
```

### リポジトリの開発

リポジトリの開発では、代わりにプロジェクトルートから依存関係をインストールします。

```bash
poetry install
poetry run translate --help
```

CLIが使えるようになったら、次の設定ファイルで `.env`.

## プロバイダーの選択

このツールは、次の順序でプロバイダーを自動検出します。

1. Azure OpenAI
2. OpenAI
3. Anthropic

翻訳にはプロバイダーの認証情報が必要ですが、次のようなプレビューは例外です。 `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`、および `run_review` は決定的なメンテナンス操作であり、プロバイダーの認証情報は必要ありません。

## モデルクライアントのバックエンド

Co-op Translator 0.22.0以降、Azure OpenAI、OpenAI、Anthropicは既定でMicrosoft Agent Frameworkを使用します。通常の使用ではバックエンドの設定は不要です。

互換性のため、Semantic Kernelも一時的に利用できます。明示的に選択するには、次のように設定します。

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Semantic Kernelを使用すると、非推奨の警告が表示されます。互換性の検証結果とユーザーからのフィードバックを踏まえ、Semantic Kernelを0.23.0でオプションの依存関係に移行し、0.24.0で統合を削除する予定です。Anthropicには `agent-framework`が必要です。Anthropicで `semantic-kernel` を明示的に選択すると、構成エラーになります。無効な値は、プロバイダーを使用する翻訳機能の初期化時にエラーとなり、暗黙にフォールバックすることはありません。移行の進捗を確認し、妨げとなる問題は [GitHubのissue #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

モデルがAzure AI FoundryまたはAzure OpenAI Serviceにデプロイされている場合は、Azure OpenAIを使用します。

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

翻訳の開始前に、エンドポイント、APIキー、APIバージョン、デプロイ名を使って接続を確認します。

## OpenAI

OpenAI APIを直接呼び出す場合は、OpenAIを使用します。

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` API呼び出しには明示的なチャットモデルが必要なため、必須です。

は `OPENAI_ORG_ID` と `OPENAI_BASE_URL` 既定の設定では未設定のままにします。組織で必要な場合に限り組織IDを追加し、カスタムエンドポイントを使用する場合に限りベースURLを追加してください。オプション設定にプレースホルダー値をコピーしないでください。

## Anthropic Claude

Claude APIを直接呼び出す場合は、Anthropicを使用します。 [Anthropic APIキー](https://platform.claude.com/docs/en/get-started) を作成し、サポートされている [ClaudeモデルID](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` と `ANTHROPIC_MODEL` が必要です。 `CO_OP_TRANSLATOR_MODEL_CLIENT`を設定する必要はありません。Agent Frameworkが既定のバックエンドです。

は `ANTHROPIC_BASE_URL` Anthropic APIでは未設定のままにします。カスタムエンドポイントを使用する場合に限り設定してください。

`ANTHROPIC_MAX_TOKENS` の既定値は `8192`です。これにより、Meitei Mayekのようなトークン密度の高いスクリプトにも対応できます。モデルまたはAnthropic互換エンドポイントの出力上限がこれより低い場合は、値を下げてください。

## Azure AI Vision

画像翻訳では既定で [Azure OpenAIのGPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)が使用されます。Terraチャットデプロイメントを使用するか、別のテキストモデルを使用する場合は、次の名前のデプロイメントを使用します。 `gpt-6.1-terra`を設定して `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` カスタムデプロイメントを指定します。OCR専用のキーを設定しても既定値は変わりません。

OCRを別に使用する場合は、既存のテキストプロバイダーと併せてDocument Intelligence Readを設定します (Azure OpenAI、OpenAI、またはAnthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

従来のプロバイダーには `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`が必要です。MicrosoftはImage Analysis 4.0を **2028年9月25日**. [に廃止します。移行手順を](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

画像翻訳が選択され、 `-img`, `images=True`またはコンテンツタイプのフィルターが指定されていない場合、ツールは翻訳の開始前にVisionの設定を検証します。

## 複数の認証情報セット

設定レイヤーでは、変数名に同じインデックスの接尾辞を付けることで、複数の認証情報セットをサポートします。

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"

AZURE_OPENAI_API_KEY_2="..."
AZURE_OPENAI_ENDPOINT_2="https://<resource-2>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_2="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_2="<deployment-2>"
AZURE_OPENAI_API_VERSION_2="2024-12-01-preview"
```

各セットを完全に設定する必要があります。翻訳を続行する前に、ヘルスチェックで使用可能なセットが選択されます。

OpenAIとAnthropicも同じ接尾辞の規則をサポートしています。認証情報セット内のすべての変数で、 `OPENAI_BASE_URL_1` や `ANTHROPIC_BASE_URL_1`.

## などのオプション値も含め、同じ接尾辞を使用してください。

| コマンドまたはAPI | LLMが必要 | Visionが必要 | 備考 |
| --- | --- | --- | --- |
| `translate -md` | はい | いいえ | Markdownのみを翻訳します。 |
| `translate -nb` | はい | いいえ | ノートブックのみを翻訳します。 |
| `translate -img` | はい | はい | 画像のみを翻訳します。 |
| `translate` タイプフラグを指定しない場合 | はい | はい | 既定のモードではMarkdown、ノートブック、画像が対象です。 |
| `evaluate` | はい | いいえ | が選択されていない場合、LLMによる評価を使用します。 `--fast` が選択されています。 |
| `migrate-links` | いいえ | いいえ | プロバイダーを呼び出さずに、ローカルでリンクを移行します。 |
| `co-op-review` | いいえ | いいえ | 決定的な翻訳の構造、鮮度、Markdown、ノートブック、ローカルリンクのチェックを実行します。 |
| `run_translation(markdown=True)` | はい | いいえ | プログラムからMarkdownを翻訳します。 |
| `run_translation(images=True)` | はい | はい | プログラムから画像を翻訳します。 |
| `run_review(...)` | いいえ | いいえ | プログラムから決定的なレビューを実行します。 |

## 出力ディレクトリ

テキスト翻訳の既定の出力先：

```text
translations/<language-code>/<source-relative-path>
```

翻訳画像の既定の出力先：

```text
translated_images/<language-code>/<source-relative-path>
```

Python APIでは、これらのディレクトリを `translations_dir` および `image_dir`.
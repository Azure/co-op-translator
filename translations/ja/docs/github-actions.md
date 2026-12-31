# GitHub Actions

変更されたドキュメントをリポジトリ内で自動的に翻訳し、生成された成果物を含むプルリクエストを作成したい場合は、GitHub Actions を使用します。

まず標準の `GITHUB_TOKEN` セットアップから始めます。ポリシーで許可されている組織のリポジトリでも利用できます。次を参照してください： [GitHub App のセットアップ](#github-app-setup) 組織で App ID が必要な場合、または後続のワークフローを自動的に実行する必要がある場合。

**人手による編集:** これらのワークフローは変更されたソースファイル全体を再翻訳するため、翻訳文に加えられた編集内容が上書きされることがあります。マージ前に各 PR を確認してください。Markdown のブロック単位で承認済みの編集を保持するには、 [Python API 翻訳状態プロバイダー](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## 最初の README 翻訳 PR

まずルートにある `README.md` ファイルと対象言語を1つ用意します。このワークフローは Markdown のみを翻訳するため、Azure AI Vision は不要です。

1. コピー [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([GitHub でテンプレートを表示](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) を `.github/workflows/translate-readme.yml` 翻訳するリポジトリに追加し、そのリポジトリのデフォルトブランチにコミットします。このテンプレートは `Azure/co-op-translator@main`のルート Action を使用し、同じソース参照から CLI をインストールします。再現可能な実行のため、レビュー済みのコミットに固定してください。
2. 「 **Actions > Translate README > Run workflow**, を開き、言語を選択して、 <strong>プレビューのみ</strong> にチェックを入れたままにします。プレビューのステップでトークン推定値を確認します。プレビューではモデルプロバイダーへの呼び出し、翻訳の書き込み、PR の作成は行われません。
3. テキストプロバイダーを1つ選び、その [テキストプロバイダー](#prerequisites)のシークレットを追加して、 **GitHub Actions によるプルリクエストの作成と承認を許可する** を **Settings > Actions > General**. テンプレートではジョブに `contents: write` と `pull-requests: write` を要求します。すべてのワークフローのデフォルト権限を変更する必要はありません。組織のポリシーでこれらの権限または設定がブロックされている場合は、承認済みの [GitHub App](#github-app-setup).
4. を使ってワークフローを再度実行し、 <strong>プレビューのみ</strong> のチェックを外します。プレビュー、翻訳、 `co-op-review --readme-only`の実行を行い、翻訳とレビューが成功した場合にのみ翻訳 PR を作成または更新します。ワークフローの概要に PR へのリンクが表示されます。
5. PR の文言とファイル変更を確認し、準備ができたらマージします。ワークフローが自動的にマージすることはありません。

PR に含まれるのは `translations/<language>/README.md` と、その言語メタデータファイルのみです。ソースの README は変更されず、他のドキュメントへのリンクもソースのドキュメントを参照し続けます。PR の本文には、変更されたファイルと構造レビューの結果が記載されます。翻訳またはレビューに失敗した場合は、ワークフローの概要と失敗したステップのログを確認してください。PR は作成されません。変更がない場合、新しい PR は不要です。

**組織および CI に関する注意:** GitHub App は任意であり、組織所有のリポジトリで必須というわけではありません。 `GITHUB_TOKEN`を使用する場合、PR の作成、更新、再オープンを行うプルリクエストワークフローでは、書き込みアクセス権を持つユーザーが <strong>ワークフローの実行を承認</strong>. する必要があります。このトークンでは Push ワークフローはトリガーされません。無人で後続の CI を実行する方法については、 [GitHub App のセットアップ](#github-app-setup) および GitHub の [ワークフローのトリガールール](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## 前提条件

ワークフローを作成する前に、翻訳の実行に必要な AI サービスのシークレットを設定してください。

テキスト翻訳には、次の言語モデルプロバイダーが1つ必要です：

- Azure OpenAI： `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI： `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`（任意） `OPENAI_ORG_ID` および `OPENAI_BASE_URL`
- Anthropic： `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`（任意） `ANTHROPIC_BASE_URL`

画像翻訳では、デフォルトで GPT-6.1 Terra が使用されます。 [ワークフローをアップグレードする前に、](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) の移行手順を確認してください。 `CO_OP_TRANSLATOR_VISION_PROVIDER`を省略しているワークフローが対象です。プロバイダーを上書きするには、翻訳ステップの `env` で設定します。

- `azure_document_intelligence` では `AZURE_AI_SERVICE_API_KEY` と `AZURE_AI_SERVICE_ENDPOINT` がテキストプロバイダーとともに使用されます。
- `azure_openai` (デフォルト) では上記の Azure OpenAI シークレットが使用されます。チャットモデルとは別のカスタム Terra デプロイメントを使う場合は、 `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` を設定してください。
- `azure_computer_vision` は非推奨です。Image Analysis 4.0 は2028年9月25日に廃止されます。

詳細は [設定](configuration.md) および [Azure AI のセットアップ](azure-ai-setup.md) を参照してください。

## 標準セットアップ

README ワークフローを試した後、このセットアップを使ってリポジトリの Markdown ファイルを複数の言語に翻訳します。PR を開く前に Markdown のレビューを実行し、Azure AI Vision は必要ありません。

### ステップ1：リポジトリのシークレットを追加する

対象のリポジトリで **Settings** > **Secrets and variables** > **Actions**, を開き、ワークフローで使用するプロバイダーのシークレットを追加します。

![Actions secrets を選択](../../../docs/assets/github-actions/select-setting-action.png)

### ステップ2：ワークフローの権限を有効にする

「 **Settings** > **Actions** > **General**.

を開き、 **Workflow permissions**:

1. で **GitHub Actions によるプルリクエストの作成と承認を許可する**.
2. を有効にします。

以下のジョブでは `contents: write` と `pull-requests: write` を明示的に要求します。リポジトリのデフォルトのワークフロー権限は変更しないでください。組織のポリシーで PR の作成がブロックされている場合は、承認済みの [GitHub App](#github-app-setup).

### ステップ3：ワークフローを追加する

を作成します。 `.github/workflows/co-op-translator.yml`:

```yaml
name: Co-op Translator

on:
  push:
    branches:
      - main

jobs:
  co-op-translator:
    runs-on: ubuntu-latest
    env:
      TARGET_LANGUAGES: "es fr de"

    permissions:
      contents: write
      pull-requests: write

    steps:
      - name: Checkout repository
        uses: actions/checkout@v4
        with:
          fetch-depth: 0

      - name: Set up Python
        uses: actions/setup-python@v7
        with:
          python-version: "3.11"

      - name: Install Co-op Translator
        run: |
          python -m pip install --upgrade pip
          pip install co-op-translator

      - name: Run Co-op Translator
        env:
          PYTHONIOENCODING: utf-8
          AZURE_OPENAI_API_KEY: ${{ secrets.AZURE_OPENAI_API_KEY }}
          AZURE_OPENAI_ENDPOINT: ${{ secrets.AZURE_OPENAI_ENDPOINT }}
          AZURE_OPENAI_MODEL_NAME: ${{ secrets.AZURE_OPENAI_MODEL_NAME }}
          AZURE_OPENAI_CHAT_DEPLOYMENT_NAME: ${{ secrets.AZURE_OPENAI_CHAT_DEPLOYMENT_NAME }}
          AZURE_OPENAI_API_VERSION: ${{ secrets.AZURE_OPENAI_API_VERSION }}
          OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
          OPENAI_ORG_ID: ${{ secrets.OPENAI_ORG_ID }}
          OPENAI_CHAT_MODEL_ID: ${{ secrets.OPENAI_CHAT_MODEL_ID }}
          OPENAI_BASE_URL: ${{ secrets.OPENAI_BASE_URL }}
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
          ANTHROPIC_MODEL: ${{ secrets.ANTHROPIC_MODEL }}
          ANTHROPIC_BASE_URL: ${{ secrets.ANTHROPIC_BASE_URL }}
        run: |
          translate -l "$TARGET_LANGUAGES" -md -y

      - name: Review Markdown translations
        run: |
          python - <<'PY'
          import os
          from co_op_translator.api import run_review

          run_review(
              language_codes=os.environ["TARGET_LANGUAGES"].split(),
              markdown=True,
              notebook=False,
              output_format="github",
          )
          PY

      - name: Create Pull Request with translations
        uses: peter-evans/create-pull-request@v5
        with:
          token: ${{ secrets.GITHUB_TOKEN }}
          commit-message: "Update translations via Co-op Translator"
          title: "Update translations via Co-op Translator"
          body: |
            This PR updates translations for recent changes to the main branch.
            Markdown structure, freshness, and local links were reviewed.
            Review translation wording before merging.

            Generated by Co-op Translator.
          branch: update-translations
          base: main
          labels: translation, automated-pr
          delete-branch: true
          add-paths: |
            translations/
```

をプロジェクトで必要な言語に変更してください。レビューでは翻訳ステップと同様に、Python API を使って Markdown のみをチェックします。翻訳またはレビューでエラーが発生すると、PR 作成前にジョブが停止します。ワークフローが PR を自動的にマージすることはありません。大規模なリポジトリでは、 `TARGET_LANGUAGES` を追加してください。 `paths:` の下にフィルターを追加すると、ドキュメントが変更された場合にのみワークフローが実行されます。 `on.push` の下に追加してください。

### 任意：ノートブックと画像

ノートブックの場合は、 `-nb` を翻訳コマンドに追加し、レビューのステップで `notebook=True` を設定します。画像内のテキストを翻訳する場合は、 [プロバイダーの選択と必要なシークレット](#prerequisites) を翻訳ステップの `env`に渡し、 `-img` をコマンドに追加して、 `translated_images/` を PR ステップの `add-paths`に追加します。翻訳された画像は目視で確認してください。決定論的レビューは、画像内のテキストや言語的な正確性を保証しません。

## GitHub App のセットアップ

組織で App ID が必要な場合、または生成された PR によって後続の CI を、 `GITHUB_TOKEN` 承認ステップなしで実行する必要がある場合は、承認済みの GitHub App を使用してください。App によって組織のポリシーが回避されることはありません。インストールと権限は引き続き管理者が制御します。

### ステップ1：GitHub App を作成またはインストールする

既存の組織提供 App があればそれを使用するか、/に対する読み取り・書き込みアクセス権を持つ App を作成します。 **Contents** および **Pull requests**. に対する必要な組織の承認を得て、対象のリポジトリにインストールします。

次の情報を記録します：

- App ID
- 秘密鍵の内容

これらをリポジトリのシークレットとして保存します：

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### ステップ2：App トークンを生成する

既存のプルリクエストステップの直前に、このステップを追加します。README テンプレートでは、プレビューや翻訳失敗時に App トークンを要求しないよう、同じ成功条件を使用してください：

```yaml
      - name: Authenticate GitHub App
        id: generate_token
        if: ${{ !inputs.preview && steps.translate.outcome == 'success' && steps.review.outcome == 'success' }}
        uses: actions/create-github-app-token@v2
        with:
          app-id: ${{ secrets.GH_APP_ID }}
          private-key: ${{ secrets.GH_APP_PRIVATE_KEY }}
          permission-contents: write
          permission-pull-requests: write
```

次に、既存のプルリクエストステップの `token` 入力のみを `${{ steps.generate_token.outputs.token }}`に変更します。成功条件、ブランチ、PR 本文、および `add-paths` はそのままにしてください。デフォルトでは、トークンのスコープは現在のリポジトリに限定されます。README テンプレートではなく標準セットアップに適用する場合は、上記の `if` を省略してください。このワークフローではデフォルトの成功条件が使用されるため、トークンの作成と PR の作成は翻訳とレビューが成功した後にのみ実行されます。

インストールとトークンの権限については、公式の [create-github-app-token Action](https://github.com/actions/create-github-app-token/tree/v2) を参照してください。

## ランナーの制限

GitHub ホストランナーにはジョブの最大実行時間があります。大規模なリポジトリや対象言語が多い場合、制限時間を超える可能性があります。

大規模な翻訳処理の場合：

- 1回の実行で翻訳する言語を減らしてください。
- 次のようなコンテンツフラグを使用します： `-md`, `-nb`または `-img`.
- リポジトリのサイズやモデルの遅延によってホストランナーが不安定になる場合は、セルフホストランナーを使用してください。

## CI でのレビュー

プルリクエストで、LLM または Vision プロバイダーを呼び出さずに生成された翻訳を検証する場合は、 `co-op-review` を使用してください。

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` はベータ版の決定論的レビューコマンドです。チェック項目と出力スキーマは今後変更される可能性がありますが、ファイルへの書き込みやモデルプロバイダーの呼び出しを行わないため、CI で安全に使用できるよう設計されています。
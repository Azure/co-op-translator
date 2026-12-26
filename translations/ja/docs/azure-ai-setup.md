# Azure AI のセットアップ

このガイドでは、テキストや画像の翻訳用に Azure OpenAI を構成する方法、または別の OCR サービスを追加する方法を説明します。

## Azure Vision Image Analysis からの移行

!!! warning "Azure Vision Image Analysis 4.0 は 2028 年 9 月 25 日に廃止されます"
    Microsoft は [Image Analysis 4.0 を非推奨にしました](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis)。廃止後はリクエストが失敗します。このプロバイダーを一時的に引き続き使用するには、明示的に設定し、 `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` Azure AI Service の認証情報を保持してください。

0.25.0 以降、プロバイダーが未設定または空の場合は、 **Azure OpenAI 上の GPT-6.1 Terra**. が選択されます。別個の OCR キーが設定されていても、画像全体が構成済みの Azure OpenAI リソースに送信されます。アップグレード前に、データの取り扱い要件とデプロイを確認してください。この変更は `translate -img`、コンテンツタイプのフラグを指定せずに実行する場合、および画像を翻訳する API ワークフローに影響します。テキストのみの実行には影響しません。

プロジェクトの `.env` ファイル、または GitHub Actions の翻訳ステップの `env` で、次のいずれかを選択してください。

| プロバイダー | 設定値 `CO_OP_TRANSLATOR_VISION_PROVIDER` の値 | 確認事項 |
| --- | --- | --- |
| [Azure OpenAI 上の GPT-6.1 Terra](#translate-images-with-azure-openai) | `azure_openai` (デフォルト) | Terra のデプロイを構成してください。別個の OCR キーやエンドポイントは不要です。 |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | テキストモデルはそのまま使用してください。 `AZURE_AI_SERVICE_ENDPOINT` の背後にあるリソースが Read をサポートしていること、およびキーがそのリソースに属していることを確認してください。 |


Microsoft の [OCR 移行ガイド](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) では、代替手段として Document Intelligence が挙げられています。ワークフロー全体を切り替える前に、新しいプロバイダーで新しい画像を使ってテストしてください。既存の翻訳はキャッシュから再利用できます。

## 前提条件

- Azure サブスクリプション。
- Azure AI リソースとモデルのデプロイを作成または使用する権限。
- 選択したプロバイダーに必要な Azure リソースへのアクセス。

## Azure AI プロジェクトを作成する

1. を開きます [Azure AI Foundry](https://ai.azure.com).
2. プロジェクトを作成するか、選択します。
3. プロジェクト用の AI ハブを作成するか、選択します。
4. 作成後、プロジェクトの概要を開きます。

## Azure OpenAI モデルをデプロイする

1. プロジェクトで **Models + endpoints**.
2. を選択します **Deploy model**.
3. を選択します `gpt-6.1-terra` デフォルトの画像ワークフローには
4. を選択し、テキストには任意のモデルを選択します。
5. モデルをデプロイします。

!!! エンドポイント、デプロイ名、モデル名、API キー、API バージョンを記録します。
    note

## Azure OpenAI の API バージョンは、Azure AI Foundry に表示されるモデルのバージョンとは別のものです。デプロイでサポートされている API バージョンを選択してください。

Azure OpenAI で画像を翻訳する `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`が設定されている場合、画像にはチャットのデプロイが使用されます。別のテキストモデルを使用する場合、画像にはデフォルトで同じ Azure リソース上の、 `gpt-6.1-terra` という名前のデプロイが使われます。どちらの名前も `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` を設定して上書きできます。番号付きの認証情報セットを使う場合は、 `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`のように対応するサフィックスを付けてください。この設定はテキスト翻訳には影響しません。Co-op Translator がデプロイをプロビジョニングしたり、プロバイダーを自動的に切り替えたりすることはありません。

Azure OpenAI v1 Chat Completions エンドポイントで、画像入力、JSON オブジェクト形式の応答、低い推論負荷をサポートするデプロイを使用してください。次の例では GPT-6.1 Terra を使用しています。デプロイ名は Foundry で選択した名前に置き換えてください。

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

小規模なフォルダーを対象に `translate -l ko -img --root-dir ./sample-images --concurrency 1` を実行し、新しい画像を使ってください。既存の翻訳はソースごとにキャッシュされるため、プロバイダーを切り替えるだけでは更新されません。

- このモードでは、最初のフレーム全体が構成済みの Azure OpenAI デプロイに送信されます。別個の OCR のセットアップを省略し、 `AZURE_AI_SERVICE_*`を省略できます。標準の Azure OpenAI 構成とヘルスチェックには、API バージョンをそのまま使用してください。
- 小規模な画像プローブを含む起動時チェックの後、画像ごと、対象言語ごとに 1 回のリクエストで、元のテキスト、翻訳、矩形領域が返されます。番号付きの認証情報セットへのフォールバックにより、リクエストが追加される場合があります。各デプロイは同じ機能をサポートしている必要があります。
- レンダラーは変更されていないテキストをそのまま残します。矩形領域が欠落している、無効である、または統合されている場合や、応答が不完全な場合は、画像を保存する前に処理が失敗します。明示的に空のリストを指定すると、元の画像が保持されます。
- 公開する前に結果を確認してください。単語が正しくても、小さなラベル、回転したテキスト、折り返された文、近くのアイコンが適切に配置されない場合があります。

## 画像用の個別 OCR を構成する

画像翻訳では、テキストとピクセル座標のポリゴンを抽出し、テキストを翻訳してから、翻訳した行を元の画像にレンダリングします。画像全体を再生成するわけではありません。

個別の OCR を任意で使用する場合は、 **Document Intelligence Read** を、API バージョン `2024-11-30`で使用してください。Document Intelligence リソース、またはこの API をサポートする Foundry の/Azure AI Services リソースを使用します。 `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`を使って選択してください。OCR の認証情報には、以下の `AZURE_AI_SERVICE_*` 変数を使用します。番号付きのフォールバックセットも同様です。

ソースの PNG、JPEG、WebP 画像は、レンダラーのピクセルグリッドを変更せずに、OCR 用に PNG に正規化されます。既存のレンダラーと同様に、アニメーション画像では最初のフレームのみが翻訳されます。

Document Intelligence を選択すると、Read への直接接続が確認されます。

Azure AI プロジェクトで、Azure AI Services のキーとエンドポイントを確認します。

![Azure AI サービス情報を確認する](../../../docs/assets/find-azure-ai-info.png)

次の情報を記録します。

- Azure AI Service のエンドポイント
- Azure AI Service の API キー

## 環境変数

認証情報を `.env` ファイルまたは CI シークレットに追加します。

```bash
# Separate OCR with Document Intelligence Read
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"

# Example text provider for translating extracted lines
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

テキストモデルは引き続き構成可能です。Terra は一例であり、固定要件ではありません。Luna を使用するには、モデル変数とデプロイ変数を、利用可能な Luna デプロイに設定してください。選択したデプロイは、構造化された翻訳出力をサポートし、OCR の各行に対して 1 つずつ出力を保持する必要があります。

また、 `azure_openai` を選択したまま、同じ `AZURE_AI_SERVICE_*` 認証情報をフォールバックとして構成することもできます。Azure OpenAI から無効または途中で切れた画像応答が返された場合、Co-op Translator はその画像と言語に限って再試行し、Document Intelligence Read を使用して抽出した行を小さなバッチに分けて翻訳します。OCR の認証情報がない場合は、元の応答エラーが報告されます。

まず、画像のみの小規模な翻訳を実行してください。

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

失敗した画像は失敗として報告され、CLI は部分的な失敗を示すゼロ以外の終了コードを返します。元画像の成功したように見えるコピーに置き換えられることはなく、次回の実行時に再試行されます。認識されたテキストがない正常な画像では、元画像が保持される場合があります。成功ステータスが明示的に記録される前に作成された画像メタデータは、以前のメタデータが元画像へのフォールバック失敗を示している可能性があるため、1 回再処理されます。

Co-op Translator は、任意のフォールバック認証情報セットもサポートしています。完全なプロバイダーセットを複製し、 `_1` や `_2`などのサフィックスを付けてください。フォールバックセット内のすべての変数には、同じサフィックスを付ける必要があります。

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## 次のステップ

- 「 [構成](configuration.md) に戻り、ローカルまたは CI の環境変数を設定します。
- 翻訳コマンドについては、 [CLI リファレンス](cli.md) を参照してください。
- 翻訳プルリクエストを自動化するには、 [GitHub Actions](github-actions.md) を使用します。
# Co-op Translator

ソースが進化しても、GitHub ドキュメントの多言語版を最新の状態に保ちます。

Co-op Translator はソースの変更を検出し、古くなった翻訳を更新して、Markdown、Jupyter ノートブック、画像のリンクと構造を維持します。

**AIエージェントを使用?** 次の [Co-op Translator skill](./docs/agents.md) を使ってリポジトリのドキュメントを翻訳し、変更されたファイルを同期して、結果を確認します。複数の言語、リンクされたドキュメント、または定期的な更新に、再現可能なワークフローが必要な場合に利用してください。

Markdown とノートブックを翻訳： **Azure OpenAI、OpenAI、または Anthropic**. 画像翻訳では既定で **Azure OpenAI の GPT-6.1 Terra**. 1回のリクエストでテキストを読み取って翻訳し、既存のレンダラーが元の画像上に配置します。 [Terra を構成するか、Document Intelligence Read を選択](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Document Intelligence の認証情報が構成されている場合、Azure OpenAI の画像応答が無効であれば、その画像と言語について、OCR とテキスト翻訳を分けて再試行します。

> [!WARNING]
> **0.24.x からのアップグレード** — 画像プロバイダーを選択していない場合、画像処理では画像全体が Azure OpenAI に送信されるようになりました。アップグレード前に Terra のデプロイを構成するか、 `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` 個別の OCR 用に設定してください。以前のプロバイダーを一時的に使い続けるには、 `azure_computer_vision` を明示的に設定してください。Microsoft は、 [Image Analysis 4.0 を 2028 年 9 月 25 日に終了します](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options)。テキストのみの処理には影響しません。

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Python パッケージ](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![コンテナー：GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![ライセンス：MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![月間ダウンロード数](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[使い始める](#get-started)** · **[実際のリポジトリを見る](#see-co-op-translator-in-real-repositories)** · **[ドキュメントを読む](https://azure.github.io/co-op-translator/)**

## 結果を確認して、試してみる

Co-op Translator の使用例： **AI Agents for Beginners**: 同じ README セクションの英語版と韓国語版。

| 英語 | 韓国語 |
| --- | --- |
| [![英語版 README：はじめに](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![韓国語版 README：はじめに](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[英語のソース](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [韓国語の翻訳](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[簡単な翻訳例を試す](./docs/first-translation.md)**: 認証情報なしで2つの Markdown ファイルをプレビューして翻訳し、ソースを編集して、翻訳の差分とレビュー結果を確認できます。

CLI は変更されたファイルを更新し、変更のない翻訳はスキップします。

**翻訳を手動で編集する?** ソースが変更されると、既定の CLI および Actions ワークフローは、影響を受けるファイル全体を再翻訳するため、編集内容が上書きされることがあります。マージする前に、更新内容を確認してください。Markdown のブロック単位で承認済みの人手による編集を保持するには、オプションの [Python API 翻訳状態プロバイダー](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Python のインテグレーションでは、別の [Markdown の復元用 Azure デプロイ](./docs/api.md#configure-markdown-recovery-models).

## なぜ Co-op Translator なのか？

モデルがテキストを返しても、翻訳は完了ではありません。リポジトリ規模のドキュメントは、ソースが変更されるたびに、完全性とナビゲーションを保ち、同期されている必要があります。

| 課題 | Co-op Translator による解決方法 |
| --- | --- |
| ソースの内容は常に変化する | ソースハッシュと言語ごとのメタデータで、古くなったファイルを特定し、変更のない翻訳をスキップします。 |
| 長いドキュメントは、信頼できる1回のモデル応答に収まらない | Markdown を処理しやすいチャンクに分割し、失敗したセクションは再試行と再分割を行います。 |
| モデルによって Markdown の構造やリンク先が変更されることがある | 構造チェックとパーサーベースの保護により、Markdown の URL、コード、構造を維持します。 |
| リンクは翻訳後のリポジトリツリーに合わせる必要がある | Markdown、ノートブック、画像、README ファイルの相対リンクを、 `translations/<lang>/...`. |
| リポジトリには文章以外も含まれる | 1つのワークフローで、Markdown、Jupyter ノートブック、画像内のテキスト、リポジトリ全体のレビューを処理できます。 |

## 実際のリポジトリで Co-op Translator を見る

Co-op Translator は、レッスン、コードサンプル、リンク、ノートブック、関連アセットを組み合わせた、Microsoft のオープンソース学習リポジトリで使用されています。

| リポジトリ | 翻訳 |
| --- | --- |
| [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | [翻訳を見る](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | [翻訳を見る](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) | [翻訳を見る](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>多言語対応の Microsoft 学習リポジトリをもっと見る</summary>

- [LangChain4j for Beginners](https://github.com/microsoft/LangChain4j-for-Beginners)
- [AZD for Beginners](https://github.com/microsoft/AZD-for-beginners)
- [Edge AI for Beginners](https://github.com/microsoft/edgeai-for-beginners)
- [Building AI Agents from Zero to Production](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [MCP Server and PostgreSQL Sample - Retail Sales Analysis](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [Generative AI for Beginners using .NET](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [Generative AI for Beginners using Java](https://github.com/microsoft/generative-ai-for-beginners-java)
- [ML for Beginners](https://aka.ms/ml-beginners)
- [Data Science for Beginners](https://aka.ms/datascience-beginners)
- [AI for Beginners](https://aka.ms/ai-beginners)
- [Cybersecurity for Beginners](https://github.com/microsoft/Security-101)
- [Web Dev for Beginners](https://aka.ms/webdev-beginners)
- [IoT for Beginners](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## 使い始める

Co-op Translator をインストールして、プロバイダーの認証情報を設定せずに作業内容をプレビューします。

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

構成後、 [Azure OpenAI、OpenAI、または Anthropic の認証情報](./docs/configuration.md)、翻訳と決定論的なレビューを実行します。

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

初めて実行する場合は、まず [ワークフローを選択](./docs/workflows.md)してください。ローカル翻訳、Python による自動化、GitHub Actions、コンテナー、エージェントやエディターとの連携を比較できます。

独自の翻訳フォルダーを使うドキュメントサイトでは、
`translate -r docs --translations-dir i18n -l "ko" -md` に書き込むために
`docs/i18n/ko/`を使用します。パスの規則については、 [CLI リファレンス](./docs/cli.md#common-examples) を参照してください。

大量のテキストをまとめて処理するには、 `translate -l "ko ja" -md --concurrency 4` を使うと、最大4つのファイルと言語の翻訳を/同時に処理できます。既定値は1です。 [テキストの並行処理](./docs/cli.md#text-concurrency) の範囲と使用方法を参照してください。

まず翻訳のプルリクエストを作成しますか？ [README 翻訳の最初のプルリクエスト](./docs/github-actions.md#your-first-readme-translation-pr)に従ってください。言語を1つ選び、作業内容をプレビューしてから、マージ前に README の翻訳を生成してレビューします。画像サービスの設定は不要です。

## 仕組み

1. **計画:** リポジトリをスキャンし、言語コードを正規化して、新規または古くなったソースコンテンツを特定します。
2. **翻訳:** 構成済みのプロバイダーを使って、Markdown、ノートブックのセル、画像内のテキストを処理します。MCP ホストエージェントは Markdown とノートブックのチャンクを翻訳できます。
3. **構造を維持:** コードと URL のリンク先を保護し、翻訳後のリポジトリツリーに合わせて相対パスを書き換えます。
4. **追跡とレビュー:** 言語ごとのメタデータを保存することで、以降の実行時に変更のないファイルをスキップし、翻訳の欠落、古さ、構造の不完全さを報告します。

翻訳されたコンテンツはリポジトリに保存されるため、レビュー、バージョン管理、ソースに合わせた更新が可能です。

ソースファイルとノートブックのセルでは、SHA-256 が使われるようになりました。アップグレード時に、以前の MD5 メタデータがある翻訳は一度だけ古いものとして扱われます。有料の翻訳をまとめて実行する前に、影響を受けるファイルを `translate -l "ko" -md --dry-run` でプレビューしてください。

言語ごとのメタデータで翻訳の最新状態を追跡します。詳しくは、 [翻訳をバージョン管理されたソフトウェア成果物として管理する方法](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## インターフェイスを選択

| インターフェイス | 最適な用途 | ガイド |
| --- | --- | --- |
| CLI | ローカルリポジトリでの作業とスクリプト | [CLI リファレンス](./docs/cli.md) |
| Python API | アプリケーションとカスタム自動化 | [Python API](./docs/api.md) |
| MCP サーバー | Markdown とノートブックのチャンクをホストエージェントが翻訳するワークフローなど、エージェントやエディターとの連携 | [MCP サーバー](./docs/mcp.md) |
| GitHub Actions | CI でのリポジトリ翻訳 | [GitHub Actions](./docs/github-actions.md) |
| コンテナー | 分離された、または再現可能な CLI の実行 | [クイック実行](#container) |

### コンテナー

Bash または Zsh を使ったコンテナーのクイック実行：

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

PowerShell を使ったコンテナーのクイック実行：

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Microsoft による紹介

- **Microsoft の The Future of AI シリーズ:** [Co-op Translator でグローバルなコラボレーションを実現：Azure AI Foundry を使用して Markdown と画像の翻訳を自動化](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Microsoft で見る:** [Co-op Translator による多言語アクセシビリティの実現：Phi-3 Cookbook の事例研究](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [多言語対応を極める：Azure で Co-op Translator を使いこなす](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Microsoft で見る：Co-op Translator と Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## 事例研究とエンジニアリングの詳細解説

### 事例研究

- [Co-op Translator を使った Markdown と画像翻訳の自動化：Phi-3 Cookbook の事例研究](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [AI and ML for Beginners のカリキュラムを1日足らずで翻訳](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### エンジニアリングの詳細解説

- [ドキュメント翻訳を再考する：翻訳をバージョン管理されたソフトウェア資産として扱う](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [AI 翻訳で壊れた Markdown を修正する：本番環境のパイプラインを強化する](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## ドキュメント

- [ドキュメントサイト](https://azure.github.io/co-op-translator/)
- [ワークフローを選択](./docs/workflows.md)
- [構成](./docs/configuration.md)
- [Azure AI のセットアップ](./docs/azure-ai-setup.md)
- [CLI リファレンス](./docs/cli.md)
- [Python API](./docs/api.md)
- [MCP サーバー](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [README 言語テンプレート](./docs/readme-languages-template.md)
- [対応言語](./docs/supported-languages.md)
- [トラブルシューティング](./docs/troubleshooting.md)

### Microsoft 固有のガイド

> [!NOTE]
> Microsoft の「For Beginners」リポジトリのメンテナーのみを対象としています。

- [「その他のコース」リストを更新する](./docs/microsoft-beginners.md)

## 対応言語とクローン

Co-op Translator は50以上の言語およびロケールコードに対応しています。このセクションを展開すると、翻訳済みの README ファイルを参照し、翻訳アセットを含めずにリポジトリをクローンする方法を確認できます。

<details>
<summary>対応言語とスパースチェックアウトの手順を見る</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[アラビア語](../ar/README.md) | [ベンガル語](../bn/README.md) | [ブルガリア語](../bg/README.md) | [ビルマ語 (ミャンマー)](../my/README.md) | [中国語 (簡体字)](../zh-CN/README.md) | [中国語 (繁体字（香港）)](../zh-HK/README.md) | [中国語 (繁体字（マカオ）)](../zh-MO/README.md) | [中国語 (繁体字（台湾）)](../zh-TW/README.md) | [クロアチア語](../hr/README.md) | [チェコ語](../cs/README.md) | [デンマーク語](../da/README.md) | [オランダ語](../nl/README.md) | [エストニア語](../et/README.md) | [フィンランド語](../fi/README.md) | [フランス語](../fr/README.md) | [ドイツ語](../de/README.md) | [ギリシャ語](../el/README.md) | [ヘブライ語](../he/README.md) | [ヒンディー語](../hi/README.md) | [ハンガリー語](../hu/README.md) | [インドネシア語](../id/README.md) | [イタリア語](../it/README.md) | [日本語](./README.md) | [カンナダ語](../kn/README.md) | [クメール語](../km/README.md) | [韓国語](../ko/README.md) | [リトアニア語](../lt/README.md) | [マレー語](../ms/README.md) | [マラヤーラム語](../ml/README.md) | [マラーティー語](../mr/README.md) | [ネパール語](../ne/README.md) | [ナイジェリア・ピジン語](../pcm/README.md) | [ノルウェー語](../no/README.md) | [ペルシャ語 (ファルシー語)](../fa/README.md) | [ポーランド語](../pl/README.md) | [ポルトガル語 (ブラジル)](../pt-BR/README.md) | [ポルトガル語 (ポルトガル)](../pt-PT/README.md) | [パンジャーブ語 (グルムキー文字)](../pa/README.md) | [ルーマニア語](../ro/README.md) | [ロシア語](../ru/README.md) | [セルビア語 (キリル文字)](../sr/README.md) | [スロバキア語](../sk/README.md) | [スロベニア語](../sl/README.md) | [スペイン語](../es/README.md) | [スワヒリ語](../sw/README.md) | [スウェーデン語](../sv/README.md) | [タガログ語 (フィリピン語)](../tl/README.md) | [タミル語](../ta/README.md) | [テルグ語](../te/README.md) | [タイ語](../th/README.md) | [トルコ語](../tr/README.md) | [ウクライナ語](../uk/README.md) | [ウルドゥー語](../ur/README.md) | [ベトナム語](../vi/README.md)

> **ローカルにクローンする?**
>
> このリポジトリには50以上の言語への翻訳が含まれているため、ダウンロードサイズが大幅に増加します。翻訳を含めずにクローンするには、スパースチェックアウトを使用します。
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> これにより、ダウンロード時間を大幅に短縮しながら、コースを完了するために必要なものをすべて取得できます。
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## 貢献

対応言語があり、翻訳の問題に気づきましたか？ [コーディングなしで初めての貢献をする](./CONTRIBUTING.md#your-first-contribution-no-coding-required) 例を共有したり、提案された修正をレビューしたりして、

開発環境のセットアップ、コーディング規約、プルリクエストの手引きについては、 [CONTRIBUTING.md](./CONTRIBUTING.md) をご覧ください。

[![co-op-translator の貢献者](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## 行動規範

このプロジェクトでは、次の [Microsoft オープンソース行動規範](https://opensource.microsoft.com/codeofconduct/).
を採用しています。詳しくは、 [行動規範に関するよくある質問](https://opensource.microsoft.com/codeofconduct/faq/) をご覧いただくか、 [opencode@microsoft.com](mailto:opencode@microsoft.com) までお問い合わせください。

## 責任あるAI

Microsoftは、お客様によるAI製品の責任ある利用を支援し、学んだことを共有し、透明性に関する注記や影響評価などのツールを通じて信頼に基づくパートナーシップを築くことに取り組んでいます。これらのリソースの多くは、 [https://aka.ms/RAI](https://aka.ms/RAI).
Microsoftの責任あるAIへの取り組みは、公平性、信頼性と安全性、プライバシーとセキュリティ、包括性、透明性、説明責任というAI原則に基づいています。

このサンプルで使用されているような大規模な自然言語、画像、音声モデルは、不公平、不確実、または不快な振る舞いをする可能性があり、それによって害をもたらすことがあります。リスクと制限について理解するには、 [Azure OpenAI サービスの透明性に関する注記](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) をご確認ください。

こうしたリスクを軽減するための推奨される方法は、有害な振る舞いを検出して防止できる安全システムをアーキテクチャに組み込むことです。 [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) は、アプリケーションやサービスにおいて、ユーザー生成およびAI生成コンテンツの有害性を検出する、独立した保護レイヤーを提供します。Azure AI Content Safetyには、有害なコンテンツを検出できるテキストおよび画像APIが含まれています。また、さまざまなモダリティにわたる有害コンテンツの検出について、サンプルコードを確認、調査、実行できるインタラクティブなContent Safety Studioも用意されています。次の [クイックスタートのドキュメント](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) では、サービスへのリクエスト方法を説明します。

もう1つ考慮すべき点は、アプリケーション全体のパフォーマンスです。マルチモーダルおよびマルチモデルのアプリケーションでは、有害な出力を生成しないことも含め、システムがユーザーの期待どおりに動作することをパフォーマンスと捉えます。アプリケーション全体のパフォーマンスは、 [生成品質とリスクおよび安全性の指標](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

を使用して評価することが重要です。開発環境では、 [prompt flow SDK](https://microsoft.github.io/promptflow/index.html)を使ってAIアプリケーションを評価できます。テストデータセットまたは目標を指定すると、組み込み評価器や任意のカスタム評価器を使用して、生成AIアプリケーションの出力を定量的に測定できます。prompt flow SDKを使ってシステムを評価するには、次の [クイックスタートガイド](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk)に従ってください。評価を実行した後、 [Azure AI Studioで結果を可視化できます](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## 商標

このプロジェクトには、プロジェクト、製品、またはサービスの商標やロゴが含まれている場合があります。Microsoftの商標やロゴを使用する場合は、許可された用途に限り、
以下に従う必要があります。
[Microsoftの商標およびブランドに関するガイドライン](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
このプロジェクトの改変版でMicrosoftの商標やロゴを使用する際は、混乱を招いたり、Microsoftが後援していると誤解させたりしてはなりません。
第三者の商標やロゴを使用する場合は、それぞれの第三者のポリシーが適用されます。

## サポートを受ける

プロジェクトに問題がある場合は、 [GitHub issue](https://github.com/Azure/co-op-translator/issues)を作成してください。AIアプリケーションの構築に関する質問は、Microsoft Foundryのコミュニティチャネルをご利用ください。

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Microsoft Foundry Developer Forum](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)
# Co-op Translatorへの貢献

## 初めての貢献：コーディングは不要です

言語を知っていて、翻訳の問題に気づきましたか？Pythonのインストール、APIの設定、プロンプトの作成をしなくても貢献できます。

次の [翻訳フィードバック報告](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml) を開き、以下を共有してください。

1. どの言語をレビューしていますか？
2. 問題はどこで見つかりましたか？ドキュメントのリンクとセクションを記載してください。
3. 原文と現在の翻訳にはそれぞれ何と書かれていますか？
4. 何をどのように変更しますか？また、その理由は何ですか？確信が持てない場合は、代わりに分かりにくい点を説明してください。

他の人の提案をレビューすることもできます。意味が保たれているかを説明し、背景情報を提供し、地域や用語の違いがあれば指摘してください。まずは小さな例だけで十分です。公開されている文章の抜粋を使用し、認証情報や非公開のドキュメントを含めないでください。

特定のコースに固有の表現を修正する場合は、そのコースの貢献手順を使用してください。繰り返し発生する翻訳上の問題、構造の破損、再利用可能な言語ルールについては、ここで報告し、議論全体をコピーする代わりに関連するコースのissueへのリンクを添えてください。判断に迷う場合はその旨を伝えてください。メンテナーが対象範囲の判断を支援します。

日本語に関するコミュニティからの報告と既存の言語ルールの例については、 [言語の改善への貢献](docs/language-contributions.md) を参照してください。コードの変更を提出しなくても、例の報告やレビューは価値ある貢献です。メンテナーは、それらに基づく修正を説明する際に、報告者とレビュー担当者に謝意を示してください。

## プルリクエストに関する同意

このプロジェクトでは、貢献や提案を歓迎しています。ほとんどの貢献には、
貢献者ライセンス契約 (CLA) への同意が必要です。この契約では、貢献を使用する権利を当方に付与する権限があり、実際にその権利を付与することを宣言します。
詳細については、次を参照してください： https://cla.opensource.microsoft.com.

プルリクエストを送信すると、CLAボットがCLAの提出が必要かどうかを自動的に判断し、
PRに適切な情報を付加します (ステータスチェックやコメントなど)。ボットから
提供される指示に従ってください。この手続きは、当方のCLAを使用するすべてのリポジトリを通じて一度だけ行う必要があります。

## 開発環境のセットアップ

このプロジェクトの開発環境をセットアップするには、依存関係の管理にPoetryを使用することを推奨します。プロジェクトの依存関係は `pyproject.toml` で管理しているため、依存関係のインストールにはPoetryを使用してください。

### 仮想環境の作成

#### pipを使用する場合

```bash
python -m venv .venv
```

#### Poetryを使用する場合

Poetryは、依存関係のインストール時にプロジェクトの仮想環境を作成し、管理します。

```bash
poetry install
```

### 仮想環境の有効化

#### pipとPoetryの両方に共通

- Windows：

    ```bash
    .venv\Scripts\activate.bat
    ```

- Mac/Linux：

    ```bash
    source .venv/bin/activate
    ```

#### Poetryを使用する場合

```bash
poetry shell
```

### パッケージと必要なパッケージのインストール

#### Poetryを使用する場合 (pyproject.tomlから)

```bash
poetry install
```

### 手動テスト

PRを提出する前に、実際のドキュメントを使って翻訳機能をテストすることが重要です。

1. ルートディレクトリにテスト用ディレクトリを作成します。
    ```bash
    mkdir test_docs
    ```

2. 翻訳したいMarkdownドキュメントと画像をテスト用ディレクトリにコピーします。例：
    ```bash
    cp /path/to/your/docs/*.md test_docs/
    cp /path/to/your/images/*.png test_docs/
    ```

3. パッケージをローカルにインストールします。
    ```bash
    pip install -e .
    ```

4. テスト用ドキュメントに対してCo-op Translatorを実行します。
    ```bash
    python -m co_op_translator --language-codes ko --root-dir test_docs
    ```

5. 次の場所にある翻訳済みファイルを確認します： `test_docs/translations` および `test_docs/translated_images` 。確認項目：
   - 翻訳の品質
   - メタデータのコメントが正しいこと
   - 元のMarkdown構造が維持されていること
   - リンクと画像が正しく機能すること

この手動テストにより、実際の使用状況で変更が適切に機能することを確認できます。

### 環境変数

1. 提供されている `.env` ファイルをコピーして、ルートディレクトリに `.env.template` ファイルを作成します。
1. 案内に従って環境変数を入力します。

> [!TIP]
>
> ### その他の開発環境の選択肢
>
> プロジェクトをローカルで実行するほかに、GitHub CodespacesやVS Code Dev Containersを使用して開発環境を構築することもできます。
>
> #### GitHub Codespaces
>
> GitHub Codespacesを使用すると、追加の設定やセットアップなしでこれらのサンプルを仮想環境で実行できます。
>
> このボタンを押すと、ブラウザーでWeb版のVS Codeが開きます。
>
> 1. テンプレートを開きます (数分かかる場合があります):
>
>     [![GitHub Codespacesで開く](https://github.com/codespaces/badge.svg)](https://codespaces.new/azure/co-op-translator)
>
> #### VS Code Dev Containersを使用したローカル実行
>
> ⚠️ この方法は、Docker Desktopに少なくとも16 GBのRAMが割り当てられている場合にのみ機能します。RAMが16 GB未満の場合は、 [GitHub Codespacesを使用する](#github-codespaces) か、 [ローカルでセットアップしてください](#development-environment-setup).
>
> 関連する選択肢としてVS Code Dev Containersがあります。これは [Dev Containers拡張機能](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers):
>
> 1. Docker Desktopを起動します (まだインストールしていない場合はインストールしてください)
> 2. プロジェクトを開きます：
>
>    [![Dev Containersで開く](https://img.shields.io/static/v1?style=for-the-badge&label=Dev%20Containers&message=Open&color=blue&logo=visualstudiocode)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/azure/co-op-translator)


### コードスタイル

プロジェクト全体で一貫したコードスタイルを維持するため、Pythonコードのフォーマッターとして [Black](https://github.com/psf/black) を使用しています。Blackは、PythonコードをBlackのコードスタイルに準拠するよう自動的に整形する、妥協のないコードフォーマッターです。

次のようなパッケージの再エクスポートモジュールでは、 `__init__.py`ワイルドカードインポートではなく、明示的なインポートと明示的な `__all__` リストを優先してください。

#### 設定

Blackの設定は次のファイルに記載されています： `pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
```

#### Blackのインストール

BlackはPoetry (推奨) またはpipを使用してインストールできます。

##### Poetryを使用する場合

開発環境のセットアップ時にBlackが自動的にインストールされます。
```bash
poetry install
```

##### pipを使用する場合

pipを使用している場合は、Blackを直接インストールできます。
```bash
pip install black
```

#### Blackの使用

##### Poetryを使用する場合

1. プロジェクト内のすべてのPythonファイルを整形します。
    ```bash
    poetry run black .
    ```

2. 特定のファイルまたはディレクトリを整形します。
    ```bash
    poetry run black path/to/file_or_directory
    ```

##### pipを使用する場合

1. プロジェクト内のすべてのPythonファイルを整形します。
    ```bash
    black .
    ```

2. 特定のファイルまたはディレクトリを整形します。
    ```bash
    black path/to/file_or_directory
    ```

> [!TIP]
> 保存時にBlackでコードを自動整形するようエディターを設定することを推奨します。最近のエディターの多くは、拡張機能やプラグインを通じてこれをサポートしています。

## Co-op Translatorの実行

お使いの環境でPoetryを使用してCo-op Translatorを実行するには、次の手順に従ってください。

1. 翻訳テストを行うディレクトリに移動するか、テスト用の一時フォルダーを作成します。

2. 次のコマンドを実行します。 `-l ko` を翻訳先の言語コードに置き換えてください。 `-d` フラグはデバッグモードを示します。

    ```bash
    poetry run co-op-translator translate -l ko -d
    ```

> [!NOTE]
> コマンドを実行する前に、Poetry環境が有効になっていることを確認してください (poetry shell) 。

## 新しい言語の追加

新しい言語のサポートを追加する貢献を歓迎します。円滑なレビューのため、PRを開く前に以下の手順を完了してください。

1. フォントのマッピングに言語を追加する
   - 編集するファイル： `src/co_op_translator/fonts/font_language_mappings.yml`
   - 次の内容を含むエントリを追加します。
     - `code`：ISO形式の言語コード (例： `vi`)
     - `name`：人が読みやすい表示名
     - `font`：対象の文字体系をサポートし、 `src/co_op_translator/fonts/` に同梱されているフォント
     - `rtl`: `true` を指定し、右から左へ表記する言語でなければ次を指定します： `false`

2. 必要なフォントファイルを含める (必要な場合)
   - 新しいフォントが必要な場合は、オープンソースでの配布に適したライセンスであることを確認します。
   - フォントファイルの追加先： `src/co_op_translator/fonts/`

3. ローカルでの検証
   - 小規模なサンプルを翻訳します (必要に応じてMarkdown、画像、ノートブックを使用)
   - フォントや、該当する場合はRTLレイアウトも含め、出力が正しく表示されることを確認します。

4. ドキュメントの更新
   - 言語が次に表示されることを確認します： `docs/supported-languages.md`
   - 次のファイルを変更する `docs/readme-languages-template.md` 必要はありません。サポート対象のリストから生成されます。

5. PRを開く
   - 追加した言語と、フォントや/ライセンスに関する考慮事項を説明します。
   - 可能であれば、表示された出力のスクリーンショットを添付します。

YAMLエントリの例：

```yaml
new_lang(code):
  name: "New Language"
  font: "NotoSans-Medium.ttf"
  rtl: false
```

### 新しい言語のテスト

次のコマンドを実行して、新しい言語をテストできます。

```bash
# Create and activate a virtual environment
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
# Install the development package
pip install -e .
# Run the translation
translate -l "new_lang"
```

## メンテナー向け

### コミットメッセージとマージ戦略

プロジェクトのコミット履歴の一貫性と明確さを確保するため、 <strong>最終的なコミットメッセージ</strong> には、 **Squash and Merge** 戦略を使用する際に所定の形式を適用します。

プルリクエスト (PR) がマージされると、個々のコミットは1つのコミットにまとめられます。整理された一貫性のある履歴を維持するため、最終的なコミットメッセージは以下の形式に従ってください。

#### コミットメッセージの形式 (squash and merge用)

コミットメッセージには次の形式を使用します。

```bash
<type>: <description> (#<PR number>)
```

- **type**: コミットのカテゴリを指定します。次の種類を使用します。
  - `Docs`：ドキュメントの更新。
  - `Build`：設定ファイル、CIワークフロー、Dockerfileの更新を含む、ビルドシステムや依存関係に関連する変更。
  - `Core`：プロジェクトの中核となる機能の変更、特に次のディレクトリ内のファイルに関する変更： `src/co_op_translator/core` 。

- **description**: 変更内容の簡潔な要約。
- **PR number**: コミットに関連するプルリクエストの番号。

<strong>例</strong>:

- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

> [!NOTE]
> 現在、変更されたソースコードに適用されたラベルに基づき、 **`Docs`**, **`Core`**, および **`Build`** のプレフィックスがPRのタイトルに自動的に追加されます。正しいラベルが適用されていれば、通常はPRのタイトルを手動で更新する必要はありません。内容がすべて正しく、プレフィックスが適切に生成されていることを確認するだけで十分です。

#### マージ戦略

プルリクエストのデフォルトの戦略として **Squash and Merge** を使用します。この戦略により、個々のコミットが形式に従っていなくても、最終的なコミットメッセージが形式に従うようになります。

<strong>理由</strong>:

- 整理された直線的なプロジェクト履歴を維持できる。
- コミットメッセージの一貫性を保てる。
- 小さなコミットによるノイズを減らせる (「誤字を修正」など).

マージする際は、最終的なコミットメッセージが上記の形式に従っていることを確認してください。

**Squash and Mergeの例**
PRに次のコミットが含まれている場合：

- `fix typo`
- `update README`
- `adjust formatting`

次のように1つにまとめます：
`Docs: Improve documentation clarity and formatting (#65)`

### リリース手順

このセクションでは、メンテナーがCo-op Translatorの新しいリリースを公開する最も簡単な方法を説明します。

#### 1. バージョンを更新するファイル： `pyproject.toml`

1. 次のバージョン番号を決定します (セマンティックバージョニングに従います： `MAJOR.MINOR.PATCH`).
2. 次のファイルを編集し、 `pyproject.toml` の下にある `version` フィールドを更新します： `[tool.poetry]`.
3. バージョンのみを変更する専用のプルリクエストを開きます (自動更新されたロックファイル/メタデータファイルがある場合はそれらも含む).
4. レビュー後、 **Squash and Merge** を使用し、最終的なコミットメッセージが上記の形式に従っていることを確認します。

#### 2. GitHub Releaseを作成する

このリポジトリから初めてTrusted Publishingで公開する前に、プロジェクトのPyPI Trusted Publishingを設定し、GitHub ActionsワークフローがGitHubのOIDC IDをPyPIへのアップロードに使用できるようにします。これにより、公開ワークフローでリポジトリ単位のAPIトークンを使用する必要がなくなります。

1. GitHubリポジトリのページに移動し、次を開きます： **Releases** → **Draft a new release**.
2. 次のブランチから新しいタグを作成します (例： `v0.13.0`) 対象のブランチ： `main` 。
3. リリースタイトルを同じバージョンに設定します (例： `v0.13.0`).
4. 次をクリックします： **Generate release notes** 。変更履歴が自動的に入力されます。
5. 必要に応じてテキストを編集します (新たにサポートされた言語や重要な変更を強調する場合など).
6. リリースを公開します。
7. PyPIへの公開ワークフローが成功し、新しいパッケージがプロジェクトページに表示されることを確認します。
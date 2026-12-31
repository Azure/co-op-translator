# Python API

安定した公開 Python API は次からエクスポートされています `co_op_translator.api`。ほとんどの統合では、次のいずれかのワークフローを使用します。

| シナリオ | 次の場合に使用 | 主な API |
| --- | --- | --- |
| 個々のファイルまたはドキュメントを翻訳する | アプリケーションがソースコンテンツを読み込み、Co-op Translator に翻訳を依頼し、結果の保存先を決定します。 | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| ホストエージェントによる翻訳用にコンテンツを準備する | MCP ホストまたはアプリケーションモデルがチャンクを翻訳し、Co-op Translator が分割と再構成を処理します。 | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| リポジトリ全体を翻訳する | Python API に CLI と同様の動作をさせ、ファイルの検出、出力パス、メタデータ、クリーンアップ、書き込みを処理させたい場合。 | `run_translation` |

以下の下位レベルのモジュールの多く `core`, `config`, `review`、および `utils` は、これらの API エントリポイントが使用する実装詳細です。

MCP クライアントは、同じ公開 API を次の経由で使用します。 [MCP Server](mcp.md)。Python を直接呼び出す場合はこのページを、エージェントやエディターに Co-op Translator を公開する場合は MCP ガイドを参照してください。CLI、Python API、MCP のどれを使うか迷ったら、まず次を参照してください。 [ワークフローを選択](workflows.md).

## 初回の API 利用フロー

Python コードから Co-op Translator を呼び出す場合は、ここから始めてください。

1. 次の説明に従って LLM プロバイダーを設定します。 [設定](configuration.md)ただし、ホストエージェントによる翻訳用に Markdown またはノートブックのチャンクを準備するだけの場合は除きます。
2. アプリケーションがファイル I/O を管理するかどうかを決めます。
3. アプリケーションが個々のファイルを読み書きする場合は、コンテンツ API を使用します。
4. 次を使用します。 `run_translation` Co-op Translator に CLI のようにリポジトリを処理させる場合。
5. 次を使用します。 `run_review` 自動化で決定論的なチェックが必要な場合は、翻訳後に使用します。

| 目的 | 最初に使用する API |
| --- | --- |
| 1 つの Markdown 文字列またはファイルを翻訳する | `translate_markdown_content` |
| 1 つのノートブックペイロードを翻訳する | `translate_notebook_content` |
| 1 つの画像を翻訳する | `translate_image_content` |
| ホストエージェントに Markdown またはノートブックのチャンクを翻訳させる | `start_markdown_agent_translation` または `start_notebook_agent_translation` |
| 出力パスを選択した後に翻訳済みリンクを書き換える | `rewrite_markdown_paths` または `rewrite_notebook_paths` |
| リポジトリ全体を翻訳する | `run_translation` |
| 翻訳済みの出力をレビューする | `run_review` |

## シナリオ 1：個々のファイルまたはドキュメントを翻訳する

すでにファイル、エディターバッファー、ノートブックペイロード、MCP リクエスト、またはカスタムパイプラインの入力がある場合は、このワークフローを使用します。ファイル I/O はコード側で管理します。

1. ソースコンテンツを読み込みます。
2. コンテンツ翻訳 API を呼び出します。
3. 翻訳済みコンテンツをプロジェクトの翻訳フォルダーに書き込む場合は、必要に応じてパス書き換え API を呼び出します。
4. アプリケーションから結果を保存するか、返します。

コンテンツ翻訳 API はプロジェクトの検出を実行せず、メタデータを書き込まず、免責事項を追加せず、リンクを自動的に書き換えることもありません。

### Markdown ファイル

```python
import asyncio
from pathlib import Path

from co_op_translator.api import (
    rewrite_markdown_paths,
    translate_markdown_content,
)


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
        policy={
            "language_code": "ko",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["markdown", "images"],
        },
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

翻訳済み Markdown を Co-op Translator のプロジェクト構成に配置しない場合は、 `rewrite_markdown_paths` を省略し、翻訳済み文字列をそのまま保存します。

### ノートブックファイル

```python
import asyncio
from pathlib import Path

from co_op_translator.api import (
    rewrite_notebook_paths,
    translate_notebook_content,
)


async def main() -> None:
    source_path = Path("docs/tutorial.ipynb")
    target_path = Path("translations/ja/docs/tutorial.ipynb")

    translated_json = await translate_notebook_content(
        source_path.read_text(encoding="utf-8"),
        "ja",
        {"source_path": source_path},
    )

    rewritten_json = rewrite_notebook_paths(
        translated_json,
        source_path=source_path,
        target_path=target_path,
        policy={
            "language_code": "ja",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["notebook", "images"],
        },
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten_json, encoding="utf-8")


asyncio.run(main())
```

`translate_notebook_content` は Markdown セルを翻訳し、Markdown 以外のセルを保持します。パスの書き換えは Markdown セルにのみ適用されます。

### 画像ファイル

```python
from pathlib import Path

from co_op_translator.api import translate_image_content

source_path = Path("docs/images/hero.png")
target_path = Path("translated_images/fr/hero.png")

translated_image = translate_image_content(
    source_path,
    "fr",
    {
        "root_dir": ".",
        "fast_mode": False,
    },
)

target_path.parent.mkdir(parents=True, exist_ok=True)
translated_image.save(target_path)
```

`translate_image_content` はソース画像を読み込み、レンダリング済みの `PIL.Image.Image`を返します。翻訳済み画像のメタデータは書き込みません。

## シナリオ 2：リポジトリ全体を翻訳する

Python API に次のような動作をさせたい場合は、このワークフローを使用します。 `translate` CLI。 `run_translation` はサポート対象ファイルを検出し、選択されたコンテンツタイプを翻訳し、パスを書き換え、出力ファイルを書き込み、メタデータを更新し、クリーンアップなどの翻訳保守タスクを実行します。

`run_translation` は、プロジェクトのオーケストレーションに推奨されるエントリポイントです。 `translate_project` は、同じ動作をする互換性エイリアスとしてエクスポートされています。

現在のリポジトリ内の Markdown ファイルを韓国語と日本語に翻訳します。

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

特定のプロジェクトルートからノートブックのみを翻訳します。

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

ファイルを書き込まずに翻訳量をプレビューします。

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

エージェント実行でソース、出力、検出、コンテキストの設定を明示します。

```python
run_translation(
    language_codes="ko ja",
    source="docs",
    output="docs/i18n",
    include=["guides/**/*.md"],
    exclude=["archive/**"],
    markdown=True,
    context_file="translation-context.md",
    dry_run=True,
    plan_json_path="artifacts/translation-plan.json",
)
```

`source` および `output` は、それぞれ次のエイリアスです。 `root_dir` および `translations_dir`.
共通のパスリゾルバーは、ソース内にネストされた出力ディレクトリを自動的に除外します。コンテキスト文字列または UTF-8 のコンテキストファイルは、
必須の構文保持ルールの後、ソースコンテンツの前に挿入されます。
翻訳ステージごとにテキストファイルを並行処理します。

は正の整数である必要があり、デフォルト値は

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` です。アクティブな `1`ファイル
言語ジョブ数を制限します。対象には古い翻訳と README のみの言語も含まれます。/画像では既存の並行処理数が維持され、ルートとグループは引き続き
順次実行されます。プロバイダーのクォータに合った上限を選択してください。これは
1 分あたりのリクエスト数を制限する機能ではありません。ジョブが順不同で
完了した場合も、結果は入力の
ファイルと言語の組み合わせに関連付けられたままです。/統合向けに構造化された進行状況イベントを記録します。

イベントはバージョン管理されたスキーマ

```python
from co_op_translator.api import TranslationEvent, run_translation


def on_event(event: TranslationEvent) -> None:
    payload = event.to_dict()
    # Store payload in your job-event table or stream it to your UI.


run_translation(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    progress_callback=on_event,
)
```

を使用します。統合では、 `co-op.translation.event.v1`や
などの安定したフィールドに依存し、利用者向けの `type` コンソールテキストや `stage_key`には依存しないでください。すべてのイベントには
と `stage_label`が含まれます。型固有のフィールドには、ファイルと言語、 `schema`, `type`,
`run_id`リトライ対象ブロックと試行回数、ステージの進行状況、推定値、翻訳済みおよび失敗した件数が含まれます。イベントには、プロバイダーの認証情報、プロンプト、 `timestamp`翻訳済みドキュメントの内容は含まれません。
次の場合
が設定されていると、計画では
が使用されます。

解決済みパス、包含および除外 `plan_json_path` パターン、言語、新規・
`co-op.translation.plan.v1`古い・
最新のファイルと言語の組み合わせ、推定値、プロバイダーへのアクセスが必要かどうかを記録します。複数ルートの計画には、ルートごとのレコードを格納する/配列が含まれます。/1 回の呼び出しで複数のコンテンツルートを翻訳します。
翻訳を明示的な出力グループに書き込みます。 `plans`
各言語にネストされたサブディレクトリを含める場合は、言語ごとのプレースホルダーを使用します。

次のいずれも

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

、または

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ja",
    markdown=True,
    groups=[
        ("./course-a", "./localized/course-a"),
        ("./course-b", "./localized/course-b"),
    ],
)
```

が設定されていない場合、API は Markdown、ノートブック、画像を含む、サポート対象のすべてのタイプを翻訳します。

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    groups=[
        ("./course", "./translations/<lang>/course"),
    ],
)
```

Markdown のリカバリモデルを設定する `markdown`, `notebook`最初に設定された Azure OpenAI リソースからデプロイ名を渡し、Python 翻訳実行のプライマリモデルとリカバリモデルを選択します。 `images` プライマリデプロイがチャンクの出力チェックに 2 回失敗すると、Co-op Translator はそのチャンクに対してリカバリデプロイを 1 回使用します。翻訳処理でチャンクの先頭部分を検証できている場合は、不足部分のみを送信します。

<a id="configure-markdown-recovery-models"></a>

**この予算は、この実行内のすべてのファイルとグループに適用されます。複数の言語が指定された場合、予算は均等に分割され、余分な呼び出しはリクエスト順に割り当てられます。言語数が予算を超える場合でも、実行に予算が残っている間は各言語で 1 回の呼び出しを使用できます。**

リンクまたはコードの配置検証に失敗すると、再試行では編集可能なテキストフラグメントを翻訳し、元の Markdown に再構成してから結果を検証します。Markdown モデルのルーティングが明示されている場合、検証では各行の保護されたリンクおよびコードマーカーの元の順序が維持され、それらのマーカー外に新しい Markdown コードが追加されると拒否されます。
翻訳状態プロバイダーを使用して、人手による変更を保持する

```python
from co_op_translator.api import MarkdownModelOptions, run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    markdown_models=MarkdownModelOptions(
        primary_deployment="markdown-primary",
        recovery_deployment="markdown-recovery",
        max_recovery_calls=20,
    ),
)
```

デフォルトでは、Co-op Translator はファイル単位で処理を再開します。ソースハッシュが一致する完了済みファイルはスキップされ、失敗したファイルは次回の実行で再試行されます。Markdown ソースが古くなっている場合は、翻訳済みファイル全体が再生成されます。ブロック単位の永続的な再開状態には、現在対応していません。ホスト型統合では、任意で
を渡して、人手による
変更がないソースブロックを保持できます。
プロバイダーは、最後に受け入れられたソース
と翻訳先の組み合わせを提供し、新しい
候補を記録します。受け入れの判断は統合側の責任です。たとえば、翻訳プルリクエストのマージ後に受け入れます。
有効な受け入れ済みベースラインがある Markdown ファイルでは、Co-op Translator はトップレベルの Markdown ブロックを対応付けます。ソースに変更がないブロックは、現在の翻訳済みブロック（人による編集を含む）を再利用します。変更または追加されたソースブロックは翻訳に送信され、削除されたソースブロックは取り除かれます。対応付けが曖昧な場合、翻訳先の構造が変更された場合、ブロック翻訳が無効な場合、またはベースラインがない場合、Co-op Translator は安全に既存のファイル全体の翻訳処理にフォールバックします。

この API はドキュメントの翻訳状態を保存するものであり、ドキュメント間で共有されるフレーズまたはセグメントの翻訳メモリではありません。現在は Markdown プロジェクトの翻訳に適用されます。ノートブックと画像の動作は変わりません。
を渡すと、引き続き全体が再生成されます。
1 つ以上のファイルを翻訳できない場合、
は、プロジェクトワークフローの完了後に
を発生させます。出力が欠けているのに実行が成功したと報告することはありません。

### と

フィールドには部分的な結果が記述されます。統合側では、失敗したファイルについて、以前に受け入れられた翻訳状態を保持してください。
翻訳済み出力をレビューする
は、LLM または Vision の認証情報なしで決定論的な翻訳チェックを実行します。
ベータ版
はベータ版の決定論的レビュー API です。モデルプロバイダーを呼び出したりファイルを書き込んだりはしませんが、チェックや問題スキーマは変更される場合があります。 `TranslationStateProvider` README のみを翻訳した後、レビューにも同じ範囲を使用します。
各設定済みソースルート内の

のみをレビューし、カスタムの/および出力ディレクトリも対象に含めます。その他のドキュメントとネストされた
README は除外されます。ソース README がない場合は
が発生し、失敗した

```python
from pathlib import Path

from co_op_translator.api import (
    TranslationBaseline,
    TranslationUpdate,
    run_translation,
)


class DatabaseTranslationState:
    def load_baseline(
        self,
        *,
        source_path: Path,
        translation_path: Path,
        language_code: str,
    ) -> TranslationBaseline | None:
        row = load_accepted_translation(
            source_path=source_path,
            translation_path=translation_path,
            language_code=language_code,
        )
        if row is None:
            return None
        return TranslationBaseline(
            source_text=row.source_text,
            target_text=row.target_text,
            revision=row.accepted_revision,
        )

    def record_candidate(
        self,
        *,
        source_path: Path,
        translation_path: Path,
        language_code: str,
        source_text: str,
        target_text: str,
        update: TranslationUpdate,
    ) -> None:
        save_translation_candidate(
            source_path=source_path,
            translation_path=translation_path,
            language_code=language_code,
            source_text=source_text,
            target_text=target_text,
            mode=update.mode,
            fallback_reason=update.fallback_reason,
        )


run_translation(
    language_codes="ko",
    root_dir="./course",
    markdown=True,
    translation_state_provider=DatabaseTranslationState(),
)
```

翻訳チェックでは
が発生します。
ベース参照と比較して変更されたファイルのみをレビューし、GitHub Flavored Markdown 形式で出力します。
コピーしてすぐに使える API の例
ファイルを書き込まずに Markdown コンテンツを翻訳します。
Markdown 翻訳では、フェンス付き、インデント付き、インラインのコード、HTTP
S

URL、
GitHub のフラグメント宛先、Markdown リンクと画像の宛先、HTML 属性を保護してから、テキストをモデルに送信します。表示されるリンク
ラベル、HTML テキスト、周囲の文章は翻訳可能なままです。環境変数名、シェルコマンド、ファイルパス、プログラミング識別子はコード `update=True`
範囲内に記述するか、次を使用して保持ルールを明示します。

または `run_translation` Markdown リンクを翻訳して書き換えます。
`PartialTranslationError` Python からリポジトリを翻訳します。
複数のルートを翻訳します。 `translated`, `failed`,
用語集の用語を保持します。 `errors` 公開エントリポイント
.api.

## .api.

`run_review` .api.

!!! .api.
    `run_review` .api.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

.api.

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` .api. `README.md` .api.
.api. `groups` .api.MarkdownTranslationOptions
.api.NotebookTranslationOptions `ValueError`.api.ImageTranslationOptions
.api.TranslationBaseline `RuntimeError`.

.api.TranslationStateProvider

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    changed_from="origin/main",
    output_format="github",
)
```

## .api.TranslationUpdate

.api.

```python
import asyncio

from co_op_translator.api import translate_markdown_content


async def main() -> None:
    translated = await translate_markdown_content(
        "# Hello\n\nWelcome to the course.",
        "ko",
    )
    print(translated)


asyncio.run(main())
```

.api.(.api.) コンテンツ翻訳 API
コンテンツ翻訳 API は、エディター拡張機能、MCP ツール、ノートブックプロセッサー、カスタムパイプラインなど、すでにメモリ上にコンテンツを持っている統合向けです。
`href`/`src` 関数
入力
出力
ファイル I `context` O
`context_file`.

注記

```python
import asyncio

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


async def main() -> None:
    translated = await translate_markdown_content(
        "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
        "ko",
        {"source_path": "docs/guide.md"},
    )
    rewritten = rewrite_markdown_paths(
        translated,
        source_path="docs/guide.md",
        target_path="translations/ko/docs/guide.md",
        policy={
            "language_code": "ko",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["markdown", "images"],
        },
    )
    print(rewritten)


asyncio.run(main())
```

Markdown

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

Markdown

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=[
        "./docs",
        "./labs",
    ],
)
```

いいえ

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    markdown=True,
    glossaries=[
        "Co-op Translator",
        "Azure AI Foundry",
        "GitHub Actions",
    ],
)
```

## 非同期。Markdown コンテンツのみを翻訳します。リンクの書き換え、メタデータの書き込み、免責事項の追加は行いません。

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    finish_markdown_agent_translation,
    finish_notebook_agent_translation,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    start_markdown_agent_translation,
    start_notebook_agent_translation,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

::: co_op_translatorノートブック JSONtranslate_markdown_content

::: co_op_translatorまたはtranslate_notebook_content

::: co_op_translatorノートブック JSONtranslate_image_content

::: co_op_translatorいいえstart_markdown_agent_translation

::: co_op_translator非同期。Markdown セルを翻訳し、Markdown 以外のセルを保持します。リンクの書き換え、メタデータの書き込み、免責事項の追加は行いません。.finish_markdown_agent_translation

::: co_op_translatorxstart_notebook_agent_translation

::: co_op_translatorxfinish_notebook_agent_translation

::: co_op_translatorxrewrite_markdown_paths

::: co_op_translatorxrewrite_notebook_paths

::: co_op_translatorx

::: co_op_translatorx

::: co_op_translatorx

::: co_op_translatorx

::: co_op_translatorx

::: co_op_translatorx

::: co_op_translatorxrun_translation

::: co_op_translatorxtranslate_project

::: co_op_translatorxrun_review

## x

x

| x | x | x | x/x | x |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | x `str` | x `str` | x | x |
| `translate_notebook_content` | x `str` x `dict` | x `str` | x | x |
| `translate_image_content` | 画像パス | `PIL.Image.Image` | ソース画像のみを読み取る | 同期処理です。画像内のテキストを抽出して翻訳し、レンダリング済み画像を返します。翻訳済み画像のメタデータは保存しません。 |

`translate_markdown_content` および `translate_notebook_content` オプションの `source_path` をオプションで受け取ります。パスは翻訳時のコンテキストとして渡されます。翻訳後にプロジェクト固有のパス書き換えを行う責任は、呼び出し元にあります。

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

同じオプションは辞書として渡すこともできます。

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## エージェント支援型翻訳 API

エージェント支援型 API は、Co-op Translator から設定済みの LLM プロバイダーを呼び出しません。ホストエージェントが翻訳できるように Markdown またはノートブックのチャンクを準備し、その後、翻訳済みチャンクから最終コンテンツを再構築します。

| 関数 | 目的 |
| --- | --- |
| `start_markdown_agent_translation` | チャンク、プロンプト、再構築状態を含む、自己完結型の Markdown ジョブを返します。 |
| `finish_markdown_agent_translation` | ジョブとホストエージェントが翻訳したチャンクから Markdown を再構築します。 |
| `start_notebook_agent_translation` | ホストエージェントによる翻訳用に、Markdown セルのチャンクを含むノートブックジョブを返します。 |
| `finish_notebook_agent_translation` | コードセル、出力、メタデータを保持したまま、ノートブック JSON を再構築します。 |

このワークフローは主に MCP ホストを対象としています。Co-op Translator にプロバイダー呼び出しを管理させて本番リポジトリを翻訳する場合は、 `translate_markdown_content`, `translate_notebook_content`を使用するか、 `run_translation`.

## パス書き換え API

パス書き換え API は翻訳を行いません。呼び出し元がソースパス、翻訳先パス、プロジェクトのレイアウトを把握した後に、リンクとフロントマターのパスを更新します。

| 関数 | 対象範囲 | 備考 |
| --- | --- | --- |
| `rewrite_markdown_paths` | Markdown 本文とフロントマター | 翻訳先に合わせて、Markdown のリンクと対応しているフロントマターのパスフィールドを書き換えます。 |
| `rewrite_notebook_paths` | ノートブック JSON 内の Markdown セル | 各 Markdown セルに Markdown のパス書き換えを適用し、Markdown 以外のセルは変更しません。 |

この `policy` 引数には、次のフィールドを含む辞書を指定できます。

| フィールド | 必須 | 目的 |
| --- | --- | --- |
| `language_code` | はい | などの対象言語コード `"ko"` または `"pt-BR"`. |
| `root_dir` | いいえ | ソースプロジェクトのルート。既定値は `"."`. |
| `translations_dir` | いいえ | テキスト翻訳の出力ディレクトリ。既定値は `translations` の下の `root_dir`. |
| `translated_images_dir` | いいえ | 翻訳済み画像の出力ディレクトリ。既定値は `translated_images` の下の `root_dir`. |
| `translation_types` | いいえ | 有効にする翻訳タイプ。既定値は Markdown、ノートブック、画像です。 |
| `lang_subdir` | いいえ | 各言語フォルダー内の任意のサブディレクトリ。 |

## プロジェクト翻訳パラメーター

| パラメーター | 型 | 既定値 | 目的 |
| --- | --- | --- | --- |
| `language_codes` | `str` | 必須 | などの、スペース区切りの対象言語コード `"ko ja fr"`または `"all"`。別名コードは正規の BCP 47 値に正規化されます。 |
| `root_dir` | `str` | `"."` | 単一の翻訳対象のプロジェクトルート。 `root_dirs` または `groups` が指定されている場合は無視されます。 |
| `source` | `str \| Path \| None` | `None` | 単一の翻訳対象に対する `root_dir` の別名。 |
| `update` | `bool` | `False` | 選択した言語の既存の翻訳を削除して再作成します。 |
| `images` | `bool` | `False` | 画像翻訳を含めます。 [設定済みプロバイダー](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Markdown 翻訳を含めます。 |
| `notebook` | `bool` | `False` | Jupyter ノートブックの翻訳を含めます。 |
| `debug` | `bool` | `False` | デバッグログを有効にします。 |
| `save_logs` | `bool` | `False` | DEBUG レベルのログファイルをルートの `logs/` ディレクトリに保存します。 |
| `yes` | `bool` | `True` | プログラム実行および CI で使用する場合に、確認プロンプトに自動で同意します。 |
| `add_disclaimer` | `bool` | `False` | 翻訳済みの Markdown とノートブックに、機械翻訳の免責事項を追加します。 |
| `translations_dir` | `str \| None` | `None` | カスタムのテキスト翻訳出力ディレクトリ。相対パスは各ルートを基準に解決されます。 |
| `output` | `str \| Path \| None` | `None` | の別名。 `translations_dir`. |
| `image_dir` | `str \| None` | `None` | 翻訳済み画像のカスタム出力ディレクトリ。相対パスは各ルートを基準に解決されます。 |
| `root_dirs` | `Iterable[str] \| None` | `None` | 同じ出力設定を共有する複数のルート。 |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | 明示的な `(root_dir, translations_dir)` のペア。 `root_dirs`. |
| `repo_url` | `str \| None` | `None` | README の言語テーブルの案内をレンダリングする際に使用するリポジトリ URL。 |
| `glossaries` | `Iterable[str] \| None` | `None` | 翻訳中に保持する用語集の用語。重複および空白の用語は正規化されます。 |
| `dry_run` | `bool` | `False` | ファイルを書き込まずに翻訳量を見積もり、移行動作をプレビューします。 |
| `concurrency` | `int` | `1` | 各ステージ内で同時に処理するテキストファイルの/言語翻訳数。正の整数である必要があります。画像の並列処理数は変更しません。 |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Markdown チャンクの復旧用の、任意の Azure デプロイ名と実行全体の予算。 |
| `include` | `Iterable[str] \| None` | `None` | 指定された glob パターンのいずれかに一致するソースパスを含めます。 |
| `exclude` | `Iterable[str] \| None` | `None` | 指定された glob パターンに一致するソースパスを除外します。ソース内にある場合、解決後の出力ツリーは常に除外されます。 |
| `context` | `str \| None` | `None` | 必須の構文規則の後に適用される用語およびスタイルの指針。 |
| `context_file` | `str \| Path \| None` | `None` | 翻訳コンテキストを含む UTF-8 ファイル。 `context` も設定されている場合、ファイルの内容はその後に追加されます。 |
| `progress_callback` | `Callable \| None` | `None` | を受け取る `co-op.translation.event.v1` オブジェクト。 |
| `json_events_path` | `str \| Path \| None` | `None` | 進捗イベントを NDJSON として書き込みます。ドライラン中は無効です。 |
| `plan_json_path` | `str \| Path \| None` | `None` | を含む `co-op.translation.plan.v1` プランを書き込みます。ドライラン中も対象です。 |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | 増分 Markdown 更新用の、任意の承認済みベースラインおよび候補永続化アダプター。省略すると、既存のファイル全体を処理する動作が維持されます。 |

## レビューのパラメーター

`run_review` 意図的に `run_translation` のシグネチャを可能な限り踏襲しているため、自動化では分岐を最小限に抑えて翻訳ワークフローとレビューワークフローを切り替えられます。

| パラメーター | 型 | 既定値 | 目的 |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | レビュー対象の言語フォルダー。スペース区切り文字列とイテラブルを受け付けます。 `"all"` は、検出されたすべての翻訳言語をレビューします。 |
| `root_dir` | `str` | `"."` | 単一のレビュー対象のプロジェクトルート。 `root_dirs` または `groups` が指定されている場合は無視されます。 |
| `markdown` | `bool` | `False` | Markdown および MDX のソースファイルを含めます。 |
| `notebook` | `bool` | `False` | Jupyter ノートブックのソースファイルを含めます。 |
| `images` | `bool` | `False` | 翻訳オプションとの互換性のために予約されています。画像へのリンク参照は Markdown から検査されます。 |
| `translations_dir` | `str \| None` | `None` | カスタムのテキスト翻訳出力ディレクトリ。相対パスは各ルートを基準に解決されます。 |
| `include` | `Iterable[str] \| None` | `None` | 指定された glob パターンのいずれかに一致するソースパスを含めます。 |
| `exclude` | `Iterable[str] \| None` | `None` | 指定された glob パターンに一致するソースパスを除外します。入れ子になった出力ツリーは自動的に除外されます。 |
| `root_dirs` | `Iterable[str] \| None` | `None` | 同じ出力設定を共有する複数のルート。 |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | 明示的な `(root_dir, translations_dir)` のペア。 `root_dirs`. |
| `changed_from` | `str \| None` | `None` | 変更されたソースファイルにレビュー対象を限定するために使用する Git ref。 |
| `readme_only` | `bool` | `False` | 各ソースルートの下にある `README.md` のみをレビューします。ソース README がない場合は `ValueError`. |
| `output_format` | `str` | `"text"` | レビュー出力形式。使用できる値は `"text"`, `"github"`および `"json"`. |
| `fail_on_warnings` | `bool` | `False` | エラーに加えて警告も失敗として扱います。 |
| `debug` | `bool` | `False` | デバッグログを有効にします。 |
| `save_logs` | `bool` | `False` | DEBUG レベルのログファイルをルートの `logs/` ディレクトリに保存します。 |

次のいずれも `markdown`, `notebook`または `images` 設定されていない場合、API は Markdown、ノートブック、および該当する場合は画像リンク参照をレビューします。レビューでは LLM プロバイダーを呼び出さず、API キーも必要ありません。

JSON レビュー出力では `co-op.translation.verification.v1`を使用します。次の項目を報告します。
解決されたソースファイルと言語、ステータスと問題の件数、
ソースの鮮度、Markdown の構造、見かけ上の完全性、保護対象の
リテラル、リンクに関する真偽値、および構造化された問題レコード。欠落ブロック、
重複ブロック、未翻訳と思われる文章の検出には、決定論的なヒューリスティックを使用します。
これらのチェックは、損傷や欠落の可能性を示すものであり、
翻訳の正確さや文体の品質を評価するものではありません。

## 設定要件

プロバイダーを利用する翻訳 API では、翻訳前にプロバイダーの設定が必要です。

- Markdown とノートブックの翻訳には LLM プロバイダーが必要です。Azure OpenAI、OpenAI、または Anthropic を設定してください。
- 画像翻訳では、 [設定済みの画像プロバイダー](configuration.md#azure-ai-vision).
- `run_translation` が、プロジェクト翻訳の開始前に軽量な接続チェックを実行します。
- エージェント支援型の `start_*_agent_translation` および `finish_*_agent_translation` API は Co-op Translator の LLM プロバイダーを呼び出しません。準備されたチャンクは、ホストアプリケーションまたは MCP エージェントが翻訳します。
- `rewrite_markdown_paths`, `rewrite_notebook_paths`および `run_review` は決定論的に動作し、プロバイダーの認証情報を必要としません。

必須の Azure OpenAI 変数:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

必須の OpenAI 変数:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

必須の Anthropic 変数:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` および `ANTHROPIC_MAX_TOKENS` は任意です。Co-op Translator 0.22.0 以降では、Microsoft Agent Framework がすべてのプロバイダーの既定のモデルクライアントです。Semantic Kernel も一時的に選択できますが、 `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`を指定すると非推奨の警告が表示されます。段階的な削除計画については、 [設定](configuration.md#model-client-backend) をご覧ください。

画像の既定値は [Azure OpenAI の GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)です。代わりに個別の OCR を使用する場合は、次のように Document Intelligence Read を設定してください。

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` 決定論的であり、LLMやAzure AI Visionの設定は必要ありません。

## 動作に関する注意事項

- コンテンツ翻訳APIでは、翻訳とプロジェクトパスの書き換えは別々に行います。呼び出してください `rewrite_markdown_paths` または `rewrite_notebook_paths` 翻訳されたコンテンツ内のプロジェクト相対リンクを対象の場所に合わせて調整する必要がある場合は、明示的に呼び出してください。
- プロジェクトオーケストレーションAPIは、ファイルの検出、書き込み、パスの書き換え、メタデータ、クリーンアップ、任意の免責事項など、コンテンツ翻訳にプロジェクト固有の動作を追加します。
- `run_translation` CLIと同じRichベースのレポーターを使って、進捗と見積もりの概要を表示します。非対話型の出力はプレーンテキストにフォールバックします。
- `dry_run=True` READMEの仮想的な更新を使って見積もりを計算しますが、READMEや翻訳ファイルは書き込みません。
- `groups` は順次処理されます。作業開始前に、集計された見積もりが1つ表示されます。
- 画像翻訳が選択されている場合、Visionの設定が不足していると翻訳開始前にエラーが発生します。
- 既存のエイリアスベースの言語フォルダーが検出され、実行の一環として正規の言語フォルダー名に移行できます。
- `run_review` では、翻訳済みファイルの欠落、翻訳メタデータの欠落または古さ、Markdownのフロントマターの不正、/コードフェンスの不正、翻訳済みノートブックJSONの無効をエラーとします。
- `run_review` ローカルのMarkdownリンクや画像リンクの参照先が見つからない場合、デフォルトでは警告として報告します。

## 内部呼び出し経路

APIは、CLIと同じコア実装に処理を委譲します。

翻訳：

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`、または `translate_image_content` メモリ内での翻訳。
2. `co_op_translator.api.translation.rewrite_markdown_paths` または `rewrite_notebook_paths` 明示的なパスの後処理。
3. `co_op_translator.api.translation.run_translation` プロジェクト全体のオーケストレーション。
4. `co_op_translator.config.Config`, `LLMConfig`、および `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Markdown、ノートブック、画像向けの、用途を絞ったプロジェクト翻訳ミックスイン。
8. 配下のMarkdown、ノートブック、テキスト、画像の翻訳機能 `co_op_translator.core`.

レビュー：

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. 配下の決定論的なチェック `co_op_translator.review.checks`

以下のクラスはメンテナーにとって有用ですが、パッケージレベルの安定したAPIとしてはエクスポートされません。

| クラス | モジュール | 役割 |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | プロジェクトレベルの翻訳、ディレクトリ管理、言語ごとのメタデータ正規化を調整し、Markdown、ノートブック、画像の各翻訳機能に処理を委譲します。 |
| `TranslationManager` | `co_op_translator.core.project.translation` | Markdown、ノートブック、画像、古い項目の検出、翻訳メタデータの更新について、非同期のファイル処理を実行します。 |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Markdownファイルの読み取り、コンテンツ翻訳、パスの書き換え、メタデータ、免責事項、書き込みを調整します。 |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | ノートブックファイルの読み取り、Markdownセルの翻訳、パスの書き換え、メタデータ、免責事項、書き込みを調整します。 |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | ソース画像の検出、画像翻訳、出力パス、メタデータ、書き込みを調整します。 |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | 翻訳済みのMarkdownペアを見つけ、翻訳品質を評価し、信頼度の低い箇所を修正するワークフロー向けに信頼度メタデータを読み取ります。 |
| `ReviewRunner` | `co_op_translator.review.runner` | ソースファイル、対象言語、設定された翻訳ルートを対象とする決定論的なレビューチェックを調整します。 |
| `ReviewTarget` | `co_op_translator.review.targets` | ソースルートと、そのルートに対してレビューされる翻訳出力ディレクトリを記述します。 |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | 従来のエイリアス言語フォルダーを検出し、正規のBCP 47フォルダーへの移行計画を準備します。 |
| `Config` | `co_op_translator.config.base_config` | 読み込み `.env` ファイルを読み込み、必須のLLMプロバイダーと任意のVisionプロバイダーが設定されているか確認します。 |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Azure OpenAI、OpenAI、Anthropicを自動検出し、必須の環境変数を検証して、プロバイダーの接続確認を実行します。 |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | 選択された画像プロバイダーを検出し、画像翻訳の接続確認を実行します。 |
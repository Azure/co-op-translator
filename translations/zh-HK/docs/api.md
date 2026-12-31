# Python API

穩定的公開 Python API 會從 `co_op_translator.api`匯出。大部分整合會採用以下其中一種工作流程：

| 情境 | 適用情況 | 主要 API |
| --- | --- | --- |
| 翻譯個別檔案或文件 | 應用程式會讀取來源內容、呼叫 Co-op Translator 進行翻譯，並自行決定將結果儲存在哪裏。 | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| 準備內容以供主機代理翻譯 | MCP 主機或應用程式模型會翻譯各個區塊，而 Co-op Translator 則負責分塊及重組。 | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| 翻譯整個儲存庫 | 你希望 Python API 的行為與 CLI 相同，並負責探索、輸出路徑、中繼資料、清理及寫入作業。 | `run_translation` |

大部分較低層的模組（位於 `core`, `config`, `review`之下，而 `utils` 則是這些 API 進入點所使用的實作細節。

MCP 用戶端會透過 [MCP Server](mcp.md)使用相同的公開 API。直接從 Python 呼叫時請參閱本頁；若要向代理或編輯器提供 Co-op Translator，請參閱 MCP 指南。如果你正在考慮使用 CLI、Python API 還是 MCP，請先參閱 [選擇工作流程](workflows.md).

## 首次使用 API 的流程

如果你要從 Python 程式碼呼叫 Co-op Translator，請從這裏開始：

1. 按照 [設定](configuration.md)中的說明設定 LLM 供應商；如果你只是在準備 Markdown 或 notebook 區塊，以供主機代理翻譯，則無需設定。
2. 決定應用程式是否負責檔案 I/O。
3. 如果應用程式會讀取及寫入個別檔案，請使用內容 API。
4. 如果 `run_translation` 應像 CLI 一樣處理儲存庫，請使用。
5. 翻譯後如果需要在自動化流程中執行確定性檢查，請使用 `run_review` 。

| 目標 | 建議使用的 API |
| --- | --- |
| 翻譯一段 Markdown 字串或一個檔案 | `translate_markdown_content` |
| 翻譯一份 notebook 資料 | `translate_notebook_content` |
| 翻譯一張圖片 | `translate_image_content` |
| 讓主機代理翻譯 Markdown 或 notebook 區塊 | `start_markdown_agent_translation` 或 `start_notebook_agent_translation` |
| 選定輸出路徑後重寫已翻譯的連結 | `rewrite_markdown_paths` 或 `rewrite_notebook_paths` |
| 翻譯整個儲存庫 | `run_translation` |
| 檢查已翻譯的輸出 | `run_review` |

## 情境 1：翻譯個別檔案或文件

如果你已有檔案、編輯器緩衝區、notebook 資料、MCP 請求或自訂管道輸入，請使用此工作流程。檔案 I/O 由你的程式碼負責：

1. 讀取來源內容。
2. 呼叫內容翻譯 API。
3. 如果要將已翻譯的內容寫入專案翻譯資料夾，可選擇呼叫路徑重寫 API。
4. 由你的應用程式儲存或傳回結果。

內容翻譯 API 不會執行專案探索、不會寫入中繼資料、不會附加免責聲明，也不會自動重寫連結。

### Markdown 檔案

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

如果已翻譯的 Markdown 不會存放在 Co-op Translator 專案版面配置中，請略過 `rewrite_markdown_paths` ，並直接儲存已翻譯的字串。

### Notebook 檔案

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

`translate_notebook_content` 會翻譯 Markdown 儲存格並保留非 Markdown 儲存格。路徑重寫只會套用至 Markdown 儲存格。

### 圖片檔案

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

`translate_image_content` 會讀取來源圖片並傳回已轉譯的 `PIL.Image.Image`。它不會寫入已翻譯圖片的中繼資料。

## 情境 2：翻譯整個儲存庫

如果你希望 Python API 的行為與 `translate` CLI 相同，請使用此工作流程。 `run_translation` 會探索支援的檔案、翻譯選取的內容類型、重寫路徑、寫入輸出檔案、更新中繼資料，並執行清理等翻譯維護工作。

`run_translation` 是建議使用的專案協調進入點。 `translate_project` 則以相同的行為匯出，作為相容性別名。

將目前儲存庫中的 Markdown 檔案翻譯成韓文和日文：

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

只翻譯特定專案根目錄中的 notebook：

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

預覽翻譯量，而不寫入檔案：

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

為代理執行指定來源、輸出、探索及內容設定：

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

`source` 和 `output` 是 `root_dir` 和 `translations_dir`.
共用的路徑解析器會自動排除巢狀於來源目錄內的輸出目錄。內容字串或 UTF-8 內容檔案會插入在
強制語法保留規則之後、來源內容之前。
。

在每個翻譯階段內並行翻譯文字檔案：

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` 必須是正整數，預設值為 `1`。它會限制正在執行的
檔案/語言工作數目，包括過時的翻譯及只翻譯 README 的語言。
圖片會維持原有的並行設定，而根目錄和群組仍會依序執行。請選擇符合供應商配額的上限；這並不是每分鐘請求數的速率限制器。工作即使以不同次序完成，結果仍會與其輸入
相互對應。
。
檔案/語言組合。

為整合記錄結構化進度事件：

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

事件採用版本化結構描述 `co-op.translation.event.v1`。整合應
依賴 `type` 及 `stage_key`等穩定欄位，而非面向使用者的
主控台文字或 `stage_label`。每個事件都包含 `schema`, `type`,
`run_id`及 `timestamp`；各類型專屬欄位則包括檔案和語言、
重試區塊和嘗試次數、階段進度、預估值，以及最後已翻譯和失敗的數量。事件不會包含供應商憑證、提示或
已翻譯文件的內容。
。

當 `plan_json_path` 設為
`co-op.translation.plan.v1`時，計劃會使用
。它會記錄解析後的路徑、包含及排除/模式、語言、新增的/過時及目前的檔案－語言組合、預估值，以及
是否需要存取供應商。多根目錄計劃包含 `plans`
每個根目錄各自的記錄陣列。

一次呼叫即可翻譯多個內容根目錄：

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

將翻譯寫入明確指定的輸出群組：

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

如果每種語言都應包含巢狀子目錄，請使用每種語言專屬的佔位符：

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

如果未設定任何 `markdown`, `notebook`、或 `images` ，API 便會翻譯所有支援的類型：Markdown、notebook 和圖片。

<a id="configure-markdown-recovery-models"></a>

**設定 Markdown 復原模型**

傳入第一個已設定 Azure OpenAI 資源中的部署名稱，為 Python 翻譯工作選擇主要模型和復原模型。
。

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

如果主要部署兩次未能通過區塊輸出檢查，Co-op
Translator 便會對該區塊使用一次復原部署。如果 Translator 已驗證區塊開首部分，便只會傳送缺少的部分。預算
適用於此執行中的所有檔案和群組。如果要求翻譯多種語言，預算會平均分配；額外呼叫則按
要求次序分配。如果語言數目超出預算，只要執行仍有預算，每種語言
仍可使用一次呼叫。
。
。

如果連結或程式碼位置驗證失敗，重試時會翻譯可編輯的文字
片段，並在原始 Markdown 中重新組合及驗證結果。若明確指定 Markdown 模型路由，驗證會保留每行受保護連結和程式碼標記的原有
次序，並拒絕在這些標記以外新增 Markdown 程式碼。
。
。

### 透過翻譯狀態提供者保留已接受的人工修改

Co-op Translator 預設會以檔案為單位繼續執行。來源雜湊相符的已完成檔案會略過，失敗檔案則會在下次
執行時重試。當 Markdown 來源過時，整個已翻譯檔案都會重新產生。目前不提供持續儲存的區塊層級
續傳狀態。託管整合可選擇傳入
，以保留未有變更的來源區塊中的人工修改。
。 `TranslationStateProvider` 修改
。

提供者會提供上次已接受的來源/目標配對，並記錄每個新的
候選版本。是否接受仍由整合負責，例如在合併翻譯提取要求後：
。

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

對於具有有效已接受基準版本的 Markdown 檔案，Co-op Translator 會對齊頂層 Markdown 區塊。未變更的來源區塊會沿用目前的已翻譯區塊，包括人工修改；有變更或新增的來源區塊會送交翻譯；已刪除的來源區塊則會移除。若無法明確對齊、目標結構已變更、區塊翻譯無效，或沒有基準版本，Co-op Translator 便會安全地退回原有的整個檔案翻譯流程。
。
。
。
。
。
。

此 API 儲存的是文件翻譯狀態，而非跨文件的詞組或片段翻譯記憶。目前只適用於 Markdown 專案翻譯。Notebook 和圖片的處理方式不變。傳入
仍會要求整份文件重新產生。
。 `update=True`
。

如果有一個或多個檔案無法翻譯， `run_translation` 會在專案工作流程完成後擲回
`PartialTranslationError` ，而不會將缺少輸出的執行結果
報告為成功。其 `translated`, `failed`,
及 `errors` 欄位會說明部分完成的結果。對於失敗的檔案，整合應保留上次已接受的翻譯狀態。
。

## 檢查已翻譯的輸出

`run_review` 會在不使用 LLM 或 Vision 憑證的情況下執行確定性翻譯檢查。

!!! 備註「Beta」
    `run_review` 這是 Beta 版確定性檢查 API。它不會呼叫模型供應商或寫入檔案，但檢查項目和問題結構描述可能會有所變更。

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

只翻譯 README 後，請使用相同範圍進行檢查：

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` 只檢查 `README.md` 各已設定來源根目錄下的 README，
包括自訂的 `groups` 和輸出目錄。其他文件及巢狀的
README 均會排除。找不到來源 README 時會擲回 `ValueError`；檢查失敗時會擲回
。 `RuntimeError`.

只檢查相對於基礎參照已變更的檔案，並輸出 GitHub 風格的結果：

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

## 可直接複製貼上的 API 範例

翻譯 Markdown 內容而不寫入檔案：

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

Markdown 翻譯會在傳送文字給模型之前，保護圍欄式、縮排及內嵌程式碼、HTTP(S) URL、
GitHub 錨點目的地、Markdown 連結和圖片目的地，以及 HTML 屬性。可見的連結
`href`/`src` 標籤、HTML 文字及周邊文字則仍可翻譯。請將環境變數名稱、Shell 指令、檔案路徑及程式設計識別碼放在程式碼範圍內，或透過
或
提供明確的保留指引。
。 `context` 。
`context_file`.

翻譯並重寫 Markdown 連結：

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

從 Python 翻譯儲存庫：

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

翻譯多個根目錄：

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

保留詞彙表詞條：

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

## 公開進入點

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

::: co_op_translator.api.translate_markdown_content

::: co_op_translator.api.translate_notebook_content

::: co_op_translator.api.translate_image_content

::: co_op_translator.api.start_markdown_agent_translation

::: co_op_translator.api.finish_markdown_agent_translation

::: co_op_translator.api.start_notebook_agent_translation

::: co_op_translator.api.finish_notebook_agent_translation

::: co_op_translator.api.rewrite_markdown_paths

::: co_op_translator.api.rewrite_notebook_paths

::: co_op_translator.api.MarkdownTranslationOptions

::: co_op_translator.api.NotebookTranslationOptions

::: co_op_translator.api.ImageTranslationOptions

::: co_op_translator.api.TranslationBaseline

::: co_op_translator.api.TranslationStateProvider

::: co_op_translator.api.TranslationUpdate

::: co_op_translator.api.run_translation

::: co_op_translator.api.translate_project

::: co_op_translator.api.run_review

## 內容翻譯 API

內容翻譯 API 適用於已在記憶體中取得內容的整合，例如編輯器擴充功能、MCP 工具、notebook 處理器或自訂管道。

| 函式 | 輸入 | 輸出 | 檔案 I/O | 備註 |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | 否 | 非同步。只翻譯 Markdown 內容。它不會重寫連結、寫入中繼資料或附加免責聲明。 |
| `translate_notebook_content` | Notebook JSON `str` 或 `dict` | Notebook JSON `str` | 否 | 非同步。翻譯 Markdown 儲存格並保留非 Markdown 儲存格。它不會重寫連結、寫入中繼資料或附加免責聲明。 |
| `translate_image_content` | 圖片路徑 | `PIL.Image.Image` | 只讀取來源圖片 | 同步執行。擷取並翻譯圖片文字，然後傳回已算繪的圖片。不會儲存已翻譯的圖片中繼資料。 |

`translate_markdown_content` 及 `translate_notebook_content` 可透過其選項接受可選的 `source_path` 。路徑會作為內容傳遞給翻譯器；呼叫端仍須負責在翻譯後進行任何特定於專案的路徑改寫。

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

亦可將相同選項作為字典傳遞：

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## 代理程式輔助翻譯 API

代理程式輔助 API 不會透過 Co-op Translator 呼叫已設定的 LLM 提供者。它們會準備 Markdown 或筆記本區塊，供主機代理程式翻譯，然後根據已翻譯的區塊重建最終內容。

| 函式 | 用途 |
| --- | --- |
| `start_markdown_agent_translation` | 傳回包含區塊、提示和重建狀態的自成一體 Markdown 工作。 |
| `finish_markdown_agent_translation` | 根據工作和主機代理程式翻譯的區塊重建 Markdown。 |
| `start_notebook_agent_translation` | 傳回包含 Markdown 儲存格區塊的筆記本工作，供主機代理程式翻譯。 |
| `finish_notebook_agent_translation` | 重建筆記本 JSON，同時保留程式碼儲存格、輸出和中繼資料。 |

此工作流程主要供 MCP 主機使用。如需由 Co-op Translator 管理提供者呼叫，以翻譯正式環境儲存庫，請使用 `translate_markdown_content`, `translate_notebook_content`，或 `run_translation`.

## 路徑改寫 API

路徑改寫 API 不會進行翻譯。呼叫端得知來源路徑、已翻譯的目標路徑和專案配置後，這些 API 會更新連結和 frontmatter 路徑。

| 函式 | 範圍 | 備註 |
| --- | --- | --- |
| `rewrite_markdown_paths` | Markdown 內文和 frontmatter | 為已翻譯的目標改寫 Markdown 連結和支援的 frontmatter 路徑欄位。 |
| `rewrite_notebook_paths` | 筆記本 JSON 中的 Markdown 儲存格 | 對每個 Markdown 儲存格套用 Markdown 路徑改寫，並保持非 Markdown 儲存格不變。 |

此 `policy` 引數可以是包含以下欄位的字典：

| 欄位 | 必需 | 用途 |
| --- | --- | --- |
| `language_code` | 是 | 目標語言代碼，例如 `"ko"` 或 `"pt-BR"`. |
| `root_dir` | 否 | 來源專案根目錄。預設為 `"."`. |
| `translations_dir` | 否 | 文字翻譯輸出目錄。預設為 `translations` 之下 `root_dir`. |
| `translated_images_dir` | 否 | 已翻譯圖片輸出目錄。預設為 `translated_images` 之下 `root_dir`. |
| `translation_types` | 否 | 已啟用的翻譯類型。預設包括 Markdown、筆記本和圖片。 |
| `lang_subdir` | 否 | 每個語言資料夾下的可選子目錄。 |

## 專案翻譯參數

| 參數 | 類型 | 預設值 | 用途 |
| --- | --- | --- | --- |
| `language_codes` | `str` | 必需 | 以空格分隔的目標語言代碼，例如 `"ko ja fr"`、或 `"all"`。別名代碼會正規化為標準 BCP 47 值。 |
| `root_dir` | `str` | `"."` | 單一翻譯目標的專案根目錄。若已提供 `root_dirs` 或 `groups` ，則會忽略。 |
| `source` | `str \| Path \| None` | `None` | 單一翻譯目標的 `root_dir` 別名。 |
| `update` | `bool` | `False` | 刪除並重新建立所選語言的現有翻譯。 |
| `images` | `bool` | `False` | 使用 [已設定的提供者](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | 包括 Markdown 翻譯。 |
| `notebook` | `bool` | `False` | 包括 Jupyter 筆記本翻譯。 |
| `debug` | `bool` | `False` | 啟用偵錯記錄。 |
| `save_logs` | `bool` | `False` | 將 DEBUG 級別的記錄檔儲存至根目錄下的 `logs/` 目錄。 |
| `yes` | `bool` | `True` | 在程式化和 CI 使用情境中自動確認提示。 |
| `add_disclaimer` | `bool` | `False` | 在已翻譯的 Markdown 和筆記本中加入機器翻譯免責聲明。 |
| `translations_dir` | `str \| None` | `None` | 自訂文字翻譯輸出目錄。相對路徑會相對於各根目錄解析。 |
| `output` | `str \| Path \| None` | `None` | 別名 `translations_dir`. |
| `image_dir` | `str \| None` | `None` | 自訂已翻譯圖片輸出目錄。相對路徑會相對於各根目錄解析。 |
| `root_dirs` | `Iterable[str] \| None` | `None` | 共用相同輸出設定的多個根目錄。 |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | 明確的 `(root_dir, translations_dir)` 配對。優先於 `root_dirs`. |
| `repo_url` | `str \| None` | `None` | 用於算繪 README 語言表格說明的儲存庫 URL。 |
| `glossaries` | `Iterable[str] \| None` | `None` | 翻譯期間要保留的詞彙表詞語。重複和空白詞語會經過正規化。 |
| `dry_run` | `bool` | `False` | 估算翻譯量並預覽遷移行為，不會寫入檔案。 |
| `concurrency` | `int` | `1` | 每個階段中同時處理的文字檔案/語言翻譯數量上限。必須是正整數；不會改變圖片並行處理數量。 |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | 可選的 Azure 部署名稱，以及適用於 Markdown 區塊復原的全程預算。 |
| `include` | `Iterable[str] \| None` | `None` | 包括符合任何指定 glob 模式的來源路徑。 |
| `exclude` | `Iterable[str] \| None` | `None` | 排除符合任何指定 glob 模式的來源路徑。若解析出的輸出樹位於來源目錄之下，則一律排除。 |
| `context` | `str \| None` | `None` | 在強制語法規則之後套用的術語和風格指引。 |
| `context_file` | `str \| Path \| None` | `None` | 包含翻譯內容的 UTF-8 檔案。若亦設定了 `context` ，檔案內容會附加在其後。 |
| `progress_callback` | `Callable \| None` | `None` | 接收 `co-op.translation.event.v1` 物件。 |
| `json_events_path` | `str \| Path \| None` | `None` | 以 NDJSON 格式寫入進度事件。試執行期間停用。 |
| `plan_json_path` | `str \| Path \| None` | `None` | 寫入 `co-op.translation.plan.v1` 計劃，包括試執行期間。 |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | 可選的已接受基準和候選內容持久性介面卡，用於增量 Markdown 更新。省略此項會保留現有的完整檔案行為。 |

## 審核參數

`run_review` 刻意盡可能沿用 `run_translation` 簽章，讓自動化程式只需最少分支邏輯，即可在翻譯和審核工作流程之間切換。

| 參數 | 類型 | 預設值 | 用途 |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | 要審核的目標語言資料夾。接受以空格分隔的字串和可迭代物件。 `"all"` 會審核所有找到的翻譯語言。 |
| `root_dir` | `str` | `"."` | 單一審核目標的專案根目錄。若已提供 `root_dirs` 或 `groups` ，則會忽略。 |
| `markdown` | `bool` | `False` | 包括 Markdown 和 MDX 來源檔案。 |
| `notebook` | `bool` | `False` | 包括 Jupyter 筆記本來源檔案。 |
| `images` | `bool` | `False` | 為配合翻譯選項而保留。Markdown 中對圖片的連結參照會接受檢查。 |
| `translations_dir` | `str \| None` | `None` | 自訂文字翻譯輸出目錄。相對路徑會相對於各根目錄解析。 |
| `include` | `Iterable[str] \| None` | `None` | 包括符合任何指定 glob 模式的來源路徑。 |
| `exclude` | `Iterable[str] \| None` | `None` | 排除符合任何指定 glob 模式的來源路徑。系統會自動排除巢狀的輸出樹。 |
| `root_dirs` | `Iterable[str] \| None` | `None` | 共用相同輸出設定的多個根目錄。 |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | 明確的 `(root_dir, translations_dir)` 配對。優先於 `root_dirs`. |
| `changed_from` | `str \| None` | `None` | 用於將審核範圍限制為已變更來源檔案的 Git ref。 |
| `readme_only` | `bool` | `False` | 只審核每個來源根目錄下的 `README.md` 。若找不到來源 README，則會引發 `ValueError`. |
| `output_format` | `str` | `"text"` | 審核輸出格式。支援的值包括 `"text"`, `"github"`和 `"json"`. |
| `fail_on_warnings` | `bool` | `False` | 除錯誤外，亦將警告視為失敗。 |
| `debug` | `bool` | `False` | 啟用偵錯記錄。 |
| `save_logs` | `bool` | `False` | 將 DEBUG 級別的記錄檔儲存至根目錄下的 `logs/` 目錄。 |

若未設定 `markdown`, `notebook`或 `images` ，API 會在適用情況下審核 Markdown、筆記本和圖片連結參照。審核不會呼叫 LLM 提供者，也不需要 API 金鑰。

JSON 審核輸出使用 `co-op.translation.verification.v1`。報告內容包括
已解析的來源檔案和語言、狀態和問題計數，以及以下項目的布林值：
來源是否最新、Markdown 結構、內容是否看似完整、受保護的
常值和連結；之後列出結構化問題記錄。缺少區塊、重複區塊和可疑的未翻譯散文偵測均使用確定性
啟發式方法。這些檢查會標示可能的損壞或遺漏；它們不會衡量
語言正確性或風格品質。
這些檢查不會衡量語言正確性或風格品質。

## 設定要求

透過提供者進行翻譯的 API 必須先設定提供者，才能開始翻譯：

- Markdown 和筆記本翻譯需要 LLM 提供者。請設定 Azure OpenAI、OpenAI 或 Anthropic。
- 圖片翻譯會使用 [已設定的圖片提供者](configuration.md#azure-ai-vision).
- `run_translation` 會在開始專案翻譯前執行輕量級連線檢查。
- 代理程式輔助 `start_*_agent_translation` 和 `finish_*_agent_translation` API 不會呼叫 Co-op Translator 的 LLM 提供者。由主機應用程式或 MCP 代理程式翻譯已準備好的區塊。
- `rewrite_markdown_paths`, `rewrite_notebook_paths`，而 `run_review` 則為確定性操作，無需提供者認證資料。

所需的 Azure OpenAI 變數：

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

所需的 OpenAI 變數：

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

所需的 Anthropic 變數：

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` 和 `ANTHROPIC_MAX_TOKENS` 均為可選項目。自 Co-op Translator 0.22.0 起，Microsoft Agent Framework 是所有提供者的預設模型用戶端。仍可暫時使用 Semantic Kernel，方法是設定 `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`，但這樣做會發出棄用警告；請參閱 [設定](configuration.md#model-client-backend) ，了解分階段移除計劃。

圖片預設會使用 [Azure OpenAI 上的 GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)。若要改用獨立 OCR，請按以下方式設定 Document Intelligence Read。

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` 具決定性，而且不需要設定 LLM 或 Azure AI Vision。

## 行為備註

- 內容翻譯 API 會將翻譯與專案路徑重寫分開。需要時請明確呼叫 `rewrite_markdown_paths` 或 `rewrite_notebook_paths` ，以便調整翻譯內容中的專案相對連結，配合目標位置。
- 專案協調 API 會在內容翻譯上加入專案層級的處理，包括檔案探索、寫入、路徑重寫、中繼資料、清理，以及可選的免責聲明。
- `run_translation` 會透過與 CLI 相同、以 Rich 為基礎的回報器列印進度和估算摘要。非互動式輸出則會改用純文字。
- `dry_run=True` 會使用虛擬 README 更新計算估算值，但不會寫入 README 或翻譯檔案。
- `groups` 會依序處理。開始前會先列印整體估算值。
- 選擇翻譯圖片時，如果缺少 Vision 設定，會在開始翻譯前引發錯誤。
- 會偵測現有的別名語言資料夾，並可在執行期間將其遷移為標準語言資料夾名稱。
- `run_review` 若缺少已翻譯檔案、翻譯中繼資料缺失或過時、Markdown 前置資料格式錯誤/程式碼圍欄，以及無效的已翻譯筆記本 JSON，便會失敗。
- `run_review` 預設會將缺少本機 Markdown 和圖片連結目標列為警告。

## 內部呼叫路徑

API 會委派至與 CLI 相同的核心實作：

翻譯：

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`，或 `translate_image_content` ，用於記憶體內翻譯。
2. `co_op_translator.api.translation.rewrite_markdown_paths` 或 `rewrite_notebook_paths` ，用於明確的路徑後處理。
3. `co_op_translator.api.translation.run_translation` ，用於完整的專案協調。
4. `co_op_translator.config.Config`, `LLMConfig`，以及 `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. 專門處理 Markdown、筆記本和圖片的專案翻譯 mixin。
8. 位於以下位置的 Markdown、筆記本、文字和圖片翻譯器： `co_op_translator.core`.

審查：

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. 位於以下位置的具決定性的檢查： `co_op_translator.review.checks`

以下類別對維護人員有所幫助，但不屬於套件層級穩定 API 的匯出項目。

| 類別 | 模組 | 職責 |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | 協調專案層級的翻譯、目錄管理、各語言的中繼資料正規化，以及委派工作予 Markdown、筆記本和圖片翻譯器。 |
| `TranslationManager` | `co_op_translator.core.project.translation` | 負責 Markdown、筆記本、圖片、過時項目偵測及翻譯中繼資料更新的非同步檔案處理工作。 |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | 統籌 Markdown 檔案讀取、內容翻譯、路徑重寫、中繼資料、免責聲明及寫入。 |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | 統籌筆記本檔案讀取、Markdown 儲存格翻譯、路徑重寫、中繼資料、免責聲明及寫入。 |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | 統籌來源圖片探索、圖片翻譯、輸出路徑、中繼資料及寫入。 |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | 尋找成對的已翻譯 Markdown 檔案、評估翻譯質素，並讀取信心度中繼資料，以支援低信心度修正流程。 |
| `ReviewRunner` | `co_op_translator.review.runner` | 協調來源檔案、目標語言及已設定翻譯根目錄的具決定性審查檢查。 |
| `ReviewTarget` | `co_op_translator.review.targets` | 描述來源根目錄，以及該根目錄所審查的翻譯輸出目錄。 |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | 偵測舊有的別名語言資料夾，並準備標準 BCP 47 資料夾遷移計劃。 |
| `Config` | `co_op_translator.config.base_config` | 載入 `.env` 檔案，並檢查必要的 LLM 和可選的 Vision 服務供應商是否已設定。 |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | 自動偵測 Azure OpenAI、OpenAI 或 Anthropic，驗證必要的環境變數，並執行服務供應商連線檢查。 |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | 偵測所選的圖片服務供應商，並執行圖片翻譯的連線檢查。 |
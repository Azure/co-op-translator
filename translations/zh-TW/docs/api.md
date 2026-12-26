# Python API

穩定的公開 Python API 匯出自 `co_op_translator.api`。大多數整合會使用以下其中一種工作流程：

| 情境 | 適用時機 | 主要 API |
| --- | --- | --- |
| 翻譯個別檔案或文件 | 您的應用程式讀取來源內容、呼叫 Co-op Translator 進行翻譯，並決定要將結果儲存於何處。 | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| 準備內容以供主機端代理程式翻譯 | 您的 MCP 主機或應用程式模型會翻譯各區塊，而 Co-op Translator 負責分塊與重組。 | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| 翻譯整個儲存庫 | 您希望 Python API 的行為與 CLI 相同，並處理檔案探索、輸出路徑、中繼資料、清理與寫入。 | `run_translation` |

底層大多數位於 `core`, `config`, `review`以及 `utils` 之下的模組，都是這些 API 入口點使用的實作細節。

MCP 用戶端會透過 [MCP Server](mcp.md)使用相同的公開 API。直接從 Python 呼叫時，請參閱本頁；若要將 Co-op Translator 提供給代理程式或編輯器使用，請參閱 MCP 指南。如果您正在 CLI、Python API 與 MCP 之間做選擇，請先從 [選擇您的工作流程](workflows.md).

## 首次使用 API 的流程

如果您要從 Python 程式碼呼叫 Co-op Translator，請從這裡開始：

1. 依照 [設定](configuration.md)中的說明設定 LLM 提供者，除非您只是要準備 Markdown 或 notebook 區塊，以供主機端代理程式翻譯。
2. 決定您的應用程式是否負責檔案 I/O。
3. 如果您的應用程式會讀取及寫入個別檔案，請使用內容 API。
4. 使用 `run_translation` 讓 Co-op Translator 像 CLI 一樣處理儲存庫。
5. 使用 `run_review` 在翻譯後執行，以便在自動化流程中進行確定性檢查。

| 目標 | 建議使用的 API |
| --- | --- |
| 翻譯一個 Markdown 字串或檔案 | `translate_markdown_content` |
| 翻譯一個 notebook 承載資料 | `translate_notebook_content` |
| 翻譯一張圖片 | `translate_image_content` |
| 讓主機端代理程式翻譯 Markdown 或 notebook 區塊 | `start_markdown_agent_translation` 或 `start_notebook_agent_translation` |
| 選擇輸出路徑後重寫翻譯後的連結 | `rewrite_markdown_paths` 或 `rewrite_notebook_paths` |
| 翻譯整個儲存庫 | `run_translation` |
| 檢查翻譯後的輸出 | `run_review` |

## 情境 1：翻譯個別檔案或文件

如果您已經有檔案、編輯器緩衝區、notebook 承載資料、MCP 請求或自訂管線輸入，請使用此工作流程。您的程式碼負責檔案 I/O：

1. 讀取來源內容。
2. 呼叫內容翻譯 API。
3. 如果要將翻譯後的內容寫入專案翻譯資料夾，可以選擇呼叫路徑重寫 API。
4. 由您的應用程式儲存或傳回結果。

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

如果翻譯後的 Markdown 不會放在 Co-op Translator 專案配置中，請略過 `rewrite_markdown_paths` ，並直接儲存翻譯後的字串。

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

`translate_image_content` 會讀取來源圖片並傳回轉譯後的 `PIL.Image.Image`。它不會寫入翻譯後的圖片中繼資料。

## 情境 2：翻譯整個儲存庫

如果您希望 Python API 的行為與 `translate` CLI 相同，請使用此工作流程。 `run_translation` 會探索支援的檔案、翻譯選取的內容類型、重寫路徑、寫入輸出檔案、更新中繼資料，並執行清理等翻譯維護工作。

`run_translation` 是建議使用的專案協調入口點。 `translate_project` 則以相同的行為匯出為相容性別名。

將目前儲存庫中的 Markdown 檔案翻譯為韓文和日文：

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

只翻譯指定專案根目錄中的 notebook：

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

預覽翻譯量，但不寫入檔案：

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

為代理程式執行指定明確的來源、輸出、探索與內容設定：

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
共用的路徑解析器會自動排除巢狀於來源目錄中的輸出目錄。
內容字串或 UTF-8 內容檔會插入在必要的語法保留規則之後、來源內容之前。
。

在每個翻譯階段中並行翻譯文字檔案：

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` 必須是正整數，預設值為 `1`。它會限制目前執行中的
檔案/語言工作數量，包括過時的翻譯與僅處理 README 的語言。
圖片會維持原有的並行設定，而根目錄與群組仍會依序執行。
請選擇符合提供者配額的限制；這不是每分鐘請求數速率限制器。
即使工作完成順序不同，結果仍會與其輸入的
檔案/語言配對保持關聯。

為整合流程記錄結構化進度事件：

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

事件使用版本化結構描述 `co-op.translation.event.v1`。整合應
依賴穩定欄位，例如 `type` 和 `stage_key`，而不是面向使用者的
主控台文字或 `stage_label`。每個事件都包含 `schema`, `type`,
`run_id`與 `timestamp`；依事件類型而定的欄位則包括檔案與語言、
重試區塊與次數、階段進度、估算值，以及最終翻譯和
失敗數量。事件不會包含提供者憑證、提示或
翻譯後的文件內容。

當 `plan_json_path` 設為某個值時，計畫會使用
`co-op.translation.plan.v1`。它會記錄解析後的路徑、包含與排除
模式、語言、新增的/過時的/目前檔案與語言配對、估算值，以及
是否需要存取提供者。多根目錄計畫包含一個 `plans`
由各根目錄記錄組成的陣列。

在一次呼叫中翻譯多個內容根目錄：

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

如果每種語言都應包含巢狀子目錄，請使用每種語言各自的佔位符：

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

如果未設定 `markdown`, `notebook`、或 `images` ，API 就會翻譯所有支援的類型：Markdown、notebook 和圖片。

<a id="configure-markdown-recovery-models"></a>

**設定 Markdown 復原模型**

從第一個已設定的 Azure OpenAI 資源傳入部署名稱，為 Python 翻譯工作指定
主要模型與復原模型。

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

如果主要部署兩次未通過區塊輸出檢查，Co-op Translator 會對該區塊使用復原部署一次。
如果翻譯器已驗證區塊開頭，就只會傳送缺少的部分。
呼叫預算適用於此執行中的所有檔案與群組。
同時要求多種語言時，預算會平均分配；若有剩餘呼叫，則會依照
請求順序分配。
如果語言數量超過預算，每種語言仍可使用一次呼叫，只要此執行的預算尚未用盡。
。

連結或程式碼位置驗證失敗時，重試會翻譯可編輯的文字
片段，將其重新組合至原始 Markdown 中，再驗證結果。
使用明確的 Markdown 模型路由時，驗證會保留每一行中受保護連結與程式碼標記的原始順序，並拒絕在這些標記之外新增
Markdown 程式碼。
。

### 使用翻譯狀態提供者保留已接受的人工編輯

預設情況下，Co-op Translator 會以檔案為單位繼續處理。來源雜湊值相符的已完成檔案會略過，
而失敗的檔案會在下次執行時重試。Markdown 來源過時時，系統會重新產生整個翻譯檔案。
。
目前尚未提供已保存的區塊層級續譯狀態。託管式整合可選擇傳入
以保留尚未變更來源區塊中的人工 `TranslationStateProvider` 編輯。
。

提供者會提供最近一次已接受的來源與/目標配對，並記錄每個新的
候選版本。接受與否仍由整合負責決定，例如在翻譯提取要求合併後：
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

對於具有有效已接受基準版本的 Markdown 檔案，Co-op Translator 會對齊頂層 Markdown 區塊。
未變更的來源區塊會沿用目前的翻譯區塊（包括人工編輯）；已變更或新增的來源區塊會送交翻譯；
已刪除的來源區塊則會移除。
如果對齊結果不明確、目標結構已變更、區塊翻譯無效，或沒有可用的基準版本，
Co-op Translator 會安全地退回現有的整檔翻譯
流程。
。

此 API 儲存的是文件翻譯狀態，而非跨文件的詞組或片段翻譯記憶。
目前適用於 Markdown 專案
翻譯。Notebook 和圖片的行為不變。傳入 `update=True`
仍會要求完整重新產生。

如果一個或多個檔案無法翻譯， `run_translation` 會在專案工作流程完成後引發
`PartialTranslationError` ，而不是將缺少輸出的執行回報為成功。它的
和 `translated`, `failed`,
欄位會描述部分結果。 `errors` 整合應保留失敗檔案先前已接受的翻譯狀態。
。

## 檢查翻譯後的輸出

`run_review` 會在不使用 LLM 或 Vision 憑證的情況下執行確定性翻譯檢查。

!!! 注意：「Beta」
    `run_review` 這是測試版確定性檢查 API。它不會呼叫模型提供者或寫入檔案，但檢查項目和問題結構描述可能會有所變動。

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

`readme_only=True` 只檢查每個已設定來源根目錄底下的 `README.md` ，
包括自訂的 `groups` 與輸出目錄。其他文件與巢狀的
README 都會排除。來源 README 不存在時會引發 `ValueError`；檢查失敗
時會引發 `RuntimeError`.

只檢查相較於基底參照有變更的檔案，並輸出 GitHub 風格的格式：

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

翻譯 Markdown 內容，不寫入檔案：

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

Markdown 翻譯會在將文字送交模型前，保護圍欄式、縮排式與行內程式碼、HTTP(S) URL、
GitHub 錨點目的地、Markdown 連結與圖片目的地，以及
`href`/`src` HTML 屬性。可見的連結
標籤、HTML 文字與周圍的散文仍可翻譯。請將環境
變數名稱、Shell 命令、檔案路徑與程式設計識別項放在程式碼
區段中，或透過 `context` 或
`context_file`.

提供明確的保留指示。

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

翻譯並重寫 Markdown 連結：

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

從 Python 翻譯儲存庫：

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

翻譯多個根目錄：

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

## 保留詞彙表詞條：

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

內容翻譯 API 適用於已將內容載入記憶體的整合，例如編輯器擴充功能、MCP 工具、notebook 處理器或自訂管線。

| 函式 | 輸入 | 輸出 | 檔案 I/O | 備註 |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | 否 | 非同步。只翻譯 Markdown 內容。它不會重寫連結、寫入中繼資料或附加免責聲明。 |
| `translate_notebook_content` | Notebook JSON `str` 或 `dict` | Notebook JSON `str` | 否 | 非同步。翻譯 Markdown 儲存格並保留非 Markdown 儲存格。它不會重寫連結、寫入中繼資料或附加免責聲明。 |
| `translate_image_content` | 圖片路徑 | `PIL.Image.Image` | 僅讀取來源圖片 | 同步執行。擷取並翻譯圖片中的文字，然後傳回算繪後的圖片。不會儲存已翻譯圖片的中繼資料。 |

`translate_markdown_content` 與 `translate_notebook_content` 接受選用的 `source_path` 透過其選項。路徑會作為情境傳遞給翻譯器；呼叫端仍須負責翻譯後任何專案特定的路徑改寫。

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

相同選項也可以字典形式傳遞：

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## Agent 輔助翻譯 API

Agent 輔助 API 不會透過 Co-op Translator 呼叫已設定的 LLM 提供者。這些 API 會準備 Markdown 或筆記本區塊，供主機 Agent 翻譯，然後從翻譯後的區塊重建最終內容。

| 函式 | 用途 |
| --- | --- |
| `start_markdown_agent_translation` | 傳回包含區塊、提示和重建狀態的獨立 Markdown 工作項目。 |
| `finish_markdown_agent_translation` | 使用主機 Agent 翻譯的區塊，從工作項目重建 Markdown。 |
| `start_notebook_agent_translation` | 傳回包含 Markdown 儲存格區塊的筆記本工作項目，供主機 Agent 翻譯。 |
| `finish_notebook_agent_translation` | 重建筆記本 JSON，同時保留程式碼儲存格、輸出和中繼資料。 |

此工作流程主要適用於 MCP 主機。如果您需要由 Co-op Translator 管理提供者呼叫的正式環境儲存庫翻譯，請使用 `translate_markdown_content`, `translate_notebook_content`，或 `run_translation`.

## 路徑改寫 API

路徑改寫 API 不會執行翻譯。呼叫端確認來源路徑、翻譯後的目標路徑和專案配置後，這些 API 會更新連結和 frontmatter 路徑。

| 函式 | 範圍 | 備註 |
| --- | --- | --- |
| `rewrite_markdown_paths` | Markdown 內文和 frontmatter | 改寫 Markdown 連結，以及支援的 frontmatter 路徑欄位，使其指向翻譯後的目標。 |
| `rewrite_notebook_paths` | 筆記本 JSON 中的 Markdown 儲存格 | 對每個 Markdown 儲存格套用 Markdown 路徑改寫，並保留非 Markdown 儲存格不變。 |

此 `policy` 引數可以是包含下列欄位的字典：

| 欄位 | 必要 | 用途 |
| --- | --- | --- |
| `language_code` | 是 | 目標語言代碼，例如 `"ko"` 或 `"pt-BR"`. |
| `root_dir` | 否 | 來源專案根目錄。預設為 `"."`. |
| `translations_dir` | 否 | 文字翻譯輸出目錄。預設為 `translations` 位於 `root_dir`. |
| `translated_images_dir` | 否 | 已翻譯圖片輸出目錄。預設為 `translated_images` 位於 `root_dir`. |
| `translation_types` | 否 | 啟用的翻譯類型。預設為 Markdown、筆記本和圖片。 |
| `lang_subdir` | 否 | 每個語言資料夾下的選用子目錄。 |

## 專案翻譯參數

| 參數 | 類型 | 預設值 | 用途 |
| --- | --- | --- | --- |
| `language_codes` | `str` | 必要 | 以空格分隔的目標語言代碼，例如 `"ko ja fr"`，或 `"all"`別名代碼會正規化為標準 BCP 47 值。 |
| `root_dir` | `str` | `"."` | 單一翻譯目標的專案根目錄。若提供 `root_dirs` 或 `groups` ，則會忽略。 |
| `source` | `str \| Path \| None` | `None` | 單一翻譯目標的 `root_dir` 別名。 |
| `update` | `bool` | `False` | 刪除並重新建立所選語言的現有翻譯。 |
| `images` | `bool` | `False` | 使用 [已設定的提供者](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | 包含 Markdown 翻譯。 |
| `notebook` | `bool` | `False` | 包含 Jupyter 筆記本翻譯。 |
| `debug` | `bool` | `False` | 啟用偵錯記錄。 |
| `save_logs` | `bool` | `False` | 將 DEBUG 層級的記錄檔儲存於根目錄的 `logs/` 目錄下。 |
| `yes` | `bool` | `True` | 以程式化及 CI 使用情境自動確認提示。 |
| `add_disclaimer` | `bool` | `False` | 在已翻譯的 Markdown 和筆記本中加入機器翻譯免責聲明。 |
| `translations_dir` | `str \| None` | `None` | 自訂文字翻譯輸出目錄。相對路徑會以各根目錄為基準解析。 |
| `output` | `str \| Path \| None` | `None` | 別名為 `translations_dir`. |
| `image_dir` | `str \| None` | `None` | 自訂已翻譯圖片輸出目錄。相對路徑會以各根目錄為基準解析。 |
| `root_dirs` | `Iterable[str] \| None` | `None` | 共用相同輸出設定的多個根目錄。 |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | 明確的 `(root_dir, translations_dir)` 配對。優先於 `root_dirs`. |
| `repo_url` | `str \| None` | `None` | 產生 README 語言表格指引時使用的儲存庫 URL。 |
| `glossaries` | `Iterable[str] \| None` | `None` | 翻譯時要保留的詞彙表詞條。重複及空白詞條會經過正規化。 |
| `dry_run` | `bool` | `False` | 估算翻譯量並預覽遷移行為，不會寫入檔案。 |
| `concurrency` | `int` | `1` | 每個階段同時處理的文字檔/語言翻譯數量。必須是正整數；不會改變圖片並行數。 |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Markdown 區塊復原可選用的 Azure 部署名稱和全程預算。 |
| `include` | `Iterable[str] \| None` | `None` | 納入符合任一指定 glob 的來源路徑。 |
| `exclude` | `Iterable[str] \| None` | `None` | 排除符合任一指定 glob 的來源路徑。如果解析後的輸出樹位於來源目錄內，則一律排除。 |
| `context` | `str \| None` | `None` | 在必要語法規則後套用的術語和風格指引。 |
| `context_file` | `str \| Path \| None` | `None` | 包含翻譯情境的 UTF-8 檔案。若也設定 `context` ，則會將檔案內容附加於其後。 |
| `progress_callback` | `Callable \| None` | `None` | 接收 `co-op.translation.event.v1` 物件。 |
| `json_events_path` | `str \| Path \| None` | `None` | 以 NDJSON 格式寫入進度事件。試執行期間停用。 |
| `plan_json_path` | `str \| Path \| None` | `None` | 寫入 `co-op.translation.plan.v1` 計畫，包括試執行期間。 |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | 可選用的已接受基準與候選內容持久化介面卡，用於增量 Markdown 更新。省略時會維持現有的整檔處理行為。 |

## 審查參數

`run_review` 刻意盡可能比照 `run_translation` 簽章，讓自動化程式能以最少的分支邏輯，在翻譯和審查工作流程之間切換。

| 參數 | 類型 | 預設值 | 用途 |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | 要審查的目標語言資料夾。可接受以空格分隔的字串和可疊代物件。 `"all"` 會審查所有探索到的翻譯語言。 |
| `root_dir` | `str` | `"."` | 單一審查目標的專案根目錄。若提供 `root_dirs` 或 `groups` ，則會忽略。 |
| `markdown` | `bool` | `False` | 包含 Markdown 和 MDX 來源檔案。 |
| `notebook` | `bool` | `False` | 包含 Jupyter 筆記本來源檔案。 |
| `images` | `bool` | `False` | 保留此選項以與翻譯選項保持一致。圖片連結參照會從 Markdown 中檢查。 |
| `translations_dir` | `str \| None` | `None` | 自訂文字翻譯輸出目錄。相對路徑會以各根目錄為基準解析。 |
| `include` | `Iterable[str] \| None` | `None` | 納入符合任一指定 glob 的來源路徑。 |
| `exclude` | `Iterable[str] \| None` | `None` | 排除符合任一指定 glob 的來源路徑。巢狀輸出樹會自動排除。 |
| `root_dirs` | `Iterable[str] \| None` | `None` | 共用相同輸出設定的多個根目錄。 |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | 明確的 `(root_dir, translations_dir)` 配對。優先於 `root_dirs`. |
| `changed_from` | `str \| None` | `None` | 用來將審查範圍限制為已變更來源檔案的 Git 參照。 |
| `readme_only` | `bool` | `False` | 僅審查每個來源根目錄下的 `README.md` 。若來源 README 不存在，則會引發 `ValueError`. |
| `output_format` | `str` | `"text"` | 審查輸出格式。支援的值為 `"text"`, `"github"`，以及 `"json"`. |
| `fail_on_warnings` | `bool` | `False` | 除了錯誤之外，也將警告視為失敗。 |
| `debug` | `bool` | `False` | 啟用偵錯記錄。 |
| `save_logs` | `bool` | `False` | 將 DEBUG 層級的記錄檔儲存於根目錄的 `logs/` 目錄下。 |

如果未設定 `markdown`, `notebook`或 `images` ，API 會在適用時審查 Markdown、筆記本和圖片連結參照。審查不會呼叫 LLM 提供者，也不需要 API 金鑰。

JSON 審查輸出使用 `co-op.translation.verification.v1`。內容會回報
解析後的來源檔案和語言、狀態和問題數量，以及以下項目的布林值：
來源是否為最新、Markdown 結構、內容是否看似完整、受保護
的字面內容和連結；其後則列出結構化問題記錄。缺少區塊、
重複區塊和疑似未翻譯文字的偵測使用確定性
啟發式方法。這些檢查會標示可能的損毀或遺漏，但不會衡量
語言正確性或風格品質。

## 設定需求

以提供者為基礎的翻譯 API 必須先設定提供者，才能進行翻譯：

- Markdown 和筆記本翻譯需要 LLM 提供者。請設定 Azure OpenAI、OpenAI 或 Anthropic。
- 圖片翻譯使用 [已設定的圖片提供者](configuration.md#azure-ai-vision).
- `run_translation` 會在專案翻譯開始前執行輕量級連線檢查。
- Agent 輔助 `start_*_agent_translation` 與 `finish_*_agent_translation` API 不會呼叫 Co-op Translator 的 LLM 提供者。主機應用程式或 MCP Agent 會翻譯準備好的區塊。
- `rewrite_markdown_paths`, `rewrite_notebook_paths`和 `run_review` 具確定性，且不需要提供者憑證。

必要的 Azure OpenAI 變數：

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

必要的 OpenAI 變數：

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

必要的 Anthropic 變數：

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` 與 `ANTHROPIC_MAX_TOKENS` 皆為選用項目。從 Co-op Translator 0.22.0 開始，Microsoft Agent Framework 是所有提供者的預設模型用戶端。您仍可暫時使用 `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`，但這麼做會產生棄用警告；請參閱 [設定](configuration.md#model-client-backend) 以了解分階段移除計畫。

圖片預設使用 [Azure OpenAI 上的 GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)。若要改用獨立的 OCR，請依下列方式設定 Document Intelligence Read。

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` 具決定性，且不需要 LLM 或 Azure AI Vision 設定。

## 行為注意事項

- 內容翻譯 API 會將翻譯與專案路徑改寫分開處理。請呼叫 `rewrite_markdown_paths` 或 `rewrite_notebook_paths` ，在翻譯後的內容需要依目標位置調整專案相對連結時明確使用。
- 專案協調 API 會在內容翻譯周邊加入專案行為，包括檔案探索、寫入、路徑改寫、中繼資料、清理，以及可選的免責聲明。
- `run_translation` 會透過與 CLI 相同、以 Rich 為基礎的回報器列印進度和估算摘要。非互動式輸出則會改用純文字。
- `dry_run=True` 會使用虛擬 README 更新計算估算值，但不會寫入 README 或翻譯檔案。
- `groups` 會依序處理。開始作業前會列印單一彙總估算值。
- 選擇圖片翻譯時，若缺少 Vision 設定，會在翻譯開始前引發錯誤。
- 會偵測現有的別名語言資料夾，並可在執行過程中將其遷移為標準語言資料夾名稱。
- `run_review` 若缺少翻譯檔案、翻譯中繼資料缺失或過時、Markdown frontmatter 格式錯誤/程式碼區塊，以及翻譯後的 notebook JSON 無效，則會失敗。
- `run_review` 預設會將找不到本機 Markdown 和圖片連結目標的情況列為警告。

## 內部呼叫路徑

此 API 會委派給 CLI 使用的相同核心實作：

翻譯：

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`，或 `translate_image_content` 用於記憶體內翻譯。
2. `co_op_translator.api.translation.rewrite_markdown_paths` 或 `rewrite_notebook_paths` 用於明確的路徑後處理。
3. `co_op_translator.api.translation.run_translation` 用於完整的專案協調。
4. `co_op_translator.config.Config`, `LLMConfig`，以及 `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. 用於 Markdown、notebook 和圖片的專用專案翻譯 mixin。
8. 位於 `co_op_translator.core`.

審查：

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. 位於 `co_op_translator.review.checks`

以下類別對維護者很有用，但不屬於套件層級穩定 API 的匯出項目。

| 類別 | 模組 | 職責 |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | 協調專案層級翻譯、目錄管理、各語言中繼資料正規化，以及委派給 Markdown、notebook 和圖片翻譯器。 |
| `TranslationManager` | `co_op_translator.core.project.translation` | 執行 Markdown、notebook、圖片、過時項目偵測及翻譯中繼資料更新的非同步檔案處理工作。 |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | 負責協調 Markdown 檔案讀取、內容翻譯、路徑改寫、中繼資料、免責聲明及寫入。 |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | 負責協調 notebook 檔案讀取、Markdown 儲存格翻譯、路徑改寫、中繼資料、免責聲明及寫入。 |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | 負責協調來源圖片探索、圖片翻譯、輸出路徑、中繼資料及寫入。 |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | 尋找已翻譯的 Markdown 配對、評估翻譯品質，並讀取低信心修復工作流程所需的信心度中繼資料。 |
| `ReviewRunner` | `co_op_translator.review.runner` | 協調來源檔案、目標語言及已設定翻譯根目錄的決定性審查檢查。 |
| `ReviewTarget` | `co_op_translator.review.targets` | 描述來源根目錄，以及針對該根目錄進行審查的翻譯輸出目錄。 |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | 偵測舊版別名語言資料夾，並準備標準 BCP 47 資料夾遷移計畫。 |
| `Config` | `co_op_translator.config.base_config` | 載入 `.env` 檔案，並檢查必要的 LLM 和可選的 Vision 提供者是否已設定。 |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | 自動偵測 Azure OpenAI、OpenAI 或 Anthropic，驗證必要的環境變數，並執行提供者連線檢查。 |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | 偵測所選的圖片提供者，並執行圖片翻譯的連線檢查。 |
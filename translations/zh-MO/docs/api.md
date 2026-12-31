# Python API

穩定的公開 Python API 匯出自 `co_op_translator.api`。大多數整合採用以下其中一種工作流程：

| 情境 | 適用情況 | 主要 API |
| --- | --- | --- |
| 翻譯個別檔案或文件 | 您的應用程式讀取原始內容，呼叫 Co-op Translator 進行翻譯，並決定儲存結果的位置。 | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| 為主控代理翻譯準備內容 | 您的 MCP 主機或應用程式模型會翻譯內容區塊，而 Co-op Translator 負責分塊及重組。 | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| 翻譯整個儲存庫 | 您希望 Python API 像 CLI 一樣處理探索、輸出路徑、中繼資料、清理及寫入作業。 | `run_translation` |

以下大多數較低層級的模組： `core`, `config`, `review`及 `utils` 都是這些 API 入口點所使用的實作細節。

MCP 用戶端透過以下服務使用相同的公開 API： [MCP 伺服器](mcp.md)。直接呼叫 Python 時請參閱本頁；向代理或編輯器提供 Co-op Translator 時，請參閱 MCP 指南。如果您正在選擇 CLI、Python API 或 MCP，請先參閱 [選擇您的工作流程](workflows.md).

## 首次使用 API 的流程

如果您從 Python 程式碼呼叫 Co-op Translator，請從這裏開始：

1. 按照以下文件設定 LLM 供應商： [設定](configuration.md)；除非您只為主控代理翻譯準備 Markdown 或 notebook 區塊。
2. 決定是否由您的應用程式負責檔案輸入/輸出。
3. 如果由您的應用程式讀寫個別檔案，請使用內容 API。
4. 使用 `run_translation` 讓 Co-op Translator 像 CLI 一樣處理儲存庫。
5. 翻譯後使用 `run_review` 在自動化流程中執行確定性檢查。

| 目標 | 入門 API |
| --- | --- |
| 翻譯一個 Markdown 字串或檔案 | `translate_markdown_content` |
| 翻譯一個 notebook 資料內容 | `translate_notebook_content` |
| 翻譯一張圖片 | `translate_image_content` |
| 讓主控代理翻譯 Markdown 或 notebook 區塊 | `start_markdown_agent_translation` 或 `start_notebook_agent_translation` |
| 選擇輸出路徑後重寫翻譯內容中的連結 | `rewrite_markdown_paths` 或 `rewrite_notebook_paths` |
| 翻譯整個儲存庫 | `run_translation` |
| 審查翻譯輸出 | `run_review` |

## 情境 1：翻譯個別檔案或文件

當您已有檔案、編輯器緩衝區、notebook 資料內容、MCP 請求或自訂管線輸入時，請使用此工作流程。您的程式碼負責檔案輸入/輸出：

1. 讀取原始內容。
2. 呼叫內容翻譯 API。
3. 如果翻譯內容將寫入專案的翻譯資料夾，可選擇呼叫路徑重寫 API。
4. 由應用程式儲存或返回結果。

內容翻譯 API 不會執行專案探索、寫入中繼資料、附加免責聲明或自動重寫連結。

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

如果翻譯後的 Markdown 不會存放在 Co-op Translator 專案結構中，請跳過 `rewrite_markdown_paths` 並直接儲存翻譯後的字串。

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

`translate_notebook_content` 翻譯 Markdown 儲存格並保留非 Markdown 儲存格。路徑重寫只會套用至 Markdown 儲存格。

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

`translate_image_content` 讀取來源圖片並返回經轉譯的 `PIL.Image.Image`。它不會寫入翻譯圖片的中繼資料。

## 情境 2：翻譯整個儲存庫

如果您希望 Python API 的行為與 `translate` CLI 相同，請使用此工作流程。 `run_translation` 會探索支援的檔案、翻譯選定的內容類型、重寫路徑、寫入輸出檔案、更新中繼資料，並執行清理等翻譯維護工作。

`run_translation` 是建議使用的專案協調入口點。 `translate_project` 作為相容性別名匯出，行為相同。

將目前儲存庫中的 Markdown 檔案翻譯成韓文和日文：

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

預覽翻譯量而不寫入檔案：

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

為代理執行明確指定來源、輸出、探索及上下文設定：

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

`source` 和 `output` 分別是以下項目的別名： `root_dir` 和 `translations_dir`.
共用路徑解析器會自動排除巢狀位於
來源目錄內的輸出目錄。上下文字串或 UTF-8 上下文檔案會插入在
強制語法保留規則之後、來源內容之前。

在每個翻譯階段並行翻譯文字檔案：

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` 必須是正整數，預設為 `1`。它限制同時進行的
檔案/語言工作數量，包括過時翻譯及只翻譯 README 的語言。
圖片維持現有的並行處理方式，而各個根目錄和群組仍會
依序執行。請選擇符合供應商配額的限制；這不是
每分鐘請求數的速率限制器。即使工作未按順序完成，結果仍會對應至其輸入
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

事件使用具版本號的結構描述 `co-op.translation.event.v1`。整合應
依賴穩定欄位，例如 `type` 和 `stage_key`，而非供人閱讀的
主控台文字或 `stage_label`。每個事件都包含 `schema`, `type`,
`run_id`和 `timestamp`；依類型而定的欄位包括檔案和語言、
重試區塊和嘗試次數、階段進度、估計值，以及最終翻譯和
失敗數量。事件不包含供應商憑證、提示詞或
翻譯後的文件內容。

設定 `plan_json_path` 時，計劃會使用
`co-op.translation.plan.v1`。它會記錄解析後的路徑、納入及排除
模式、語言、新增/過時/目前的檔案與語言組合、估計值，以及
是否需要存取供應商。多根目錄計劃包含一個 `plans`
陣列，內有各根目錄的記錄。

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

當每種語言都應包含巢狀子目錄時，使用逐語言預留位置：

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

如果以下項目均未設定： `markdown`, `notebook`或 `images` ，API 會翻譯所有支援的類型：Markdown、notebook 和圖片。

<a id="configure-markdown-recovery-models"></a>

**設定 Markdown 復原模型**

傳入第一個已設定的 Azure OpenAI 資源中的部署名稱，以選擇
Python 翻譯執行所用的主要模型和復原模型。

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

當主要部署對某區塊的輸出檢查失敗兩次時，Co-op
Translator 會為該區塊使用一次復原部署。如果翻譯器
已驗證區塊的開頭，便只會傳送缺失部分。預算
適用於本次執行中的所有檔案和群組。當要求翻譯成多種語言時，
預算會平均分配，任何額外呼叫會按
請求順序分配。如果語言數量超過預算，只要本次執行仍有預算，
每種語言都可以使用一次呼叫。

當連結或程式碼位置驗證失敗時，重試會翻譯可編輯的
文字片段，將其重新組合至原始 Markdown 中，並驗證
結果。明確指定 Markdown 模型路由時，驗證會保留每行受保護
連結及程式碼標記的原有順序，並拒絕在這些標記之外新加入的
Markdown 程式碼。

### 使用翻譯狀態供應者保留已接受的人工編輯

預設情況下，Co-op Translator 以檔案為單位繼續執行。來源雜湊值
相符的已完成檔案會被跳過，失敗的檔案會在下次
執行時重試。當 Markdown 來源已過時，整個翻譯檔案會重新產生。
目前不提供持久化的區塊層級續傳狀態。託管
整合可選擇傳入 `TranslationStateProvider` ，以保留
未變更來源區塊中的人工編輯。

供應者提供上次已接受的來源/目標組合，並記錄每個新的
候選結果。是否接受仍由整合方負責，例如
在翻譯拉取請求合併後：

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

對於具有有效已接受基準的 Markdown 檔案，Co-op Translator 會對齊
頂層 Markdown 區塊。未變更的來源區塊會重用目前的翻譯
區塊，包括人工編輯；變更或新增的來源區塊會送去
翻譯；已刪除的來源區塊會被移除。如果對齊結果有歧義、
目標結構已變更、區塊翻譯無效，或沒有可用的
基準，Co-op Translator 會安全地回退至現有的整檔
翻譯流程。

此 API 儲存的是文件翻譯狀態，而非跨文件的詞組或
片段翻譯記憶庫。目前適用於 Markdown 專案
翻譯。Notebook 和圖片的行為維持不變。傳入 `update=True`
仍會要求完整重新產生。

如果一個或多個檔案無法翻譯， `run_translation` 會在專案工作流程完成後引發
`PartialTranslationError` ，而不是
在輸出缺失的情況下回報執行成功。其 `translated`, `failed`,
和 `errors` 欄位描述部分結果。整合應保留
失敗檔案先前已接受的翻譯狀態。

## 審查翻譯輸出

`run_review` 執行確定性翻譯檢查，無需 LLM 或 Vision 憑證。

!!! note "測試版"
    `run_review` 是測試版的確定性審查 API。它不會呼叫模型供應商或寫入檔案，但檢查及問題的結構描述可能會有所變更。

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

僅翻譯 README 後，使用相同範圍進行審查：

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` 只審查 `README.md` 在每個已設定來源根目錄下的檔案，
包括自訂 `groups` 及輸出目錄。其他文件和巢狀
README 均被排除。缺少來源 README 時會引發 `ValueError`；
翻譯檢查失敗時會引發 `RuntimeError`.

只審查相對於基準參照已變更的檔案，並輸出 GitHub 風格的結果：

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

## 可複製貼上的 API 範例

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

Markdown 翻譯會在將文字傳送至模型前，保護圍欄式、縮排及行內程式碼、HTTP(S) 網址、
GitHub 片段目標、Markdown 連結和圖片目標，以及
`href`/`src` HTML 屬性。可見的連結
標籤、HTML 文字及周圍的文字仍可翻譯。請將環境
變數名稱、shell 指令、檔案路徑及程式識別符放在行內程式碼
區段中，或透過 `context` 或以下項目提供明確的保留指引：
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

保留詞彙表用詞：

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

## 公開入口點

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

內容翻譯 API 適用於已在記憶體中載入內容的整合，例如編輯器擴充功能、MCP 工具、notebook 處理器或自訂管線。

| 函式 | 輸入 | 輸出 | 檔案輸入/輸出 | 備註 |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | 否 | 非同步。只翻譯 Markdown 內容，不會重寫連結、寫入中繼資料或附加免責聲明。 |
| `translate_notebook_content` | Notebook JSON `str` 或 `dict` | Notebook JSON `str` | 否 | 非同步。翻譯 Markdown 儲存格並保留非 Markdown 儲存格，不會重寫連結、寫入中繼資料或附加免責聲明。 |
| `translate_image_content` | 圖片路徑 | `PIL.Image.Image` | 只讀取來源圖片 | 同步執行。擷取並翻譯圖片文字，然後傳回已呈現的圖片。此操作不會儲存已翻譯的圖片中繼資料。 |

`translate_markdown_content` 以及 `translate_notebook_content` 可透過各自的選項接受選填的 `source_path` 。路徑會作為上下文傳遞給翻譯器；呼叫端仍須負責在翻譯後進行任何專案專屬的路徑改寫。

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

也可以字典形式傳遞相同的選項：

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## 代理輔助翻譯 API

代理輔助 API 不會透過 Co-op Translator 呼叫已設定的 LLM 提供者。它們會準備 Markdown 或筆記本區塊，供主機代理翻譯，然後從已翻譯的區塊重建最終內容。

| 函式 | 用途 |
| --- | --- |
| `start_markdown_agent_translation` | 傳回包含區塊、提示及重建狀態的獨立 Markdown 工作項目。 |
| `finish_markdown_agent_translation` | 根據工作項目及主機代理翻譯的區塊重建 Markdown。 |
| `start_notebook_agent_translation` | 傳回包含 Markdown 儲存格區塊的筆記本工作項目，供主機代理翻譯。 |
| `finish_notebook_agent_translation` | 重建筆記本 JSON，同時保留程式碼儲存格、輸出及中繼資料。 |

此工作流程主要供 MCP 主機使用。如果需要由 Co-op Translator 管理提供者呼叫，以翻譯正式環境中的儲存庫，請使用 `translate_markdown_content`, `translate_notebook_content`，或 `run_translation`.

## 路徑改寫 API

路徑改寫 API 不會執行翻譯。呼叫端得知來源路徑、已翻譯的目標路徑及專案配置後，這些 API 會更新連結及 frontmatter 路徑。

| 函式 | 範圍 | 備註 |
| --- | --- | --- |
| `rewrite_markdown_paths` | Markdown 內文及 frontmatter | 改寫 Markdown 連結及受支援的 frontmatter 路徑欄位，以指向已翻譯的目標。 |
| `rewrite_notebook_paths` | 筆記本 JSON 中的 Markdown 儲存格 | 對每個 Markdown 儲存格套用 Markdown 路徑改寫，並讓非 Markdown 儲存格保持不變。 |

此 `policy` 參數可以是包含以下欄位的字典：

| 欄位 | 必填 | 用途 |
| --- | --- | --- |
| `language_code` | 是 | 目標語言代碼，例如 `"ko"` 或 `"pt-BR"`. |
| `root_dir` | 否 | 來源專案根目錄。預設為 `"."`. |
| `translations_dir` | 否 | 文字翻譯輸出目錄。預設為 `translations` 下的 `root_dir`. |
| `translated_images_dir` | 否 | 已翻譯圖片輸出目錄。預設為 `translated_images` 下的 `root_dir`. |
| `translation_types` | 否 | 已啟用的翻譯類型。預設為 Markdown、筆記本及圖片。 |
| `lang_subdir` | 否 | 每個語言資料夾底下的選填子目錄。 |

## 專案翻譯參數

| 參數 | 類型 | 預設值 | 用途 |
| --- | --- | --- | --- |
| `language_codes` | `str` | 必填 | 以空格分隔的目標語言代碼，例如 `"ko ja fr"`、或 `"all"`。別名代碼會正規化為標準 BCP 47 值。 |
| `root_dir` | `str` | `"."` | 單一翻譯目標的專案根目錄。若提供 `root_dirs` 或 `groups` ，則會忽略此項。 |
| `source` | `str \| Path \| None` | `None` | 單一翻譯目標中 `root_dir` 的別名。 |
| `update` | `bool` | `False` | 刪除並重新建立所選語言的現有翻譯。 |
| `images` | `bool` | `False` | 使用 [已設定的提供者](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | 納入 Markdown 翻譯。 |
| `notebook` | `bool` | `False` | 納入 Jupyter 筆記本翻譯。 |
| `debug` | `bool` | `False` | 啟用偵錯記錄。 |
| `save_logs` | `bool` | `False` | 在根目錄下儲存 DEBUG 等級的記錄檔 `logs/` 目錄。 |
| `yes` | `bool` | `True` | 在程式化及 CI 用途中自動確認提示。 |
| `add_disclaimer` | `bool` | `False` | 在已翻譯的 Markdown 及筆記本中加入機器翻譯免責聲明。 |
| `translations_dir` | `str \| None` | `None` | 自訂文字翻譯輸出目錄。相對路徑會以各根目錄為基準解析。 |
| `output` | `str \| Path \| None` | `None` | 的別名 `translations_dir`. |
| `image_dir` | `str \| None` | `None` | 自訂已翻譯圖片輸出目錄。相對路徑會以各根目錄為基準解析。 |
| `root_dirs` | `Iterable[str] \| None` | `None` | 共用相同輸出設定的多個根目錄。 |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | 明確指定的 `(root_dir, translations_dir)` 配對。優先於 `root_dirs`. |
| `repo_url` | `str \| None` | `None` | 呈現 README 語言表格指引時使用的儲存庫 URL。 |
| `glossaries` | `Iterable[str] \| None` | `None` | 翻譯期間須保留的詞彙表詞條。重複及空白詞條會經正規化處理。 |
| `dry_run` | `bool` | `False` | 估算翻譯量並預覽遷移行為，而不寫入檔案。 |
| `concurrency` | `int` | `1` | 每個階段中同時處理的文字檔/語言翻譯數量上限。必須為正整數；不會變更圖片並行數。 |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | 選填的 Azure 部署名稱，以及用於 Markdown 區塊復原的整次執行預算。 |
| `include` | `Iterable[str] \| None` | `None` | 納入符合任何指定 glob 模式的來源路徑。 |
| `exclude` | `Iterable[str] \| None` | `None` | 排除符合任何指定 glob 模式的來源路徑。若解析後的輸出樹位於來源目錄之下，則一律排除。 |
| `context` | `str \| None` | `None` | 在強制語法規則之後套用的術語及風格指引。 |
| `context_file` | `str \| Path \| None` | `None` | 包含翻譯上下文的 UTF-8 檔案。若同時設定 `context` ，則會將檔案內容附加在其後。 |
| `progress_callback` | `Callable \| None` | `None` | 接收 `co-op.translation.event.v1` 物件。 |
| `json_events_path` | `str \| Path \| None` | `None` | 以 NDJSON 格式寫入進度事件。試執行期間不會啟用。 |
| `plan_json_path` | `str \| Path \| None` | `None` | 寫入 `co-op.translation.plan.v1` 計劃，包括試執行期間。 |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | 供增量 Markdown 更新使用的選填已接受基準及候選項持久化介面卡。省略此項即可保留現有的整檔處理行為。 |

## 審查參數

`run_review` 刻意盡可能與 `run_translation` 簽章保持一致，讓自動化系統能以最少的分支切換翻譯及審查工作流程。

| 參數 | 類型 | 預設值 | 用途 |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | 要審查的目標語言資料夾。接受以空格分隔的字串及可迭代物件。 `"all"` 會審查所有已發現的翻譯語言。 |
| `root_dir` | `str` | `"."` | 單一審查目標的專案根目錄。若提供 `root_dirs` 或 `groups` ，則會忽略此項。 |
| `markdown` | `bool` | `False` | 納入 Markdown 及 MDX 來源檔案。 |
| `notebook` | `bool` | `False` | 納入 Jupyter 筆記本來源檔案。 |
| `images` | `bool` | `False` | 為與翻譯選項保持一致而保留。會從 Markdown 檢查圖片連結參照。 |
| `translations_dir` | `str \| None` | `None` | 自訂文字翻譯輸出目錄。相對路徑會以各根目錄為基準解析。 |
| `include` | `Iterable[str] \| None` | `None` | 納入符合任何指定 glob 模式的來源路徑。 |
| `exclude` | `Iterable[str] \| None` | `None` | 排除符合任何指定 glob 模式的來源路徑。巢狀輸出樹會自動排除。 |
| `root_dirs` | `Iterable[str] \| None` | `None` | 共用相同輸出設定的多個根目錄。 |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | 明確指定的 `(root_dir, translations_dir)` 配對。優先於 `root_dirs`. |
| `changed_from` | `str \| None` | `None` | 用於將審查範圍限於已變更來源檔案的 Git 參照。 |
| `readme_only` | `bool` | `False` | 只審查每個來源根目錄下的 `README.md` 。若來源 README 不存在，則會引發 `ValueError`. |
| `output_format` | `str` | `"text"` | 審查輸出格式。支援的值為 `"text"`, `"github"`、及 `"json"`. |
| `fail_on_warnings` | `bool` | `False` | 除錯誤外，亦將警告視為失敗。 |
| `debug` | `bool` | `False` | 啟用偵錯記錄。 |
| `save_logs` | `bool` | `False` | 在根目錄下儲存 DEBUG 等級的記錄檔 `logs/` 目錄。 |

如果 `markdown`, `notebook`、或 `images` 均未設定，API 會在適用情況下審查 Markdown、筆記本及圖片連結參照。審查不會呼叫 LLM 提供者，也不需要 API 金鑰。

JSON 審查輸出使用 `co-op.translation.verification.v1`。報告內容包括
已解析的來源檔案及語言、狀態及問題數目、以下項目的布林值：
來源是否為最新、Markdown 結構、表面上的完整程度、受保護的
常值及連結，然後是結構化問題記錄。缺少區塊、
重複區塊及疑似未翻譯文字的偵測會使用確定性
啟發式方法。這些檢查會標示可能的損壞或遺漏；它們不會衡量
語言正確性或風格品質。

## 設定要求

使用提供者的翻譯 API 必須先設定提供者，才能進行翻譯：

- Markdown 及筆記本翻譯需要 LLM 提供者。請設定 Azure OpenAI、OpenAI 或 Anthropic。
- 圖片翻譯使用 [已設定的圖片提供者](configuration.md#azure-ai-vision).
- `run_translation` 會在專案翻譯開始前執行輕量級連線檢查。
- 代理輔助 `start_*_agent_translation` 及 `finish_*_agent_translation` API 不會呼叫 Co-op Translator 的 LLM 提供者。主機應用程式或 MCP 代理會翻譯已準備好的區塊。
- `rewrite_markdown_paths`, `rewrite_notebook_paths`以及 `run_review` 均為確定性操作，且不需要提供者認證資料。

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

`ANTHROPIC_BASE_URL` 以及 `ANTHROPIC_MAX_TOKENS` 為選填項目。從 Co-op Translator 0.22.0 開始，Microsoft Agent Framework 是所有提供者的預設模型用戶端。仍可暫時選用 Semantic Kernel `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`，但這樣做會發出棄用警告；請參閱 [設定](configuration.md#model-client-backend) ，了解分階段移除計劃。

圖片預設使用 [Azure OpenAI 上的 GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)。如要改用獨立的 OCR，請按以下方式設定 Document Intelligence Read。

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` 具確定性，且不需要 LLM 或 Azure AI Vision 設定。

## 行為說明

- 內容翻譯 API 會將翻譯與專案路徑重寫分開處理。當 `rewrite_markdown_paths` 或 `rewrite_notebook_paths` 需要調整已翻譯內容中的專案相對連結以符合目標位置時，請明確呼叫。
- 專案協調 API 會在內容翻譯上加入專案層級的行為，包括檔案搜尋、寫入、路徑重寫、metadata、清理，以及可選的免責聲明。
- `run_translation` 會透過與 CLI 使用相同、以 Rich 為後端的報告器列印進度和估算摘要。非互動式輸出會改用純文字。
- `dry_run=True` 會使用虛擬 README 更新計算估算，但不會寫入 README 或翻譯檔案。
- `groups` 會依序處理。開始工作前會列印一份總體估算。
- 選取圖片翻譯時，若未設定 Vision，會在開始翻譯前引發錯誤。
- 系統會偵測現有的別名語言資料夾，並可在執行期間將其遷移為標準語言資料夾名稱。
- `run_review` 在找不到已翻譯檔案、翻譯 metadata 缺失或過時、Markdown frontmatter 格式錯誤/程式碼圍欄格式錯誤，以及已翻譯的 notebook JSON 無效時，會失敗。
- `run_review` 預設會將找不到本機 Markdown 和圖片連結目標的情況列為警告。

## 內部呼叫路徑

API 會委派給 CLI 使用的相同核心實作：

翻譯：

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`，或 `translate_image_content` 用於記憶體內翻譯。
2. `co_op_translator.api.translation.rewrite_markdown_paths` 或 `rewrite_notebook_paths` 用於明確的路徑後處理。
3. `co_op_translator.api.translation.run_translation` 用於完整的專案協調。
4. `co_op_translator.config.Config`, `LLMConfig`，以及 `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. 用於 Markdown、notebook 和圖片的專用專案翻譯 mixin。
8. 位於以下位置的 Markdown、notebook、文字和圖片翻譯器 `co_op_translator.core`.

審查：

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. 位於以下位置的確定性檢查 `co_op_translator.review.checks`

以下類別對維護人員很有用，但不屬於套件層級穩定 API 的匯出項目。

| 類別 | 模組 | 職責 |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | 協調專案層級的翻譯、目錄管理、各語言 metadata 正規化，以及委派給 Markdown、notebook 和圖片翻譯器。 |
| `TranslationManager` | `co_op_translator.core.project.translation` | 執行 Markdown、notebook、圖片、過時項目偵測和翻譯 metadata 更新的非同步檔案處理工作。 |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | 協調 Markdown 檔案讀取、內容翻譯、路徑重寫、metadata、免責聲明和寫入。 |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | 協調 notebook 檔案讀取、Markdown 儲存格翻譯、路徑重寫、metadata、免責聲明和寫入。 |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | 協調來源圖片搜尋、圖片翻譯、輸出路徑、metadata 和寫入。 |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | 搜尋已翻譯的 Markdown 配對、評估翻譯品質，並讀取用於低信心修復工作流程的信心 metadata。 |
| `ReviewRunner` | `co_op_translator.review.runner` | 協調來源檔案、目標語言和已設定翻譯根目錄的確定性審查檢查。 |
| `ReviewTarget` | `co_op_translator.review.targets` | 描述來源根目錄，以及針對該根目錄進行審查的翻譯輸出目錄。 |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | 偵測舊有的別名語言資料夾，並準備標準 BCP 47 資料夾遷移計劃。 |
| `Config` | `co_op_translator.config.base_config` | 載入 `.env` 檔案，並檢查必要的 LLM 和可選的 Vision 提供者是否已設定。 |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | 自動偵測 Azure OpenAI、OpenAI 或 Anthropic，驗證必要的環境變數，並執行提供者連線檢查。 |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | 偵測所選的圖片提供者，並執行圖片翻譯的連線檢查。 |
# Python API

稳定的公共 Python API 导出自 `co_op_translator.api`。大多数集成使用以下工作流之一：

| 场景 | 适用情况 | 主要 API |
| --- | --- | --- |
| 翻译单个文件或文档 | 您的应用程序读取源内容，调用 Co-op Translator 进行翻译，并决定将结果保存到何处。 | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| 为宿主代理翻译准备内容 | 您的 MCP 宿主或应用程序模型将翻译各个分块，而 Co-op Translator 负责分块和重组。 | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| 翻译整个代码仓库 | 您希望 Python API 像 CLI 一样处理发现、输出路径、元数据、清理和写入。 | `run_translation` |

位于 `core`, `config`, `review`和 `utils` 下的大多数底层模块都是这些 API 入口点使用的实现细节。

MCP 客户端通过 [MCP 服务器](mcp.md)使用相同的公共 API。直接调用 Python 时请使用本页面，向代理或编辑器提供 Co-op Translator 时请参阅 MCP 指南。如果您正在选择 CLI、Python API 或 MCP，请先阅读 [选择工作流](workflows.md).

## 首次使用 API 的流程

如果您从 Python 代码调用 Co-op Translator，请从这里开始：

1. 按照 [配置](configuration.md)中的说明配置 LLM 提供商，除非您只是为宿主代理翻译准备 Markdown 或笔记本分块。
2. 确定是否由您的应用程序负责文件输入/输出。
3. 当应用程序读取和写入单个文件时，请使用内容 API。
4. 当需要 Co-op Translator 像 CLI 一样处理代码仓库时，请使用 `run_translation` 。
5. 如果需要在自动化流程中进行确定性检查，请在翻译后使用 `run_review` 。

| 目标 | 建议使用的 API |
| --- | --- |
| 翻译一个 Markdown 字符串或文件 | `translate_markdown_content` |
| 翻译一个笔记本载荷 | `translate_notebook_content` |
| 翻译一张图像 | `translate_image_content` |
| 让宿主代理翻译 Markdown 或笔记本分块 | `start_markdown_agent_translation` 或 `start_notebook_agent_translation` |
| 选择输出路径后重写翻译内容中的链接 | `rewrite_markdown_paths` 或 `rewrite_notebook_paths` |
| 翻译整个代码仓库 | `run_translation` |
| 检查翻译输出 | `run_review` |

## 场景 1：翻译单个文件或文档

如果您已有文件、编辑器缓冲区、笔记本载荷、MCP 请求或自定义流水线输入，请使用此工作流。您的代码负责文件输入/输出：

1. 读取源内容。
2. 调用内容翻译 API。
3. 如果翻译后的内容将写入项目翻译文件夹，可以选择调用路径重写 API。
4. 从应用程序保存或返回结果。

内容翻译 API 不会执行项目发现、写入元数据、附加免责声明或自动重写链接。

### Markdown 文件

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

如果翻译后的 Markdown 不会放在 Co-op Translator 项目布局中，请跳过 `rewrite_markdown_paths` 并直接保存翻译后的字符串。

### 笔记本文件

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

`translate_notebook_content` 翻译 Markdown 单元格并保留非 Markdown 单元格。路径重写仅应用于 Markdown 单元格。

### 图像文件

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

`translate_image_content` 读取源图像并返回渲染后的 `PIL.Image.Image`。它不会写入翻译后的图像元数据。

## 场景 2：翻译整个代码仓库

如果您希望 Python API 的行为与 `translate` CLI 一致，请使用此工作流。 `run_translation` 会发现受支持的文件、翻译选定的内容类型、重写路径、写入输出文件、更新元数据，并执行清理等翻译维护任务。

`run_translation` 是首选的项目编排入口点。 `translate_project` 作为兼容性别名导出，行为相同。

将当前代码仓库中的 Markdown 文件翻译成韩语和日语：

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

仅翻译指定项目根目录中的笔记本：

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

预览翻译量而不写入文件：

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

为代理运行显式指定源、输出、发现和上下文设置：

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

`source` 和 `output` 分别是以下项的别名： `root_dir` 和 `translations_dir`.
共享路径解析器会自动排除嵌套在源目录
内的输出目录。上下文字符串或 UTF-8 上下文文件会插入在
强制语法保留规则之后、源内容之前。

在每个翻译阶段并发翻译文本文件：

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` 必须是正整数，默认值为 `1`。它限制同时运行的
文件/语言任务数量，包括过期翻译和仅翻译 README 的语言。
图像保留原有的并发方式，根目录和分组仍然
顺序运行。请选择适合提供商配额的限制；这不是
每分钟请求数限速器。即使任务乱序完成，结果仍与其输入
文件/语言对关联。

为集成记录结构化进度事件：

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

事件使用带版本的架构 `co-op.translation.event.v1`。集成应当
依赖稳定字段，例如 `type` 和 `stage_key`，而不是面向用户的
控制台文本或 `stage_label`。每个事件都包含 `schema`, `type`,
`run_id`和 `timestamp`；特定类型的字段包括文件和语言、
重试块和尝试次数、阶段进度、估算值，以及最终的翻译成功和
失败数量。事件不包含提供商凭据、提示词或
翻译后的文档内容。

设置 `plan_json_path` 时，计划使用
`co-op.translation.plan.v1`。它记录解析后的路径、包含和排除
模式、语言、新增/过期/最新的文件与语言对、估算值以及
是否需要访问提供商。多根目录计划包含一个 `plans`
数组，其中每个元素对应一个根目录的记录。

通过一次调用翻译多个内容根目录：

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

将翻译结果写入显式指定的输出组：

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

当每种语言都应包含嵌套子目录时，使用按语言区分的占位符：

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

如果 `markdown`, `notebook`或 `images` 均未设置，API 会翻译所有受支持的类型：Markdown、笔记本和图像。

<a id="configure-markdown-recovery-models"></a>

**配置 Markdown 恢复模型**

传入第一个已配置的 Azure OpenAI 资源中的部署名称，为 Python 翻译运行
选择主模型和恢复模型。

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

当主部署连续两次未通过某个分块的输出检查时，Co-op
Translator 会对该分块使用一次恢复部署。如果翻译器
已验证分块的开头，则只发送缺失的部分。预算
适用于本次运行中的所有文件和分组。请求多种语言时，
预算会平均分配，额外的调用次数按
请求顺序分配。如果语言数量超过预算，只要本次运行仍有预算，
每种语言都可以使用一次调用。

当链接或代码位置验证失败时，重试会翻译可编辑的
文本片段，将其重新组装到原始 Markdown 中，然后验证
结果。显式指定 Markdown 模型路由时，验证会保留每行中受保护的
链接和代码标记的原始顺序，并拒绝在这些标记之外新引入的
Markdown 代码。

### 使用翻译状态提供程序保留已接受的人工编辑

默认情况下，Co-op Translator 以文件为单位恢复进度。源文件哈希匹配的
已完成文件会被跳过，失败的文件会在下次
运行时重试。当 Markdown 源文件过期时，整个翻译文件会重新生成。
目前尚不支持持久化的块级恢复状态。托管
集成可以选择传入 `TranslationStateProvider` ，以保留
未更改的源块中的人工编辑。

提供程序提供上次接受的源文件/目标文件对，并记录每个新的
候选结果。是否接受仍由集成方负责，例如
在翻译拉取请求合并之后：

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

对于具有有效已接受基线的 Markdown 文件，Co-op Translator 会对齐
顶层 Markdown 块。未更改的源块会复用当前翻译
块，包括人工编辑；更改或新增的源块会被发送
翻译；删除的源块会被移除。如果对齐存在歧义、
目标结构发生变化、块翻译无效或没有可用的基线，
Co-op Translator 会安全地回退到现有的整文件
翻译流程。

此 API 存储文档翻译状态，而不是跨文档的短语或
片段翻译记忆。目前它适用于 Markdown 项目
翻译。笔记本和图像的行为不变。传入 `update=True`
仍会请求完整重新生成。

如果一个或多个文件无法翻译， `run_translation` 会在项目工作流结束后引发
`PartialTranslationError` ，而不是
在输出缺失的情况下报告运行成功。其 `translated`, `failed`,
和 `errors` 字段描述部分结果。集成方应保留
失败文件之前已接受的翻译状态。

## 检查翻译输出

`run_review` 运行确定性翻译检查，无需 LLM 或 Vision 凭据。

!!! note "测试版"
    `run_review` 是测试版确定性检查 API。它不会调用模型提供商或写入文件，但检查内容和问题架构可能会发生变化。

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

仅翻译 README 后，使用相同范围进行检查：

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` 仅检查 `README.md` ，其范围为每个已配置源根目录下的文件，
包括自定义 `groups` 和输出目录。其他文档和嵌套的
README 文件均被排除。缺少源 README 会引发 `ValueError`；
翻译检查失败会引发 `RuntimeError`.

仅检查相对于基础引用发生更改的文件，并输出 GitHub 风格的结果：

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

## 可直接复制的 API 示例

翻译 Markdown 内容而不写入文件：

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

Markdown 翻译在将文本发送给模型之前，会保护围栏式、缩进式和行内代码、HTTP(S) URL、
GitHub 片段目标、Markdown 链接和图像目标，以及
`href`/`src` HTML 属性。可见的链接
标签、HTML 文本和周围的文本仍可翻译。请将环境
变量名、shell 命令、文件路径和编程标识符放在
行内代码中，或通过 `context` 或以下项提供明确的保留指导：
`context_file`.

翻译 Markdown 并重写链接：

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

从 Python 翻译代码仓库：

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

翻译多个根目录：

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

保留术语表中的术语：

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

## 公共入口点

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

## 内容翻译 API

内容翻译 API 面向内容已在内存中的集成，例如编辑器扩展、MCP 工具、笔记本处理器或自定义流水线。

| 函数 | 输入 | 输出 | 文件输入/输出 | 备注 |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | 否 | 异步。仅翻译 Markdown 内容。不会重写链接、写入元数据或附加免责声明。 |
| `translate_notebook_content` | 笔记本 JSON `str` 或 `dict` | 笔记本 JSON `str` | 否 | 异步。翻译 Markdown 单元格并保留非 Markdown 单元格。不会重写链接、写入元数据或附加免责声明。 |
| `translate_image_content` | 图像路径 | `PIL.Image.Image` | 仅读取源图像 | 同步执行。提取并翻译图像文本，然后返回渲染后的图像。不会保存已翻译的图像元数据。 |

`translate_markdown_content` 和 `translate_notebook_content` 接受可选的 `source_path` 通过各自的选项传入。路径会作为上下文传递给翻译器；调用方仍需负责在翻译后根据项目特定需求重写路径。

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

也可以将相同选项作为字典传入：

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## 代理辅助翻译 API

代理辅助 API 不会通过 Co-op Translator 调用配置的 LLM 提供商。它们会准备 Markdown 或笔记本分块，供宿主代理翻译，然后根据已翻译的分块重建最终内容。

| 函数 | 用途 |
| --- | --- |
| `start_markdown_agent_translation` | 返回包含分块、提示和重建状态的独立 Markdown 任务。 |
| `finish_markdown_agent_translation` | 根据任务和宿主代理翻译的分块重建 Markdown。 |
| `start_notebook_agent_translation` | 返回包含 Markdown 单元格分块的笔记本任务，供宿主代理翻译。 |
| `finish_notebook_agent_translation` | 重建笔记本 JSON，同时保留代码单元格、输出和元数据。 |

此工作流主要面向 MCP 宿主。如果需要由 Co-op Translator 管理提供商调用的生产级代码库翻译，请使用 `translate_markdown_content`, `translate_notebook_content`，或 `run_translation`.

## 路径重写 API

路径重写 API 不执行翻译。调用方确定源路径、已翻译的目标路径和项目布局后，这些 API 会更新链接和 frontmatter 路径。

| 函数 | 范围 | 备注 |
| --- | --- | --- |
| `rewrite_markdown_paths` | Markdown 正文和 frontmatter | 重写 Markdown 链接和受支持的 frontmatter 路径字段，以指向已翻译的目标。 |
| `rewrite_notebook_paths` | 笔记本 JSON 中的 Markdown 单元格 | 对每个 Markdown 单元格应用 Markdown 路径重写，并保持非 Markdown 单元格不变。 |

参数 `policy` 可以是包含以下字段的字典：

| 字段 | 必填 | 用途 |
| --- | --- | --- |
| `language_code` | 是 | 目标语言代码，例如 `"ko"` 或 `"pt-BR"`. |
| `root_dir` | 否 | 源项目根目录。默认为 `"."`. |
| `translations_dir` | 否 | 文本翻译输出目录。默认为 `translations` 下的目录 `root_dir`. |
| `translated_images_dir` | 否 | 已翻译图像输出目录。默认为 `translated_images` 下的目录 `root_dir`. |
| `translation_types` | 否 | 启用的翻译类型。默认为 Markdown、笔记本和图像。 |
| `lang_subdir` | 否 | 每个语言文件夹下的可选子目录。 |

## 项目翻译参数

| 参数 | 类型 | 默认值 | 用途 |
| --- | --- | --- | --- |
| `language_codes` | `str` | 必填 | 以空格分隔的目标语言代码，例如 `"ko ja fr"`、或 `"all"`。别名代码会规范化为规范的 BCP 47 值。 |
| `root_dir` | `str` | `"."` | 单个翻译目标的项目根目录。提供 `root_dirs` 或 `groups` 时会忽略此项。 |
| `source` | `str \| Path \| None` | `None` | 单个翻译目标的 `root_dir` 别名。 |
| `update` | `bool` | `False` | 删除并重新创建所选语言的现有译文。 |
| `images` | `bool` | `False` | 使用 [配置的提供商](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | 启用 Markdown 翻译。 |
| `notebook` | `bool` | `False` | 启用 Jupyter 笔记本翻译。 |
| `debug` | `bool` | `False` | 启用调试日志记录。 |
| `save_logs` | `bool` | `False` | 将 DEBUG 级别的日志文件保存到根目录下的 `logs/` 目录中。 |
| `yes` | `bool` | `True` | 在编程和 CI 使用场景中自动确认提示。 |
| `add_disclaimer` | `bool` | `False` | 在已翻译的 Markdown 和笔记本中添加机器翻译免责声明。 |
| `translations_dir` | `str \| None` | `None` | 自定义文本翻译输出目录。相对路径会根据每个根目录解析。 |
| `output` | `str \| Path \| None` | `None` | 的别名 `translations_dir`. |
| `image_dir` | `str \| None` | `None` | 自定义已翻译图像输出目录。相对路径会根据每个根目录解析。 |
| `root_dirs` | `Iterable[str] \| None` | `None` | 共享相同输出设置的多个根目录。 |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | 显式指定的 `(root_dir, translations_dir)` 对。优先级高于 `root_dirs`. |
| `repo_url` | `str \| None` | `None` | 在渲染 README 语言表格指南时使用的代码库 URL。 |
| `glossaries` | `Iterable[str] \| None` | `None` | 翻译期间需保留的术语。重复项和空白术语会被规范化。 |
| `dry_run` | `bool` | `False` | 估算翻译量并预览迁移行为，而不写入文件。 |
| `concurrency` | `int` | `1` | 每个阶段中同时处理的文本文件/语言翻译数。必须为正整数；不会改变图像并发数。 |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | 可选的 Azure 部署名称，以及适用于 Markdown 分块恢复的整次运行预算。 |
| `include` | `Iterable[str] \| None` | `None` | 包含与任一给定 glob 匹配的源路径。 |
| `exclude` | `Iterable[str] \| None` | `None` | 排除与任一给定 glob 匹配的源路径。如果解析后的输出树位于源目录内，则始终排除该输出树。 |
| `context` | `str \| None` | `None` | 在强制语法规则之后应用的术语和风格指南。 |
| `context_file` | `str \| Path \| None` | `None` | 包含翻译上下文的 UTF-8 文件。如果同时设置了 `context` ，则会将文件内容追加在其后。 |
| `progress_callback` | `Callable \| None` | `None` | 接收 `co-op.translation.event.v1` 对象。 |
| `json_events_path` | `str \| Path \| None` | `None` | 以 NDJSON 格式写入进度事件。试运行期间禁用。 |
| `plan_json_path` | `str \| Path \| None` | `None` | 写入一个 `co-op.translation.plan.v1` 计划，包括试运行期间。 |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | 用于增量 Markdown 更新的可选已接受基线和候选内容持久化适配器。不提供时，保留现有的整文件处理行为。 |

## 审校参数

`run_review` 在可行的情况下有意与 `run_translation` 签名保持一致，以便自动化流程只需最少的分支处理，即可在翻译和审校工作流之间切换。

| 参数 | 类型 | 默认值 | 用途 |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | 要审校的目标语言文件夹。接受以空格分隔的字符串和可迭代对象。 `"all"` 会审校所有发现的译文语言。 |
| `root_dir` | `str` | `"."` | 单个审校目标的项目根目录。提供 `root_dirs` 或 `groups` 时会忽略此项。 |
| `markdown` | `bool` | `False` | 包含 Markdown 和 MDX 源文件。 |
| `notebook` | `bool` | `False` | 包含 Jupyter 笔记本源文件。 |
| `images` | `bool` | `False` | 为与翻译选项保持一致而保留。图像链接引用会从 Markdown 中检查。 |
| `translations_dir` | `str \| None` | `None` | 自定义文本翻译输出目录。相对路径会根据每个根目录解析。 |
| `include` | `Iterable[str] \| None` | `None` | 包含与任一给定 glob 匹配的源路径。 |
| `exclude` | `Iterable[str] \| None` | `None` | 排除与任一给定 glob 匹配的源路径。嵌套的输出树会自动排除。 |
| `root_dirs` | `Iterable[str] \| None` | `None` | 共享相同输出设置的多个根目录。 |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | 显式指定的 `(root_dir, translations_dir)` 对。优先级高于 `root_dirs`. |
| `changed_from` | `str \| None` | `None` | 用于将审校范围限制为已更改源文件的 Git 引用。 |
| `readme_only` | `bool` | `False` | 仅审校每个源根目录下的 `README.md` 。如果源 README 不存在，则会引发 `ValueError`. |
| `output_format` | `str` | `"text"` | 审校输出格式。支持的值为 `"text"`, `"github"`、和 `"json"`. |
| `fail_on_warnings` | `bool` | `False` | 除错误外，也将警告视为失败。 |
| `debug` | `bool` | `False` | 启用调试日志记录。 |
| `save_logs` | `bool` | `False` | 将 DEBUG 级别的日志文件保存到根目录下的 `logs/` 目录中。 |

如果未设置任何 `markdown`, `notebook`、或 `images` ，则 API 会在适用时审校 Markdown、笔记本和图像链接引用。审校不会调用 LLM 提供商，也不需要 API 密钥。

JSON 审校输出使用 `co-op.translation.verification.v1`。它会报告
已解析的源文件和语言、状态和问题计数，以及以下项目的布尔值：
源文件是否为最新、Markdown 结构、内容表面上的完整性、受保护的
字面内容和链接；随后是结构化的问题记录。缺失区块、
重复区块和疑似未翻译文本的检测采用确定性
启发式方法。这些检查用于标记可能的损坏或遗漏；它们不衡量
语言正确性或风格质量。

## 配置要求

使用提供商的翻译 API 需要先配置提供商，然后才能进行翻译：

- Markdown 和笔记本翻译需要 LLM 提供商。请配置 Azure OpenAI、OpenAI 或 Anthropic。
- 图像翻译使用 [配置的图像提供商](configuration.md#azure-ai-vision).
- `run_translation` 会在项目翻译开始前执行轻量级连通性检查。
- 代理辅助 `start_*_agent_translation` 和 `finish_*_agent_translation` API 不会调用 Co-op Translator 的 LLM 提供商。宿主应用程序或 MCP 代理负责翻译已准备好的分块。
- `rewrite_markdown_paths`, `rewrite_notebook_paths`和 `run_review` 均为确定性操作，无需提供商凭据。

所需的 Azure OpenAI 变量：

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

所需的 OpenAI 变量：

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

所需的 Anthropic 变量：

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` 和 `ANTHROPIC_MAX_TOKENS` 均为可选。从 Co-op Translator 0.22.0 开始，Microsoft Agent Framework 是所有提供商的默认模型客户端。仍可临时选择 Semantic Kernel，方法是使用 `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`，但这样做会发出弃用警告；请参阅 [配置](configuration.md#model-client-backend) ，了解分阶段移除计划。

图像默认使用 [Azure OpenAI 上的 GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)。若要改用单独的 OCR，请按以下方式配置 Document Intelligence Read。

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` 具有确定性，且无需配置 LLM 或 Azure AI Vision。

## 行为说明

- 内容翻译 API 将翻译与项目路径重写分开。调用 `rewrite_markdown_paths` 或 `rewrite_notebook_paths` 当翻译后的内容需要根据目标位置调整项目相对链接时，显式调用。
- 项目编排 API 在内容翻译周围添加项目级行为，包括文件发现、写入、路径重写、元数据、清理和可选免责声明。
- `run_translation` 通过与 CLI 相同的 Rich 报告器打印进度和估算摘要。非交互式输出会回退为纯文本。
- `dry_run=True` 使用虚拟 README 更新计算估算值，但不会写入 README 或翻译文件。
- `groups` 会按顺序处理。开始工作前会打印一份汇总估算。
- 选择图像翻译时，如果缺少 Vision 配置，会在翻译开始前报错。
- 会检测现有的基于别名的语言文件夹，并可在运行过程中将其迁移为规范的语言文件夹名称。
- `run_review` 缺少已翻译文件、缺少或过期的翻译元数据、格式错误的 Markdown frontmatter/代码围栏，以及无效的已翻译笔记本 JSON 时会失败。
- `run_review` 默认会将缺失的本地 Markdown 和图像链接目标报告为警告。

## 内部调用路径

该 API 委托给与 CLI 相同的核心实现：

翻译：

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`，或 `translate_image_content` 用于内存中的翻译。
2. `co_op_translator.api.translation.rewrite_markdown_paths` 或 `rewrite_notebook_paths` 用于显式路径后处理。
3. `co_op_translator.api.translation.run_translation` 用于完整的项目编排。
4. `co_op_translator.config.Config`, `LLMConfig`，以及 `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. 用于 Markdown、笔记本和图像的专用项目翻译 mixin。
8. 位于 `co_op_translator.core`.

审查：

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. 下的确定性检查 `co_op_translator.review.checks`

以下类对维护者很有用，但不属于包级稳定 API 的导出内容。

| 类 | 模块 | 职责 |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | 协调项目级翻译、目录管理、按语言进行的元数据规范化，以及对 Markdown、笔记本和图像翻译器的委托。 |
| `TranslationManager` | `co_op_translator.core.project.translation` | 执行 Markdown、笔记本、图像、过期检测和翻译元数据更新的异步文件处理工作。 |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | 编排 Markdown 文件读取、内容翻译、路径重写、元数据、免责声明和写入。 |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | 编排笔记本文件读取、Markdown 单元格翻译、路径重写、元数据、免责声明和写入。 |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | 编排源图像发现、图像翻译、输出路径、元数据和写入。 |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | 查找已翻译的 Markdown 配对文件、评估翻译质量，并读取低置信度修复工作流所需的置信度元数据。 |
| `ReviewRunner` | `co_op_translator.review.runner` | 协调针对源文件、目标语言和已配置翻译根目录的确定性审查检查。 |
| `ReviewTarget` | `co_op_translator.review.targets` | 描述源根目录以及针对该根目录进行审查的翻译输出目录。 |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | 检测旧版别名语言文件夹，并准备规范的 BCP 47 文件夹迁移计划。 |
| `Config` | `co_op_translator.config.base_config` | 加载 `.env` 文件，并检查所需的 LLM 和可选 Vision 提供方是否已配置。 |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | 自动检测 Azure OpenAI、OpenAI 或 Anthropic，验证必需的环境变量，并运行提供方连接检查。 |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | 检测所选图像提供方，并运行图像翻译的连接检查。 |
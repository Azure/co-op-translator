# 选择你的工作流

Co-op Translator 有三种使用方式：CLI、Python API 和 MCP 服务器。它们共享相同的翻译能力，但各自适用于不同的工作流。

在决定从哪里开始时，请参考此页面。

**如果你手动编辑翻译:** 默认的 CLI 和 Actions 工作流会完整重新翻译已更改的源文件，因此这些文件中的措辞可能会被覆盖。接受更新前请检查差异。如需在 Markdown 块级别保留已接受的编辑，请使用可选的 [Python API 翻译状态提供程序](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## 快速决策

| 如果你想要…… | 使用 | 从这里开始 |
| --- | --- | --- |
| 在终端中翻译或审阅代码库 | CLI | [CLI 参考](cli.md) |
| 将翻译功能添加到 Python 脚本、服务、笔记本或 CI 作业中 | Python API | [Python API](api.md) |
| 让 AI 智能体翻译或同步代码库文档 | 智能体技能 | [AI 智能体工作流](agents.md) |
| 让编辑器或兼容 MCP 的客户端调用翻译工具 | MCP 服务器 | [MCP 服务器](mcp.md) |
| 翻译应用已加载的单个 Markdown 文档、笔记本或图像 | Python API 或 MCP 服务器 | [Python API](api.md) 或 [MCP 服务器](mcp.md) |
| 使用标准输出文件夹和元数据翻译整个代码库 | CLI 或 `run_translation` | [CLI 参考](cli.md) 或 [Python API](api.md) |

## 适合使用 CLI 的情况

当由人员或 CI 作业通过 shell 驱动代码库翻译时，请选择 CLI。

如果你希望 Co-op Translator 自动发现项目文件、创建翻译输出、保留项目布局、更新元数据并运行审阅命令，那么 CLI 是最直接的选择。

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

此示例会翻译 Markdown 和笔记本。添加 `-img` 仅在配置好 [图像提供程序](configuration.md#azure-ai-vision)之后。若要首次仅翻译 Markdown，请按照 [首次翻译](first-translation.md).

适用情况：

- 你要在终端中翻译代码库。
- 你希望为 CI 或发布工作流使用可重复的命令。
- 你希望使用内置的项目发现、输出路径、元数据、清理和审阅功能。
- 相比编写 Python 代码，你更喜欢使用命令行界面。

## 适合使用 Python API 的情况

当你希望由自己的代码控制工作流时，请选择 Python API。

此 API 适用于应用程序、自动化脚本、笔记本、服务和自定义管道。你可以调用底层内容翻译 API 来处理单个文件，也可以运行与 CLI 相同的代码库级编排流程。

翻译单个 Markdown 文档并决定保存位置：

```python
import asyncio
from pathlib import Path

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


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
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

从 Python 运行代码库翻译：

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    notebook=True,
    images=False,
    dry_run=True,
)
```

适用情况：

- 你的应用程序已在读取文件、缓冲区、笔记本或图像字节。
- 你需要自定义验证、存储、日志记录、重试或审批流程。
- 你希望翻译单个文档、笔记本或图像，而不是处理整个代码库。
- 你希望翻译整个代码库，但通过 Python 自动化而非 shell 命令来完成。

## 适合使用 MCP 服务器的情况

当智能体、编辑器或兼容 MCP 的客户端需要调用 Co-op Translator 工具时，请选择 MCP 服务器。

在常规的本地设置中，用户无需手动让服务器持续运行。MCP 客户端会在需要这些工具时启动 `co-op-translator-mcp` ，并保持运行 `stdio` 。

智能体可以处理的用户请求示例：

- “将此 Markdown 文件翻译成韩语，并确保链接正确。”
- “使用智能体辅助的 MCP 工作流将此 Markdown 文件翻译成韩语，并使用你自己的模型翻译各个文本块。”
- “将此笔记本翻译成韩语，保留代码单元格，并使用 Co-op Translator MCP 重建笔记本。”
- “将此图像中的文字翻译成日语并保存结果。”
- “试运行一次将代码库翻译成西班牙语的任务，并告诉我会有哪些更改。”
- “检查韩语翻译输出是否为最新版本。”

对于 Markdown 和笔记本，MCP 可通过两种模式工作：

| 模式 | 适用情况 | 主要工具 |
| --- | --- | --- |
| 智能体辅助 | MCP 宿主智能体应使用自己的模型翻译文本块，无需 Co-op Translator 的 LLM 提供程序凭据。 | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| 提供程序支持 | Co-op Translator 应直接调用 Azure OpenAI、OpenAI 或 Anthropic。 | `translate_markdown_content`, `translate_notebook_content` |

MCP 提供程序支持的 Markdown 工具调用格式：

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Setup\n\nInstall Co-op Translator first.",
    "language_code": "ko",
    "options": {
      "source_path": "docs/setup.md"
    }
  }
}
```

MCP 图像工具调用格式：

```json
{
  "tool": "translate_image_content",
  "arguments": {
    "image_path": "assets/architecture.png",
    "language_code": "ko",
    "output_path": "translated_images/ko/assets/architecture.png"
  }
}
```

通过 MCP 进行的代码库翻译默认采用试运行模式：

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": ["ko"],
    "translate_markdown": true,
    "translate_notebooks": true,
    "translate_images": false,
    "dry_run": true
  }
}
```

适用情况：

- 你希望在智能体或编辑器中使用自然语言翻译工作流。
- 你希望翻译 Markdown 或笔记本，并由宿主智能体模型翻译预先整理好的文本块。
- 你希望智能体翻译选定内容，而不是整个代码库。
- 你希望在对整个代码库进行写入前增加审批步骤。
- 你希望通过一个界面使用 Markdown、笔记本、图像、审阅和路径重写工具。

## 它们如何配合使用

对于人工翻译代码库，CLI 是最佳默认选择。当工作流由你的代码掌控时，Python API 最合适。当工作流由智能体或编辑器掌控时，MCP 服务器最合适。

这三种方式都使用相同的公共 Co-op Translator API，因此你可以先从 CLI 开始，之后使用 Python 实现自动化，并在需要由智能体驱动的工作流时向 MCP 客户端提供相同的功能。
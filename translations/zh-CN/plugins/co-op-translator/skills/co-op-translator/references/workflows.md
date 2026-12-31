# 工作流命令

使用项目的 Python 环境，并从源代码根目录运行命令，
除非明确指定了根目录。将示例语言替换为
用户选择的语言。

## 仓库翻译与同步

对于默认的 Markdown 和 notebook `translations/<lang>/` 布局：

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

仅在 notebook 不在处理范围内时使用 `-md` 。如果没有内容类型标志，
翻译会包含图像，并且需要配置 Vision。
审查 CLI 会同时检查 Markdown 和 notebook；如需缩小审查范围，请使用 `run_review` 并
指定类型。发现错误时，审查会返回非零退出
状态；通过 Python 调用时则会引发 `RuntimeError` 。在将其视为执行失败之前，请检查
报告的问题。

第二条命令会调用提供方并写入文件。常规编排
还可能更新 README 语言表、迁移旧版语言文件夹，并
清理孤立的译文。检查最终差异。 `-y` 会移除交互式
提示；但不会扩大用户的授权范围。

结构化进度使用 `co-op.translation.event.v1`。请读取 `type`, `stage_key`,
`language`, `current_path`, `completed`，并在存在时读取 `total` 。计数按
阶段分别统计。请检查错误和最终审查结果，而不只是最后一个事件。
`--dry-run` 不会写入事件文件。

对于自定义布局，请使用公共 API。这样无需依赖较新版本的
CLI 输出目录标志：

```python
from co_op_translator.api import run_review, run_translation

settings = dict(
    language_codes="ko ja",
    root_dir="./docs",
    translations_dir="i18n",
    markdown=True,
)
run_translation(**settings, dry_run=True)
# After checking the preview, run these in the same environment:
run_translation(**settings, json_events_path="translation-events.ndjson")
run_translation(**settings, dry_run=True)
run_review(**settings)
```

仔细审查自定义布局：如果诊断将生成的译文视为源文件，请先检查文件发现规则和排除项，再解读计数。
不要为了让审查通过而删除译文或抑制整类警告。
对于现有 MCP，请使用

，并采用相同的设置和 `run_translation` 。若要执行已获授权的工作，请设置
`dry_run=true`和 `dry_run=false` 。请检查
`confirm_write=true`和 `ok`, `error`。之后使用 `events`。 `run_review`
工具名称可能带有特定于宿主的命名空间。

## 借助智能体处理 Markdown

公共 Python API 和 MCP 使用相同的 prepare/finish 契约。使用 Python 时，
请将作业和已翻译的文本块保存为 UTF-8 JSON，并放在源文件扫描目录之外，
以便不同命令共享状态。不要仅在内存中保留作业状态
并跨 shell 进程使用。

```python
from co_op_translator.api import (
    start_markdown_agent_translation,
    finish_markdown_agent_translation,
)

job = start_markdown_agent_translation(
    document=source_text,
    language_code="ko",
    source_path="docs/guide.md",
)
# Read job["chunks"]. Translate each chunk["source"] using chunk["prompt"].
# Keep every placeholder exactly as returned. Use chunk["id"] as chunk_id.
translated_chunks = [
    {"chunk_id": chunk_id, "translated_text": translated_text}
    for chunk_id, translated_text in completed_translations
]
result = finish_markdown_agent_translation(job, translated_chunks)
# Inspect result["warnings"], then use result["content"].
```

`source_text` 以及 `completed_translations` 上文所述的是宿主智能体提供的源文本和实际
译文。它们不会自动触发提供方调用
循环。如果目标路径更改了相对路径，请在保存前调用 `rewrite_markdown_paths`
，并检查改写后的代码示例：

```python
from co_op_translator.api import rewrite_markdown_paths

content = rewrite_markdown_paths(
    result["content"],
    source_path="docs/guide.md",
    target_path="translations/ko/docs/guide.md",
    policy={
        "language_code": "ko",
        "root_dir": ".",
        "translations_dir": "translations",
        "translation_types": ["markdown"],
    },
)
```

使用 MCP 时，将完整的原文 `job` 和译文文本块发送给
`finish_markdown_agent_translation`，然后写入返回的 `content`.

## 智能体辅助的 notebook

请改用 `start_notebook_agent_translation(notebook, language_code, source_path)` 和
`finish_notebook_agent_translation(job, translated_chunks)` 。翻译
返回的 Markdown 单元格文本块。保留单元格 ID、代码、输出、执行
次数和 notebook 元数据。路径发生变化时，请使用 `rewrite_notebook_paths` 。
finish 结果会将 JSON 字符串存储在 `result["notebook"]`中；Markdown
使用 `result["content"]`。请检查 `result["warnings"]`，解析 notebook
JSON，并将非 Markdown 单元格与源文件进行比较。

## 配置与当前参考资料

使用现有配置。仓库批处理需要 Azure OpenAI、OpenAI 或
Anthropic 凭据；图像文本还需要 Azure AI Vision。上文所述的宿主
智能体模式不使用这些提供方凭据。

- [提供方配置](https://azure.github.io/co-op-translator/configuration/)
- [Python API](https://azure.github.io/co-op-translator/api/)
- [MCP 设置与工具](https://azure.github.io/co-op-translator/mcp/)
- [CLI 参考](https://azure.github.io/co-op-translator/cli/)

如果行为有所不同，请查阅已安装版本的帮助信息和这些参考资料。
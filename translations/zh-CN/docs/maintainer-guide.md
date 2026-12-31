# 维护者指南

本页概述 API、CLI 和文档网站如何协同工作。

## 公共 API 边界

稳定的 Python API 从以下位置导出：

```python
co_op_translator.api
```

公共 API 分为内容翻译辅助工具、路径重写辅助工具、项目编排和审查：

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

`TranslationStateProvider` 是托管集成的持久化边界。
它必须将生成的候选项与已接受的基线分开，以确保
尚未合并的译文不会成为事实来源。

添加新的公共 API 时，请更新：

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- 相关 API 测试，位于 `tests/co_op_translator/`例如 `test_api.py` 或 `test_review_api.py`

避免将较低层的 `core` 模块记录为稳定 API，除非项目打算直接支持它们。

## CLI 入口点

该软件包定义了以下 Poetry 脚本：

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` 根据脚本名称进行分发：

- `translate` 调用 `co_op_translator.cli.translate.translate_command`
- `evaluate` 调用 `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` 调用 `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` 调用 `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` 绕过 `__main__.py` 并直接调用 `co_op_translator.mcp.server:main` 。

添加或更改 CLI 选项时，请更新：

- 相关的 `src/co_op_translator/cli/*.py` 命令
- `docs/cli.md`
- 如果行为发生变化，请更新 CLI 相关测试

## MCP 服务器

MCP 服务器的实现位于：

```python
co_op_translator.mcp.server
```

该服务器有意封装公共 Python API，而不是调用较低层的 `core` 模块。请保持此边界不变，以便 MCP 客户端、Python 调用方和 CLI 共享相同的行为。

添加或更改 MCP 工具时，请更新：

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` 如果公共 API 表面发生变化

仓库翻译工具可通过 MCP 由模型调用，并且能够写入许多文件。请将 `dry_run=True` 设为默认值，并要求 `confirm_write=True` 之后才能执行非 dry-run 项目翻译。

## 翻译流程

项目翻译的高级流程如下：

1. 解析 CLI 参数或 API 参数。
2. 使用 `LLMConfig`.
3. 验证 LLM 配置。选择图像翻译时，验证已配置的图像提供程序。
4. 规范化语言代码。
5. 检测旧版语言文件夹别名。
6. 估算翻译量。
7. 在适用时更新 README 中的语言/课程部分。
8. 将项目翻译委托给 `ProjectTranslator`.
9. `ProjectTranslator` 将文件处理委托给 `TranslationManager`.

`TranslationManager` 由专注于不同文件类型的 mixin 组成：

- `ProjectMarkdownTranslationMixin` 负责 Markdown 文件的读取、内容翻译、路径重写、元数据、免责声明和写入。
- `ProjectNotebookTranslationMixin` 负责 notebook 文件的读取、Markdown 单元格翻译、路径重写、元数据、免责声明和写入。
- `ProjectImageTranslationMixin` 负责图像发现、文本提取/与翻译、渲染后的图像写入及元数据。

较低层的内容 API 会跳过项目工作流：

1. `translate_markdown_content` 和 `translate_notebook_content` 仅翻译内存中的内容。
2. `translate_image_content` 翻译单张图像中的文本，并返回渲染后的图像对象。
3. `rewrite_markdown_paths` 和 `rewrite_notebook_paths` 是明确的后处理辅助工具。它们不执行翻译，也不写入项目文件。

## 审查流程

确定性的审查流程如下：

1. 解析 CLI 参数或 API 参数。
2. 规范化请求的语言代码。
3. 根据 `root_dir`, `root_dirs`或 `groups`.
4. 可使用 `--changed-from`.
5. 可选地限制源文件范围/图像路径。
6. 输出文本或 GitHub 风格的 Markdown。
7. 发现审查错误时以失败状态退出。

审查流程不需要 API 密钥，仍可用于本地检查或选择性启用的使用方 CI。本仓库不会在每个拉取请求上自动运行 `co-op-review` 。

## 更新固定版本的依赖项

更改 `pyproject.toml`中的依赖项后，运行 `poetry lock` 并使用 `poetry-plugin-export`重新生成两个导出文件。保留 SHA-256 哈希值。

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

如果导出器省略了额外名称，请保留 `az-ai-healthcheck[vision]` 和 `pyjwt[crypto]` 在 `requirements.txt` 中。运行 `python -m pytest tests/test_dependency_manifests.py` 以对照锁定文件检查版本、哈希值和额外依赖项。

构建、文档和 Poetry 引导环境分别使用独立的 `requirements-*.in` 文件。要刷新其中一个，请运行相应 `.txt` 标题下的命令，并使用 `--upgrade`。模糊测试任务在 `requirements-fuzz.txt`.

## 文档网站

文档网站的配置文件为：

```text
mkdocs.yml
requirements-docs.txt
docs/
```

该 `docs/` 目录是规范的文档源目录。除非项目有意引入另一个已发布的文档入口，否则不要在此目录之外添加面向最终用户的新指南。

在本地构建：

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

在本地预览：

```bash
python -m mkdocs serve
```

生成的网站写入 `site/`，该目录已被 git 忽略。

## GitHub Pages 工作流

`.github/workflows/docs.yml` 会在拉取请求中构建网站，并在推送到 `main`.

时部署网站。

```bash
pip install --require-hashes -r requirements-docs.txt
```

文档工作流只安装文档工具链。 `mkdocs.yml` 指向 `mkdocstrings` 中的 `src/` ，因此无需安装完整的运行时依赖集，即可从源代码树渲染公共 API 页面。如果未来的 API 文档需要在构建期间导入可选的运行时提供程序，请同时更新 `.github/workflows/docs.yml` 和本指南。

## 文档质量标准

合并文档更改前，请运行：

```bash
python -m mkdocs build --strict
git diff --check
```

使用严格构建，以便尽早发现失效链接、无效导航条目和 API 渲染问题。
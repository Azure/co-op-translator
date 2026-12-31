# 为 Co-op Translator 做贡献

## 你的首次贡献：无需编写代码

懂一门语言并发现了翻译问题？无需安装 Python、配置 API 或编写提示词，也能提供帮助。

提交一份 [翻译反馈报告](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml) 并分享以下信息：

1. 你正在审校哪种语言？
2. 你在哪里发现了问题？请附上文档链接和章节。
3. 原文和当前译文分别是什么？
4. 你会如何修改，为什么？如果不确定，请描述让你感到困惑的地方。

你也可以审阅他人的建议：说明该建议是否保留了原意、提供相关背景，并指出地区差异或术语差异。一个小例子就足以开始。请使用公开摘录，不要包含凭据或私人文档。

如果是针对某门课程的措辞修正，请使用该课程的贡献流程。如果是反复出现的翻译行为、结构损坏或可复用的语言规则，请在此处报告，并链接任何相关课程问题，而不要复制整段讨论。如果不确定，请说明；维护者可以帮助确定范围。

请参阅 [贡献语言改进](docs/language-contributions.md) 以了解日语社区报告和现有语言规则示例。即使你不提交代码更改，报告和审阅示例也是有价值的贡献。维护者在描述由此产生的修复时，应感谢报告者和审阅者。

## 拉取请求协议

本项目欢迎贡献和建议。大多数贡献都要求你同意一份
贡献者许可协议 (CLA) 声明你有权且确实授予我们
使用你所提交贡献的权利。详情请访问 https://cla.opensource.microsoft.com.

提交拉取请求时，CLA 机器人会自动判断你是否需要提供
CLA，并对 PR 做相应标记 (例如，状态检查、评论)。只需按照
机器人提供的说明操作即可。对于所有使用我们 CLA 的仓库，你只需完成一次。

## 开发环境设置

要为本项目设置开发环境，我们建议使用 Poetry 管理依赖项。我们使用 `pyproject.toml` 来管理项目依赖项，因此安装依赖项时应使用 Poetry。

### 创建虚拟环境

#### 使用 pip

```bash
python -m venv .venv
```

#### 使用 Poetry

安装依赖项时，Poetry 会创建并管理项目虚拟环境：

```bash
poetry install
```

### 激活虚拟环境

#### 适用于 pip 和 Poetry

- Windows：

    ```bash
    .venv\Scripts\activate.bat
    ```

- Mac/Linux：

    ```bash
    source .venv/bin/activate
    ```

#### 使用 Poetry

```bash
poetry shell
```

### 安装软件包及所需软件包

#### 使用 Poetry (来自 pyproject.toml)

```bash
poetry install
```

### 手动测试

提交 PR 之前，使用真实文档测试翻译功能非常重要：

1. 在根目录中创建一个测试目录：
    ```bash
    mkdir test_docs
    ```

2. 将一些要翻译的 Markdown 文档和图像复制到测试目录中。例如：
    ```bash
    cp /path/to/your/docs/*.md test_docs/
    cp /path/to/your/images/*.png test_docs/
    ```

3. 在本地安装软件包：
    ```bash
    pip install -e .
    ```

4. 对测试文档运行 Co-op Translator：
    ```bash
    python -m co_op_translator --language-codes ko --root-dir test_docs
    ```

5. 检查以下位置中的译文文件： `test_docs/translations` 和 `test_docs/translated_images` 以验证：
   - 翻译质量
   - 元数据注释是否正确
   - 是否保留了原始 Markdown 结构
   - 链接和图像是否正常工作

这种手动测试有助于确保你的更改在实际场景中正常运行。

### 环境变量

1. 创建一个 `.env` 文件，方法是复制提供的 `.env.template` 文件。
1. 按照说明填写环境变量。

> [!TIP]
>
> ### 其他开发环境选项
>
> 除了在本地运行项目外，你还可以使用 GitHub Codespaces 或 VS Code Dev Containers 来设置其他开发环境。
>
> #### GitHub Codespaces
>
> 你可以通过 GitHub Codespaces 在虚拟环境中运行这些示例，无需额外设置或配置。
>
> 按钮会在浏览器中打开一个基于 Web 的 VS Code 实例：
>
> 1. 打开模板 (这可能需要几分钟):
>
>     [![在 GitHub Codespaces 中打开](https://github.com/codespaces/badge.svg)](https://codespaces.new/azure/co-op-translator)
>
> #### 使用 VS Code Dev Containers 在本地运行
>
> ⚠️ 只有为 Docker Desktop 分配至少 16 GB 内存时，此选项才可用。如果内存不足 16 GB，可以尝试 [GitHub Codespaces 选项](#github-codespaces) 或 [在本地进行设置](#development-environment-setup).
>
> 另一个相关选项是 VS Code Dev Containers，它会使用以下组件在本地 VS Code 中打开项目： [Dev Containers 扩展](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers):
>
> 1. 启动 Docker Desktop (如果尚未安装，请先安装)
> 2. 打开项目：
>
>    [![在 Dev Containers 中打开](https://img.shields.io/static/v1?style=for-the-badge&label=Dev%20Containers&message=Open&color=blue&logo=visualstudiocode)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/azure/co-op-translator)


### 代码风格

我们使用 [Black](https://github.com/psf/black) 作为 Python 代码格式化工具，以保持整个项目代码风格一致。Black 是一种严格的代码格式化工具，可自动重新格式化 Python 代码，使其符合 Black 代码风格。

对于诸如 `__init__.py`这样的软件包重新导出模块，应优先使用显式导入和显式 `__all__` 列表，而不是通配符导入。

#### 配置

Black 配置在我们的 `pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
```

#### 安装 Black

你可以通过 Poetry (（推荐）) 或 pip 安装 Black：

##### 使用 Poetry

设置开发环境时会自动安装 Black：
```bash
poetry install
```

##### 使用 pip

如果你使用 pip，可以直接安装 Black：
```bash
pip install black
```

#### 使用 Black

##### 使用 Poetry

1. 格式化项目中的所有 Python 文件：
    ```bash
    poetry run black .
    ```

2. 格式化指定的文件或目录：
    ```bash
    poetry run black path/to/file_or_directory
    ```

##### 使用 pip

1. 格式化项目中的所有 Python 文件：
    ```bash
    black .
    ```

2. 格式化指定的文件或目录：
    ```bash
    black path/to/file_or_directory
    ```

> [!TIP]
> 我们建议设置编辑器，以便在保存时自动使用 Black 格式化代码。大多数现代编辑器都通过扩展或插件支持此功能。

## 运行 Co-op Translator

若要在你的环境中使用 Poetry 运行 Co-op Translator，请按以下步骤操作：

1. 进入要执行翻译测试的目录，或创建一个用于测试的临时文件夹。

2. 执行以下命令。将 `-l ko` 替换为你要翻译成的语言代码。 `-d` 标志表示调试模式。

    ```bash
    poetry run co-op-translator translate -l ko -d
    ```

> [!NOTE]
> 确保已激活 Poetry 环境 (poetry shell) 然后再运行命令。

## 贡献新语言

我们欢迎支持新语言的贡献。打开 PR 之前，请完成以下步骤，以便顺利进行审查。

1. 将语言添加到字体映射
   - 编辑 `src/co_op_translator/fonts/font_language_mappings.yml`
   - 添加一项：
     - `code`：类似 ISO 的语言代码 (例如， `vi`)
     - `name`：便于用户理解的显示名称
     - `font`：随 `src/co_op_translator/fonts/` 提供且支持该文字系统的字体
     - `rtl`: `true` 如果文字方向为从右到左则使用此值，否则使用 `false`

2. 添加所需字体文件 (如有需要)
   - 如果需要新字体，请确认其许可证兼容开源分发
   - 将字体文件添加到 `src/co_op_translator/fonts/`

3. 本地验证
   - 对少量样本运行翻译 (根据需要使用 Markdown、图像和笔记本)
   - 验证输出能否正确呈现，包括字体以及适用情况下的 RTL 布局

4. 更新文档
   - 确保该语言出现在 `docs/supported-languages.md`
   - 无需修改 `docs/readme-languages-template.md` ；它会根据受支持语言列表生成

5. 打开 PR
   - 说明所添加的语言以及任何字体/许可注意事项
   - 如有可能，附上渲染结果的屏幕截图

YAML 条目示例：

```yaml
new_lang(code):
  name: "New Language"
  font: "NotoSans-Medium.ttf"
  rtl: false
```

### 测试新语言

你可以运行以下命令来测试新语言：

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

## 维护者

### 提交消息和合并策略

为确保项目提交历史的一致性和清晰度，我们遵循特定的提交消息格式 <strong>用于最终提交消息</strong> 在使用 **Squash and Merge** 策略时。

当一个拉取请求 (PR) 合并后，单独的提交会被压缩为一个提交。最终提交消息应遵循以下格式，以保持历史记录整洁且一致。

#### 提交消息格式 (适用于 squash and merge)

我们使用以下提交消息格式：

```bash
<type>: <description> (#<PR number>)
```

- <strong>类型</strong>: 指定提交的类别。我们使用以下类型：
  - `Docs`：用于文档更新。
  - `Build`：用于与构建系统或依赖项相关的更改，包括配置文件、CI 工作流或 Dockerfile 的更新。
  - `Core`：用于修改项目的核心功能或特性，尤其是涉及 `src/co_op_translator/core` 目录中的文件的更改。

- <strong>描述</strong>: 对更改内容的简洁概述。
- **PR 编号**: 与该提交相关的拉取请求编号。

<strong>示例</strong>:

- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

> [!NOTE]
> 目前， **`Docs`**, **`Core`**, 和 **`Build`** 前缀会根据应用于已修改源代码的标签自动添加到 PR 标题中。只要应用了正确的标签，通常就无需手动更新 PR 标题。你只需确认所有内容都正确，并且已正确生成前缀。

#### 合并策略

我们使用 **Squash and Merge** 作为拉取请求的默认策略。即使单独的提交消息不符合格式，此策略也能确保提交消息遵循我们的格式。

<strong>原因</strong>:

- 项目历史记录整洁且线性。
- 提交消息保持一致。
- 减少琐碎提交造成的杂乱 (例如，“修正拼写错误”).

合并时，请确保最终提交消息遵循上述提交消息格式。

**Squash and Merge 示例**
如果一个 PR 包含以下提交：

- `fix typo`
- `update README`
- `adjust formatting`

应将它们压缩为：
`Docs: Improve documentation clarity and formatting (#65)`

### 发布流程

本节介绍维护者发布新版 Co-op Translator 的最简方法。

#### 1. 更新 `pyproject.toml`

1. 确定下一个版本号 (我们遵循语义化版本规范： `MAJOR.MINOR.PATCH`).
2. 编辑 `pyproject.toml` 并更新 `version` 下的字段 `[tool.poetry]`.
3. 单独创建一个只更改版本号的拉取请求 (以及任何自动更新的锁定/元数据文件（如果存在）).
4. 审查通过后，使用 **Squash and Merge** 并确保最终提交消息遵循上述格式。

#### 2. 创建 GitHub Release

在首次从此仓库进行可信发布之前，请为该项目配置 PyPI Trusted Publishing，以便 GitHub Actions 工作流能够交换 GitHub OIDC 身份并上传到 PyPI。这样可以在发布工作流中替代仓库范围的 API 令牌。

1. 前往 GitHub 仓库页面并打开 **Releases** → <strong>起草新版本</strong>.
2. 创建新标签 (例如， `v0.13.0`) 从 `main` 分支。
3. 将版本标题设为相同的版本号 (例如， `v0.13.0`).
4. 点击 <strong>生成发布说明</strong> 以自动填充变更日志。
5. 你也可以编辑文本 (例如，突出显示新支持的语言或重要更改).
6. 发布此版本。
7. 确认 PyPI 发布工作流成功运行，并且新软件包已显示在项目页面上。
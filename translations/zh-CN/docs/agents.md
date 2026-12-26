# 将 Co-op Translator 与 AI 智能体配合使用

翻译仓库文档，并在源文档变更时持续更新翻译。
Co-op Translator 技能会指导智能体检查范围、预览
工作内容、进行翻译并检查结果。

## 适用场景

| 请求 | 使用 Co-op Translator？ |
| --- | --- |
| 将带有链接的 Markdown 教程翻译成多种语言 | 是：保留仓库布局并审阅输出。 |
| 合并后更新现有翻译 | 是：检测缺失或过时的文件，并跳过未更改的翻译。 |
| 翻译笔记本，同时保留代码单元格和输出 | 是：使用智能体辅助内容 API 或已配置的提供方。 |
| 不调用模型，检查翻译是否为最新版本 | 是：运行确定性审查。 |
| 在聊天中翻译一个简短句子 | 通常不需要工具。 |
| 本地化资源包中的应用界面字符串 | 使用适用于该资源格式的工作流。 |

没有固定的文档大小门槛。实用的判断依据包括多个
文件或语言、必须在翻译中保留的链接和代码，以及反复进行的
更新。即使是小型仓库，也可能受益于同步。

## 安装技能

该软件包位于
[`plugins/co-op-translator`](https://github.com/Azure/co-op-translator/tree/main/plugins/co-op-translator).
其中包含一个可移植的插件清单和一个技能。它需要一个具备
本地文件和命令访问权限的智能体。它不附带 Python、模型凭据或
MCP 服务器。

### Codex 插件

在包含该插件的检出目录中，注册其市场并安装：

```bash
codex plugin marketplace add .
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

该软件包可在上游默认分支中使用后，远程安装
可以使用：

```bash
codex plugin marketplace add Azure/co-op-translator --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
```

稀疏检出路径会将检出范围限制为市场和插件文件。测试尚未进入默认
`--ref <branch-or-tag>` 分支的软件包时，
请添加

安装后开启一个新的智能体会话。在受支持的桌面客户端中，
仓库市场也会在插件浏览器中显示该插件。
如果更改没有显示，请按照客户端的插件文档重新加载客户端。

### 其他支持 Agent Skills 的客户端

复制完整的 `plugins/co-op-translator/skills/co-op-translator` 目录
到客户端支持的技能位置。将 `references/` 与
`SKILL.md`放在一起。请遵循客户端的安装说明；仅将技能放在
仓库中的某个位置，并不能保证客户端会加载它。

对于使用 MCP 的客户端，现有的 [MCP 服务器](mcp.md) 提供相同的
翻译 API。如果想使用工具调用而不是本地 Python 命令，请单独配置。
。

## 让智能体进行翻译

首次使用 Codex 插件时，可以明确提出：

```text
Use $co-op-translator:co-op-translator to translate this repository's Markdown
docs into Korean and Japanese. Preview the work, run the translation, and check
the results.
```

Codex 将插件技能称为 `plugin-name:skill-name`。如果你复制的是
独立技能，它的名称是 `co-op-translator`。请使用
客户端技能选择器中显示的名称。

然后尝试不带产品名称的请求：

```text
The English docs changed after the merge. Sync the existing Korean and Japanese
translations and show any remaining issues.
```

该技能支持隐式调用。是否会选中它取决于
宿主、请求以及其他可用技能。安装后，技能会变为可用；但这并不
保证每次翻译请求都会选中它。

## 选择由谁调用模型

| 模式 | 执行内容 | 凭据 |
| --- | --- | --- |
| 仓库批处理 | Co-op Translator 会发现文件、调用提供方、写入翻译和新鲜度元数据。 | [Azure OpenAI、OpenAI 或 Anthropic](configuration.md) |
| 智能体辅助内容 | 宿主智能体翻译预处理后的 Markdown 或笔记本分块；Co-op Translator 负责重建内容。 | 无需单独的 Co-op Translator LLM 密钥 |
| 审查或试运行 | Co-op Translator 检查本地文件或估算工作量。 | 无需提供方凭据 |

智能体订阅并不提供仓库批处理所需的提供方凭据。
智能体辅助内容不会创建仓库同步元数据。
智能体辅助翻译仍会消耗宿主智能体的模型用量。
仓库批处理使用已配置提供方的计费和配额。审查和
试运行不会调用翻译模型，不过让智能体运行这些操作
仍会消耗该智能体的额度。
图像文本翻译使用 [已配置的图像提供方](configuration.md#azure-ai-vision)。关于确切的接口约定，请参阅 [API](api.md) 和 [MCP 示例](mcp.md) 。

常规同步会重新翻译过时的文件，并可能覆盖已接受的
人工措辞。请审阅差异。能够保留已接受编辑的集成可以
使用可选的 [翻译状态提供方](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## 让使用方仓库中的工作流清晰可见

如果你的仓库已经使用 Co-op Translator，请在客户端实际读取的
智能体指南中添加一条简短说明。例如：

```text
For repository documentation translation or synchronization, use the
co-op-translator skill when available. Keep our existing source root, language
selection, and output layout. Preview the work, run the authorized translation,
then review freshness and run our documentation checks.
```

这只是针对该仓库的路由提示，不会安装软件包或
在全局注册该技能。

## 安装前的发现

这些是不同的步骤：

1. **找到项目.** 可搜索的文档、软件包元数据、来自
   使用方仓库的链接以及已发布的目录列表，都能让智能体有机会
   找到 Co-op Translator。
2. **安装或启用集成.** 用户或智能体通过
   受支持的安装方式加载技能。
3. **为任务选择技能.** 宿主会看到技能的描述，并可在遇到匹配的请求时
   选择该技能。

仅更改 README 并不能让每个智能体都发现并安装某个工具。
仓库市场是一种分发途径，而不是公开目录列表。
发布到公开目录需要单独提交并经过审核。请参阅
[插件维护](agent-plugin-maintenance.md) 了解打包和验证。
# Co-op Translator

随着源内容的变化，保持 GitHub 文档的多语言版本同步更新。

Co-op Translator 可检测源内容的更改、更新过时的译文，并保留 Markdown、Jupyter 笔记本和图像中的链接与结构。

**使用 AI 代理?** 安装 [Co-op Translator 技能](./docs/agents.md) 以翻译仓库文档、同步已更改的文件并审查结果。当涉及多种语言、相互链接的文档或定期更新，需要可重复的工作流程时，请使用它。

使用以下模型翻译 Markdown 和笔记本： **Azure OpenAI、OpenAI 或 Anthropic**. 图像翻译默认使用 **Azure OpenAI 上的 GPT-6.1 Terra**. 它会在一次请求中读取并翻译文本，然后由现有渲染器将译文放置在原始图像上。 [配置 Terra，或选择 Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

配置 Document Intelligence 凭据后，如果 Azure OpenAI 返回无效的图像响应，系统会针对该图像和语言重试，并分别进行 OCR 和文本翻译。

> [!WARNING]
> **从 0.24.x 升级** — 如果未选择图像提供程序，现在图像任务会将完整图像发送给 Azure OpenAI。升级前请配置 Terra 部署，或设置 `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` 以单独进行 OCR。若要暂时保留先前的提供程序，请显式设置 `azure_computer_vision` 。Microsoft 将于 [2028 年 9 月 25 日停用 Image Analysis 4.0](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options)。纯文本任务不受影响。

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Python 包](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![容器：GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![许可证：MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![每月下载量](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[开始使用](#get-started)** · **[查看实际仓库](#see-co-op-translator-in-real-repositories)** · **[阅读文档](https://azure.github.io/co-op-translator/)**

## 查看结果，然后试用

查看 Co-op Translator 在以下项目中的应用： **面向初学者的 AI 代理**: 同一 README 章节的英文版和韩文版。

| 英语 | 韩语 |
| --- | --- |
| [![英文 README：入门](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![韩文 README：入门](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[英文源文档](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [韩语翻译](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[试用小型翻译示例](./docs/first-translation.md)**: 无需凭据即可预览两个 Markdown 文件并进行翻译，然后编辑源文件，查看译文差异和审查结果。

CLI 会更新已更改的文件，并跳过未更改的译文。

**手动编辑译文?** 源文件更改时，默认的 CLI 和 Actions 工作流程会重新翻译整个受影响文件，并可能覆盖你的措辞。合并前请审查每次更新。若要在 Markdown 块级别保留已接受的人工编辑，需要使用可选的 [Python API 翻译状态提供程序](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Python 集成可以选择单独的 [用于 Markdown 恢复的 Azure 部署](./docs/api.md#configure-markdown-recovery-models).

## 为什么选择 Co-op Translator？

模型返回文本并不意味着翻译已完成。仓库级文档需要在每次源文件更改后仍保持完整、易于浏览并与源文件同步。

| 问题 | Co-op Translator 的解决方案 |
| --- | --- |
| 源内容持续变化 | 源文件哈希和按语言划分的元数据可识别过时文件，并跳过未更改的译文。 |
| 长文档无法可靠地放入单次模型响应 | Markdown 会被拆分为易于处理的块；对于失败的部分，系统会重试并重新分块。 |
| 模型可能会更改 Markdown 结构或链接目标 | 结构检查和基于解析器的保护机制可保留 Markdown URL、代码和结构。 |
| 链接必须指向翻译后的仓库树 | 系统会为 Markdown、笔记本、图像和 README 文件重写相对链接 `translations/<lang>/...`. |
| 仓库内容不只有文字 | 一个工作流程即可处理 Markdown、Jupyter 笔记本、图像文本和仓库级审查。 |

## 查看 Co-op Translator 在实际仓库中的应用

Co-op Translator 已应用于 Microsoft 开源学习仓库，这些仓库包含课程、代码示例、链接、笔记本和配套资源。

| 仓库 | 译文 |
| --- | --- |
| [面向初学者的 AI 代理](https://github.com/microsoft/ai-agents-for-beginners) | [浏览译文](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [面向初学者的生成式 AI](https://github.com/microsoft/generative-ai-for-beginners) | [浏览译文](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [面向初学者的 MCP](https://github.com/microsoft/mcp-for-beginners) | [浏览译文](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>探索更多 Microsoft 多语言学习仓库</summary>

- [面向初学者的 LangChain4j](https://github.com/microsoft/LangChain4j-for-Beginners)
- [面向初学者的 AZD](https://github.com/microsoft/AZD-for-beginners)
- [面向初学者的 Edge AI](https://github.com/microsoft/edgeai-for-beginners)
- [从零到生产环境构建 AI 代理](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [MCP Server 和 PostgreSQL 示例 - 零售销售分析](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [使用 .NET 的面向初学者的生成式 AI](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [使用 Java 的面向初学者的生成式 AI](https://github.com/microsoft/generative-ai-for-beginners-java)
- [面向初学者的机器学习](https://aka.ms/ml-beginners)
- [面向初学者的数据科学](https://aka.ms/datascience-beginners)
- [面向初学者的 AI](https://aka.ms/ai-beginners)
- [面向初学者的网络安全](https://github.com/microsoft/Security-101)
- [面向初学者的 Web 开发](https://aka.ms/webdev-beginners)
- [面向初学者的物联网](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## 开始使用

安装 Co-op Translator，无需配置提供程序凭据即可预览翻译效果：

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

配置 [Azure OpenAI、OpenAI 或 Anthropic 凭据](./docs/configuration.md)，然后运行翻译和确定性审查：

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

首次运行时，请从 [选择工作流程](./docs/workflows.md)开始。它会比较本地翻译、Python 自动化、GitHub Actions、容器以及代理或编辑器集成。

对于使用自定义翻译文件夹的文档站点，请使用
`translate -r docs --translations-dir i18n -l "ko" -md` 将内容写入
`docs/i18n/ko/`。路径规则请参阅 [CLI 参考](./docs/cli.md#common-examples) 。

对于较大的文本批次，请使用 `translate -l "ko ja" -md --concurrency 4` 以便同时处理最多四个文件/语言的翻译。默认值为一个。请参阅 [文本并发](./docs/cli.md#text-concurrency) 了解范围和用法。

想先创建翻译拉取请求吗？请按照 [你的首个 README 翻译 PR](./docs/github-actions.md#your-first-readme-translation-pr)中的步骤操作：选择一种语言，预览翻译，然后生成并审查 README 译文，再进行合并。无需设置图像服务。

## 工作原理

1. **规划:** 扫描仓库、规范化语言代码，并识别新增或过时的源内容。
2. **翻译:** 使用已配置的提供程序处理 Markdown、笔记本单元格和图像文本。MCP 主机代理可以翻译 Markdown 和笔记本分块。
3. **保留结构:** 保护代码和 URL 目标，然后为翻译后的仓库树重写相对路径。
4. **跟踪和审查:** 保存按语言划分的元数据，以便后续运行跳过未更改的文件，并报告缺失、过时或结构不完整的译文。

翻译后的内容仍保留在仓库中，可供审查、版本控制，并随源内容一起更新。

源文件和笔记本单元格现在使用 SHA-256。升级时，旧的 MD5 元数据会使译文过时一次。运行付费翻译批次前，使用 `translate -l "ko" -md --dry-run` 预览受影响的文件。

按语言划分的元数据会跟踪译文的新旧状态；详细了解 [如何将译文作为有版本控制的软件制品进行管理](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## 选择你的使用界面

| 界面 | 适用场景 | 指南 |
| --- | --- | --- |
| CLI | 本地仓库操作和脚本 | [CLI 参考](./docs/cli.md) |
| Python API | 应用程序和自定义自动化 | [Python API](./docs/api.md) |
| MCP 服务器 | 代理和编辑器工作流程，包括由主机代理翻译 Markdown 和笔记本分块 | [MCP 服务器](./docs/mcp.md) |
| GitHub Actions | 在 CI 中翻译仓库 | [GitHub Actions](./docs/github-actions.md) |
| 容器 | 隔离式或可重复的 CLI 运行 | [快速运行](#container) |

### 容器

使用 Bash 或 Zsh 快速运行容器：

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

使用 PowerShell 快速运行容器：

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Microsoft 专题介绍

- **Microsoft 的“AI 的未来”系列:** [借助 Co-op Translator 解锁全球协作：使用 Azure AI Foundry 自动翻译 Markdown 和图像](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **在 Microsoft 上查看:** [借助 Co-op Translator 解锁多语言无障碍体验：Phi-3 Cookbook 案例研究](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [解锁多语言能力：通过 Azure 深入了解 Co-op Translator](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![在 Microsoft 上查看：Co-op Translator 和 Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## 案例研究与工程深度解析

### 案例研究

- [使用 Co-op Translator 自动翻译 Markdown 和图像：Phi-3 Cookbook 案例研究](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [不到一天即可翻译 AI 和机器学习入门课程](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### 工程深度解析

- [重新思考文档翻译：将译文视为有版本控制的软件资产](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [修复 AI 翻译中的 Markdown 损坏：强化生产管道](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## 文档

- [文档站点](https://azure.github.io/co-op-translator/)
- [选择工作流程](./docs/workflows.md)
- [配置](./docs/configuration.md)
- [Azure AI 设置](./docs/azure-ai-setup.md)
- [CLI 参考](./docs/cli.md)
- [Python API](./docs/api.md)
- [MCP 服务器](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [README 语言模板](./docs/readme-languages-template.md)
- [支持的语言](./docs/supported-languages.md)
- [故障排除](./docs/troubleshooting.md)

### Microsoft 专属指南

> [!NOTE]
> 仅适用于 Microsoft“面向初学者”仓库的维护者。

- [更新“其他课程”列表](./docs/microsoft-beginners.md)

## 支持的语言和克隆

Co-op Translator 支持 50 多种语言和区域设置代码。展开此部分可浏览已翻译的 README 文件，并了解如何在不包含翻译资源的情况下克隆仓库。

<details>
<summary>查看支持的语言和稀疏检出说明</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[阿拉伯语](../ar/README.md) | [孟加拉语](../bn/README.md) | [保加利亚语](../bg/README.md) | [缅甸语 (缅甸)](../my/README.md) | [中文 (简体)](./README.md) | [中文 (繁体，香港)](../zh-HK/README.md) | [中文 (繁体，澳门)](../zh-MO/README.md) | [中文 (繁体，台湾)](../zh-TW/README.md) | [克罗地亚语](../hr/README.md) | [捷克语](../cs/README.md) | [丹麦语](../da/README.md) | [荷兰语](../nl/README.md) | [爱沙尼亚语](../et/README.md) | [芬兰语](../fi/README.md) | [法语](../fr/README.md) | [德语](../de/README.md) | [希腊语](../el/README.md) | [希伯来语](../he/README.md) | [印地语](../hi/README.md) | [匈牙利语](../hu/README.md) | [印度尼西亚语](../id/README.md) | [意大利语](../it/README.md) | [日语](../ja/README.md) | [卡纳达语](../kn/README.md) | [高棉语](../km/README.md) | [韩语](../ko/README.md) | [立陶宛语](../lt/README.md) | [马来语](../ms/README.md) | [马拉雅拉姆语](../ml/README.md) | [马拉地语](../mr/README.md) | [尼泊尔语](../ne/README.md) | [尼日利亚皮钦语](../pcm/README.md) | [挪威语](../no/README.md) | [波斯语 (波斯语)](../fa/README.md) | [波兰语](../pl/README.md) | [葡萄牙语 (巴西)](../pt-BR/README.md) | [葡萄牙语 (葡萄牙)](../pt-PT/README.md) | [旁遮普语 (古尔穆基文)](../pa/README.md) | [罗马尼亚语](../ro/README.md) | [俄语](../ru/README.md) | [塞尔维亚语 (西里尔字母)](../sr/README.md) | [斯洛伐克语](../sk/README.md) | [斯洛文尼亚语](../sl/README.md) | [西班牙语](../es/README.md) | [斯瓦希里语](../sw/README.md) | [瑞典语](../sv/README.md) | [他加禄语 (菲律宾语)](../tl/README.md) | [泰米尔语](../ta/README.md) | [泰卢固语](../te/README.md) | [泰语](../th/README.md) | [土耳其语](../tr/README.md) | [乌克兰语](../uk/README.md) | [乌尔都语](../ur/README.md) | [越南语](../vi/README.md)

> **倾向于在本地克隆?**
>
> 此存储库包含 50 多种语言的翻译，会显著增加下载大小。若要在不下载翻译的情况下克隆，请使用稀疏检出：
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> 这样即可获得完成课程所需的一切，同时大幅加快下载速度。
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## 参与贡献

懂某种语言并发现了翻译问题？ [无需编写代码即可首次贡献](./CONTRIBUTING.md#your-first-contribution-no-coding-required) 分享示例或审阅建议的更正。

请参阅 [CONTRIBUTING.md](./CONTRIBUTING.md) 了解开发环境设置、编码规范和拉取请求指南。

[![co-op-translator 贡献者](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## 行为准则

本项目已采用 [Microsoft 开源行为准则](https://opensource.microsoft.com/codeofconduct/).
如需了解更多信息，请参阅 [行为准则常见问题](https://opensource.microsoft.com/codeofconduct/faq/) 或联系 [opencode@microsoft.com](mailto:opencode@microsoft.com) 提出其他问题或意见。

## 负责任的 AI

Microsoft 致力于帮助客户负责任地使用我们的 AI 产品，分享我们的经验，并通过透明度说明和影响评估等工具建立基于信任的合作关系。许多此类资源可在 [https://aka.ms/RAI](https://aka.ms/RAI).
Microsoft 对负责任 AI 的实践以我们的 AI 原则为基础：公平、可靠与安全、隐私与安全性、包容性、透明度和问责制。

大规模自然语言、图像和语音模型（例如本示例中使用的模型）可能会以不公平、不可靠或冒犯性的方式运行，从而造成伤害。请参阅 [Azure OpenAI 服务透明度说明](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) 以了解相关风险和限制。

缓解这些风险的建议做法是在架构中加入安全系统，以检测并防止有害行为。 [Azure AI 内容安全](https://learn.microsoft.com/azure/ai-services/content-safety/overview) 提供独立的保护层，可检测应用程序和服务中由用户或 AI 生成的有害内容。Azure AI 内容安全包含文本和图像 API，可帮助你检测有害材料。我们还提供交互式内容安全工作室，让你查看、探索并试用用于检测不同模态有害内容的示例代码。以下 [快速入门文档](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) 将指导你向该服务发送请求。

另一个需要考虑的方面是整体应用程序性能。对于多模态和多模型应用程序，我们认为性能意味着系统的表现符合你和用户的预期，包括不生成有害输出。使用以下指标评估整个应用程序的性能非常重要： [生成质量、风险和安全指标](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

你可以在开发环境中使用以下工具评估 AI 应用程序： [prompt flow SDK](https://microsoft.github.io/promptflow/index.html)。无论是使用测试数据集还是目标，你都可以通过内置评估器或自选的自定义评估器，对生成式 AI 应用程序生成的内容进行量化测量。若要开始使用 prompt flow SDK 评估系统，请按照以下 [快速入门指南](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk)操作。完成评估运行后，你可以 [在 Azure AI Studio 中可视化结果](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## 商标

本项目可能包含其他项目、产品或服务的商标或徽标。Microsoft 商标或徽标的授权使用
须遵守并遵循
[Microsoft 商标和品牌指南](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
在本项目的修改版本中使用 Microsoft 商标或徽标时，不得造成混淆，也不得暗示 Microsoft 提供赞助。
任何第三方商标或徽标的使用均须遵守相应第三方的政策。

## 获取帮助

如遇到项目问题，请提交 [GitHub 问题](https://github.com/Azure/co-op-translator/issues)。如有关于构建 AI 应用程序的问题，请使用 Microsoft Foundry 社区渠道：

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Microsoft Foundry 开发者论坛](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)
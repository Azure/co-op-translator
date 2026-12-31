# 翻译、编辑并审查一个小型项目

从两个简短的 Markdown 文件和一种目标语言开始。你将了解翻译内容写入何处、源文件更改后会发生什么，以及如何检查结果。

## 记录的结果

该示例于 2026 年 9 月 19 日使用 Co-op Translator 0.21.0 和 Azure OpenAI 运行 (`gpt-5-mini`)。未经修改的 CLI 命令通过 Click 的 `CliRunner` 使用构建好的 wheel 和现有的 Python 依赖项执行。

| 步骤 | 结果 |
| --- | --- |
| 预览 | 退出代码为 0；未请求模型翻译 |
| 初次翻译 | 退出代码为 0；耗时 27.36 秒 |
| 初次审查 | 退出代码为 0 |
| 编辑 README 并审查 | 退出代码为 1；检测到翻译已过时 |
| 更新翻译 | 退出代码为 0；耗时 22.17 秒 |
| 更新后审查 | 退出代码为 0；没有错误或警告 |
| 未更改的指南 | README 更新前后字节完全相同 |
| 再次运行 | 所有翻译文件的哈希值均相同；退出代码为 0 |

这些是单次运行的测量结果，并非性能保证。未计入设置时间；未测量服务提供商的计费情况。即使运行内容没有变化，也仍可能执行服务提供商健康检查。

查看 [初次翻译](../../../docs/assets/demo/before.txt), [更新后的翻译](../../../docs/assets/demo/after.txt), [完整翻译差异](../../../docs/assets/demo/update.diff), [过时审查](../../../docs/assets/demo/review-stale.txt), [最终审查](../../../docs/assets/demo/review-after.txt)，以及 [运行详情](../../../docs/assets/demo/results.json)。完整文件翻译可能会更改其他措辞，捕获的差异中可以看到这一点。两个文本文件都保留了生成的免责声明。

人工审查仍然很重要：捕获的更新使用了 `[사용 가이드](guide.md)을`；韩语助词应为 `[사용 가이드](guide.md)를`。文本文件保留了此输出原样，而没有将经过编辑的翻译伪装成模型输出。尽管有这个措辞问题，结构审查仍然通过。

## 1. 准备一个小文件夹

使用 Python 3.11–3.14，并按照 [虚拟环境设置说明](configuration.md#local-runtime-setup)。下面固定的版本可复现所记录的 0.21.0 示例；它并非新项目的推荐版本。若要进行新的设置，请遵循配置指南。 [Agent 工作流](agents.md) 要求使用 0.22.0 或更高版本。

要复现此示例，请安装所记录的版本：

```bash
python -m pip install co-op-translator==0.21.0
mkdir translation-demo
cd translation-demo
git init
```

下载 [README.txt](../../../docs/assets/demo/README.txt) 和 [guide.txt](../../../docs/assets/demo/guide.txt) 到此文件夹，并将它们分别保存为 `README.md` 和 `guide.md`。它们是虚构的小型项目文档；无需安装任何应用程序。

README 包含一个代码块，以及指向 `guide.md`的链接。其最后一句是：

```text
Notes are saved locally.
```

此文件夹中只保留这两个源文档。以下所有命令均在 `translation-demo` 中运行，并且适用于 Bash 和 PowerShell。

## 2. 无需凭据即可预览

```bash
translate -l "ko" -md --dry-run
```

预览会估算翻译工作量，但不会调用模型或写入翻译内容。Token 估算并非账单报价。首次运行应将这两个 Markdown 文件都识别为新任务。

## 3. 选择服务提供商并进行翻译

使用 [配置指南](configuration.md)配置一个服务提供商：Azure OpenAI、OpenAI 或 Anthropic。使用 OpenAI 和 Anthropic 进行文本翻译无需 Azure 账户。此示例不需要图像服务。

如果使用本地 `.env` 文件，请将其添加 `.env` 到此文件夹的 `.gitignore`中。翻译调用会使用你的服务提供商账户，可能会产生费用。

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

打开 `translations/ko/README.md` 和 `translations/ko/guide.md`。检查韩语措辞、代码块，以及翻译后的 README 中指向翻译后的指南的链接。输出措辞因模型而异。

`co-op-review` 用于检查内容是否为最新、结构是否正确以及本地链接是否有效。检查通过并不能证明语言准确性。继续之前，请解决报告的所有错误。

使用 Git 记录成功的基准状态 (如有需要，请先配置你的 Git 身份):

```bash
git add README.md guide.md translations
git commit -m "Record initial Korean translation"
```

## 4. 更改源文件

在 `README.md`中，将 `Notes are saved locally.` 替换为：

```text
Notes are saved locally as Markdown files.
```

保持 `guide.md` 不变。然后运行：

```bash
co-op-review -l "ko"
translate -l "ko" -md --dry-run
```

审查应报告 README 翻译已过时，并以失败状态退出。这是预期的中间状态。预览应指出已更改的 README 需要处理。

## 5. 更新并检查差异

```bash
translate -l "ko" -md
git diff -- README.md translations/ko/README.md
git diff -- translations/ko/guide.md
co-op-review -l "ko"
```

检查实际差异：默认 CLI 会重新翻译发生更改的文件，因此模型也可能修改该文件中的其他措辞。未更改的指南不应出现差异。审查不应再报告 README 已过时；对于其他发现，应进行调查，而不是置之不理。

若要保留人工对 Markdown 所做的块级编辑，需要在 [Python API](api.md)中使用可选的翻译状态提供程序。这些 CLI 命令不会启用它。

## 6. 在不做更改的情况下再次运行

提交更新后的源文件和翻译：

```bash
git add README.md translations
git commit -m "Update Korean translation after source edit"
translate -l "ko" -md
git diff --exit-code -- translations
```

如果翻译已是最新且配置未更改，翻译器会跳过这些文件。最后一条 Git 命令应不产生差异并成功退出。

## 后续步骤

- [仅翻译 README 并发起拉取请求](github-actions.md#your-first-readme-translation-pr).
- [选择 CLI、Python API 或 MCP](workflows.md).
- [无需编写代码即可报告翻译问题](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml).
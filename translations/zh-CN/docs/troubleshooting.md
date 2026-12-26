# 故障排除

当翻译任务意外成功、在配置期间失败，或生成的输出需要审核时，请使用此页面。

## 从这里开始

1. 先运行一个针对性命令，例如 `translate -l "ko" -md`.
2. 添加 `-d` 以输出控制台调试日志。
3. 添加 `-s` 以将调试日志保存到 `<root-dir>/logs/`.
4. 翻译后运行 `co-op-review` 以检查文件新鲜度、结构和本地链接。

```bash
translate -l "ko" -md -d -s
co-op-review -l "ko"
```

## 配置错误

### 未配置语言模型提供商

错误：

```text
No language model configuration found.
```

修复方法：

- 配置 Azure OpenAI、OpenAI 或 Anthropic。
- 确认这些变量已设置在运行命令的环境中。
- 对于本地使用，请将它们放在 `.env` 项目根目录下。

请参阅 [配置](configuration.md).

### 图像分析弃用警告

此警告表示图像翻译正在使用 Azure Vision Image Analysis 4.0。Microsoft 将于 2028 年 9 月 25 日弃用该服务。在弃用之前，现有调用仍可继续使用。 [选择替代方案](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) 并在本地环境和 CI 工作流中配置。

### 缺少图像提供商凭据

- 对于 Document Intelligence Read，请设置 `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`, `AZURE_AI_SERVICE_API_KEY` 和 `AZURE_AI_SERVICE_ENDPOINT`.
- 对于默认的 GPT-6.1 Terra 提供商，请检查 Azure OpenAI 凭据和部署。如果缺少部署，请确认 `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` 已在配置的资源上启用。
- 若只翻译文本，请使用 `-md`, `-nb` 或同时使用两者。

### 密钥或终结点无效

症状可能包括 `401`、经过脱敏的权限错误或终结点访问错误。

修复方法：

- 确认密钥与终结点属于同一个 Azure 资源。
- 如果使用 `-img`.
- ，请确认该资源支持所选的图像提供商。
- 确认 Azure OpenAI 部署名称和 API 版本与您的部署相符。 `translate -l "ko" -md -d -s`.

## 启用调试日志运行：

没有文件被翻译

- 所选标志与您的文件不匹配。
- 已存在翻译后的文件。
- 源文件位于排除的目录中。
- 命令是在错误的项目根目录下运行的。

检查项：

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -nb --dry-run
translate -l "ko" -img --dry-run
```

使用 `--root-dir` 在项目根目录之外运行命令时使用。

## 链接行为异常

链接重写取决于所选的内容类型：

- `-nb` 包含：笔记本链接可以指向已翻译的笔记本。
- `-nb` 排除：笔记本链接可能仍指向源笔记本。
- `-img` 包含：图像链接可以指向已翻译的图像。
- `-img` 排除：图像链接可能仍指向源图像。

如果所有内部链接都应优先指向翻译后的输出，请运行完整的内容翻译：

```bash
translate -l "ko" -md -nb -img
```

翻译后运行链接审核：

```bash
co-op-review -l "ko"
```

## Markdown 渲染问题

如果翻译后的 Markdown 渲染不正确：

- 检查 frontmatter 是否以 `---`.
- 开头和结尾。
- 运行 `co-op-review` 以发现常见的结构问题。
- 如果输出已损坏，请重新翻译相应文件。

```bash
co-op-review -l "ko" --format github
```

## GitHub Action 已运行，但未创建拉取请求

如果 `peter-evans/create-pull-request` 报告分支没有领先于基准分支，则表示工作流未找到可提交的文件。

可能的原因：

- 翻译任务没有产生更改。
- `.gitignore` 排除了 `translations/`, `translated_images/`或翻译后的笔记本。
- `add-paths` 与生成的输出目录不匹配。
- 翻译步骤提前退出。

修复方法：

1. 确认生成的文件位于 `translations/` 或 `translated_images/`.
2. 确认 `.gitignore` 没有忽略生成的输出。
3. 使用相匹配的 `add-paths`:

   ```yaml
   with:
     add-paths: |
       translations/
       translated_images/
   ```

4. 临时为翻译命令添加调试标志：

   ```bash
   translate -l "ko" -md -d -s
   ```

5. 确认工作流权限包含：

   ```yaml
   permissions:
     contents: write
     pull-requests: write
   ```

## 翻译质量

机器翻译可能需要人工审核。只有在需要实验性质量评分和低置信度修复工作流时，才使用 `evaluate` 。

!!! warning "实验性"
    `evaluate` 可使用基于规则和基于 LLM 的检查，其评分模型和元数据行为也可能发生变化。除非您的工作流已准备好应对变化，否则不要将其纳入必需的 CI 检查门禁。

对于确定性的 CI 检查，请改用 `co-op-review` 。
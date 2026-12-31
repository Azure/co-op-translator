# Microsoft 初学者仓库

此页面面向使用共享“其他课程”README 部分的 Microsoft“面向初学者”仓库维护者。

大多数 Co-op Translator 用户无需查看此页面。

## 自动同步“其他课程”部分

在 README 中“其他课程”部分的前后添加这些标记：

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

每次通过 CLI 或 GitHub Actions 运行 Co-op Translator 时，它都会将标记之间的内容替换为打包的模板。

## 更新共享模板

模板源位于：

```text
src/co_op_translator/templates/other_courses.md
```

要更新共享内容：

1. 编辑模板。
2. 向 Co-op Translator 提交拉取请求。
3. 更改发布后，在目标仓库中运行 Co-op Translator。

## 稀疏检出提示

如果大型课程仓库包含许多翻译后的输出文件，克隆它们的成本可能会很高。你可以在生成的语言部分中加入此提示：

```markdown
> **Prefer to Clone Locally?**
>
> This repository includes many language translations, which can significantly increase download size. To clone without translations, use sparse checkout:
>
> ```bash
> git clone --filter=blob:none --sparse https://github.com/org/repo.git
> cd repo
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
```
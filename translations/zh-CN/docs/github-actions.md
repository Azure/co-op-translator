# GitHub Actions

如果希望仓库自动翻译发生更改的文档，并使用生成的译文打开拉取请求，请使用 GitHub Actions。

从标准的 `GITHUB_TOKEN` 设置开始；组织仓库也适用，但须符合相关策略。请参阅 [GitHub App 设置](#github-app-setup) 了解组织要求使用 App 身份，或需要自动触发下游工作流时的配置。

**人工编辑:** 这些工作流会重新翻译更改过的源文件，并可能覆盖译文中编辑过的措辞。合并前请审阅每个 PR。若要在 Markdown 块级别保留已接受的编辑，需要与 [Python API 翻译状态提供程序](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## 您的第一个 README 翻译 PR

先从一个根目录 `README.md` 和一种目标语言开始。此工作流仅翻译 Markdown，因此不需要 Azure AI Vision。

1. 复制 [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([在 GitHub 上查看模板](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) 到 `.github/workflows/translate-readme.yml` 要翻译的仓库中，并将其提交到该仓库的默认分支。该模板使用 `Azure/co-op-translator@main`中的根 Action，该 Action 会从同一源引用安装 CLI。为确保运行可复现，请固定到经过审查的提交。
2. 打开 **操作 > 翻译 README > 运行工作流**, 选择一种语言，并保持 <strong>仅预览</strong> 处于选中状态。请在预览步骤中检查令牌估算值。预览不会调用模型提供程序、写入译文或创建 PR。
3. 添加一种 [文本提供程序](#prerequisites)所需的机密，并启用 **允许 GitHub Actions 创建和批准拉取请求** （位于 **设置 > 操作 > 常规**. 模板会为其作业请求 `contents: write` 和 `pull-requests: write` 权限；无需更改所有工作流的默认权限。如果组织策略禁止这些权限或此设置，请向管理员咨询获批的 [GitHub App](#github-app-setup).
4. 取消选中 <strong>仅预览</strong> 后再次运行工作流。它会先进行预览、翻译和运行 `co-op-review --readme-only`，只有翻译和审查成功后才会创建或更新翻译 PR。工作流摘要中会提供 PR 链接。
5. 请在 PR 中审阅措辞和文件更改，准备就绪后再合并。工作流不会自动合并。

PR 仅包含 `translations/<language>/README.md` 及其语言元数据文件。源 README 保持不变，指向其他文档的链接仍会指向源文档。PR 正文会列出已更改文件和结构审查结果。如果翻译或审查失败，请检查工作流摘要和失败步骤的日志；不会创建 PR。如果没有更改，则无需创建新 PR。

**组织和 CI 说明:** GitHub App 是可选项，并非组织所有权所必需。使用 `GITHUB_TOKEN`时，打开、更新或重新打开 PR 的拉取请求工作流需要由具有写入权限的用户选择 <strong>批准工作流运行</strong>. 此令牌不会触发推送工作流。若要运行无人值守的下游 CI，请参阅 [GitHub App 设置](#github-app-setup) 以及 GitHub 的 [工作流触发规则](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## 先决条件

创建工作流前，请配置翻译运行所需的 AI 服务机密。

文本翻译需要一个语言模型提供程序：

- Azure OpenAI： `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI： `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`，以及可选的 `OPENAI_ORG_ID` 和 `OPENAI_BASE_URL`
- Anthropic： `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`，以及可选的 `ANTHROPIC_BASE_URL`

图像翻译默认使用 GPT-6.1 Terra。 [升级时，请检查迁移步骤](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) 适用于未配置 `CO_OP_TRANSLATOR_VISION_PROVIDER`的工作流。请在翻译步骤的 `env` 中设置提供程序以覆盖默认值。

- `azure_document_intelligence` 使用 `AZURE_AI_SERVICE_API_KEY` 和 `AZURE_AI_SERVICE_ENDPOINT` 机密，以及文本提供程序。
- `azure_openai` (默认) 使用上述 Azure OpenAI 机密。若要使用与聊天模型分开的自定义 Terra 部署，请设置 `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` 。
- `azure_computer_vision` 已弃用。Image Analysis 4.0 将于 2028 年 9 月 25 日停用。

有关本地配置详情，请参阅 [配置](configuration.md) 和 [Azure AI 设置](azure-ai-setup.md) 。

## 标准设置

试用 README 工作流后，可使用此设置将仓库中的 Markdown 文件翻译成多种语言。它会在打开 PR 前运行 Markdown 审查，且不需要 Azure AI Vision。

### 步骤 1：添加仓库机密

在目标仓库中，打开 <strong>设置</strong> > <strong>机密和变量</strong> > <strong>操作</strong>, ，然后添加工作流将使用的提供程序机密。

![选择 Actions 机密](../../../docs/assets/github-actions/select-setting-action.png)

### 步骤 2：启用工作流权限

打开 <strong>设置</strong> > <strong>操作</strong> > <strong>常规</strong>.

在 <strong>工作流权限</strong>:

1. 下，启用 **允许 GitHub Actions 创建和批准拉取请求**.
2. 保存此设置。

下面的作业会明确请求 `contents: write` 和 `pull-requests: write` 权限。保持仓库的默认工作流权限不变。如果组织策略禁止创建 PR，请向管理员咨询获批的 [GitHub App](#github-app-setup).

### 步骤 3：添加工作流

创建 `.github/workflows/co-op-translator.yml`:

```yaml
name: Co-op Translator

on:
  push:
    branches:
      - main

jobs:
  co-op-translator:
    runs-on: ubuntu-latest
    env:
      TARGET_LANGUAGES: "es fr de"

    permissions:
      contents: write
      pull-requests: write

    steps:
      - name: Checkout repository
        uses: actions/checkout@v4
        with:
          fetch-depth: 0

      - name: Set up Python
        uses: actions/setup-python@v7
        with:
          python-version: "3.11"

      - name: Install Co-op Translator
        run: |
          python -m pip install --upgrade pip
          pip install co-op-translator

      - name: Run Co-op Translator
        env:
          PYTHONIOENCODING: utf-8
          AZURE_OPENAI_API_KEY: ${{ secrets.AZURE_OPENAI_API_KEY }}
          AZURE_OPENAI_ENDPOINT: ${{ secrets.AZURE_OPENAI_ENDPOINT }}
          AZURE_OPENAI_MODEL_NAME: ${{ secrets.AZURE_OPENAI_MODEL_NAME }}
          AZURE_OPENAI_CHAT_DEPLOYMENT_NAME: ${{ secrets.AZURE_OPENAI_CHAT_DEPLOYMENT_NAME }}
          AZURE_OPENAI_API_VERSION: ${{ secrets.AZURE_OPENAI_API_VERSION }}
          OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
          OPENAI_ORG_ID: ${{ secrets.OPENAI_ORG_ID }}
          OPENAI_CHAT_MODEL_ID: ${{ secrets.OPENAI_CHAT_MODEL_ID }}
          OPENAI_BASE_URL: ${{ secrets.OPENAI_BASE_URL }}
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
          ANTHROPIC_MODEL: ${{ secrets.ANTHROPIC_MODEL }}
          ANTHROPIC_BASE_URL: ${{ secrets.ANTHROPIC_BASE_URL }}
        run: |
          translate -l "$TARGET_LANGUAGES" -md -y

      - name: Review Markdown translations
        run: |
          python - <<'PY'
          import os
          from co_op_translator.api import run_review

          run_review(
              language_codes=os.environ["TARGET_LANGUAGES"].split(),
              markdown=True,
              notebook=False,
              output_format="github",
          )
          PY

      - name: Create Pull Request with translations
        uses: peter-evans/create-pull-request@v5
        with:
          token: ${{ secrets.GITHUB_TOKEN }}
          commit-message: "Update translations via Co-op Translator"
          title: "Update translations via Co-op Translator"
          body: |
            This PR updates translations for recent changes to the main branch.
            Markdown structure, freshness, and local links were reviewed.
            Review translation wording before merging.

            Generated by Co-op Translator.
          branch: update-translations
          base: main
          labels: translation, automated-pr
          delete-branch: true
          add-paths: |
            translations/
```

将 `TARGET_LANGUAGES` 改为项目所需的语言。审查步骤使用 Python API，仅检查 Markdown，与翻译步骤保持一致。翻译或审查出错时，作业会在创建 PR 前停止。工作流不会自动合并 PR。对于大型仓库，请在 `paths:` 下添加筛选条件， `on.push` 以便仅在文档更改时运行工作流。

### 可选：笔记本和图像

对于笔记本，请在翻译命令中添加 `-nb` ，并在审查步骤中设置 `notebook=True` 。对于图像文本，请在翻译步骤的 [中传入提供程序选择器和所需机密](#prerequisites) ，添加 `env`到命令中，并在 PR 步骤的 `-img` 中添加 `translated_images/` 。 `add-paths`请目视检查翻译后的图像；确定性审查无法验证图像文本或语言准确性。

## GitHub App 设置

如果组织要求使用 App 身份，或者生成的 PR 需要在不经过 `GITHUB_TOKEN` 批准步骤的情况下触发下游 CI，请使用获批的 GitHub App。App 无法绕过组织策略；管理员仍控制其安装和权限。

### 步骤 1：创建或安装 GitHub App

如果有组织提供的现有 App，请使用该 App；否则，创建一个具有读取和/写入权限的 App，作用范围为 <strong>内容</strong> 和 <strong>拉取请求</strong>. 在目标仓库中安装该 App，并取得任何必要的组织批准。

记录以下信息：

- App ID
- 私钥内容

将它们保存为仓库机密：

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### 步骤 2：生成 App 令牌

将此步骤添加到现有拉取请求步骤之前。对于 README 模板，请使用相同的成功条件，以免在预览或翻译失败时请求 App 令牌：

```yaml
      - name: Authenticate GitHub App
        id: generate_token
        if: ${{ !inputs.preview && steps.translate.outcome == 'success' && steps.review.outcome == 'success' }}
        uses: actions/create-github-app-token@v2
        with:
          app-id: ${{ secrets.GH_APP_ID }}
          private-key: ${{ secrets.GH_APP_PRIVATE_KEY }}
          permission-contents: write
          permission-pull-requests: write
```

然后仅将现有拉取请求步骤的 `token` 输入更改为 `${{ steps.generate_token.outputs.token }}`。保持其成功条件、分支、PR 正文和 `add-paths` 不变。默认情况下，令牌的作用范围仅限当前仓库。若将标准设置用于 README 模板以外的情况，请省略上面的 `if` ：该工作流使用默认成功条件，因此只有翻译和审查成功后才会运行令牌创建和 PR 创建步骤。

有关安装和令牌权限，请参阅官方的 [create-github-app-token Action](https://github.com/actions/create-github-app-token/tree/v2) 。

## 运行器限制

GitHub 托管运行器对作业时长有限制。大型仓库或多个目标语言可能会超出该限制。

对于大型翻译工作负载：

- 每次运行翻译较少的语言。
- 使用诸如 `-md`, `-nb`或 `-img`.
- 等内容标记。当仓库规模或模型延迟导致托管运行器不可靠时，请使用自托管运行器。

## 在 CI 中审查

如果拉取请求需要验证生成的译文，但不调用 LLM 或 Vision 提供程序，请使用 `co-op-review` 。

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` 是一个测试版确定性审查命令。其检查项和输出架构可能会有所变化，但它旨在安全地用于 CI，因为它不会写入文件或调用模型提供程序。
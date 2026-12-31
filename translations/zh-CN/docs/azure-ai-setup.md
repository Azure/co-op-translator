# Azure AI 设置

使用本指南配置 Azure OpenAI，以进行文本和图像翻译，或添加单独的 OCR 服务。

## 从 Azure Vision Image Analysis 迁移

!!! warning "Azure Vision Image Analysis 4.0 将于 2028 年 9 月 25 日停用"
    Microsoft 已 [弃用 Image Analysis 4.0](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis)。停用后，请求将失败。若要暂时继续使用此提供程序，请明确设置 `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` 并保留 Azure AI Service 凭据。

从 0.25.0 开始，如果提供程序未设置或为空，则会选择 **Azure OpenAI 上的 GPT-6.1 Terra**. 即使存在单独的 OCR 密钥，这也会将整张图像发送到你配置的 Azure OpenAI 资源。升级前，请检查数据处理要求和部署情况。这会影响 `translate -img`未设置内容类型标志的运行以及翻译图像的 API 工作流。仅处理文本的运行不受影响。

在项目的 `.env` 文件或 GitHub Actions 中翻译步骤的 `env` 中选择以下选项之一。

| 提供程序 | 设置 `CO_OP_TRANSLATOR_VISION_PROVIDER` 为 | 检查事项 |
| --- | --- | --- |
| [Azure OpenAI 上的 GPT-6.1 Terra](#translate-images-with-azure-openai) | `azure_openai` (默认) | 配置 Terra 部署。无需单独的 OCR 密钥或终结点。 |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | 保留文本模型。请确认 `AZURE_AI_SERVICE_ENDPOINT` 背后的资源支持 Read，且密钥属于该资源。 |


Microsoft 的 [OCR 迁移指南](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) 将 Document Intelligence 列为替代方案。切换整个工作流之前，请使用一张新图像测试新的提供程序。现有翻译可以从缓存中复用。

## 先决条件

- Azure 订阅。
- 有权创建或使用 Azure AI 资源和模型部署。
- 能够访问所选提供程序所需的 Azure 资源。

## 创建 Azure AI Project

1. 打开 [Azure AI Foundry](https://ai.azure.com).
2. 创建或选择一个项目。
3. 为该项目创建或选择一个 AI 中心。
4. 创建完成后打开项目概述。

## 部署 Azure OpenAI 模型

1. 在项目中，打开 **模型 + 终结点**.
2. 选择 <strong>部署模型</strong>.
3. 选择 `gpt-6.1-terra` 作为默认图像工作流的模型，或选择你偏好的文本模型。
4. 部署模型。
5. 记录终结点、部署名称、模型名称、API 密钥和 API 版本。

!!! note
    Azure OpenAI API 版本与 Azure AI Foundry 中显示的模型版本不同。请选择适用于你的部署的受支持 API 版本。

## 使用 Azure OpenAI 翻译图像

当 `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`时，图像会使用你的聊天部署。使用其他文本模型时，图像默认使用同一 Azure 资源上名为 `gpt-6.1-terra` 的部署。设置 `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` 可覆盖任一名称。对于带编号的凭据组，请使用对应的后缀，例如 `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`。此设置不会更改文本翻译。Co-op Translator 不会预配部署，也不会自动切换提供程序。

请使用支持图像输入、JSON 对象响应，并能在 Azure OpenAI v1 Chat Completions 终结点上以低推理力度运行的部署。以下示例使用 GPT-6.1 Terra。请将部署名称替换为你在 Foundry 中选择的名称。

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

在包含新图像的小型文件夹上运行 `translate -l ko -img --root-dir ./sample-images --concurrency 1` 。源文件已有的翻译会被缓存，因此仅切换提供程序不会刷新这些翻译。

- 此模式会将第一帧完整发送到你配置的 Azure OpenAI 部署。你可以跳过单独的 OCR 设置，并省略 `AZURE_AI_SERVICE_*`。对于标准 Azure OpenAI 配置和运行状况检查，请保留 API 版本。
- 完成启动检查（包括小型图像探测）后，每张图像和每种目标语言会发送一个请求，并返回源文本、翻译和矩形框。回退到带编号的凭据组可能会增加请求数量。每个部署都必须支持相同的功能。
- 渲染器会保留未更改的文本。缺失、无效或折叠的矩形框以及不完整的响应都会导致图像处理失败，不会保存结果。显式的空列表则会保留原图。
- 发布前请检查结果。即使文字正确，小标签、旋转文本、换行句子和附近的图标也可能放置不当。

## 配置单独的图像 OCR

图像翻译会提取文本和像素多边形，翻译文本，然后将译文行渲染回源图像。它不会重新生成整张图像。

如需使用可选的单独 OCR，请使用 **Document Intelligence Read** ，API 版本为 `2024-11-30`。请使用 Document Intelligence 资源或 Foundry/中支持此 API 的 Azure AI Services 资源。使用 `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`选择该资源。OCR 凭据使用下方相同的 `AZURE_AI_SERVICE_*` 变量，包括带编号的回退凭据组。

用于 OCR 的源 PNG、JPEG 和 WebP 图像会规范化为 PNG，且不会更改渲染器的像素网格。与现有渲染器一样，动画图像仅翻译第一帧。

选择 Document Intelligence 会直接检查与 Read 的连接。

在 Azure AI 项目中，找到 Azure AI Services 密钥和终结点。

![查找 Azure AI 服务信息](../../../docs/assets/find-azure-ai-info.png)

记录：

- Azure AI Service 终结点
- Azure AI Service API 密钥

## 环境变量

将凭据添加到你的 `.env` 文件或 CI 机密中。

```bash
# Separate OCR with Document Intelligence Read
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"

# Example text provider for translating extracted lines
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

文本模型仍可配置：Terra 只是一个示例，并非硬编码要求。若要使用 Luna，请将模型和部署变量设置为你可用的 Luna 部署。所选部署必须支持结构化翻译输出，并为每个 OCR 行保留一个对应的输出。

你也可以继续将 `azure_openai` 设为所选项，并将相同的 `AZURE_AI_SERVICE_*` 凭据配置为回退选项。如果 Azure OpenAI 返回无效或截断的图像响应，Co-op Translator 只会针对该图像和语言重试，并使用 Document Intelligence Read，然后分小批次翻译提取出的文本行。如果没有 OCR 凭据，则会报告原始响应错误。

先进行一次仅包含少量图像的翻译：

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

失败的图像会作为失败项报告，并导致 CLI 以非零的部分失败状态退出。它们不会被看似成功的原图副本替代，并会在下次运行时重试。成功处理但未识别出文本的图像仍可保留原图。在记录明确成功状态之前创建的图像元数据会重新处理一次，因为旧元数据可能记录的是失败后回退到原图的情况。

Co-op Translator 还支持可选的回退凭据组。复制一套完整的提供程序凭据，并使用诸如 `_1` 或 `_2`之类的后缀；回退凭据组中的所有变量必须使用相同的后缀。

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## 后续步骤

- 返回 [配置](configuration.md) 以设置本地或 CI 环境变量。
- 使用 [CLI 参考](cli.md) 查看翻译命令。
- 使用 [GitHub Actions](github-actions.md) 自动创建翻译拉取请求。
# Azure AI Setup

Use dis guide to set up Azure OpenAI for text and image translation, or add another OCR service.

## Move from Azure Vision Image Analysis

!!! warning "Azure Vision Image Analysis 4.0 go retire on September 25, 2028"
    Microsoft don [mark Image Analysis 4.0 as deprecated](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis). Request go fail afta e retire. To keep using dis provider for small time, set `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` and keep di Azure AI Service credentials.

From 0.25.0, if you no set provider or e empty, e go select **GPT-6.1 Terra on Azure OpenAI**. Dis go send di full image to di Azure OpenAI resource wey you set up, even if separate OCR keys dey. Check wetin your data handling rules require and your deployment before you upgrade. Dis one affect `translate -img`, runs wey no get content-type flags, and API workflows wey translate images. Text-only runs no dey affected.

Choose one of dese options for your project `.env` file or di translation step `env` for GitHub Actions.

| Provider | Set `CO_OP_TRANSLATOR_VISION_PROVIDER` go | Wetin to check |
| --- | --- | --- |
| [GPT-6.1 Terra on Azure OpenAI](#translate-images-with-azure-openai) | `azure_openai` (default) | Set up your Terra deployment. You no need separate OCR key or endpoint. |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | Keep your text model. Check say di resource wey dey behind `AZURE_AI_SERVICE_ENDPOINT` support Read and say di key belong to dat resource. |


Microsoft [OCR migration guide](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) show say Document Intelligence na one alternative. Test di new provider wit fresh image before you change di whole workflow. You fit reuse old translations from cache.

## Wetin You Need Before You Start

- One Azure subscription.
- Permission to create or use Azure AI resources and model deployments.
- Access to di Azure resources wey your chosen provider need.

## Create Azure AI Project

1. Open [Azure AI Foundry](https://ai.azure.com).
2. Create or choose one project.
3. Create or choose one AI hub for di project.
4. Afta you create am, open di project overview.

## Deploy Azure OpenAI Model

1. For di project, open **Models + endpoints**.
2. Choose **Deploy model**.
3. Choose `gpt-6.1-terra` for di default image workflow, or di model wey you prefer for text.
4. Deploy di model.
5. Write down di endpoint, deployment name, model name, API key, and API version.

!!! note
    Azure OpenAI API version no be di same as di model version wey dey show for Azure AI Foundry. Choose API version wey your deployment support.

## Translate Images wit Azure OpenAI

When `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`, images go use your chat deployment. If you use another text model, images go default to di deployment wey dem name `gpt-6.1-terra` for di same Azure resource. Set `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` to change either name. For numbered credential sets, use di matching suffix, like `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`. Dis setting no dey change text translation. Co-op Translator no dey create deployments or change providers by itself.

Use deployment wey support image input, JSON object responses, and low reasoning effort for di Azure OpenAI v1 Chat Completions endpoint. Dis example use GPT-6.1 Terra. Change di deployment name to di name wey you choose for Foundry.

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Run `translate -l ko -img --root-dir ./sample-images --concurrency 1` for small folder wey get fresh images. E dey cache old translations by source, so changing provider by itself no go refresh dem.

- Dis mode dey send di full first frame to di Azure OpenAI deployment wey you set up. You fit skip di separate OCR setup and leave out `AZURE_AI_SERVICE_*`. Keep di API version for standard Azure OpenAI setup and health check.
- Afta startup checks, wey include small image test, one request for each image and target language go return di source text, translation, and rectangles. Fallback to numbered credential set fit add more requests. Each deployment must support di same capabilities.
- Di renderer dey leave text wey no change for where e dey. If rectangles no dey, no valid, collapse, or responses no complete, di image go fail before e save. If you set empty list yourself, e go keep di original.
- Check di results before you publish dem. Small labels, text wey turn sideways, sentences wey wrap, and icons wey dey near each oda fit land for wrong place even if di words correct.

## Set Up Separate Image OCR

Image translation dey extract text and pixel polygons, translate di text, then render di translated lines back inside di source image. E no dey generate di whole image again.

If you want separate OCR, use **Document Intelligence Read** wit API version `2024-11-30`. Use Document Intelligence resource or Foundry/Azure AI Services resource wey support dis API. Select am wit `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`. OCR credentials dey use di same `AZURE_AI_SERVICE_*` variables wey dey below, including numbered fallback sets.

Source PNG, JPEG, and WebP images dey change to PNG for OCR without changing di renderer pixel grid. Like di renderer wey dey already, na only di first frame of animated image dem go translate.

If you select Document Intelligence, e go check connection to Read directly.

For your Azure AI project, find di Azure AI Services key and endpoint.

![Find Azure AI service information](../../../docs/assets/find-azure-ai-info.png)

Write down:

- Azure AI Service endpoint
- Azure AI Service API key

## Environment Variables

Add di credentials to your `.env` file or CI secrets.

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

You fit still configure di text model: Terra na example, e no be hardcoded requirement. To use Luna, set di model and deployment variables to di Luna deployment wey dey available to you. Di deployment wey you select must support structured translation output and keep one output for each OCR line.

You fit also leave `azure_openai` selected and set up di same `AZURE_AI_SERVICE_*` credentials as fallback. If Azure OpenAI return image response wey no valid or cut short, Co-op Translator go retry only dat image and language wit Document Intelligence Read, then translate di extracted lines in small batches. If OCR credentials no dey, e go report di original response error.

First, run small translation wey only get images:

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

Di system go report failed images as failures, and di CLI go exit wit nonzero partial-failure status. E no go replace dem wit copies of di original wey look successful, and e go try dem again for di next run. Successful images wey no get recognized text fit still keep di original. Image metadata wey dem create before dem start recording explicit success status go process again once, because old metadata fit describe failed fallback to di original image.

Co-op Translator still support optional fallback credential sets. Make copy of complete provider set wit suffixes like `_1` or `_2`; all variables for one fallback set must use di same suffix.

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## Next Steps

- Go back to [Configuration](configuration.md) to set local or CI environment variables.
- Use [CLI Reference](cli.md) for translation commands.
- Use [GitHub Actions](github-actions.md) to automate translation pull requests.
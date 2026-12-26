# Azure AI Setup

Use this guide to configure Azure OpenAI for text and image translation or add a separate OCR service.

## Migrate from Azure Vision Image Analysis

!!! warning "Azure Vision Image Analysis 4.0 retires on September 25, 2028"
    Microsoft has [deprecated Image Analysis 4.0](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis). Requests will fail after retirement. To temporarily retain this provider, explicitly set `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` and keep the Azure AI Service credentials.

Starting in 0.25.0, an unset or empty provider selects **GPT-6.1 Terra on Azure OpenAI**. This sends the full image to your configured Azure OpenAI resource, even if separate OCR keys are present. Check your data handling requirements and deployment before upgrading. This affects `translate -img`, runs with no content-type flags and API workflows that translate images. Text-only runs are unaffected.

Choose one of these options in your project's `.env` file or the translation step's `env` in GitHub Actions.

| Provider | Set `CO_OP_TRANSLATOR_VISION_PROVIDER` to | What to check |
| --- | --- | --- |
| [GPT-6.1 Terra on Azure OpenAI](#translate-images-with-azure-openai) | `azure_openai` (default) | Configure your Terra deployment. No separate OCR key or endpoint is needed. |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | Keep your text model. Verify that the resource behind `AZURE_AI_SERVICE_ENDPOINT` supports Read and that the key belongs to that resource. |


Microsoft's [OCR migration guide](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) lists Document Intelligence as an alternative. Test the new provider with a fresh image before switching a full workflow. Existing translations can be reused from the cache.

## Prerequisites

- An Azure subscription.
- Permission to create or use Azure AI resources and model deployments.
- Access to the Azure resources required by your chosen provider.

## Create an Azure AI Project

1. Open [Azure AI Foundry](https://ai.azure.com).
2. Create or select a project.
3. Create or select an AI hub for the project.
4. Open the project overview after creation.

## Deploy an Azure OpenAI Model

1. In the project, open **Models + endpoints**.
2. Select **Deploy model**.
3. Choose `gpt-6.1-terra` for the default image workflow, or your preferred model for text.
4. Deploy the model.
5. Record the endpoint, deployment name, model name, API key, and API version.

!!! note
    The Azure OpenAI API version is separate from the model version shown in Azure AI Foundry. Choose a supported API version for your deployment.

## Translate images with Azure OpenAI

When `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`, images use your chat deployment. With another text model, images default to the deployment named `gpt-6.1-terra` on the same Azure resource. Set `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` to override either name. For numbered credential sets use the matching suffix, such as `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`. This setting never changes text translation. Co-op Translator does not provision deployments or switch providers automatically.

Use a deployment that supports image input, JSON object responses and low reasoning effort on the Azure OpenAI v1 Chat Completions endpoint. The following example uses GPT-6.1 Terra. Replace the deployment name with the name you chose in Foundry.

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Run `translate -l ko -img --root-dir ./sample-images --concurrency 1` on a small folder with fresh images. Existing translations are cached by source, so switching providers alone does not refresh them.

- This mode sends the full first frame to your configured Azure OpenAI deployment. You can skip the separate OCR setup and omit `AZURE_AI_SERVICE_*`. Keep the API version for the standard Azure OpenAI configuration and health check.
- After startup checks, including a small image probe, one request per image and target language returns the source text, translation and rectangles. A fallback to a numbered credential set can add requests. Each deployment must support the same capabilities.
- The renderer leaves unchanged text in place. Missing, invalid or collapsed rectangles and incomplete responses fail the image before saving. An explicit empty list keeps the original.
- Inspect the results before publishing. Small labels, rotated text, wrapped sentences and nearby icons can be misplaced even when the words are correct.

## Configure separate image OCR

Image translation extracts text and pixel polygons, translates the text, then renders the translated lines back into the source image. It does not regenerate the whole image.

For optional separate OCR, use **Document Intelligence Read** with API version `2024-11-30`. Use a Document Intelligence resource or a Foundry/Azure AI Services resource supporting this API. Select it with `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`. OCR credentials use the same `AZURE_AI_SERVICE_*` variables below, including numbered fallback sets.

Source PNG, JPEG, and WebP images are normalized to PNG for OCR without changing the renderer's pixel grid. As with the existing renderer, only the first frame of an animated image is translated.

Selecting Document Intelligence checks connectivity to Read directly.

In your Azure AI project, find the Azure AI Services key and endpoint.

![Find Azure AI service information](../../../docs/assets/find-azure-ai-info.png)

Record:

- Azure AI Service endpoint
- Azure AI Service API key

## Environment Variables

Add the credentials to your `.env` file or CI secrets.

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

The text model remains configurable: Terra is an example, not a hardcoded requirement. To use Luna, set the model and deployment variables to your available Luna deployment. The selected deployment must support structured translation output and preserve one output per OCR line.

You can also keep `azure_openai` selected and configure the same `AZURE_AI_SERVICE_*` credentials as a fallback. If Azure OpenAI returns an invalid or truncated image response, Co-op Translator retries only that image and language with Document Intelligence Read and translates the extracted lines in small batches. Without OCR credentials, the original response error is reported.

Run a small image-only translation first:

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

Failed images are reported as failures with a nonzero partial-failure CLI exit. They are not replaced by successful-looking copies of the original and are retried on the next run. Successful images with no recognized text can still retain the original. Image metadata created before explicit success status was recorded is reprocessed once, since older metadata may describe a failed original-image fallback.

Co-op Translator also supports optional fallback credential sets. Duplicate a complete provider set with suffixes such as `_1` or `_2`; all variables in a fallback set must share the same suffix.

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## Next Steps

- Return to [Configuration](configuration.md) to set up local or CI environment variables.
- Use [CLI Reference](cli.md) for translation commands.
- Use [GitHub Actions](github-actions.md) to automate translation pull requests.

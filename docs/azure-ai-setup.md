# Azure AI Setup

Use this guide to configure Azure OpenAI for text translation and Document Intelligence Read or Azure AI Vision for image text extraction.

## Prerequisites

- An Azure subscription.
- Permission to create or use Azure AI resources and model deployments.
- A project in Azure AI Foundry or equivalent access to Azure OpenAI and Azure AI Vision resources.

## Create an Azure AI Project

1. Open [Azure AI Foundry](https://ai.azure.com).
2. Create or select a project.
3. Create or select an AI hub for the project.
4. Open the project overview after creation.

## Deploy an Azure OpenAI Model

1. In the project, open **Models + endpoints**.
2. Select **Deploy model**.
3. Choose a GPT model such as `gpt-4o`.
4. Deploy the model.
5. Record the endpoint, deployment name, model name, API key, and API version.

!!! note
    The Azure OpenAI API version is separate from the model version shown in Azure AI Foundry. Choose a supported API version for your deployment.

## Configure Image OCR

Image translation extracts text and pixel polygons, translates the text, then renders the translated lines back into the source image. It does not regenerate the whole image.

For new image translation setups, use **Document Intelligence Read** with API version `2024-11-30`. Use a Document Intelligence resource or a Foundry/Azure AI Services resource supporting this API. Select it with `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`. OCR credentials use the same `AZURE_AI_SERVICE_*` variables below, including numbered fallback sets.

Source PNG, JPEG, and WebP images are normalized to PNG for OCR without changing the renderer's pixel grid. As with the existing renderer, only the first frame of an animated image is translated.

Omit the selector, or set it to `azure_computer_vision`, to retain existing Azure Vision Image Analysis behavior. These services are checked independently: selecting Document Intelligence probes Read, not Image Analysis. Microsoft lists [Document Intelligence as the OCR migration option](https://learn.microsoft.com/azure/ai-services/computer-vision/migration-options) before Image Analysis retires on September 25, 2028.

In your Azure AI project, find the Azure AI Services key and endpoint.

![Find Azure AI service information](assets/find-azure-ai-info.png)

Record:

- Azure AI Service endpoint
- Azure AI Service API key

## Environment Variables

Add the credentials to your `.env` file or CI secrets.

```bash
# Document Intelligence Read, required for image translation
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"

# Azure OpenAI, required for text translation
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

The text model remains configurable: Terra is an example, not a hardcoded requirement. To use Luna, set the model and deployment variables to your available Luna deployment. The selected deployment must support structured translation output and preserve one output per OCR line.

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

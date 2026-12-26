# Azure AI ਸੈਟਅੱਪ

Azure OpenAI ਨੂੰ ਟੈਕਸਟ ਅਤੇ ਚਿੱਤਰਾਂ ਦੇ ਅਨੁਵਾਦ ਲਈ ਕੌਂਫਿਗਰ ਕਰਨ ਜਾਂ ਵੱਖਰੀ OCR ਸੇਵਾ ਜੋੜਨ ਲਈ ਇਸ ਗਾਈਡ ਦੀ ਵਰਤੋਂ ਕਰੋ।

## Azure Vision Image Analysis ਤੋਂ ਮਾਈਗ੍ਰੇਟ ਕਰੋ

!!! warning "Azure Vision Image Analysis 4.0 ਦੀ ਸੇਵਾ 25 ਸਤੰਬਰ, 2028 ਨੂੰ ਬੰਦ ਹੋ ਜਾਵੇਗੀ"
    Microsoft ਨੇ [Image Analysis 4.0 ਨੂੰ ਅਪ੍ਰਚਲਿਤ ਐਲਾਨਿਆ ਹੈ](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis). ਸੇਵਾ ਬੰਦ ਹੋਣ ਤੋਂ ਬਾਅਦ ਬੇਨਤੀਆਂ ਅਸਫਲ ਹੋਣਗੀਆਂ। ਇਸ ਪ੍ਰਦਾਤਾ ਨੂੰ ਅਸਥਾਈ ਤੌਰ 'ਤੇ ਵਰਤਦੇ ਰਹਿਣ ਲਈ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਸੈੱਟ ਕਰੋ `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` ਅਤੇ Azure AI Service ਦੇ ਪ੍ਰਮਾਣ ਪੱਤਰ ਜਿਉਂ ਦੇ ਤਿਉਂ ਰੱਖੋ।

0.25.0 ਤੋਂ ਸ਼ੁਰੂ ਕਰਦੇ ਹੋਏ, ਨਾ-ਸੈੱਟ ਜਾਂ ਖਾਲੀ ਪ੍ਰਦਾਤਾ ਇਹ ਚੁਣਦਾ ਹੈ **Azure OpenAI 'ਤੇ GPT-6.1 Terra**. ਇਸ ਨਾਲ ਪੂਰਾ ਚਿੱਤਰ ਤੁਹਾਡੇ ਕੌਂਫਿਗਰ ਕੀਤੇ Azure OpenAI ਸਰੋਤ ਨੂੰ ਭੇਜਿਆ ਜਾਂਦਾ ਹੈ, ਭਾਵੇਂ ਵੱਖਰੀਆਂ OCR ਕੁੰਜੀਆਂ ਮੌਜੂਦ ਹੋਣ। ਅੱਪਗ੍ਰੇਡ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਆਪਣੀਆਂ ਡਾਟਾ-ਸੰਭਾਲ ਲੋੜਾਂ ਅਤੇ ਡਿਪਲਾਇਮੈਂਟ ਦੀ ਜਾਂਚ ਕਰੋ। ਇਹ ਪ੍ਰਭਾਵਿਤ ਕਰਦਾ ਹੈ `translate -img`, ਉਹ ਰਨ ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਕੋਈ content-type ਫਲੈਗ ਨਹੀਂ ਹੁੰਦੇ, ਅਤੇ ਉਹ API ਵਰਕਫ਼ਲੋ ਜੋ ਚਿੱਤਰਾਂ ਦਾ ਅਨੁਵਾਦ ਕਰਦੇ ਹਨ। ਸਿਰਫ਼ ਟੈਕਸਟ ਵਾਲੇ ਰਨ ਪ੍ਰਭਾਵਿਤ ਨਹੀਂ ਹੁੰਦੇ।

ਆਪਣੇ ਪ੍ਰੋਜੈਕਟ ਦੀ `.env` ਫ਼ਾਈਲ ਜਾਂ ਅਨੁਵਾਦ ਪੜਾਅ ਦੀ `env` GitHub Actions ਵਿੱਚ ਇਹਨਾਂ ਵਿੱਚੋਂ ਇੱਕ ਵਿਕਲਪ ਚੁਣੋ।

| ਪ੍ਰਦਾਤਾ | ਸੈੱਟ ਕਰੋ `CO_OP_TRANSLATOR_VISION_PROVIDER` ਨੂੰ | ਜਾਂਚਣ ਵਾਲੀ ਗੱਲ |
| --- | --- | --- |
| [Azure OpenAI 'ਤੇ GPT-6.1 Terra](#translate-images-with-azure-openai) | `azure_openai` (ਪੂਰਵ-ਨਿਰਧਾਰਤ) | ਆਪਣੀ Terra ਡਿਪਲਾਇਮੈਂਟ ਕੌਂਫਿਗਰ ਕਰੋ। ਵੱਖਰੀ OCR ਕੁੰਜੀ ਜਾਂ ਐਂਡਪੌਇੰਟ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ। |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | ਆਪਣਾ ਟੈਕਸਟ ਮਾਡਲ ਜਿਉਂ ਦਾ ਤਿਉਂ ਰੱਖੋ। ਜਾਂਚੋ ਕਿ `AZURE_AI_SERVICE_ENDPOINT` ਦੇ ਪਿੱਛੇ ਵਾਲਾ ਸਰੋਤ Read ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੈ ਅਤੇ ਕੁੰਜੀ ਉਸੇ ਸਰੋਤ ਦੀ ਹੈ। |


Microsoft ਦੀ [OCR ਮਾਈਗ੍ਰੇਸ਼ਨ ਗਾਈਡ](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) ਵਿੱਚ Document Intelligence ਨੂੰ ਇੱਕ ਵਿਕਲਪ ਵਜੋਂ ਦਰਸਾਇਆ ਗਿਆ ਹੈ। ਪੂਰਾ ਵਰਕਫ਼ਲੋ ਬਦਲਣ ਤੋਂ ਪਹਿਲਾਂ ਨਵੇਂ ਪ੍ਰਦਾਤਾ ਦੀ ਕਿਸੇ ਨਵੇਂ ਚਿੱਤਰ ਨਾਲ ਜਾਂਚ ਕਰੋ। ਮੌਜੂਦਾ ਅਨੁਵਾਦ ਕੈਸ਼ ਤੋਂ ਦੁਬਾਰਾ ਵਰਤੇ ਜਾ ਸਕਦੇ ਹਨ।

## ਪੂਰਵ-ਲੋੜਾਂ

- Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ।
- Azure AI ਸਰੋਤ ਅਤੇ ਮਾਡਲ ਡਿਪਲਾਇਮੈਂਟ ਬਣਾਉਣ ਜਾਂ ਵਰਤਣ ਦੀ ਇਜਾਜ਼ਤ।
- ਤੁਹਾਡੇ ਚੁਣੇ ਹੋਏ ਪ੍ਰਦਾਤਾ ਲਈ ਲੋੜੀਂਦੇ Azure ਸਰੋਤਾਂ ਤੱਕ ਪਹੁੰਚ।

## Azure AI ਪ੍ਰੋਜੈਕਟ ਬਣਾਓ

1. ਖੋਲ੍ਹੋ [Azure AI Foundry](https://ai.azure.com).
2. ਕੋਈ ਪ੍ਰੋਜੈਕਟ ਬਣਾਓ ਜਾਂ ਚੁਣੋ।
3. ਪ੍ਰੋਜੈਕਟ ਲਈ AI ਹੱਬ ਬਣਾਓ ਜਾਂ ਚੁਣੋ।
4. ਬਣਾਉਣ ਤੋਂ ਬਾਅਦ ਪ੍ਰੋਜੈਕਟ ਦਾ ਓਵਰਵਿਊ ਖੋਲ੍ਹੋ।

## Azure OpenAI ਮਾਡਲ ਡਿਪਲੌਇ ਕਰੋ

1. ਪ੍ਰੋਜੈਕਟ ਵਿੱਚ, ਖੋਲ੍ਹੋ **ਮਾਡਲ + ਐਂਡਪੌਇੰਟ**.
2. ਚੁਣੋ **ਮਾਡਲ ਡਿਪਲੌਇ ਕਰੋ**.
3. ਚੁਣੋ `gpt-6.1-terra` ਪੂਰਵ-ਨਿਰਧਾਰਤ ਚਿੱਤਰ ਵਰਕਫ਼ਲੋ ਲਈ, ਜਾਂ ਟੈਕਸਟ ਲਈ ਆਪਣਾ ਪਸੰਦੀਦਾ ਮਾਡਲ।
4. ਮਾਡਲ ਡਿਪਲੌਇ ਕਰੋ।
5. ਐਂਡਪੌਇੰਟ, ਡਿਪਲਾਇਮੈਂਟ ਦਾ ਨਾਮ, ਮਾਡਲ ਦਾ ਨਾਮ, API ਕੁੰਜੀ ਅਤੇ API ਵਰਜਨ ਦਰਜ ਕਰੋ।

!!! note
    Azure OpenAI API ਵਰਜਨ, Azure AI Foundry ਵਿੱਚ ਦਿਖਾਏ ਮਾਡਲ ਵਰਜਨ ਤੋਂ ਵੱਖਰਾ ਹੁੰਦਾ ਹੈ। ਆਪਣੀ ਡਿਪਲਾਇਮੈਂਟ ਲਈ ਸਮਰਥਿਤ API ਵਰਜਨ ਚੁਣੋ।

## Azure OpenAI ਨਾਲ ਚਿੱਤਰਾਂ ਦਾ ਅਨੁਵਾਦ ਕਰੋ

ਜਦੋਂ `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`ਹੁੰਦਾ ਹੈ, ਤਾਂ ਚਿੱਤਰ ਤੁਹਾਡੀ ਚੈਟ ਡਿਪਲਾਇਮੈਂਟ ਵਰਤਦੇ ਹਨ। ਕਿਸੇ ਹੋਰ ਟੈਕਸਟ ਮਾਡਲ ਨਾਲ, ਚਿੱਤਰ ਮੂਲ ਰੂਪ ਵਿੱਚ ਉਸੇ Azure ਸਰੋਤ 'ਤੇ ਨਾਮ ਵਾਲੀ ਡਿਪਲਾਇਮੈਂਟ ਵਰਤਦੇ ਹਨ `gpt-6.1-terra` ਨੂੰ `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` ਦੋਨਾਂ ਵਿੱਚੋਂ ਕਿਸੇ ਵੀ ਨਾਮ ਨੂੰ ਬਦਲਣ ਲਈ ਸੈੱਟ ਕਰੋ। ਨੰਬਰ ਵਾਲੇ ਪ੍ਰਮਾਣ ਪੱਤਰ ਸਮੂਹਾਂ ਲਈ ਮੇਲ ਖਾਂਦਾ ਪਿਛੇਤਰ ਵਰਤੋ, ਜਿਵੇਂ ਕਿ `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`। ਇਹ ਸੈਟਿੰਗ ਟੈਕਸਟ ਅਨੁਵਾਦ ਨੂੰ ਕਦੇ ਨਹੀਂ ਬਦਲਦੀ। Co-op Translator ਆਪਣੇ ਆਪ ਡਿਪਲਾਇਮੈਂਟ ਮੁਹੱਈਆ ਨਹੀਂ ਕਰਦਾ ਜਾਂ ਪ੍ਰਦਾਤਾ ਨਹੀਂ ਬਦਲਦਾ।

ਅਜਿਹੀ ਡਿਪਲਾਇਮੈਂਟ ਵਰਤੋ ਜੋ Azure OpenAI v1 Chat Completions ਐਂਡਪੌਇੰਟ 'ਤੇ ਚਿੱਤਰ ਇਨਪੁੱਟ, JSON object ਜਵਾਬਾਂ ਅਤੇ ਘੱਟ reasoning effort ਦਾ ਸਮਰਥਨ ਕਰਦੀ ਹੋਵੇ। ਹੇਠਾਂ ਦਿੱਤੀ ਉਦਾਹਰਨ GPT-6.1 Terra ਵਰਤਦੀ ਹੈ। ਡਿਪਲਾਇਮੈਂਟ ਦੇ ਨਾਮ ਦੀ ਥਾਂ Foundry ਵਿੱਚ ਚੁਣਿਆ ਆਪਣਾ ਨਾਮ ਦਿਓ।

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

ਚਲਾਓ `translate -l ko -img --root-dir ./sample-images --concurrency 1` ਨਵੇਂ ਚਿੱਤਰਾਂ ਵਾਲੇ ਛੋਟੇ ਫੋਲਡਰ 'ਤੇ। ਮੌਜੂਦਾ ਅਨੁਵਾਦ ਸਰੋਤ ਦੇ ਆਧਾਰ 'ਤੇ ਕੈਸ਼ ਕੀਤੇ ਜਾਂਦੇ ਹਨ, ਇਸ ਲਈ ਸਿਰਫ਼ ਪ੍ਰਦਾਤਾ ਬਦਲਣ ਨਾਲ ਉਹ ਮੁੜ ਤਿਆਰ ਨਹੀਂ ਹੁੰਦੇ।

- ਇਹ ਮੋਡ ਪੂਰਾ ਪਹਿਲਾ ਫਰੇਮ ਤੁਹਾਡੀ ਕੌਂਫਿਗਰ ਕੀਤੀ Azure OpenAI ਡਿਪਲਾਇਮੈਂਟ ਨੂੰ ਭੇਜਦਾ ਹੈ। ਤੁਸੀਂ ਵੱਖਰਾ OCR ਸੈੱਟਅੱਪ ਛੱਡ ਸਕਦੇ ਹੋ ਅਤੇ ਇਸਨੂੰ ਸ਼ਾਮਲ ਨਾ ਕਰੋ `AZURE_AI_SERVICE_*`। ਮਿਆਰੀ Azure OpenAI ਕੌਂਫਿਗਰੇਸ਼ਨ ਅਤੇ ਹੈਲਥ ਚੈੱਕ ਲਈ API ਵਰਜਨ ਜਿਉਂ ਦਾ ਤਿਉਂ ਰੱਖੋ।
- ਸ਼ੁਰੂਆਤੀ ਜਾਂਚਾਂ ਤੋਂ ਬਾਅਦ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਚਿੱਤਰ ਦੀ ਛੋਟੀ ਜਾਂਚ ਵੀ ਸ਼ਾਮਲ ਹੈ, ਹਰ ਚਿੱਤਰ ਅਤੇ ਟੀਚਾ ਭਾਸ਼ਾ ਲਈ ਇੱਕ ਬੇਨਤੀ ਸਰੋਤ ਟੈਕਸਟ, ਅਨੁਵਾਦ ਅਤੇ ਆਇਤਾਕਾਰ ਹੱਦਾਂ ਵਾਪਸ ਕਰਦੀ ਹੈ। ਨੰਬਰ ਵਾਲੇ ਪ੍ਰਮਾਣ ਪੱਤਰ ਸਮੂਹ 'ਤੇ ਫਾਲਬੈਕ ਹੋਣ ਨਾਲ ਹੋਰ ਬੇਨਤੀਆਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਹਰ ਡਿਪਲਾਇਮੈਂਟ ਨੂੰ ਇੱਕੋ ਜਿਹੀਆਂ ਸਮਰੱਥਾਵਾਂ ਦਾ ਸਮਰਥਨ ਕਰਨਾ ਲਾਜ਼ਮੀ ਹੈ।
- ਰੈਂਡਰਰ ਨਾ ਬਦਲੇ ਟੈਕਸਟ ਨੂੰ ਉਸਦੀ ਥਾਂ 'ਤੇ ਰਹਿਣ ਦਿੰਦਾ ਹੈ। ਗੁੰਮ, ਅਵੈਧ ਜਾਂ ਸੁੱਟੜੀਆਂ ਹੋਈਆਂ ਆਇਤਾਕਾਰ ਹੱਦਾਂ ਅਤੇ ਅਧੂਰੇ ਜਵਾਬਾਂ ਕਾਰਨ ਸੰਭਾਲਣ ਤੋਂ ਪਹਿਲਾਂ ਚਿੱਤਰ ਅਸਫਲ ਹੋ ਜਾਂਦਾ ਹੈ। ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਦਿੱਤੀ ਖਾਲੀ ਸੂਚੀ ਮੂਲ ਚਿੱਤਰ ਨੂੰ ਜਿਉਂ ਦਾ ਤਿਉਂ ਰੱਖਦੀ ਹੈ।
- ਪ੍ਰਕਾਸ਼ਿਤ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਨਤੀਜਿਆਂ ਦੀ ਜਾਂਚ ਕਰੋ। ਸ਼ਬਦ ਸਹੀ ਹੋਣ ਦੇ ਬਾਵਜੂਦ ਛੋਟੇ ਲੇਬਲ, ਘੁੰਮਿਆ ਹੋਇਆ ਟੈਕਸਟ, ਲਪੇਟੇ ਵਾਕ ਅਤੇ ਨੇੜਲੇ ਆਈਕਨ ਗਲਤ ਥਾਂ ਰੱਖੇ ਜਾ ਸਕਦੇ ਹਨ।

## ਵੱਖਰਾ ਚਿੱਤਰ OCR ਕੌਂਫਿਗਰ ਕਰੋ

ਚਿੱਤਰ ਅਨੁਵਾਦ ਵਿੱਚ ਟੈਕਸਟ ਅਤੇ ਪਿਕਸਲ ਬਹੁਭੁਜ ਕੱਢੇ ਜਾਂਦੇ ਹਨ, ਟੈਕਸਟ ਦਾ ਅਨੁਵਾਦ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, ਫਿਰ ਅਨੁਵਾਦਿਤ ਲਾਈਨਾਂ ਨੂੰ ਸਰੋਤ ਚਿੱਤਰ ਵਿੱਚ ਮੁੜ ਰੈਂਡਰ ਕੀਤਾ ਜਾਂਦਾ ਹੈ। ਇਸ ਨਾਲ ਪੂਰਾ ਚਿੱਤਰ ਮੁੜ ਨਹੀਂ ਬਣਾਇਆ ਜਾਂਦਾ।

ਵਿਕਲਪਿਕ ਵੱਖਰੇ OCR ਲਈ, ਵਰਤੋ **Document Intelligence Read** API ਵਰਜਨ `2024-11-30`ਵਾਲੇ Document Intelligence ਸਰੋਤ ਜਾਂ Foundry/ਇਸ API ਦਾ ਸਮਰਥਨ ਕਰਨ ਵਾਲੇ Azure AI Services ਸਰੋਤ ਨੂੰ ਵਰਤੋ। ਇਸਨੂੰ ਇਸ ਨਾਲ ਚੁਣੋ `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`। OCR ਪ੍ਰਮਾਣ ਪੱਤਰ ਹੇਠਾਂ ਦਿੱਤੇ ਉਹੀ `AZURE_AI_SERVICE_*` ਵੇਰੀਏਬਲ ਵਰਤਦੇ ਹਨ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਨੰਬਰ ਵਾਲੇ ਫਾਲਬੈਕ ਸਮੂਹ ਵੀ ਸ਼ਾਮਲ ਹਨ।

ਸਰੋਤ PNG, JPEG ਅਤੇ WebP ਚਿੱਤਰਾਂ ਨੂੰ OCR ਲਈ PNG ਵਿੱਚ ਨਾਰਮਲਾਈਜ਼ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, ਪਰ ਰੈਂਡਰਰ ਦਾ ਪਿਕਸਲ ਗ੍ਰਿਡ ਨਹੀਂ ਬਦਲਦਾ। ਮੌਜੂਦਾ ਰੈਂਡਰਰ ਵਾਂਗ, ਐਨੀਮੇਟਡ ਚਿੱਤਰ ਦੇ ਸਿਰਫ਼ ਪਹਿਲੇ ਫਰੇਮ ਦਾ ਅਨੁਵਾਦ ਹੁੰਦਾ ਹੈ।

Document Intelligence ਚੁਣਨ ਨਾਲ Read ਨਾਲ ਸਿੱਧੀ ਕਨੈਕਟੀਵਿਟੀ ਦੀ ਜਾਂਚ ਹੁੰਦੀ ਹੈ।

ਆਪਣੇ Azure AI ਪ੍ਰੋਜੈਕਟ ਵਿੱਚ Azure AI Services ਦੀ ਕੁੰਜੀ ਅਤੇ ਐਂਡਪੌਇੰਟ ਲੱਭੋ।

![Azure AI ਸੇਵਾ ਦੀ ਜਾਣਕਾਰੀ ਲੱਭੋ](../../../docs/assets/find-azure-ai-info.png)

ਦਰਜ ਕਰੋ:

- Azure AI Service ਐਂਡਪੌਇੰਟ
- Azure AI Service API ਕੁੰਜੀ

## ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ

ਪ੍ਰਮਾਣ ਪੱਤਰ ਆਪਣੀ `.env` ਫ਼ਾਈਲ ਜਾਂ CI ਸੀਕ੍ਰੇਟਸ ਵਿੱਚ ਸ਼ਾਮਲ ਕਰੋ।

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

ਟੈਕਸਟ ਮਾਡਲ ਨੂੰ ਕੌਂਫਿਗਰ ਕਰਨ ਦੀ ਸਹੂਲਤ ਬਰਕਰਾਰ ਹੈ: Terra ਇੱਕ ਉਦਾਹਰਨ ਹੈ, ਕੋਈ ਹਾਰਡਕੋਡ ਕੀਤੀ ਲੋੜ ਨਹੀਂ। Luna ਵਰਤਣ ਲਈ, ਮਾਡਲ ਅਤੇ ਡਿਪਲਾਇਮੈਂਟ ਵੇਰੀਏਬਲ ਆਪਣੀ ਉਪਲਬਧ Luna ਡਿਪਲਾਇਮੈਂਟ 'ਤੇ ਸੈੱਟ ਕਰੋ। ਚੁਣੀ ਡਿਪਲਾਇਮੈਂਟ ਨੂੰ ਸੰਰਚਿਤ ਅਨੁਵਾਦ ਆਉਟਪੁੱਟ ਦਾ ਸਮਰਥਨ ਕਰਨਾ ਅਤੇ ਹਰ OCR ਲਾਈਨ ਲਈ ਇੱਕ ਆਉਟਪੁੱਟ ਬਰਕਰਾਰ ਰੱਖਣਾ ਲਾਜ਼ਮੀ ਹੈ।

ਤੁਸੀਂ `azure_openai` ਚੁਣਿਆ ਰੱਖ ਕੇ ਉਹੀ `AZURE_AI_SERVICE_*` ਪ੍ਰਮਾਣ ਪੱਤਰ ਫਾਲਬੈਕ ਵਜੋਂ ਵੀ ਕੌਂਫਿਗਰ ਕਰ ਸਕਦੇ ਹੋ। ਜੇ Azure OpenAI ਅਵੈਧ ਜਾਂ ਕੱਟਿਆ ਹੋਇਆ ਚਿੱਤਰ ਜਵਾਬ ਵਾਪਸ ਕਰਦਾ ਹੈ, ਤਾਂ Co-op Translator ਸਿਰਫ਼ ਉਸ ਚਿੱਤਰ ਅਤੇ ਭਾਸ਼ਾ ਲਈ Document Intelligence Read ਨਾਲ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰਦਾ ਹੈ ਅਤੇ ਕੱਢੀਆਂ ਲਾਈਨਾਂ ਦਾ ਛੋਟੇ ਬੈਚਾਂ ਵਿੱਚ ਅਨੁਵਾਦ ਕਰਦਾ ਹੈ। OCR ਪ੍ਰਮਾਣ ਪੱਤਰ ਨਾ ਹੋਣ 'ਤੇ, ਮੂਲ ਜਵਾਬ ਦੀ ਗਲਤੀ ਦੱਸੀ ਜਾਂਦੀ ਹੈ।

ਪਹਿਲਾਂ ਸਿਰਫ਼ ਚਿੱਤਰਾਂ ਦਾ ਛੋਟਾ ਅਨੁਵਾਦ ਚਲਾਓ:

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

ਅਸਫਲ ਚਿੱਤਰਾਂ ਨੂੰ ਅਸਫਲਤਾਵਾਂ ਵਜੋਂ ਦਰਸਾਇਆ ਜਾਂਦਾ ਹੈ ਅਤੇ CLI ਨਾਨ-ਜ਼ੀਰੋ ਅੰਸ਼ਕ-ਅਸਫਲਤਾ ਕੋਡ ਨਾਲ ਬੰਦ ਹੁੰਦਾ ਹੈ। ਉਨ੍ਹਾਂ ਦੀ ਥਾਂ ਮੂਲ ਚਿੱਤਰ ਦੀਆਂ ਸਫਲ ਦਿਸਣ ਵਾਲੀਆਂ ਨਕਲਾਂ ਨਹੀਂ ਰੱਖੀਆਂ ਜਾਂਦੀਆਂ ਅਤੇ ਅਗਲੀ ਵਾਰ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਬਿਨਾਂ ਪਛਾਣੇ ਟੈਕਸਟ ਵਾਲੇ ਸਫਲ ਚਿੱਤਰ ਫਿਰ ਵੀ ਮੂਲ ਚਿੱਤਰ ਨੂੰ ਜਿਉਂ ਦਾ ਤਿਉਂ ਰੱਖ ਸਕਦੇ ਹਨ। ਸਪਸ਼ਟ ਸਫਲਤਾ ਸਥਿਤੀ ਦਰਜ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ ਬਣਿਆ ਚਿੱਤਰ ਮੈਟਾਡਾਟਾ ਇੱਕ ਵਾਰ ਮੁੜ ਪ੍ਰਕਿਰਿਆ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, ਕਿਉਂਕਿ ਪੁਰਾਣਾ ਮੈਟਾਡਾਟਾ ਅਸਫਲ ਮੂਲ-ਚਿੱਤਰ ਫਾਲਬੈਕ ਦਰਸਾ ਸਕਦਾ ਹੈ।

Co-op Translator ਵਿਕਲਪਿਕ ਫਾਲਬੈਕ ਪ੍ਰਮਾਣ ਪੱਤਰ ਸਮੂਹਾਂ ਦਾ ਵੀ ਸਮਰਥਨ ਕਰਦਾ ਹੈ। ਪੂਰੇ ਪ੍ਰਦਾਤਾ ਸਮੂਹ ਦੀ ਨਕਲ ਕਰਕੇ ਇਸ ਤਰ੍ਹਾਂ ਦੇ ਪਿਛੇਤਰ ਲਗਾਓ `_1` ਜਾਂ `_2`; ਫਾਲਬੈਕ ਸਮੂਹ ਦੇ ਸਾਰੇ ਵੇਰੀਏਬਲਾਂ ਦਾ ਪਿਛੇਤਰ ਇੱਕੋ ਜਿਹਾ ਹੋਣਾ ਲਾਜ਼ਮੀ ਹੈ।

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## ਅਗਲੇ ਕਦਮ

- ਵਾਪਸ ਜਾਓ [ਕੌਂਫਿਗਰੇਸ਼ਨ](configuration.md) ਸਥਾਨਕ ਜਾਂ CI ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਸੈੱਟ ਕਰਨ ਲਈ।
- ਵਰਤੋ [CLI ਹਵਾਲਾ](cli.md) ਅਨੁਵਾਦ ਕਮਾਂਡਾਂ ਲਈ।
- ਵਰਤੋ [GitHub Actions](github-actions.md) ਅਨੁਵਾਦ ਦੀਆਂ ਪੁਲ ਬੇਨਤੀਆਂ ਸਵੈਚਾਲਿਤ ਕਰਨ ਲਈ।
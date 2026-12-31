# ਸੰਰਚਨਾ

Co-op Translator ਲਈ ਇੱਕ ਭਾਸ਼ਾ ਮਾਡਲ ਪ੍ਰਦਾਤਾ ਲਾਜ਼ਮੀ ਹੈ। ਚਿੱਤਰ ਅਨੁਵਾਦ ਲਈ ਇੱਕ [ਚਿੱਤਰ ਪ੍ਰਦਾਤਾ](#azure-ai-vision).

ਸੰਰਚਨਾ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲਾਂ ਤੋਂ ਪੜ੍ਹੀ ਜਾਂਦੀ ਹੈ। ਸਥਾਨਕ ਪ੍ਰੋਜੈਕਟਾਂ ਲਈ, ਉਹਨਾਂ ਨੂੰ ਪ੍ਰੋਜੈਕਟ ਦੇ ਰੂਟ ਵਿੱਚ ਇੱਕ `.env` ਫ਼ਾਈਲ ਵਿੱਚ ਰੱਖੋ।

Azure ਸਰੋਤ ਸੈੱਟਅੱਪ ਲਈ ਵੇਖੋ [Azure AI ਸੈੱਟਅੱਪ](azure-ai-setup.md).

## ਸਥਾਨਕ ਰਨਟਾਈਮ ਸੈੱਟਅੱਪ

CLI ਨੂੰ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਵਰਚੁਅਲ ਵਾਤਾਵਰਣ ਵਰਤੋ। Co-op Translator Python 3.11 ਤੋਂ 3.14 ਤੱਕ ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੈ।

CLI ਦੀ ਆਮ ਵਰਤੋਂ ਲਈ, ਪ੍ਰਕਾਸ਼ਿਤ ਪੈਕੇਜ ਨੂੰ ਵਰਚੁਅਲ ਵਾਤਾਵਰਣ ਵਿੱਚ ਇੰਸਟਾਲ ਕਰੋ:

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install co-op-translator
translate --help
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install co-op-translator
translate --help
```

### ਰਿਪੋਜ਼ਟਰੀ ਵਿਕਾਸ

ਰਿਪੋਜ਼ਟਰੀ ਵਿਕਾਸ ਲਈ, ਇਸ ਦੀ ਬਜਾਏ ਪ੍ਰੋਜੈਕਟ ਦੇ ਰੂਟ ਤੋਂ ਨਿਰਭਰਤਾਵਾਂ ਇੰਸਟਾਲ ਕਰੋ:

```bash
poetry install
poetry run translate --help
```

CLI ਉਪਲਬਧ ਹੋਣ ਤੋਂ ਬਾਅਦ, ਇੱਕ ਭਾਸ਼ਾ ਮਾਡਲ ਪ੍ਰਦਾਤਾ ਸੰਰਚਿਤ ਕਰੋ `.env`.

## ਪ੍ਰਦਾਤਾ ਦੀ ਚੋਣ

ਟੂਲ ਇਸ ਕ੍ਰਮ ਵਿੱਚ ਪ੍ਰਦਾਤਾਵਾਂ ਦਾ ਆਪਣੇ ਆਪ ਪਤਾ ਲਗਾਉਂਦਾ ਹੈ:

1. Azure OpenAI
2. OpenAI
3. Anthropic

ਅਨੁਵਾਦ ਲਈ ਪ੍ਰਦਾਤਾ ਦੇ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਲਾਜ਼ਮੀ ਹਨ, ਪਰ ਪੂਰਵ-ਝਲਕ ਵਰਗੇ ਕੰਮਾਂ ਲਈ ਨਹੀਂ, ਜਿਵੇਂ ਕਿ `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`, ਅਤੇ `run_review` ਨਿਰਧਾਰਤ ਰੱਖ-ਰਖਾਅ ਕਾਰਵਾਈਆਂ ਹਨ ਅਤੇ ਇਨ੍ਹਾਂ ਲਈ ਪ੍ਰਦਾਤਾ ਦੇ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਲੋੜੀਂਦੇ ਨਹੀਂ ਹਨ।

## ਮਾਡਲ ਕਲਾਇੰਟ ਬੈਕਐਂਡ

Co-op Translator 0.22.0 ਤੋਂ ਸ਼ੁਰੂ ਕਰਦੇ ਹੋਏ, Azure OpenAI, OpenAI ਅਤੇ Anthropic ਮੂਲ ਰੂਪ ਵਿੱਚ Microsoft Agent Framework ਵਰਤਦੇ ਹਨ। ਆਮ ਵਰਤੋਂ ਲਈ ਕਿਸੇ ਬੈਕਐਂਡ ਸੈਟਿੰਗ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ।

ਅਨੁਕੂਲਤਾ ਲਈ Semantic Kernel ਅਸਥਾਈ ਤੌਰ 'ਤੇ ਉਪਲਬਧ ਹੈ। ਇਸਨੂੰ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਚੁਣਨ ਲਈ, ਇਹ ਸੈੱਟ ਕਰੋ:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Semantic Kernel ਵਰਤਣ ਨਾਲ ਬੰਦ ਕੀਤੇ ਜਾਣ ਬਾਰੇ ਚੇਤਾਵਨੀ ਆਉਂਦੀ ਹੈ। ਅਨੁਕੂਲਤਾ ਨਤੀਜਿਆਂ ਅਤੇ ਵਰਤੋਂਕਾਰਾਂ ਦੇ ਫੀਡਬੈਕ ਦੇ ਅਧੀਨ, ਪੈਕੇਜ ਵਿੱਚ Semantic Kernel ਨੂੰ 0.23.0 ਵਿੱਚ ਵਿਕਲਪੀ ਨਿਰਭਰਤਾ ਬਣਾਉਣ ਅਤੇ 0.24.0 ਵਿੱਚ ਏਕੀਕਰਨ ਹਟਾਉਣ ਦੀ ਯੋਜਨਾ ਹੈ। Anthropic ਲਈ ਲੋੜੀਂਦਾ ਹੈ `agent-framework`; Anthropic ਨਾਲ ਇਸਨੂੰ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਚੁਣਨ `semantic-kernel` 'ਤੇ ਸੰਰਚਨਾ ਤਰੁੱਟੀ ਆਉਂਦੀ ਹੈ। ਗਲਤ ਮੁੱਲ ਪ੍ਰਦਾਤਾ-ਅਧਾਰਿਤ ਅਨੁਵਾਦਕ ਦੀ ਸ਼ੁਰੂਆਤ ਦੌਰਾਨ ਤਰੁੱਟੀ ਦਿੰਦੇ ਹਨ, ਨਾ ਕਿ ਚੁੱਪਚਾਪ ਕਿਸੇ ਹੋਰ ਵਿਕਲਪ ਵੱਲ ਮੁੜਦੇ ਹਨ। ਰੋਲਆਉਟ ਦੀ ਪਾਲਣਾ ਕਰੋ ਅਤੇ ਰੁਕਾਵਟਾਂ ਦੀ ਰਿਪੋਰਟ ਇੱਥੇ ਕਰੋ [GitHub ਇਸ਼ੂ #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

Azure OpenAI ਵਰਤੋ ਜਦੋਂ ਤੁਹਾਡਾ ਮਾਡਲ Azure AI Foundry ਜਾਂ Azure OpenAI Service ਵਿੱਚ ਤੈਨਾਤ ਹੋਵੇ।

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

ਅਨੁਵਾਦ ਸ਼ੁਰੂ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ ਕਨੈਕਟੀਵਿਟੀ ਜਾਂਚ ਐਂਡਪੌਇੰਟ, API ਕੁੰਜੀ, API ਸੰਸਕਰਣ ਅਤੇ ਤੈਨਾਤੀ ਦੇ ਨਾਮ ਦੀ ਵਰਤੋਂ ਕਰਦੀ ਹੈ।

## OpenAI

OpenAI API ਨੂੰ ਸਿੱਧਾ ਕਾਲ ਕਰਨ ਵੇਲੇ OpenAI ਵਰਤੋ।

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` ਲਾਜ਼ਮੀ ਹੈ ਕਿਉਂਕਿ ਅਨੁਵਾਦਕ ਨੂੰ API ਕਾਲਾਂ ਲਈ ਸਪਸ਼ਟ ਚੈਟ ਮਾਡਲ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ।

ਛੱਡੋ `OPENAI_ORG_ID` ਅਤੇ `OPENAI_BASE_URL` ਨੂੰ ਡਿਫ਼ਾਲਟ ਸੈੱਟਅੱਪ ਲਈ ਅਣਸੈੱਟ ਰੱਖੋ। ਸੰਗਠਨ ID ਸਿਰਫ਼ ਤਾਂ ਸ਼ਾਮਲ ਕਰੋ ਜੇ ਤੁਹਾਡੇ ਖਾਤੇ ਨੂੰ ਇਸਦੀ ਲੋੜ ਹੋਵੇ, ਜਾਂ ਬੇਸ URL ਸਿਰਫ਼ ਕਸਟਮ ਐਂਡਪੌਇੰਟ ਵਰਤਣ ਵੇਲੇ। ਵਿਕਲਪੀ ਸੈਟਿੰਗਾਂ ਲਈ ਪਲੇਸਹੋਲਡਰ ਮੁੱਲਾਂ ਦੀ ਨਕਲ ਨਾ ਕਰੋ।

## Anthropic Claude

Claude API ਨੂੰ ਸਿੱਧਾ ਕਾਲ ਕਰਨ ਵੇਲੇ Anthropic ਵਰਤੋ। ਬਣਾਓ [Anthropic API ਕੁੰਜੀ](https://platform.claude.com/docs/en/get-started) ਅਤੇ ਕੋਈ ਸਮਰਥਿਤ ਚੁਣੋ [Claude ਮਾਡਲ ID](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` ਅਤੇ `ANTHROPIC_MODEL` ਲਾਜ਼ਮੀ ਹਨ। ਤੁਹਾਨੂੰ ਇਹ ਸੈੱਟ ਕਰਨ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ `CO_OP_TRANSLATOR_MODEL_CLIENT`; Agent Framework ਡਿਫ਼ਾਲਟ ਬੈਕਐਂਡ ਹੈ।

ਛੱਡੋ `ANTHROPIC_BASE_URL` Anthropic API ਲਈ ਅਣਸੈੱਟ। ਇਸਨੂੰ ਸਿਰਫ਼ ਕਸਟਮ ਐਂਡਪੌਇੰਟ ਵਰਤਣ ਵੇਲੇ ਸੈੱਟ ਕਰੋ।

`ANTHROPIC_MAX_TOKENS` ਦਾ ਡਿਫ਼ਾਲਟ ਮੁੱਲ ਹੈ `8192`, ਜਿਸ ਨਾਲ Meitei Mayek ਵਰਗੀਆਂ ਵੱਧ ਟੋਕਨ ਵਰਤਣ ਵਾਲੀਆਂ ਲਿਪੀਆਂ ਲਈ ਥਾਂ ਰਹਿੰਦੀ ਹੈ। ਜੇ ਤੁਹਾਡਾ ਮਾਡਲ ਜਾਂ Anthropic-ਅਨੁਕੂਲ ਐਂਡਪੌਇੰਟ ਇਸ ਤੋਂ ਘੱਟ ਆਉਟਪੁੱਟ ਸੀਮਾ ਰੱਖਦਾ ਹੈ, ਤਾਂ ਇਸਨੂੰ ਘਟਾਓ।

## Azure AI Vision

ਚਿੱਤਰ ਅਨੁਵਾਦ ਲਈ ਡਿਫ਼ਾਲਟ ਹੈ [Azure OpenAI 'ਤੇ GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)। ਇਹ Terra ਚੈਟ ਤੈਨਾਤੀ ਵਰਤਦਾ ਹੈ ਜਾਂ, ਕਿਸੇ ਹੋਰ ਟੈਕਸਟ ਮਾਡਲ ਲਈ, ਇਸ ਨਾਮ ਵਾਲੀ ਤੈਨਾਤੀ ਵਰਤਦਾ ਹੈ `gpt-6.1-terra`। ਸੈੱਟ ਕਰੋ `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` ਕਸਟਮ ਤੈਨਾਤੀ ਲਈ। ਵੱਖਰੀਆਂ OCR ਕੁੰਜੀਆਂ ਡਿਫ਼ਾਲਟ ਨੂੰ ਨਹੀਂ ਬਦਲਦੀਆਂ।

ਵੱਖਰੇ OCR ਲਈ, ਆਪਣੇ ਮੌਜੂਦਾ ਟੈਕਸਟ ਪ੍ਰਦਾਤਾ ਦੇ ਨਾਲ Document Intelligence Read ਸੰਰਚਿਤ ਕਰੋ (Azure OpenAI, OpenAI ਜਾਂ Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

ਪੁਰਾਣੇ ਪ੍ਰਦਾਤਾ ਲਈ ਲੋੜੀਂਦਾ ਹੈ `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`। Microsoft Image Analysis 4.0 ਨੂੰ ਇਸ ਮਿਤੀ 'ਤੇ ਬੰਦ ਕਰ ਦੇਵੇਗਾ **25 ਸਤੰਬਰ, 2028**. [ਮਾਈਗ੍ਰੇਸ਼ਨ ਦੇ ਕਦਮ ਵੇਖੋ](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

ਜੇ ਚਿੱਤਰ ਅਨੁਵਾਦ ਚੁਣਿਆ ਗਿਆ ਹੈ ਅਤੇ `-img`, `images=True`ਜਾਂ ਕੋਈ ਸਮੱਗਰੀ-ਕਿਸਮ ਫਿਲਟਰ ਨਹੀਂ ਹੈ, ਤਾਂ ਟੂਲ ਅਨੁਵਾਦ ਸ਼ੁਰੂ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ Vision ਸੰਰਚਨਾ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ।

## ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਦੇ ਕਈ ਸੈੱਟ

ਸੰਰਚਨਾ ਪਰਤ ਵੇਰੀਏਬਲਾਂ ਦੇ ਨਾਮ ਦੇ ਅੰਤ 'ਤੇ ਇੱਕੋ ਇੰਡੈਕਸ ਜੋੜ ਕੇ ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਦੇ ਕਈ ਸੈੱਟਾਂ ਦਾ ਸਮਰਥਨ ਕਰਦੀ ਹੈ:

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"

AZURE_OPENAI_API_KEY_2="..."
AZURE_OPENAI_ENDPOINT_2="https://<resource-2>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_2="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_2="<deployment-2>"
AZURE_OPENAI_API_VERSION_2="2024-12-01-preview"
```

ਹਰ ਸੈੱਟ ਪੂਰਾ ਹੋਣਾ ਲਾਜ਼ਮੀ ਹੈ। ਅਨੁਵਾਦ ਜਾਰੀ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ ਹੈਲਥ ਜਾਂਚ ਕਾਰਜਸ਼ੀਲ ਸੈੱਟ ਚੁਣਦੀ ਹੈ।

OpenAI ਅਤੇ Anthropic ਇੱਕੋ ਸਫ਼ਿਕਸ ਰਵਾਇਤ ਦਾ ਸਮਰਥਨ ਕਰਦੇ ਹਨ। ਪ੍ਰਮਾਣ-ਪੱਤਰ ਸੈੱਟ ਦੇ ਹਰ ਵੇਰੀਏਬਲ ਲਈ ਇੱਕੋ ਸਫ਼ਿਕਸ ਰੱਖੋ, ਜਿਸ ਵਿੱਚ ਵਿਕਲਪੀ ਮੁੱਲ ਵੀ ਸ਼ਾਮਲ ਹਨ ਜਿਵੇਂ `OPENAI_BASE_URL_1` ਜਾਂ `ANTHROPIC_BASE_URL_1`.

## ਕਮਾਂਡ ਦੀਆਂ ਲੋੜਾਂ

| ਕਮਾਂਡ ਜਾਂ API | LLM ਲੋੜੀਂਦਾ | Vision ਲੋੜੀਂਦਾ | ਨੋਟਸ |
| --- | --- | --- | --- |
| `translate -md` | ਹਾਂ | ਨਹੀਂ | ਸਿਰਫ਼ Markdown ਦਾ ਅਨੁਵਾਦ ਕਰਦਾ ਹੈ। |
| `translate -nb` | ਹਾਂ | ਨਹੀਂ | ਸਿਰਫ਼ ਨੋਟਬੁੱਕਾਂ ਦਾ ਅਨੁਵਾਦ ਕਰਦਾ ਹੈ। |
| `translate -img` | ਹਾਂ | ਹਾਂ | ਸਿਰਫ਼ ਚਿੱਤਰਾਂ ਦਾ ਅਨੁਵਾਦ ਕਰਦਾ ਹੈ। |
| `translate` ਕਿਸੇ ਕਿਸਮ ਦੇ ਫਲੈਗਾਂ ਤੋਂ ਬਿਨਾਂ | ਹਾਂ | ਹਾਂ | ਡਿਫ਼ਾਲਟ ਮੋਡ ਵਿੱਚ Markdown, ਨੋਟਬੁੱਕਾਂ ਅਤੇ ਚਿੱਤਰ ਸ਼ਾਮਲ ਹਨ। |
| `evaluate` | ਹਾਂ | ਨਹੀਂ | LLM ਮੁਲਾਂਕਣ ਵਰਤਦਾ ਹੈ, ਜਦ ਤੱਕ `--fast` ਚੁਣਿਆ ਨਾ ਗਿਆ ਹੋਵੇ। |
| `migrate-links` | ਨਹੀਂ | ਨਹੀਂ | ਪ੍ਰਦਾਤਾ ਨੂੰ ਕਾਲ ਕੀਤੇ ਬਿਨਾਂ ਸਥਾਨਕ ਲਿੰਕ ਮਾਈਗ੍ਰੇਸ਼ਨ ਕਰਦਾ ਹੈ। |
| `co-op-review` | ਨਹੀਂ | ਨਹੀਂ | ਨਿਰਧਾਰਤ ਅਨੁਵਾਦ ਸੰਰਚਨਾ, ਤਾਜ਼ਗੀ, Markdown, ਨੋਟਬੁੱਕ ਅਤੇ ਸਥਾਨਕ ਲਿੰਕ ਜਾਂਚਾਂ ਚਲਾਉਂਦਾ ਹੈ। |
| `run_translation(markdown=True)` | ਹਾਂ | ਨਹੀਂ | ਪ੍ਰੋਗਰਾਮ ਰਾਹੀਂ Markdown ਅਨੁਵਾਦ। |
| `run_translation(images=True)` | ਹਾਂ | ਹਾਂ | ਪ੍ਰੋਗਰਾਮ ਰਾਹੀਂ ਚਿੱਤਰ ਅਨੁਵਾਦ। |
| `run_review(...)` | ਨਹੀਂ | ਨਹੀਂ | ਪ੍ਰੋਗਰਾਮ ਰਾਹੀਂ ਨਿਰਧਾਰਤ ਸਮੀਖਿਆ। |

## ਆਉਟਪੁੱਟ ਡਾਇਰੈਕਟਰੀਆਂ

ਡਿਫ਼ਾਲਟ ਟੈਕਸਟ ਅਨੁਵਾਦ ਆਉਟਪੁੱਟ:

```text
translations/<language-code>/<source-relative-path>
```

ਡਿਫ਼ਾਲਟ ਅਨੁਵਾਦਿਤ ਚਿੱਤਰ ਆਉਟਪੁੱਟ:

```text
translated_images/<language-code>/<source-relative-path>
```

Python API ਇਹਨਾਂ ਡਾਇਰੈਕਟਰੀਆਂ ਨੂੰ ਬਦਲ ਸਕਦੀ ਹੈ `translations_dir` ਅਤੇ `image_dir`.
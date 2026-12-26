# ಸಂರಚನೆ

Co-op Translator ಗೆ ಒಂದು ಭಾಷಾ ಮಾದರಿ ಪೂರೈಕೆದಾರ ಅಗತ್ಯವಿದೆ. ಚಿತ್ರ ಅನುವಾದಕ್ಕೂ ಒಂದು [ಚಿತ್ರ ಪೂರೈಕೆದಾರ ಅಗತ್ಯವಿದೆ](#azure-ai-vision).

ಸಂರಚನೆಯನ್ನು ಪರಿಸರ ಚರಗಳಿಂದ ಓದಲಾಗುತ್ತದೆ. ಸ್ಥಳೀಯ ಯೋಜನೆಗಳಿಗಾಗಿ, ಅವುಗಳನ್ನು ಯೋಜನೆಯ ಮೂಲದಲ್ಲಿರುವ `.env` ಕಡತದಲ್ಲಿ ಇರಿಸಿ.

Azure ಸಂಪನ್ಮೂಲವನ್ನು ಹೊಂದಿಸುವ ಕುರಿತು, ನೋಡಿ [Azure AI ಹೊಂದಿಕೆ](azure-ai-setup.md).

## ಸ್ಥಳೀಯ ರನ್‌ಟೈಮ್ ಹೊಂದಿಕೆ

ಸ್ಥಳೀಯವಾಗಿ CLI ಚಲಾಯಿಸುವ ಮೊದಲು ವರ್ಚುವಲ್ ಪರಿಸರವನ್ನು ಬಳಸಿ. Co-op Translator Python 3.11 ರಿಂದ 3.14 ರವರೆಗಿನ ಆವೃತ್ತಿಗಳನ್ನು ಬೆಂಬಲಿಸುತ್ತದೆ.

ಸಾಮಾನ್ಯ CLI ಬಳಕೆಗಾಗಿ, ವರ್ಚುವಲ್ ಪರಿಸರದೊಳಗೆ ಪ್ರಕಟಿತ ಪ್ಯಾಕೇಜ್ ಅನ್ನು ಸ್ಥಾಪಿಸಿ:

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

### ರೆಪೊಸಿಟರಿ ಅಭಿವೃದ್ಧಿ

ರೆಪೊಸಿಟರಿ ಅಭಿವೃದ್ಧಿಗಾಗಿ, ಬದಲಿಗೆ ಯೋಜನೆಯ ಮೂಲದಿಂದ ಅವಲಂಬನೆಗಳನ್ನು ಸ್ಥಾಪಿಸಿ:

```bash
poetry install
poetry run translate --help
```

CLI ಲಭ್ಯವಾದ ನಂತರ, ಇಲ್ಲಿ ಒಂದು ಭಾಷಾ ಮಾದರಿ ಪೂರೈಕೆದಾರವನ್ನು ಸಂರಚಿಸಿ `.env`.

## ಪೂರೈಕೆದಾರರ ಆಯ್ಕೆ

ಉಪಕರಣವು ಈ ಕ್ರಮದಲ್ಲಿ ಪೂರೈಕೆದಾರರನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಪತ್ತೆಹಚ್ಚುತ್ತದೆ:

1. Azure OpenAI
2. OpenAI
3. Anthropic

ಇಂತಹ ಪೂರ್ವವೀಕ್ಷಣೆಗಳನ್ನು ಹೊರತುಪಡಿಸಿ, ಅನುವಾದಕ್ಕೆ ಪೂರೈಕೆದಾರರ ರುಜುವಾತುಗಳು ಅಗತ್ಯವಿದೆ `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`ಮತ್ತು `run_review` ನಿರ್ಣಾಯಕ ನಿರ್ವಹಣಾ ಕಾರ್ಯಾಚರಣೆಗಳಾಗಿದ್ದು, ಪೂರೈಕೆದಾರರ ರುಜುವಾತುಗಳ ಅಗತ್ಯವಿಲ್ಲ.

## ಮಾದರಿ ಕ್ಲೈಂಟ್ ಬ್ಯಾಕೆಂಡ್

Co-op Translator 0.22.0 ರಿಂದ, Azure OpenAI, OpenAI ಮತ್ತು Anthropic ಪೂರ್ವನಿಯೋಜಿತವಾಗಿ Microsoft Agent Framework ಅನ್ನು ಬಳಸುತ್ತವೆ. ಸಾಮಾನ್ಯ ಬಳಕೆಗೆ ಯಾವುದೇ ಬ್ಯಾಕೆಂಡ್ ಸೆಟ್ಟಿಂಗ್ ಅಗತ್ಯವಿಲ್ಲ.

ಹೊಂದಾಣಿಕೆಗಾಗಿ Semantic Kernel ತಾತ್ಕಾಲಿಕವಾಗಿ ಲಭ್ಯವಿರುತ್ತದೆ. ಅದನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ಆಯ್ಕೆ ಮಾಡಲು, ಹೀಗೆ ಹೊಂದಿಸಿ:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Semantic Kernel ಬಳಸಿದಾಗ ಬಳಕೆಯಿಂದ ತೆಗೆದುಹಾಕುವಿಕೆಯ ಎಚ್ಚರಿಕೆ ಕಾಣಿಸುತ್ತದೆ. ಹೊಂದಾಣಿಕೆಯ ಫಲಿತಾಂಶಗಳು ಮತ್ತು ಬಳಕೆದಾರರ ಪ್ರತಿಕ್ರಿಯೆಗೆ ಒಳಪಟ್ಟು, 0.23.0 ರಲ್ಲಿ Semantic Kernel ಅನ್ನು ಐಚ್ಛಿಕ ಅವಲಂಬನೆಯಾಗಿ ಬದಲಾಯಿಸಲು ಮತ್ತು 0.24.0 ರಲ್ಲಿ ಏಕೀಕರಣವನ್ನು ತೆಗೆದುಹಾಕಲು ಯೋಜಿಸಲಾಗಿದೆ. Anthropic ಗೆ ಇದು ಅಗತ್ಯವಿದೆ `agent-framework`; ಸ್ಪಷ್ಟವಾಗಿ ಆಯ್ಕೆ ಮಾಡಿದರೆ `semantic-kernel` Anthropic ಜೊತೆಗೆ ಸಂರಚನಾ ದೋಷ ಉಂಟಾಗುತ್ತದೆ. ಅಮಾನ್ಯ ಮೌಲ್ಯಗಳಿದ್ದರೆ, ಮೌನವಾಗಿ ಬೇರೆ ಆಯ್ಕೆಗೆ ಹಿಂತಿರುಗುವ ಬದಲು ಪೂರೈಕೆದಾರ ಆಧಾರಿತ ಅನುವಾದಕ ಆರಂಭಿಸುವಾಗಲೇ ದೋಷ ಉಂಟಾಗುತ್ತದೆ. ಅನುಷ್ಠಾನದ ಪ್ರಗತಿಯನ್ನು ಗಮನಿಸಿ ಮತ್ತು ತಡೆಯುವ ಸಮಸ್ಯೆಗಳನ್ನು ಇಲ್ಲಿ ವರದಿ ಮಾಡಿ [GitHub ಸಮಸ್ಯೆ #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

ನಿಮ್ಮ ಮಾದರಿಯನ್ನು Azure AI Foundry ಅಥವಾ Azure OpenAI Service ನಲ್ಲಿ ನಿಯೋಜಿಸಿದ್ದರೆ Azure OpenAI ಬಳಸಿ.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

ಅನುವಾದ ಆರಂಭವಾಗುವ ಮೊದಲು ಸಂಪರ್ಕ ಪರಿಶೀಲನೆಯು ಎಂಡ್‌ಪಾಯಿಂಟ್, API ಕೀ, API ಆವೃತ್ತಿ ಮತ್ತು ನಿಯೋಜನೆಯ ಹೆಸರನ್ನು ಬಳಸುತ್ತದೆ.

## OpenAI

OpenAI API ಅನ್ನು ನೇರವಾಗಿ ಕರೆಯುವಾಗ OpenAI ಬಳಸಿ.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` API ಕರೆಗಳಿಗಾಗಿ ಅನುವಾದಕಕ್ಕೆ ಸ್ಪಷ್ಟವಾದ ಚಾಟ್ ಮಾದರಿ ಬೇಕಾಗಿರುವುದರಿಂದ ಇದು ಅಗತ್ಯವಿದೆ.

ಇದನ್ನು ಖಾಲಿ ಬಿಡಿ `OPENAI_ORG_ID` ಮತ್ತು `OPENAI_BASE_URL` ಪೂರ್ವನಿಯೋಜಿತ ಹೊಂದಿಕೆಗಾಗಿ ಖಾಲಿ ಬಿಡಿ. ನಿಮ್ಮ ಖಾತೆಗೆ ಅಗತ್ಯವಿದ್ದರೆ ಮಾತ್ರ ಸಂಸ್ಥೆಯ ID ಸೇರಿಸಿ; ಕಸ್ಟಮ್ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಬಳಸುವಾಗ ಮಾತ್ರ ಮೂಲ URL ಸೇರಿಸಿ. ಐಚ್ಛಿಕ ಸೆಟ್ಟಿಂಗ್‌ಗಳಿಗೆ ಸ್ಥಳಪೂರಕ ಮೌಲ್ಯಗಳನ್ನು ನಕಲಿಸಬೇಡಿ.

## Anthropic Claude

Claude API ಅನ್ನು ನೇರವಾಗಿ ಕರೆಯುವಾಗ Anthropic ಬಳಸಿ. ರಚಿಸಿ [Anthropic API ಕೀ](https://platform.claude.com/docs/en/get-started) ಮತ್ತು ಬೆಂಬಲಿತವಾದುದನ್ನು ಆಯ್ಕೆಮಾಡಿ [Claude ಮಾದರಿ ID](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` ಮತ್ತು `ANTHROPIC_MODEL` ಅಗತ್ಯವಿದೆ. ಇದನ್ನು ಹೊಂದಿಸುವ ಅಗತ್ಯವಿಲ್ಲ `CO_OP_TRANSLATOR_MODEL_CLIENT`; Agent Framework ಪೂರ್ವನಿಯೋಜಿತ ಬ್ಯಾಕೆಂಡ್ ಆಗಿದೆ.

ಇದನ್ನು ಖಾಲಿ ಬಿಡಿ `ANTHROPIC_BASE_URL` Anthropic API ಗಾಗಿ ಖಾಲಿ ಬಿಡಿ. ಕಸ್ಟಮ್ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಬಳಸುವಾಗ ಮಾತ್ರ ಇದನ್ನು ಹೊಂದಿಸಿ.

`ANTHROPIC_MAX_TOKENS` ಪೂರ್ವನಿಯೋಜಿತವಾಗಿ `8192`ಆಗಿರುತ್ತದೆ. ಇದರಿಂದ Meitei Mayek ನಂತಹ ಟೋಕನ್‌ಗಳು ದಟ್ಟವಾಗಿರುವ ಲಿಪಿಗಳಿಗಾಗಿ ಅವಕಾಶ ಉಳಿಯುತ್ತದೆ. ನಿಮ್ಮ ಮಾದರಿ ಅಥವಾ Anthropic-ಹೊಂದಾಣಿಕೆಯ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಇದಕ್ಕಿಂತ ಕಡಿಮೆ ಔಟ್‌ಪುಟ್ ಮಿತಿಯನ್ನು ಹೊಂದಿದ್ದರೆ ಇದನ್ನು ಕಡಿಮೆ ಮಾಡಿ.

## Azure AI Vision

ಚಿತ್ರ ಅನುವಾದವು ಪೂರ್ವನಿಯೋಜಿತವಾಗಿ ಬಳಸುವುದು [Azure OpenAI ನಲ್ಲಿನ GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai). ಇದು Terra ಚಾಟ್ ನಿಯೋಜನೆಯನ್ನು ಬಳಸುತ್ತದೆ; ಬೇರೆ ಪಠ್ಯ ಮಾದರಿಗಾಗಿ, ಹೆಸರಿಸಲಾದ ನಿಯೋಜನೆಯನ್ನು ಬಳಸುತ್ತದೆ `gpt-6.1-terra`. ಹೊಂದಿಸಿ `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` ಕಸ್ಟಮ್ ನಿಯೋಜನೆಗಾಗಿ. ಪ್ರತ್ಯೇಕ OCR ಕೀಗಳು ಪೂರ್ವನಿಯೋಜಿತವನ್ನು ಬದಲಾಯಿಸುವುದಿಲ್ಲ.

ಪ್ರತ್ಯೇಕ OCR ಗಾಗಿ, ನಿಮ್ಮ ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ಪಠ್ಯ ಪೂರೈಕೆದಾರದ ಜೊತೆಗೆ Document Intelligence Read ಅನ್ನು ಸಂರಚಿಸಿ (Azure OpenAI, OpenAI ಅಥವಾ Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

ಹಳೆಯ ಪೂರೈಕೆದಾರಕ್ಕೆ ಇದು ಅಗತ್ಯವಿದೆ `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. Microsoft Image Analysis 4.0 ಅನ್ನು ಈ ದಿನಾಂಕದಂದು ಸ್ಥಗಿತಗೊಳಿಸುತ್ತದೆ **ಸೆಪ್ಟೆಂಬರ್ 25, 2028**. [ಸ್ಥಳಾಂತರದ ಹಂತಗಳನ್ನು ಪರಿಶೀಲಿಸಿ](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

ಚಿತ್ರ ಅನುವಾದವನ್ನು ಆಯ್ಕೆಮಾಡಿದರೆ `-img`, `images=True`, ಅಥವಾ ಯಾವುದೇ ವಿಷಯ-ಪ್ರಕಾರ ಫಿಲ್ಟರ್ ಇಲ್ಲದಿದ್ದರೆ, ಅನುವಾದ ಆರಂಭವಾಗುವ ಮೊದಲು ಉಪಕರಣವು Vision ಸಂರಚನೆಯನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ.

## ಬಹು ರುಜುವಾತುಗಳ ಸಮೂಹಗಳು

ಸಂರಚನಾ ಪದರವು ಚರಗಳಿಗೆ ಒಂದೇ ಸೂಚ್ಯಂಕದ ಪ್ರತ್ಯಯ ಸೇರಿಸುವ ಮೂಲಕ ಬಹು ರುಜುವಾತುಗಳ ಸಮೂಹಗಳನ್ನು ಬೆಂಬಲಿಸುತ್ತದೆ:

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

ಪ್ರತಿ ಸಮೂಹವೂ ಪೂರ್ಣವಾಗಿರಬೇಕು. ಅನುವಾದ ಮುಂದುವರಿಯುವ ಮೊದಲು ಆರೋಗ್ಯ ಪರಿಶೀಲನೆಯು ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಸಮೂಹವನ್ನು ಆಯ್ಕೆಮಾಡುತ್ತದೆ.

OpenAI ಮತ್ತು Anthropic ಒಂದೇ ಪ್ರತ್ಯಯ ಸಂಪ್ರದಾಯವನ್ನು ಬೆಂಬಲಿಸುತ್ತವೆ. ಐಚ್ಛಿಕ ಮೌಲ್ಯಗಳೂ ಸೇರಿದಂತೆ, ರುಜುವಾತುಗಳ ಸಮೂಹದಲ್ಲಿನ ಪ್ರತಿಯೊಂದು ಚರವನ್ನೂ ಒಂದೇ ಪ್ರತ್ಯಯದಲ್ಲಿ ಇರಿಸಿ; ಉದಾಹರಣೆಗೆ `OPENAI_BASE_URL_1` ಅಥವಾ `ANTHROPIC_BASE_URL_1`.

## ಆಜ್ಞೆಗಳ ಅವಶ್ಯಕತೆಗಳು

| ಆಜ್ಞೆ ಅಥವಾ API | LLM ಅಗತ್ಯವಿದೆ | Vision ಅಗತ್ಯವಿದೆ | ಟಿಪ್ಪಣಿಗಳು |
| --- | --- | --- | --- |
| `translate -md` | ಹೌದು | ಇಲ್ಲ | Markdown ಅನ್ನು ಮಾತ್ರ ಅನುವಾದಿಸುತ್ತದೆ. |
| `translate -nb` | ಹೌದು | ಇಲ್ಲ | ನೋಟ್‌ಬುಕ್‌ಗಳನ್ನು ಮಾತ್ರ ಅನುವಾದಿಸುತ್ತದೆ. |
| `translate -img` | ಹೌದು | ಹೌದು | ಚಿತ್ರಗಳನ್ನು ಮಾತ್ರ ಅನುವಾದಿಸುತ್ತದೆ. |
| `translate` ಯಾವುದೇ ಪ್ರಕಾರದ ಫ್ಲ್ಯಾಗ್‌ಗಳಿಲ್ಲದೆ | ಹೌದು | ಹೌದು | ಪೂರ್ವನಿಯೋಜಿತ ಕ್ರಮದಲ್ಲಿ Markdown, ನೋಟ್‌ಬುಕ್‌ಗಳು ಮತ್ತು ಚಿತ್ರಗಳು ಸೇರಿವೆ. |
| `evaluate` | ಹೌದು | ಇಲ್ಲ | ಇದನ್ನು ಆಯ್ಕೆಮಾಡದಿದ್ದರೆ LLM ಮೌಲ್ಯಮಾಪನವನ್ನು ಬಳಸುತ್ತದೆ `--fast` ಆಯ್ಕೆಮಾಡಲಾಗಿದೆ. |
| `migrate-links` | ಇಲ್ಲ | ಇಲ್ಲ | ಪೂರೈಕೆದಾರರನ್ನು ಕರೆಯದೆ ಸ್ಥಳೀಯ ಲಿಂಕ್ ಸ್ಥಳಾಂತರವನ್ನು ಮಾಡುತ್ತದೆ. |
| `co-op-review` | ಇಲ್ಲ | ಇಲ್ಲ | ನಿರ್ಣಾಯಕ ಅನುವಾದ ರಚನೆ, ತಾಜಾತನ, Markdown, ನೋಟ್‌ಬುಕ್ ಮತ್ತು ಸ್ಥಳೀಯ ಲಿಂಕ್ ಪರಿಶೀಲನೆಗಳನ್ನು ನಡೆಸುತ್ತದೆ. |
| `run_translation(markdown=True)` | ಹೌದು | ಇಲ್ಲ | ಪ್ರೋಗ್ರಾಮ್ಯಾಟಿಕ್ Markdown ಅನುವಾದ. |
| `run_translation(images=True)` | ಹೌದು | ಹೌದು | ಪ್ರೋಗ್ರಾಮ್ಯಾಟಿಕ್ ಚಿತ್ರ ಅನುವಾದ. |
| `run_review(...)` | ಇಲ್ಲ | ಇಲ್ಲ | ಪ್ರೋಗ್ರಾಮ್ಯಾಟಿಕ್ ನಿರ್ಣಾಯಕ ಪರಿಶೀಲನೆ. |

## ಔಟ್‌ಪುಟ್ ಡೈರೆಕ್ಟರಿಗಳು

ಪೂರ್ವನಿಯೋಜಿತ ಪಠ್ಯ ಅನುವಾದ ಔಟ್‌ಪುಟ್:

```text
translations/<language-code>/<source-relative-path>
```

ಪೂರ್ವನಿಯೋಜಿತ ಅನುವಾದಿತ ಚಿತ್ರ ಔಟ್‌ಪುಟ್:

```text
translated_images/<language-code>/<source-relative-path>
```

Python API ಈ ಡೈರೆಕ್ಟರಿಗಳನ್ನು ಬದಲಾಯಿಸಬಹುದು; ಬಳಸಿ `translations_dir` ಮತ್ತು `image_dir`.
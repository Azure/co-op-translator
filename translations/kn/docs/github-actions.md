# GitHub Actions

ಬದಲಾದ ದಸ್ತಾವೇಜನ್ನು ರೆಪೊಸಿಟರಿ ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಅನುವಾದಿಸಿ, ರಚಿಸಿದ ಫಲಿತಾಂಶಗಳೊಂದಿಗೆ ಪುಲ್ ರಿಕ್ವೆಸ್ಟ್ ತೆರೆಯಬೇಕೆಂದಿದ್ದರೆ GitHub Actions ಬಳಸಿ.

ಪ್ರಮಾಣಿತ `GITHUB_TOKEN` ಸೆಟಪ್‌ನಿಂದ ಆರಂಭಿಸಿ; ನೀತಿಯು ಅನುಮತಿಸುವ ಸಂಸ್ಥೆಯ ರೆಪೊಸಿಟರಿಗಳಿಗೂ ಇದು ಅನ್ವಯಿಸುತ್ತದೆ. ನೋಡಿ [GitHub App Setup](#github-app-setup) ನಿಮ್ಮ ಸಂಸ್ಥೆಗೆ App ಗುರುತು ಅಗತ್ಯವಿದ್ದರೆ ಅಥವಾ ಸ್ವಯಂಚಾಲಿತ ಡೌನ್‌ಸ್ಟ್ರೀಮ್ ವರ್ಕ್‌ಫ್ಲೋ ರನ್‌ಗಳು ಬೇಕಿದ್ದರೆ.

**ಮಾನವ ಸಂಪಾದನೆಗಳು:** ಈ ವರ್ಕ್‌ಫ್ಲೋಗಳು ಬದಲಾದ ಮೂಲ ಫೈಲ್‌ಗಳನ್ನು ಸಂಪೂರ್ಣವಾಗಿ ಮರುಅನುವಾದಿಸುತ್ತವೆ ಮತ್ತು ಅವುಗಳ ಅನುವಾದಗಳಲ್ಲಿ ಸಂಪಾದಿಸಿದ ಪದಗಳನ್ನು ಬದಲಾಯಿಸಬಹುದು. ವಿಲೀನಗೊಳಿಸುವ ಮೊದಲು ಪ್ರತಿ PR ಅನ್ನು ಪರಿಶೀಲಿಸಿ. ಸ್ವೀಕರಿಸಿದ ಸಂಪಾದನೆಗಳನ್ನು Markdown ಬ್ಲಾಕ್ ಮಟ್ಟದಲ್ಲಿ ಉಳಿಸಲು ಇದರೊಂದಿಗೆ ಕಸ್ಟಮ್ ಏಕೀಕರಣದ ಅಗತ್ಯವಿದೆ [Python API translation state provider](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## ನಿಮ್ಮ ಮೊದಲ README ಅನುವಾದ PR

ಒಂದು ಮೂಲ `README.md` ಮತ್ತು ಒಂದು ಗುರಿ ಭಾಷೆಯಿಂದ ಆರಂಭಿಸಿ. ಈ ವರ್ಕ್‌ಫ್ಲೋ Markdown ಅನ್ನು ಮಾತ್ರ ಅನುವಾದಿಸುತ್ತದೆ, ಆದ್ದರಿಂದ Azure AI Vision ಅಗತ್ಯವಿಲ್ಲ.

1. ನಕಲಿಸಿ [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([GitHub ನಲ್ಲಿ ಟೆಂಪ್ಲೇಟ್ ವೀಕ್ಷಿಸಿ](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) ಇದಕ್ಕೆ `.github/workflows/translate-readme.yml` ನೀವು ಅನುವಾದಿಸಲು ಬಯಸುವ ರೆಪೊಸಿಟರಿಯಲ್ಲಿ, ನಂತರ ಅದನ್ನು ಆ ರೆಪೊಸಿಟರಿಯ ಡೀಫಾಲ್ಟ್ ಶಾಖೆಗೆ ಕಮಿಟ್ ಮಾಡಿ. ಟೆಂಪ್ಲೇಟ್‌ನಲ್ಲಿರುವ ಮೂಲ Action `Azure/co-op-translator@main`ನಿಂದ CLI ಅನ್ನು ಸ್ಥಾಪಿಸುತ್ತದೆ; ಇದೂ ಅದೇ ಮೂಲ ref ನಿಂದ. ಪುನರುತ್ಪಾದಿಸಬಹುದಾದ ರನ್‌ಗಳಿಗಾಗಿ ಪರಿಶೀಲಿಸಿದ ಕಮಿಟ್‌ಗೆ ಪಿನ್ ಮಾಡಿ.
2. ತೆರೆಯಿರಿ **Actions > README ಅನುವಾದಿಸಿ > ವರ್ಕ್‌ಫ್ಲೋ ರನ್ ಮಾಡಿ**, ಭಾಷೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ, ಮತ್ತು **ಪೂರ್ವವೀಕ್ಷಣೆ ಮಾತ್ರ** ಆಯ್ಕೆಯನ್ನು ಗುರುತಿಸಿದಂತೆಯೇ ಇರಿಸಿ. ಪೂರ್ವವೀಕ್ಷಣೆ ಹಂತದಲ್ಲಿನ ಟೋಕನ್ ಅಂದಾಜನ್ನು ಪರಿಶೀಲಿಸಿ. ಪೂರ್ವವೀಕ್ಷಣೆಯು ಮಾದರಿ ಪೂರೈಕೆದಾರರನ್ನು ಸಂಪರ್ಕಿಸುವುದಿಲ್ಲ, ಅನುವಾದಗಳನ್ನು ಬರೆಯುವುದಿಲ್ಲ ಅಥವಾ PR ರಚಿಸುವುದಿಲ್ಲ.
3. ಒಂದಕ್ಕೆ ಸಂಬಂಧಿಸಿದ ಸೀಕ್ರೆಟ್‌ಗಳನ್ನು ಸೇರಿಸಿ [ಪಠ್ಯ ಪೂರೈಕೆದಾರ](#prerequisites)ಮತ್ತು ಇದನ್ನು ಸಕ್ರಿಯಗೊಳಿಸಿ **ಪುಲ್ ರಿಕ್ವೆಸ್ಟ್‌ಗಳನ್ನು ರಚಿಸಲು ಮತ್ತು ಅನುಮೋದಿಸಲು GitHub Actions ಗೆ ಅನುಮತಿಸಿ** ಇದರ ಅಡಿಯಲ್ಲಿ **ಸೆಟ್ಟಿಂಗ್‌ಗಳು > Actions > ಸಾಮಾನ್ಯ**. ಟೆಂಪ್ಲೇಟ್ ತನ್ನ ಜಾಬ್‌ಗಾಗಿ `contents: write` ಮತ್ತು `pull-requests: write` ಅನುಮತಿಗಳನ್ನು ಕೋರುತ್ತದೆ; ಪ್ರತಿಯೊಂದು ವರ್ಕ್‌ಫ್ಲೋಗೂ ಡೀಫಾಲ್ಟ್ ಅನುಮತಿಗಳನ್ನು ಬದಲಾಯಿಸುವ ಅಗತ್ಯವಿಲ್ಲ. ಸಂಸ್ಥೆಯ ನೀತಿಯು ಈ ಅನುಮತಿಗಳನ್ನು ಅಥವಾ ಈ ಸೆಟ್ಟಿಂಗ್ ಅನ್ನು ನಿರ್ಬಂಧಿಸಿದರೆ, ಅನುಮೋದಿತ ಒಂದರ ಕುರಿತು ನಿರ್ವಾಹಕರನ್ನು ಕೇಳಿ [GitHub App](#github-app-setup).
4. ವರ್ಕ್‌ಫ್ಲೋವನ್ನು ಮತ್ತೆ ರನ್ ಮಾಡಿ; ಈ ಬಾರಿ **ಪೂರ್ವವೀಕ್ಷಣೆ ಮಾತ್ರ** ಆಯ್ಕೆಯನ್ನು ಗುರುತಿಸದೆ ಬಿಡಿ. ಇದು ಪೂರ್ವವೀಕ್ಷಣೆ ಮಾಡುತ್ತದೆ, ಅನುವಾದಿಸುತ್ತದೆ, `co-op-review --readme-only`ಅನ್ನು ರನ್ ಮಾಡುತ್ತದೆ ಮತ್ತು ಅನುವಾದ ಹಾಗೂ ಪರಿಶೀಲನೆ ಯಶಸ್ವಿಯಾದ ನಂತರ ಮಾತ್ರ ಅನುವಾದ PR ಅನ್ನು ರಚಿಸುತ್ತದೆ ಅಥವಾ ನವೀಕರಿಸುತ್ತದೆ. ವರ್ಕ್‌ಫ್ಲೋ ಸಾರಾಂಶದಲ್ಲಿ PR ಲಿಂಕ್ ಇರುತ್ತದೆ.
5. PR ನಲ್ಲಿನ ಪದಪ್ರಯೋಗ ಮತ್ತು ಫೈಲ್ ಬದಲಾವಣೆಗಳನ್ನು ಪರಿಶೀಲಿಸಿ, ಸಿದ್ಧವಾದಾಗ ವಿಲೀನಗೊಳಿಸಿ. ವರ್ಕ್‌ಫ್ಲೋ ಸ್ವಯಂಚಾಲಿತವಾಗಿ ವಿಲೀನಗೊಳಿಸುವುದಿಲ್ಲ.

PR ನಲ್ಲಿ ಇವು ಮಾತ್ರ ಇರುತ್ತವೆ `translations/<language>/README.md` ಮತ್ತು ಅದರ ಭಾಷಾ ಮೆಟಾಡೇಟಾ ಫೈಲ್. ಮೂಲ README ಬದಲಾಗದೆ ಉಳಿಯುತ್ತದೆ, ಮತ್ತು ಇತರ ದಾಖಲೆಗಳ ಲಿಂಕ್‌ಗಳು ಮೂಲ ದಾಖಲೆಗಳನ್ನೇ ಸೂಚಿಸುತ್ತವೆ. PR ವಿವರಣೆಯಲ್ಲಿ ಬದಲಾದ ಫೈಲ್‌ಗಳು ಮತ್ತು ರಚನಾತ್ಮಕ ಪರಿಶೀಲನೆಯ ಫಲಿತಾಂಶಗಳ ಪಟ್ಟಿ ಇರುತ್ತದೆ. ಅನುವಾದ ಅಥವಾ ಪರಿಶೀಲನೆ ವಿಫಲವಾದರೆ, ವರ್ಕ್‌ಫ್ಲೋ ಸಾರಾಂಶ ಮತ್ತು ವಿಫಲವಾದ ಹಂತದ ಲಾಗ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ; PR ರಚನೆಯಾಗುವುದಿಲ್ಲ. ಯಾವುದೇ ಬದಲಾವಣೆಗಳಿಲ್ಲದಿದ್ದರೆ, ಹೊಸ PR ಅಗತ್ಯವಿಲ್ಲ.

**ಸಂಸ್ಥೆ ಮತ್ತು CI ಕುರಿತು ಟಿಪ್ಪಣಿ:** GitHub App ಐಚ್ಛಿಕ; ಸಂಸ್ಥೆಯ ಮಾಲೀಕತ್ವಕ್ಕೆ ಇದು ಕಡ್ಡಾಯವಲ್ಲ. ಇದರೊಂದಿಗೆ `GITHUB_TOKEN`PR ತೆರೆಯುವ, ನವೀಕರಿಸುವ ಅಥವಾ ಮತ್ತೆ ತೆರೆಯುವ ಪುಲ್-ರಿಕ್ವೆಸ್ಟ್ ವರ್ಕ್‌ಫ್ಲೋಗಳಿಗೆ **ವರ್ಕ್‌ಫ್ಲೋಗಳು ರನ್ ಆಗಲು ಅನುಮೋದಿಸಿ**. ಪುಶ್ ವರ್ಕ್‌ಫ್ಲೋಗಳು ಈ ಟೋಕನ್‌ನಿಂದ ಪ್ರಚೋದಿತವಾಗುವುದಿಲ್ಲ. ಮಾನವ ಹಸ್ತಕ್ಷೇಪವಿಲ್ಲದ ಡೌನ್‌ಸ್ಟ್ರೀಮ್ CI ಗಾಗಿ ನೋಡಿ [GitHub App Setup](#github-app-setup) ಮತ್ತು GitHub ನ [ವರ್ಕ್‌ಫ್ಲೋ ಪ್ರಚೋದನೆ ನಿಯಮಗಳು](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## ಪೂರ್ವಾಪೇಕ್ಷೆಗಳು

ವರ್ಕ್‌ಫ್ಲೋ ರಚಿಸುವ ಮೊದಲು, ನಿಮ್ಮ ಅನುವಾದ ರನ್‌ಗೆ ಅಗತ್ಯವಿರುವ AI ಸೇವೆಯ ಸೀಕ್ರೆಟ್‌ಗಳನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡಿ.

ಪಠ್ಯ ಅನುವಾದಕ್ಕೆ ಒಂದು ಭಾಷಾ ಮಾದರಿ ಪೂರೈಕೆದಾರ ಅಗತ್ಯವಿದೆ:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, ಜೊತೆಗೆ ಐಚ್ಛಿಕ `OPENAI_ORG_ID` ಮತ್ತು `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, ಜೊತೆಗೆ ಐಚ್ಛಿಕ `ANTHROPIC_BASE_URL`

ಚಿತ್ರ ಅನುವಾದವು ಡೀಫಾಲ್ಟ್ ಆಗಿ GPT-6.1 Terra ಅನ್ನು ಬಳಸುತ್ತದೆ. [ವರ್ಕ್‌ಫ್ಲೋಗಳನ್ನು ಅಪ್‌ಗ್ರೇಡ್ ಮಾಡುವ ಮೊದಲು ವಲಸೆ ಹಂತಗಳನ್ನು ಪರಿಶೀಲಿಸಿ](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) ಇವುಗಳನ್ನು ಕೈಬಿಡುವ `CO_OP_TRANSLATOR_VISION_PROVIDER`ಅನ್ನು ಅನುವಾದ ಹಂತದ `env` ನಲ್ಲಿ ಹೊಂದಿಸಿ; ಇದರಿಂದ ಅದನ್ನು ಬದಲಾಯಿಸಬಹುದು.

- `azure_document_intelligence` ಬಳಸುತ್ತದೆ `AZURE_AI_SERVICE_API_KEY` ಮತ್ತು `AZURE_AI_SERVICE_ENDPOINT` ನಿಮ್ಮ ಪಠ್ಯ ಪೂರೈಕೆದಾರದ ಜೊತೆಗೆ ಸೀಕ್ರೆಟ್‌ಗಳು.
- `azure_openai` (ಡೀಫಾಲ್ಟ್) ಮೇಲಿನ Azure OpenAI ಸೀಕ್ರೆಟ್‌ಗಳನ್ನು ಬಳಸುತ್ತದೆ. ಚಾಟ್ ಮಾದರಿಯಿಂದ ಪ್ರತ್ಯೇಕವಾದ ಕಸ್ಟಮ್ Terra ನಿಯೋಜನೆಗಾಗಿ ಹೊಂದಿಸಿ `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` .
- `azure_computer_vision` ಬಳಕೆಯಿಂದ ತೆಗೆದುಹಾಕಲಾಗಿದೆ. Image Analysis 4.0 ಸೆಪ್ಟೆಂಬರ್ 25, 2028 ರಂದು ನಿವೃತ್ತಿಯಾಗುತ್ತದೆ.

ನೋಡಿ [ಕಾನ್ಫಿಗರೇಶನ್](configuration.md) ಮತ್ತು [Azure AI Setup](azure-ai-setup.md) ಸ್ಥಳೀಯ ಕಾನ್ಫಿಗರೇಶನ್ ವಿವರಗಳಿಗಾಗಿ.

## ಪ್ರಮಾಣಿತ ಸೆಟಪ್

README ವರ್ಕ್‌ಫ್ಲೋವನ್ನು ಪ್ರಯತ್ನಿಸಿದ ನಂತರ, ರೆಪೊಸಿಟರಿಯ Markdown ಫೈಲ್‌ಗಳನ್ನು ಹಲವು ಭಾಷೆಗಳಿಗೆ ಅನುವಾದಿಸಲು ಈ ಸೆಟಪ್ ಬಳಸಿ. ಇದು PR ತೆರೆಯುವ ಮೊದಲು Markdown ಪರಿಶೀಲನೆ ನಡೆಸುತ್ತದೆ ಮತ್ತು Azure AI Vision ಅಗತ್ಯವಿಲ್ಲ.

### ಹಂತ 1: ರೆಪೊಸಿಟರಿ ಸೀಕ್ರೆಟ್‌ಗಳನ್ನು ಸೇರಿಸಿ

ನಿಮ್ಮ ಗುರಿ ರೆಪೊಸಿಟರಿಯಲ್ಲಿ, ತೆರೆಯಿರಿ **ಸೆಟ್ಟಿಂಗ್‌ಗಳು** > **ಸೀಕ್ರೆಟ್‌ಗಳು ಮತ್ತು ವೇರಿಯೇಬಲ್‌ಗಳು** > **Actions**, ನಂತರ ನಿಮ್ಮ ವರ್ಕ್‌ಫ್ಲೋ ಬಳಸುವ ಪೂರೈಕೆದಾರರ ಸೀಕ್ರೆಟ್‌ಗಳನ್ನು ಸೇರಿಸಿ.

![Actions ಸೀಕ್ರೆಟ್‌ಗಳನ್ನು ಆಯ್ಕೆಮಾಡಿ](../../../docs/assets/github-actions/select-setting-action.png)

### ಹಂತ 2: ವರ್ಕ್‌ಫ್ಲೋ ಅನುಮತಿಗಳನ್ನು ಸಕ್ರಿಯಗೊಳಿಸಿ

ತೆರೆಯಿರಿ **ಸೆಟ್ಟಿಂಗ್‌ಗಳು** > **Actions** > **ಸಾಮಾನ್ಯ**.

ಇದರ ಅಡಿಯಲ್ಲಿ **ವರ್ಕ್‌ಫ್ಲೋ ಅನುಮತಿಗಳು**:

1. ಸಕ್ರಿಯಗೊಳಿಸಿ **ಪುಲ್ ರಿಕ್ವೆಸ್ಟ್‌ಗಳನ್ನು ರಚಿಸಲು ಮತ್ತು ಅನುಮೋದಿಸಲು GitHub Actions ಗೆ ಅನುಮತಿಸಿ**.
2. ಸೆಟ್ಟಿಂಗ್ ಉಳಿಸಿ.

ಕೆಳಗಿನ ಜಾಬ್ ಸ್ಪಷ್ಟವಾಗಿ `contents: write` ಮತ್ತು `pull-requests: write` ಅನುಮತಿಗಳನ್ನು ಕೋರುತ್ತದೆ. ರೆಪೊಸಿಟರಿಯ ಡೀಫಾಲ್ಟ್ ವರ್ಕ್‌ಫ್ಲೋ ಅನುಮತಿಗಳನ್ನು ಹಾಗೆಯೇ ಇರಿಸಿ. ಸಂಸ್ಥೆಯ ನೀತಿಯು PR ರಚನೆಯನ್ನು ನಿರ್ಬಂಧಿಸಿದರೆ, ಅನುಮೋದಿತ ಒಂದರ ಕುರಿತು ನಿರ್ವಾಹಕರನ್ನು ಕೇಳಿ [GitHub App](#github-app-setup).

### ಹಂತ 3: ವರ್ಕ್‌ಫ್ಲೋ ಸೇರಿಸಿ

ರಚಿಸಿ `.github/workflows/co-op-translator.yml`:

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

ಬದಲಾಯಿಸಿ `TARGET_LANGUAGES` ನಿಮ್ಮ ಯೋಜನೆಗೆ ಅಗತ್ಯವಿರುವ ಭಾಷೆಗಳಿಗೆ. ಪರಿಶೀಲನೆಯು ಅನುವಾದ ಹಂತದಂತೆಯೇ Python API ಬಳಸಿ Markdown ಅನ್ನು ಮಾತ್ರ ಪರಿಶೀಲಿಸುತ್ತದೆ. ಅನುವಾದ ಅಥವಾ ಪರಿಶೀಲನೆಯ ದೋಷವು PR ರಚನೆಯ ಮೊದಲು ಜಾಬ್ ಅನ್ನು ನಿಲ್ಲಿಸುತ್ತದೆ. ವರ್ಕ್‌ಫ್ಲೋ PR ಅನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ವಿಲೀನಗೊಳಿಸುವುದಿಲ್ಲ. ದೊಡ್ಡ ರೆಪೊಸಿಟರಿಗಳಿಗಾಗಿ, ಒಂದು ಫಿಲ್ಟರ್ ಸೇರಿಸಿ `paths:` ಇದರ ಅಡಿಯಲ್ಲಿ `on.push` ದಸ್ತಾವೇಜಿನಲ್ಲಿ ಬದಲಾವಣೆಗಳಾದಾಗ ಮಾತ್ರ ವರ್ಕ್‌ಫ್ಲೋ ರನ್ ಆಗುವಂತೆ ಮಾಡಲು.

### ಐಚ್ಛಿಕ: ನೋಟ್‌ಬುಕ್‌ಗಳು ಮತ್ತು ಚಿತ್ರಗಳು

ನೋಟ್‌ಬುಕ್‌ಗಳಿಗಾಗಿ, ಸೇರಿಸಿ `-nb` ಅನುವಾದ ಕಮಾಂಡ್‌ಗೆ ಮತ್ತು ಹೊಂದಿಸಿ `notebook=True` ಪರಿಶೀಲನಾ ಹಂತದಲ್ಲಿ. ಚಿತ್ರದ ಪಠ್ಯಕ್ಕಾಗಿ, ಹಾದುಹಾಕಿ [ಪೂರೈಕೆದಾರ ಆಯ್ಕೆ ಮತ್ತು ಅಗತ್ಯವಿರುವ ಸೀಕ್ರೆಟ್‌ಗಳನ್ನು](#prerequisites) ಅನುವಾದ ಹಂತದ `env`ನಲ್ಲಿ, ಸೇರಿಸಿ `-img` ಕಮಾಂಡ್‌ಗೆ, ಮತ್ತು ಸೇರಿಸಿ `translated_images/` PR ಹಂತದ `add-paths`ಗೆ. ಅನುವಾದಿಸಿದ ಚಿತ್ರಗಳನ್ನು ಕಣ್ಣಾರೆ ಪರಿಶೀಲಿಸಿ; ನಿರ್ಧಾರಾತ್ಮಕ ಪರಿಶೀಲನೆಯು ಚಿತ್ರದ ಪಠ್ಯ ಅಥವಾ ಭಾಷಾ ನಿಖರತೆಯನ್ನು ಪ್ರಮಾಣೀಕರಿಸುವುದಿಲ್ಲ.

## GitHub App ಸೆಟಪ್

ನಿಮ್ಮ ಸಂಸ್ಥೆಗೆ App ಗುರುತು ಅಗತ್ಯವಿದ್ದರೆ ಅಥವಾ ರಚಿಸಿದ PR ಡೌನ್‌ಸ್ಟ್ರೀಮ್ CI ಅನ್ನು ಪ್ರಚೋದಿಸಬೇಕಾದರೆ, ಅನುಮೋದಿತ GitHub App ಬಳಸಿ; ಇದರಿಂದ `GITHUB_TOKEN` ಅನುಮೋದನೆ ಹಂತದ ಅಗತ್ಯವಿರುವುದಿಲ್ಲ. App ಸಂಸ್ಥೆಯ ನೀತಿಯನ್ನು ಮೀರುವುದಿಲ್ಲ; ಅದರ ಸ್ಥಾಪನೆ ಮತ್ತು ಅನುಮತಿಗಳನ್ನು ನಿರ್ವಾಹಕರೇ ನಿಯಂತ್ರಿಸುತ್ತಾರೆ.

### ಹಂತ 1: GitHub App ರಚಿಸಿ ಅಥವಾ ಸ್ಥಾಪಿಸಿ

ಲಭ್ಯವಿದ್ದರೆ ಸಂಸ್ಥೆ ಒದಗಿಸಿದ ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ App ಬಳಸಿ, ಇಲ್ಲದಿದ್ದರೆ ಓದುವ ಮತ್ತು/ಬರೆಯುವ ಪ್ರವೇಶವನ್ನು ಹೊಂದಿರುವ App ರಚಿಸಿ **ವಿಷಯಗಳು** ಮತ್ತು **ಪುಲ್ ರಿಕ್ವೆಸ್ಟ್‌ಗಳು**. ಅಗತ್ಯವಿರುವ ಸಂಸ್ಥೆಯ ಅನುಮೋದನೆಯೊಂದಿಗೆ ಅದನ್ನು ಗುರಿ ರೆಪೊಸಿಟರಿಯಲ್ಲಿ ಸ್ಥಾಪಿಸಿ.

ದಾಖಲಿಸಿಕೊಳ್ಳಿ:

- App ID
- ಖಾಸಗಿ ಕೀ ವಿಷಯಗಳು

ಅವುಗಳನ್ನು ರೆಪೊಸಿಟರಿ ಸೀಕ್ರೆಟ್‌ಗಳಾಗಿ ಸಂಗ್ರಹಿಸಿ:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### ಹಂತ 2: App ಟೋಕನ್ ರಚಿಸಿ

ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ಪುಲ್ ರಿಕ್ವೆಸ್ಟ್ ಹಂತಕ್ಕೆ ತಕ್ಷಣ ಮೊದಲು ಈ ಹಂತವನ್ನು ಸೇರಿಸಿ. README ಟೆಂಪ್ಲೇಟ್‌ಗಾಗಿ, ಪೂರ್ವವೀಕ್ಷಣೆಗಳು ಮತ್ತು ವಿಫಲವಾದ ಅನುವಾದಗಳು App ಟೋಕನ್ ಕೋರದಂತೆ ಅದೇ ಯಶಸ್ಸಿನ ಷರತ್ತನ್ನು ಬಳಸಿ:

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

ನಂತರ ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ಪುಲ್ ರಿಕ್ವೆಸ್ಟ್ ಹಂತದ `token` ಇನ್‌ಪುಟ್ ಅನ್ನು ಮಾತ್ರ ಇದಕ್ಕೆ ಬದಲಾಯಿಸಿ `${{ steps.generate_token.outputs.token }}`. ಅದರ ಯಶಸ್ಸಿನ ಷರತ್ತು, ಶಾಖೆ, PR ವಿವರಣೆ ಮತ್ತು `add-paths` ಅನ್ನು ಬದಲಾಯಿಸದೆ ಇರಿಸಿ. ಡೀಫಾಲ್ಟ್ ಆಗಿ, ಟೋಕನ್ ಪ್ರಸ್ತುತ ರೆಪೊಸಿಟರಿಗೆ ಮಾತ್ರ ಸೀಮಿತವಾಗಿರುತ್ತದೆ. README ಟೆಂಪ್ಲೇಟ್ ಬದಲಿಗೆ ಪ್ರಮಾಣಿತ ಸೆಟಪ್‌ಗೆ ಹೊಂದಾಣಿಕೆ ಮಾಡುವಾಗ, ಮೇಲಿನ `if` ಅನ್ನು ಕೈಬಿಡಿ: ಆ ವರ್ಕ್‌ಫ್ಲೋ ಡೀಫಾಲ್ಟ್ ಯಶಸ್ಸಿನ ಷರತ್ತನ್ನು ಬಳಸುವುದರಿಂದ, ಅನುವಾದ ಮತ್ತು ಪರಿಶೀಲನೆ ಯಶಸ್ವಿಯಾದ ನಂತರವೇ ಟೋಕನ್ ರಚನೆ ಮತ್ತು PR ರಚನೆ ನಡೆಯುತ್ತವೆ.

ಅಧಿಕೃತ [create-github-app-token Action](https://github.com/actions/create-github-app-token/tree/v2) ನಲ್ಲಿ ಸ್ಥಾಪನೆ ಮತ್ತು ಟೋಕನ್ ಅನುಮತಿಗಳ ಕುರಿತು ನೋಡಿ.

## ರನ್ನರ್ ಮಿತಿಗಳು

GitHub-ಹೋಸ್ಟ್ ಮಾಡಿದ ರನ್ನರ್‌ಗಳಿಗೆ ಗರಿಷ್ಠ ಜಾಬ್ ಅವಧಿಯ ಮಿತಿ ಇದೆ. ದೊಡ್ಡ ರೆಪೊಸಿಟರಿಗಳು ಅಥವಾ ಹಲವು ಗುರಿ ಭಾಷೆಗಳು ಆ ಮಿತಿಯನ್ನು ಮೀರಬಹುದು.

ದೊಡ್ಡ ಅನುವಾದ ಕೆಲಸಗಳಿಗಾಗಿ:

- ಪ್ರತಿ ರನ್‌ನಲ್ಲಿ ಕಡಿಮೆ ಭಾಷೆಗಳನ್ನು ಅನುವಾದಿಸಿ.
- ಇಂತಹ ವಿಷಯ ಫ್ಲ್ಯಾಗ್‌ಗಳನ್ನು ಬಳಸಿ `-md`, `-nb`, ಅಥವಾ `-img`.
- ರೆಪೊಸಿಟರಿಯ ಗಾತ್ರ ಅಥವಾ ಮಾದರಿಯ ಪ್ರತಿಕ್ರಿಯಾ ವಿಳಂಬದಿಂದ ಹೋಸ್ಟ್ ಮಾಡಿದ ರನ್ನರ್‌ಗಳು ವಿಶ್ವಾಸಾರ್ಹವಾಗಿರದಿದ್ದರೆ, ಸ್ವಯಂ-ಹೋಸ್ಟ್ ಮಾಡಿದ ರನ್ನರ್ ಬಳಸಿ.

## CI ಯಲ್ಲಿ ಪರಿಶೀಲನೆ

LLM ಅಥವಾ Vision ಪೂರೈಕೆದಾರರನ್ನು ಸಂಪರ್ಕಿಸದೆ ಪುಲ್ ರಿಕ್ವೆಸ್ಟ್‌ನಲ್ಲಿ ರಚಿಸಿದ ಅನುವಾದಗಳನ್ನು ಪರಿಶೀಲಿಸಬೇಕಾದಾಗ ಬಳಸಿ `co-op-review` .

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` ಇದು ಬೀಟಾ ನಿರ್ಧಾರಾತ್ಮಕ ಪರಿಶೀಲನಾ ಕಮಾಂಡ್ ಆಗಿದೆ. ಇದರ ಪರಿಶೀಲನೆಗಳು ಮತ್ತು ಔಟ್‌ಪುಟ್ ಸ್ಕೀಮಾ ಬದಲಾಗಬಹುದು; ಆದರೆ ಫೈಲ್‌ಗಳನ್ನು ಬರೆಯುವುದಿಲ್ಲ ಅಥವಾ ಮಾದರಿ ಪೂರೈಕೆದಾರರನ್ನು ಸಂಪರ್ಕಿಸುವುದಿಲ್ಲವಾದ್ದರಿಂದ CI ಗಾಗಿ ಸುರಕ್ಷಿತವಾಗಿರುವಂತೆ ಇದನ್ನು ವಿನ್ಯಾಸಗೊಳಿಸಲಾಗಿದೆ.
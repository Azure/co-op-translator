# GitHub Actions

ਜਦੋਂ ਤੁਸੀਂ ਚਾਹੁੰਦੇ ਹੋ ਕਿ ਰਿਪੋਜ਼ਟਰੀ ਬਦਲੇ ਹੋਏ ਦਸਤਾਵੇਜ਼ਾਂ ਦਾ ਆਪਣੇ ਆਪ ਅਨੁਵਾਦ ਕਰੇ ਅਤੇ ਤਿਆਰ ਕੀਤੇ ਨਤੀਜਿਆਂ ਨਾਲ ਇੱਕ pull request ਖੋਲੇ, ਤਾਂ GitHub Actions ਵਰਤੋ।

ਮਿਆਰੀ `GITHUB_TOKEN` ਸੈੱਟਅੱਪ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ, ਇਸ ਵਿੱਚ ਉਹ ਸੰਗਠਨ ਰਿਪੋਜ਼ਟਰੀਆਂ ਵੀ ਸ਼ਾਮਲ ਹਨ ਜਿੱਥੇ ਨੀਤੀ ਇਸ ਦੀ ਇਜਾਜ਼ਤ ਦਿੰਦੀ ਹੈ। ਵੇਖੋ [GitHub App ਸੈੱਟਅੱਪ](#github-app-setup) ਜਦੋਂ ਤੁਹਾਡੇ ਸੰਗਠਨ ਨੂੰ App ਪਛਾਣ ਦੀ ਲੋੜ ਹੋਵੇ ਜਾਂ ਤੁਹਾਨੂੰ ਆਪਣੇ ਆਪ ਅਗਲੇ workflow ਚਲਾਉਣੇ ਹੋਣ।

**ਮਨੁੱਖੀ ਸੋਧਾਂ:** ਇਹ workflows ਬਦਲੀਆਂ ਹੋਈਆਂ ਸਰੋਤ ਫ਼ਾਈਲਾਂ ਦਾ ਪੂਰਾ ਮੁੜ-ਅਨੁਵਾਦ ਕਰਦੇ ਹਨ ਅਤੇ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਕੀਤੀਆਂ ਸੋਧੀਆਂ ਲਿਖਤਾਂ ਨੂੰ ਓਵਰਰਾਈਟ ਕਰ ਸਕਦੇ ਹਨ। ਮਰਜ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਹਰ PR ਦੀ ਸਮੀਖਿਆ ਕਰੋ। ਸਵੀਕਾਰ ਕੀਤੀਆਂ ਸੋਧਾਂ ਨੂੰ Markdown ਦੇ ਬਲਾਕ-ਪੱਧਰ 'ਤੇ ਬਰਕਰਾਰ ਰੱਖਣ ਲਈ [Python API ਅਨੁਵਾਦ ਸਥਿਤੀ ਪ੍ਰਦਾਤਾ](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## ਤੁਹਾਡੀ ਪਹਿਲੀ README ਅਨੁਵਾਦ PR

ਇੱਕ ਰੂਟ `README.md` ਅਤੇ ਇੱਕ ਟਾਰਗੇਟ ਭਾਸ਼ਾ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ। ਇਹ workflow ਸਿਰਫ਼ Markdown ਦਾ ਅਨੁਵਾਦ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ Azure AI Vision ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ।

1. ਕਾਪੀ ਕਰੋ [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([GitHub 'ਤੇ ਟੈਂਪਲੇਟ ਵੇਖੋ](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) ਨੂੰ `.github/workflows/translate-readme.yml` ਉਸ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਜਿਸਦਾ ਤੁਸੀਂ ਅਨੁਵਾਦ ਕਰਨਾ ਚਾਹੁੰਦੇ ਹੋ, ਅਤੇ ਇਸਨੂੰ ਉਸ ਰਿਪੋਜ਼ਟਰੀ ਦੀ ਡਿਫ਼ਾਲਟ ਬ੍ਰਾਂਚ ਵਿੱਚ commit ਕਰੋ। ਟੈਂਪਲੇਟ `Azure/co-op-translator@main`ਵਿੱਚ ਰੂਟ Action ਵਰਤਦਾ ਹੈ, ਜੋ ਉਸੇ ਸਰੋਤ ref ਤੋਂ CLI ਇੰਸਟਾਲ ਕਰਦਾ ਹੈ। ਦੁਹਰਾਏ ਜਾ ਸਕਣ ਵਾਲੇ ਰਨ ਲਈ ਸਮੀਖਿਆ ਕੀਤੇ commit ਨੂੰ ਪਿੰਨ ਕਰੋ।
2. ਖੋਲ੍ਹੋ **Actions > README ਦਾ ਅਨੁਵਾਦ ਕਰੋ > Workflow ਚਲਾਓ**, ਇੱਕ ਭਾਸ਼ਾ ਚੁਣੋ ਅਤੇ **ਸਿਰਫ਼ ਪ੍ਰੀਵਿਊ** ਨੂੰ ਚੁਣਿਆ ਰਹਿਣ ਦਿਓ। ਪ੍ਰੀਵਿਊ ਪੜਾਅ ਵਿੱਚ ਟੋਕਨ ਅੰਦਾਜ਼ੇ ਦੀ ਸਮੀਖਿਆ ਕਰੋ। ਪ੍ਰੀਵਿਊ ਮਾਡਲ ਪ੍ਰਦਾਤਾਵਾਂ ਨੂੰ ਕਾਲ ਨਹੀਂ ਕਰਦਾ, ਅਨੁਵਾਦ ਨਹੀਂ ਲਿਖਦਾ ਅਤੇ PR ਨਹੀਂ ਬਣਾਉਂਦਾ।
3. ਇੱਕ [ਟੈਕਸਟ ਪ੍ਰਦਾਤਾ](#prerequisites)ਲਈ ਸੀਕ੍ਰਿਟ ਸ਼ਾਮਲ ਕਰੋ ਅਤੇ **GitHub Actions ਨੂੰ pull request ਬਣਾਉਣ ਅਤੇ ਮਨਜ਼ੂਰ ਕਰਨ ਦੀ ਇਜਾਜ਼ਤ ਦਿਓ** ਦੇ ਅਧੀਨ **ਸੈਟਿੰਗਾਂ > Actions > ਆਮ**. ਟੈਂਪਲੇਟ ਆਪਣੀ job ਲਈ `contents: write` ਅਤੇ `pull-requests: write` ਦੀ ਬੇਨਤੀ ਕਰਦਾ ਹੈ; ਤੁਹਾਨੂੰ ਹਰ workflow ਲਈ ਡਿਫ਼ਾਲਟ permissions ਬਦਲਣ ਦੀ ਲੋੜ ਨਹੀਂ। ਜੇ ਸੰਗਠਨ ਦੀ ਨੀਤੀ ਇਹ permissions ਜਾਂ ਇਹ ਸੈਟਿੰਗ ਰੋਕਦੀ ਹੈ, ਤਾਂ ਮਨਜ਼ੂਰਸ਼ੁਦਾ [GitHub App](#github-app-setup).
4. ਨਾਲ workflow ਮੁੜ ਚਲਾਓ ਅਤੇ **ਸਿਰਫ਼ ਪ੍ਰੀਵਿਊ** ਨੂੰ ਅਣਚੁਣਿਆ ਕਰੋ। ਇਹ ਪ੍ਰੀਵਿਊ ਕਰਦਾ ਹੈ, ਅਨੁਵਾਦ ਕਰਦਾ ਹੈ, `co-op-review --readme-only`ਚਲਾਉਂਦਾ ਹੈ ਅਤੇ ਸਿਰਫ਼ ਅਨੁਵਾਦ ਤੇ ਸਮੀਖਿਆ ਸਫ਼ਲ ਹੋਣ 'ਤੇ ਅਨੁਵਾਦ PR ਬਣਾਉਂਦਾ ਜਾਂ ਅੱਪਡੇਟ ਕਰਦਾ ਹੈ। Workflow ਸਾਰ PR ਦਾ ਲਿੰਕ ਦਿੰਦਾ ਹੈ।
5. PR ਵਿੱਚ ਲਿਖਤ ਅਤੇ ਫ਼ਾਈਲਾਂ ਦੇ ਬਦਲਾਵਾਂ ਦੀ ਸਮੀਖਿਆ ਕਰੋ, ਫਿਰ ਤਿਆਰ ਹੋਣ 'ਤੇ ਮਰਜ ਕਰੋ। Workflow ਆਪਣੇ ਆਪ ਮਰਜ ਨਹੀਂ ਕਰਦਾ।

PR ਵਿੱਚ ਸਿਰਫ਼ `translations/<language>/README.md` ਅਤੇ ਇਸਦੀ ਭਾਸ਼ਾ ਮੈਟਾਡਾਟਾ ਫ਼ਾਈਲ ਹੁੰਦੀ ਹੈ। ਸਰੋਤ README ਬਦਲਿਆ ਨਹੀਂ ਜਾਂਦਾ ਅਤੇ ਹੋਰ ਦਸਤਾਵੇਜ਼ਾਂ ਦੇ ਲਿੰਕ ਸਰੋਤ ਦਸਤਾਵੇਜ਼ਾਂ ਵੱਲ ਹੀ ਜਾਂਦੇ ਹਨ। PR ਦੇ ਵੇਰਵੇ ਵਿੱਚ ਬਦਲੀਆਂ ਫ਼ਾਈਲਾਂ ਅਤੇ ਢਾਂਚਾਗਤ ਸਮੀਖਿਆ ਦੇ ਨਤੀਜੇ ਸੂਚੀਬੱਧ ਹੁੰਦੇ ਹਨ। ਜੇ ਅਨੁਵਾਦ ਜਾਂ ਸਮੀਖਿਆ ਅਸਫ਼ਲ ਹੋਵੇ, ਤਾਂ workflow ਸਾਰ ਅਤੇ ਅਸਫ਼ਲ ਪੜਾਅ ਦੇ ਲੌਗ ਵੇਖੋ; ਕੋਈ PR ਨਹੀਂ ਬਣਾਇਆ ਜਾਂਦਾ। ਜੇ ਕੋਈ ਬਦਲਾਅ ਨਾ ਹੋਵੇ, ਤਾਂ ਨਵੀਂ PR ਦੀ ਲੋੜ ਨਹੀਂ ਹੁੰਦੀ।

**ਸੰਗਠਨ ਅਤੇ CI ਬਾਰੇ ਨੋਟ:** GitHub App ਵਿਕਲਪਿਕ ਹੈ, ਸੰਗਠਨ ਦੀ ਮਾਲਕੀ ਦੀ ਲਾਜ਼ਮੀ ਸ਼ਰਤ ਨਹੀਂ। `GITHUB_TOKEN`ਨਾਲ, PR ਖੋਲ੍ਹਣ, ਅੱਪਡੇਟ ਕਰਨ ਜਾਂ ਮੁੜ ਖੋਲ੍ਹਣ ਵਾਲੇ workflows ਲਈ ਲਿਖਣ ਦੀ ਪਹੁੰਚ ਵਾਲੇ ਵਰਤੋਂਕਾਰ ਨੂੰ **Workflows ਚਲਾਉਣ ਲਈ ਮਨਜ਼ੂਰ ਕਰੋ**. Push workflows ਇਸ ਟੋਕਨ ਨਾਲ ਟ੍ਰਿਗਰ ਨਹੀਂ ਹੁੰਦੇ। ਬਿਨਾਂ ਨਿਗਰਾਨੀ ਵਾਲੇ ਅਗਲੇ CI ਲਈ ਵੇਖੋ [GitHub App ਸੈੱਟਅੱਪ](#github-app-setup) ਅਤੇ GitHub ਦੇ [workflow ਟ੍ਰਿਗਰ ਕਰਨ ਦੇ ਨਿਯਮ](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## ਪੂਰਵ-ਲੋੜਾਂ

Workflow ਬਣਾਉਣ ਤੋਂ ਪਹਿਲਾਂ, ਅਨੁਵਾਦ ਰਨ ਲਈ ਲੋੜੀਂਦੇ AI ਸੇਵਾ ਸੀਕ੍ਰਿਟ ਕੌਂਫ਼ਿਗਰ ਕਰੋ।

ਟੈਕਸਟ ਅਨੁਵਾਦ ਲਈ ਇੱਕ ਭਾਸ਼ਾ ਮਾਡਲ ਪ੍ਰਦਾਤਾ ਲੋੜੀਂਦਾ ਹੈ:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, ਅਤੇ ਵਿਕਲਪਿਕ `OPENAI_ORG_ID` ਅਤੇ `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, ਅਤੇ ਵਿਕਲਪਿਕ `ANTHROPIC_BASE_URL`

ਚਿੱਤਰ ਅਨੁਵਾਦ ਲਈ ਡਿਫ਼ਾਲਟ GPT-6.1 Terra ਹੈ। [Workflow ਅੱਪਗ੍ਰੇਡ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਮਾਈਗ੍ਰੇਸ਼ਨ ਦੇ ਕਦਮ](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) ਵੇਖੋ, ਖ਼ਾਸ ਕਰਕੇ ਉਹਨਾਂ workflows ਲਈ ਜੋ `CO_OP_TRANSLATOR_VISION_PROVIDER`ਨੂੰ ਛੱਡਦੇ ਹਨ। ਇਸਨੂੰ ਬਦਲਣ ਲਈ ਅਨੁਵਾਦ ਪੜਾਅ ਦੇ `env` ਵਿੱਚ ਪ੍ਰਦਾਤਾ ਸੈੱਟ ਕਰੋ।

- `azure_document_intelligence` ਵਰਤਦਾ ਹੈ `AZURE_AI_SERVICE_API_KEY` ਅਤੇ `AZURE_AI_SERVICE_ENDPOINT` ਤੁਹਾਡੇ ਟੈਕਸਟ ਪ੍ਰਦਾਤਾ ਦੇ ਨਾਲ ਸੀਕ੍ਰਿਟ।
- `azure_openai` (ਡਿਫ਼ਾਲਟ) ਉੱਪਰ ਦਿੱਤੇ Azure OpenAI ਸੀਕ੍ਰਿਟ ਵਰਤਦਾ ਹੈ। ਚੈਟ ਮਾਡਲ ਤੋਂ ਵੱਖਰੀ ਕਸਟਮ Terra ਡਿਪਲੌਇਮੈਂਟ ਲਈ `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` ਸੈੱਟ ਕਰੋ।
- `azure_computer_vision` ਪੁਰਾਣਾ ਹੋ ਚੁੱਕਾ ਹੈ। Image Analysis 4.0 25 ਸਤੰਬਰ, 2028 ਨੂੰ ਬੰਦ ਹੋ ਜਾਵੇਗਾ।

ਵੇਖੋ [ਕੌਂਫ਼ਿਗਰੇਸ਼ਨ](configuration.md) ਅਤੇ [Azure AI ਸੈੱਟਅੱਪ](azure-ai-setup.md) ਸਥਾਨਕ ਕੌਂਫ਼ਿਗਰੇਸ਼ਨ ਦੇ ਵੇਰਵਿਆਂ ਲਈ।

## ਮਿਆਰੀ ਸੈੱਟਅੱਪ

README workflow ਅਜ਼ਮਾਉਣ ਤੋਂ ਬਾਅਦ, ਰਿਪੋਜ਼ਟਰੀ ਦੀਆਂ Markdown ਫ਼ਾਈਲਾਂ ਦਾ ਕਈ ਭਾਸ਼ਾਵਾਂ ਵਿੱਚ ਅਨੁਵਾਦ ਕਰਨ ਲਈ ਇਹ ਸੈੱਟਅੱਪ ਵਰਤੋ। ਇਹ PR ਖੋਲ੍ਹਣ ਤੋਂ ਪਹਿਲਾਂ Markdown ਦੀ ਸਮੀਖਿਆ ਕਰਦਾ ਹੈ ਅਤੇ ਇਸ ਲਈ Azure AI Vision ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ।

### ਕਦਮ 1: ਰਿਪੋਜ਼ਟਰੀ ਸੀਕ੍ਰਿਟ ਸ਼ਾਮਲ ਕਰੋ

ਆਪਣੀ ਟਾਰਗੇਟ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ **ਸੈਟਿੰਗਾਂ** > **ਸੀਕ੍ਰਿਟ ਅਤੇ ਵੇਰੀਏਬਲ** > **Actions**, ਖੋਲ੍ਹੋ, ਫਿਰ ਉਹ ਪ੍ਰਦਾਤਾ ਸੀਕ੍ਰਿਟ ਸ਼ਾਮਲ ਕਰੋ ਜੋ ਤੁਹਾਡਾ workflow ਵਰਤੇਗਾ।

![Actions ਸੀਕ੍ਰਿਟ ਚੁਣੋ](../../../docs/assets/github-actions/select-setting-action.png)

### ਕਦਮ 2: Workflow permissions ਚਾਲੂ ਕਰੋ

ਖੋਲ੍ਹੋ **ਸੈਟਿੰਗਾਂ** > **Actions** > **ਆਮ**.

ਦੇ ਅਧੀਨ **Workflow permissions**:

1. ਚਾਲੂ ਕਰੋ **GitHub Actions ਨੂੰ pull request ਬਣਾਉਣ ਅਤੇ ਮਨਜ਼ੂਰ ਕਰਨ ਦੀ ਇਜਾਜ਼ਤ ਦਿਓ**.
2. ਸੈਟਿੰਗ ਸੰਭਾਲੋ।

ਹੇਠਾਂ ਦਿੱਤੀ job ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ `contents: write` ਅਤੇ `pull-requests: write` ਦੀ ਬੇਨਤੀ ਕਰਦੀ ਹੈ। ਰਿਪੋਜ਼ਟਰੀ ਦੀਆਂ ਡਿਫ਼ਾਲਟ workflow permissions ਨਾ ਬਦਲੋ। ਜੇ ਸੰਗਠਨ ਦੀ ਨੀਤੀ PR ਬਣਾਉਣ ਨੂੰ ਰੋਕਦੀ ਹੈ, ਤਾਂ ਮਨਜ਼ੂਰਸ਼ੁਦਾ [GitHub App](#github-app-setup).

### ਕਦਮ 3: Workflow ਸ਼ਾਮਲ ਕਰੋ

ਬਣਾਓ `.github/workflows/co-op-translator.yml`:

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

ਬਦਲੋ `TARGET_LANGUAGES` ਆਪਣੇ ਪ੍ਰੋਜੈਕਟ ਲਈ ਲੋੜੀਂਦੀਆਂ ਭਾਸ਼ਾਵਾਂ ਨਾਲ। ਸਮੀਖਿਆ Markdown ਦੀ ਜਾਂਚ ਲਈ Python API ਵਰਤਦੀ ਹੈ, ਜੋ ਅਨੁਵਾਦ ਪੜਾਅ ਨਾਲ ਮੇਲ ਖਾਂਦੀ ਹੈ। ਅਨੁਵਾਦ ਜਾਂ ਸਮੀਖਿਆ ਦੀ ਗ਼ਲਤੀ PR ਬਣਨ ਤੋਂ ਪਹਿਲਾਂ job ਰੋਕ ਦਿੰਦੀ ਹੈ। Workflow PR ਨੂੰ ਆਪਣੇ ਆਪ ਮਰਜ ਨਹੀਂ ਕਰਦਾ। ਵੱਡੀਆਂ ਰਿਪੋਜ਼ਟਰੀਆਂ ਲਈ, ਇੱਕ `paths:` ਫ਼ਿਲਟਰ `on.push` ਦੇ ਅਧੀਨ ਸ਼ਾਮਲ ਕਰੋ, ਤਾਂ ਜੋ workflow ਸਿਰਫ਼ ਦਸਤਾਵੇਜ਼ ਬਦਲਣ 'ਤੇ ਚੱਲੇ।

### ਵਿਕਲਪਿਕ: ਨੋਟਬੁੱਕ ਅਤੇ ਚਿੱਤਰ

ਨੋਟਬੁੱਕਾਂ ਲਈ, `-nb` ਨੂੰ ਅਨੁਵਾਦ ਕਮਾਂਡ ਵਿੱਚ ਸ਼ਾਮਲ ਕਰੋ ਅਤੇ ਸਮੀਖਿਆ ਪੜਾਅ ਵਿੱਚ `notebook=True` ਸੈੱਟ ਕਰੋ। ਚਿੱਤਰਾਂ ਦੇ ਟੈਕਸਟ ਲਈ, [ਪ੍ਰਦਾਤਾ ਚੋਣਕਾਰ ਅਤੇ ਲੋੜੀਂਦੇ ਸੀਕ੍ਰਿਟ](#prerequisites) ਨੂੰ ਅਨੁਵਾਦ ਪੜਾਅ ਦੇ `env`ਵਿੱਚ ਦਿਓ, `-img` ਨੂੰ ਕਮਾਂਡ ਵਿੱਚ ਸ਼ਾਮਲ ਕਰੋ ਅਤੇ `translated_images/` ਨੂੰ PR ਪੜਾਅ ਦੇ `add-paths`ਵਿੱਚ ਸ਼ਾਮਲ ਕਰੋ। ਅਨੁਵਾਦ ਕੀਤੇ ਚਿੱਤਰਾਂ ਦੀ ਦ੍ਰਿਸ਼ਟੀਗਤ ਤੌਰ 'ਤੇ ਸਮੀਖਿਆ ਕਰੋ; ਨਿਰਧਾਰਿਤ ਸਮੀਖਿਆ ਚਿੱਤਰਾਂ ਦੇ ਟੈਕਸਟ ਜਾਂ ਭਾਸ਼ਾਈ ਸ਼ੁੱਧਤਾ ਦੀ ਪੁਸ਼ਟੀ ਨਹੀਂ ਕਰਦੀ।

## GitHub App ਸੈੱਟਅੱਪ

ਜਦੋਂ ਤੁਹਾਡੇ ਸੰਗਠਨ ਨੂੰ App ਪਛਾਣ ਦੀ ਲੋੜ ਹੋਵੇ ਜਾਂ ਤਿਆਰ ਕੀਤੀ PR ਨੂੰ ਅਗਲਾ CI ਚਲਾਉਣਾ ਹੋਵੇ, ਤਾਂ ਮਨਜ਼ੂਰਸ਼ੁਦਾ GitHub App ਵਰਤੋ; ਇਸ ਨਾਲ `GITHUB_TOKEN` ਮਨਜ਼ੂਰੀ ਵਾਲਾ ਕਦਮ ਨਹੀਂ ਲੱਗਦਾ। App ਸੰਗਠਨ ਦੀ ਨੀਤੀ ਨੂੰ ਬਾਈਪਾਸ ਨਹੀਂ ਕਰਦੀ; ਪ੍ਰਸ਼ਾਸਕ ਹਾਲੇ ਵੀ ਇਸਦੀ ਇੰਸਟਾਲੇਸ਼ਨ ਅਤੇ permissions ਨੂੰ ਨਿਯੰਤਰਿਤ ਕਰਦੇ ਹਨ।

### ਕਦਮ 1: GitHub App ਬਣਾਓ ਜਾਂ ਇੰਸਟਾਲ ਕਰੋ

ਜਿੱਥੇ ਉਪਲਬਧ ਹੋਵੇ, ਸੰਗਠਨ ਵੱਲੋਂ ਦਿੱਤੀ ਮੌਜੂਦਾ App ਵਰਤੋ, ਜਾਂ ਇਸਨੂੰ ਪੜ੍ਹਨ ਅਤੇ/ਲਿਖਣ ਦੀ ਪਹੁੰਚ ਨਾਲ ਬਣਾਓ **Contents** ਅਤੇ **Pull requests**. ਲਈ। ਇਸਨੂੰ ਲੋੜੀਂਦੀ ਸੰਗਠਨ ਮਨਜ਼ੂਰੀ ਨਾਲ ਟਾਰਗੇਟ ਰਿਪੋਜ਼ਟਰੀ 'ਤੇ ਇੰਸਟਾਲ ਕਰੋ।

ਇਹ ਦਰਜ ਕਰੋ:

- App ID
- ਪ੍ਰਾਈਵੇਟ ਕੁੰਜੀ ਦੀ ਸਮੱਗਰੀ

ਇਹਨਾਂ ਨੂੰ ਰਿਪੋਜ਼ਟਰੀ ਸੀਕ੍ਰਿਟ ਵਜੋਂ ਸੰਭਾਲੋ:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### ਕਦਮ 2: App ਟੋਕਨ ਬਣਾਓ

ਇਹ ਪੜਾਅ ਮੌਜੂਦਾ pull request ਪੜਾਅ ਤੋਂ ਤੁਰੰਤ ਪਹਿਲਾਂ ਸ਼ਾਮਲ ਕਰੋ। README ਟੈਂਪਲੇਟ ਲਈ, ਉਹੀ ਸਫ਼ਲਤਾ ਸ਼ਰਤ ਵਰਤੋ ਤਾਂ ਜੋ ਪ੍ਰੀਵਿਊ ਅਤੇ ਅਸਫ਼ਲ ਅਨੁਵਾਦ App ਟੋਕਨ ਦੀ ਬੇਨਤੀ ਨਾ ਕਰਨ:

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

ਫਿਰ ਸਿਰਫ਼ ਮੌਜੂਦਾ pull request ਪੜਾਅ ਦਾ `token` ਇਨਪੁੱਟ `${{ steps.generate_token.outputs.token }}`ਨਾਲ ਬਦਲੋ। ਇਸਦੀ ਸਫ਼ਲਤਾ ਸ਼ਰਤ, ਬ੍ਰਾਂਚ, PR ਵੇਰਵਾ ਅਤੇ `add-paths` ਨੂੰ ਜਿਉਂ ਦਾ ਤਿਉਂ ਰੱਖੋ। ਡਿਫ਼ਾਲਟ ਤੌਰ 'ਤੇ ਟੋਕਨ ਸਿਰਫ਼ ਮੌਜੂਦਾ ਰਿਪੋਜ਼ਟਰੀ ਤੱਕ ਸੀਮਿਤ ਹੁੰਦਾ ਹੈ। README ਟੈਂਪਲੇਟ ਦੀ ਬਜਾਏ ਮਿਆਰੀ ਸੈੱਟਅੱਪ ਨੂੰ ਅਨੁਕੂਲ ਕਰਦੇ ਸਮੇਂ, ਉੱਪਰ ਦਿੱਤਾ `if` ਛੱਡ ਦਿਓ: ਉਹ workflow ਡਿਫ਼ਾਲਟ ਸਫ਼ਲਤਾ ਸ਼ਰਤ ਵਰਤਦਾ ਹੈ, ਇਸ ਲਈ ਟੋਕਨ ਬਣਾਉਣਾ ਅਤੇ PR ਬਣਾਉਣਾ ਸਿਰਫ਼ ਅਨੁਵਾਦ ਅਤੇ ਸਮੀਖਿਆ ਸਫ਼ਲ ਹੋਣ ਤੋਂ ਬਾਅਦ ਹੀ ਚੱਲਦਾ ਹੈ।

ਅਧਿਕਾਰਤ [create-github-app-token Action](https://github.com/actions/create-github-app-token/tree/v2) ਵਿੱਚ ਇੰਸਟਾਲੇਸ਼ਨ ਅਤੇ ਟੋਕਨ permissions ਦੇਖੋ।

## Runner ਦੀਆਂ ਸੀਮਾਵਾਂ

GitHub-hosted runner ਦੀ job ਮਿਆਦ ਦੀ ਇੱਕ ਵੱਧ ਤੋਂ ਵੱਧ ਹੱਦ ਹੁੰਦੀ ਹੈ। ਵੱਡੀਆਂ ਰਿਪੋਜ਼ਟਰੀਆਂ ਜਾਂ ਕਈ ਟਾਰਗੇਟ ਭਾਸ਼ਾਵਾਂ ਇਸ ਹੱਦ ਤੋਂ ਵੱਧ ਸਕਦੀਆਂ ਹਨ।

ਵੱਡੇ ਪੱਧਰ ਦੇ ਅਨੁਵਾਦ ਕੰਮਾਂ ਲਈ:

- ਹਰ ਰਨ ਵਿੱਚ ਘੱਟ ਭਾਸ਼ਾਵਾਂ ਦਾ ਅਨੁਵਾਦ ਕਰੋ।
- ਜਿਵੇਂ ਕਿ `-md`, `-nb`ਵਰਗੇ ਸਮੱਗਰੀ ਫ਼ਲੈਗ ਵਰਤੋ, ਜਾਂ `-img`.
- ਜਦੋਂ ਰਿਪੋਜ਼ਟਰੀ ਦਾ ਆਕਾਰ ਜਾਂ ਮਾਡਲ ਦੀ ਦੇਰੀ hosted runner ਨੂੰ ਅਣਭਰੋਸੇਯੋਗ ਬਣਾਏ, ਤਾਂ ਆਪਣਾ runner ਵਰਤੋ।

## CI ਵਿੱਚ ਸਮੀਖਿਆ

ਵਰਤੋ `co-op-review` ਜਦੋਂ pull request ਵਿੱਚ ਤਿਆਰ ਕੀਤੇ ਅਨੁਵਾਦਾਂ ਦੀ ਜਾਂਚ ਕਰਨੀ ਹੋਵੇ, ਪਰ LLM ਜਾਂ Vision ਪ੍ਰਦਾਤਾਵਾਂ ਨੂੰ ਕਾਲ ਨਾ ਕਰਨਾ ਹੋਵੇ।

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` ਇਹ ਬੀਟਾ ਨਿਰਧਾਰਿਤ ਸਮੀਖਿਆ ਕਮਾਂਡ ਹੈ। ਇਸ ਦੀਆਂ ਜਾਂਚਾਂ ਅਤੇ ਆਉਟਪੁੱਟ ਸਕੀਮਾ ਬਦਲ ਸਕਦੀਆਂ ਹਨ, ਪਰ ਇਸਨੂੰ CI ਲਈ ਸੁਰੱਖਿਅਤ ਬਣਾਇਆ ਗਿਆ ਹੈ ਕਿਉਂਕਿ ਇਹ ਫ਼ਾਈਲਾਂ ਨਹੀਂ ਲਿਖਦਾ ਅਤੇ ਮਾਡਲ ਪ੍ਰਦਾਤਾਵਾਂ ਨੂੰ ਕਾਲ ਨਹੀਂ ਕਰਦਾ।
# Konfigureshon

Co-op Translator need one language model provider. Image translation still need one [image provider](#azure-ai-vision).

Dem dey read konfigureshon from environment variables. For local projects, put dem inside one `.env` file for project root.

For how to set up Azure resource, see [Azure AI setup](azure-ai-setup.md).

## Local runtime setup

Use virtual environment before you run CLI locally. Co-op Translator dey support Python 3.11 reach 3.14.

For normal CLI use, install the published package inside virtual environment:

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

### Repository development

For repository development, install dependencies from project root instead:

```bash
poetry install
poetry run translate --help
```

After CLI don dey available, configure one language model provider inside `.env`.

## Provider selection

The tool dey detect providers by itself for this order:

1. Azure OpenAI
2. OpenAI
3. Anthropic

Translation need provider credentials, except for previews like `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`, and `run_review` na deterministic maintenance operations, and dem no need provider credentials.

## Model client backend

Starting from Co-op Translator 0.22.0, Azure OpenAI, OpenAI, and Anthropic dey use Microsoft Agent Framework by default. You no need backend setting for normal use.

Semantic Kernel still dey available for now for compatibility. To select am directly, set:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

If you use Semantic Kernel, e go show deprecation warning. Dem plan to move Semantic Kernel go optional dependency for 0.23.0 and remove the integration for 0.24.0, depending on compatibility results and user feedback. Anthropic need `agent-framework`; if you select `semantic-kernel` with Anthropic directly, e go fail with configuration error. Invalid values go fail while provider-backed translator dey initialize, instead make e silently fall back. Follow the rollout and report blockers for [GitHub issue #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

Use Azure OpenAI if your model dey deployed for Azure AI Foundry or Azure OpenAI Service.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

The connectivity check dey use endpoint, API key, API version, and deployment name before translation start.

## OpenAI

Use OpenAI if you dey call OpenAI API directly.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` na requirement because the translator need chat model wey dem specify clearly for API calls.

Leave `OPENAI_ORG_ID` and `OPENAI_BASE_URL` unset for the default setup. Add organization ID only if your account need am, or base URL only if you dey use custom endpoint. No copy placeholder values for optional settings.

## Anthropic Claude

Use Anthropic if you dey call Claude API directly. Create [Anthropic API key](https://platform.claude.com/docs/en/get-started) and choose supported [Claude model ID](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` and `ANTHROPIC_MODEL` na requirements. You no need set `CO_OP_TRANSLATOR_MODEL_CLIENT`; Agent Framework na the default backend.

Leave `ANTHROPIC_BASE_URL` unset for Anthropic API. Set am only if you dey use custom endpoint.

`ANTHROPIC_MAX_TOKENS` by default na `8192`, wey leave space for scripts wey get plenty tokens, like Meitei Mayek. Reduce am if your model or Anthropic-compatible endpoint get output limit wey dey below that.

## Azure AI Vision

Image translation dey use [GPT-6.1 Terra on Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai)by default. E dey use the Terra chat deployment or, for another text model, the deployment wey dem name `gpt-6.1-terra`. Set `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` for custom deployment. Separate OCR keys no dey change the default.

For separate OCR, configure Document Intelligence Read alongside your existing text provider (Azure OpenAI, OpenAI or Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

The old provider need `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. Microsoft go retire Image Analysis 4.0 on **September 25, 2028**. [Check the migration steps](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

If dem select image translation with `-img`, `images=True`, or no content-type filter, the tool dey validate Vision configuration before translation start.

## Multiple credential sets

The configuration layer dey support multiple credential sets by adding the same index to the end of variables:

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

Every set must complete. The health check dey choose one working set before translation continue.

OpenAI and Anthropic dey support the same suffix style. Make sure every variable inside one credential set get the same suffix, including optional values like `OPENAI_BASE_URL_1` or `ANTHROPIC_BASE_URL_1`.

## Command requirements

| Command or API | LLM needed | Vision needed | Notes |
| --- | --- | --- | --- |
| `translate -md` | Yes | No | E dey translate Markdown only. |
| `translate -nb` | Yes | No | E dey translate notebooks only. |
| `translate -img` | Yes | Yes | E dey translate images only. |
| `translate` without type flags | Yes | Yes | Default mode include Markdown, notebooks, and images. |
| `evaluate` | Yes | No | E dey use LLM evaluation unless `--fast` dem select am. |
| `migrate-links` | No | No | E dey migrate local links without provider calls. |
| `co-op-review` | No | No | E dey run deterministic checks for translation structure, freshness, Markdown, notebook, and local links. |
| `run_translation(markdown=True)` | Yes | No | Programmatic Markdown translation. |
| `run_translation(images=True)` | Yes | Yes | Programmatic image translation. |
| `run_review(...)` | No | No | Programmatic deterministic review. |

## Output directories

Default text translation output:

```text
translations/<language-code>/<source-relative-path>
```

Default translated image output:

```text
translated_images/<language-code>/<source-relative-path>
```

Python API fit override these directories with `translations_dir` and `image_dir`.
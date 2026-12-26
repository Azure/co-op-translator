# Configuration

Nangangailangan ang Co-op Translator ng isang provider ng language model. Nangangailangan din ng isang [provider ng larawan](#azure-ai-vision).

Binabasa ang configuration mula sa mga environment variable. Para sa mga lokal na proyekto, ilagay ang mga ito sa isang `.env` file sa root ng proyekto.

Para sa pagse-set up ng Azure resource, tingnan ang [Pagse-set up ng Azure AI](azure-ai-setup.md).

## Pagse-set up ng lokal na runtime

Gumamit ng virtual environment bago patakbuhin nang lokal ang CLI. Sinusuportahan ng Co-op Translator ang Python 3.11 hanggang 3.14.

Para sa karaniwang paggamit ng CLI, i-install ang inilabas na package sa loob ng virtual environment:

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

### Pag-develop sa repository

Para sa pag-develop sa repository, i-install na lang ang mga dependency mula sa root ng proyekto:

```bash
poetry install
poetry run translate --help
```

Kapag magagamit na ang CLI, mag-configure ng isang provider ng language model sa `.env`.

## Pagpili ng provider

Awtomatikong tinutukoy ng tool ang mga provider sa ganitong pagkakasunod-sunod:

1. Azure OpenAI
2. OpenAI
3. Anthropic

Nangangailangan ng mga kredensyal ng provider ang pagsasalin, maliban sa mga preview gaya ng `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`, at ang `run_review` ay mga deterministic na maintenance operation at hindi nangangailangan ng mga kredensyal ng provider.

## Backend ng client ng modelo

Simula sa Co-op Translator 0.22.0, ginagamit bilang default ng Azure OpenAI, OpenAI, at Anthropic ang Microsoft Agent Framework. Hindi kailangan ng setting ng backend para sa karaniwang paggamit.

Pansamantala pa ring available ang Semantic Kernel para sa compatibility. Para tahasang piliin ito, itakda ang:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Naglalabas ng babala tungkol sa paghinto ng paggamit ang paggamit ng Semantic Kernel. Plano nang ilipat ang Semantic Kernel bilang opsyonal na dependency sa package sa 0.23.0 at alisin ang integrasyon sa 0.24.0, batay sa mga resulta ng compatibility at feedback ng mga user. Nangangailangan ang Anthropic ng `agent-framework`; kapag tahasang pinili ang `semantic-kernel` kasama ang Anthropic, nagkakaroon ng error sa configuration. Nagdudulot ng error ang mga di-wastong value habang sinisimulan ang translator na gumagamit ng provider, sa halip na tahimik na bumalik sa default. Subaybayan ang rollout at iulat ang mga hadlang sa [isyu sa GitHub #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

Gamitin ang Azure OpenAI kapag naka-deploy ang modelo mo sa Azure AI Foundry o Azure OpenAI Service.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Ginagamit sa pagsusuri ng koneksyon ang endpoint, API key, bersyon ng API, at pangalan ng deployment bago magsimula ang pagsasalin.

## OpenAI

Gamitin ang OpenAI kapag direktang tumatawag sa OpenAI API.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` kinakailangan dahil kailangang tukuyin ng translator ang chat model na gagamitin sa mga API call.

Iwanang `OPENAI_ORG_ID` at `OPENAI_BASE_URL` hindi nakatakda para sa default na setup. Magdagdag lang ng organization ID kung kailangan ito ng account mo, o base URL kung gumagamit ka lang ng custom endpoint. Huwag kopyahin ang mga placeholder value para sa mga opsyonal na setting.

## Anthropic Claude

Gamitin ang Anthropic kapag direktang tumatawag sa Claude API. Gumawa ng [Anthropic API key](https://platform.claude.com/docs/en/get-started) at pumili ng sinusuportahang [Claude model ID](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` at `ANTHROPIC_MODEL` ay kailangan. Hindi mo kailangang itakda ang `CO_OP_TRANSLATOR_MODEL_CLIENT`; ang Agent Framework ang default na backend.

Iwanang `ANTHROPIC_BASE_URL` hindi nakatakda para sa Anthropic API. Itakda lang ito kapag gumagamit ng custom endpoint.

`ANTHROPIC_MAX_TOKENS` nakatakda bilang default sa `8192`, kaya may natitirang puwang para sa mga script na siksik sa token gaya ng Meitei Mayek. Bawasan ito kung nililimitahan ng modelo mo o ng endpoint na compatible sa Anthropic ang output nang mas mababa roon.

## Azure AI Vision

Bilang default, ginagamit ng pagsasalin ng larawan ang [GPT-6.1 Terra sa Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Ginagamit nito ang Terra chat deployment o, kung ibang text model ang gagamitin, ang deployment na pinangalanang `gpt-6.1-terra`. Itakda ang `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` para sa custom na deployment. Hindi binabago ng magkakahiwalay na OCR key ang default.

Para gumamit ng hiwalay na OCR, i-configure ang Document Intelligence Read kasabay ng kasalukuyan mong text provider (Azure OpenAI, OpenAI o Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

Nangangailangan ang legacy provider ng `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. Ihihinto ng Microsoft ang Image Analysis 4.0 sa **Setyembre 25, 2028**. [Suriin ang mga hakbang sa paglipat](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Kung pinili ang pagsasalin ng larawan kasama ng `-img`, `images=True`, o kung walang filter ng content-type, vine-validate ng tool ang configuration ng Vision bago magsimula ang pagsasalin.

## Maramihang hanay ng mga kredensyal

Sinusuportahan ng layer ng configuration ang maraming hanay ng mga kredensyal sa pamamagitan ng pagdaragdag ng parehong index bilang suffix sa mga variable:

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

Dapat kumpleto ang bawat hanay. Pumipili ang pagsusuri sa kalusugan ng gumaganang hanay bago magpatuloy ang pagsasalin.

Sinusuportahan ng OpenAI at Anthropic ang parehong convention ng suffix. Panatilihin ang lahat ng variable sa isang hanay ng mga kredensyal sa parehong suffix, kasama ang mga opsyonal na value gaya ng `OPENAI_BASE_URL_1` o `ANTHROPIC_BASE_URL_1`.

## Mga kinakailangan ng command

| Command o API | Kailangan ng LLM | Kailangan ng Vision | Mga tala |
| --- | --- | --- | --- |
| `translate -md` | Oo | Hindi | Markdown lang ang isinasalin. |
| `translate -nb` | Oo | Hindi | Mga notebook lang ang isinasalin. |
| `translate -img` | Oo | Oo | Mga larawan lang ang isinasalin. |
| `translate` nang walang mga flag ng uri | Oo | Oo | Kasama sa default na mode ang Markdown, mga notebook, at mga larawan. |
| `evaluate` | Oo | Hindi | Gumagamit ng pagsusuri ng LLM maliban kung pinili ang `--fast` . |
| `migrate-links` | Hindi | Hindi | Isinasagawa ang lokal na paglipat ng link nang hindi tumatawag sa provider. |
| `co-op-review` | Hindi | Hindi | Isinasagawa ang mga deterministic na pagsusuri sa istruktura ng pagsasalin, pagiging napapanahon, Markdown, notebook, at mga lokal na link. |
| `run_translation(markdown=True)` | Oo | Hindi | Programatikong pagsasalin ng Markdown. |
| `run_translation(images=True)` | Oo | Oo | Programatikong pagsasalin ng larawan. |
| `run_review(...)` | Hindi | Hindi | Programatikong deterministic na pagsusuri. |

## Mga direktoryo ng output

Default na output ng pagsasalin ng text:

```text
translations/<language-code>/<source-relative-path>
```

Default na output ng isinaling larawan:

```text
translated_images/<language-code>/<source-relative-path>
```

Maaaring palitan ng Python API ang mga direktoryong ito gamit ang `translations_dir` at `image_dir`.
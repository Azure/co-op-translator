# Konfiguration

Co-op Translator kræver én udbyder af sprogmodeller. Billedoversættelse kræver også en [billedudbyder](#azure-ai-vision).

Konfigurationen læses fra miljøvariabler. For lokale projekter skal du placere dem i en `.env` fil i projektets rodmappe.

Se [Azure AI-konfiguration](azure-ai-setup.md).

## Lokal runtime-konfiguration

Brug et virtuelt miljø, før du kører CLI'en lokalt. Co-op Translator understøtter Python 3.11 til og med 3.14.

Til normal brug af CLI'en skal du installere den udgivne pakke i et virtuelt miljø:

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

### Udvikling af repository

Når du udvikler i repositoryet, skal du i stedet installere afhængigheder fra projektets rodmappe:

```bash
poetry install
poetry run translate --help
```

Når CLI'en er tilgængelig, skal du konfigurere én udbyder af sprogmodeller i `.env`.

## Valg af udbyder

Værktøjet registrerer automatisk udbydere i denne rækkefølge:

1. Azure OpenAI
2. OpenAI
3. Anthropic

Oversættelse kræver udbyderens legitimationsoplysninger, undtagen ved forhåndsvisninger som `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`, og `run_review` er deterministiske vedligeholdelseshandlinger, som ikke kræver udbyderens legitimationsoplysninger.

## Backend til modelklient

Fra og med Co-op Translator 0.22.0 bruger Azure OpenAI, OpenAI og Anthropic Microsoft Agent Framework som standard. Der kræves ingen backendindstilling ved normal brug.

Semantic Kernel er fortsat midlertidigt tilgængelig af hensyn til kompatibilitet. Hvis du vil vælge den eksplicit, skal du angive:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Brug af Semantic Kernel udløser en advarsel om udfasning. Det er planen at flytte Semantic Kernel til en valgfri afhængighed i 0.23.0 og fjerne integrationen i 0.24.0, afhængigt af kompatibilitetsresultater og brugerfeedback. Anthropic kræver `agent-framework`; eksplicit valg af `semantic-kernel` med Anthropic medfører en konfigurationsfejl. Ugyldige værdier medfører en fejl under initialiseringen af den udbyderbaserede oversætter i stedet for at falde tilbage uden varsel. Følg udrulningen, og rapportér eventuelle blokeringer i [GitHub-problem #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

Brug Azure OpenAI, når din model er udrullet i Azure AI Foundry eller Azure OpenAI Service.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Forbindelsestjekket bruger endpointet, API-nøglen, API-versionen og udrulningsnavnet, før oversættelsen begynder.

## OpenAI

Brug OpenAI, når du kalder OpenAI API direkte.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` er påkrævet, fordi oversætteren skal have en eksplicit chatmodel til API-kald.

Lad `OPENAI_ORG_ID` og `OPENAI_BASE_URL` være uindstillet for standardkonfigurationen. Tilføj kun et organisations-id, hvis din konto kræver det, eller en basis-URL, hvis du bruger et brugerdefineret endpoint. Kopiér ikke pladsholderværdier for valgfrie indstillinger.

## Anthropic Claude

Brug Anthropic, når du kalder Claude API direkte. Opret en [Anthropic API-nøgle](https://platform.claude.com/docs/en/get-started) og vælg et understøttet [Claude-model-id](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` og `ANTHROPIC_MODEL` er påkrævet. Du behøver ikke at indstille `CO_OP_TRANSLATOR_MODEL_CLIENT`; Agent Framework er standardbackend.

Lad `ANTHROPIC_BASE_URL` være uindstillet for Anthropic API. Indstil den kun, hvis du bruger et brugerdefineret endpoint.

`ANTHROPIC_MAX_TOKENS` har som standard værdien `8192`, hvilket giver plads til scripts med høj token-tæthed, såsom Meitei Mayek. Sænk værdien, hvis din model eller dit Anthropic-kompatible endpoint begrænser output til mindre end dette.

## Azure AI Vision

Billedoversættelse bruger som standard [GPT-6.1 Terra på Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Den bruger Terra-chatudrulningen eller, hvis der bruges en anden tekstmodel, udrulningen med navnet `gpt-6.1-terra`. Angiv `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` for en brugerdefineret udrulning. Separate OCR-nøgler ændrer ikke standarden.

Hvis du vil bruge separat OCR, skal du konfigurere Document Intelligence Read sammen med din eksisterende tekstudbyder (Azure OpenAI, OpenAI eller Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

Den ældre udbyder kræver `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. Microsoft udfaser Image Analysis 4.0 den **25. september 2028**. [Se trinnene til migrering](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Hvis billedoversættelse vælges sammen med `-img`, `images=True`, eller uden et filter for indholdstype, validerer værktøjet Vision-konfigurationen, før oversættelsen begynder.

## Flere sæt legitimationsoplysninger

Konfigurationslaget understøtter flere sæt legitimationsoplysninger ved at tilføje samme indeks som suffiks til variablerne:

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

Hvert sæt skal være komplet. Sundhedstjekket vælger et fungerende sæt, før oversættelsen fortsætter.

OpenAI og Anthropic understøtter den samme suffikskonvention. Sørg for, at alle variabler i et sæt legitimationsoplysninger har samme suffiks, herunder valgfrie værdier som `OPENAI_BASE_URL_1` eller `ANTHROPIC_BASE_URL_1`.

## Krav til kommandoer

| Kommando eller API | LLM påkrævet | Vision påkrævet | Bemærkninger |
| --- | --- | --- | --- |
| `translate -md` | Ja | Nej | Oversætter kun Markdown. |
| `translate -nb` | Ja | Nej | Oversætter kun notebooks. |
| `translate -img` | Ja | Ja | Oversætter kun billeder. |
| `translate` uden typeflag | Ja | Ja | Standardtilstanden omfatter Markdown, notebooks og billeder. |
| `evaluate` | Ja | Nej | Bruger LLM-evaluering, medmindre `--fast` er valgt. |
| `migrate-links` | Nej | Nej | Udfører lokal linkmigrering uden kald til udbyderen. |
| `co-op-review` | Nej | Nej | Kører deterministiske kontroller af oversættelsesstruktur, aktualitet, Markdown, notebooks og lokale links. |
| `run_translation(markdown=True)` | Ja | Nej | Programmatisk Markdown-oversættelse. |
| `run_translation(images=True)` | Ja | Ja | Programmatisk billedoversættelse. |
| `run_review(...)` | Nej | Nej | Programmatisk deterministisk gennemgang. |

## Outputmapper

Standardoutput for tekstoversættelse:

```text
translations/<language-code>/<source-relative-path>
```

Standardoutput for oversatte billeder:

```text
translated_images/<language-code>/<source-relative-path>
```

Python-API'en kan tilsidesætte disse mapper med `translations_dir` og `image_dir`.
# Konfiguration

Co-op Translator kräver en leverantör av språkmodeller. Bildöversättning kräver även en [bildleverantör](#azure-ai-vision).

Konfigurationen läses från miljövariabler. För lokala projekt placerar du dem i en `.env` fil i projektets rotkatalog.

Information om hur du konfigurerar Azure-resurser finns i [Konfiguration av Azure AI](azure-ai-setup.md).

## Konfiguration av lokal körmiljö

Använd en virtuell miljö innan du kör CLI lokalt. Co-op Translator stöder Python 3.11 till och med 3.14.

För normal användning av CLI installerar du det publicerade paketet i en virtuell miljö:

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

### Utveckling av kodförrådet

För utveckling av kodförrådet installerar du i stället beroendena från projektets rotkatalog:

```bash
poetry install
poetry run translate --help
```

När CLI är tillgängligt konfigurerar du en leverantör av språkmodeller i `.env`.

## Val av leverantör

Verktyget identifierar automatiskt leverantörer i följande ordning:

1. Azure OpenAI
2. OpenAI
3. Anthropic

Översättning kräver autentiseringsuppgifter för leverantören, förutom för förhandsgranskningar som `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`, och `run_review` är deterministiska underhållsåtgärder som inte kräver autentiseringsuppgifter för leverantören.

## Backend för modellklient

Från och med Co-op Translator 0.22.0 använder Azure OpenAI, OpenAI och Anthropic Microsoft Agent Framework som standard. Ingen backendinställning krävs för normal användning.

Semantic Kernel är tillfälligt fortfarande tillgängligt för kompatibilitet. Om du vill välja det uttryckligen anger du:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Användning av Semantic Kernel ger en varning om att stödet är på väg att tas bort. Paketet planeras flytta Semantic Kernel till ett valfritt beroende i 0.23.0 och ta bort integreringen i 0.24.0, beroende på kompatibilitetsresultat och användarfeedback. Anthropic kräver `agent-framework`; om du uttryckligen väljer `semantic-kernel` med Anthropic uppstår ett konfigurationsfel. Ogiltiga värden orsakar ett fel när en översättare med leverantörsstöd initieras, i stället för att tyst falla tillbaka. Följ utrullningen och rapportera hinder i [GitHub-ärende #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

Använd Azure OpenAI när din modell distribueras i Azure AI Foundry eller Azure OpenAI Service.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Anslutningskontrollen använder slutpunkten, API-nyckeln, API-versionen och distributionsnamnet innan översättningen börjar.

## OpenAI

Använd OpenAI när du anropar OpenAI API direkt.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` krävs eftersom översättaren behöver en uttrycklig chattmodell för API-anrop.

Lämna `OPENAI_ORG_ID` och `OPENAI_BASE_URL` utan värden för standardkonfigurationen. Lägg bara till ett organisations-ID om ditt konto behöver ett, eller en bas-URL om du använder en anpassad slutpunkt. Kopiera inte platshållarvärden för valfria inställningar.

## Anthropic Claude

Använd Anthropic när du anropar Claude API direkt. Skapa en [Anthropic API-nyckel](https://platform.claude.com/docs/en/get-started) och välj ett ID för en modell som stöds av [Claude](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` och `ANTHROPIC_MODEL` krävs. Du behöver inte ange `CO_OP_TRANSLATOR_MODEL_CLIENT`; Agent Framework är standardbackend.

Lämna `ANTHROPIC_BASE_URL` utan värde för Anthropic API. Ange den bara när du använder en anpassad slutpunkt.

`ANTHROPIC_MAX_TOKENS` har standardvärdet `8192`, vilket ger utrymme för skript med hög tokenmängd, till exempel Meitei Mayek. Sänk det om din modell eller Anthropic-kompatibla slutpunkt har en lägre gräns för utdata.

## Azure AI Vision

Bildöversättning använder som standard [GPT-6.1 Terra på Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Den använder Terra-chattdistributionen eller, för en annan textmodell, distributionen med namnet `gpt-6.1-terra`. Ange `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` för en anpassad distribution. Separata OCR-nycklar ändrar inte standardinställningen.

För separat OCR konfigurerar du Document Intelligence Read tillsammans med din befintliga textleverantör (Azure OpenAI, OpenAI eller Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

Den äldre leverantören kräver `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. Microsoft kommer att pensionera Image Analysis 4.0 den **25 september 2028**. [Granska migreringsstegen](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Om bildöversättning väljs med `-img`, `images=True`, eller utan filter för innehållstyp, validerar verktyget Vision-konfigurationen innan översättningen börjar.

## Flera uppsättningar autentiseringsuppgifter

Konfigurationslagret stöder flera uppsättningar autentiseringsuppgifter genom att lägga till samma index som suffix i variablerna:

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

Varje uppsättning måste vara komplett. Hälsokontrollen väljer en fungerande uppsättning innan översättningen fortsätter.

OpenAI och Anthropic stöder samma suffixkonvention. Behåll samma suffix för alla variabler i en uppsättning autentiseringsuppgifter, även för valfria värden som `OPENAI_BASE_URL_1` eller `ANTHROPIC_BASE_URL_1`.

## Krav för kommandon

| Kommando eller API | LLM krävs | Vision krävs | Kommentarer |
| --- | --- | --- | --- |
| `translate -md` | Ja | Nej | Översätter endast Markdown. |
| `translate -nb` | Ja | Nej | Översätter endast notebooks. |
| `translate -img` | Ja | Ja | Översätter endast bilder. |
| `translate` utan typflaggor | Ja | Ja | Standardläget omfattar Markdown, notebooks och bilder. |
| `evaluate` | Ja | Nej | Använder LLM-utvärdering om inte `--fast` väljs. |
| `migrate-links` | Nej | Nej | Utför lokal länkmigrering utan anrop till leverantören. |
| `co-op-review` | Nej | Nej | Kör deterministiska kontroller av översättningsstruktur, aktualitet, Markdown, notebooks och lokala länkar. |
| `run_translation(markdown=True)` | Ja | Nej | Programmatisk Markdown-översättning. |
| `run_translation(images=True)` | Ja | Ja | Programmatisk bildöversättning. |
| `run_review(...)` | Nej | Nej | Programmatisk deterministisk granskning. |

## Utdatamappar

Standardplats för utdata från textöversättning:

```text
translations/<language-code>/<source-relative-path>
```

Standardplats för utdata från översatta bilder:

```text
translated_images/<language-code>/<source-relative-path>
```

Python API kan åsidosätta dessa kataloger med `translations_dir` och `image_dir`.
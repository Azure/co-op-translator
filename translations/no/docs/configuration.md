# Konfigurasjon

Co-op Translator krever én leverandør av språkmodeller. Bildeoversettelse krever også en [bildeleverandør](#azure-ai-vision).

Konfigurasjonen leses fra miljøvariabler. For lokale prosjekter plasserer du dem i en `.env` fil i prosjektets rotkatalog.

For oppsett av Azure-ressurser, se [Azure AI-oppsett](azure-ai-setup.md).

## Lokalt kjøretidsoppsett

Bruk et virtuelt miljø før du kjører CLI lokalt. Co-op Translator støtter Python 3.11 til og med 3.14.

Ved vanlig bruk av CLI installerer du den publiserte pakken i et virtuelt miljø:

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

### Utvikling av repositoriet

For utvikling av repositoriet installerer du i stedet avhengighetene fra prosjektets rotkatalog:

```bash
poetry install
poetry run translate --help
```

Når CLI er tilgjengelig, konfigurerer du én leverandør av språkmodeller i `.env`.

## Valg av leverandør

Verktøyet oppdager automatisk leverandører i denne rekkefølgen:

1. Azure OpenAI
2. OpenAI
3. Anthropic

Oversettelse krever tilgangsopplysninger for leverandøren, bortsett fra forhåndsvisninger som `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`, og `run_review` er deterministiske vedlikeholdsoperasjoner og krever ikke tilgangsopplysninger for leverandøren.

## Modellklientens backend

Fra og med Co-op Translator 0.22.0 bruker Azure OpenAI, OpenAI og Anthropic Microsoft Agent Framework som standard. Ingen backend-innstilling er nødvendig ved vanlig bruk.

Semantic Kernel er fortsatt midlertidig tilgjengelig av hensyn til kompatibilitet. Hvis du vil velge det eksplisitt, angir du:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Bruk av Semantic Kernel utløser en advarsel om avvikling. Det er planlagt å flytte Semantic Kernel til en valgfri avhengighet i 0.23.0 og fjerne integrasjonen i 0.24.0, avhengig av kompatibilitetsresultater og tilbakemeldinger fra brukerne. Anthropic krever `agent-framework`; hvis du eksplisitt velger `semantic-kernel` med Anthropic, oppstår en konfigurasjonsfeil. Ugyldige verdier fører til feil under initialiseringen av den leverandørbaserte oversetteren i stedet for å falle tilbake uten varsel. Følg utrullingen og rapporter hindringer i [GitHub-saken #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

Bruk Azure OpenAI når modellen er distribuert i Azure AI Foundry eller Azure OpenAI Service.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Tilkoblingskontrollen bruker endepunktet, API-nøkkelen, API-versjonen og distribusjonsnavnet før oversettelsen starter.

## OpenAI

Bruk OpenAI når du kaller OpenAI API direkte.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` er påkrevd fordi oversetteren trenger en eksplisitt chatmodell for API-kall.

La `OPENAI_ORG_ID` og `OPENAI_BASE_URL` stå tomme for standardoppsettet. Legg bare til en organisasjons-ID hvis kontoen din trenger det, eller en basis-URL bare hvis du bruker et egendefinert endepunkt. Ikke kopier plassholderverdier for valgfrie innstillinger.

## Anthropic Claude

Bruk Anthropic når du kaller Claude API direkte. Opprett en [Anthropic API-nøkkel](https://platform.claude.com/docs/en/get-started) og velg en støttet [Claude-modell-ID](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` og `ANTHROPIC_MODEL` er påkrevd. Du trenger ikke å angi `CO_OP_TRANSLATOR_MODEL_CLIENT`; Agent Framework er standardbackend.

La `ANTHROPIC_BASE_URL` stå tom for Anthropic API. Angi den bare når du bruker et egendefinert endepunkt.

`ANTHROPIC_MAX_TOKENS` er standard `8192`, noe som gir plass til skript med høy tegnmengde, som Meitei Mayek. Senk verdien hvis modellen eller det Anthropic-kompatible endepunktet har en utdata-grense under dette.

## Azure AI Vision

Bildeoversettelse bruker som standard [GPT-6.1 Terra på Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Den bruker Terra-chatdistribusjonen eller, for en annen tekstmodell, distribusjonen som heter `gpt-6.1-terra`. Angi `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` for en egendefinert distribusjon. Separate OCR-nøkler endrer ikke standarden.

For separat OCR konfigurerer du Document Intelligence Read sammen med den eksisterende tekstleverandøren (Azure OpenAI, OpenAI eller Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

Den eldre leverandøren krever `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. Microsoft avvikler Image Analysis 4.0 den **25. september 2028**. [Se gjennom migreringstrinnene](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Hvis bildeoversettelse velges med `-img`, `images=True`, eller uten filter for innholdstype, validerer verktøyet Vision-konfigurasjonen før oversettelsen starter.

## Flere sett med tilgangsopplysninger

Konfigurasjonslaget støtter flere sett med tilgangsopplysninger ved å legge til samme indeks som suffiks på variablene:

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

Hvert sett må være komplett. Helsetilstandskontrollen velger et fungerende sett før oversettelsen fortsetter.

OpenAI og Anthropic støtter samme suffikskonvensjon. Sørg for at alle variablene i et sett med tilgangsopplysninger har samme suffiks, inkludert valgfrie verdier som `OPENAI_BASE_URL_1` eller `ANTHROPIC_BASE_URL_1`.

## Krav til kommandoer

| Kommando eller API | LLM nødvendig | Vision nødvendig | Merknader |
| --- | --- | --- | --- |
| `translate -md` | Ja | Nei | Oversetter bare Markdown. |
| `translate -nb` | Ja | Nei | Oversetter bare notatbøker. |
| `translate -img` | Ja | Ja | Oversetter bare bilder. |
| `translate` uten typeflagg | Ja | Ja | Standardmodus inkluderer Markdown, notatbøker og bilder. |
| `evaluate` | Ja | Nei | Bruker LLM-evaluering med mindre `--fast` er valgt. |
| `migrate-links` | Nei | Nei | Utfører lokal lenkemigrering uten leverandørkall. |
| `co-op-review` | Nei | Nei | Kjører deterministiske kontroller av oversettelsesstruktur, aktualitet, Markdown, notatbøker og lokale lenker. |
| `run_translation(markdown=True)` | Ja | Nei | Programmatisk Markdown-oversettelse. |
| `run_translation(images=True)` | Ja | Ja | Programmatisk bildeoversettelse. |
| `run_review(...)` | Nei | Nei | Programmatisk deterministisk gjennomgang. |

## Utdatamapper

Standardutdata for tekstoversettelse:

```text
translations/<language-code>/<source-relative-path>
```

Standardutdata for oversatte bilder:

```text
translated_images/<language-code>/<source-relative-path>
```

Python-API-et kan overstyre disse mappene med `translations_dir` og `image_dir`.
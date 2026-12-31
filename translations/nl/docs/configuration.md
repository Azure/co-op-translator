# Configuratie

Co-op Translator vereist één provider voor taalmodellen. Voor afbeeldingsvertaling is ook een [provider voor afbeeldingen](#azure-ai-vision).

De configuratie wordt ingelezen uit omgevingsvariabelen. Plaats ze voor lokale projecten in een `.env` bestand in de hoofdmap van het project.

Zie voor het instellen van Azure-resources [Azure AI instellen](azure-ai-setup.md).

## Lokale runtime instellen

Gebruik een virtuele omgeving voordat je de CLI lokaal uitvoert. Co-op Translator ondersteunt Python 3.11 tot en met 3.14.

Installeer voor normaal gebruik van de CLI het gepubliceerde pakket in een virtuele omgeving:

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

### Ontwikkeling van de repository

Installeer voor ontwikkeling van de repository in plaats daarvan de afhankelijkheden vanuit de hoofdmap van het project:

```bash
poetry install
poetry run translate --help
```

Configureer, zodra de CLI beschikbaar is, één provider voor taalmodellen in `.env`.

## Providerselectie

De tool detecteert providers automatisch in deze volgorde:

1. Azure OpenAI
2. OpenAI
3. Anthropic

Voor vertaling zijn inloggegevens van de provider vereist, behalve voor voorbeelden zoals `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`, en `run_review` zijn deterministische onderhoudsbewerkingen waarvoor geen inloggegevens van de provider nodig zijn.

## Backend voor modelclients

Vanaf Co-op Translator 0.22.0 gebruiken Azure OpenAI, OpenAI en Anthropic standaard Microsoft Agent Framework. Voor normaal gebruik is geen backendinstelling nodig.

Semantic Kernel blijft tijdelijk beschikbaar voor compatibiliteit. Stel dit expliciet in om het te selecteren:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Als je Semantic Kernel gebruikt, wordt een waarschuwing voor veroudering weergegeven. Het pakket is van plan Semantic Kernel in 0.23.0 naar een optionele afhankelijkheid te verplaatsen en de integratie in 0.24.0 te verwijderen, afhankelijk van compatibiliteitsresultaten en feedback van gebruikers. Anthropic vereist `agent-framework`; expliciet `semantic-kernel` selecteren met Anthropic leidt tot een configuratiefout. Ongeldige waarden leiden tot een fout tijdens de initialisatie van de providergebonden vertaler, in plaats van stilzwijgend terug te vallen op een andere optie. Volg de uitrol en meld belemmeringen in [GitHub-issue #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

Gebruik Azure OpenAI wanneer je model is geïmplementeerd in Azure AI Foundry of Azure OpenAI Service.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Voordat de vertaling begint, controleert de verbindingscontrole het eindpunt, de API-sleutel, de API-versie en de implementatienaam.

## OpenAI

Gebruik OpenAI wanneer je de OpenAI-API rechtstreeks aanroept.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` is vereist omdat de vertaler een expliciet chatmodel nodig heeft voor API-aanroepen.

Laat `OPENAI_ORG_ID` en `OPENAI_BASE_URL` ongedefinieerd voor de standaardinstelling. Voeg alleen een organisatie-ID toe als je account er een nodig heeft, of een basis-URL als je een aangepast eindpunt gebruikt. Kopieer geen tijdelijke waarden voor optionele instellingen.

## Anthropic Claude

Gebruik Anthropic wanneer je de Claude-API rechtstreeks aanroept. Maak een [Anthropic API-sleutel](https://platform.claude.com/docs/en/get-started) en kies een ondersteunde [Claude-model-ID](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` en `ANTHROPIC_MODEL` zijn vereist. Je hoeft `CO_OP_TRANSLATOR_MODEL_CLIENT`niet in te stellen; Agent Framework is de standaardbackend.

Laat `ANTHROPIC_BASE_URL` ongedefinieerd voor de Anthropic-API. Stel dit alleen in wanneer je een aangepast eindpunt gebruikt.

`ANTHROPIC_MAX_TOKENS` is standaard ingesteld op `8192`, zodat er ruimte overblijft voor scripts met een hoge tokendichtheid, zoals Meitei Mayek. Verlaag deze waarde als je model of Anthropic-compatibele eindpunt een lagere uitvoerlimiet heeft.

## Azure AI Vision

Afbeeldingsvertaling gebruikt standaard [GPT-6.1 Terra op Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Hiervoor wordt de Terra-chatimplementatie gebruikt, of, bij een ander tekstmodel, de implementatie met de naam `gpt-6.1-terra`. Stel `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` in voor een aangepaste implementatie. Aparte OCR-sleutels veranderen de standaardinstelling niet.

Configureer voor afzonderlijke OCR Document Intelligence Read naast je bestaande tekstprovider (Azure OpenAI, OpenAI of Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

De verouderde provider vereist `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. Microsoft beëindigt Image Analysis 4.0 op **25 september 2028**. [Bekijk de migratiestappen](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Als afbeeldingsvertaling is geselecteerd met `-img`, `images=True`, of zonder filter voor inhoudstypen, controleert de tool de Vision-configuratie voordat de vertaling begint.

## Meerdere sets inloggegevens

De configuratielaag ondersteunt meerdere sets inloggegevens door variabelen van hetzelfde indexnummer te voorzien als achtervoegsel:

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

Elke set moet volledig zijn. De statuscontrole selecteert een werkende set voordat de verwerking verdergaat.

OpenAI en Anthropic ondersteunen dezelfde achtervoegselconventie. Gebruik voor alle variabelen in een set inloggegevens hetzelfde achtervoegsel, ook voor optionele waarden zoals `OPENAI_BASE_URL_1` of `ANTHROPIC_BASE_URL_1`.

## Vereisten voor opdrachten

| Opdracht of API | LLM vereist | Vision vereist | Opmerkingen |
| --- | --- | --- | --- |
| `translate -md` | Ja | Nee | Vertaalt alleen Markdown. |
| `translate -nb` | Ja | Nee | Vertaalt alleen notebooks. |
| `translate -img` | Ja | Ja | Vertaalt alleen afbeeldingen. |
| `translate` zonder typeopties | Ja | Ja | De standaardmodus omvat Markdown, notebooks en afbeeldingen. |
| `evaluate` | Ja | Nee | Gebruikt LLM-evaluatie, tenzij `--fast` is geselecteerd. |
| `migrate-links` | Nee | Nee | Voert lokale linkmigratie uit zonder provideraanroepen. |
| `co-op-review` | Nee | Nee | Voert deterministische controles uit op vertaalstructuur, actualiteit, Markdown, notebooks en lokale links. |
| `run_translation(markdown=True)` | Ja | Nee | Programmatische Markdown-vertaling. |
| `run_translation(images=True)` | Ja | Ja | Programmatische afbeeldingsvertaling. |
| `run_review(...)` | Nee | Nee | Programmatische deterministische controle. |

## Uitvoermappen

Standaarduitvoer voor tekstvertalingen:

```text
translations/<language-code>/<source-relative-path>
```

Standaarduitvoer voor vertaalde afbeeldingen:

```text
translated_images/<language-code>/<source-relative-path>
```

De Python-API kan deze mappen overschrijven met `translations_dir` en `image_dir`.
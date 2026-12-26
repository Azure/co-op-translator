# MCP-server

Co-op Translator innehåller en Model Context Protocol-server för agenter, redigerare och MCP-kompatibla klienter.

I standardkonfigurationen för lokal användning behöver användarna inte hålla en separat server igång manuellt. De konfigurerar sin MCP-klient, och klienten startar `co-op-translator-mcp` automatiskt via `stdio` när den behöver Co-op Translator-verktyg.

Om du väljer mellan CLI, Python API och MCP kan du börja med [Välj arbetsflöde](workflows.md).

Använd MCP när en agent eller redigerare ska anropa Co-op Translator direkt:

| Användarmål | MCP-verktyg |
| --- | --- |
| Översätta ett Markdown-dokument, en notebook eller en bild | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| Översätta Markdown- eller notebook-innehåll med värdagentens modell | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Skriva om länkar i översatt Markdown eller en översatt notebook efter att sökvägen för utdata har valts | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Översätta ett helt kodförråd, som med CLI | `run_translation`, `translate_project` |
| Granska översatt utdata utan LLM-autentiseringsuppgifter | `run_review` |
| Granska funktioner och miljöstatus | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

MCP-servern omsluter samma publika Python API som dokumenteras i [Python API](api.md). Verktyg som använder leverantörer använder samma konfigurerade leverantörer som CLI och Python API. Agentassisterade verktyg förbereder textsegment som MCP-värdagenten översätter och använder sedan Co-op Translator för att återskapa den slutliga Markdown-filen eller notebooken.

## Steg 1: Installera och konfigurera Co-op Translator

Installera Co-op Translator i den Python-miljö som MCP-klienten ska använda:

```bash
pip install co-op-translator
```

För lokal utveckling från det här kodförrådet installerar du paketet i redigerbart läge:

```bash
pip install -e .
```

Välj vilket översättningsläge MCP-klienten ska använda:

| Läge | Används för | Autentiseringsuppgifter |
| --- | --- | --- |
| Leverantörsbaserat | Co-op Translator anropar `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`eller `run_translation`. | Översättning kräver Azure OpenAI, OpenAI eller Anthropic. Bildöversättning kräver även en bildleverantör. |
| Agentassisterat | MCP-värdagenten översätter textsegment som returneras av `start_markdown_agent_translation` eller `start_notebook_agent_translation`. | Det krävs inga autentiseringsuppgifter för LLM-leverantörer i Co-op Translator för Markdown- eller notebook-segment. Bildöversättning stöds ännu inte i agentassisterat läge. |

Om du börjar med att översätta Markdown eller notebooks i en agent, till exempel Codex eller Claude Code, bör du börja med agentassisterat läge. Använd leverantörsbaserat läge när du vill att Co-op Translator ska anropa dina konfigurerade leverantörer, när du översätter bilder eller när du översätter på kodförrådsnivå, som med CLI.

Konfigurera en leverantör för leverantörsbaserade arbetsflöden:

```bash
# Azure OpenAI
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# Or OpenAI
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"

# Or Anthropic
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

Bilder använder som standard [GPT-6.1 Terra på Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Om du vill använda separat OCR konfigurerar du Document Intelligence Read så här.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! obs
    Agentassisterat läge omfattar för närvarande Markdown och Markdown-celler i notebooks. Bildöversättning använder fortfarande den leverantörsbaserade bildhanteringen med den valda bildleverantören.

## Steg 2: Konfigurera MCP-klienten

För den vanliga lokala `stdio` konfigurationen lägger du till Co-op Translator i MCP-klientens konfiguration. Klienten startar och stoppar processen automatiskt.

Konfiguration för installerat paket:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "co-op-translator-mcp",
      "args": []
    }
  }
}
```

Konfiguration för källkodskopia i Windows:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "C:\\Users\\you\\dev\\co-op-translator\\.venv\\Scripts\\python.exe",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "C:\\Users\\you\\dev\\co-op-translator"
    }
  }
}
```

Konfiguration för källkodskopia i macOS eller Linux:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "/Users/you/dev/co-op-translator/.venv/bin/python",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "/Users/you/dev/co-op-translator"
    }
  }
}
```

När du har ändrat MCP-klientens konfiguration startar du om eller läser in klienten på nytt så att den kan hitta den nya servern.

## Steg 3: Verifiera servern i klienten

Be MCP-klienten att lista tillgängliga verktyg eller anropa först någon av de skrivskyddade hjälpfunktionerna:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

Bra första kontroller:

| Verktyg | Vad du ska kontrollera |
| --- | --- |
| `get_api_overview` | Bekräftar att servern går att nå och visar tillgängliga arbetsflöden. |
| `list_supported_languages` | Bekräftar att språkdata som ingår i paketet kan läsas in. |
| `get_configuration_status` | Bekräftar att LLM- och Vision-leverantörer är tillgängliga utan att visa hemliga värden. |

## Steg 4: Välj ett arbetsflöde

### Översätt enskilda filer eller dokument

Använd innehållsverktyg med leverantörsstöd när MCP-klienten redan har dokumentinnehållet eller en sökväg till en bild och Co-op Translator ska anropa de konfigurerade översättningsleverantörerna.

För Markdown:

1. Anropa `translate_markdown_content` med `document`, `language_code`och eventuellt `source_path`.
2. Om det översatta resultatet ska skrivas till en utmatningslayout för Co-op Translator anropar du `rewrite_markdown_paths`.
3. Låt klienten skriva eller returnera det slutliga `content`.

För notebooks:

1. Anropa `translate_notebook_content` med notebook-JSON och `language_code`.
2. Anropa `rewrite_notebook_paths` om länkar i den översatta notebooken behöver justeras för en målsökväg.
3. Skriv eller returnera den slutliga notebook-JSON-filen.

För bilder:

1. Anropa `translate_image_content` med `image_path`, `language_code`och eventuellt `root_dir` eller `fast_mode`.
2. Läs det returnerade `data_base64` och `mime_type`.
3. Om `output_path` anges sparas den översatta bilden även på den sökvägen.

Innehållsverktygen utför inte projektsökning, uppdaterar inte metadata, lägger inte till ansvarsfriskrivningar och skriver inte automatiskt om sökvägar. Om du vill att värdagenten ska översätta Markdown- eller notebook-segment utan autentiseringsuppgifter för LLM-leverantörer i Co-op Translator använder du det agentassisterade arbetsflödet nedan.

### Översätt med värdagentens modell

Använd agentassisterade verktyg när du vill att MCP-värdagenten, till exempel en kodningsassistent, ska skapa den översatta texten i stället för att konfigurera en LLM-leverantör för Co-op Translator.

I en chattbaserad MCP-klient behöver du vanligtvis inte skriva verktygs-JSON själv. Be agenten att använda det agentassisterade arbetsflödet:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

För notebooks använder du samma mönster:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

Om MCP-klienten har stöd för serverprompter använder du `agent_assisted_markdown_translation_prompt` så att klienten kan läsa in samma arbetsflödesinstruktioner.

För Markdown:

1. Anropa `start_markdown_agent_translation` med `document`, `language_code`och eventuellt `source_path`.
2. Översätt varje returnerat segment i värdagenten genom att följa segmentets `prompt`.
3. Anropa `finish_markdown_agent_translation` med det ursprungliga `job` och de översatta segmenten med `chunk_id` och `translated_text`.
4. Om innehållet ska skrivas till en översatt målsökväg anropar du `rewrite_markdown_paths`.

För notebooks:

1. Anropa `start_notebook_agent_translation` med notebook-JSON och `language_code`.
2. Översätt varje returnerat segment i värdagenten.
3. Anropa `finish_notebook_agent_translation` med det ursprungliga `job` och de översatta segmenten.
4. Anropa `rewrite_notebook_paths` om länkar i den översatta notebooken behöver justeras för målsökvägen.

Agentassisterade verktyg anropar inte den konfigurerade LLM-leverantören från Co-op Translator. Värdagenten ansvarar för att översätta de returnerade segmenten. Co-op Translator hanterar uppdelning av Markdown i segment, bevarande av platshållare, återskapande av frontmatter, ersättning av notebook-celler och normalisering efter översättningen.

### Översätt ett helt kodförråd

Använd `run_translation` när användaren vill att Co-op Translator ska fungera som `translate` CLI.

Översättning av kodförråd använder som standard `dry_run=true` så att en agent kan granska omfattningen innan filer ändras:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

Resultatet `run_translation` innehåller en `events` matris med versionshanterade
`co-op.translation.event.v1` förloppshändelser. MCP-klienter bör använda fält som
såsom `type`, `stage_key`, `completed`, `total`och `current_path` i stället för att
tolka infångad konsoltext. Skicka `json_events_path` för att även skriva dessa händelser
till en NDJSON-fil.

För att tillåta skrivningar måste anroparen ange både `dry_run=false` och `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` visas som ett kompatibilitetsalias för `run_translation`.

### Granska översatt utdata

Använd `run_review` för deterministiska kontroller som inte kräver LLM- eller Vision-autentiseringsuppgifter:

!!! obs "Beta"
    MCP exponerar betaversionen av `run_review` API. Det är säkert att använda för skrivskyddade granskningsarbetsflöden, men granskningskontroller och problemsscheman kan komma att ändras.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

Resultatet innehåller infångad textutdata och, när det finns tillgängligt, en strukturerad granskningssammanfattning.

## Manuella serverkörningar

Manuella körningar används främst för felsökning eller för transporter som fungerar som långlivade servrar.

Felsök standardservern för stdio:

```bash
co-op-translator-mcp
```

Kör från en källkodskopia:

```bash
python -m co_op_translator.mcp.server
```

Kör en långlivad HTTP- eller SSE-server:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

För lokala integreringar med redigerare och agenter bör du föredra den klienthanterade `stdio` konfigurationen i steg 2.

## Verktyg

| Verktyg | Syfte | Skriver filer |
| --- | --- | --- |
| `translate_markdown_content` | Översätt en Markdown-sträng. | Nej |
| `translate_notebook_content` | Översätt Markdown-celler i notebook-JSON. | Nej |
| `translate_image_content` | Översätt text i en bild och returnera bilddata i base64-format. | Valfritt, endast när `output_path` anges |
| `start_markdown_agent_translation` | Förbered Markdown-segment för översättning av värdagenten utan autentiseringsuppgifter för LLM-leverantörer i Co-op Translator. | Nej |
| `finish_markdown_agent_translation` | Återskapa Markdown från segment som översatts av värdagenten. | Nej |
| `start_notebook_agent_translation` | Förbered segment från Markdown-celler i notebooks för översättning av värdagenten. | Nej |
| `finish_notebook_agent_translation` | Återskapa notebook-JSON från segment som översatts av värdagenten. | Nej |
| `rewrite_markdown_paths` | Skriv om sökvägar i Markdown-innehåll och frontmatter för en översatt målsökväg. | Nej |
| `rewrite_notebook_paths` | Skriv om sökvägar i Markdown-celler i notebooks. | Nej |
| `run_translation` | Kör översättning på projektnivå, som med CLI. | Ja, när `dry_run=false` och `confirm_write=true` |
| `translate_project` | Kompatibilitetsalias för `run_translation`. | Ja, när `dry_run=false` och `confirm_write=true` |
| `run_review` | Kör deterministiska granskningskontroller. | Nej |
| `get_configuration_status` | Rapportera konfigurerade LLM- och Vision-leverantörer utan att visa hemligheter. | Nej |
| `list_supported_languages` | Visa koder för språk som stöds som målspråk. | Nej |
| `get_api_overview` | Beskriv tillgängliga MCP-arbetsflöden och verktyg. | Nej |

## Resurser

| Resurs-URI | Syfte |
| --- | --- |
| `co-op://api` | JSON-översikt över arbetsflöden och verktyg. |
| `co-op://supported-languages` | JSON-lista över språk som stöds. |
| `co-op://configuration` | JSON-sammanfattning av tillgängliga leverantörer utan hemligheter. |

## Prompter

| Prompt | Syfte |
| --- | --- |
| `translate_markdown_document_prompt` | Vägled en MCP-klient genom innehållsöversättning och valfri omskrivning av sökvägar. |
| `agent_assisted_markdown_translation_prompt` | Vägled en MCP-klient genom Markdown-översättning med värdagenten utan autentiseringsuppgifter för LLM-leverantörer i Co-op Translator. |
| `translate_repository_prompt` | Vägled en MCP-klient genom översättning av kodförråd med torrkörning först. |

## Exempel att kopiera och klistra in

Översätt Markdown-innehåll:

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Hello\n\nWelcome to the course.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

Skriv om länkar i översatt Markdown:

```json
{
  "tool": "rewrite_markdown_paths",
  "arguments": {
    "content": "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
    "source_path": "docs/guide.md",
    "target_path": "translations/ko/docs/guide.md",
    "policy": {
      "language_code": "ko",
      "root_dir": ".",
      "translations_dir": "translations",
      "translated_images_dir": "translated_images",
      "translation_types": ["markdown", "images"]
    }
  }
}
```

Översätt Markdown med värdagentens modell:

```json
{
  "tool": "start_markdown_agent_translation",
  "arguments": {
    "document": "# Hello\n\nUse `pip install` to get started.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

När värdagenten har översatt varje returnerat segment slutför du uppgiften med hela `job` objektet som returneras av `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

Förhandsgranska översättning av kodförråd:

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": "ko",
    "root_dir": ".",
    "markdown": true,
    "dry_run": true
  }
}
```

## Felsökning

| Problem | Förslag på åtgärd |
| --- | --- |
| MCP-klienten hittar inte `co-op-translator-mcp`. | Använd den absoluta sökvägen till Python-körfilen och `["-m", "co_op_translator.mcp.server"]` konfigurationen för källkodskopian. |
| Servern visas i listan men översättningen misslyckas. | Anropa `get_configuration_status` och kontrollera att en LLM-leverantör är tillgänglig. |
| Du vill översätta Markdown eller notebooks utan autentiseringsuppgifter för leverantörer. | Använd `start_markdown_agent_translation` / `finish_markdown_agent_translation` eller motsvarande för notebooks så att värdagenten översätter segmenten. |
| Bildöversättningen misslyckas. | Kontrollera autentiseringsuppgifterna för den valda bildleverantören och anropa `get_configuration_status`. |
| Översättningen av kodförrådet skriver inte några filer. | Ange `dry_run=false` och `confirm_write=true` först efter uttryckligt godkännande från användaren. |
| Ändringar i klientkonfigurationen syns inte. | Starta om MCP-klienten eller läs in den på nytt. |

## Säkerhetsinformation

- MCP-verktygsanrop styrs av modellen i värdprogrammet, så översättning av kodförråd använder torrkörning som standard.
- Översättning av hela kodförrådet kan skapa, uppdatera eller ta bort många filer. Kräv uttryckligt godkännande från användaren innan du ställer in `confirm_write=true`.
- Verktyget för konfigurationsstatus returnerar aldrig API-nycklar, slutpunkter eller andra hemliga värden.
- Bildöversättning returnerar bilddata i base64-format. Stora bilder kan ge stora verktygssvar.
- Agentassisterade verktyg skickar källkodskataloger och uppmaningar till MCP-värden. Använd dem endast med innehåll som användaren är bekväm med att skicka till värdagentens modell.
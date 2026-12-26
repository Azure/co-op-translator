# MCP-server

Co-op Translator bevat een Model Context Protocol-server voor agents, editors en MCP-compatibele clients.

Bij de standaard lokale configuratie hoeven gebruikers niet handmatig een aparte server actief te houden. Ze configureren hun MCP-client, waarna de client deze start `co-op-translator-mcp` automatisch via `stdio` wanneer deze Co-op Translator-tools nodig heeft.

Als je twijfelt tussen CLI, Python API en MCP, begin dan met [Kies je workflow](workflows.md).

Gebruik MCP wanneer een agent of editor Co-op Translator rechtstreeks moet aanroepen:

| Doel van de gebruiker | MCP-tools |
| --- | --- |
| Eén Markdown-document, notebook of afbeelding vertalen | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| Markdown- of notebookinhoud vertalen met het model van de hostagent | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Links in vertaalde Markdown- of notebookbestanden aanpassen nadat het uitvoerpad is gekozen | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Een volledige repository vertalen, net als met de CLI | `run_translation`, `translate_project` |
| Vertaalde uitvoer controleren zonder LLM-inloggegevens | `run_review` |
| Mogelijkheden en omgevingsstatus bekijken | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

De MCP-server is een wrapper rond dezelfde openbare Python API die is gedocumenteerd in de [Python API](api.md). Tools die providers gebruiken, maken gebruik van dezelfde geconfigureerde providers als de CLI en Python API. Tools met agentondersteuning bereiden chunks voor die door de MCP-hostagent worden vertaald. Daarna gebruikt Co-op Translator deze om de uiteindelijke Markdown- of notebookinhoud samen te stellen.

## Stap 1: Co-op Translator installeren en configureren

Installeer Co-op Translator in de Python-omgeving die je MCP-client gaat gebruiken:

```bash
pip install co-op-translator
```

Voor lokale ontwikkeling vanuit deze repository installeer je het pakket in bewerkbare modus:

```bash
pip install -e .
```

Kies de vertaalmodus die je MCP-client gaat gebruiken:

| Modus | Gebruik dit voor | Inloggegevens |
| --- | --- | --- |
| Met providerondersteuning | Co-op Translator roept aan `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`of `run_translation`. | Voor vertalingen zijn Azure OpenAI, OpenAI of Anthropic vereist. Voor het vertalen van afbeeldingen is ook een afbeeldingsprovider vereist. |
| Met agentondersteuning | De MCP-hostagent vertaalt de chunks die worden geretourneerd door `start_markdown_agent_translation` of `start_notebook_agent_translation`. | Voor Markdown- of notebookchunks zijn geen LLM-providergegevens voor Co-op Translator vereist. Het vertalen van afbeeldingen wordt nog niet ondersteund in de modus met agentondersteuning. |

Als je binnen een agent zoals Codex of Claude Code wilt beginnen met het vertalen van Markdown of notebooks, begin dan met de modus met agentondersteuning. Gebruik de modus met providerondersteuning wanneer je wilt dat Co-op Translator zelf je geconfigureerde providers aanroept, wanneer je afbeeldingen vertaalt of wanneer je een vertaling op repositoryniveau uitvoert, zoals met de CLI.

Configureer één provider voor workflows met providerondersteuning:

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

Afbeeldingen gebruiken standaard [GPT-6.1 Terra op Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Configureer Document Intelligence Read als volgt om in plaats daarvan afzonderlijke OCR te gebruiken.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! opmerking
    De modus met agentondersteuning ondersteunt momenteel Markdown en Markdown-cellen in notebooks. Voor het vertalen van afbeeldingen wordt nog steeds de afbeeldingspipeline met providerondersteuning en de geselecteerde afbeeldingsprovider gebruikt.

## Stap 2: Je MCP-client configureren

Voeg Co-op Translator toe aan de configuratie van je MCP-client voor de gebruikelijke lokale `stdio` configuratie. De client start en stopt het proces automatisch.

Configuratie van geïnstalleerd pakket:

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

Configuratie van een broncodecheckout op Windows:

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

Configuratie van een broncodecheckout op macOS of Linux:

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

Start de MCP-client opnieuw of laad deze opnieuw nadat je de configuratie hebt gewijzigd, zodat de nieuwe server wordt gevonden.

## Stap 3: De server in de client controleren

Vraag de MCP-client om de beschikbare tools weer te geven of roep eerst een van de alleen-lezen-hulpfuncties aan:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

Handige eerste controles:

| Tool | Wat je controleert |
| --- | --- |
| `get_api_overview` | Bevestigt dat de server bereikbaar is en toont de beschikbare workflows. |
| `list_supported_languages` | Bevestigt dat de meegeleverde taalgegevens kunnen worden geladen. |
| `get_configuration_status` | Bevestigt dat LLM- en Vision-providers beschikbaar zijn, zonder geheime waarden te tonen. |

## Stap 4: Een workflow kiezen

### Afzonderlijke bestanden of documenten vertalen

Gebruik tools voor inhoud met providerondersteuning wanneer de MCP-client al over documentinhoud of een afbeeldingspad beschikt en Co-op Translator de geconfigureerde vertaalproviders moet aanroepen.

Voor Markdown:

1. Roep aan `translate_markdown_content` met `document`, `language_code`en eventueel `source_path`.
2. Roep aan als het vertaalde resultaat moet worden weggeschreven naar een uitvoerindeling van Co-op Translator `rewrite_markdown_paths`.
3. Laat de client de uiteindelijke `content`.

schrijven of retourneren

1. Roep aan `translate_notebook_content` met notebook-JSON en `language_code`.
2. Roep aan `rewrite_notebook_paths` als de links in de vertaalde notebook moeten worden aangepast aan een doelpad.
3. Schrijf de uiteindelijke notebook-JSON weg of retourneer deze.

Voor afbeeldingen:

1. Roep aan `translate_image_content` met `image_path`, `language_code`en optioneel `root_dir` of `fast_mode`.
2. Lees de geretourneerde `data_base64` en `mime_type`.
3. Als `output_path` is opgegeven, wordt de vertaalde afbeelding ook op dat pad opgeslagen.

De tools voor inhoud voeren geen projectdetectie, metadatabijwerkingen, disclaimers of automatische padwijzigingen uit. Gebruik de onderstaande workflow met agentondersteuning als je wilt dat de hostagent Markdown- of notebookchunks vertaalt zonder LLM-providergegevens voor Co-op Translator.

### Vertalen met het model van de hostagent

Gebruik tools met agentondersteuning wanneer je wilt dat de MCP-hostagent, zoals een programmeerassistent, de vertaalde tekst produceert in plaats van een LLM-provider voor Co-op Translator te configureren.

In een MCP-client met chat hoef je doorgaans niet zelf JSON voor tools te schrijven. Vraag de agent om de workflow met agentondersteuning te gebruiken:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

Gebruik voor notebooks hetzelfde patroon:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

Als je MCP-client serverprompts ondersteunt, gebruik dan `agent_assisted_markdown_translation_prompt` zodat de client dezelfde workflowinstructies kan laden.

Voor Markdown:

1. Roep aan `start_markdown_agent_translation` met `document`, `language_code`en eventueel `source_path`.
2. Vertaal elke geretourneerde chunk in de hostagent volgens de chunk `prompt`.
3. Roep aan `finish_markdown_agent_translation` met de oorspronkelijke `job` en vertaalde chunks, met behulp van `chunk_id` en `translated_text`.
4. Roep aan als de inhoud naar een vertaald doelpad wordt geschreven `rewrite_markdown_paths`.

Voor notebooks:

1. Roep aan `start_notebook_agent_translation` met notebook-JSON en `language_code`.
2. Vertaal elke geretourneerde chunk in de hostagent.
3. Roep aan `finish_notebook_agent_translation` met de oorspronkelijke `job` en vertaalde chunks.
4. Roep aan `rewrite_notebook_paths` als de links in de vertaalde notebook moeten worden aangepast aan het doelpad.

Tools met agentondersteuning roepen de geconfigureerde LLM-provider niet aan vanuit Co-op Translator. De hostagent is verantwoordelijk voor het vertalen van de geretourneerde chunks. Co-op Translator verzorgt het opdelen van Markdown in chunks, het behoud van tijdelijke aanduidingen, het reconstrueren van frontmatter, het vervangen van notebookcellen en de normalisatie na vertaling.

### Een volledige repository vertalen

Gebruik `run_translation` wanneer de gebruiker wil dat Co-op Translator werkt zoals de `translate` CLI.

Voor repositoryvertalingen is standaard `dry_run=true` ingeschakeld, zodat een agent de omvang kan controleren voordat bestanden worden gewijzigd:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

Het `run_translation` resultaat bevat een `events` array met versiebeheer en
`co-op.translation.event.v1` voortgangsgebeurtenissen. MCP-clients moeten velden zoals
gebruiken `type`, `stage_key`, `completed`, `total`en `current_path` in plaats van vastgelegde consoletekst te
parseren. Geef `json_events_path` mee om die gebeurtenissen ook
naar een NDJSON-bestand te schrijven.

Om schrijven toe te staan, moet de aanroeper zowel `dry_run=false` als `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` instellen. Deze optie is beschikbaar als compatibiliteitsalias voor `run_translation`.

### Vertaalde uitvoer controleren

Gebruik `run_review` voor deterministische controles waarvoor geen LLM- of Vision-inloggegevens nodig zijn:

!!! opmerking "Beta"
    MCP biedt de bèta `run_review` API. Deze is geschikt voor alleen-lezen-controleworkflows, maar de controles en issue-schema's kunnen veranderen.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

Het resultaat bevat vastgelegde tekstuitvoer en, indien beschikbaar, een gestructureerd controlesamenvatting.

## Servers handmatig starten

Handmatig starten is vooral bedoeld voor foutopsporing of voor transporten die zich gedragen als langlopende servers.

Foutopsporing van de standaardserver via stdio:

```bash
co-op-translator-mcp
```

Uitvoeren vanuit een broncodecheckout:

```bash
python -m co_op_translator.mcp.server
```

Een langlopende HTTP- of SSE-server uitvoeren:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

Gebruik voor lokale integraties met editors en agents bij voorkeur de door de client beheerde `stdio` configuratie uit stap 2.

## Tools

| Tool | Doel | Schrijft bestanden |
| --- | --- | --- |
| `translate_markdown_content` | Een Markdown-string vertalen. | Nee |
| `translate_notebook_content` | Markdown-cellen in notebook-JSON vertalen. | Nee |
| `translate_image_content` | Tekst in één afbeelding vertalen en afbeeldingsgegevens in base64 retourneren. | Optioneel, alleen wanneer `output_path` is opgegeven |
| `start_markdown_agent_translation` | Markdownchunks voorbereiden die door de hostagent kunnen worden vertaald zonder LLM-inloggegevens voor Co-op Translator. | Nee |
| `finish_markdown_agent_translation` | Markdown reconstrueren uit door de hostagent vertaalde chunks. | Nee |
| `start_notebook_agent_translation` | Markdown-chunks uit notebookcellen voorbereiden voor vertaling door de hostagent. | Nee |
| `finish_notebook_agent_translation` | Notebook-JSON reconstrueren uit door de hostagent vertaalde chunks. | Nee |
| `rewrite_markdown_paths` | Paden in de Markdown-hoofdtekst en frontmatter aanpassen aan een vertaald doelpad. | Nee |
| `rewrite_notebook_paths` | Paden in Markdown-cellen van notebooks aanpassen. | Nee |
| `run_translation` | Een vertaling op projectniveau uitvoeren, net als met de CLI. | Ja, wanneer `dry_run=false` en `confirm_write=true` |
| `translate_project` | Compatibiliteitsalias voor `run_translation`. | Ja, wanneer `dry_run=false` en `confirm_write=true` |
| `run_review` | Deterministische controles uitvoeren. | Nee |
| `get_configuration_status` | Geconfigureerde LLM- en Vision-providers weergeven zonder geheimen te tonen. | Nee |
| `list_supported_languages` | Ondersteunde codes voor doeltalen weergeven. | Nee |
| `get_api_overview` | Beschikbare MCP-workflows en -tools beschrijven. | Nee |

## Resources

| Resource-URI | Doel |
| --- | --- |
| `co-op://api` | JSON-overzicht van workflows en tools. |
| `co-op://supported-languages` | JSON-lijst met ondersteunde taalcodes. |
| `co-op://configuration` | JSON-samenvatting van beschikbare providers, zonder geheimen. |

## Prompts

| Prompt | Doel |
| --- | --- |
| `translate_markdown_document_prompt` | Een MCP-client begeleiden bij het vertalen van inhoud en het optioneel aanpassen van paden. |
| `agent_assisted_markdown_translation_prompt` | Een MCP-client begeleiden bij het vertalen van Markdown met een hostagent, zonder LLM-providergegevens voor Co-op Translator. |
| `translate_repository_prompt` | Een MCP-client begeleiden bij repositoryvertaling, waarbij eerst een dry-run wordt uitgevoerd. |

## Voorbeelden om te kopiëren en plakken

Markdown-inhoud vertalen:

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

Links in vertaalde Markdown aanpassen:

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

Markdown vertalen met het model van de hostagent:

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

Nadat de hostagent elke geretourneerde chunk heeft vertaald, voltooi je de taak met het volledige `job` object dat is geretourneerd door `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

Een voorbeeld van repositoryvertaling bekijken:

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

## Problemen oplossen

| Probleem | Wat je kunt proberen |
| --- | --- |
| De MCP-client kan `co-op-translator-mcp`. | niet vinden. Gebruik het absolute pad naar het uitvoerbare Python-bestand en de `["-m", "co_op_translator.mcp.server"]` configuratie voor een broncodecheckout. |
| De server wordt weergegeven, maar vertalen mislukt. | Roep aan `get_configuration_status` en controleer of er een LLM-provider beschikbaar is. |
| Je wilt Markdown of notebooks vertalen zonder providerinloggegevens. | Gebruik `start_markdown_agent_translation` / `finish_markdown_agent_translation` of de overeenkomstige notebookopties, zodat de hostagent de chunks vertaalt. |
| Het vertalen van afbeeldingen mislukt. | Controleer de inloggegevens van de geselecteerde afbeeldingsprovider en roep aan `get_configuration_status`. |
| Bij repositoryvertaling worden geen bestanden weggeschreven. | Stel `dry_run=false` en `confirm_write=true` alleen in na uitdrukkelijke goedkeuring van de gebruiker. |
| Wijzigingen in de clientconfiguratie zijn niet zichtbaar. | Start de MCP-client opnieuw of laad deze opnieuw. |

## Veiligheidsopmerkingen

- Aanroepen van MCP-tools worden aangestuurd door het model van de hosttoepassing. Daarom staat repositoryvertaling standaard op dry-run.
- Een volledige vertaling van de repository kan veel bestanden aanmaken, bijwerken of verwijderen. Vereis expliciete goedkeuring van de gebruiker voordat u instelt `confirm_write=true`.
- De configuratiestatus-tool geeft nooit API-sleutels, eindpunten of andere geheime waarden terug.
- Bij het vertalen van afbeeldingen worden afbeeldingsgegevens in base64 teruggegeven. Grote afbeeldingen kunnen grote toolreacties opleveren.
- Tools met agentondersteuning sturen bronfragmenten en prompts naar de MCP-host. Gebruik ze alleen met inhoud die de gebruiker zonder bezwaar naar het agentmodel op die host wil sturen.
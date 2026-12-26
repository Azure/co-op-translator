# MCP-server

Co-op Translator indeholder en Model Context Protocol-server til agenter, editorer og MCP-kompatible klienter.

I standardopsætningen lokalt behøver brugerne ikke selv at holde en separat server kørende. De konfigurerer deres MCP-klient, og klienten starter `co-op-translator-mcp` automatisk via `stdio` når den har brug for Co-op Translator-værktøjer.

Hvis du skal vælge mellem CLI, Python API og MCP, kan du begynde med [Vælg din arbejdsgang](workflows.md).

Brug MCP, når en agent eller editor skal kunne kalde Co-op Translator direkte:

| Brugermål | MCP-værktøjer |
| --- | --- |
| Oversæt et Markdown-dokument, en notebook eller et billede | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| Oversæt Markdown- eller notebookindhold med værtsagentens model | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Omskriv links i oversat Markdown eller notebook efter valg af outputsti | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Oversæt et helt repository som med CLI | `run_translation`, `translate_project` |
| Gennemse oversat output uden LLM-legitimationsoplysninger | `run_review` |
| Undersøg funktioner og miljøstatus | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

MCP-serveren omslutter den samme offentlige Python API, der er dokumenteret i [Python API](api.md). Værktøjer, der benytter udbydere, bruger de samme konfigurerede udbydere som CLI og Python API. Agentassisterede værktøjer forbereder dele, som MCP-værtsagenten oversætter, og bruger derefter Co-op Translator til at genskabe den endelige Markdown eller notebook.

## Trin 1: Installer og konfigurer Co-op Translator

Installer Co-op Translator i det Python-miljø, som din MCP-klient skal bruge:

```bash
pip install co-op-translator
```

Til lokal udvikling fra dette repository skal du installere pakken i redigerbar tilstand:

```bash
pip install -e .
```

Vælg den oversættelsestilstand, som din MCP-klient skal bruge:

| Tilstand | Bruges til | Legitimationsoplysninger |
| --- | --- | --- |
| Udbyderbaseret | Co-op Translator kalder `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, eller `run_translation`. | Oversættelse kræver Azure OpenAI, OpenAI eller Anthropic. Billedoversættelse kræver også en billedudbyder. |
| Agentassisteret | MCP-værtsagenten oversætter dele, der returneres af `start_markdown_agent_translation` eller `start_notebook_agent_translation`. | Der kræves ingen Co-op Translator-LLM-udbyderlegitimationsoplysninger for Markdown- eller notebookdele. Billedoversættelse understøttes endnu ikke i agentassisteret tilstand. |

Hvis du begynder med at oversætte Markdown eller notebooks i en agent som Codex eller Claude Code, skal du starte med agentassisteret tilstand. Brug udbyderbaseret tilstand, når du vil have Co-op Translator til selv at kalde dine konfigurerede udbydere, når du oversætter billeder, eller når du oversætter på repository-niveau som med CLI.

Konfigurer én udbyder til udbyderbaserede arbejdsgange:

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

Billeder bruger som standard [GPT-6.1 Terra på Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Hvis du i stedet vil bruge separat OCR, skal du konfigurere Document Intelligence Read som følger.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! bemærk
    Agentassisteret tilstand understøtter i øjeblikket Markdown og Markdown-celler i notebooks. Billedoversættelse bruger stadig den udbyderbaserede billedpipeline med den valgte billedudbyder.

## Trin 2: Konfigurer din MCP-klient

Til den almindelige lokale `stdio` opsætning skal du tilføje Co-op Translator til MCP-klientens konfiguration. Klienten starter og stopper processen automatisk.

Konfiguration af installeret pakke:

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

Konfiguration af kildekodecheckout på Windows:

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

Konfiguration af kildekodecheckout på macOS eller Linux:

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

Når du har ændret MCP-klientens konfiguration, skal du genstarte eller genindlæse klienten, så den kan finde den nye server.

## Trin 3: Bekræft serveren i klienten

Bed MCP-klienten om at vise tilgængelige værktøjer, eller kald først en af de skrivebeskyttede hjælpefunktioner:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

Nyttige indledende kontroller:

| Værktøj | Hvad der skal kontrolleres |
| --- | --- |
| `get_api_overview` | Bekræfter, at serveren kan nås, og viser tilgængelige arbejdsgange. |
| `list_supported_languages` | Bekræfter, at pakkens sprogdata kan indlæses. |
| `get_configuration_status` | Bekræfter, at LLM- og Vision-udbydere er tilgængelige, uden at afsløre hemmelige værdier. |

## Trin 4: Vælg en arbejdsgang

### Oversæt individuelle filer eller dokumenter

Brug indholds værktøjer baseret på udbydere, når MCP-klienten allerede har dokumentindhold eller en billedsti, og Co-op Translator skal kalde de konfigurerede oversættelsesudbydere.

Til Markdown:

1. Kald `translate_markdown_content` med `document`, `language_code`, og eventuelt `source_path`.
2. Hvis det oversatte resultat skal skrives ind i et Co-op Translator-outputlayout, skal du kalde `rewrite_markdown_paths`.
3. Lad klienten skrive eller returnere det endelige `content`.

Til notebooks:

1. Kald `translate_notebook_content` med notebook-JSON og `language_code`.
2. Kald `rewrite_notebook_paths` hvis links i den oversatte notebook skal justeres til en målsti.
3. Skriv eller returner den endelige notebook-JSON.

Til billeder:

1. Kald `translate_image_content` med `image_path`, `language_code`, og eventuelt `root_dir` eller `fast_mode`.
2. Læs det returnerede `data_base64` og `mime_type`.
3. Hvis `output_path` er angivet, gemmes det oversatte billede også på den pågældende sti.

Indholdsværktøjerne udfører ikke projektregistrering, metadataopdateringer, ansvarsfraskrivelser eller automatisk omskrivning af stier. Hvis du vil have værtsagenten til at oversætte Markdown- eller notebookdele uden Co-op Translator-LLM-udbyderlegitimationsoplysninger, skal du bruge den agentassisterede arbejdsgang nedenfor.

### Oversæt med værtsagentens model

Brug agentassisterede værktøjer, når du vil have MCP-værtsagenten, f.eks. en kodeassistent, til at producere den oversatte tekst i stedet for at konfigurere en LLM-udbyder til Co-op Translator.

I en chatbaseret MCP-klient behøver du normalt ikke selv at skrive værktøjs-JSON. Bed agenten om at bruge den agentassisterede arbejdsgang:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

Brug samme fremgangsmåde til notebooks:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

Hvis din MCP-klient understøtter serverprompter, skal du bruge `agent_assisted_markdown_translation_prompt` for at få klienten til at indlæse de samme instruktioner til arbejdsgangen.

Til Markdown:

1. Kald `start_markdown_agent_translation` med `document`, `language_code`, og eventuelt `source_path`.
2. Oversæt hver returneret del i værtsagenten ved at følge delens `prompt`.
3. Kald `finish_markdown_agent_translation` med den oprindelige `job` og de oversatte dele ved hjælp af `chunk_id` og `translated_text`.
4. Hvis indholdet skal skrives til en oversat målsti, skal du kalde `rewrite_markdown_paths`.

Til notebooks:

1. Kald `start_notebook_agent_translation` med notebook-JSON og `language_code`.
2. Oversæt hver returneret del i værtsagenten.
3. Kald `finish_notebook_agent_translation` med den oprindelige `job` og de oversatte dele.
4. Kald `rewrite_notebook_paths` hvis links i den oversatte notebook skal justeres til målstiens placering.

Agentassisterede værktøjer kalder ikke den konfigurerede LLM-udbyder fra Co-op Translator. Værtsagenten er ansvarlig for at oversætte de returnerede dele. Co-op Translator håndterer opdeling af Markdown, bevarelse af pladsholdere, genskabelse af frontmatter, udskiftning af notebookceller og normalisering efter oversættelse.

### Oversæt et helt repository

Brug `run_translation` når brugeren vil have Co-op Translator til at fungere som `translate` CLI.

Repository-oversættelse bruger som standard `dry_run=true` så en agent kan undersøge omfanget, før filer ændres:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

Det `run_translation` resultat indeholder et `events` array med versionsstyrede
`co-op.translation.event.v1` statushændelser. MCP-klienter bør bruge felter som
for eksempel `type`, `stage_key`, `completed`, `total`og `current_path` i stedet for at
analysere optaget konsoltekst. Angiv `json_events_path` for også at skrive disse hændelser
til en NDJSON-fil.

For at tillade skrivning skal kalderen angive både `dry_run=false` og `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` eksponeres som et kompatibilitetsalias for `run_translation`.

### Gennemse oversat output

Brug `run_review` til deterministiske kontroller, der ikke kræver LLM- eller Vision-legitimationsoplysninger:

!!! bemærk "Beta"
    MCP eksponerer beta- `run_review` API'en. Den er sikker at bruge til skrivebeskyttede gennemgangsarbejdsgange, men gennemgangskontroller og problemers skemaer kan ændre sig.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

Resultatet indeholder optaget tekstoutput og en struktureret gennemgangsoversigt, når den er tilgængelig.

## Manuelle serverkørsler

Manuelle kørsler bruges primært til fejlfinding eller til transporter, der fungerer som servere, der kører længe.

Fejlfind standard-stdio-serveren:

```bash
co-op-translator-mcp
```

Kør fra et kildekodecheckout:

```bash
python -m co_op_translator.mcp.server
```

Kør en langvarigt kørende HTTP- eller SSE-server:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

Til lokale editor- og agentintegrationer bør du foretrække den klientstyrede `stdio` konfiguration i trin 2.

## Værktøjer

| Værktøj | Formål | Skriver filer |
| --- | --- | --- |
| `translate_markdown_content` | Oversæt en Markdown-streng. | Nej |
| `translate_notebook_content` | Oversæt Markdown-celler i notebook-JSON. | Nej |
| `translate_image_content` | Oversæt tekst i ét billede, og returner billeddata i base64-format. | Valgfrit, kun hvis `output_path` er angivet |
| `start_markdown_agent_translation` | Forbered Markdown-dele, som værtsagenten kan oversætte uden Co-op Translator-LLM-legitimationsoplysninger. | Nej |
| `finish_markdown_agent_translation` | Genskab Markdown ud fra dele oversat af værtsagenten. | Nej |
| `start_notebook_agent_translation` | Forbered dele af Markdown-celler i notebooks, som værtsagenten kan oversætte. | Nej |
| `finish_notebook_agent_translation` | Genskab notebook-JSON ud fra dele oversat af værtsagenten. | Nej |
| `rewrite_markdown_paths` | Omskriv stier i Markdown-brødtekst og frontmatter til en oversat målsti. | Nej |
| `rewrite_notebook_paths` | Omskriv stier i Markdown-celler i notebooks. | Nej |
| `run_translation` | Kør oversættelse på projektniveau som med CLI. | Ja, når `dry_run=false` og `confirm_write=true` |
| `translate_project` | Kompatibilitetsalias for `run_translation`. | Ja, når `dry_run=false` og `confirm_write=true` |
| `run_review` | Kør deterministiske gennemgangskontroller. | Nej |
| `get_configuration_status` | Rapportér konfigurerede LLM- og Vision-udbydere uden at afsløre hemmeligheder. | Nej |
| `list_supported_languages` | Vis understøttede målsprogkoder. | Nej |
| `get_api_overview` | Beskriv tilgængelige MCP-arbejdsgange og værktøjer. | Nej |

## Ressourcer

| Ressource-URI | Formål |
| --- | --- |
| `co-op://api` | JSON-oversigt over arbejdsgange og værktøjer. |
| `co-op://supported-languages` | JSON-liste over understøttede sprogkoder. |
| `co-op://configuration` | JSON-oversigt over tilgængelige udbydere uden hemmeligheder. |

## Prompter

| Prompt | Formål |
| --- | --- |
| `translate_markdown_document_prompt` | Vejled en MCP-klient gennem indholdsoversættelse og eventuel omskrivning af stier. |
| `agent_assisted_markdown_translation_prompt` | Vejled en MCP-klient gennem Markdown-oversættelse med værtsagenten uden Co-op Translator-LLM-udbyderlegitimationsoplysninger. |
| `translate_repository_prompt` | Vejled en MCP-klient gennem repository-oversættelse med prøvekørsel først. |

## Eksempler, der kan kopieres og indsættes

Oversæt Markdown-indhold:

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

Omskriv links i oversat Markdown:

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

Oversæt Markdown med værtsagentens model:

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

Når værtsagenten har oversat hver returneret del, skal du afslutte opgaven med det komplette `job` objekt, der returneres af `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

Forhåndsvis repository-oversættelse:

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

## Fejlfinding

| Problem | Hvad du kan prøve |
| --- | --- |
| MCP-klienten kan ikke finde `co-op-translator-mcp`. | Brug den absolutte sti til Python-eksekveringsfilen og `["-m", "co_op_translator.mcp.server"]` konfiguration af kildekodecheckout. |
| Serveren vises på listen, men oversættelsen mislykkes. | Kald `get_configuration_status` og bekræft, at en LLM-udbyder er tilgængelig. |
| Du vil oversætte Markdown eller notebooks uden udbyderlegitimationsoplysninger. | Brug `start_markdown_agent_translation` / `finish_markdown_agent_translation` eller de tilsvarende notebook-funktioner, så værtsagenten oversætter delene. |
| Billedoversættelsen mislykkes. | Kontrollér legitimationsoplysningerne for den valgte billedudbyder, og kald `get_configuration_status`. |
| Repository-oversættelse skriver ikke filer. | Angiv `dry_run=false` og `confirm_write=true` først efter udtrykkelig godkendelse fra brugeren. |
| Ændringer af klientkonfigurationen vises ikke. | Genstart eller genindlæs MCP-klienten. |

## Sikkerhedsbemærkninger

- MCP-værktøjskald styres af modellen i værtsprogrammet, så repository-oversættelse som standard udføres som en prøvekørsel.
- Oversættelse af hele arkivet kan oprette, opdatere eller fjerne mange filer. Kræv udtrykkelig godkendelse fra brugeren, før du angiver `confirm_write=true`.
- Værktøjet til konfigurationsstatus returnerer aldrig API-nøgler, endpoints eller andre hemmelige værdier.
- Billedoversættelse returnerer billeddata i base64-format. Store billeder kan føre til store værktøjssvar.
- Agentassisterede værktøjer sender kildestykker og prompts til MCP-værten. Brug dem kun med indhold, som brugeren er tryg ved at sende til agentmodellen på den vært.
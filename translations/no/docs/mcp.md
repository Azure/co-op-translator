# MCP-server

Co-op Translator inkluderer en Model Context Protocol-server for agenter, redigeringsprogrammer og MCP-kompatible klienter.

Med standardoppsettet lokalt trenger ikke brukerne å holde en separat server kjørende manuelt. De konfigurerer MCP-klienten, og klienten starter `co-op-translator-mcp` automatisk via `stdio` når den trenger Co-op Translator-verktøy.

Hvis du vurderer CLI, Python API og MCP, kan du begynne med [Velg arbeidsflyt](workflows.md).

Bruk MCP når en agent eller et redigeringsprogram skal kalle Co-op Translator direkte:

| Brukermål | MCP-verktøy |
| --- | --- |
| Oversette ett Markdown-dokument, én notatbok eller ett bilde | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| Oversette Markdown- eller notatbokinnhold med vertsagentens modell | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Skrive om lenker i oversatt Markdown eller notatbok etter at utdatabanen er valgt | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Oversette et helt repositorium, slik som med CLI | `run_translation`, `translate_project` |
| Gjennomgå oversatt utdata uten LLM-legitimasjon | `run_review` |
| Undersøke funksjoner og miljøstatus | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

MCP-serveren bruker det samme offentlige Python API-et som er dokumentert i [Python API](api.md). Verktøy som bruker leverandører, benytter de samme konfigurerte leverandørene som CLI og Python API. Agentassisterte verktøy klargjør tekstbiter som MCP-vertsagenten kan oversette, og bruker deretter Co-op Translator til å sette sammen den endelige Markdown-filen eller notatboken.

## Trinn 1: Installer og konfigurer Co-op Translator

Installer Co-op Translator i Python-miljøet som MCP-klienten skal bruke:

```bash
pip install co-op-translator
```

For lokal utvikling fra dette repositoriet installerer du pakken i redigerbar modus:

```bash
pip install -e .
```

Velg oversettelsesmodusen MCP-klienten skal bruke:

| Modus | Brukes til | Legitimasjon |
| --- | --- | --- |
| Leverandørbasert | Co-op Translator kaller `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, eller `run_translation`. | Oversettelse krever Azure OpenAI, OpenAI eller Anthropic. Bildeoversettelse krever også en bildeleverandør. |
| Agentassistert | MCP-vertsagenten oversetter tekstbiter som returneres av `start_markdown_agent_translation` eller `start_notebook_agent_translation`. | Det kreves ingen LLM-leverandørlegitimasjon for Co-op Translator for Markdown- eller notatbokbiter. Bildeoversettelse støttes ennå ikke i agentassistert modus. |

Hvis du begynner med å oversette Markdown eller notatbøker i en agent som Codex eller Claude Code, kan du starte med agentassistert modus. Bruk leverandørbasert modus når du vil at Co-op Translator selv skal kalle de konfigurerte leverandørene, når du oversetter bilder, eller når du oversetter på repositorienivå, slik som med CLI.

Konfigurer én leverandør for leverandørbaserte arbeidsflyter:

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

Bilder bruker som standard [GPT-6.1 Terra på Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Hvis du heller vil bruke separat OCR, konfigurerer du Document Intelligence Read slik:

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! merknad
    Agentassistert modus støtter for øyeblikket Markdown og Markdown-celler i notatbøker. Bildeoversettelse bruker fortsatt den leverandørbaserte bildearbeidsflyten med den valgte bildeleverandøren.

## Trinn 2: Konfigurer MCP-klienten

For det vanlige lokale `stdio` oppsettet legger du til Co-op Translator i MCP-klientkonfigurasjonen. Klienten starter og stopper prosessen automatisk.

Konfigurasjon for installert pakke:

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

Konfigurasjon for utsjekking av kildekode på Windows:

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

Konfigurasjon for utsjekking av kildekode på macOS eller Linux:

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

Når du har endret MCP-klientkonfigurasjonen, starter du klienten på nytt eller laster den inn på nytt, slik at den finner den nye serveren.

## Trinn 3: Bekreft serveren i klienten

Be MCP-klienten vise tilgjengelige verktøy, eller kall først en av de skrivebeskyttede hjelperne:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

Nyttige innledende kontroller:

| Verktøy | Hva som skal kontrolleres |
| --- | --- |
| `get_api_overview` | Bekrefter at serveren er tilgjengelig og viser tilgjengelige arbeidsflyter. |
| `list_supported_languages` | Bekrefter at språkdataene i pakken kan lastes inn. |
| `get_configuration_status` | Bekrefter at LLM- og Vision-leverandører er tilgjengelige, uten å vise hemmelige verdier. |

## Trinn 4: Velg en arbeidsflyt

### Oversett enkeltfiler eller dokumenter

Bruk innholdsverktøy med leverandørstøtte når MCP-klienten allerede har dokumentinnhold eller en bildebane, og Co-op Translator skal kalle de konfigurerte oversettelsesleverandørene.

For Markdown:

1. Kall `translate_markdown_content` med `document`, `language_code`, og eventuelt `source_path`.
2. Hvis det oversatte resultatet skal skrives til et utdataoppsett fra Co-op Translator, kall `rewrite_markdown_paths`.
3. La klienten skrive eller returnere det endelige `content`.

For notatbøker:

1. Kall `translate_notebook_content` med JSON for notatboken og `language_code`.
2. Kall `rewrite_notebook_paths` hvis lenker i den oversatte notatboken må tilpasses en målbane.
3. Skriv eller returner den endelige JSON-filen for notatboken.

For bilder:

1. Kall `translate_image_content` med `image_path`, `language_code`, og eventuelt `root_dir` eller `fast_mode`.
2. Les den returnerte `data_base64` og `mime_type`.
3. Hvis `output_path` er angitt, lagres det oversatte bildet også på den banen.

Innholdsverktøyene utfører ikke prosjektoppdagelse, oppdatering av metadata, visning av ansvarsfraskrivelser eller automatisk omskriving av baner. Hvis du vil at vertsagenten skal oversette Markdown- eller notatbokbiter uten LLM-leverandørlegitimasjon for Co-op Translator, bruker du den agentassisterte arbeidsflyten nedenfor.

### Oversett med vertsagentens modell

Bruk agentassisterte verktøy når du vil at MCP-vertsagenten, for eksempel en kodeassistent, skal produsere den oversatte teksten i stedet for å konfigurere en LLM-leverandør for Co-op Translator.

I en chatbasert MCP-klient trenger du vanligvis ikke å skrive JSON for verktøyet selv. Be agenten bruke den agentassisterte arbeidsflyten:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

Bruk samme mønster for notatbøker:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

Hvis MCP-klienten støtter serverprompter, bruker du `agent_assisted_markdown_translation_prompt` for å få klienten til å laste inn de samme arbeidsflytinstruksjonene.

For Markdown:

1. Kall `start_markdown_agent_translation` med `document`, `language_code`, og eventuelt `source_path`.
2. Oversett hver returnerte tekstbit i vertsagenten ved å følge instruksjonene for tekstbiten `prompt`.
3. Kall `finish_markdown_agent_translation` med den opprinnelige `job` og de oversatte tekstbitene ved hjelp av `chunk_id` og `translated_text`.
4. Hvis innholdet skal skrives til en oversatt målbane, kall `rewrite_markdown_paths`.

For notatbøker:

1. Kall `start_notebook_agent_translation` med JSON for notatboken og `language_code`.
2. Oversett hver returnerte tekstbit i vertsagenten.
3. Kall `finish_notebook_agent_translation` med den opprinnelige `job` og de oversatte tekstbitene.
4. Kall `rewrite_notebook_paths` hvis lenker i den oversatte notatboken må tilpasses målbanen.

Agentassisterte verktøy kaller ikke den konfigurerte LLM-leverandøren fra Co-op Translator. Vertsagenten har ansvaret for å oversette de returnerte tekstbitene. Co-op Translator håndterer oppdeling av Markdown i tekstbiter, bevaring av plassholdere, gjenoppbygging av frontmatter, erstatning av notatbokceller og normalisering etter oversettelse.

### Oversett et helt repositorium

Bruk `run_translation` når brukeren vil at Co-op Translator skal fungere som `translate` CLI.

Repositorieoversettelse bruker som standard `dry_run=true` slik at en agent kan undersøke omfanget før filer endres:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

Resultatet fra `run_translation` inneholder en `events` -matrise med versjonerte
`co-op.translation.event.v1` fremdriftshendelser. MCP-klienter bør bruke felt som
for eksempel `type`, `stage_key`, `completed`, `total`og `current_path` i stedet for å
tolke innsamlet konsolltekst. Send `json_events_path` for også å skrive disse hendelsene
til en NDJSON-fil.

For å tillate skriving må kalleren angi både `dry_run=false` og `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` vises som et kompatibilitetsalias for `run_translation`.

### Gjennomgå oversatt utdata

Bruk `run_review` til deterministiske kontroller som ikke krever LLM- eller Vision-legitimasjon:

!!! merknad «Beta»
    MCP eksponerer beta- `run_review` API-et. Det er trygt å bruke i skrivebeskyttede gjennomgangsarbeidsflyter, men kontrollene og problemdefinisjonene kan endres.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

Resultatet inneholder innsamlet tekstutdata og et strukturert sammendrag av gjennomgangen når dette er tilgjengelig.

## Manuell kjøring av serveren

Manuell kjøring brukes hovedsakelig til feilsøking eller med transportmekanismer som fungerer som langvarig kjørende servere.

Feilsøk standardserveren med stdio:

```bash
co-op-translator-mcp
```

Kjør fra en utsjekking av kildekoden:

```bash
python -m co_op_translator.mcp.server
```

Kjør en langvarig HTTP- eller SSE-server:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

For lokale integrasjoner med redigeringsprogrammer og agenter bør du foretrekke den klientstyrte `stdio` konfigurasjonen i trinn 2.

## Verktøy

| Verktøy | Formål | Skriver filer |
| --- | --- | --- |
| `translate_markdown_content` | Oversett en Markdown-streng. | Nei |
| `translate_notebook_content` | Oversett Markdown-celler i JSON for notatbøker. | Nei |
| `translate_image_content` | Oversett tekst i ett bilde og returner bildedata i base64-format. | Valgfritt, bare når `output_path` er angitt |
| `start_markdown_agent_translation` | Klargjør Markdown-biter for oversettelse med vertsagenten, uten LLM-leverandørlegitimasjon for Co-op Translator. | Nei |
| `finish_markdown_agent_translation` | Sett sammen Markdown fra tekstbiter oversatt av vertsagenten. | Nei |
| `start_notebook_agent_translation` | Klargjør biter fra Markdown-celler i notatbøker for oversettelse med vertsagenten. | Nei |
| `finish_notebook_agent_translation` | Sett sammen JSON for notatbøker fra tekstbiter oversatt av vertsagenten. | Nei |
| `rewrite_markdown_paths` | Skriv om baner i Markdown-innhold og frontmatter for et oversatt mål. | Nei |
| `rewrite_notebook_paths` | Skriv om baner i Markdown-celler i notatbøker. | Nei |
| `run_translation` | Kjør oversettelse på prosjektnivå, slik som med CLI. | Ja, når `dry_run=false` og `confirm_write=true` |
| `translate_project` | Kompatibilitetsalias for `run_translation`. | Ja, når `dry_run=false` og `confirm_write=true` |
| `run_review` | Kjør deterministiske gjennomgangskontroller. | Nei |
| `get_configuration_status` | Rapporter konfigurerte LLM- og Vision-leverandører uten å vise hemmeligheter. | Nei |
| `list_supported_languages` | Vis støttede målspråkkoder. | Nei |
| `get_api_overview` | Beskriv tilgjengelige MCP-arbeidsflyter og -verktøy. | Nei |

## Ressurser

| Ressurs-URI | Formål |
| --- | --- |
| `co-op://api` | JSON-oversikt over arbeidsflyter og verktøy. |
| `co-op://supported-languages` | JSON-liste over støttede språkkoder. |
| `co-op://configuration` | JSON-sammendrag av tilgjengelige leverandører, uten hemmeligheter. |

## Prompter

| Prompt | Formål |
| --- | --- |
| `translate_markdown_document_prompt` | Veiled en MCP-klient gjennom oversettelse av innhold og eventuell omskriving av baner. |
| `agent_assisted_markdown_translation_prompt` | Veiled en MCP-klient gjennom Markdown-oversettelse med vertsagenten, uten LLM-leverandørlegitimasjon for Co-op Translator. |
| `translate_repository_prompt` | Veiled en MCP-klient gjennom repositorieoversettelse med tørrkjøring først. |

## Eksempler du kan kopiere og lime inn

Oversett Markdown-innhold:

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

Skriv om lenker i oversatt Markdown:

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

Oversett Markdown med vertsagentens modell:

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

Når vertsagenten har oversatt hver returnerte tekstbit, fullfører du jobben med hele `job` -objektet som returneres av `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

Forhåndsvis repositorieoversettelsen:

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

## Feilsøking

| Problem | Hva du kan prøve |
| --- | --- |
| MCP-klienten finner ikke `co-op-translator-mcp`. | Bruk den absolutte banen til Python-kjøringsfilen og `["-m", "co_op_translator.mcp.server"]` konfigurasjonen for utsjekking av kildekode. |
| Serveren vises i listen, men oversettelsen mislykkes. | Kall `get_configuration_status` og bekreft at en LLM-leverandør er tilgjengelig. |
| Du vil oversette Markdown eller notatbøker uten leverandørlegitimasjon. | Bruk `start_markdown_agent_translation` / `finish_markdown_agent_translation` eller de tilsvarende verktøyene for notatbøker, slik at vertsagenten oversetter tekstbitene. |
| Bildeoversettelsen mislykkes. | Kontroller legitimasjonen for den valgte bildeleverandøren og kall `get_configuration_status`. |
| Repositorieoversettelsen skriver ikke filer. | Angi `dry_run=false` og `confirm_write=true` først etter uttrykkelig godkjenning fra brukeren. |
| Endringer i klientkonfigurasjonen vises ikke. | Start MCP-klienten på nytt eller last den inn på nytt. |

## Sikkerhetsmerknader

- MCP-verktøykall styres av modellen i vertsprogrammet, så repositorieoversettelse bruker tørrkjøring som standard.
- Fullstendig oversettelse av et repositorium kan opprette, oppdatere eller fjerne mange filer. Krev uttrykkelig godkjenning fra brukeren før du angir `confirm_write=true`.
- Verktøyet for konfigurasjonsstatus returnerer aldri API-nøkler, endepunkter eller andre hemmelige verdier.
- Bildeoversettelse returnerer bildedata i base64-format. Store bilder kan føre til store verktøysvar.
- Agentassisterte verktøy sender kildeutdrag og ledetekster til MCP-verten. Bruk dem bare med innhold som brukeren er komfortabel med å sende til vertens agentmodell.
# Server MCP

Co-op Translator include un server Model Context Protocol per agenti, editor e client compatibili con MCP.

Per la configurazione locale predefinita, gli utenti non tengono in esecuzione manualmente un server separato. Configurano il client MCP e il client avvia `co-op-translator-mcp` automaticamente tramite `stdio` quando ha bisogno degli strumenti di Co-op Translator.

Se devi scegliere tra CLI, API Python e MCP, inizia da [Scegli il flusso di lavoro](workflows.md).

Usa MCP quando vuoi che un agente o un editor chiami direttamente Co-op Translator:

| Obiettivo dell'utente | Strumenti MCP |
| --- | --- |
| Tradurre un documento Markdown, un notebook o un'immagine | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| Tradurre contenuti Markdown o di un notebook usando il modello dell'agente host | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Riscrivere i link nel Markdown o nel notebook tradotto dopo aver scelto il percorso di output | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Tradurre un intero repository come con la CLI | `run_translation`, `translate_project` |
| Esaminare l'output tradotto senza credenziali LLM | `run_review` |
| Esaminare le funzionalità e lo stato dell'ambiente | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

Il server MCP utilizza la stessa API Python pubblica documentata in [API Python](api.md). Gli strumenti basati su provider usano gli stessi provider configurati della CLI e dell'API Python. Gli strumenti assistiti dall'agente preparano blocchi che l'agente host MCP traduce, quindi usano Co-op Translator per ricostruire il Markdown o il notebook finale.

## Passaggio 1: installa e configura Co-op Translator

Installa Co-op Translator nell'ambiente Python che userà il client MCP:

```bash
pip install co-op-translator
```

Per lo sviluppo locale da questo repository, installa il pacchetto in modalità modificabile:

```bash
pip install -e .
```

Scegli la modalità di traduzione che userà il client MCP:

| Modalità | Da usare per | Credenziali |
| --- | --- | --- |
| Basata su provider | Co-op Translator chiama `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, oppure `run_translation`. | La traduzione richiede Azure OpenAI, OpenAI o Anthropic. La traduzione delle immagini richiede anche un provider di immagini. |
| Assistita dall'agente | L'agente host MCP traduce i blocchi restituiti da `start_markdown_agent_translation` oppure `start_notebook_agent_translation`. | Per i blocchi Markdown o dei notebook non sono necessarie credenziali di provider LLM di Co-op Translator. La traduzione delle immagini non è ancora supportata dalla modalità assistita dall'agente. |

Se inizi traducendo contenuti Markdown o notebook all'interno di un agente come Codex o Claude Code, comincia con la modalità assistita dall'agente. Usa la modalità basata su provider quando vuoi che sia Co-op Translator a chiamare i provider configurati, quando traduci immagini o quando esegui traduzioni a livello di repository come con la CLI.

Configura un provider per i flussi di lavoro basati su provider:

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

Per le immagini, il valore predefinito è [GPT-6.1 Terra su Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Per usare separatamente l'OCR, configura Document Intelligence Read come segue.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! nota
    La modalità assistita dall'agente supporta attualmente il Markdown e le celle Markdown dei notebook. La traduzione delle immagini continua a usare la pipeline di traduzione delle immagini basata su provider con il provider di immagini selezionato.

## Passaggio 2: configura il client MCP

Per la normale configurazione `stdio` locale, aggiungi Co-op Translator alla configurazione del client MCP. Il client avvierà e arresterà automaticamente il processo.

Configurazione del pacchetto installato:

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

Configurazione del checkout del codice sorgente su Windows:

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

Configurazione del checkout del codice sorgente su macOS o Linux:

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

Dopo aver modificato la configurazione del client MCP, riavvia o ricarica il client affinché possa rilevare il nuovo server.

## Passaggio 3: verifica il server nel client

Chiedi al client MCP di elencare gli strumenti disponibili oppure, per iniziare, chiama uno degli strumenti di sola lettura:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

Prime verifiche utili:

| Strumento | Cosa verificare |
| --- | --- |
| `get_api_overview` | Conferma che il server sia raggiungibile e mostra i flussi di lavoro disponibili. |
| `list_supported_languages` | Conferma che i dati linguistici del pacchetto possano essere caricati. |
| `get_configuration_status` | Conferma la disponibilità dei provider LLM e Vision senza esporre i valori segreti. |

## Passaggio 4: scegli un flusso di lavoro

### Tradurre singoli file o documenti

Usa gli strumenti per contenuti basati su provider quando il client MCP dispone già del contenuto del documento o del percorso di un'immagine e vuoi che Co-op Translator chiami i provider di traduzione configurati.

Per il Markdown:

1. Chiama `translate_markdown_content` con `document`, `language_code`e, facoltativamente, `source_path`.
2. Se il risultato tradotto verrà scritto in un layout di output di Co-op Translator, chiama `rewrite_markdown_paths`.
3. Lascia che il client scriva o restituisca il file `content`.

Per i notebook:

1. Chiama `translate_notebook_content` con il JSON del notebook e `language_code`.
2. Chiama `rewrite_notebook_paths` se i link del notebook tradotto devono essere adattati a un percorso di destinazione.
3. Scrivi o restituisci il JSON finale del notebook.

Per le immagini:

1. Chiama `translate_image_content` con `image_path`, `language_code`e, facoltativamente, `root_dir` oppure `fast_mode`.
2. Leggi il valore restituito `data_base64` e `mime_type`.
3. Se viene fornito `output_path` , l'immagine tradotta viene salvata anche in quel percorso.

Gli strumenti per contenuti non eseguono il rilevamento del progetto, l'aggiornamento dei metadati, l'aggiunta di dichiarazioni di non responsabilità o la riscrittura automatica dei percorsi. Se vuoi che l'agente host traduca blocchi Markdown o di notebook senza credenziali di provider LLM di Co-op Translator, usa il flusso di lavoro assistito dall'agente descritto di seguito.

### Tradurre con il modello dell'agente host

Usa gli strumenti assistiti dall'agente quando vuoi che sia l'agente host MCP, ad esempio un assistente di programmazione, a produrre il testo tradotto invece di configurare un provider LLM per Co-op Translator.

In un client MCP basato su chat, di norma non devi scrivere personalmente il JSON degli strumenti. Chiedi all'agente di usare il flusso di lavoro assistito dall'agente:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

Per i notebook, usa lo stesso schema:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

Se il client MCP supporta i prompt del server, usa `agent_assisted_markdown_translation_prompt` per fare in modo che il client carichi le stesse istruzioni del flusso di lavoro.

Per il Markdown:

1. Chiama `start_markdown_agent_translation` con `document`, `language_code`e, facoltativamente, `source_path`.
2. Traduci ogni blocco nell'agente host seguendo il blocco `prompt`.
3. Chiama `finish_markdown_agent_translation` con l'originale `job` e i blocchi tradotti usando `chunk_id` e `translated_text`.
4. Se il contenuto verrà scritto in un percorso di destinazione tradotto, chiama `rewrite_markdown_paths`.

Per i notebook:

1. Chiama `start_notebook_agent_translation` con il JSON del notebook e `language_code`.
2. Traduci ogni blocco nell'agente host.
3. Chiama `finish_notebook_agent_translation` con l'originale `job` e i blocchi tradotti.
4. Chiama `rewrite_notebook_paths` se i link del notebook tradotto devono essere adattati al percorso di destinazione.

Gli strumenti assistiti dall'agente non chiamano il provider LLM configurato tramite Co-op Translator. La traduzione dei blocchi restituiti è responsabilità dell'agente host. Co-op Translator gestisce la suddivisione del Markdown in blocchi, la conservazione dei segnaposto, la ricostruzione del frontmatter, la sostituzione delle celle del notebook e la normalizzazione successiva alla traduzione.

### Tradurre un intero repository

Usa `run_translation` quando l'utente vuole che Co-op Translator funzioni come la `translate` CLI.

La traduzione del repository è impostata per impostazione predefinita su `dry_run=true` così un agente può esaminare l'ambito prima di modificare i file:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

Il risultato `run_translation` include un array `events` con eventi di avanzamento con versione. I client MCP dovrebbero usare campi come
`co-op.translation.event.v1` e
invece di `type`, `stage_key`, `completed`, `total`e `current_path` analizzare il testo acquisito dalla console. Passa
per scrivere anche questi eventi `json_events_path` in un file NDJSON.
Per consentire le scritture, il chiamante deve impostare entrambi

e `dry_run=false` è esposto come alias di compatibilità per `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` Esaminare l'output tradotto `run_translation`.

### Usa

per controlli deterministici che non richiedono credenziali LLM o Vision: `run_review` nota «Beta»

!!! MCP espone l'API beta
    . È sicura per i flussi di lavoro di revisione in sola lettura, ma i controlli di revisione e gli schemi dei problemi possono evolversi. `run_review` Il risultato include il testo acquisito e, quando disponibile, un riepilogo strutturato della revisione.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

Esecuzioni manuali del server

## Le esecuzioni manuali servono principalmente per il debug o per i trasporti che si comportano come server a esecuzione prolungata.

Esegui il debug del server stdio predefinito:

Esegui da un checkout del codice sorgente:

```bash
co-op-translator-mcp
```

Avvia un server HTTP o SSE a esecuzione prolungata:

```bash
python -m co_op_translator.mcp.server
```

Per le integrazioni locali con editor e agenti, è preferibile usare la configurazione

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

gestita dal client descritta nel passaggio 2. `stdio` Strumenti

## Strumento

| Scopo | Scrive file | Traduci una stringa Markdown. |
| --- | --- | --- |
| `translate_markdown_content` | No | Traduci le celle Markdown nel JSON del notebook. |
| `translate_notebook_content` | No | Traduci il testo in un'immagine e restituisci i dati dell'immagine in base64. |
| `translate_image_content` | Facoltativo, solo se viene fornito | è fornito `output_path` Prepara blocchi Markdown da far tradurre all'agente host senza credenziali LLM di Co-op Translator. |
| `start_markdown_agent_translation` | No | Ricostruisci il Markdown dai blocchi tradotti dall'agente host. |
| `finish_markdown_agent_translation` | No | Prepara blocchi delle celle Markdown del notebook da far tradurre all'agente host. |
| `start_notebook_agent_translation` | No | Ricostruisci il JSON del notebook dai blocchi tradotti dall'agente host. |
| `finish_notebook_agent_translation` | No | Riscrivi i percorsi nel corpo del Markdown e nel frontmatter per un percorso di destinazione tradotto. |
| `rewrite_markdown_paths` | No | Riscrivi i percorsi nelle celle Markdown del notebook. |
| `rewrite_notebook_paths` | No | Esegui una traduzione a livello di progetto come con la CLI. |
| `run_translation` | Sì, quando | e `dry_run=false` Alias di compatibilità per `confirm_write=true` |
| `translate_project` | Sì, quando `run_translation`. | e `dry_run=false` Esegui controlli di revisione deterministici. `confirm_write=true` |
| `run_review` | No | Indica i provider LLM e Vision configurati senza esporre segreti. |
| `get_configuration_status` | No | Elenca i codici delle lingue di destinazione supportate. |
| `list_supported_languages` | No | Descrivi i flussi di lavoro e gli strumenti MCP disponibili. |
| `get_api_overview` | No | Risorse |

## URI della risorsa

| Scopo | Panoramica JSON dei flussi di lavoro e degli strumenti. |
| --- | --- |
| `co-op://api` | Elenco JSON dei codici delle lingue supportate. |
| `co-op://supported-languages` | Riepilogo JSON della disponibilità dei provider senza segreti. |
| `co-op://configuration` | Prompt |

## Prompt

| Scopo | Guida un client MCP nella traduzione di contenuti e nella riscrittura facoltativa dei percorsi. |
| --- | --- |
| `translate_markdown_document_prompt` | Guida un client MCP nella traduzione Markdown tramite l'agente host, senza credenziali di provider LLM di Co-op Translator. |
| `agent_assisted_markdown_translation_prompt` | Guida un client MCP nella traduzione di un repository, iniziando con un'esecuzione di prova. |
| `translate_repository_prompt` | Esempi da copiare e incollare |

## Tradurre contenuti Markdown:

Riscrivere i link del Markdown tradotto:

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

Tradurre Markdown con il modello dell'agente host:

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

Dopo che l'agente host ha tradotto ogni blocco restituito, completa l'operazione con l'intero oggetto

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

restituito da `job` Anteprima della traduzione del repository: `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

Risoluzione dei problemi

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

## Problema

| Cosa provare | Il client MCP non riesce a trovare |
| --- | --- |
| Usa il percorso assoluto dell'eseguibile Python e la configurazione `co-op-translator-mcp`. | del checkout del codice sorgente. `["-m", "co_op_translator.mcp.server"]` Il server è elencato, ma la traduzione non riesce. |
| Chiama | e verifica che un provider LLM sia disponibile. `get_configuration_status` Vuoi tradurre contenuti Markdown o notebook senza credenziali del provider. |
| Usa | o gli strumenti equivalenti per notebook, così che l'agente host traduca i blocchi. `start_markdown_agent_translation` / `finish_markdown_agent_translation` La traduzione delle immagini non riesce. |
| Verifica le credenziali del provider di immagini selezionato e chiama | La traduzione del repository non scrive i file. `get_configuration_status`. |
| Imposta | e `dry_run=false` solo dopo l'approvazione esplicita dell'utente. `confirm_write=true` Le modifiche alla configurazione del client non vengono visualizzate. |
| Riavvia o ricarica il client MCP. | Note sulla sicurezza |

## Le chiamate agli strumenti MCP sono controllate dal modello dell'applicazione host, quindi la traduzione dei repository è impostata per impostazione predefinita sull'esecuzione di prova.

- MCP tool calls are model-controlled by the host application, so repository translation is dry-run by default.
- Richiedi l’approvazione esplicita dell’utente prima di impostare `confirm_write=true`.
- Lo strumento di stato della configurazione non restituisce chiavi API, endpoint o altri valori segreti.
- La traduzione delle immagini restituisce dati immagine in base64. Le immagini di grandi dimensioni possono generare risposte dello strumento molto lunghe.
- Gli strumenti assistiti da agenti restituiscono frammenti di origine e prompt all’host MCP. Usali solo con contenuti che l’utente è disposto a inviare al modello dell’agente di quell’host.
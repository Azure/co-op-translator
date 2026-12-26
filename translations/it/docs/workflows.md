# Scegli il tuo flusso di lavoro

Co-op Translator può essere utilizzato in tre modi: CLI, API Python e server MCP. Offrono le stesse funzionalità di traduzione, ma ciascuno si adatta a un flusso di lavoro diverso.

Usa questa pagina per decidere da dove iniziare.

**Se modifichi le traduzioni manualmente:** i flussi di lavoro predefiniti con CLI e Actions traducono nuovamente per intero i file sorgente modificati, quindi le tue formulazioni in quei file potrebbero essere sovrascritte. Esamina le differenze prima di accettare un aggiornamento. Per preservare a livello di blocco Markdown le modifiche accettate, usa il provider facoltativo dello stato di traduzione dell'API [Python](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Decisione rapida

| Se vuoi... | Usa | Inizia qui |
| --- | --- | --- |
| Tradurre o revisionare un repository da un terminale | CLI | [Riferimento CLI](cli.md) |
| Aggiungere la traduzione a uno script Python, servizio, notebook o processo CI | API Python | [API Python](api.md) |
| Affidare a un agente AI la traduzione o la sincronizzazione della documentazione di un repository | Skill per agenti | [Flusso di lavoro con agenti AI](agents.md) |
| Consentire a un editor o client compatibile con MCP di usare gli strumenti di traduzione | Server MCP | [Server MCP](mcp.md) |
| Tradurre un singolo documento Markdown, notebook o immagine già caricati nella tua app | API Python o server MCP | [API Python](api.md) oppure [Server MCP](mcp.md) |
| Tradurre un intero repository con cartelle di output e metadati standard | CLI o `run_translation` | [Riferimento CLI](cli.md) oppure [API Python](api.md) |

## Quando usare la CLI

Scegli la CLI quando una persona o un processo CI gestisce la traduzione del repository da una shell.

La CLI è la soluzione più diretta quando vuoi che Co-op Translator individui i file del progetto, crei gli output tradotti, mantenga la struttura del progetto, aggiorni i metadati ed esegua comandi di revisione.

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

Questo esempio traduce Markdown e notebook. Aggiungi `-img` solo dopo aver configurato un provider per le immagini [un provider per le immagini](configuration.md#azure-ai-vision). Per una prima esecuzione limitata a Markdown, segui [La tua prima traduzione](first-translation.md).

Ideale se:

- Stai traducendo un repository dal terminale.
- Vuoi un comando ripetibile per i flussi di lavoro CI o di rilascio.
- Vuoi funzioni integrate per individuare i progetti, definire i percorsi di output, gestire i metadati, ripulire e revisionare.
- Preferisci un'interfaccia a comandi anziché scrivere codice Python.

## Quando usare l'API Python

Scegli l'API Python quando vuoi che il tuo codice controlli il flusso di lavoro.

L'API è utile per applicazioni, script di automazione, notebook, servizi e pipeline personalizzate. Ti consente di chiamare API di traduzione dei contenuti di basso livello per singoli file oppure di eseguire la stessa orchestrazione a livello di repository usata dalla CLI.

Traduci un singolo documento Markdown e scegli dove salvarlo:

```python
import asyncio
from pathlib import Path

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


async def main() -> None:
    source_path = Path("docs/guide.md")
    target_path = Path("translations/ko/docs/guide.md")

    translated = await translate_markdown_content(
        source_path.read_text(encoding="utf-8"),
        "ko",
        {"source_path": source_path},
    )

    rewritten = rewrite_markdown_paths(
        translated,
        source_path=source_path,
        target_path=target_path,
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

Esegui una traduzione di un repository da Python:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    notebook=True,
    images=False,
    dry_run=True,
)
```

Ideale se:

- La tua applicazione legge già file, buffer, notebook o byte di immagini.
- Hai bisogno di flussi personalizzati per la convalida, l'archiviazione, la registrazione, i nuovi tentativi o l'approvazione.
- Vuoi tradurre un singolo documento, notebook o immagine senza elaborare un intero repository.
- Vuoi tradurre un repository, ma usando l'automazione Python invece di un comando shell.

## Quando usare il server MCP

Scegli il server MCP quando vuoi che un agente, un editor o un client compatibile con MCP utilizzi gli strumenti di Co-op Translator.

Nella normale configurazione locale, l'utente non deve mantenere manualmente in esecuzione un server. Il client MCP lo avvia `co-op-translator-mcp` all'occorrenza `stdio` quando ha bisogno degli strumenti.

Esempi di richieste che un agente potrebbe gestire:

- «Traduci questo file Markdown in coreano e mantieni corretti i collegamenti.»
- «Traduci questo file Markdown in coreano con il flusso di lavoro MCP assistito dall'agente, usando il tuo modello per i segmenti tradotti.»
- «Traduci questo notebook in coreano, conserva le celle di codice e usa Co-op Translator MCP per ricostruire il notebook.»
- «Traduci il testo di questa immagine in giapponese e salva il risultato.»
- «Esegui una simulazione della traduzione di un repository in spagnolo e dimmi cosa cambierebbe.»
- «Verifica se l'output della traduzione coreana è aggiornato.»

Per Markdown e notebook, MCP può funzionare in due modalità:

| Modalità | Da usare quando | Strumenti principali |
| --- | --- | --- |
| Assistita dall'agente | L'agente host MCP deve tradurre i segmenti usando il proprio modello, senza credenziali per un provider LLM di Co-op Translator. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Con provider | Co-op Translator deve chiamare direttamente Azure OpenAI, OpenAI o Anthropic. | `translate_markdown_content`, `translate_notebook_content` |

Struttura della chiamata allo strumento Markdown di MCP con provider:

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Setup\n\nInstall Co-op Translator first.",
    "language_code": "ko",
    "options": {
      "source_path": "docs/setup.md"
    }
  }
}
```

Struttura della chiamata allo strumento per le immagini di MCP:

```json
{
  "tool": "translate_image_content",
  "arguments": {
    "image_path": "assets/architecture.png",
    "language_code": "ko",
    "output_path": "translated_images/ko/assets/architecture.png"
  }
}
```

Per impostazione predefinita, tramite MCP la traduzione del repository viene eseguita in modalità simulazione:

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": ["ko"],
    "translate_markdown": true,
    "translate_notebooks": true,
    "translate_images": false,
    "dry_run": true
  }
}
```

Ideale se:

- Vuoi flussi di lavoro di traduzione in linguaggio naturale all'interno di un agente o di un editor.
- Vuoi tradurre Markdown o notebook in cui il modello dell'agente host traduce i segmenti preparati.
- Vuoi che l'agente traduca contenuti selezionati anziché un intero repository.
- Vuoi un passaggio di approvazione prima di apportare modifiche all'intero repository.
- Vuoi un'unica interfaccia che metta a disposizione strumenti per Markdown, notebook, immagini, revisione e riscrittura dei percorsi.

## Come si integrano

La CLI è la scelta predefinita migliore per chi traduce repository. L'API Python è la scelta migliore quando il flusso di lavoro è gestito dal tuo codice. Il server MCP è la scelta migliore quando il flusso di lavoro è gestito da un agente o da un editor.

Tutti e tre i percorsi usano la stessa API pubblica di Co-op Translator: puoi iniziare con la CLI, passare in seguito all'automazione con Python e mettere le stesse funzionalità a disposizione dei client MCP quando ti servono flussi di lavoro gestiti da agenti.
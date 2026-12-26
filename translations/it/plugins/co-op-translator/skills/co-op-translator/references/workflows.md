# Comandi del workflow

Esegui i comandi con l'ambiente Python del progetto e dalla radice dei sorgenti,
a meno che non venga specificata una radice esplicita. Sostituisci le lingue di esempio con quelle
selezionate dall'utente.

## Traduzione e sincronizzazione del repository

Per Markdown e notebook nel layout `translations/<lang>/` predefinito:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

Usa solo `-md` quando i notebook non rientrano nell'ambito. Senza un flag del tipo di contenuto,
la traduzione include le immagini e richiede la configurazione di Vision.
La CLI di revisione controlla insieme Markdown e notebook; usa `run_review` con
tipi espliciti quando serve una revisione più circoscritta. La revisione restituisce uno stato di uscita non zero
oppure solleva `RuntimeError` tramite Python, quando rileva errori. Esamina
i problemi segnalati prima di considerarli un errore di esecuzione.

Il secondo comando effettua chiamate al provider e scrive file. La normale orchestrazione
può anche aggiornare le tabelle delle lingue nel README, migrare le cartelle linguistiche legacy e
ripulire le traduzioni orfane. Esamina il diff finale. `-y` rimuove i
prompt interattivi; non amplia le autorizzazioni dell'utente.

L'avanzamento strutturato usa `co-op.translation.event.v1`. Leggi `type`, `stage_key`,
`language`, `current_path`, `completed`, e `total` quando presenti. I conteggi sono
specifici per fase. Esamina gli errori e la revisione finale, non solo l'ultimo evento.
`--dry-run` non scrive un file degli eventi.

Per layout personalizzati, usa l'API pubblica. Funziona senza dipendere da flag CLI più recenti per la directory
di output:

```python
from co_op_translator.api import run_review, run_translation

settings = dict(
    language_codes="ko ja",
    root_dir="./docs",
    translations_dir="i18n",
    markdown=True,
)
run_translation(**settings, dry_run=True)
# After checking the preview, run these in the same environment:
run_translation(**settings, json_events_path="translation-events.ndjson")
run_translation(**settings, dry_run=True)
run_review(**settings)
```

Esamina attentamente i layout personalizzati: se una diagnostica tratta le traduzioni generate
come file sorgente, controlla il rilevamento e le esclusioni prima di interpretare il conteggio.
Non eliminare traduzioni né sopprimere un'intera categoria di avvisi per far superare la revisione.

Per MCP esistente, chiama `run_translation` con le stesse impostazioni e
`dry_run=true`. Per eseguire il lavoro già autorizzato, imposta `dry_run=false` e
`confirm_write=true`. Esamina `ok`, `error`, e `events`. Usa `run_review`
in seguito. I nomi degli strumenti possono avere uno spazio dei nomi specifico dell'host.

## Markdown assistito da agenti

L'API pubblica Python e MCP usano lo stesso contratto prepare//
finish. Con Python, salva il job e i blocchi tradotti come JSON UTF-8 fuori dall'ambito della scansione dei sorgenti se
comandi separati devono condividere lo stato. Non mantenere lo stato del job solo in memoria
tra processi shell.

```python
from co_op_translator.api import (
    start_markdown_agent_translation,
    finish_markdown_agent_translation,
)

job = start_markdown_agent_translation(
    document=source_text,
    language_code="ko",
    source_path="docs/guide.md",
)
# Read job["chunks"]. Translate each chunk["source"] using chunk["prompt"].
# Keep every placeholder exactly as returned. Use chunk["id"] as chunk_id.
translated_chunks = [
    {"chunk_id": chunk_id, "translated_text": translated_text}
    for chunk_id, translated_text in completed_translations
]
result = finish_markdown_agent_translation(job, translated_chunks)
# Inspect result["warnings"], then use result["content"].
```

`source_text` e `completed_translations` sopra sono i sorgenti e le traduzioni effettive
fornite dall'agente host. Non costituiscono un ciclo automatico del provider.
Se la destinazione modifica i percorsi relativi, chiama `rewrite_markdown_paths`
prima di salvare ed esamina gli esempi di codice riscritti:

```python
from co_op_translator.api import rewrite_markdown_paths

content = rewrite_markdown_paths(
    result["content"],
    source_path="docs/guide.md",
    target_path="translations/ko/docs/guide.md",
    policy={
        "language_code": "ko",
        "root_dir": ".",
        "translations_dir": "translations",
        "translation_types": ["markdown"],
    },
)
```

Con MCP, invia l'intero originale `job` e i blocchi tradotti a
`finish_markdown_agent_translation`, quindi scrivi il valore restituito `content`.

## Notebook assistiti da agenti

Usa `start_notebook_agent_translation(notebook, language_code, source_path)` e
`finish_notebook_agent_translation(job, translated_chunks)` al loro posto. Traduci
i blocchi delle celle Markdown restituiti. Mantieni gli ID delle celle, il codice, gli output, i conteggi
di esecuzione e i metadati del notebook. Usa `rewrite_notebook_paths` per i percorsi modificati.
Il risultato finish memorizza la stringa JSON in `result["notebook"]`; Markdown
usa `result["content"]`. Esamina `result["warnings"]`, analizza il JSON del notebook
e confronta con la sorgente le celle non Markdown.

## Configurazione e riferimento aggiornato

Usa la configurazione esistente. I batch del repository richiedono credenziali Azure OpenAI, OpenAI o
Anthropic; il testo nelle immagini richiede inoltre Azure AI Vision. La modalità agente host
descritta sopra non usa tali credenziali del provider.

- [Configurazione del provider](https://azure.github.io/co-op-translator/configuration/)
- [API Python](https://azure.github.io/co-op-translator/api/)
- [Configurazione e strumenti MCP](https://azure.github.io/co-op-translator/mcp/)
- [Riferimento CLI](https://azure.github.io/co-op-translator/cli/)

Consulta la guida della versione installata e questi riferimenti quando il comportamento è diverso.
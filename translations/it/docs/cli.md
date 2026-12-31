# Riferimento CLI

Co-op Translator installa i seguenti comandi da riga di comando:

- `translate`
- `evaluate`
- `migrate-links`
- `co-op-review`
- `co-op-translator-mcp`

I comandi `translate`, `evaluate`, `migrate-links`, e `co-op-review` vengono instradati tramite `co_op_translator.__main__`, che seleziona l'implementazione del comando in base al nome dello script invocato. Il server MCP usa `co_op_translator.mcp.server` direttamente.

Se devi scegliere tra CLI, API Python e MCP, inizia da [Scegli il flusso di lavoro](workflows.md).

## Output della console

Nei terminali interattivi, Rich formatta l'intestazione dei comandi, l'avanzamento e i riepiloghi. In CI e negli output non interattivi viene usato automaticamente il testo semplice.

Imposta `CO_OP_TRANSLATOR_OUTPUT_STYLE=plain` per forzare l'output in testo semplice, oppure `CO_OP_TRANSLATOR_OUTPUT_STYLE=rich` per forzare l'output Rich. Imposta `CO_OP_TRANSLATOR_NO_PROGRESS=1` per mantenere i riepiloghi e nascondere le barre di avanzamento in tempo reale.

Usa `translate --json-events progress.ndjson` quando un altro sistema deve ricevere
l'avanzamento leggibile automaticamente. La CLI continua a mostrare output rivolto agli utenti, mentre
il file NDJSON riceve eventi `co-op.translation.event.v1` con versione e
campi stabili come `type`, `stage_key`, `completed`, `total`, e
`current_path`.

## Primo utilizzo della CLI

Inizia da qui se usi Co-op Translator da un terminale:

1. Configura un provider LLM come descritto in [Configurazione](configuration.md).
2. Scegli il tipo di contenuto da tradurre.
3. Per prima cosa, esegui un comando mirato, ad esempio per tradurre solo file Markdown.
4. Usa `--dry-run` prima di apportare modifiche a repository di grandi dimensioni.
5. Usa `co-op-review` dopo la traduzione per controllare la struttura e l'aggiornamento dei contenuti.

| Obiettivo | Primo comando da provare |
| --- | --- |
| Tradurre documenti Markdown | `translate -l "ko" -md` |
| Tradurre notebook | `translate -l "ko" -nb` |
| Tradurre il testo nelle immagini | `translate -l "ko" -img` |
| Visualizzare in anteprima le modifiche senza scrivere file | `translate -l "ko" -md --dry-run` |
| Esaminare le traduzioni esistenti | `co-op-review -l "ko"` |
| Aggiornare i collegamenti nei notebook e nei file Markdown | `migrate-links -l "ko" --dry-run` |
| Esporre gli strumenti a un client MCP | Configura il [Server MCP](mcp.md) anziché eseguire direttamente i comandi CLI. |

## translate

Traduci file Markdown, notebook e testo nelle immagini in una o più lingue di destinazione.

```bash
translate -l "ko ja fr"
```

### Esempi comuni

Traduci solo i file Markdown:

```bash
translate -l "de" -md
```

Traduci solo i notebook:

```bash
translate -l "zh-CN" -nb
```

Scrivi le traduzioni della documentazione in `docs/i18n/<lang>/`:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md
```

`--source` è un alias di `--root-dir`, e `--output` è un alias di
`--translations-dir`come
`--source docs --output docs/i18n`viene risolto correttamente e automaticamente
dall'individuazione delle sorgenti. Lo stesso modello di percorsi viene usato per la traduzione,
la revisione e la migrazione dei collegamenti. L'output delle immagini rimane in
`<source>/translated_images/`. Senza `--output`, l'output di testo viene salvato per impostazione predefinita in
`<source>/translations/`.

Limita l'individuazione e fornisci la terminologia del progetto tramite un file di contesto UTF-8:

```bash
translate --source docs --output docs/i18n -l "ko" -md \
  --include "guides/**/*.md" --exclude "archive/**" \
  --context-file translation-context.md --non-interactive
```

Il contesto viene inserito dopo le regole obbligatorie di Co-op Translator per la protezione del Markdown,
quindi non può disattivare la conservazione del codice o delle destinazioni dei collegamenti.

Traduci Markdown e immagini:

```bash
translate -l "pt-BR" -md -img
```

Aggiorna le traduzioni esistenti eliminandole e ricreandole:

```bash
translate -l "ko" -u
```

Esegui senza richieste interattive:

```bash
translate -l "ko ja" -md -y
```

Salva i log:

```bash
translate -l "ko" -s
```

Scrivi eventi strutturati sull'avanzamento:

```bash
translate -l "ko ja" -md --json-events progress.ndjson
```

Crea un piano prima di un'esecuzione di grandi dimensioni:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md \
  --include "**/*.md" --dry-run --plan-json plan.json
```

Durante `--dry-run`, `--plan-json` è l'unico file di output richiesto che viene
scritto. Non sono necessarie credenziali del provider.

### Concorrenza per il testo

Usa `--concurrency` per elaborare contemporaneamente più coppie di file di testo e/lingue:

```bash
translate -l "ko ja fr" -md -nb --concurrency 4
```

Il valore predefinito è `1`, che mantiene l'esecuzione sequenziale. Il valore deve essere un numero intero
positivo. Il limite si applica, in ogni fase di testo, alle nuove traduzioni Markdown
e dei notebook e a quelle obsolete, ai nuovi tentativi di formattazione, `--fix`e alle lingue disponibili solo nel README.
I blocchi e le celle dei notebook all'interno di un file mantengono l'ordine di elaborazione esistente.
La concorrenza della traduzione delle immagini non cambia.

Scegli un valore compatibile con i limiti di richieste e token del provider; riducilo se
il provider limita le richieste. Questa impostazione limita i processi attivi per file/e
non `--dry-run` al minuto.
rimane una stima locale e non avvia alcun processo di

### Opzioni

| Opzione | Obbligatorio | Descrizione |
| --- | --- | --- |
| `-l`, `--language-codes` | Sì | Codici di lingua separati da spazi, ad esempio `"es fr de"`o `"all"`. |
| `-r`, `--root-dir`, `--source` | No | Directory radice delle sorgenti. Per impostazione predefinita, è la directory corrente. |
| `--translations-dir`, `--output` | No | Directory di output per i file Markdown e i notebook. I percorsi relativi vengono risolti all'interno della directory sorgente, a meno che non includano già il prefisso della directory sorgente; il valore predefinito è `translations`. |
| `--include` | No | Includi i percorsi sorgente che corrispondono a questo glob. Ripeti per più schemi. |
| `--exclude` | No | Escludi i percorsi sorgente che corrispondono a questo glob. Ripeti per più schemi. |
| `--context-file` | No | Istruzioni UTF-8 su terminologia e stile, applicate dopo le regole obbligatorie per la conservazione della sintassi. |
| `--concurrency` | No | Numero massimo di traduzioni simultanee di file di testo per/lingua. Intero positivo; il valore predefinito è `1`. |
| `-u`, `--update` | No | Elimina le traduzioni esistenti per le lingue selezionate e ricreale. |
| `-img`, `--images` | No | Traduci solo i file immagine. |
| `-md`, `--markdown` | No | Traduci solo i file Markdown. |
| `-nb`, `--notebook` | No | Traduci solo i file notebook Jupyter. |
| `-d`, `--debug` | No | Abilita la registrazione di debug nella console. |
| `-s`, `--save-logs` | No | Salva i log di livello DEBUG in `<root-dir>/logs/`. |
| `--json-events` | No | Scrivi gli eventi di avanzamento della traduzione in formato NDJSON, leggibile automaticamente. |
| `--plan-json` | No | Scrivi un piano di traduzione JSON con versione. L'opzione rimane attiva durante `--dry-run`. |
| `-x`, `--fix` | No | Ritraduci i file Markdown con un livello di affidabilità basso in base ai risultati delle valutazioni precedenti. |
| `-c`, `--min-confidence` | No | Soglia di affidabilità per `--fix`. Il valore predefinito è `0.7`. |
| `--add-disclaimer`, `--no-disclaimer` | No | Aggiungi o sopprimi le informative sulla traduzione automatica. Nella CLI sono abilitate per impostazione predefinita. |
| `-f`, `--fast` | No | Modalità veloce per immagini, deprecata. |
| `-y`, `--yes`, `--non-interactive` | No | Conferma automaticamente le richieste; utile in CI e nelle esecuzioni degli agenti. |
| `--repo-url` | No | URL del repository usato nell'avviso relativo allo sparse-checkout della tabella delle lingue del README. |
| `--migrate-language-folders` | No | Rinomina le cartelle alias obsolete, come `cn` o `tw`, usando le cartelle BCP 47 canoniche. |
| `--dry-run` | No | Visualizza in anteprima la migrazione delle cartelle delle lingue e le stime delle traduzioni senza scrivere file. |

Se non viene fornito alcun flag di tipo, `translate` elabora Markdown, notebook e immagini. Per le immagini, il modello predefinito è GPT-6.1 Terra su Azure OpenAI. [Configura Terra o seleziona un OCR separato](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

## evaluate

Valuta la qualità del Markdown tradotto per una lingua.

!!! warning "Sperimentale"
    `evaluate` è una funzionalità sperimentale. Può usare controlli della qualità basati su regole o su LLM, scrive i risultati della valutazione nei metadati della traduzione e il modello di valutazione e il comportamento dei metadati potrebbero cambiare.

```bash
evaluate -l "ko"
```

### Esempi comuni

Usa una soglia più rigorosa per i risultati con bassa affidabilità:

```bash
evaluate -l "es" -c 0.8
```

Esegui solo i controlli basati su regole:

```bash
evaluate -l "fr" -f
```

Esegui solo i controlli basati su LLM:

```bash
evaluate -l "ja" -D
```

### Opzioni

| Opzione | Obbligatorio | Descrizione |
| --- | --- | --- |
| `-l`, `--language-code` | Sì | Codice della lingua da valutare. I codici alias vengono normalizzati. |
| `-r`, `--root-dir` | No | Directory radice del progetto. Per impostazione predefinita, è la directory corrente. |
| `-c`, `--min-confidence` | No | Soglia usata per elencare le traduzioni con bassa affidabilità. Il valore predefinito è `0.7`. |
| `-d`, `--debug` | No | Abilita la registrazione di debug. |
| `-s`, `--save-logs` | No | Salva i log di livello DEBUG in `<root-dir>/logs/`. |
| `-f`, `--fast` | No | Solo valutazione basata su regole. |
| `-D`, `--deep` | No | Solo valutazione basata su LLM. |

Per impostazione predefinita, `evaluate` usa sia la valutazione basata su regole sia quella basata su LLM. I risultati vengono scritti nei metadati della traduzione e riepilogati nella console.

## co-op-review

Esegui controlli deterministici di manutenzione delle traduzioni senza credenziali API.

!!! note "Beta"
    `co-op-review` è un comando beta di revisione deterministica. Non chiama provider di modelli né scrive file, ma i controlli e lo schema dei risultati potrebbero evolvere.

```bash
co-op-review -l "ko"
```

### Esempi comuni

Esamina le traduzioni in coreano e giapponese dalla directory corrente:

```bash
co-op-review -l "ko ja"
```

Esamina una specifica directory radice del progetto:

```bash
co-op-review -l "fr" -r ./my-course
```

Esamina solo il README dopo una traduzione limitata al README:

```bash
translate -l "ko" --readme-only -y
co-op-review -l "ko" --readme-only --format github
```

`--readme-only` ignora gli altri documenti e i README nelle sottocartelle. Fallisce se manca il file radice
`README.md` . Se combinato con `--changed-from`, esamina solo il README
quando il file sorgente è stato modificato. La traduzione limitata al README lascia invariato il README sorgente,
compresi gli eventuali marcatori di sezioni condivise.

Esamina solo i file sorgente modificati rispetto a un riferimento di base:

```bash
co-op-review -l "ko" --changed-from origin/main
```

Stampa l'output in Markdown compatibile con GitHub per i riepiloghi CI:

```bash
co-op-review -l "ko ja" --changed-from origin/main --format github
```

Genera un rapporto di verifica JSON con versione:

```bash
co-op-review --source docs --output docs/i18n -l "ko" --format json
```

### Opzioni

| Opzione | Obbligatorio | Descrizione |
| --- | --- | --- |
| `-l`, `--language-code` | No | Codice della lingua da esaminare. Può essere specificato più volte o come valore separato da spazi. Per impostazione predefinita, vengono esaminate tutte le lingue di traduzione individuate. |
| `-r`, `--root-dir`, `--source` | No | Directory radice delle sorgenti. Per impostazione predefinita, è la directory corrente. |
| `--translations-dir`, `--output` | No | Directory di output delle traduzioni. Per impostazione predefinita, è `translations` all'interno della directory sorgente. |
| `--include` | No | Includi i percorsi sorgente che corrispondono a questo glob. Ripeti per più schemi. |
| `--exclude` | No | Escludi i percorsi sorgente che corrispondono a questo glob. Ripeti per più schemi. |
| `--changed-from` | No | Riferimento Git usato per limitare la revisione ai file sorgente modificati. |
| `--readme-only` | No | Esamina solo la traduzione del `README.md` nella directory radice. |
| `--format` | No | Formato di output: `text`, `github`, o `json`. Il valore predefinito è `text`. |

`co-op-review` controlla che non manchino traduzioni o che non siano obsolete, la struttura di Markdown e notebook,
i valori letterali del codice protetti, i collegamenti locali, i blocchi di testo mancanti o duplicati
e il testo inglese sospettosamente invariato. I controlli di completezza e di testo non tradotto
sono euristiche deterministiche: individuano output sospetti, ma
non dimostrano la qualità linguistica. I collegamenti mancanti e il testo sospetto generano avvisi
per impostazione predefinita; i problemi strutturali, di aggiornamento, di blocchi mancanti e di valori letterali protetti
causano il fallimento del comando.

## co-op-translator-mcp

Avvia il server MCP di Co-op Translator per agenti, editor e client compatibili con MCP.

```bash
co-op-translator-mcp
```

Il trasporto predefinito è `stdio`. Consulta la guida [Server MCP](mcp.md) per informazioni sulla configurazione del client, sugli strumenti, sulle risorse e sulla sicurezza.

### Opzioni

| Opzione | Obbligatorio | Descrizione |
| --- | --- | --- |
| `--transport` | No | trasporto MCP: `stdio`, `streamable-http`, oppure `sse`. Il valore predefinito è `stdio`. |

## migrate-links

Rielabora i file Markdown tradotti e aggiorna i collegamenti dei notebook in modo che puntino ai notebook tradotti, quando disponibili.

```bash
migrate-links -l "ko ja"
```

### Esempi comuni

Anteprima degli aggiornamenti dei collegamenti:

```bash
migrate-links -l "ko" --dry-run
```

Elabora tutte le lingue supportate senza chiedere conferma:

```bash
migrate-links -l "all" -y
```

Riscrivi i collegamenti solo quando esistono notebook tradotti:

```bash
migrate-links -l "ko" --no-fallback-to-original
```

### Opzioni

| Opzione | Obbligatorio | Descrizione |
| --- | --- | --- |
| `-l`, `--language-codes` | Sì | Codici lingua separati da spazi, oppure `"all"`. |
| `-r`, `--root-dir`, `--source` | No | Directory radice di origine. Il valore predefinito è la directory corrente. |
| `--translations-dir`, `--output` | No | Directory di output delle traduzioni. Il valore predefinito è `translations` all'interno della directory di origine. |
| `--include` | No | Includi i percorsi di origine che corrispondono a questo glob. Ripetilo per più schemi. |
| `--exclude` | No | Escludi i percorsi di origine che corrispondono a questo glob. Ripetilo per più schemi. |
| `--image-dir` | No | Directory delle immagini tradotte relativa alla radice. Il valore predefinito è `translated_images`. |
| `--dry-run` | No | Mostra i file che verrebbero modificati senza scrivere gli aggiornamenti. |
| `--fallback-to-original`, `--no-fallback-to-original` | No | Usa i collegamenti ai notebook originali quando mancano quelli tradotti. Attivo per impostazione predefinita. |
| `-d`, `--debug` | No | Abilita la registrazione di debug. |
| `-s`, `--save-logs` | No | Salva i log di livello DEBUG in `<root-dir>/logs/`. |
| `-y`, `--yes`, `--non-interactive` | No | Conferma automaticamente le richieste quando si elaborano tutte le lingue. |

## Schemi leggibili dalle macchine

Tutti i nomi degli schemi sono versionati. È possibile introdurre campi aggiuntivi all'interno di una
versione; i sistemi che li utilizzano devono ignorare i campi che non riconoscono.

- `co-op.translation.plan.v1` contiene `source`, `output`, `include`,
  `exclude`, `languages`, `new_files`, `outdated_files`, `current_files`,
  `estimated_words`, `estimated_tokens`, e `api_required`. Ogni elemento del file
  ha `file` e `language`. I piani API multi-radice racchiudono i singoli piani in
  `plans`.
- `co-op.translation.event.v1` è un oggetto JSON per ogni riga NDJSON. Ogni evento
  ha `schema`, `type`, `run_id`, e `timestamp`. A seconda di `type`, può
  includere `file`, `language`, `block`, `attempt`, l'avanzamento delle fasi, stime dei token
  e delle parole, oppure conteggi `translated` finali e `failed` . Gli eventi non includono mai
  credenziali, segreti dei provider, prompt o contenuti dei documenti
  tradotti.
- `co-op.translation.verification.v1` contiene la radice risolta, i file di origine,
  le lingue, lo stato, il numero di problemi, gli indicatori booleani di verifica e i record dei problemi.
  Gli indicatori booleani di verifica riguardano l'attualità dell'origine, la struttura Markdown,
  le euristiche di completezza, i valori letterali protetti e i collegamenti.

## Codici di uscita

I comandi destinati all'automazione utilizzano questi codici di uscita del processo:

| Codice | Significato |
| ---: | --- |
| `0` | Operazione riuscita. |
| `1` | Rilevamenti di convalida, inclusa una verifica non superata. |
| `2` | Errore parziale di traduzione dopo il completamento di altri file. |
| `3` | Configurazione o percorsi non validi, oppure configurazione obbligatoria del provider mancante. |
| `4` | Errore fatale durante l'esecuzione. |

I file completati e invariati vengono ignorati usando gli hash di origine, così un'esecuzione
interrotta riprende dal singolo file. I file non riusciti vengono ritentati alla
successiva esecuzione. Al momento non è disponibile la ripresa dello stato persistente a livello di blocco.

La traduzione Markdown protegge il codice recintato, rientrato e inline prima delle chiamate
al modello. Protegge anche gli URL(S) HTTP, le destinazioni dei frammenti GitHub, le destinazioni di link e immagini Markdown,
e gli attributi HTML. Le `href`/`src` etichette leggibili e il testo discorsivo restano disponibili per la traduzione. Mantieni i nomi delle variabili d'ambiente
e i comandi, i percorsi, i nomi dei prodotti e gli identificatori di programmazione all'interno di span di codice
oppure aggiungi regole esplicite di conservazione con
nel codice o aggiungi regole esplicite di conservazione con `--context-file`.

## Ambiente

Quando un comando richiede credenziali del provider, configura uno di questi insiemi di provider. `translate --dry-run` e `co-op-review` non richiedono credenziali del provider:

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

Per impostazione predefinita, le immagini vengono elaborate con [GPT-6.1 Terra su Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Per usare invece un OCR separato, configura Document Intelligence Read come segue.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

## Struttura dell'output

Le traduzioni del testo vengono scritte in:

```text
translations/<language-code>/<original-path>
```

L'output delle immagini tradotte viene scritto in:

```text
translated_images/<language-code>/<original-path>
```

Ad esempio, traducendo `README.md` e `docs/setup.md` in coreano si ottiene:

```text
translations/ko/README.md
translations/ko/docs/setup.md
```

## Esempi di comandi CLI da copiare e incollare

Traduci Markdown in tre lingue:

```bash
translate -l "ko ja fr" -md
```

Traduci solo i notebook:

```bash
translate -l "zh-CN" -nb
```

Traduci solo le immagini:

```bash
translate -l "pt-BR" -img
```

Visualizza in anteprima la traduzione Markdown senza scrivere file:

```bash
translate -l "de es" -md --dry-run
```

Correggi le traduzioni Markdown con un basso livello di affidabilità:

```bash
evaluate -l "ko" -c 0.8
translate -l "ko" --fix -c 0.8 -md
```

Esegui una traduzione Markdown compatibile con CI:

```bash
translate -l "ko ja" -md -y -s
```

Esamina l'output tradotto:

```bash
co-op-review -l "ko ja"
```

Visualizza in anteprima la migrazione dei collegamenti:

```bash
migrate-links -l "ko" --dry-run
```
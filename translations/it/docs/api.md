# API Python

L'API Python pubblica e stabile è esportata da `co_op_translator.api`. La maggior parte delle integrazioni utilizza uno di questi flussi di lavoro:

| Scenario | Quando usarlo | API principali |
| --- | --- | --- |
| Tradurre singoli file o documenti | L'applicazione legge il contenuto sorgente, chiama Co-op Translator per la traduzione e decide dove salvare il risultato. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Preparare contenuti per la traduzione da parte di un agente host | L'host MCP o il modello dell'applicazione traduce i segmenti, mentre Co-op Translator gestisce la suddivisione in segmenti e la ricomposizione. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Tradurre un intero repository | Vuoi che l'API Python si comporti come la CLI e gestisca individuazione, percorsi di output, metadati, pulizia e scrittura. | `run_translation` |

La maggior parte dei moduli di livello inferiore in `core`, `config`, `review`, e `utils` sono dettagli di implementazione utilizzati da questi punti di accesso dell'API.

I client MCP utilizzano la stessa API pubblica tramite il [Server MCP](mcp.md). Consulta questa pagina per chiamare Python direttamente e la guida MCP per esporre Co-op Translator a un agente o a un editor. Se devi scegliere tra CLI, API Python e MCP, inizia da [Scegli il tuo flusso di lavoro](workflows.md).

## Primo flusso di lavoro con l'API

Inizia da qui se chiami Co-op Translator dal codice Python:

1. Configura un provider LLM come descritto in [Configurazione](configuration.md), a meno che tu non debba solo preparare segmenti Markdown o notebook per la traduzione da parte di un agente host.
2. Decidi se la tua applicazione gestisce l'I/O.
3. Usa le API per i contenuti quando la tua applicazione legge e scrive singoli file.
4. Usa `run_translation` quando Co-op Translator deve elaborare un repository come la CLI.
5. Usa `run_review` dopo la traduzione se hai bisogno di controlli deterministici nell'automazione.

| Obiettivo | API da utilizzare |
| --- | --- |
| Tradurre una stringa o un file Markdown | `translate_markdown_content` |
| Tradurre i dati di un notebook | `translate_notebook_content` |
| Tradurre un'immagine | `translate_image_content` |
| Far tradurre segmenti Markdown o di notebook a un agente host | `start_markdown_agent_translation` o `start_notebook_agent_translation` |
| Riscrivere i link tradotti dopo aver scelto un percorso di output | `rewrite_markdown_paths` o `rewrite_notebook_paths` |
| Tradurre un intero repository | `run_translation` |
| Esaminare l'output tradotto | `run_review` |

## Scenario 1: tradurre singoli file o documenti

Usa questo flusso di lavoro quando hai già un file, un buffer dell'editor, i dati di un notebook, una richiesta MCP o un input di una pipeline personalizzata. Il tuo codice gestisce l'I/O:

1. Leggi il contenuto sorgente.
2. Chiama un'API di traduzione dei contenuti.
3. Facoltativamente, chiama un'API di riscrittura dei percorsi se il contenuto tradotto verrà scritto in una cartella di traduzione del progetto.
4. Salva o restituisci il risultato dalla tua applicazione.

Le API di traduzione dei contenuti non individuano i progetti, non scrivono metadati, non aggiungono avvertenze e non riscrivono automaticamente i link.

### File Markdown

```python
import asyncio
from pathlib import Path

from co_op_translator.api import (
    rewrite_markdown_paths,
    translate_markdown_content,
)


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
        policy={
            "language_code": "ko",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["markdown", "images"],
        },
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

Se il Markdown tradotto non verrà inserito nella struttura di un progetto Co-op Translator, salta `rewrite_markdown_paths` e salva direttamente la stringa tradotta.

### File notebook

```python
import asyncio
from pathlib import Path

from co_op_translator.api import (
    rewrite_notebook_paths,
    translate_notebook_content,
)


async def main() -> None:
    source_path = Path("docs/tutorial.ipynb")
    target_path = Path("translations/ja/docs/tutorial.ipynb")

    translated_json = await translate_notebook_content(
        source_path.read_text(encoding="utf-8"),
        "ja",
        {"source_path": source_path},
    )

    rewritten_json = rewrite_notebook_paths(
        translated_json,
        source_path=source_path,
        target_path=target_path,
        policy={
            "language_code": "ja",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["notebook", "images"],
        },
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten_json, encoding="utf-8")


asyncio.run(main())
```

`translate_notebook_content` traduce le celle Markdown e conserva quelle non Markdown. La riscrittura dei percorsi si applica solo alle celle Markdown.

### File immagine

```python
from pathlib import Path

from co_op_translator.api import translate_image_content

source_path = Path("docs/images/hero.png")
target_path = Path("translated_images/fr/hero.png")

translated_image = translate_image_content(
    source_path,
    "fr",
    {
        "root_dir": ".",
        "fast_mode": False,
    },
)

target_path.parent.mkdir(parents=True, exist_ok=True)
translated_image.save(target_path)
```

`translate_image_content` legge l'immagine sorgente e restituisce un `PIL.Image.Image`renderizzato. Non scrive metadati dell'immagine tradotta.

## Scenario 2: tradurre un intero repository

Usa questo flusso di lavoro quando vuoi che l'API Python si comporti come la `translate` CLI. `run_translation` individua i file supportati, traduce i tipi di contenuto selezionati, riscrive i percorsi, scrive i file di output, aggiorna i metadati ed esegue attività di manutenzione della traduzione, come la pulizia.

`run_translation` è il punto di accesso consigliato per l'orchestrazione dei progetti. `translate_project` è esportato come alias di compatibilità con lo stesso comportamento.

Traduci in coreano e giapponese i file Markdown del repository corrente:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

Traduci solo i notebook da una specifica directory principale del progetto:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

Visualizza in anteprima il volume di traduzione senza scrivere file:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

Specifica origine, output, individuazione e impostazioni del contesto per un'esecuzione con un agente:

```python
run_translation(
    language_codes="ko ja",
    source="docs",
    output="docs/i18n",
    include=["guides/**/*.md"],
    exclude=["archive/**"],
    markdown=True,
    context_file="translation-context.md",
    dry_run=True,
    plan_json_path="artifacts/translation-plan.json",
)
```

`source` e `output` sono alias di `root_dir` e `translations_dir`.
Il resolver dei percorsi condiviso esclude automaticamente una directory di output annidata
all'interno dell'origine. Una stringa di contesto o un file di contesto UTF-8 viene inserito dopo
le regole obbligatorie di conservazione della sintassi e prima del contenuto sorgente.

Traduci i file di testo in parallelo all'interno di ogni fase di traduzione:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` deve essere un intero positivo e il valore predefinito è `1`. Limita le
file/attività lingua, comprese le traduzioni obsolete e le lingue per cui è previsto solo il README.
Le immagini mantengono la concorrenza esistente, mentre le directory principali e i gruppi vengono comunque elaborati
in sequenza. Scegli un limite adeguato alle quote del tuo provider; non è un limitatore di
richieste al minuto. I risultati restano associati alla rispettiva coppia di
file/e lingua anche quando le attività terminano in ordine diverso.

Registra eventi di avanzamento strutturati per un'integrazione:

```python
from co_op_translator.api import TranslationEvent, run_translation


def on_event(event: TranslationEvent) -> None:
    payload = event.to_dict()
    # Store payload in your job-event table or stream it to your UI.


run_translation(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    progress_callback=on_event,
)
```

Gli eventi utilizzano lo schema versionato `co-op.translation.event.v1`. Le integrazioni dovrebbero
basarsi su campi stabili come `type` e `stage_key`, non sul testo
della console rivolto agli utenti o su `stage_label`. Ogni evento include `schema`, `type`,
`run_id`e `timestamp`; i campi specifici del tipo includono file e lingua,
blocco e tentativo di ripetizione, avanzamento della fase, stime e conteggi finali di traduzioni e
errori. Gli eventi non contengono credenziali del provider, prompt o
contenuti dei documenti tradotti.

Quando `plan_json_path` è impostato, il piano utilizza
`co-op.translation.plan.v1`. Registra i percorsi risolti, i criteri di inclusione ed esclusione,
le lingue, le coppie file-lingua nuove,/obsolete,/correnti, le stime e
se è necessario accedere al provider. Un piano con più directory principali contiene un `plans`
array di record, uno per directory principale.

Traduci più directory radice di contenuti in una sola chiamata:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

Scrivi le traduzioni in gruppi di output espliciti:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ja",
    markdown=True,
    groups=[
        ("./course-a", "./localized/course-a"),
        ("./course-b", "./localized/course-b"),
    ],
)
```

Usa un segnaposto per lingua quando ogni lingua deve contenere una sottodirectory annidata:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    groups=[
        ("./course", "./translations/<lang>/course"),
    ],
)
```

Se nessuno tra `markdown`, `notebook`, o `images` è impostato, l'API traduce tutti i tipi supportati: Markdown, notebook e immagini.

<a id="configure-markdown-recovery-models"></a>

**Configurare i modelli di recupero per Markdown**

Passa i nomi delle distribuzioni della prima risorsa Azure OpenAI configurata per scegliere
un modello principale e uno di recupero per un'esecuzione di traduzione Python.

```python
from co_op_translator.api import MarkdownModelOptions, run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    markdown_models=MarkdownModelOptions(
        primary_deployment="markdown-primary",
        recovery_deployment="markdown-recovery",
        max_recovery_calls=20,
    ),
)
```

Se la distribuzione principale non supera due volte i controlli dell'output del segmento, Co-op
Translator utilizza una volta la distribuzione di recupero per quel segmento. Se il traduttore
ha verificato l'inizio del segmento, invia solo la parte mancante. Il limite
si applica a tutti i file e i gruppi di questa esecuzione. Se vengono richieste più lingue,
il limite viene suddiviso equamente, assegnando eventuali chiamate aggiuntive nell'ordine delle
richieste. Se il numero di lingue supera il limite, ogni lingua può effettuare una chiamata,
finché resta disponibilità nel limite dell'esecuzione.

Quando la convalida della posizione di link o codice non riesce, il nuovo tentativo traduce i
frammenti di testo modificabili, li ricompone nel Markdown originale e convalida il
risultato. Con l'instradamento esplicito dei modelli Markdown, la convalida mantiene
l'ordine originale dei marcatori protetti di link e codice su ogni riga e rifiuta nuovo
codice Markdown introdotto al di fuori di tali marcatori.

### Conservare le modifiche umane accettate con un provider dello stato di traduzione

Per impostazione predefinita, Co-op Translator riprende a livello di file. I file completati con
hash sorgente corrispondenti vengono ignorati, mentre i file non riusciti vengono ritentati all'esecuzione
successiva. Se una sorgente Markdown è obsoleta, l'intero file tradotto viene rigenerato.
Al momento non è disponibile la ripresa persistente dello stato a livello di blocco. Le integrazioni ospitate
possono facoltativamente passare un `TranslationStateProvider` per conservare le modifiche umane
nei blocchi sorgente che non sono cambiati.

Il provider fornisce l'ultima coppia sorgente/e destinazione accettata e registra ogni nuova
versione candidata. L'accettazione resta responsabilità dell'integrazione, ad esempio
dopo l'unione di una richiesta pull di traduzione:

```python
from pathlib import Path

from co_op_translator.api import (
    TranslationBaseline,
    TranslationUpdate,
    run_translation,
)


class DatabaseTranslationState:
    def load_baseline(
        self,
        *,
        source_path: Path,
        translation_path: Path,
        language_code: str,
    ) -> TranslationBaseline | None:
        row = load_accepted_translation(
            source_path=source_path,
            translation_path=translation_path,
            language_code=language_code,
        )
        if row is None:
            return None
        return TranslationBaseline(
            source_text=row.source_text,
            target_text=row.target_text,
            revision=row.accepted_revision,
        )

    def record_candidate(
        self,
        *,
        source_path: Path,
        translation_path: Path,
        language_code: str,
        source_text: str,
        target_text: str,
        update: TranslationUpdate,
    ) -> None:
        save_translation_candidate(
            source_path=source_path,
            translation_path=translation_path,
            language_code=language_code,
            source_text=source_text,
            target_text=target_text,
            mode=update.mode,
            fallback_reason=update.fallback_reason,
        )


run_translation(
    language_codes="ko",
    root_dir="./course",
    markdown=True,
    translation_state_provider=DatabaseTranslationState(),
)
```

Per i file Markdown con una baseline accettata valida, Co-op Translator allinea
i blocchi Markdown di primo livello. I blocchi sorgente invariati riutilizzano i blocchi
tradotti correnti, comprese le modifiche apportate dalle persone; i blocchi sorgente modificati o aggiunti vengono inviati
per la traduzione; i blocchi sorgente eliminati vengono rimossi. Se l'allineamento è ambiguo,
la struttura di destinazione è cambiata, una traduzione di blocco non è valida o non è disponibile una baseline,
Co-op Translator torna in modo sicuro al percorso di traduzione esistente
dell'intero file.

Questa API memorizza lo stato di traduzione dei documenti, non una memoria di traduzione di frasi o
segmenti condivisa tra documenti. Attualmente si applica alla traduzione di progetti
Markdown. Il comportamento per notebook e immagini non cambia. Passare `update=True`
richiede comunque la rigenerazione completa.

Se non è possibile tradurre uno o più file, `run_translation` genera un'eccezione
`PartialTranslationError` al termine del flusso di lavoro del progetto invece di
segnalare un'esecuzione riuscita con output mancanti. I campi `translated`, `failed`,
e `errors` descrivono il risultato parziale. Le integrazioni dovrebbero conservare lo
stato di traduzione accettato in precedenza per i file non riusciti.

## Esaminare l'output tradotto

`run_review` esegue controlli deterministici della traduzione senza credenziali LLM o Vision.

!!! nota "Beta"
    `run_review` è un'API beta per la revisione deterministica. Non chiama provider di modelli né scrive file, ma gli schemi dei controlli e dei problemi possono evolvere.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

Dopo una traduzione limitata al README, usa lo stesso ambito per la revisione:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` esamina solo `README.md` all'interno di ogni directory radice sorgente configurata,
incluse le directory personalizzate `groups` e quelle di output. Gli altri documenti e i
README annidati sono esclusi. Se manca un README sorgente viene generato `ValueError`; i controlli di traduzione
non riusciti generano `RuntimeError`.

Esamina solo i file modificati rispetto a un riferimento di base e stampa l'output in formato GitHub:

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    changed_from="origin/main",
    output_format="github",
)
```

## Esempi di API da copiare e incollare

Traduci contenuti Markdown senza scrivere file:

```python
import asyncio

from co_op_translator.api import translate_markdown_content


async def main() -> None:
    translated = await translate_markdown_content(
        "# Hello\n\nWelcome to the course.",
        "ko",
    )
    print(translated)


asyncio.run(main())
```

La traduzione Markdown protegge i blocchi di codice delimitati, rientrati e in linea, gli URL HTTP(S) ,
le destinazioni dei frammenti GitHub, le destinazioni dei link e delle immagini Markdown e
`href`/`src` gli attributi HTML prima di inviare il testo al modello. Le etichette visibili dei link,
il testo HTML e la prosa circostante restano traducibili. Inserisci i nomi delle variabili
d'ambiente, i comandi shell, i percorsi dei file e gli identificatori di programmazione negli
intervalli di codice oppure fornisci istruzioni esplicite per conservarli tramite `context` o
`context_file`.

Traduci e riscrivi i link Markdown:

```python
import asyncio

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


async def main() -> None:
    translated = await translate_markdown_content(
        "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
        "ko",
        {"source_path": "docs/guide.md"},
    )
    rewritten = rewrite_markdown_paths(
        translated,
        source_path="docs/guide.md",
        target_path="translations/ko/docs/guide.md",
        policy={
            "language_code": "ko",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["markdown", "images"],
        },
    )
    print(rewritten)


asyncio.run(main())
```

Traduci un repository da Python:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

Traduci più directory radice:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=[
        "./docs",
        "./labs",
    ],
)
```

Conserva i termini del glossario:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    markdown=True,
    glossaries=[
        "Co-op Translator",
        "Azure AI Foundry",
        "GitHub Actions",
    ],
)
```

## Punti di accesso pubblici

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    finish_markdown_agent_translation,
    finish_notebook_agent_translation,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    start_markdown_agent_translation,
    start_notebook_agent_translation,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

::: co_op_translator.api.translate_markdown_content

::: co_op_translator.api.translate_notebook_content

::: co_op_translator.api.translate_image_content

::: co_op_translator.api.start_markdown_agent_translation

::: co_op_translator.api.finish_markdown_agent_translation

::: co_op_translator.api.start_notebook_agent_translation

::: co_op_translator.api.finish_notebook_agent_translation

::: co_op_translator.api.rewrite_markdown_paths

::: co_op_translator.api.rewrite_notebook_paths

::: co_op_translator.api.MarkdownTranslationOptions

::: co_op_translator.api.NotebookTranslationOptions

::: co_op_translator.api.ImageTranslationOptions

::: co_op_translator.api.TranslationBaseline

::: co_op_translator.api.TranslationStateProvider

::: co_op_translator.api.TranslationUpdate

::: co_op_translator.api.run_translation

::: co_op_translator.api.translate_project

::: co_op_translator.api.run_review

## API di traduzione dei contenuti

Le API di traduzione dei contenuti sono pensate per le integrazioni che hanno già i contenuti in memoria, come un'estensione dell'editor, uno strumento MCP, un elaboratore di notebook o una pipeline personalizzata.

| Funzione | Input | Output | File I/O | Note |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | No | Asincrona. Traduce solo contenuti Markdown. Non riscrive i link, non scrive metadati e non aggiunge avvertenze. |
| `translate_notebook_content` | JSON del notebook `str` o `dict` | JSON del notebook `str` | No | Asincrona. Traduce le celle Markdown e conserva quelle non Markdown. Non riscrive i link, non scrive metadati e non aggiunge avvertenze. |
| `translate_image_content` | Percorso dell'immagine | `PIL.Image.Image` | Legge solo l'immagine sorgente | Sincrona. Estrae e traduce il testo dell'immagine, quindi restituisce un'immagine renderizzata. Non salva i metadati dell'immagine tradotta. |

`translate_markdown_content` e `translate_notebook_content` accettano un `source_path` facoltativo tramite le rispettive opzioni. Il percorso viene passato al traduttore come contesto; spetta ai chiamanti riscriverlo in base al progetto dopo la traduzione.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

È possibile passare le stesse opzioni anche come dizionari:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## API di traduzione assistita da agenti

Le API assistite da agenti non chiamano il provider LLM configurato da Co-op Translator. Preparano porzioni di Markdown o notebook affinché un agente host le traduca, quindi ricostruiscono il contenuto finale dalle porzioni tradotte.

| Funzione | Scopo |
| --- | --- |
| `start_markdown_agent_translation` | Restituisce un'attività Markdown autonoma con porzioni, prompt e stato di ricostruzione. |
| `finish_markdown_agent_translation` | Ricostruisce il Markdown da un'attività e dalle porzioni tradotte dall'agente host. |
| `start_notebook_agent_translation` | Restituisce un'attività notebook con porzioni di celle Markdown da tradurre tramite un agente host. |
| `finish_notebook_agent_translation` | Ricostruisce il JSON del notebook preservando le celle di codice, gli output e i metadati. |

Questo flusso di lavoro è destinato principalmente agli host MCP. Se occorre tradurre un repository di produzione con Co-op Translator che gestisce le chiamate al provider, usare `translate_markdown_content`, `translate_notebook_content`, oppure `run_translation`.

## API di riscrittura dei percorsi

Le API di riscrittura dei percorsi non eseguono traduzioni. Aggiornano i link e i percorsi del frontmatter dopo che i chiamanti hanno individuato il percorso sorgente, il percorso di destinazione tradotto e la struttura del progetto.

| Funzione | Ambito | Note |
| --- | --- | --- |
| `rewrite_markdown_paths` | Corpo Markdown e frontmatter | Riscrive i link Markdown e i campi del frontmatter supportati relativi ai percorsi per una destinazione tradotta. |
| `rewrite_notebook_paths` | Celle Markdown nel JSON del notebook | Applica la riscrittura dei percorsi Markdown a ogni cella Markdown e lascia invariate le celle non Markdown. |

L'argomento `policy` può essere un dizionario con i seguenti campi:

| Campo | Obbligatorio | Scopo |
| --- | --- | --- |
| `language_code` | Sì | Codice della lingua di destinazione, ad esempio `"ko"` o `"pt-BR"`. |
| `root_dir` | No | Radice del progetto sorgente. Il valore predefinito è `"."`. |
| `translations_dir` | No | Directory di output della traduzione del testo. Il valore predefinito è `translations` in `root_dir`. |
| `translated_images_dir` | No | Directory di output delle immagini tradotte. Il valore predefinito è `translated_images` in `root_dir`. |
| `translation_types` | No | Tipi di traduzione abilitati. Per impostazione predefinita: Markdown, notebook e immagini. |
| `lang_subdir` | No | Sottodirectory facoltativa all'interno di ogni cartella della lingua. |

## Parametri di traduzione del progetto

| Parametro | Tipo | Predefinito | Scopo |
| --- | --- | --- | --- |
| `language_codes` | `str` | Obbligatorio | Codici delle lingue di destinazione separati da spazi, ad esempio `"ko ja fr"`, o `"all"`. I codici alias vengono normalizzati ai valori BCP 47 canonici. |
| `root_dir` | `str` | `"."` | Radice del progetto per una singola destinazione di traduzione. Ignorata se vengono forniti `root_dirs` o `groups` . |
| `source` | `str \| Path \| None` | `None` | Alias di `root_dir` per una singola destinazione di traduzione. |
| `update` | `bool` | `False` | Elimina e ricrea le traduzioni esistenti per le lingue selezionate. |
| `images` | `bool` | `False` | Includi la traduzione delle immagini con il provider [configurato](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Includi la traduzione Markdown. |
| `notebook` | `bool` | `False` | Includi la traduzione dei notebook Jupyter. |
| `debug` | `bool` | `False` | Abilita la registrazione di debug. |
| `save_logs` | `bool` | `False` | Salva i file di log di livello DEBUG nella directory radice `logs/` . |
| `yes` | `bool` | `True` | Conferma automaticamente i prompt per l'uso programmatico e in CI. |
| `add_disclaimer` | `bool` | `False` | Aggiungi avvisi di traduzione automatica al Markdown e ai notebook tradotti. |
| `translations_dir` | `str \| None` | `None` | Directory personalizzata di output per la traduzione del testo. I percorsi relativi vengono risolti rispetto a ciascuna radice. |
| `output` | `str \| Path \| None` | `None` | Alias di `translations_dir`. |
| `image_dir` | `str \| None` | `None` | Directory personalizzata di output per le immagini tradotte. I percorsi relativi vengono risolti rispetto a ciascuna radice. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Più radici che condividono le stesse impostazioni di output. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Coppie `(root_dir, translations_dir)` esplicite. Hanno la precedenza su `root_dirs`. |
| `repo_url` | `str \| None` | `None` | URL del repository usato per generare le indicazioni sulla tabella delle lingue del README. |
| `glossaries` | `Iterable[str] \| None` | `None` | Termini del glossario da preservare durante la traduzione. I duplicati e i termini vuoti vengono normalizzati. |
| `dry_run` | `bool` | `False` | Stima il volume di traduzione e visualizza in anteprima il comportamento della migrazione senza scrivere file. |
| `concurrency` | `int` | `1` | Numero massimo di traduzioni simultanee di file di testo/per lingua in ciascuna fase. Deve essere un intero positivo; non modifica la concorrenza delle immagini. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Nomi facoltativi delle distribuzioni Azure e budget complessivo per l'esecuzione per il recupero delle porzioni Markdown. |
| `include` | `Iterable[str] \| None` | `None` | Includi i percorsi sorgente che corrispondono a uno qualsiasi dei glob forniti. |
| `exclude` | `Iterable[str] \| None` | `None` | Escludi i percorsi sorgente che corrispondono a uno qualsiasi dei glob forniti. L'albero di output risolto viene sempre escluso se annidato all'interno della sorgente. |
| `context` | `str \| None` | `None` | Indicazioni terminologiche e stilistiche applicate dopo le regole sintattiche obbligatorie. |
| `context_file` | `str \| Path \| None` | `None` | File UTF-8 contenente il contesto della traduzione. Quando è impostato anche `context` , il contenuto del file viene aggiunto dopo di esso. |
| `progress_callback` | `Callable \| None` | `None` | Riceve oggetti `co-op.translation.event.v1` . |
| `json_events_path` | `str \| Path \| None` | `None` | Scrive gli eventi di avanzamento in formato NDJSON. Disabilitato durante un'esecuzione di prova. |
| `plan_json_path` | `str \| Path \| None` | `None` | Scrive un piano `co-op.translation.plan.v1` , anche durante un'esecuzione di prova. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | Adattatore facoltativo per la persistenza di baseline accettate e candidate per gli aggiornamenti incrementali Markdown. Se omesso, viene mantenuto il comportamento esistente di elaborazione dell'intero file. |

## Parametri di revisione

`run_review` rispecchia intenzionalmente la firma di `run_translation` ove possibile, così da consentire all'automazione di passare tra i flussi di lavoro di traduzione e revisione con diramazioni minime.

| Parametro | Tipo | Predefinito | Scopo |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | Cartelle delle lingue di destinazione da revisionare. Sono accettate stringhe separate da spazi e iterabili. `"all"` revisiona tutte le lingue di traduzione individuate. |
| `root_dir` | `str` | `"."` | Radice del progetto per una singola destinazione di revisione. Ignorata se vengono forniti `root_dirs` o `groups` . |
| `markdown` | `bool` | `False` | Includi i file sorgente Markdown e MDX. |
| `notebook` | `bool` | `False` | Includi i file sorgente dei notebook Jupyter. |
| `images` | `bool` | `False` | Riservato per mantenere la compatibilità con le opzioni di traduzione. I riferimenti ai link delle immagini vengono controllati dal Markdown. |
| `translations_dir` | `str \| None` | `None` | Directory personalizzata di output per la traduzione del testo. I percorsi relativi vengono risolti rispetto a ciascuna radice. |
| `include` | `Iterable[str] \| None` | `None` | Includi i percorsi sorgente che corrispondono a uno qualsiasi dei glob forniti. |
| `exclude` | `Iterable[str] \| None` | `None` | Escludi i percorsi sorgente che corrispondono a uno qualsiasi dei glob forniti. L'albero di output annidato viene escluso automaticamente. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Più radici che condividono le stesse impostazioni di output. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Coppie `(root_dir, translations_dir)` esplicite. Hanno la precedenza su `root_dirs`. |
| `changed_from` | `str \| None` | `None` | Riferimento Git usato per limitare la revisione ai file sorgente modificati. |
| `readme_only` | `bool` | `False` | Revisiona solo `README.md` all'interno di ciascuna radice sorgente. Se manca un README sorgente, viene generato `ValueError`. |
| `output_format` | `str` | `"text"` | Formato dell'output della revisione. Valori supportati: `"text"`, `"github"`, e `"json"`. |
| `fail_on_warnings` | `bool` | `False` | Considera gli avvisi come errori, oltre agli errori effettivi. |
| `debug` | `bool` | `False` | Abilita la registrazione di debug. |
| `save_logs` | `bool` | `False` | Salva i file di log di livello DEBUG nella directory radice `logs/` . |

Se non viene impostato nessuno tra `markdown`, `notebook`, o `images` , l'API revisiona Markdown, notebook e riferimenti ai link delle immagini, ove applicabile. La revisione non chiama un provider LLM e non richiede chiavi API.

L'output JSON della revisione usa `co-op.translation.verification.v1`. Riporta
i file sorgente e le lingue risolti, il numero di stati e di problemi, valori booleani per
l'aggiornamento delle sorgenti, la struttura Markdown, la completezza apparente, i
letterali protetti e i link, seguiti da record strutturati dei problemi. Il rilevamento di blocchi mancanti,
blocchi duplicati e prosa sospettata di non essere stata tradotta si basa su euristiche
deterministiche. Questi controlli segnalano probabili danni o omissioni, ma non misurano
la correttezza linguistica né la qualità stilistica.

## Requisiti di configurazione

Le API di traduzione basate su provider richiedono la configurazione del provider prima di tradurre:

- La traduzione di Markdown e notebook richiede un provider LLM. Configurare Azure OpenAI, OpenAI o Anthropic.
- La traduzione delle immagini usa il provider per immagini [configurato](configuration.md#azure-ai-vision).
- `run_translation` esegue controlli di connettività leggeri prima di avviare la traduzione del progetto.
- Le API assistite da agenti `start_*_agent_translation` e `finish_*_agent_translation` non chiamano i provider LLM di Co-op Translator. L'applicazione host o l'agente MCP traduce le porzioni preparate.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, e `run_review` sono deterministiche e non richiedono credenziali del provider.

Variabili Azure OpenAI obbligatorie:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Variabili OpenAI obbligatorie:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

Variabili Anthropic obbligatorie:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` e `ANTHROPIC_MAX_TOKENS` sono facoltativi. A partire da Co-op Translator 0.22.0, Microsoft Agent Framework è il client modello predefinito per tutti i provider. È ancora possibile selezionare temporaneamente Semantic Kernel con `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, ma ciò genera un avviso di deprecazione; vedere [la configurazione](configuration.md#model-client-backend) per il piano di rimozione graduale.

Per impostazione predefinita, le immagini usano [GPT-6.1 Terra su Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Per usare invece OCR separato, configurare Document Intelligence Read come segue.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` è deterministico e non richiede la configurazione di LLM o Azure AI Vision.

## Note sul comportamento

- Le API di traduzione dei contenuti mantengono la traduzione separata dalla riscrittura dei percorsi del progetto. Chiama `rewrite_markdown_paths` oppure `rewrite_notebook_paths` esplicitamente quando è necessario adattare i link relativi al progetto a una posizione di destinazione nei contenuti tradotti.
- Le API di orchestrazione del progetto aggiungono alla traduzione dei contenuti funzionalità relative al progetto, tra cui l'individuazione dei file, la scrittura, la riscrittura dei percorsi, i metadati, la pulizia e le note di esclusione facoltative.
- `run_translation` stampa riepiloghi sull'avanzamento e sulle stime tramite lo stesso reporter basato su Rich usato dalla CLI. L'output non interattivo ripiega sul testo semplice.
- `dry_run=True` calcola le stime usando aggiornamenti virtuali del README, ma non scrive il README né i file di traduzione.
- `groups` vengono elaborati in sequenza. Prima di iniziare, viene stampata una stima complessiva.
- Quando è selezionata la traduzione delle immagini, la mancanza della configurazione di Vision genera un errore prima dell'inizio della traduzione.
- Le cartelle linguistiche esistenti basate su alias vengono rilevate e possono essere migrate ai nomi canonici delle cartelle linguistiche durante l'esecuzione.
- `run_review` segnala l'assenza di file tradotti, metadati di traduzione mancanti o obsoleti, frontmatter Markdown malformato/blocchi di codice e JSON non valido nei notebook tradotti.
- `run_review` segnala per impostazione predefinita come avvisi i target mancanti dei link locali a Markdown e immagini.

## Percorso interno delle chiamate

L'API delega alla stessa implementazione di base usata dalla CLI:

Traduzione:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, oppure `translate_image_content` per la traduzione in memoria.
2. `co_op_translator.api.translation.rewrite_markdown_paths` oppure `rewrite_notebook_paths` per la post-elaborazione esplicita dei percorsi.
3. `co_op_translator.api.translation.run_translation` per l'orchestrazione completa del progetto.
4. `co_op_translator.config.Config`, `LLMConfig`, e `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Mixin dedicati alla traduzione del progetto per Markdown, notebook e immagini.
8. Traduttori di Markdown, notebook, testo e immagini in `co_op_translator.core`.

Revisione:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. Controlli deterministici in `co_op_translator.review.checks`

Le seguenti classi sono utili a chi si occupa della manutenzione, ma non sono esportate come API stabile a livello di pacchetto.

| Classe | Modulo | Responsabilità |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | Coordina la traduzione a livello di progetto, la gestione delle directory, la normalizzazione dei metadati per lingua e la delega ai traduttori di Markdown, notebook e immagini. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Esegue l'elaborazione asincrona dei file per Markdown, notebook e immagini, il rilevamento dei contenuti obsoleti e l'aggiornamento dei metadati di traduzione. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Orchestra la lettura dei file Markdown, la traduzione dei contenuti, la riscrittura dei percorsi, i metadati, le note di esclusione e la scrittura dei file. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | Orchestra la lettura dei file dei notebook, la traduzione delle celle Markdown, la riscrittura dei percorsi, i metadati, le note di esclusione e la scrittura dei file. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | Orchestra l'individuazione delle immagini sorgente, la traduzione delle immagini, i percorsi di output, i metadati e la scrittura dei file. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | Trova le coppie di file Markdown tradotti, valuta la qualità della traduzione e legge i metadati di affidabilità per i flussi di lavoro di correzione con bassa affidabilità. |
| `ReviewRunner` | `co_op_translator.review.runner` | Coordina i controlli di revisione deterministici tra file sorgente, lingue di destinazione e radici di traduzione configurate. |
| `ReviewTarget` | `co_op_translator.review.targets` | Descrive una radice sorgente e la directory di output delle traduzioni esaminata per tale radice. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | Rileva le cartelle linguistiche con alias legacy e prepara i piani di migrazione alle cartelle canoniche BCP 47. |
| `Config` | `co_op_translator.config.base_config` | Carica `.env` i file e verifica che i provider LLM richiesti e i provider Vision facoltativi siano configurati. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Rileva automaticamente Azure OpenAI, OpenAI o Anthropic, convalida le variabili d'ambiente richieste ed esegue i controlli di connettività dei provider. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | Rileva il provider di immagini selezionato ed esegue i controlli di connettività per la traduzione delle immagini. |
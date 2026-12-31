# Guida per i manutentori

Questa pagina riassume come sono collegati l’API, la CLI e il sito della documentazione.

## Confini dell’API pubblica

L’API Python stabile è esportata da:

```python
co_op_translator.api
```

L’API pubblica è organizzata in helper per la traduzione dei contenuti, helper per la riscrittura dei percorsi, orchestrazione dei progetti e revisione:

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

`TranslationStateProvider` è il confine di persistenza per le integrazioni ospitate.
Deve mantenere separati i candidati generati dalle baseline accettate, affinché una
traduzione non unita non possa diventare la fonte di verità.

Quando si aggiungono nuove API pubbliche, aggiornare:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- i test API pertinenti in `tests/co_op_translator/`, ad esempio `test_api.py` oppure `test_review_api.py`

Evitare di documentare i moduli `core` di livello inferiore come API stabili, a meno che il progetto non intenda supportarli direttamente.

## Punti di ingresso della CLI

Il pacchetto definisce questi script Poetry:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` effettua il dispatch in base al nome dello script:

- `translate` chiama `co_op_translator.cli.translate.translate_command`
- `evaluate` chiama `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` chiama `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` chiama `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` bypassa `__main__.py` e chiama `co_op_translator.mcp.server:main` direttamente.

Quando si aggiungono o modificano opzioni della CLI, aggiornare:

- il `src/co_op_translator/cli/*.py` comando pertinente
- `docs/cli.md`
- i test relativi alla CLI, se il comportamento cambia

## Server MCP

Il server MCP è implementato in:

```python
co_op_translator.mcp.server
```

Il server si serve intenzionalmente dell’API Python pubblica invece di chiamare i moduli `core` di livello inferiore. Mantenere intatto questo confine affinché i client MCP, i chiamanti Python e la CLI condividano lo stesso comportamento.

Quando si aggiungono o modificano strumenti MCP, aggiornare:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` se cambia la superficie dell’API pubblica

Gli strumenti di traduzione del repository possono essere richiamati dal modello tramite MCP e possono modificare molti file. Mantenere `dry_run=True` come impostazione predefinita e richiedere `confirm_write=True` prima della traduzione del progetto senza modalità dry-run.

## Flusso di traduzione

Il flusso di traduzione del progetto ad alto livello è il seguente:

1. Analizzare gli argomenti della CLI o i parametri dell’API.
2. Convalidare la configurazione LLM con `LLMConfig`.
3. Convalidare il provider di immagini configurato quando è selezionata la traduzione delle immagini.
4. Normalizzare i codici lingua.
5. Rilevare gli alias legacy delle cartelle delle lingue.
6. Stimare il volume della traduzione.
7. Aggiornare le sezioni sulle lingue del README/e sui corsi, se pertinente.
8. Delegare la traduzione del progetto a `ProjectTranslator`.
9. `ProjectTranslator` delega l’elaborazione dei file a `TranslationManager`.

`TranslationManager` è composto da mixin mirati per tipo di file:

- `ProjectMarkdownTranslationMixin` gestisce la lettura dei file Markdown, la traduzione dei contenuti, la riscrittura dei percorsi, i metadati, le note di esclusione di responsabilità e la scrittura.
- `ProjectNotebookTranslationMixin` gestisce la lettura dei file notebook, la traduzione delle celle Markdown, la riscrittura dei percorsi, i metadati, le note di esclusione di responsabilità e la scrittura.
- `ProjectImageTranslationMixin` gestisce il rilevamento delle immagini e l’estrazione del testo,/la traduzione, la scrittura delle immagini renderizzate e i metadati.

Le API dei contenuti di livello inferiore saltano il flusso di lavoro del progetto:

1. `translate_markdown_content` e `translate_notebook_content` traducono soltanto contenuti in memoria.
2. `translate_image_content` traduce il testo in una singola immagine e restituisce un oggetto immagine renderizzato.
3. `rewrite_markdown_paths` e `rewrite_notebook_paths` sono helper espliciti di post-elaborazione. Non eseguono traduzioni né scritture nel progetto.

## Flusso di revisione

Il flusso di revisione deterministico è il seguente:

1. Analizzare gli argomenti della CLI o i parametri dell’API.
2. Normalizzare i codici lingua richiesti.
3. Creare uno o più obiettivi di revisione a partire da `root_dir`, `root_dirs`, oppure `groups`.
4. Limitare facoltativamente i file sorgente con `--changed-from`.
5. Eseguire controlli deterministici sulla struttura, l’aggiornamento delle traduzioni, l’integrità Markdown e i percorsi locali di/immagini.
6. Stampare l’output in formato testo o Markdown con sintassi GitHub.
7. Uscire con un errore se vengono rilevati problemi durante la revisione.

Il flusso di revisione non richiede chiavi API ed è disponibile per i controlli locali o per la CI dei consumer attivata facoltativamente. Questo repository non esegue `co-op-review` automaticamente a ogni pull request.

## Aggiornamento delle dipendenze bloccate

Dopo aver modificato una dipendenza in `pyproject.toml`, eseguire `poetry lock` e rigenerare entrambe le esportazioni con `poetry-plugin-export`. Mantenere gli hash SHA-256.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

Mantenere `az-ai-healthcheck[vision]` e `pyjwt[crypto]` in `requirements.txt` se l’esportatore omette i nomi aggiuntivi. Eseguire `python -m pytest tests/test_dependency_manifests.py` per verificare le versioni, gli hash e le dipendenze aggiuntive rispetto al file di lock.

Gli ambienti di bootstrap per build, documentazione e Poetry hanno file `requirements-*.in` separati. Per aggiornarne uno, eseguire il comando nell’intestazione `.txt` corrispondente con `--upgrade`. Il job fuzz utilizza il wheel Linux x86-64 per Python 3.12 in `requirements-fuzz.txt`.

## Sito della documentazione

La configurazione del sito della documentazione è definita da:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

La `docs/` directory è la fonte canonica della documentazione. Non aggiungere nuove guide per gli utenti finali al di fuori di questa directory, a meno che il progetto non introduca intenzionalmente un’altra superficie di documentazione pubblicata.

Compilazione in locale:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

Anteprima in locale:

```bash
python -m mkdocs serve
```

Il sito generato viene scritto in `site/`, che è ignorata da git.

## Workflow di GitHub Pages

`.github/workflows/docs.yml` compila il sito nelle pull request e lo distribuisce con i push verso `main`.

Il workflow installa:

```bash
pip install --require-hashes -r requirements-docs.txt
```

Il workflow della documentazione installa soltanto la toolchain della documentazione. `mkdocs.yml` indirizza `mkdocstrings` a `src/` affinché le pagine dell’API pubblica possano essere generate dall’albero dei sorgenti senza installare l’intero insieme delle dipendenze di runtime. Se in futuro la documentazione dell’API richiederà l’importazione di provider di runtime facoltativi durante la compilazione, aggiornare insieme `.github/workflows/docs.yml` e questa guida.

## Requisiti di qualità della documentazione

Prima di unire le modifiche alla documentazione, eseguire:

```bash
python -m mkdocs build --strict
git diff --check
```

Usare compilazioni rigorose, così che i collegamenti interrotti, le voci di navigazione non valide e i problemi di rendering dell’API vengano rilevati tempestivamente.
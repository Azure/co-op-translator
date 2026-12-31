# Risoluzione dei problemi

Usa questa pagina quando una traduzione termina inaspettatamente con successo, non riesce durante la configurazione o produce un risultato da esaminare.

## Per iniziare

1. Esegui prima un comando mirato, ad esempio `translate -l "ko" -md`.
2. Aggiungi `-d` per i log di debug della console.
3. Aggiungi `-s` per salvare i log di debug in `<root-dir>/logs/`.
4. Esegui `co-op-review` dopo la traduzione per verificare l'aggiornamento, la struttura e i collegamenti locali.

```bash
translate -l "ko" -md -d -s
co-op-review -l "ko"
```

## Errori di configurazione

### Nessun provider di modelli linguistici

Errore:

```text
No language model configuration found.
```

Correzione:

- Configura Azure OpenAI, OpenAI o Anthropic.
- Verifica che le variabili siano presenti nell'ambiente in cui viene eseguito il comando.
- Per l'uso locale, inseriscile in `.env` nella directory principale del progetto.

Consulta [Configurazione](configuration.md).

### Avviso sul ritiro di Image Analysis

L'avviso indica che la traduzione delle immagini utilizza Azure Vision Image Analysis 4.0. Microsoft lo ritirerà il 25 settembre 2028. Le chiamate esistenti potranno continuare fino al ritiro. [Scegli un'alternativa](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) nel tuo ambiente locale e nei flussi di lavoro CI.

### Credenziali del provider di immagini mancanti

- Per Document Intelligence Read, imposta `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`, `AZURE_AI_SERVICE_API_KEY` e `AZURE_AI_SERVICE_ENDPOINT`.
- Per il provider GPT-6.1 Terra predefinito, controlla le credenziali e la distribuzione di Azure OpenAI. Se la distribuzione non è disponibile, verifica `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` nella risorsa configurata.
- Per tradurre solo il testo, usa `-md`, `-nb` oppure entrambi.

### Chiave o endpoint non validi

I sintomi possono includere `401`, errori di autorizzazione con dettagli oscurati o errori di accesso all'endpoint.

Correzione:

- Verifica che la chiave appartenga alla stessa risorsa Azure dell'endpoint.
- Quando usi `-img`.
- verifica che il nome della distribuzione e la versione API di Azure OpenAI corrispondano alla tua distribuzione.
- Esegui con i log di debug: `translate -l "ko" -md -d -s`.

## Nessun file è stato tradotto

Cause comuni:

- I flag selezionati non corrispondono ai tuoi file.
- Sono già presenti file tradotti.
- I file sorgente si trovano in directory escluse.
- Il comando viene eseguito dalla directory principale del progetto sbagliata.

Verifiche:

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -nb --dry-run
translate -l "ko" -img --dry-run
```

Usa `--root-dir` quando il comando viene eseguito al di fuori della directory principale del progetto.

## Comportamento imprevisto dei collegamenti

La riscrittura dei collegamenti dipende dai tipi di contenuto selezionati:

- `-nb` inclusi: i collegamenti ai notebook possono puntare ai notebook tradotti.
- `-nb` esclusi: i collegamenti ai notebook possono continuare a puntare ai notebook sorgente.
- `-img` inclusi: i collegamenti alle immagini possono puntare alle immagini tradotte.
- `-img` esclusi: i collegamenti alle immagini possono continuare a puntare alle immagini sorgente.

Esegui una traduzione completa dei contenuti se vuoi che tutti i collegamenti interni rimandino preferibilmente ai risultati tradotti:

```bash
translate -l "ko" -md -nb -img
```

Esegui una revisione dei collegamenti dopo la traduzione:

```bash
co-op-review -l "ko"
```

## Problemi di rendering Markdown

Se il Markdown tradotto non viene visualizzato correttamente:

- Verifica che il frontmatter inizi e termini con `---`.
- Verifica che il numero di delimitatori dei blocchi di codice corrisponda nei file sorgente e tradotti.
- Esegui `co-op-review` per individuare i problemi strutturali più comuni.
- Traduci di nuovo il file specifico se il risultato è danneggiato.

```bash
co-op-review -l "ko" --format github
```

## L'azione GitHub è stata eseguita, ma non è stata creata alcuna pull request

Se `peter-evans/create-pull-request` segnala che il branch non è più avanti rispetto al branch di base, il flusso di lavoro non ha trovato file da confermare.

Cause probabili:

- La traduzione non ha prodotto modifiche.
- `.gitignore` esclude `translations/`, `translated_images/`, o i notebook tradotti.
- `add-paths` non corrisponde alle directory di output generate.
- Il passaggio di traduzione è terminato in anticipo.

Soluzioni:

1. Verifica che i file generati siano presenti in `translations/` oppure `translated_images/`.
2. Verifica che `.gitignore` non ignori i risultati generati.
3. Usa `add-paths`:

   ```yaml
   with:
     add-paths: |
       translations/
       translated_images/
   ```

4. Aggiungi temporaneamente flag di debug al comando di traduzione:

   ```bash
   translate -l "ko" -md -d -s
   ```

5. Verifica che le autorizzazioni del flusso di lavoro includano:

   ```yaml
   permissions:
     contents: write
     pull-requests: write
   ```

## Qualità della traduzione

Le traduzioni automatiche potrebbero richiedere una revisione umana. Usa `evaluate` solo se vuoi sperimentare la valutazione della qualità e flussi di lavoro di correzione dei risultati con un basso livello di affidabilità.

!!! warning "Sperimentale"
    `evaluate` può utilizzare controlli basati su regole e su LLM; il modello di valutazione e il comportamento dei metadati possono cambiare. Non includerlo nei controlli CI obbligatori, a meno che il flusso di lavoro non sia predisposto a gestire tali modifiche.

Per i controlli CI deterministici, usa `co-op-review` invece.
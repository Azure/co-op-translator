# Configurazione di Azure AI

Usa questa guida per configurare Azure OpenAI per la traduzione di testo e immagini o per aggiungere un servizio OCR separato.

## Migrare da Azure Vision Image Analysis

!!! warning "Azure Vision Image Analysis 4.0 verrà ritirato il 25 settembre 2028"
    Microsoft ha [deprecato Image Analysis 4.0](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis). Le richieste non andranno a buon fine dopo il ritiro. Per mantenere temporaneamente questo provider, imposta esplicitamente `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` e conserva le credenziali di Azure AI Service.

A partire dalla versione 0.25.0, se il provider non è impostato o è vuoto, viene selezionato **GPT-6.1 Terra su Azure OpenAI**. Questo invia l'immagine completa alla risorsa Azure OpenAI configurata, anche se sono presenti chiavi OCR separate. Verifica i requisiti di gestione dei dati e la distribuzione prima dell'aggiornamento. Questo riguarda `translate -img`, le esecuzioni senza flag di tipo di contenuto e i flussi di lavoro API che traducono immagini. Le esecuzioni di solo testo non sono interessate.

Scegli una di queste opzioni nel file `.env` o nel passaggio di traduzione `env` in GitHub Actions.

| Provider | Imposta `CO_OP_TRANSLATOR_VISION_PROVIDER` su | Cosa verificare |
| --- | --- | --- |
| [GPT-6.1 Terra su Azure OpenAI](#translate-images-with-azure-openai) | `azure_openai` (predefinito) | Configura la distribuzione Terra. Non sono necessarie chiavi o endpoint OCR separati. |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | Mantieni il modello di testo. Verifica che la risorsa dietro `AZURE_AI_SERVICE_ENDPOINT` supporti Read e che la chiave appartenga a tale risorsa. |


La [guida alla migrazione OCR](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) di Microsoft elenca Document Intelligence come alternativa. Prova il nuovo provider con una nuova immagine prima di modificare un intero flusso di lavoro. Le traduzioni esistenti possono essere riutilizzate dalla cache.

## Prerequisiti

- Un abbonamento Azure.
- L'autorizzazione a creare o usare risorse Azure AI e distribuzioni di modelli.
- Accesso alle risorse Azure necessarie per il provider scelto.

## Crea un progetto Azure AI

1. Apri [Azure AI Foundry](https://ai.azure.com).
2. Crea o seleziona un progetto.
3. Crea o seleziona un hub AI per il progetto.
4. Dopo la creazione, apri la panoramica del progetto.

## Distribuisci un modello Azure OpenAI

1. Nel progetto, apri **Models + endpoints**.
2. Seleziona **Deploy model**.
3. Scegli `gpt-6.1-terra` per il flusso di lavoro predefinito per le immagini, oppure il modello preferito per il testo.
4. Distribuisci il modello.
5. Annota l'endpoint, il nome della distribuzione, il nome del modello, la chiave API e la versione API.

!!! note
    La versione API di Azure OpenAI è distinta dalla versione del modello mostrata in Azure AI Foundry. Scegli una versione API supportata per la distribuzione.

## Traduci immagini con Azure OpenAI

Quando `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`, le immagini usano la distribuzione della chat. Con un altro modello di testo, le immagini usano per impostazione predefinita la distribuzione denominata `gpt-6.1-terra` per sovrascrivere entrambi i nomi. Imposta `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` . Per i set di credenziali numerati, usa il suffisso corrispondente, ad esempio `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`. Questa impostazione non modifica mai la traduzione del testo. Co-op Translator non effettua il provisioning delle distribuzioni né cambia provider automaticamente.

Usa una distribuzione che supporti l'input di immagini, le risposte con oggetti JSON e un livello di ragionamento basso sull'endpoint Azure OpenAI v1 Chat Completions. L'esempio seguente usa GPT-6.1 Terra. Sostituisci il nome della distribuzione con quello scelto in Foundry.

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Esegui `translate -l ko -img --root-dir ./sample-images --concurrency 1` su una piccola cartella con immagini nuove. Le traduzioni esistenti vengono memorizzate nella cache in base alla sorgente, quindi il solo cambio di provider non le aggiorna.

- Questa modalità invia il primo fotogramma completo alla distribuzione Azure OpenAI configurata. Puoi saltare la configurazione OCR separata e omettere `AZURE_AI_SERVICE_*`. Mantieni la versione API per la configurazione e il controllo dello stato standard di Azure OpenAI.
- Dopo i controlli di avvio, inclusa una piccola verifica con un'immagine, una richiesta per immagine e lingua di destinazione restituisce il testo sorgente, la traduzione e i rettangoli. Il ripiego su un set di credenziali numerato può aggiungere richieste. Ogni distribuzione deve supportare le stesse funzionalità.
- Il renderer lascia invariato il testo non modificato. Rettangoli mancanti, non validi o collassati e risposte incomplete causano il fallimento dell'immagine prima del salvataggio. Un elenco vuoto esplicito mantiene l'originale.
- Esamina i risultati prima della pubblicazione. Etichette piccole, testo ruotato, frasi a capo e icone vicine possono essere posizionati in modo errato anche quando le parole sono corrette.

## Configura un OCR separato per le immagini

La traduzione delle immagini estrae testo e poligoni in pixel, traduce il testo, quindi renderizza le righe tradotte di nuovo nell'immagine sorgente. Non rigenera l'intera immagine.

Per usare un OCR separato facoltativo, usa **Document Intelligence Read** con la versione API `2024-11-30`. Usa una risorsa Document Intelligence o una risorsa Foundry/Azure AI Services che supporti questa API. Selezionala con `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`. Le credenziali OCR usano le stesse `AZURE_AI_SERVICE_*` variabili riportate qui sotto, inclusi i set di fallback numerati.

Le immagini PNG, JPEG e WebP sorgente vengono normalizzate in PNG per l'OCR senza modificare la griglia di pixel del renderer. Come con il renderer esistente, viene tradotto solo il primo fotogramma di un'immagine animata.

Selezionando Document Intelligence viene verificata direttamente la connettività a Read.

Nel progetto Azure AI, individua la chiave e l'endpoint di Azure AI Services.

![Trova le informazioni sul servizio Azure AI](../../../docs/assets/find-azure-ai-info.png)

Annota:

- Endpoint Azure AI Service
- Chiave API Azure AI Service

## Variabili d'ambiente

Aggiungi le credenziali al file `.env` o ai segreti CI.

```bash
# Separate OCR with Document Intelligence Read
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"

# Example text provider for translating extracted lines
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Il modello di testo rimane configurabile: Terra è un esempio, non un requisito codificato. Per usare Luna, imposta le variabili del modello e della distribuzione in modo che puntino alla distribuzione Luna disponibile. La distribuzione selezionata deve supportare output di traduzione strutturati e mantenere un output per ogni riga OCR.

Puoi anche mantenere `azure_openai` selezionato e configurare le stesse `AZURE_AI_SERVICE_*` credenziali come fallback. Se Azure OpenAI restituisce una risposta immagine non valida o troncata, Co-op Translator riprova solo con quell'immagine e quella lingua usando Document Intelligence Read e traduce le righe estratte in piccoli batch. Senza credenziali OCR, viene segnalato l'errore della risposta originale.

Esegui prima una piccola traduzione di sole immagini:

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

Le immagini non riuscite vengono segnalate come errori con un codice di uscita CLI non zero per errore parziale. Non vengono sostituite da copie dell'originale che sembrano riuscite e vengono riprovate all'esecuzione successiva. Le immagini riuscite senza testo riconosciuto possono comunque conservare l'originale. I metadati delle immagini creati prima che venisse registrato esplicitamente lo stato di successo vengono rielaborati una volta, poiché i metadati precedenti potrebbero descrivere un ripiego non riuscito sull'immagine originale.

Co-op Translator supporta anche set di credenziali di fallback facoltativi. Duplica un set completo di credenziali del provider usando suffissi come `_1` o `_2`; tutte le variabili di un set di fallback devono condividere lo stesso suffisso.

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## Passaggi successivi

- Torna a [Configurazione](configuration.md) per impostare le variabili di ambiente locali o CI.
- Usa [Riferimento CLI](cli.md) per i comandi di traduzione.
- Usa [GitHub Actions](github-actions.md) per automatizzare le pull request di traduzione.
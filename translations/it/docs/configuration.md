# Configurazione

Co-op Translator richiede un provider di modelli linguistici. La traduzione delle immagini richiede anche un [provider di immagini](#azure-ai-vision).

La configurazione viene letta dalle variabili di ambiente. Per i progetti locali, inseriscile in un `.env` file nella directory radice del progetto.

Per configurare una risorsa Azure, consulta [Configurazione di Azure AI](azure-ai-setup.md).

## Configurazione del runtime locale

Usa un ambiente virtuale prima di eseguire la CLI localmente. Co-op Translator supporta Python dalla versione 3.11 alla 3.14.

Per il normale utilizzo della CLI, installa il pacchetto pubblicato all'interno di un ambiente virtuale:

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install co-op-translator
translate --help
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install co-op-translator
translate --help
```

### Sviluppo del repository

Per lo sviluppo del repository, installa invece le dipendenze dalla directory radice del progetto:

```bash
poetry install
poetry run translate --help
```

Dopo aver reso disponibile la CLI, configura un provider di modelli linguistici in `.env`.

## Selezione del provider

Lo strumento rileva automaticamente i provider in questo ordine:

1. Azure OpenAI
2. OpenAI
3. Anthropic

La traduzione richiede le credenziali del provider, tranne per le anteprime come `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`, e `run_review` sono operazioni di manutenzione deterministiche che non richiedono le credenziali del provider.

## Backend del client del modello

A partire da Co-op Translator 0.22.0, Azure OpenAI, OpenAI e Anthropic usano Microsoft Agent Framework per impostazione predefinita. Per il normale utilizzo non è necessario impostare un backend.

Semantic Kernel rimane temporaneamente disponibile per compatibilità. Per selezionarlo esplicitamente, imposta:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

L'uso di Semantic Kernel genera un avviso di deprecazione. È previsto che il pacchetto sposti Semantic Kernel tra le dipendenze opzionali nella versione 0.23.0 e rimuova l'integrazione nella versione 0.24.0, in base ai risultati di compatibilità e ai commenti degli utenti. Anthropic richiede `agent-framework`; la selezione esplicita di `semantic-kernel` con Anthropic genera un errore di configurazione. I valori non validi causano un errore durante l'inizializzazione del traduttore basato sul provider, invece di attivare silenziosamente un fallback. Segui l'evoluzione e segnala eventuali impedimenti nella [segnalazione GitHub #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

Usa Azure OpenAI quando il modello è distribuito in Azure AI Foundry o Azure OpenAI Service.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Prima di iniziare la traduzione, il controllo della connettività usa l'endpoint, la chiave API, la versione dell'API e il nome della distribuzione.

## OpenAI

Usa OpenAI per chiamare direttamente l'API OpenAI.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` è obbligatorio perché il traduttore richiede un modello di chat esplicito per le chiamate API.

Lascia `OPENAI_ORG_ID` e `OPENAI_BASE_URL` non impostati per la configurazione predefinita. Aggiungi un ID organizzazione solo se il tuo account ne ha bisogno, oppure un URL di base solo se usi un endpoint personalizzato. Non copiare valori segnaposto per le impostazioni facoltative.

## Anthropic Claude

Usa Anthropic per chiamare direttamente l'API Claude. Crea una [chiave API Anthropic](https://platform.claude.com/docs/en/get-started) e scegli un [ID modello Claude](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` e `ANTHROPIC_MODEL` sono obbligatori. Non è necessario impostare `CO_OP_TRANSLATOR_MODEL_CLIENT`; Agent Framework è il backend predefinito.

Lascia `ANTHROPIC_BASE_URL` non impostato per l'API Anthropic. Impostalo solo se usi un endpoint personalizzato.

`ANTHROPIC_MAX_TOKENS` il valore predefinito è `8192`, lasciando spazio a script con un'elevata densità di token, come Meitei Mayek. Riduci il valore se il tuo modello o l'endpoint compatibile con Anthropic limita l'output a una quantità inferiore.

## Azure AI Vision

La traduzione delle immagini usa per impostazione predefinita [GPT-6.1 Terra su Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Usa la distribuzione di chat Terra oppure, per un modello di testo diverso, quella denominata `gpt-6.1-terra`. Imposta `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` per una distribuzione personalizzata. Le chiavi OCR separate non modificano il valore predefinito.

Per usare un OCR separato, configura Document Intelligence Read insieme al provider di testo esistente (Azure OpenAI, OpenAI o Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

Il provider legacy richiede `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. Microsoft ritirerà Image Analysis 4.0 il **25 settembre 2028**. [Consulta i passaggi per la migrazione](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Se la traduzione delle immagini viene selezionata con `-img`, `images=True`, oppure senza un filtro per tipo di contenuto, lo strumento convalida la configurazione di Vision prima di iniziare la traduzione.

## Più set di credenziali

Il livello di configurazione supporta più set di credenziali aggiungendo alle variabili un suffisso con lo stesso indice:

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"

AZURE_OPENAI_API_KEY_2="..."
AZURE_OPENAI_ENDPOINT_2="https://<resource-2>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_2="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_2="<deployment-2>"
AZURE_OPENAI_API_VERSION_2="2024-12-01-preview"
```

Ogni set deve essere completo. Il controllo dello stato seleziona un set funzionante prima di procedere con la traduzione.

OpenAI e Anthropic supportano la stessa convenzione dei suffissi. Mantieni tutte le variabili di un set di credenziali con lo stesso suffisso, compresi i valori facoltativi come `OPENAI_BASE_URL_1` o `ANTHROPIC_BASE_URL_1`.

## Requisiti dei comandi

| Comando o API | LLM richiesto | Vision richiesto | Note |
| --- | --- | --- | --- |
| `translate -md` | Sì | No | Traduce solo Markdown. |
| `translate -nb` | Sì | No | Traduce solo notebook. |
| `translate -img` | Sì | Sì | Traduce solo immagini. |
| `translate` senza flag di tipo | Sì | Sì | La modalità predefinita include Markdown, notebook e immagini. |
| `evaluate` | Sì | No | Usa la valutazione LLM, a meno che non sia selezionato `--fast` . |
| `migrate-links` | No | No | Esegue la migrazione locale dei link senza chiamate ai provider. |
| `co-op-review` | No | No | Esegue controlli deterministici sulla struttura della traduzione, sull'aggiornamento, su Markdown, sui notebook e sui link locali. |
| `run_translation(markdown=True)` | Sì | No | Traduzione programmatica di Markdown. |
| `run_translation(images=True)` | Sì | Sì | Traduzione programmatica delle immagini. |
| `run_review(...)` | No | No | Revisione programmatica deterministica. |

## Directory di output

Output predefinito della traduzione del testo:

```text
translations/<language-code>/<source-relative-path>
```

Output predefinito delle immagini tradotte:

```text
translated_images/<language-code>/<source-relative-path>
```

L'API Python può sostituire queste directory con `translations_dir` e `image_dir`.
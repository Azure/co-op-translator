# Tradurre, modificare e revisionare un piccolo progetto

Inizia con due brevi file Markdown e una lingua di destinazione. Vedrai dove vengono scritte le traduzioni, cosa succede quando cambia il testo sorgente e come verificare il risultato.

## Risultati registrati

L'esempio è stato eseguito il 19 settembre 2026 con Co-op Translator 0.21.0 e Azure OpenAI (`gpt-5-mini`). I comandi CLI non modificati sono stati invocati tramite Click `CliRunner` usando il wheel compilato e le dipendenze Python già installate.

| Passaggio | Risultato |
| --- | --- |
| Anteprima | Uscita 0; nessuna traduzione richiesta al modello |
| Traduzione iniziale | Uscita 0; 27,36 secondi |
| Revisione iniziale | Uscita 0 |
| Modifica README e revisione | Uscita 1; rilevata una traduzione non aggiornata |
| Aggiorna traduzione | Uscita 0; 22,17 secondi |
| Revisione dopo l'aggiornamento | Uscita 0; nessun errore né avviso |
| Guida invariata | Byte identici prima e dopo l'aggiornamento del README |
| Esegui di nuovo | Hash identici per tutti i file di traduzione; uscita 0 |

Queste sono misurazioni di singole esecuzioni, non garanzie sulle prestazioni. Il tempo di configurazione è escluso; i costi addebitati dal provider non sono stati misurati. Un'esecuzione senza modifiche può comunque effettuare un controllo dello stato del provider.

Esamina la [traduzione iniziale](../../../docs/assets/demo/before.txt), [traduzione aggiornata](../../../docs/assets/demo/after.txt), [diff completo della traduzione](../../../docs/assets/demo/update.diff), [revisione non aggiornata](../../../docs/assets/demo/review-stale.txt), [revisione finale](../../../docs/assets/demo/review-after.txt)e i [dettagli dell'esecuzione](../../../docs/assets/demo/results.json). La traduzione dell'intero file può modificare anche altre formulazioni, come mostra il diff acquisito. Entrambi gli artefatti di testo conservano l'avvertenza generata.

La revisione umana è comunque importante: l'aggiornamento acquisito usa `[사용 가이드](guide.md)을`; la particella coreana dovrebbe essere `[사용 가이드](guide.md)를`. Gli artefatti di testo mantengono intatto questo risultato, invece di presentare una traduzione modificata come output del modello. La revisione strutturale viene superata nonostante questo problema di formulazione.

## 1. Prepara una piccola cartella

Usa Python 3.11–3.14 e la [configurazione dell'ambiente virtuale](configuration.md#local-runtime-setup). Il blocco di versione riportato di seguito riproduce l'esempio registrato con la versione 0.21.0; non è la versione consigliata per un nuovo progetto. Per una nuova configurazione, segui la guida alla configurazione. [Flussi di lavoro degli agenti](agents.md) richiedono la versione 0.22.0 o successive.

Per riprodurre questo esempio, installa la versione registrata:

```bash
python -m pip install co-op-translator==0.21.0
mkdir translation-demo
cd translation-demo
git init
```

Scarica [README.txt](../../../docs/assets/demo/README.txt) e [guide.txt](../../../docs/assets/demo/guide.txt) in questa cartella, salvandoli come `README.md` e `guide.md`. Sono piccoli documenti fittizi del progetto; non è necessario installare alcuna applicazione.

Il README include un blocco di codice e un link a `guide.md`. La frase finale è:

```text
Notes are saved locally.
```

Mantieni solo questi due documenti sorgente in questa cartella. Tutti i comandi seguenti vanno eseguiti all'interno di `translation-demo` e funzionano in Bash e PowerShell.

## 2. Visualizza l'anteprima senza credenziali

```bash
translate -l "ko" -md --dry-run
```

L'anteprima stima il lavoro di traduzione senza chiamare un modello né scrivere traduzioni. Le stime dei token non costituiscono un preventivo dei costi. La prima esecuzione dovrebbe identificare entrambi i file Markdown come nuovo lavoro.

## 3. Scegli un provider e traduci

Configura un provider usando la [guida alla configurazione](configuration.md): Azure OpenAI, OpenAI o Anthropic. Per la traduzione di testo con OpenAI e Anthropic non è necessario un account Azure. Per questo esempio non servono servizi per le immagini.

Se usi un file `.env` locale, aggiungilo `.env` di questa cartella `.gitignore`. Le chiamate di traduzione utilizzano il tuo account del provider e potrebbero comportare dei costi.

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Apri `translations/ko/README.md` e `translations/ko/guide.md`. Controlla la formulazione in coreano, il blocco di codice e il link dal README tradotto alla guida tradotta. La formulazione dell'output varia a seconda del modello.

`co-op-review` verifica l'aggiornamento, la struttura e i link locali. Un risultato positivo non certifica l'accuratezza linguistica. Risolvi gli eventuali errori segnalati prima di continuare.

Registra con Git la baseline corretta (se necessario, configura prima la tua identità Git):

```bash
git add README.md guide.md translations
git commit -m "Record initial Korean translation"
```

## 4. Modifica il testo sorgente

In `README.md`, sostituisci `Notes are saved locally.` con:

```text
Notes are saved locally as Markdown files.
```

Lascia `guide.md` invariato. Poi esegui:

```bash
co-op-review -l "ko"
translate -l "ko" -md --dry-run
```

La revisione dovrebbe segnalare che la traduzione del README non è aggiornata e terminare senza successo. Questo è lo stato intermedio previsto. L'anteprima dovrebbe indicare che è necessario intervenire sul README modificato.

## 5. Aggiorna ed esamina il diff

```bash
translate -l "ko" -md
git diff -- README.md translations/ko/README.md
git diff -- translations/ko/guide.md
co-op-review -l "ko"
```

Esamina il diff effettivo: per impostazione predefinita, la CLI ritraduce il file modificato, quindi il modello può anche rivedere altre formulazioni in quel file. La guida invariata non dovrebbe presentare alcun diff. La revisione non dovrebbe più segnalare il README come non aggiornato; esamina eventuali altri rilievi invece di ignorarli.

La conservazione a livello di blocco delle modifiche umane in Markdown richiede un provider di stato della traduzione opzionale nell' [API Python](api.md). Queste istruzioni CLI non lo abilitano.

## 6. Esegui di nuovo senza modifiche

Esegui il commit del testo sorgente aggiornato e della traduzione:

```bash
git add README.md translations
git commit -m "Update Korean translation after source edit"
translate -l "ko" -md
git diff --exit-code -- translations
```

Con le traduzioni aggiornate e la configurazione invariata, il traduttore ignora i file. L'ultimo comando Git non dovrebbe produrre alcun diff e dovrebbe terminare correttamente.

## Passaggi successivi

- [Traduci solo un README e apri una pull request](github-actions.md#your-first-readme-translation-pr).
- [Scegli tra CLI, API Python o MCP](workflows.md).
- [Segnala un problema di traduzione senza scrivere codice](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml).
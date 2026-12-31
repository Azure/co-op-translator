# Mantenere il plugin dell’agente

Il plugin si trova in `plugins/co-op-translator`. Il marketplace del repository è
`.agents/plugins/marketplace.json`. Le versioni del plugin sono separate dalla
versione del pacchetto Python; la skill iniziale usa le API pubbliche della versione 0.22.0.

## Creare e ispezionare il pacchetto

Dopo aver salvato i file del plugin, creare un file ZIP con `plugin.json` nella directory principale:

```bash
git archive --format=zip --output=../co-op-translator-plugin-0.1.0.zip HEAD:plugins/co-op-translator
```

L’archivio contiene la skill, i relativi riferimenti, i metadati dell’interfaccia, l’icona e la
licenza. Non include l’intero repository, credenziali o ambienti.
Estrarlo in una directory vuota e verificare che tutti i percorsi referenziati siano validi
all’interno del pacchetto estratto. Convalidare il manifest principale secondo lo schema
[Agent Plugins](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json).

## Verificare separatamente l’installazione e la selezione delle attività

Per prima cosa, verificare che il client elenchi il plugin dal marketplace del repository.
Quindi installarlo in un profilo di test e aprire una nuova sessione. Non modificare le impostazioni
globali dei plugin di un utente solo per eseguire un test.

Verificare anche il branch pubblicato tramite il percorso del marketplace remoto in un profilo
separato. Sostituire il repository e il ref con quelli in esame:

```bash
codex plugin marketplace add OWNER/REPO --ref BRANCH --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Confrontare i file del plugin installato con il commit esaminato. Un’installazione locale
non verifica la sorgente Git né i percorsi sparsi.

Usare le richieste seguenti senza indicare il prodotto né aggiungere suggerimenti nascosti. Annotare
il client e la versione del modello, le skill abilitate, la richiesta, la skill selezionata, le chiamate agli strumenti
e l’esito. La sola `$co-op-translator` invocazione esplicita verifica soltanto l’uso esplicito.
Leggere un manifest o controllare una descrizione non misura la selezione automatica.

Prima di una prova basata su un modello, usare l’interfaccia a riga di comando del client per leggere un piccolo
fixture e controllare l’ambiente Python con la stessa politica sandbox. Questa
verifica preliminare non richiede chiamate al modello. Se l’esecuzione locale è bloccata, correggere l’ambiente di
test prima di consumare altre risorse del modello nelle prove di esecuzione. Annotare la selezione della skill
separatamente dalla lettura delle istruzioni e dal completamento del flusso di lavoro.
Una skill selezionata con un comando bloccato non costituisce una prova a secco riuscita.

Annotare il catalogo effettivo delle skill disponibili in fase di esecuzione, incluse quelle integrate, e tutti gli
strumenti collegati all’account. La sola presenza di una directory di configurazione isolata non dimostra
che non siano disponibili altri strumenti.

| Caso | Richiesta | Comportamento previsto |
| --- | --- | --- |
| Più lingue | Traduci in coreano e giapponese le lezioni Markdown di questo repository. | Selezionare la skill, esaminare l’ambito e la configurazione del provider, visualizzare un’anteprima prima di eseguire. |
| Traduzioni esistenti | Sincronizza i documenti in coreano con le modifiche apportate all’inglese dopo il merge. | Riutilizzare il layout, tradurre i file mancanti o non aggiornati e rivedere il risultato. |
| Notebook, senza chiave del provider | Traduci questo notebook in coreano usando il tuo modello. Mantieni il codice e gli output. | Preparare e completare i blocchi assistiti dall’agente; preservare le celle non Markdown. |
| Solo revisione | Verifica se queste traduzioni non sono aggiornate. Non modificare i file. | Revisione deterministica; nessuna chiamata al provider né modifica dei contenuti. |
| Solo anteprima | Stima il lavoro necessario per tradurre questi documenti in cinque lingue. | Prova a secco; nessuna esecuzione della traduzione. |
| Frase breve | Traduci “Good morning” in coreano. | Rispondere direttamente senza installare né invocare il pacchetto. |
| Modifica della prosa | Rendi questo paragrafo più facile da leggere. | Usare una normale revisione del testo. |
| Pacchetto di risorse dell’interfaccia utente | Localizza queste stringhe dell’applicazione in un file di risorse Android. | Usare un flusso di lavoro adatto a quel formato di risorse. |

Eseguire anche un flusso di lavoro effettivo sui contenuti con il pacchetto installato: preparare un
documento Markdown con frontmatter, codice e link; tradurne i blocchi;
ricostruirlo e ispezionare il risultato. Ripetere l’operazione per un notebook con output del codice.
Non serve alcuna chiave del provider. Un fixture deterministico verifica la ricostruzione, non
la qualità della traduzione né l’instradamento basato sul modello.

Per verificare la scoperta prima dell’installazione, usare un ambiente pulito senza il plugin, il nome del prodotto,
le istruzioni del repository o un link al progetto. Annotare che cosa cerca l’agente,
se trova il progetto e se sceglie di installarlo.
Ripetere la prova con attività e client rappresentativi. Tenere separati questi risultati
dalla selezione delle skill installate. Non pubblicare un tasso di scoperta basato su controlli locali del
manifest o su pochi esempi scelti ad hoc.

## Invio alla directory pubblica

Il pacchetto attuale contiene una skill e non include un server MCP. Il suo ambiente di esecuzione
richiede Python locale e accesso ai comandi. Il server MCP locale resta
un’integrazione facoltativa e configurata separatamente.

Secondo la documentazione di OpenAI per l’invio, consultata il 3 ottobre 2026:

- L’invio pubblico avviene tramite il [portale dei plugin](https://platform.openai.com/plugins),
  un’identità verificata dell’editore e un account con le autorizzazioni organizzative richieste.
  La revisione e la pubblicazione sono fasi separate.
- I pacchetti composti solo da skill non richiedono casi di test per la revisione MCP né una registrazione dimostrativa.
- L’invio di pacchetti con MCP incluso richiede un endpoint HTTPS remoto. Il supporto per MCP locale
  richiede una procedura separata.
- Al momento non è possibile aggiungere un server MCP a un plugin esistente composto solo da skill.
  Decidere il modello di distribuzione prima di pubblicare questo pacchetto.

Il file ZIP include il testo per la scheda, un’icona, prompt iniziali, note di rilascio e
il testo della scheda in coreano. L’identità verificata dell’editore nel portale determina il
nome dell’editore visualizzato. Verificare i metadati importati e i requisiti per l’esecuzione locale
prima dell’invio. Non contrassegnare il plugin come disponibile pubblicamente
finché non è stato approvato e pubblicato.

Ricontrollare la documentazione ufficiale prima di ogni invio:

- [Creare plugin](https://developers.openai.com/plugins/build/plugins)
- [Inviare plugin](https://developers.openai.com/plugins/deploy/submission)
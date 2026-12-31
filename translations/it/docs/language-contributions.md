# Contribuire al miglioramento delle traduzioni

La tua conoscenza delle lingue può contribuire a migliorare Co-op Translator. Inizia con un esempio, una correzione suggerita e una spiegazione usando il [modulo per i feedback sulle traduzioni](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml). Non devi scrivere codice né pagare per l'esecuzione di un modello.

## Da una segnalazione a un miglioramento condiviso

1. Chi contribuisce fornisce un estratto originale, la sua traduzione e il contesto.
2. Un revisore linguistico verifica il significato, la naturalezza e se il suggerimento dipende da una localizzazione o da un corso specifici.
3. Chi mantiene il progetto decide se la correzione debba essere applicata al corso originale, a un'istruzione linguistica condivisa, alla configurazione della terminologia o al codice di traduzione.
4. Per una regola condivisa, chi mantiene il progetto confronta gli output prima e dopo la modifica, sia sull'esempio segnalato sia su esempi non correlati. Chi contribuisce può esaminare questi output senza eseguire lo strumento in prima persona.
5. La PR risultante rimanda alla segnalazione e riconosce il merito a chi ha fornito esempi e revisioni. La distribuzione o rigenerazione nei repository che utilizzano il progetto è un passaggio separato.

Una segnalazione non modifica automaticamente i prompt né rigenera le traduzioni dei corsi. Le correzioni specifiche di un corso dovrebbero restare collegate al repository del corso. Non dare per scontato che una modifica manuale venga mantenuta nelle traduzioni successive; verifica il comportamento previsto per quel flusso di lavoro.

## Esempio esistente: link Markdown in giapponese

Il [file di istruzioni in giapponese](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/templates/language/ja.md) indica al modello di tradurre il testo del link preservando la sintassi Markdown e la destinazione del link. Per esempio, un link scritto come `[text](../../../docs/URL)` non deve diventare `「text」（URL）`.

Questo è un esempio mirato di una regola linguistica accompagnata da un'illustrazione di output corretto e scorretto. Non dimostra che le sole istruzioni del prompt garantiscano la correttezza del Markdown.

Il [generatore di prompt Markdown](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/utils/markdown/prompts.py) carica `templates/language/<language_code>.md` usando un codice lingua in minuscolo e senza spazi iniziali o finali. Se non esiste alcun file, usa le istruzioni comuni. Questa descrizione riguarda il percorso dei prompt Markdown; non dare per scontato che tutte le immagini o gli altri percorsi di traduzione usino le stesse istruzioni.

I [test dei prompt](https://github.com/Azure/co-op-translator/blob/main/tests/co_op_translator/utils/markdown/test_prompts.py) verificano che le istruzioni in giapponese siano incluse. Questo verifica l'assemblaggio del prompt, non la qualità della traduzione.

## Cosa dovrebbe contenere una regola linguistica?

Proponi una correzione circoscritta e ripetibile, con un esempio originale, il comportamento atteso e un controesempio in cui la regola non deve essere applicata. Preserva il significato, i segnaposto, il codice, gli URL e la struttura del documento. Evita di trasformare la preferenza stilistica di una persona o la terminologia di un singolo corso in una regola universale.

L'attuale [implementazione del glossario](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/glossary.py) protegge i termini dalla traduzione. Non è un dizionario terminologico da lingua di partenza a lingua di arrivo. Discuti le nuove funzionalità relative alla terminologia prima di prometterle a chi contribuisce.

## Esempio dalla community: una segnalazione giapponese sul nome di un prodotto

Nella [segnalazione #527](https://github.com/Azure/co-op-translator/issues/527), @hyoshioka0128 ha individuato una traduzione giapponese in cui il nome del prodotto era stato modificato `Co-op Translator` in `Co-op 翻訳`. La segnalazione includeva un link al documento interessato e uno screenshot, rendendo facile individuare il problema.

Chi ha contribuito ha anche inserito un link a una [PR correlata del corso](https://github.com/microsoft/AZD-for-beginners/pull/109). Nella discussione della issue, chi mantiene il progetto ha riconosciuto la segnalazione e proposto di indagare sul motivo della modifica del nome, esaminando anche la protezione della terminologia, il comportamento del glossario e il percorso di traduzione.

Questo mostra come una piccola segnalazione possa favorire un'indagine che va oltre la correzione di una singola formulazione. Non è un confronto verificato prima/e dopo né una prova che le istruzioni sui link Markdown in giapponese riportate sopra abbiano risolto questo problema relativo al nome del prodotto.

Puoi contribuire allo stesso modo: condividi il testo originale, la traduzione attuale, la correzione suggerita e il motivo per cui è importante. Se utile, aggiungi un link al documento o uno screenshot. Non devi diagnosticare la causa né scrivere un prompt prima di segnalarlo.

## Convalida prima di adottare una regola

Usa gli stessi esempi originali, la stessa revisione del traduttore, lo stesso fornitore/e modello e le stesse impostazioni di generazione per le esecuzioni di riferimento e quelle candidate, modificando solo l'istruzione proposta. Registra la modifica effettiva al prompt e gli output; ripeti gli esempi quando serve per distinguere un effetto costante dalla variabilità degli output. Includi il problema segnalato, i contesti di confronto e gli esempi già tradotti correttamente.

| Esempio | Testo originale/contesto | Output di riferimento | Output candidato | Valutazione del revisore |
| --- | --- | --- | --- | --- |
| Problema segnalato | Da raccogliere | Non eseguito | Non eseguito | In attesa |
| Controesempio | Da raccogliere | Non eseguito | Non eseguito | In attesa |
| Esempio non interessato | Da raccogliere | Non eseguito | Non eseguito | In attesa |

Verifica gli invarianti strutturali separatamente dalle valutazioni linguistiche. Un test riuscito del caricamento del prompt non è una valutazione della qualità, e una sola frase esatta attesa non è l'unica traduzione valida. Se mancano il contesto, le esecuzioni del modello o la revisione linguistica, lascia la proposta in attesa invece di affermare che il problema è stato risolto.
# Usa Co-op Translator con un agente IA

Traduci la documentazione del repository e mantienila aggiornata quando cambia la fonte.
La skill Co-op Translator fornisce a un agente i passaggi per esaminare l'ambito, visualizzare in anteprima
il lavoro, tradurre e verificare il risultato.

## Quando usarlo

| Richiesta | Usare Co-op Translator? |
| --- | --- |
| Tradurre lezioni Markdown collegate in più lingue | Sì: preserva la struttura del repository e rivedi il risultato. |
| Aggiornare le traduzioni esistenti dopo un merge | Sì: individua i file mancanti o obsoleti e salta le traduzioni invariate. |
| Tradurre un notebook mantenendo le celle di codice e i relativi output | Sì: usa l'API dei contenuti assistita dall'agente o un provider configurato. |
| Verificare l'aggiornamento delle traduzioni senza effettuare chiamate ai modelli | Sì: esegui una revisione deterministica. |
| Tradurre una breve frase in chat | Di solito non serve alcuno strumento. |
| Localizzare le stringhe dell'interfaccia utente di un'applicazione nei bundle di risorse | Usa un flusso di lavoro adatto a quel formato di risorse. |

Non esiste una soglia fissa per la dimensione dei documenti. Gli indicatori utili sono la presenza di più
file o lingue, link e codice da preservare durante la traduzione, e aggiornamenti
ripetuti. Anche un repository piccolo può trarre vantaggio dalla sincronizzazione.

## Installare la skill

Il pacchetto si trova in
[`plugins/co-op-translator`](https://github.com/Azure/co-op-translator/tree/main/plugins/co-op-translator).
Contiene un manifest del plugin portabile e una skill. Richiede un agente con accesso
ai file locali e ai comandi. Non include Python, credenziali per i modelli o
un server MCP.

### Plugin Codex

Da un checkout che contiene il plugin, registra il marketplace e installalo:

```bash
codex plugin marketplace add .
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Una volta che il pacchetto è disponibile nel ramo predefinito upstream, l'installazione remota
può usare:

```bash
codex plugin marketplace add Azure/co-op-translator --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
```

I percorsi sparse limitano il checkout ai file del marketplace e del plugin. Aggiungi
`--ref <branch-or-tag>` quando provi un pacchetto prima che raggiunga il ramo predefinito
del progetto.

Dopo l'installazione, avvia una nuova sessione dell'agente. Nei client desktop supportati,
il marketplace del repository rende inoltre disponibile il plugin nel browser dei plugin.
Se le modifiche non vengono visualizzate, ricarica il client come descritto nella documentazione dei suoi plugin.

### Altri client che supportano Agent Skills

Copia l'intera `plugins/co-op-translator/skills/co-op-translator` directory
in una posizione per le skill supportata dal client. Mantieni `references/` insieme a
`SKILL.md`. Segui le istruzioni di installazione del client; collocare una skill
in un punto qualsiasi del repository non garantisce che il client la carichi.

Per i client che usano MCP, il [server MCP](mcp.md) esistente fornisce le stesse
API di traduzione. Configuralo separatamente se vuoi effettuare chiamate agli strumenti anziché usare
comandi Python locali.

## Chiedere all'agente di tradurre

Per il primo utilizzo esplicito con il plugin Codex:

```text
Use $co-op-translator:co-op-translator to translate this repository's Markdown
docs into Korean and Japanese. Preview the work, run the translation, and check
the results.
```

Codex identifica le skill del plugin come `plugin-name:skill-name`. Se invece hai copiato la
skill autonoma, il suo nome è `co-op-translator`. Usa il nome indicato dal
selettore di skill del client.

Poi prova una richiesta senza il nome del prodotto:

```text
The English docs changed after the merge. Sync the existing Korean and Japanese
translations and show any remaining issues.
```

La skill consente l'invocazione implicita. La sua selezione dipende dall'host,
dalla richiesta e dalle altre skill disponibili. L'installazione rende la skill
disponibile, ma non ne garantisce la selezione per ogni richiesta di traduzione.

## Scegliere chi effettua le chiamate ai modelli

| Modalità | Cosa succede | Credenziali |
| --- | --- | --- |
| Elaborazione batch del repository | Co-op Translator individua i file, chiama un provider, scrive le traduzioni e i metadati di aggiornamento. | [Azure OpenAI, OpenAI o Anthropic](configuration.md) |
| Contenuti assistiti dall'agente | L'agente host traduce blocchi Markdown o di notebook preparati; Co-op Translator ricompone i contenuti. | Nessuna chiave LLM separata per Co-op Translator |
| Revisione o esecuzione a secco | Co-op Translator controlla i file locali o stima il lavoro necessario. | Nessuna credenziale del provider |

Un abbonamento all'agente non fornisce credenziali del provider per le elaborazioni batch del
repository. I contenuti assistiti dall'agente non creano metadati di sincronizzazione del repository.
La traduzione assistita dall'agente continua a consumare l'utilizzo dei modelli dell'agente host.
Le elaborazioni batch del repository usano la fatturazione e la quota del provider configurato. Le revisioni e
le esecuzioni a secco non effettuano chiamate ai modelli di traduzione, anche se chiedere a un agente di eseguirle
continua a consumare la quota di quell'agente.
La traduzione del testo nelle immagini usa il [provider di immagini configurato](configuration.md#azure-ai-vision). Consulta l' [API](api.md) e gli [esempi MCP](mcp.md) per conoscere i contratti esatti.

La sincronizzazione normale ritraduce i file obsoleti e può sovrascrivere formulazioni umane approvate.
Rivedi le differenze. Le integrazioni che preservano le modifiche approvate possono
usare il provider facoltativo dello [stato delle traduzioni](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Rendere visibile il flusso di lavoro in un repository che lo utilizza

Se il repository usa già Co-op Translator, aggiungi una breve istruzione alle
indicazioni per l'agente che il tuo client legge effettivamente. Per esempio:

```text
For repository documentation translation or synchronization, use the
co-op-translator skill when available. Keep our existing source root, language
selection, and output layout. Preview the work, run the authorized translation,
then review freshness and run our documentation checks.
```

È un'indicazione di instradamento per quel repository. Non installa il pacchetto né
registra la skill a livello globale.

## Individuazione prima dell'installazione

Sono passaggi distinti:

1. **Individuare il progetto.** Documentazione consultabile, metadati dei pacchetti, link provenienti dai
   repository che lo utilizzano e un elenco pubblico delle directory offrono agli agenti modi
   per trovare Co-op Translator.
2. **Installare o abilitare l'integrazione.** Un utente o un agente carica la skill tramite
   un percorso di installazione supportato.
3. **Selezionarla per un'attività.** L'host ne vede la descrizione e può selezionarla per
   una richiesta pertinente.

Una modifica al README da sola non può far sì che ogni agente scopra e installi uno strumento. Il
marketplace del repository è un canale di distribuzione, non un elenco pubblico di directory.
La pubblicazione in una directory pubblica richiede una candidatura e una revisione separate. Consulta
[la manutenzione dei plugin](agent-plugin-maintenance.md) per informazioni sul packaging e la convalida.
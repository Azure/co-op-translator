# Co-op Translator

Mantieni aggiornata la documentazione GitHub multilingue man mano che evolve la tua origine.

Co-op Translator rileva le modifiche ai contenuti di origine, aggiorna le traduzioni obsolete e preserva i collegamenti e la struttura di Markdown, notebook Jupyter e immagini.

**Usare un agente AI?** Installa la skill [Co-op Translator](./docs/agents.md) per tradurre la documentazione del repository, sincronizzare i file modificati e rivedere i risultati. Usala quando più lingue, documenti collegati o aggiornamenti ricorrenti richiedono un flusso di lavoro ripetibile.

Traduci Markdown e notebook con **Azure OpenAI, OpenAI o Anthropic**. La traduzione delle immagini usa per impostazione predefinita **GPT-6.1 Terra su Azure OpenAI**. Legge e traduce il testo in un'unica richiesta, quindi il renderer esistente lo inserisce nell'immagine originale. [Configura Terra o scegli Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Quando sono configurate le credenziali di Document Intelligence, una risposta non valida di Azure OpenAI relativa a un'immagine viene ritentata per quell'immagine e quella lingua usando OCR e traduzione del testo separati.

> [!WARNING]
> **Aggiornamento dalla versione 0.24.x** — Se non è selezionato alcun provider per le immagini, ora le esecuzioni sulle immagini inviano l'immagine completa ad Azure OpenAI. Configura la tua distribuzione di Terra prima dell'aggiornamento oppure imposta `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` per usare un OCR separato. Per mantenere temporaneamente il provider precedente, imposta `azure_computer_vision` esplicitamente. Microsoft [ritirerà Image Analysis 4.0 il 25 settembre 2028](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). Le esecuzioni che elaborano solo testo non sono interessate.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Pacchetto Python](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![Container: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![Licenza: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![Download mensili](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[Inizia](#get-started)** · **[Scopri repository reali](#see-co-op-translator-in-real-repositories)** · **[Leggi la documentazione](https://azure.github.io/co-op-translator/)**

## Guarda il risultato e poi provalo

Scopri Co-op Translator in azione in **AI Agents for Beginners**: la stessa sezione README in inglese e coreano.

| Inglese | Coreano |
| --- | --- |
| [![README in inglese: Introduzione](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![README in coreano: Introduzione](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[Origine in inglese](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [Traduzione in coreano](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[Prova il piccolo esempio di traduzione](./docs/first-translation.md)**: visualizza in anteprima due file Markdown senza credenziali, traducili, modifica l'origine e controlla le differenze nella traduzione e i risultati della revisione.

La CLI aggiorna i file modificati e ignora le traduzioni non modificate.

**Modificare le traduzioni manualmente?** Quando l'origine cambia, i flussi di lavoro CLI e Actions predefiniti traducono nuovamente l'intero file interessato e possono sovrascrivere il tuo testo. Rivedi ogni aggiornamento prima di unirlo. Per preservare le modifiche umane approvate a livello di blocco Markdown è necessario un provider facoltativo di stato della traduzione per [l'API Python](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Le integrazioni Python possono scegliere una distribuzione separata di [Azure per il ripristino di Markdown](./docs/api.md#configure-markdown-recovery-models).

## Perché Co-op Translator?

La traduzione non è terminata quando un modello restituisce del testo. La documentazione su scala di repository deve rimanere completa, navigabile e sincronizzata dopo ogni modifica all'origine.

| Problema | Come aiuta Co-op Translator |
| --- | --- |
| I contenuti di origine cambiano continuamente | Gli hash dell'origine e i metadati specifici per lingua identificano i file obsoleti e ignorano le traduzioni non modificate. |
| I documenti lunghi non rientrano in una singola risposta affidabile del modello | Markdown viene suddiviso in blocchi gestibili, con nuovi tentativi e una nuova suddivisione per le sezioni non riuscite. |
| I modelli possono modificare la struttura di Markdown o le destinazioni dei collegamenti | I controlli strutturali e la protezione basata su parser preservano gli URL, il codice e la struttura di Markdown. |
| I collegamenti devono seguire la struttura ad albero del repository tradotto | I collegamenti relativi a Markdown, notebook, immagini e file README vengono riscritti per `translations/<lang>/...`. |
| Un repository contiene più del semplice testo | Un unico flusso di lavoro può gestire Markdown, notebook Jupyter, testo nelle immagini e la revisione a livello di repository. |

## Scopri Co-op Translator nei repository reali

Co-op Translator è stato usato nei repository didattici open source di Microsoft che combinano lezioni, esempi di codice, collegamenti, notebook e risorse di supporto.

| Repository | Traduzioni |
| --- | --- |
| [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | [Sfoglia le traduzioni](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | [Sfoglia le traduzioni](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) | [Sfoglia le traduzioni](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Esplora altri repository didattici multilingue di Microsoft</summary>

- [LangChain4j for Beginners](https://github.com/microsoft/LangChain4j-for-Beginners)
- [AZD for Beginners](https://github.com/microsoft/AZD-for-beginners)
- [Edge AI for Beginners](https://github.com/microsoft/edgeai-for-beginners)
- [Building AI Agents from Zero to Production](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [MCP Server and PostgreSQL Sample - Retail Sales Analysis](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [Generative AI for Beginners using .NET](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [Generative AI for Beginners using Java](https://github.com/microsoft/generative-ai-for-beginners-java)
- [ML for Beginners](https://aka.ms/ml-beginners)
- [Data Science for Beginners](https://aka.ms/datascience-beginners)
- [AI for Beginners](https://aka.ms/ai-beginners)
- [Cybersecurity for Beginners](https://github.com/microsoft/Security-101)
- [Web Dev for Beginners](https://aka.ms/webdev-beginners)
- [IoT for Beginners](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## Inizia

Installa Co-op Translator e visualizza in anteprima il lavoro senza configurare le credenziali del provider:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

Configura [le credenziali di Azure OpenAI, OpenAI o Anthropic](./docs/configuration.md), quindi esegui la traduzione e la revisione deterministica:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Per la prima esecuzione, inizia da [Scegli il tuo flusso di lavoro](./docs/workflows.md). Confronta la traduzione locale, l'automazione Python, GitHub Actions, i container e l'integrazione con agenti o editor.

Per i siti di documentazione con una cartella di traduzione personalizzata, usa
`translate -r docs --translations-dir i18n -l "ko" -md` per scrivere in
`docs/i18n/ko/`. Consulta il [riferimento della CLI](./docs/cli.md#common-examples) per le regole sui percorsi.

Per elaborare batch di testo più grandi, usa `translate -l "ko ja" -md --concurrency 4` per elaborare fino a quattro traduzioni di file/lingua contemporaneamente. Il valore predefinito è uno. Consulta [la concorrenza del testo](./docs/cli.md#text-concurrency) per ambito e utilizzo.

Vuoi prima una pull request con la traduzione? Segui [La tua prima pull request per tradurre un README](./docs/github-actions.md#your-first-readme-translation-pr): scegli una lingua, visualizza il lavoro in anteprima, quindi genera e rivedi una traduzione del README prima di unirla. Non serve configurare alcun servizio per le immagini.

## Come funziona

1. **Pianifica:** analizza il repository, normalizza i codici delle lingue e individua i contenuti di origine nuovi o obsoleti.
2. **Traduci:** elabora Markdown, celle dei notebook e testo nelle immagini con i provider configurati. Gli agenti host MCP possono tradurre blocchi Markdown e di notebook.
3. **Preserva la struttura:** proteggi il codice e le destinazioni degli URL, quindi riscrivi i percorsi relativi in base alla struttura ad albero del repository tradotto.
4. **Monitora e rivedi:** salva metadati specifici per lingua, così le esecuzioni successive possono ignorare i file non modificati e segnalare le traduzioni mancanti, obsolete o strutturalmente incomplete.

I contenuti tradotti restano nel repository, dove possono essere revisionati, sottoposti al controllo delle versioni e aggiornati insieme all'origine.

I file di origine e le celle dei notebook ora usano SHA-256. Dopo l'aggiornamento, i metadati MD5 precedenti contrassegnano una sola volta le traduzioni come obsolete. Visualizza in anteprima i file interessati con `translate -l "ko" -md --dry-run` prima di eseguire un batch di traduzione a pagamento.

I metadati specifici per lingua tengono traccia dell'aggiornamento delle traduzioni; scopri di più su [come gestire le traduzioni come artefatti software sottoposti al controllo delle versioni](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## Scegli la tua interfaccia

| Interfaccia | Ideale per | Guida |
| --- | --- | --- |
| CLI | Lavoro e script su repository locali | [Riferimento della CLI](./docs/cli.md) |
| API Python | Applicazioni e automazione personalizzata | [API Python](./docs/api.md) |
| Server MCP | Flussi di lavoro con agenti ed editor, inclusa la traduzione di blocchi Markdown e di notebook da parte di agenti host | [Server MCP](./docs/mcp.md) |
| GitHub Actions | Traduzione di repository in CI | [GitHub Actions](./docs/github-actions.md) |
| Container | Esecuzioni CLI isolate o ripetibili | [Esecuzione rapida](#container) |

### Container

Esecuzione rapida del container con Bash o Zsh:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

Esecuzione rapida del container con PowerShell:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Segnalato da Microsoft

- **La serie The Future of AI di Microsoft:** [Promuovi la collaborazione globale con Co-op Translator: automatizza la traduzione di Markdown e immagini usando Azure AI Foundry](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Apri su Microsoft:** [Accessibilità multilingue con Co-op Translator: un caso di studio su Phi-3 Cookbook](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [Padroneggia le traduzioni multilingue: scopri Co-op Translator con Azure](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Apri su Microsoft: Co-op Translator e Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## Casi di studio e approfondimenti ingegneristici

### Casi di studio

- [Automatizza la traduzione di Markdown e immagini con Co-op Translator: caso di studio Phi-3 Cookbook](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [Traduzione dei programmi AI e ML for Beginners in meno di un giorno](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### Approfondimenti ingegneristici

- [Ripensare la traduzione della documentazione: trattare le traduzioni come risorse software sottoposte al controllo delle versioni](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [Correggere Markdown danneggiato nella traduzione AI: rendere più robusta una pipeline di produzione](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## Documentazione

- [Sito della documentazione](https://azure.github.io/co-op-translator/)
- [Scegli il tuo flusso di lavoro](./docs/workflows.md)
- [Configurazione](./docs/configuration.md)
- [Configurazione di Azure AI](./docs/azure-ai-setup.md)
- [Riferimento della CLI](./docs/cli.md)
- [API Python](./docs/api.md)
- [Server MCP](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [Modello delle lingue README](./docs/readme-languages-template.md)
- [Lingue supportate](./docs/supported-languages.md)
- [Risoluzione dei problemi](./docs/troubleshooting.md)

### Guida specifica per Microsoft

> [!NOTE]
> Solo per i responsabili dei repository Microsoft «For Beginners».

- [Aggiornamento dell'elenco «altri corsi»](./docs/microsoft-beginners.md)

## Lingue supportate e clonazione

Co-op Translator supporta oltre 50 codici di lingua e località. Espandi questa sezione per sfogliare i file README tradotti e scoprire come clonare il repository senza le risorse di traduzione.

<details>
<summary>Visualizza le lingue supportate e le istruzioni per sparse-checkout</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabo](../ar/README.md) | [Bengalese](../bn/README.md) | [Bulgaro](../bg/README.md) | [Birmano (Myanmar)](../my/README.md) | [Cinese (Semplificato)](../zh-CN/README.md) | [Cinese (Tradizionale, Hong Kong)](../zh-HK/README.md) | [Cinese (Tradizionale, Macao)](../zh-MO/README.md) | [Cinese (Tradizionale, Taiwan)](../zh-TW/README.md) | [Croato](../hr/README.md) | [Ceco](../cs/README.md) | [Danese](../da/README.md) | [Olandese](../nl/README.md) | [Estone](../et/README.md) | [Finlandese](../fi/README.md) | [Francese](../fr/README.md) | [Tedesco](../de/README.md) | [Greco](../el/README.md) | [Ebraico](../he/README.md) | [Hindi](../hi/README.md) | [Ungherese](../hu/README.md) | [Indonesiano](../id/README.md) | [Italiano](./README.md) | [Giapponese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Coreano](../ko/README.md) | [Lituano](../lt/README.md) | [Malese](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepalese](../ne/README.md) | [Pidgin nigeriano](../pcm/README.md) | [Norvegese](../no/README.md) | [Persiano (Farsi)](../fa/README.md) | [Polacco](../pl/README.md) | [Portoghese (Brasile)](../pt-BR/README.md) | [Portoghese (Portogallo)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Rumeno](../ro/README.md) | [Russo](../ru/README.md) | [Serbo (Cirillico)](../sr/README.md) | [Slovacco](../sk/README.md) | [Sloveno](../sl/README.md) | [Spagnolo](../es/README.md) | [Swahili](../sw/README.md) | [Svedese](../sv/README.md) | [Tagalog (Filippino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thailandese](../th/README.md) | [Turco](../tr/README.md) | [Ucraino](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamita](../vi/README.md)

> **Preferisci clonare in locale?**
>
> Questo repository include oltre 50 traduzioni, che aumentano notevolmente le dimensioni del download. Per clonarlo senza le traduzioni, usa lo sparse checkout:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> In questo modo avrai tutto ciò che ti serve per completare il corso, con un download molto più rapido.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## Contribuire

Conosci una lingua e hai notato un problema di traduzione? [Fai il tuo primo contributo senza scrivere codice](./CONTRIBUTING.md#your-first-contribution-no-coding-required) condividendo un esempio o revisionando una correzione proposta.

Consulta [CONTRIBUTING.md](./CONTRIBUTING.md) per informazioni sulla configurazione dell'ambiente di sviluppo, le convenzioni di codifica e le procedure per le pull request.

[![Collaboratori di co-op-translator](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## Codice di condotta

Questo progetto ha adottato il [Codice di condotta Microsoft per l'open source](https://opensource.microsoft.com/codeofconduct/).
Per ulteriori informazioni, consulta le [FAQ sul Codice di condotta](https://opensource.microsoft.com/codeofconduct/faq/) oppure contatta [opencode@microsoft.com](mailto:opencode@microsoft.com) per ulteriori domande o commenti.

## IA responsabile

Microsoft si impegna ad aiutare i clienti a usare responsabilmente i propri prodotti di IA, a condividere quanto appreso e a costruire collaborazioni basate sulla fiducia attraverso strumenti come le Note sulla trasparenza e le Valutazioni d'impatto. Molte di queste risorse sono disponibili all'indirizzo [https://aka.ms/RAI](https://aka.ms/RAI).
L'approccio di Microsoft all'IA responsabile si fonda sui principi di equità, affidabilità e sicurezza, privacy e protezione, inclusività, trasparenza e responsabilità.

I modelli su larga scala di linguaggio naturale, immagini e voce, come quelli usati in questo esempio, possono potenzialmente comportarsi in modi ingiusti, inaffidabili o offensivi, causando danni. Consulta la [Nota sulla trasparenza del servizio Azure OpenAI](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) per conoscere i rischi e le limitazioni.

L'approccio consigliato per mitigare questi rischi consiste nell'includere nell'architettura un sistema di sicurezza in grado di rilevare e prevenire comportamenti dannosi. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) fornisce un livello di protezione indipendente, in grado di rilevare contenuti dannosi generati dagli utenti e dall'IA nelle applicazioni e nei servizi. Azure AI Content Safety include API per testo e immagini che consentono di rilevare contenuti dannosi. È inoltre disponibile Content Safety Studio, uno strumento interattivo che permette di visualizzare, esplorare e provare codice di esempio per rilevare contenuti dannosi in diverse modalità. La seguente documentazione di [avvio rapido](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) illustra come inviare richieste al servizio.

Un altro aspetto da considerare è la prestazione complessiva dell'applicazione. Nelle applicazioni multimodali e con più modelli, per prestazioni intendiamo che il sistema funzioni come previsto da te e dai tuoi utenti, anche evitando di generare contenuti dannosi. È importante valutare le prestazioni complessive dell'applicazione usando [metriche di qualità della generazione e di rischio e sicurezza](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

Puoi valutare la tua applicazione di IA nell'ambiente di sviluppo usando l' [SDK prompt flow](https://microsoft.github.io/promptflow/index.html). Dato un set di dati di test o un obiettivo, i risultati generati dalla tua applicazione di IA generativa vengono misurati quantitativamente con valutatori integrati o personalizzati a tua scelta. Per iniziare a usare l'SDK prompt flow per valutare il sistema, puoi seguire la [guida introduttiva](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). Una volta eseguita una valutazione, puoi [visualizzare i risultati in Azure AI Studio](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## Marchi

Questo progetto può contenere marchi o loghi relativi a progetti, prodotti o servizi. L'uso autorizzato dei marchi o dei loghi Microsoft
è soggetto alle
[Linee guida Microsoft sui marchi e sul brand](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
L'uso di marchi o loghi Microsoft in versioni modificate di questo progetto non deve creare confusione né suggerire una sponsorizzazione da parte di Microsoft.
Qualsiasi utilizzo di marchi o loghi di terze parti è soggetto alle relative politiche.

## Come ottenere assistenza

Per problemi relativi al progetto, apri una [issue su GitHub](https://github.com/Azure/co-op-translator/issues). Per domande sulla creazione di applicazioni di IA, usa i canali della community Microsoft Foundry:

[![Discord di Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Forum per sviluppatori di Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)
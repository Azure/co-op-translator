# Co-op Translator

Mențineți actualizată documentația GitHub multilingvă pe măsură ce evoluează sursa.

Co-op Translator detectează modificările din conținutul sursă, actualizează traducerile învechite și păstrează linkurile și structura fișierelor Markdown, a notebookurilor Jupyter și a imaginilor.

**Utilizarea unui agent AI?** Instalați [competența Co-op Translator](./docs/agents.md) pentru a traduce documentația depozitului, a sincroniza fișierele modificate și a examina rezultatele. Folosiți-o când mai multe limbi, documente cu linkuri sau actualizări recurente necesită un flux de lucru repetabil.

Traduceți fișiere Markdown și notebookuri cu **Azure OpenAI, OpenAI sau Anthropic**. Traducerea imaginilor folosește implicit **GPT-6.1 Terra pe Azure OpenAI**. Acesta citește și traduce textul într-o singură solicitare, apoi programul de redare existent îl plasează pe imaginea originală. [Configurați Terra sau alegeți Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Cu acreditările Document Intelligence configurate, un răspuns nevalid privind imaginea de la Azure OpenAI este reîncercat pentru imaginea și limba respectivă, folosind OCR separat și traducerea textului.

> [!WARNING]
> **Actualizarea de la 0.24.x** — Dacă nu este selectat niciun furnizor de imagini, rulările pentru imagini trimit acum imaginea completă către Azure OpenAI. Configurați implementarea Terra înainte de actualizare sau setați `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` pentru OCR separat. Pentru a păstra temporar furnizorul anterior, setați explicit `azure_computer_vision` Microsoft va [retrage Image Analysis 4.0 pe 25 septembrie 2028](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). Rulările care conțin doar text nu sunt afectate.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Pachet Python](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![Container: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![Licență: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![Descărcări lunare](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[Începeți](#get-started)** · **[Vedeți depozite reale](#see-co-op-translator-in-real-repositories)** · **[Citiți documentația](https://azure.github.io/co-op-translator/)**

## Vedeți rezultatul, apoi încercați

Vedeți Co-op Translator în acțiune în **AI Agents for Beginners**: aceeași secțiune README în engleză și coreeană.

| Engleză | Coreeană |
| --- | --- |
| [![README în engleză: Noțiuni introductive](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![README în coreeană: Noțiuni introductive](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[Sursa în engleză](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [Traducerea în coreeană](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[Încercați exemplul de traducere simplă](./docs/first-translation.md)**: previzualizați două fișiere Markdown fără acreditări, traduceți-le, editați sursa și examinați diferențele traducerii și rezultatele revizuirii.

Interfața CLI actualizează fișierele modificate și omite traducerile neschimbate.

**Editarea manuală a traducerilor?** Când sursa se modifică, fluxurile de lucru CLI și Actions implicite retraduc întregul fișier afectat și vă pot suprascrie formulările. Examinați fiecare actualizare înainte de îmbinare. Păstrarea editărilor umane acceptate la nivel de bloc Markdown necesită un furnizor opțional de stare a traducerii prin [API-ul Python](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Integrările Python pot alege o opțiune separată pentru [implementarea Azure pentru recuperarea Markdown](./docs/api.md#configure-markdown-recovery-models).

## De ce Co-op Translator?

Traducerea nu se încheie când un model returnează text. Documentația unui depozit trebuie să rămână completă, ușor de navigat și sincronizată după fiecare modificare a sursei.

| Problemă | Cum ajută Co-op Translator |
| --- | --- |
| Conținutul sursă se modifică constant | Hashurile sursei și metadatele specifice limbii identifică fișierele învechite și omit traducerile neschimbate. |
| Documentele lungi nu încap într-un singur răspuns fiabil al modelului | Markdown este împărțit în segmente ușor de gestionat, cu reîncercări și resegmentare pentru secțiunile care nu au fost procesate cu succes. |
| Modelele pot modifica structura Markdown sau destinațiile linkurilor | Verificările structurii și protecția bazată pe analizatoare păstrează URL-urile, codul și structura Markdown. |
| Linkurile trebuie să urmeze structura arborelui depozitului tradus | Linkurile relative pentru fișiere Markdown, notebookuri, imagini și fișiere README sunt rescrise pentru `translations/<lang>/...`. |
| Un depozit conține mai mult decât proză | Un singur flux de lucru poate gestiona Markdown, notebookuri Jupyter, textul din imagini și revizuirea la nivel de depozit. |

## Vedeți Co-op Translator în depozite reale

Co-op Translator a fost utilizat în depozite Microsoft cu resurse educaționale open-source, care combină lecții, exemple de cod, linkuri, notebookuri și materiale suplimentare.

| Depozit | Traduceri |
| --- | --- |
| [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | [Răsfoiți traducerile](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | [Răsfoiți traducerile](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) | [Răsfoiți traducerile](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Explorați mai multe depozite Microsoft cu resurse educaționale multilingve</summary>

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

## Începeți

Instalați Co-op Translator și previzualizați rezultatul fără a configura acreditările furnizorului:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

Configurați [acreditările Azure OpenAI, OpenAI sau Anthropic](./docs/configuration.md), apoi rulați traducerea și revizuirea deterministă:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Pentru prima rulare, începeți cu [Alegeți fluxul de lucru](./docs/workflows.md). Compară traducerea locală, automatizarea Python, GitHub Actions, containerele și integrarea cu agenți sau editori.

Pentru site-urile de documentație cu un dosar de traduceri personalizat, folosiți
`translate -r docs --translations-dir i18n -l "ko" -md` pentru a scrie în
`docs/i18n/ko/`. Consultați [referința CLI](./docs/cli.md#common-examples) pentru regulile privind căile.

Pentru loturi mai mari de text, folosiți `translate -l "ko ja" -md --concurrency 4` pentru a procesa simultan până la patru perechi de fișier și limbă. Valoarea implicită este unu. Consultați/concurența textului [privind domeniul de aplicare și utilizarea.](./docs/cli.md#text-concurrency) pentru informații despre domeniul de aplicare și utilizare.

Doriți mai întâi o solicitare de îmbinare cu traducerea? Urmați [Prima solicitare de îmbinare cu traducerea README](./docs/github-actions.md#your-first-readme-translation-pr): alegeți o limbă, previzualizați rezultatul, apoi generați și revizuiți o traducere README înainte de îmbinare. Nu este necesară configurarea unui serviciu de imagini.

## Cum funcționează

1. **Planificare:** scanați depozitul, normalizați codurile limbilor și identificați conținutul sursă nou sau învechit.
2. **Traducere:** procesați Markdown, celulele notebookurilor și textul din imagini cu furnizorii configurați. Agenții gazdă MCP pot traduce Markdown și segmentele notebookurilor.
3. **Păstrarea structurii:** protejați codul și destinațiile URL, apoi rescrieți căile relative pentru arborele depozitului tradus.
4. **Urmărire și revizuire:** salvați metadate specifice limbii, astfel încât rulările ulterioare să poată omite fișierele neschimbate și să raporteze traducerile lipsă, învechite sau incomplete din punct de vedere structural.

Conținutul tradus rămâne în depozit, unde poate fi revizuit, versionat și actualizat împreună cu sursa.

Fișierele sursă și celulele notebookurilor folosesc acum SHA-256. La actualizare, metadatele MD5 mai vechi marchează o singură dată traducerile ca învechite. Previzualizați fișierele afectate cu `translate -l "ko" -md --dry-run` înainte de a rula un lot de traduceri contra cost.

Metadatele specifice limbii urmăresc actualitatea traducerilor; aflați mai multe despre [gestionarea traducerilor ca artefacte software versionate](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## Alegeți interfața

| Interfață | Potrivită pentru | Ghid |
| --- | --- | --- |
| CLI | Lucrul cu depozite locale și scripturi | [Referință CLI](./docs/cli.md) |
| API Python | Aplicații și automatizare personalizată | [API Python](./docs/api.md) |
| Server MCP | Fluxuri de lucru cu agenți și editori, inclusiv traducerea de către agenți gazdă a Markdown și a segmentelor notebookurilor | [Server MCP](./docs/mcp.md) |
| GitHub Actions | Traducerea depozitului în CI | [GitHub Actions](./docs/github-actions.md) |
| Container | Rulări CLI izolate sau repetabile | [Rulare rapidă](#container) |

### Container

Rulare rapidă în container cu Bash sau Zsh:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

Rulare rapidă în container cu PowerShell:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Recomandat de Microsoft

- **Seria The Future of AI de la Microsoft:** [Deblocați colaborarea globală cu Co-op Translator: automatizați traducerea Markdown și a imaginilor folosind Azure AI Foundry](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Deschideți pe Microsoft:** [Deblocarea accesibilității multilingve cu Co-op Translator: studiu de caz despre Phi-3 Cookbook](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [Stăpânirea multilingvismului: descoperiți Co-op Translator cu Azure](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Deschideți pe Microsoft: Co-op Translator și Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## Studii de caz și analize tehnice aprofundate

### Studii de caz

- [Automatizarea traducerii Markdown și a imaginilor cu Co-op Translator: studiu de caz despre Phi-3 Cookbook](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [Traducerea programelor AI și ML for Beginners în mai puțin de o zi](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### Analize tehnice aprofundate

- [Regândirea traducerii documentației: tratarea traducerilor ca resurse software versionate](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [Remedierea Markdown-ului defect în traducerea AI: consolidarea unei conducte de producție](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## Documentație

- [Site-ul documentației](https://azure.github.io/co-op-translator/)
- [Alegeți fluxul de lucru](./docs/workflows.md)
- [Configurare](./docs/configuration.md)
- [Configurarea Azure AI](./docs/azure-ai-setup.md)
- [Referință CLI](./docs/cli.md)
- [API Python](./docs/api.md)
- [Server MCP](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [Șablon pentru limbile README](./docs/readme-languages-template.md)
- [Limbi acceptate](./docs/supported-languages.md)
- [Depanare](./docs/troubleshooting.md)

### Ghid specific Microsoft

> [!NOTE]
> Numai pentru administratorii depozitelor Microsoft „For Beginners”.

- [Actualizarea listei „alte cursuri”](./docs/microsoft-beginners.md)

## Limbi acceptate și clonare

Co-op Translator acceptă peste 50 de coduri de limbă și de localizare. Extindeți această secțiune pentru a răsfoi fișierele README traduse și a vedea cum se clonează depozitul fără resursele de traducere.

<details>
<summary>Vedeți limbile acceptate și instrucțiunile pentru sparse-checkout</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabă](../ar/README.md) | [Bengaleză](../bn/README.md) | [Bulgară](../bg/README.md) | [Birmaneză (Myanmar)](../my/README.md) | [Chineză (simplificată)](../zh-CN/README.md) | [Chineză (tradițională, Hong Kong)](../zh-HK/README.md) | [Chineză (tradițională, Macao)](../zh-MO/README.md) | [Chineză (tradițională, Taiwan)](../zh-TW/README.md) | [Croată](../hr/README.md) | [Cehă](../cs/README.md) | [Daneză](../da/README.md) | [Neerlandeză](../nl/README.md) | [Estonă](../et/README.md) | [Finlandeză](../fi/README.md) | [Franceză](../fr/README.md) | [Germană](../de/README.md) | [Greacă](../el/README.md) | [Ebraică](../he/README.md) | [Hindi](../hi/README.md) | [Maghiară](../hu/README.md) | [Indoneziană](../id/README.md) | [Italiană](../it/README.md) | [Japoneză](../ja/README.md) | [Kannada](../kn/README.md) | [Khmeră](../km/README.md) | [Coreeană](../ko/README.md) | [Lituaniană](../lt/README.md) | [Malaeză](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepaleză](../ne/README.md) | [Pidgin nigerian](../pcm/README.md) | [Norvegiană](../no/README.md) | [Persană (Farsi)](../fa/README.md) | [Poloneză](../pl/README.md) | [Portugheză (Brazilia)](../pt-BR/README.md) | [Portugheză (Portugalia)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Română](./README.md) | [Rusă](../ru/README.md) | [Sârbă (chirilică)](../sr/README.md) | [Slovacă](../sk/README.md) | [Slovenă](../sl/README.md) | [Spaniolă](../es/README.md) | [Swahili](../sw/README.md) | [Suedeză](../sv/README.md) | [Tagalog (Filipineză)](../tl/README.md) | [Tamilă](../ta/README.md) | [Telugu](../te/README.md) | [Thailandeză](../th/README.md) | [Turcă](../tr/README.md) | [Ucraineană](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnameză](../vi/README.md)

> **Preferi să clonezi local?**
>
> Acest depozit include traduceri în peste 50 de limbi, ceea ce mărește semnificativ dimensiunea descărcării. Pentru a clona fără traduceri, folosește checkout parțial:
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
> Astfel, vei avea tot ce îți trebuie pentru a parcurge cursul, cu o descărcare mult mai rapidă.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## Contribuții

Cunoști o limbă și ai observat o problemă de traducere? [Fă-ți prima contribuție fără să scrii cod](./CONTRIBUTING.md#your-first-contribution-no-coding-required) trimițând un exemplu sau examinând o corectură sugerată.

Consultă [CONTRIBUTING.md](./CONTRIBUTING.md) pentru configurarea mediului de dezvoltare, convențiile de programare și îndrumări privind solicitările de extragere.

[![contributorii co-op-translator](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## Codul de conduită

Acest proiect a adoptat [Codul de conduită pentru sursă deschisă al Microsoft](https://opensource.microsoft.com/codeofconduct/).
Pentru mai multe informații, consultă [Întrebări frecvente despre Codul de conduită](https://opensource.microsoft.com/codeofconduct/faq/) sau contactează [opencode@microsoft.com](mailto:opencode@microsoft.com) dacă ai alte întrebări sau comentarii.

## Inteligență artificială responsabilă

Microsoft se angajează să-și ajute clienții să utilizeze produsele sale de inteligență artificială în mod responsabil, să-și împărtășească lecțiile învățate și să construiască parteneriate bazate pe încredere prin instrumente precum Notele de transparență și Evaluările impactului. Multe dintre aceste resurse se găsesc la [https://aka.ms/RAI](https://aka.ms/RAI).
Abordarea Microsoft privind inteligența artificială responsabilă se bazează pe principiile noastre privind inteligența artificială: echitate, fiabilitate și siguranță, confidențialitate și securitate, incluziune, transparență și responsabilitate.

Modelele la scară largă de limbaj natural, imagini și vorbire — precum cele utilizate în acest exemplu — pot avea un comportament nedrept, nesigur sau ofensator, provocând astfel daune. Consultă [Nota de transparență a serviciului Azure OpenAI](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) pentru a te informa cu privire la riscuri și limitări.

Abordarea recomandată pentru atenuarea acestor riscuri este includerea în arhitectura ta a unui sistem de siguranță care poate detecta și preveni comportamentele dăunătoare. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) oferă un nivel independent de protecție, capabil să detecteze conținutul dăunător generat de utilizatori și de inteligența artificială în aplicații și servicii. Azure AI Content Safety include API-uri pentru text și imagini, care îți permit să detectezi materialele dăunătoare. De asemenea, avem un studio interactiv Content Safety Studio, unde poți vizualiza, explora și încerca exemple de cod pentru detectarea conținutului dăunător în diferite modalități. Următoarea documentație [de pornire rapidă](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) te ghidează în efectuarea de solicitări către serviciu.

Un alt aspect de luat în considerare este performanța generală a aplicației. În cazul aplicațiilor multimodale și cu mai multe modele, considerăm că performanța înseamnă că sistemul funcționează conform așteptărilor tale și ale utilizatorilor, inclusiv prin evitarea generării de rezultate dăunătoare. Este important să evaluezi performanța aplicației tale în ansamblu folosind [indicatori de calitate a generării, de risc și de siguranță](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

Poți evalua aplicația ta de inteligență artificială în mediul de dezvoltare folosind [SDK-ul prompt flow](https://microsoft.github.io/promptflow/index.html). Indiferent dacă ai un set de date de testare sau o țintă, rezultatele generate de aplicația ta de inteligență artificială generativă sunt măsurate cantitativ folosind evaluatori încorporați sau evaluatori personalizați la alegerea ta. Pentru a începe să folosești SDK-ul prompt flow pentru evaluarea sistemului, poți urma [ghidul de pornire rapidă](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). După ce finalizezi o evaluare, poți [vizualiza rezultatele în Azure AI Studio](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## Mărci comerciale

Acest proiect poate conține mărci comerciale sau sigle ale unor proiecte, produse ori servicii. Utilizarea autorizată a mărcilor comerciale sau a siglelor Microsoft
este supusă și trebuie să respecte
[Regulile Microsoft privind mărcile comerciale și identitatea de brand](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
Utilizarea mărcilor comerciale sau a siglelor Microsoft în versiuni modificate ale acestui proiect nu trebuie să provoace confuzie și nici să sugereze că Microsoft îl sponsorizează.
Orice utilizare a mărcilor comerciale sau a siglelor terților este supusă politicilor respectivilor terți.

## Cum poți obține ajutor

Pentru probleme legate de proiect, deschide o [problemă pe GitHub](https://github.com/Azure/co-op-translator/issues). Pentru întrebări despre dezvoltarea aplicațiilor de inteligență artificială, folosește canalele comunității Microsoft Foundry:

[![Discordul Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Forumul dezvoltatorilor Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)
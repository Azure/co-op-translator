# Co-op Translator

Hoia mitmekeelne GitHubi dokumentatsioon lähtefailide muutudes ajakohasena.

Co-op Translator tuvastab lähtefailide muudatused, uuendab aegunud tõlkeid ning säilitab Markdowni, Jupyteri märkmike ja piltide lingid ning struktuuri.

**AI-agendi kasutamine?** Installi [Co-op Translatori oskus](./docs/agents.md) hoidla dokumentatsiooni tõlkimiseks, muudetud failide sünkroonimiseks ja tulemuste ülevaatamiseks. Kasuta seda, kui korduv töövoog peab hõlmama mitut keelt, lingitud dokumente või regulaarseid uuendusi.

Tõlgi Markdowni ja märkmikke, kasutades **Azure OpenAI-t, OpenAI-d või Anthropic-ut**. Piltide tõlkimisel kasutatakse vaikimisi **Azure OpenAI teenuse GPT-6.1 Terrat**. See loeb ja tõlgib teksti ühe päringuga ning olemasolev renderdaja paigutab selle seejärel algsele pildile. [Konfigureeri Terra või vali Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Kui Document Intelligence'i mandaadid on konfigureeritud, proovitakse vigase Azure OpenAI pilditulemuse korral sama pilti ja keelt uuesti, kasutades eraldi OCR-i ja tekstitõlget.

> [!WARNING]
> **Uuendamine versioonilt 0.24.x** — Kui pilditeenuse pakkujat pole valitud, saadetakse pilditõlke käigus nüüd kogu pilt Azure OpenAI-le. Enne uuendamist konfigureeri oma Terra juurutus või määra `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` eraldi OCR-i kasutamiseks. Eelmise teenusepakkuja ajutiseks kasutamiseks määra `azure_computer_vision` see selgesõnaliselt. Microsoft [lõpetab Image Analysis 4.0 toe 25. septembril 2028](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). Ainult teksti sisaldavaid käivitusi see ei mõjuta.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Pythoni pakett](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![Konteiner: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![Litsents: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![Allalaadimisi kuus](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[Alustamine](#get-started)** · **[Vaata päris hoidlaid](#see-co-op-translator-in-real-repositories)** · **[Loe dokumentatsiooni](https://azure.github.io/co-op-translator/)**

## Vaata tulemust ja proovi järele

Vaata, kuidas Co-op Translatorit kasutatakse projektis **AI-agendid algajatele**: sama README jaotise tõlkimiseks inglise ja korea keelde.

| Inglise keel | Korea keel |
| --- | --- |
| [![Ingliskeelne README: alustamine](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![Koreakeelne README: alustamine](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[Ingliskeelne lähtetekst](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [Koreakeelne tõlge](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[Proovi väikest tõlkenäidet](./docs/first-translation.md)**: vaata kahe Markdowni faili eelvaadet ilma mandaate seadistamata, tõlgi need, muuda lähtefaili ning uuri tõlke erinevusi ja ülevaatuse tulemusi.

CLI uuendab muudetud faile ja jätab muutmata tõlked vahele.

**Tõlgete käsitsi muutmine?** Kui lähtefail muutub, tõlgivad CLI ja Actionsi vaikimisi töövood kogu mõjutatud faili uuesti ning võivad sinu sõnastuse üle kirjutada. Vaata iga uuendus enne ühendamist üle. Heakskiidetud inimeste tehtud muudatuste säilitamiseks Markdowni ploki tasemel on vaja valikulist [Pythoni API tõlkeoleku pakkujat](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Pythoni integratsioonid saavad valida eraldi [Azure'i juurutuse Markdowni taastamiseks](./docs/api.md#configure-markdown-recovery-models).

## Miks kasutada Co-op Translatorit?

Tõlkimine ei ole lõppenud, kui mudel teksti tagastab. Hoidla dokumentatsioon peab jääma täielikuks, hõlpsasti navigeeritavaks ja sünkroonituks ka pärast iga lähtefaili muudatust.

| Probleem | Kuidas Co-op Translator aitab |
| --- | --- |
| Lähtesisu muutub pidevalt | Lähtefailide räsid ja keelepõhised metaandmed tuvastavad aegunud failid ning jätavad muutmata tõlked vahele. |
| Pikad dokumendid ei mahu usaldusväärselt ühe mudelivastuse sisse | Markdown jaotatakse hallatavateks tükkideks ning nurjunud jaotisi proovitakse uuesti ja tükeldatakse uuesti. |
| Mudelid võivad Markdowni struktuuri või sihtkohti muuta | Struktuurikontrollid ja parseripõhine kaitse säilitavad Markdowni URL-id, koodi ja struktuuri. |
| Lingid peavad järgima tõlgitud hoidla kataloogipuud | Markdowni, märkmike, piltide ja README-failide suhtelised lingid kirjutatakse ümber vastavalt `translations/<lang>/...`. |
| Hoidla sisaldab enamat kui proosateksti | Üks töövoog saab hallata Markdowni, Jupyteri märkmikke, piltidel olevat teksti ja hoidlaülest ülevaatust. |

## Vaata Co-op Translatorit päris hoidlates

Co-op Translatorit on kasutatud Microsofti avatud lähtekoodiga õppehoidlates, mis ühendavad õppetükke, koodinäiteid, linke, märkmikke ja abifaile.

| Hoidla | Tõlked |
| --- | --- |
| [AI-agendid algajatele](https://github.com/microsoft/ai-agents-for-beginners) | [Sirvi tõlkeid](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generatiivne tehisintellekt algajatele](https://github.com/microsoft/generative-ai-for-beginners) | [Sirvi tõlkeid](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP algajatele](https://github.com/microsoft/mcp-for-beginners) | [Sirvi tõlkeid](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Tutvu teiste mitmekeelsete Microsofti õppehoidlatega</summary>

- [LangChain4j algajatele](https://github.com/microsoft/LangChain4j-for-Beginners)
- [AZD algajatele](https://github.com/microsoft/AZD-for-beginners)
- [Edge AI algajatele](https://github.com/microsoft/edgeai-for-beginners)
- [AI-agentide loomine nullist tootmiskeskkonnani](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [MCP Serveri ja PostgreSQL-i näide – jaemüügi analüüs](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [Generatiivne tehisintellekt algajatele .NET-iga](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [Generatiivne tehisintellekt algajatele Javaga](https://github.com/microsoft/generative-ai-for-beginners-java)
- [Masinõpe algajatele](https://aka.ms/ml-beginners)
- [Andmeteadus algajatele](https://aka.ms/datascience-beginners)
- [Tehisintellekt algajatele](https://aka.ms/ai-beginners)
- [Küberturvalisus algajatele](https://github.com/microsoft/Security-101)
- [Veebiarendus algajatele](https://aka.ms/webdev-beginners)
- [Asjade internet algajatele](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## Alustamine

Installi Co-op Translator ja vaata töö eelvaadet ilma teenusepakkuja mandaate seadistamata:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

Konfigureeri [Azure OpenAI, OpenAI või Anthropic-u mandaadid](./docs/configuration.md), seejärel käivita tõlkimine ja deterministlik ülevaatus:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Esimesel käivitamisel alusta juhendist [Vali oma töövoog](./docs/workflows.md). Seal võrreldakse kohalikku tõlkimist, Pythoni automatiseerimist, GitHub Actionsit, konteinereid ning agentide või redaktoritega integreerimist.

Kohandatud tõlkekaustaga dokumentatsioonisaitide puhul kasuta
`translate -r docs --translations-dir i18n -l "ko" -md` kirjutamiseks asukohta
`docs/i18n/ko/`. Vaata [CLI viidet](./docs/cli.md#common-examples) asukohareeglite kohta.

Suuremate tekstikoguste puhul kasuta `translate -l "ko ja" -md --concurrency 4` kuni nelja faili/keele tõlke korraga töötlemiseks. Vaikimisi on arv üks. Vaata [teksti samaaegset töötlemist](./docs/cli.md#text-concurrency) ulatuse ja kasutuse kohta.

Kas soovid esmalt tõlke pull-päringut? Järgi juhendit [Sinu esimene README tõlke pull-päring](./docs/github-actions.md#your-first-readme-translation-pr): vali üks keel, vaata töö eelvaadet ning loo ja vaata enne ühendamist üle README tõlge. Pilditeenuse seadistamine pole vajalik.

## Kuidas see töötab

1. **Kavanda:** skaneeri hoidla, ühtlusta keelekoodid ning tuvasta uus või aegunud lähtesisu.
2. **Tõlgi:** töötle Markdowni, märkmikulahtrid ja pilditeksti konfigureeritud teenusepakkujatega. MCP-hosti agendid saavad tõlkida Markdowni ja märkmike tükke.
3. **Säilita struktuur:** kaitse koodi ja URL-ide sihtkohti ning kirjuta suhtelised teed ümber vastavalt tõlgitud hoidla kataloogipuule.
4. **Jälgi ja vaata üle:** salvesta keelepõhised metaandmed, et järgnevad käivitused saaks muutmata faile vahele jätta ning teatada puuduvatest, aegunud või struktuurilt mittetäielikest tõlgetest.

Tõlgitud sisu jääb hoidlasse, kus seda saab üle vaadata, versioonida ja koos lähtesisuga uuendada.

Lähtefailide ja märkmikulahtrite puhul kasutatakse nüüd SHA-256 algoritmi. Uuendamisel märgivad vanemad MD5-metaandmed tõlked ühe korra aegunuks. Enne tasulise tõlkepartii käivitamist vaata mõjutatud failide eelvaadet käsuga `translate -l "ko" -md --dry-run` .

Keelepõhised metaandmed jälgivad tõlgete ajakohasust; loe lisaks, kuidas [hallata tõlkeid versioonitud tarkvaravaradena](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## Vali liides

| Liides | Sobib kõige paremini | Juhend |
| --- | --- | --- |
| CLI | Kohalik töö hoidlaga ja skriptid | [CLI viide](./docs/cli.md) |
| Pythoni API | Rakendused ja kohandatud automatiseerimine | [Pythoni API](./docs/api.md) |
| MCP-server | Agendi ja redaktori töövood, sealhulgas Markdowni ja märkmike tükkide tõlkimine host-agendi abil | [MCP-server](./docs/mcp.md) |
| GitHub Actions | Hoidla tõlkimine CI-s | [GitHub Actions](./docs/github-actions.md) |
| Konteiner | Isoleeritud või korratavad CLI käivitused | [Kiirkäivitus](#container) |

### Konteiner

Konteineri kiirkäivitus Bashis või Zsh-is:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

Konteineri kiirkäivitus PowerShellis:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Microsofti tutvustatud

- **Microsofti sari „AI tulevik”:** [Ava ülemaailmse koostöö võimalused Co-op Translatoriga: automatiseeri Markdowni ja piltide tõlkimine Azure AI Foundry abil](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Ava Microsoftis:** [Mitmekeelse ligipääsetavuse edendamine Co-op Translatoriga: Phi-3 Cookbooki juhtumiuuring](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [Mitmekeelse meisterlikkuse avastamine: tutvu Co-op Translatoriga Azure'i abil](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Ava Microsoftis: Co-op Translator ja Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## Juhtumiuuringud ja põhjalikud tehnilised ülevaated

### Juhtumiuuringud

- [Markdowni ja piltide tõlkimise automatiseerimine Co-op Translatoriga: Phi-3 Cookbooki juhtumiuuring](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [Tehisintellekti ja masinõppe algajate õppekavade tõlkimine vähem kui päevaga](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### Põhjalikud tehnilised ülevaated

- [Dokumentatsiooni tõlkimise ümbermõtestamine: tõlgete käsitlemine versioonitud tarkvaravaradena](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [Vigase Markdowni parandamine tehisintellekti tõlgetes: tootmiskeskkonna töövoo tugevdamine](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## Dokumentatsioon

- [Dokumentatsiooni sait](https://azure.github.io/co-op-translator/)
- [Vali oma töövoog](./docs/workflows.md)
- [Konfiguratsioon](./docs/configuration.md)
- [Azure AI seadistamine](./docs/azure-ai-setup.md)
- [CLI viide](./docs/cli.md)
- [Pythoni API](./docs/api.md)
- [MCP-server](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [README keelte mall](./docs/readme-languages-template.md)
- [Toetatud keeled](./docs/supported-languages.md)
- [Tõrkeotsing](./docs/troubleshooting.md)

### Microsofti erijuhend

> [!NOTE]
> Ainult Microsofti „For Beginners” hoidlate haldajatele.

- [Loendi „muud kursused” uuendamine](./docs/microsoft-beginners.md)

## Toetatud keeled ja kloonimine

Co-op Translator toetab enam kui 50 keele- ja piirkonnakoodi. Laienda seda jaotist, et sirvida tõlgitud README-faile ja vaadata, kuidas hoidlat ilma tõlkevaradeta kloonida.

<details>
<summary>Vaata toetatud keeli ja osalise väljavõtte juhiseid</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[araabia keel](../ar/README.md) | [bengali keel](../bn/README.md) | [bulgaaria keel](../bg/README.md) | [birma keel (Myanmar)](../my/README.md) | [hiina keel (lihtsustatud)](../zh-CN/README.md) | [hiina keel (traditsiooniline, Hongkong)](../zh-HK/README.md) | [hiina keel (traditsiooniline, Macau)](../zh-MO/README.md) | [hiina keel (traditsiooniline, Taiwan)](../zh-TW/README.md) | [horvaadi keel](../hr/README.md) | [tšehhi keel](../cs/README.md) | [taani keel](../da/README.md) | [hollandi keel](../nl/README.md) | [eesti keel](./README.md) | [soome keel](../fi/README.md) | [prantsuse keel](../fr/README.md) | [saksa keel](../de/README.md) | [kreeka keel](../el/README.md) | [heebrea keel](../he/README.md) | [hindi keel](../hi/README.md) | [ungari keel](../hu/README.md) | [indoneesia keel](../id/README.md) | [itaalia keel](../it/README.md) | [jaapani keel](../ja/README.md) | [kannada keel](../kn/README.md) | [khmeeri keel](../km/README.md) | [korea keel](../ko/README.md) | [leedu keel](../lt/README.md) | [malai keel](../ms/README.md) | [malajalami keel](../ml/README.md) | [marathi keel](../mr/README.md) | [nepali keel](../ne/README.md) | [Nigeeria pidžin](../pcm/README.md) | [norra keel](../no/README.md) | [pärsia keel (farsi)](../fa/README.md) | [poola keel](../pl/README.md) | [portugali keel (Brasiilia)](../pt-BR/README.md) | [portugali keel (Portugal)](../pt-PT/README.md) | [pandžabi keel (Gurmukhi)](../pa/README.md) | [rumeenia keel](../ro/README.md) | [vene keel](../ru/README.md) | [serbia keel (kirillitsa)](../sr/README.md) | [slovaki keel](../sk/README.md) | [sloveeni keel](../sl/README.md) | [hispaania keel](../es/README.md) | [suahiili keel](../sw/README.md) | [rootsi keel](../sv/README.md) | [tagalogi keel (filipiini keel)](../tl/README.md) | [tamili keel](../ta/README.md) | [telugu keel](../te/README.md) | [tai keel](../th/README.md) | [türgi keel](../tr/README.md) | [ukraina keel](../uk/README.md) | [urdu keel](../ur/README.md) | [vietnami keel](../vi/README.md)

> **Eelista kloonimist kohalikku arvutisse?**
>
> See repositoorium sisaldab üle 50 keele tõlke, mis suurendavad allalaaditava sisu mahtu märkimisväärselt. Tõlgeteta kloonimiseks kasuta hõredat väljavõtet:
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
> Nii saad kõik kursuse läbimiseks vajaliku ja allalaadimine on palju kiirem.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## Kaastöö

Oskad mõnda keelt ja märkasid tõlkes probleemi? [Tee oma esimene kaastöö ilma koodi kirjutamata](./CONTRIBUTING.md#your-first-contribution-no-coding-required) jagades näidet või vaadates üle soovitatud paranduse.

Vaata [CONTRIBUTING.md](./CONTRIBUTING.md) arenduskeskkonna häälestuse, koodimisreeglite ja tõmbetaotluste juhiste kohta.

[![co-op-translatori kaastöölised](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## Käitumisjuhend

See projekt järgib [Microsofti avatud lähtekoodi käitumisjuhendit](https://opensource.microsoft.com/codeofconduct/).
Lisateavet leiad [käitumisjuhendi KKK-st](https://opensource.microsoft.com/codeofconduct/faq/) või võta ühendust aadressil [opencode@microsoft.com](mailto:opencode@microsoft.com) kui sul on lisaküsimusi või kommentaare.

## Vastutustundlik tehisintellekt

Microsoft on pühendunud sellele, et aidata klientidel kasutada meie tehisintellekti tooteid vastutustundlikult, jagada õpitut ja luua usaldusel põhinevaid partnerlussuhteid selliste tööriistade abil nagu läbipaistvusmärkused ja mõjuhinnangud. Paljud neist materjalidest leiad aadressilt [https://aka.ms/RAI](https://aka.ms/RAI).
Microsofti lähenemine vastutustundlikule tehisintellektile põhineb meie tehisintellekti põhimõtetel: õiglus, töökindlus ja ohutus, privaatsus ja turvalisus, kaasatus, läbipaistvus ning vastutus.

Suuremahulised loomuliku keele, pildi ja kõne mudelid – nagu selles näites kasutatavad mudelid – võivad käituda ebaõiglaselt, ebausaldusväärselt või solvavalt ning põhjustada seeläbi kahju. Riskide ja piirangutega tutvumiseks vaata [Azure OpenAI teenuse läbipaistvusmärget](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) et olla riskidest ja piirangutest teadlik.

Soovitatav viis nende riskide vähendamiseks on lisada oma arhitektuuri ohutussüsteem, mis suudab kahjulikku käitumist tuvastada ja ennetada. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) pakub sõltumatut kaitsekihti, mis suudab rakendustes ja teenustes tuvastada kasutajate loodud ning tehisintellekti loodud kahjulikku sisu. Azure AI Content Safety sisaldab teksti- ja pildiliideseid, mille abil saab kahjulikku materjali tuvastada. Lisaks on saadaval interaktiivne Content Safety Studio, kus saab vaadata, uurida ja katsetada näidiskoodi kahjuliku sisu tuvastamiseks eri modaalsustes. Järgmine [kiirstardi juhend](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) näitab, kuidas teenusele päringuid saata.

Arvesse tuleb võtta ka rakenduse üldist jõudlust. Multimodaalsete ja mitme mudeliga rakenduste puhul tähendab jõudlus seda, et süsteem toimib nii, nagu sina ja sinu kasutajad ootate, sealhulgas väldib kahjulike väljundite loomist. Oluline on hinnata kogu rakenduse jõudlust, kasutades [genereerimise kvaliteedi ning riskide ja ohutuse mõõdikuid](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

Tehisintellekti rakendust saab arenduskeskkonnas hinnata, kasutades [prompt flow SDK-d](https://microsoft.github.io/promptflow/index.html). Testandmestiku või sihtväärtuse alusel mõõdetakse sinu generatiivse tehisintellekti rakenduse väljundeid kvantitatiivselt sisseehitatud hindajate või sinu valitud kohandatud hindajate abil. Prompt flow SDK abil süsteemi hindamise alustamiseks järgi [kiirstardi juhendit](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). Pärast hindamise käivitamist saad [tulemusi Azure AI Studios visualiseerida](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## Kaubamärgid

See projekt võib sisaldada projektide, toodete või teenuste kaubamärke või logosid. Microsofti
kaubamärkide või logode lubatud kasutamisel tuleb järgida
[Microsofti kaubamärgi- ja brändijuhiseid](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
Microsofti kaubamärkide või logode kasutamine selle projekti muudetud versioonides ei tohi tekitada segadust ega jätta muljet, et Microsoft projekti toetab.
Kolmandate isikute kaubamärkide või logode kasutamisel tuleb järgida vastavate kolmandate isikute eeskirju.

## Abi saamine

Projektiga seotud probleemide korral ava [GitHubi probleem](https://github.com/Azure/co-op-translator/issues). Tehisintellekti rakenduste loomisega seotud küsimuste korral kasuta Microsoft Foundry kogukonna kanaleid:

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Microsoft Foundry arendajate foorum](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)
# Co-op Translator

Udržujte viacjazyčnú dokumentáciu GitHub aktuálnu spolu so zmenami zdrojového obsahu.

Co-op Translator zisťuje zmeny zdrojového obsahu, aktualizuje zastarané preklady a zachováva odkazy a štruktúru súborov Markdown, poznámkových blokov Jupyter a obrázkov.

**Používanie agenta AI?** Nainštalujte si [skill Co-op Translator](./docs/agents.md) na preklad dokumentácie úložiska, synchronizáciu zmenených súborov a kontrolu výsledkov. Použite ho, keď viacero jazykov, prepojené dokumenty alebo opakujúce sa aktualizácie vyžadujú opakovateľný pracovný postup.

Prekladajte Markdown a poznámkové bloky pomocou **Azure OpenAI, OpenAI alebo Anthropic**. Predvolene sa obrázky prekladajú pomocou **GPT-6.1 Terra v Azure OpenAI**. Text prečíta a preloží v jednej požiadavke a existujúci vykresľovač ho potom umiestni na pôvodný obrázok. [Nakonfigurujte Terra alebo vyberte Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Ak sú nakonfigurované poverenia služby Document Intelligence, neplatná odpoveď Azure OpenAI pre obrázok sa pre daný obrázok a jazyk zopakuje s použitím samostatného OCR a prekladu textu.

> [!WARNING]
> **Aktualizácia z verzie 0.24.x** — Ak nie je vybratý žiadny poskytovateľ obrázkov, pri spracovaní obrázkov sa teraz celý obrázok odosiela do Azure OpenAI. Pred aktualizáciou nakonfigurujte nasadenie Terra alebo nastavte `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` na samostatné OCR. Ak chcete dočasne zachovať predchádzajúceho poskytovateľa, výslovne nastavte `azure_computer_vision` . Spoločnosť Microsoft ukončí [podporu služby Image Analysis 4.0 25. septembra 2028](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). Spracovanie iba textu to neovplyvní.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Balík Python](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![Kontajner: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![Licencia: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![Mesačné stiahnutia](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[Začíname](#get-started)** · **[Pozrite si skutočné úložiská](#see-co-op-translator-in-real-repositories)** · **[Prečítajte si dokumentáciu](https://azure.github.io/co-op-translator/)**

## Pozrite si výsledok a potom to vyskúšajte

Pozrite si Co-op Translator v praxi v **AI Agents for Beginners**: v tej istej časti súboru README v angličtine a kórejčine.

| Angličtina | Kórejčina |
| --- | --- |
| [![Anglický súbor README: Začíname](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![Kórejský súbor README: Začíname](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[Anglický zdroj](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [Kórejský preklad](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[Vyskúšajte jednoduchý príklad prekladu](./docs/first-translation.md)**: zobrazte ukážku dvoch súborov Markdown bez poverení, preložte ich, upravte zdrojový text a prezrite si rozdiely v preklade aj výsledky kontroly.

CLI aktualizuje zmenené súbory a preskočí nezmenené preklady.

**Ručná úprava prekladov?** Keď sa zdrojový text zmení, predvolené pracovné postupy CLI a Actions znova preložia celý dotknutý súbor a môžu prepísať vaše znenie. Pred zlúčením skontrolujte každú aktualizáciu. Zachovanie schválených ľudských úprav na úrovni blokov Markdown vyžaduje voliteľného [poskytovateľa stavu prekladov rozhrania Python API](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Integrácie v Pythone môžu zvoliť samostatné nasadenie [Azure na obnovu súborov Markdown](./docs/api.md#configure-markdown-recovery-models).

## Prečo Co-op Translator?

Preklad sa nekončí vygenerovaním textu modelom. Dokumentácia na úrovni celého úložiska musí zostať úplná, prehľadná a synchronizovaná po každej zmene zdrojového obsahu.

| Problém | Ako pomáha Co-op Translator |
| --- | --- |
| Zdrojový obsah sa neustále mení | Haše zdrojového obsahu a metadáta špecifické pre jazyk identifikujú zastarané súbory a umožňujú preskočiť nezmenené preklady. |
| Dlhé dokumenty sa nedajú spoľahlivo spracovať v jednej odpovedi modelu | Markdown sa rozdelí na zvládnuteľné časti; neúspešné časti sa opakujú a znovu rozdeľujú. |
| Modely môžu zmeniť štruktúru Markdownu alebo ciele odkazov | Kontroly štruktúry a ochrana založená na syntaktickom analyzátore zachovávajú adresy URL, kód a štruktúru Markdownu. |
| Odkazy musia smerovať na správne miesta v preloženom strome úložiska | Relatívne odkazy na súbory Markdown, poznámkové bloky, obrázky a súbory README sa prepíšu tak, aby zodpovedali `translations/<lang>/...`. |
| Úložisko obsahuje viac než len prózu | Jeden pracovný postup dokáže spracovať Markdown, poznámkové bloky Jupyter, text v obrázkoch aj kontrolu na úrovni úložiska. |

## Pozrite si Co-op Translator v skutočných úložiskách

Co-op Translator sa používa v otvorených vzdelávacích úložiskách Microsoftu, ktoré spájajú lekcie, ukážky kódu, odkazy, poznámkové bloky a podporné materiály.

| Úložisko | Preklady |
| --- | --- |
| [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | [Prezerať preklady](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | [Prezerať preklady](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) | [Prezerať preklady](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Preskúmajte ďalšie viacjazyčné vzdelávacie úložiská Microsoftu</summary>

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

## Začíname

Nainštalujte Co-op Translator a zobrazte ukážku práce bez konfigurácie poverení poskytovateľa:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

Nakonfigurujte [poverenia Azure OpenAI, OpenAI alebo Anthropic](./docs/configuration.md)a potom spustite preklad a deterministickú kontrolu:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Pri prvom spustení začnite s možnosťou [Vyberte si pracovný postup](./docs/workflows.md). Porovnáva miestny preklad, automatizáciu v Pythone, GitHub Actions, kontajnery a integráciu s agentmi alebo editormi.

Pre dokumentačné weby s vlastným priečinkom prekladov použite
`translate -r docs --translations-dir i18n -l "ko" -md` na zápis do
`docs/i18n/ko/`. Pravidlá ciest nájdete v [referenčnej príručke CLI](./docs/cli.md#common-examples) .

Pri väčších dávkach textu použite `translate -l "ko ja" -md --concurrency 4` na súbežné spracovanie až štyroch prekladov súborov/a jazykov. Predvolená hodnota je jeden. Ďalšie informácie nájdete v časti [súbežné spracovanie textu](./docs/cli.md#text-concurrency) .

Chcete najprv požiadať o stiahnutie prekladu? Postupujte podľa pokynov v časti [Prvý PR s prekladom súboru README](./docs/github-actions.md#your-first-readme-translation-pr): vyberte jeden jazyk, zobrazte ukážku práce a potom vytvorte a skontrolujte preklad súboru README pred zlúčením. Nastavenie služby na spracovanie obrázkov nie je potrebné.

## Ako to funguje

1. **Plánovanie:** preskenuje úložisko, normalizuje kódy jazykov a identifikuje nový alebo zastaraný zdrojový obsah.
2. **Preklad:** spracuje súbory Markdown, bunky poznámkových blokov a text v obrázkoch pomocou nakonfigurovaných poskytovateľov. Hostiteľskí agenti MCP môžu prekladať časti Markdownu a poznámkových blokov.
3. **Zachovanie štruktúry:** ochráni kód a ciele adries URL a potom prepíše relatívne cesty tak, aby zodpovedali preloženému stromu úložiska.
4. **Sledovanie a kontrola:** uloží metadáta špecifické pre jazyk, aby ďalšie spustenia mohli preskočiť nezmenené súbory a nahlásiť chýbajúce, zastarané alebo štrukturálne neúplné preklady.

Preložený obsah zostáva v úložisku, kde ho možno kontrolovať, verzovať a aktualizovať spolu so zdrojovým obsahom.

Zdrojové súbory a bunky poznámkových blokov teraz používajú SHA-256. Po aktualizácii staršie metadáta MD5 jednorazovo označia preklady ako zastarané. Pred spustením platenej dávky prekladov si pomocou `translate -l "ko" -md --dry-run` zobrazte ukážku dotknutých súborov.

Metadáta špecifické pre jazyk sledujú aktuálnosť prekladov; ďalšie informácie nájdete o [správe prekladov ako verzovaných softvérových artefaktov](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## Vyberte si rozhranie

| Rozhranie | Najvhodnejšie na | Príručka |
| --- | --- | --- |
| CLI | prácu s miestnym úložiskom a skriptmi | [Referenčná príručka CLI](./docs/cli.md) |
| Python API | aplikácie a vlastnú automatizáciu | [Python API](./docs/api.md) |
| Server MCP | pracovné postupy s agentmi a editormi vrátane prekladu častí Markdownu a poznámkových blokov hostiteľským agentom | [Server MCP](./docs/mcp.md) |
| GitHub Actions | preklad úložiska v CI | [GitHub Actions](./docs/github-actions.md) |
| Kontajner | izolované alebo opakovateľné spúšťanie CLI | [Rýchle spustenie](#container) |

### Kontajner

Rýchle spustenie kontajnera pomocou Bash alebo Zsh:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

Rýchle spustenie kontajnera pomocou PowerShell:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Odporúčania Microsoftu

- **Séria Microsoftu The Future of AI:** [Odomknite globálnu spoluprácu pomocou Co-op Translator: automatizujte preklad Markdownu a obrázkov s Azure AI Foundry](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Otvoriť na webe Microsoftu:** [Sprístupnenie viacjazyčného obsahu pomocou Co-op Translator: prípadová štúdia Phi-3 Cookbook](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [Zvládnutie viacjazyčnosti: Preskúmajte Co-op Translator s Azure](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Otvoriť na webe Microsoftu: Co-op Translator a Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## Prípadové štúdie a podrobné technické rozbory

### Prípadové štúdie

- [Automatizácia prekladu Markdownu a obrázkov pomocou Co-op Translator: prípadová štúdia Phi-3 Cookbook](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [Preklad učebných osnov AI and ML for Beginners za menej než jeden deň](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### Podrobné technické rozbory

- [Nový prístup k prekladu dokumentácie: preklady ako verzované softvérové aktíva](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [Oprava poškodeného Markdownu pri preklade pomocou AI: spevnenie produkčného procesu](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## Dokumentácia

- [Web dokumentácie](https://azure.github.io/co-op-translator/)
- [Vyberte si pracovný postup](./docs/workflows.md)
- [Konfigurácia](./docs/configuration.md)
- [Nastavenie Azure AI](./docs/azure-ai-setup.md)
- [Referenčná príručka CLI](./docs/cli.md)
- [Python API](./docs/api.md)
- [Server MCP](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [Šablóna jazykov README](./docs/readme-languages-template.md)
- [Podporované jazyky](./docs/supported-languages.md)
- [Riešenie problémov](./docs/troubleshooting.md)

### Príručka špecifická pre Microsoft

> [!NOTE]
> Len pre správcov úložísk Microsoftu „For Beginners“.

- [Aktualizácia zoznamu „other courses“](./docs/microsoft-beginners.md)

## Podporované jazyky a klonovanie

Co-op Translator podporuje viac než 50 kódov jazykov a miestnych nastavení. Rozbaľte túto časť a prezrite si preložené súbory README aj postup klonovania úložiska bez prekladových súborov.

<details>
<summary>Zobraziť podporované jazyky a pokyny pre sparse-checkout</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabčina](../ar/README.md) | [Bengálčina](../bn/README.md) | [Bulharčina](../bg/README.md) | [Barmčina (Mjanmarsko)](../my/README.md) | [Čínština (Zjednodušená)](../zh-CN/README.md) | [Čínština (Tradičná, Hongkong)](../zh-HK/README.md) | [Čínština (Tradičná, Macao)](../zh-MO/README.md) | [Čínština (Tradičná, Taiwan)](../zh-TW/README.md) | [Chorvátčina](../hr/README.md) | [Čeština](../cs/README.md) | [Dánčina](../da/README.md) | [Holandčina](../nl/README.md) | [Estónčina](../et/README.md) | [Fínčina](../fi/README.md) | [Francúzština](../fr/README.md) | [Nemčina](../de/README.md) | [Gréčtina](../el/README.md) | [Hebrejčina](../he/README.md) | [Hindčina](../hi/README.md) | [Maďarčina](../hu/README.md) | [Indonézština](../id/README.md) | [Taliančina](../it/README.md) | [Japončina](../ja/README.md) | [Kannadčina](../kn/README.md) | [Khmerčina](../km/README.md) | [Kórejčina](../ko/README.md) | [Litovčina](../lt/README.md) | [Malajčina](../ms/README.md) | [Malajálamčina](../ml/README.md) | [Maráthčina](../mr/README.md) | [Nepálčina](../ne/README.md) | [Nigérijský pidžin](../pcm/README.md) | [Nórčina](../no/README.md) | [Perzština (Fársí)](../fa/README.md) | [Poľština](../pl/README.md) | [Portugalčina (Brazília)](../pt-BR/README.md) | [Portugalčina (Portugalsko)](../pt-PT/README.md) | [Pandžábčina (Gurmukhí)](../pa/README.md) | [Rumunčina](../ro/README.md) | [Ruština](../ru/README.md) | [Srbčina (Cyrilika)](../sr/README.md) | [Slovenčina](./README.md) | [Slovinčina](../sl/README.md) | [Španielčina](../es/README.md) | [Svahilčina](../sw/README.md) | [Švédčina](../sv/README.md) | [Tagalčina (Filipínčina)](../tl/README.md) | [Tamilčina](../ta/README.md) | [Telugčina](../te/README.md) | [Thajčina](../th/README.md) | [Turečtina](../tr/README.md) | [Ukrajinčina](../uk/README.md) | [Urdčina](../ur/README.md) | [Vietnamčina](../vi/README.md)

> **Radšej klonujete lokálne?**
>
> Toto úložisko obsahuje preklady do viac ako 50 jazykov, čo výrazne zväčšuje veľkosť sťahovania. Ak chcete klonovať bez prekladov, použite sparse checkout:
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
> Získate tak všetko potrebné na absolvovanie kurzu a stiahnutie bude oveľa rýchlejšie.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## Prispievanie

Ovládate nejaký jazyk a všimli ste si problém v preklade? [Prispejte prvýkrát bez programovania](./CONTRIBUTING.md#your-first-contribution-no-coding-required) zdieľaním príkladu alebo kontrolou navrhovanej opravy.

Pozrite si [CONTRIBUTING.md](./CONTRIBUTING.md) kde nájdete pokyny na nastavenie vývojového prostredia, konvencie kódovania a informácie o odosielaní žiadostí o stiahnutie zmien.

[![prispievatelia projektu co-op-translator](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## Kódex správania

Tento projekt prijal [Kódex správania pre open source projekty spoločnosti Microsoft](https://opensource.microsoft.com/codeofconduct/).
Ďalšie informácie nájdete v [často kladených otázkach ku Kódexu správania](https://opensource.microsoft.com/codeofconduct/faq/) alebo sa obráťte na [opencode@microsoft.com](mailto:opencode@microsoft.com) ak máte ďalšie otázky alebo pripomienky.

## Zodpovedná umelá inteligencia

Spoločnosť Microsoft sa zaväzuje pomáhať zákazníkom zodpovedne používať naše produkty umelej inteligencie, zdieľať získané poznatky a budovať partnerstvá založené na dôvere prostredníctvom nástrojov, ako sú poznámky o transparentnosti a posúdenia vplyvu. Mnohé z týchto zdrojov nájdete na [https://aka.ms/RAI](https://aka.ms/RAI).
Prístup spoločnosti Microsoft k zodpovednej umelej inteligencii vychádza z našich zásad umelej inteligencie: spravodlivosti, spoľahlivosti a bezpečnosti, ochrany súkromia a zabezpečenia, inkluzívnosti, transparentnosti a zodpovednosti.

Veľké jazykové, obrazové a rečové modely – ako tie, ktoré sa používajú v tejto ukážke – sa môžu správať nespravodlivo, nespoľahlivo alebo urážlivo a následne spôsobovať škodu. Prečítajte si, prosím, [poznámku o transparentnosti služby Azure OpenAI](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) aby ste sa oboznámili s rizikami a obmedzeniami.

Odporúčaným spôsobom, ako tieto riziká zmierniť, je zahrnúť do architektúry bezpečnostný systém, ktorý dokáže odhaliť škodlivé správanie a zabrániť mu. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) poskytuje nezávislú vrstvu ochrany, ktorá dokáže v aplikáciách a službách odhaľovať škodlivý obsah vytvorený používateľmi aj umelou inteligenciou. Azure AI Content Safety zahŕňa rozhrania API pre text a obrázky, ktoré umožňujú odhaľovať škodlivý materiál. K dispozícii máme aj interaktívne prostredie Content Safety Studio, v ktorom si môžete prezerať a skúšať ukážkový kód na odhaľovanie škodlivého obsahu v rôznych modalitách. Nasledujúca [dokumentácia ku krátkemu návodu](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) vás prevedie odosielaním požiadaviek službe.

Ďalším aspektom, ktorý treba vziať do úvahy, je celkový výkon aplikácie. V prípade multimodálnych aplikácií využívajúcich viacero modelov chápeme výkon tak, že systém funguje podľa očakávaní vás a vašich používateľov, čo zahŕňa aj nevytváranie škodlivých výstupov. Je dôležité posúdiť výkon celej aplikácie pomocou [metrík kvality generovania, rizika a bezpečnosti](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

Aplikáciu umelej inteligencie môžete vyhodnotiť vo svojom vývojovom prostredí pomocou [súpravy SDK prompt flow](https://microsoft.github.io/promptflow/index.html). Ak máte testovaciu množinu údajov alebo cieľ, výstupy generované vašou aplikáciou umelej inteligencie možno kvantitatívne vyhodnotiť pomocou vstavaných hodnotiteľov alebo vlastných hodnotiteľov podľa vášho výberu. Ak chcete začať vyhodnocovať systém pomocou súpravy SDK prompt flow, postupujte podľa [stručného návodu](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). Po spustení vyhodnocovania môžete [vizualizovať výsledky v Azure AI Studio](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## Ochranné známky

Tento projekt môže obsahovať ochranné známky alebo logá projektov, produktov či služieb. Oprávnené používanie ochranných známok alebo log spoločnosti Microsoft
sa riadi pokynmi a musí byť v súlade s
[Pokynmi spoločnosti Microsoft pre ochranné známky a značku](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
Používanie ochranných známok alebo log spoločnosti Microsoft v upravených verziách tohto projektu nesmie vyvolávať nejasnosti ani naznačovať podporu zo strany spoločnosti Microsoft.
Akékoľvek používanie ochranných známok alebo log tretích strán podlieha pravidlám príslušných tretích strán.

## Pomoc

Ak máte problém s projektom, vytvorte [požiadavku v službe GitHub](https://github.com/Azure/co-op-translator/issues). Ak máte otázky o tvorbe aplikácií umelej inteligencie, využite komunitné kanály Microsoft Foundry:

[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Fórum pre vývojárov Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)
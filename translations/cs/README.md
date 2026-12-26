# Co-op Translator

Udržujte vícejazyčnou dokumentaci na GitHubu aktuální při změnách zdrojových souborů.

Co-op Translator rozpozná změny zdrojového obsahu, aktualizuje zastaralé překlady a zachovává odkazy i strukturu Markdownu, notebooků Jupyter a obrázků.

**Použití agenta AI?** Nainstalujte [dovednost Co-op Translator](./docs/agents.md) pro překlad dokumentace v repozitáři, synchronizaci změněných souborů a kontrolu výsledků. Využijte ji, pokud více jazyků, propojené dokumenty nebo opakované aktualizace vyžadují opakovatelný pracovní postup.

Překládejte Markdown a notebooky pomocí **Azure OpenAI, OpenAI nebo Anthropic**. Výchozím nastavením pro překlad obrázků je **GPT-6.1 Terra v Azure OpenAI**. Text přečte a přeloží v jediné žádosti a stávající vykreslovač jej pak umístí do původního obrázku. [Nakonfigurujte Terra nebo zvolte Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Pokud jsou nakonfigurovány přihlašovací údaje Document Intelligence, neplatná odpověď Azure OpenAI k obrázku se pro daný obrázek a jazyk zkusí znovu pomocí samostatného OCR a překladu textu.

> [!WARNING]
> **Upgrade z verze 0.24.x** — Pokud není vybrán žádný poskytovatel obrázků, úlohy s obrázky nyní odesílají celý obrázek do Azure OpenAI. Před upgradem nakonfigurujte své nasazení Terra, nebo nastavte `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` pro samostatné OCR. Chcete-li dočasně zachovat předchozího poskytovatele, nastavte výslovně `azure_computer_vision` společnost Microsoft ukončí [Image Analysis 4.0 dne 25. září 2028](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). Úloh pouze s textem se to netýká.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Balíček Python](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![Kontejner: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![Licence: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![Měsíční počet stažení](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[Začínáme](#get-started)** · **[Prohlédněte si skutečné repozitáře](#see-co-op-translator-in-real-repositories)** · **[Přečtěte si dokumentaci](https://azure.github.io/co-op-translator/)**

## Podívejte se na výsledek a pak to vyzkoušejte

Podívejte se na Co-op Translator v praxi v **AI Agents for Beginners**: stejné části souboru README v angličtině a korejštině.

| Angličtina | Korejština |
| --- | --- |
| [![Anglické README: Začínáme](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![Korejské README: Začínáme](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[Anglický zdroj](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [Korejský překlad](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[Vyzkoušejte jednoduchý příklad překladu](./docs/first-translation.md)**: zobrazte náhled dvou souborů Markdown bez přihlašovacích údajů, přeložte je, upravte zdroj a prohlédněte si rozdíly v překladu a výsledky kontroly.

CLI aktualizuje změněné soubory a nezměněné překlady přeskočí.

**Ruční úpravy překladů?** Při změně zdroje výchozí pracovní postupy CLI a Actions znovu přeloží celý dotčený soubor a mohou přepsat vaše formulace. Před sloučením každou aktualizaci zkontrolujte. Zachování schválených lidských úprav na úrovni bloků Markdownu vyžaduje volitelného poskytovatele [stavu překladu v Python API](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Integrace v Pythonu mohou zvolit samostatné [nasazení Azure pro obnovu Markdownu](./docs/api.md#configure-markdown-recovery-models).

## Proč Co-op Translator?

Překlad nekončí ve chvíli, kdy model vrátí text. Dokumentace v rozsahu celého repozitáře musí po každé změně zdroje zůstat úplná, snadno procházetelná a synchronizovaná.

| Problém | Jak Co-op Translator pomáhá |
| --- | --- |
| Zdrojový obsah se neustále mění | Kontrolní součty zdrojových souborů a metadata vymezená podle jazyka pomáhají identifikovat zastaralé soubory a přeskakovat nezměněné překlady. |
| Dlouhé dokumenty se nevejdou do jediné spolehlivé odpovědi modelu | Markdown se rozdělí na zvládnutelné části; neúspěšné oddíly se zkusí znovu a rozdělí se na menší části. |
| Modely mohou měnit strukturu Markdownu nebo cíle odkazů | Kontroly struktury a ochrana založená na analyzátoru zachovávají adresy URL, kód a strukturu Markdownu. |
| Odkazy musí odpovídat přeloženému stromu repozitáře | Relativní odkazy na soubory Markdown, notebooky, obrázky a soubory README se upraví pro `translations/<lang>/...`. |
| Repozitář obsahuje víc než jen text | Jeden pracovní postup zvládne Markdown, notebooky Jupyter, text v obrázcích i kontrolu na úrovni repozitáře. |

## Prohlédněte si Co-op Translator ve skutečných repozitářích

Co-op Translator se používá v repozitářích výukových materiálů Microsoftu s otevřeným zdrojovým kódem, které obsahují lekce, ukázky kódu, odkazy, notebooky a doplňkové soubory.

| Repozitář | Překlady |
| --- | --- |
| [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | [Procházet překlady](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | [Procházet překlady](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) | [Procházet překlady](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Prozkoumejte další vícejazyčné výukové repozitáře Microsoftu</summary>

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

## Začínáme

Nainstalujte Co-op Translator a zobrazte si náhled práce bez konfigurace přihlašovacích údajů poskytovatele:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

Nakonfigurujte [přihlašovací údaje Azure OpenAI, OpenAI nebo Anthropic](./docs/configuration.md)a poté spusťte překlad a deterministickou kontrolu:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Při prvním spuštění začněte s možností [Zvolte pracovní postup](./docs/workflows.md). Porovnává místní překlad, automatizaci v Pythonu, GitHub Actions, kontejnery a integraci agenta nebo editoru.

U webů s dokumentací a vlastní složkou překladů použijte
`translate -r docs --translations-dir i18n -l "ko" -md` pro zápis do
`docs/i18n/ko/`. Pravidla pro cesty najdete v [referenční příručce CLI](./docs/cli.md#common-examples) .

U větších dávek textu použijte `translate -l "ko ja" -md --concurrency 4` ke zpracování až čtyř překladů souborů do různých/jazyků najednou. Výchozí hodnota je jedna. Další informace najdete v části [souběžné zpracování textu](./docs/cli.md#text-concurrency) o rozsahu a použití.

Chcete nejprve žádost o stažení s překladem? Postupujte podle návodu [Váš první PR s překladem README](./docs/github-actions.md#your-first-readme-translation-pr): zvolte jeden jazyk, zobrazte si náhled a pak vytvořte a zkontrolujte překlad README před sloučením. Není třeba nastavovat žádnou službu pro obrázky.

## Jak to funguje

1. **Naplánujte:** skenování repozitáře, normalizaci kódů jazyků a identifikaci nového či zastaralého zdrojového obsahu.
2. **Přeložte:** soubory Markdown, buňky notebooků a text v obrázcích pomocí nakonfigurovaných poskytovatelů. Agenti hostitele MCP mohou překládat části Markdownu a notebooků.
3. **Zachovejte strukturu:** ochranou kódu a cílů URL a následnou úpravou relativních cest podle stromu přeloženého repozitáře.
4. **Sledujte a kontrolujte:** ukládáním metadat vymezených podle jazyka, aby následující spuštění mohla přeskočit nezměněné soubory a nahlásit chybějící, zastaralé nebo strukturálně neúplné překlady.

Přeložený obsah zůstává v repozitáři, kde jej lze kontrolovat, verzovat a aktualizovat spolu se zdrojem.

Zdrojové soubory a buňky notebooků nyní používají SHA-256. Po upgradu starší metadata MD5 jednorázově označí překlady za zastaralé. Před spuštěním placené dávky překladů zobrazte dotčené soubory pomocí `translate -l "ko" -md --dry-run` .

Metadata vymezená podle jazyka sledují aktuálnost překladů; další informace najdete v části [správa překladů jako verzovaných softwarových artefaktů](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## Zvolte rozhraní

| Rozhraní | Vhodné pro | Návod |
| --- | --- | --- |
| CLI | Práci s místním repozitářem a skripty | [Referenční příručka CLI](./docs/cli.md) |
| Python API | Aplikace a vlastní automatizaci | [Python API](./docs/api.md) |
| Server MCP | Pracovní postupy s agenty a editory, včetně překladu částí Markdownu a notebooků agenty hostitele | [Server MCP](./docs/mcp.md) |
| GitHub Actions | Překlad repozitáře v CI | [GitHub Actions](./docs/github-actions.md) |
| Kontejner | Izolovaná nebo opakovatelná spuštění CLI | [Rychlé spuštění](#container) |

### Kontejner

Rychlé spuštění kontejneru v Bash nebo Zsh:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

Rychlé spuštění kontejneru v PowerShellu:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Zmínky v médiích Microsoftu

- **Série The Future of AI od Microsoftu:** [Odemkněte globální spolupráci s Co-op Translator: Automatizujte překlad Markdownu a obrázků pomocí Azure AI Foundry](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Přečtěte si na webu Microsoftu:** [Zpřístupnění obsahu ve více jazycích s Co-op Translator: případová studie Phi-3 Cookbook](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [Zvládněte práci s více jazyky: seznamte se s Co-op Translator v Azure](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Přečtěte si na webu Microsoftu: Co-op Translator a Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## Případové studie a podrobné technické články

### Případové studie

- [Automatizace překladu Markdownu a obrázků pomocí Co-op Translator: případová studie Phi-3 Cookbook](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [Překlad osnov AI a ML for Beginners za méně než den](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### Podrobné technické články

- [Nový pohled na překlad dokumentace: s překlady jako verzovanými softwarovými prostředky](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [Oprava poškozeného Markdownu při překladu pomocí AI: zabezpečení produkčního procesu](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## Dokumentace

- [Web dokumentace](https://azure.github.io/co-op-translator/)
- [Zvolte pracovní postup](./docs/workflows.md)
- [Konfigurace](./docs/configuration.md)
- [Nastavení Azure AI](./docs/azure-ai-setup.md)
- [Referenční příručka CLI](./docs/cli.md)
- [Python API](./docs/api.md)
- [Server MCP](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [Šablona jazyků souboru README](./docs/readme-languages-template.md)
- [Podporované jazyky](./docs/supported-languages.md)
- [Řešení problémů](./docs/troubleshooting.md)

### Průvodce pro produkty Microsoftu

> [!NOTE]
> Určeno pouze správcům repozitářů Microsoft „For Beginners“.

- [Aktualizace seznamu „ostatních kurzů“](./docs/microsoft-beginners.md)

## Podporované jazyky a klonování

Co-op Translator podporuje více než 50 kódů jazyků a národních prostředí. Rozbalením této části můžete procházet přeložené soubory README a zjistit, jak naklonovat repozitář bez překladových souborů.

<details>
<summary>Zobrazit podporované jazyky a pokyny pro sparse-checkout</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[arabština](../ar/README.md) | [bengálština](../bn/README.md) | [bulharština](../bg/README.md) | [barmština (Myanmar)](../my/README.md) | [čínština (zjednodušená)](../zh-CN/README.md) | [čínština (tradiční, Hongkong)](../zh-HK/README.md) | [čínština (tradiční, Macao)](../zh-MO/README.md) | [čínština (tradiční, Tchaj-wan)](../zh-TW/README.md) | [chorvatština](../hr/README.md) | [čeština](./README.md) | [dánština](../da/README.md) | [nizozemština](../nl/README.md) | [estonština](../et/README.md) | [finština](../fi/README.md) | [francouzština](../fr/README.md) | [němčina](../de/README.md) | [řečtina](../el/README.md) | [hebrejština](../he/README.md) | [hindština](../hi/README.md) | [maďarština](../hu/README.md) | [indonéština](../id/README.md) | [italština](../it/README.md) | [japonština](../ja/README.md) | [kannadština](../kn/README.md) | [khmerština](../km/README.md) | [korejština](../ko/README.md) | [litevština](../lt/README.md) | [malajština](../ms/README.md) | [malajálamština](../ml/README.md) | [maráthština](../mr/README.md) | [nepálština](../ne/README.md) | [nigerijský pidžin](../pcm/README.md) | [norština](../no/README.md) | [perština (fársí)](../fa/README.md) | [polština](../pl/README.md) | [portugalština (Brazílie)](../pt-BR/README.md) | [portugalština (Portugalsko)](../pt-PT/README.md) | [pandžábština (gurmukhí)](../pa/README.md) | [rumunština](../ro/README.md) | [ruština](../ru/README.md) | [srbština (cyrilice)](../sr/README.md) | [slovenština](../sk/README.md) | [slovinština](../sl/README.md) | [španělština](../es/README.md) | [svahilština](../sw/README.md) | [švédština](../sv/README.md) | [tagalština (filipínština)](../tl/README.md) | [tamilština](../ta/README.md) | [telugština](../te/README.md) | [thajština](../th/README.md) | [turečtina](../tr/README.md) | [ukrajinština](../uk/README.md) | [urdština](../ur/README.md) | [vietnamština](../vi/README.md)

> **Chcete raději klonovat lokálně??**
>
> Toto úložiště obsahuje překlady do více než 50 jazyků, což výrazně zvětšuje velikost stahování. Chcete-li klonovat bez překladů, použijte řídké načtení:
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
> Získáte tak vše potřebné k dokončení kurzu a stahování bude mnohem rychlejší.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## Přispívání

Znáte nějaký jazyk a všimli jste si problému v překladu? [Přispějte poprvé bez programování](./CONTRIBUTING.md#your-first-contribution-no-coding-required) sdílením příkladu nebo kontrolou navržené opravy.

Informace najdete v souboru [CONTRIBUTING.md](./CONTRIBUTING.md) o nastavení vývojového prostředí, konvencích kódování a pokynech pro žádosti o začlenění.

[![přispěvatelé projektu co-op-translator](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## Kodex chování

Tento projekt přijal [Kodex chování pro open source projekty Microsoftu](https://opensource.microsoft.com/codeofconduct/).
Další informace najdete v [často kladených otázkách ke Kodexu chování](https://opensource.microsoft.com/codeofconduct/faq/) nebo se s dalšími dotazy či komentáři obraťte na [opencode@microsoft.com](mailto:opencode@microsoft.com) s dalšími dotazy nebo komentáři.

## Odpovědná umělá inteligence

Společnost Microsoft se zavazuje pomáhat zákazníkům zodpovědně používat naše produkty umělé inteligence, sdílet poznatky a budovat partnerství založená na důvěře prostřednictvím nástrojů, jako jsou poznámky o transparentnosti a posouzení dopadů. Mnohé z těchto zdrojů najdete na [https://aka.ms/RAI](https://aka.ms/RAI).
Přístup společnosti Microsoft k odpovědné umělé inteligenci vychází z našich principů umělé inteligence: spravedlnosti, spolehlivosti a bezpečnosti, ochrany soukromí a zabezpečení, inkluzivity, transparentnosti a odpovědnosti.

Rozsáhlé modely pro zpracování přirozeného jazyka, obrazu a řeči – jako jsou ty použité v této ukázce – se mohou potenciálně chovat nespravedlivě, nespolehlivě nebo urážlivě, což může vést ke škodám. Informace o rizicích a omezeních najdete v dokumentu [Poznámka o transparentnosti služby Azure OpenAI](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) a seznamte se s riziky a omezeními.

Doporučeným způsobem, jak tato rizika zmírnit, je zahrnout do architektury bezpečnostní systém, který dokáže odhalovat škodlivé chování a předcházet mu. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) poskytuje nezávislou vrstvu ochrany, která dokáže v aplikacích a službách odhalovat škodlivý obsah vytvořený uživateli i umělou inteligencí. Azure AI Content Safety zahrnuje rozhraní API pro text a obrázky, která umožňují odhalovat škodlivý obsah. K dispozici máme také interaktivní studio Content Safety Studio, v němž si můžete prohlížet, zkoumat a vyzkoušet ukázkový kód pro odhalování škodlivého obsahu v různých modalitách. Následující [dokumentace pro rychlý start](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) vás provede odesíláním požadavků do služby.

Dalším aspektem, který je třeba vzít v úvahu, je celkový výkon aplikace. U multimodálních aplikací využívajících více modelů chápeme výkon tak, že systém funguje podle očekávání vás i vašich uživatelů, včetně toho, že negeneruje škodlivé výstupy. Je důležité vyhodnotit výkon celé aplikace pomocí [metrik kvality generování, rizik a bezpečnosti](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

Aplikaci umělé inteligence můžete ve vývojovém prostředí vyhodnotit pomocí [sady SDK prompt flow](https://microsoft.github.io/promptflow/index.html). Ať už použijete testovací datovou sadu, nebo cíl, výstupy vaší aplikace generativní umělé inteligence se kvantitativně měří pomocí vestavěných nebo vlastních hodnotitelů podle vašeho výběru. Začít s vyhodnocováním systému pomocí sady SDK prompt flow můžete podle [průvodce rychlým startem](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). Po spuštění vyhodnocování můžete [zobrazit výsledky v Azure AI Studio](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## Ochranné známky

Tento projekt může obsahovat ochranné známky nebo loga projektů, produktů či služeb. Oprávněné použití ochranných známek a log společnosti Microsoft
podléhá pokynům a musí být v souladu s
[pokyny společnosti Microsoft pro ochranné známky a značku](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
Použití ochranných známek nebo log společnosti Microsoft v upravených verzích tohoto projektu nesmí vyvolávat nejasnosti ani naznačovat, že společnost Microsoft projekt sponzoruje.
Veškeré použití ochranných známek nebo log třetích stran podléhá zásadám příslušných třetích stran.

## Získání pomoci

V případě problémů s projektem založte [požadavek na GitHubu](https://github.com/Azure/co-op-translator/issues). S dotazy ohledně vývoje aplikací s umělou inteligencí se obraťte na komunitní kanály Microsoft Foundry:

[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Fórum pro vývojáře Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)
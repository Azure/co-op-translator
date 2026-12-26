# Co-op Translator

Tartsa naprakészen a többnyelvű GitHub-dokumentációt, ahogy a forrás változik.

A Co-op Translator észleli a forrástartalom változásait, frissíti az elavult fordításokat, és megőrzi a Markdown-fájlok, Jupyter-jegyzetfüzetek és képek hivatkozásait és szerkezetét.

**AI-ügynök használata?** Telepítse a [Co-op Translator-készséget](./docs/agents.md) a tároló dokumentációjának lefordításához, a módosult fájlok szinkronizálásához és az eredmények áttekintéséhez. Akkor használja, ha több nyelv, hivatkozott dokumentum vagy rendszeres frissítés esetén megismételhető munkafolyamatra van szükség.

Markdown- és jegyzetfüzet-fordítás a következőkkel: **Azure OpenAI, OpenAI vagy Anthropic**. A képfájlok fordításához alapértelmezés szerint a következő szolgáltatás használatos: **GPT-6.1 Terra az Azure OpenAI-on**. Egyetlen kérésben beolvassa és lefordítja a szöveget, majd a meglévő renderelő elhelyezi azt az eredeti képen. [Állítsa be a Terrát, vagy válassza a Document Intelligence Read szolgáltatást](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Ha be vannak állítva a Document Intelligence hitelesítő adatai, az érvénytelen Azure OpenAI-képfájl-válasz esetén a rendszer külön OCR- és szövegfordítási lépésekkel újrapróbálkozik az adott kép és nyelv esetében.

> [!WARNING]
> **Frissítés 0.24.x verzióról** — Ha nincs kiválasztva képszolgáltató, a képfeldolgozás mostantól a teljes képet elküldi az Azure OpenAI-nak. Frissítés előtt állítsa be a Terra-telepítést, vagy állítsa be a következőt: `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` külön OCR-hez. A korábbi szolgáltató ideiglenes megtartásához állítsa be kifejezetten a következőt: `azure_computer_vision` A Microsoft [2028. szeptember 25-én kivezeti az Image Analysis 4.0-t](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). A kizárólag szöveget feldolgozó futtatásokat ez nem érinti.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Python-csomag](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![Konténer: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![Licenc: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![Havi letöltések](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[Első lépések](#get-started)** · **[Valós tárolók megtekintése](#see-co-op-translator-in-real-repositories)** · **[Dokumentáció olvasása](https://azure.github.io/co-op-translator/)**

## Tekintse meg az eredményt, majd próbálja ki

Tekintse meg használat közben a Co-op Translator szolgáltatást itt: **AI-ügynökök kezdőknek**: ugyanaz a README-szakasz angolul és koreaiul.

| Angol | Koreai |
| --- | --- |
| [![Angol README: Első lépések](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![Koreai README: Első lépések](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[Angol forrás](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [Koreai fordítás](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[Próbálja ki a rövid fordítási példát](./docs/first-translation.md)**: hitelesítő adatok nélkül tekintsen meg előnézetben két Markdown-fájlt, fordítsa le őket, szerkessze a forrást, majd vizsgálja meg a fordítás változásait és az ellenőrzés eredményeit.

A CLI frissíti a módosult fájlokat, és kihagyja a változatlan fordításokat.

**Fordítások kézi szerkesztése?** A forrás módosulásakor az alapértelmezett CLI- és Actions-munkafolyamatok újrafordítják az érintett teljes fájlt, és felülírhatják az Ön megfogalmazását. Egyesítés előtt tekintsen át minden frissítést. Az elfogadott emberi módosítások Markdown-blokkszintű megőrzéséhez használhat egy opcionális [Python API-fordításiállapot-szolgáltatót](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

A Python-integrációk választhatnak külön [Azure-telepítést a Markdown helyreállításához](./docs/api.md#configure-markdown-recovery-models).

## Miért a Co-op Translator?

A fordítás nem ér véget azzal, hogy a modell visszaadja a szöveget. A tároló egészére kiterjedő dokumentációnak minden forrásmódosítás után teljesnek, könnyen navigálhatónak és szinkronizáltnak kell maradnia.

| Probléma | Így segít a Co-op Translator |
| --- | --- |
| A forrástartalom folyamatosan változik | A forráskivonatok és a nyelvhez kötött metaadatok azonosítják az elavult fájlokat, és kihagyják a változatlan fordításokat. |
| A hosszú dokumentumok nem férnek bele egyetlen megbízható modellválaszba | A Markdown kezelhető méretű részekre bomlik, a sikertelen részeket pedig újrapróbálja és újradarabolja a rendszer. |
| A modellek módosíthatják a Markdown szerkezetét vagy a hivatkozások célját | A szerkezet ellenőrzése és a parseralapú védelem megőrzi a Markdown URL-jeit, kódját és szerkezetét. |
| A hivatkozásoknak a lefordított tárolóstruktúrát kell követniük | A Markdown-, jegyzetfüzet-, kép- és README-fájlok relatív hivatkozásai átíródnak a következőhöz: `translations/<lang>/...`. |
| Egy tároló nem csak prózai szövegekből áll | Egy munkafolyamat kezeli a Markdown-fájlokat, a Jupyter-jegyzetfüzeteket, a képeken lévő szöveget és a tárolószintű ellenőrzést. |

## Tekintse meg a Co-op Translator használatát valós tárolókban

A Co-op Translator szolgáltatást olyan Microsoft nyílt forráskódú oktatási tárolókban használták, amelyek tananyagokat, kódmintákat, hivatkozásokat, jegyzetfüzeteket és támogató fájlokat tartalmaznak.

| Tároló | Fordítások |
| --- | --- |
| [AI-ügynökök kezdőknek](https://github.com/microsoft/ai-agents-for-beginners) | [Fordítások böngészése](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generatív MI kezdőknek](https://github.com/microsoft/generative-ai-for-beginners) | [Fordítások böngészése](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP kezdőknek](https://github.com/microsoft/mcp-for-beginners) | [Fordítások böngészése](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>További többnyelvű Microsoft-oktatási tárolók felfedezése</summary>

- [LangChain4j kezdőknek](https://github.com/microsoft/LangChain4j-for-Beginners)
- [AZD kezdőknek](https://github.com/microsoft/AZD-for-beginners)
- [Edge AI kezdőknek](https://github.com/microsoft/edgeai-for-beginners)
- [AI-ügynökök építése az alapoktól az éles üzemig](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [MCP Server és PostgreSQL-minta – kiskereskedelmi értékesítés elemzése](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [Generatív MI kezdőknek .NET-tel](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [Generatív MI kezdőknek Javával](https://github.com/microsoft/generative-ai-for-beginners-java)
- [Gépi tanulás kezdőknek](https://aka.ms/ml-beginners)
- [Adattudomány kezdőknek](https://aka.ms/datascience-beginners)
- [MI kezdőknek](https://aka.ms/ai-beginners)
- [Kiberbiztonság kezdőknek](https://github.com/microsoft/Security-101)
- [Webfejlesztés kezdőknek](https://aka.ms/webdev-beginners)
- [IoT kezdőknek](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## Első lépések

Telepítse a Co-op Translator szolgáltatást, és tekintse meg előnézetben a munkát a szolgáltatói hitelesítő adatok beállítása nélkül:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

Állítsa be a [Azure OpenAI-, OpenAI- vagy Anthropic-hitelesítő adatokat](./docs/configuration.md), majd futtassa a fordítást és a determinisztikus ellenőrzést:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Első futtatáskor kezdje ezzel: [Válassza ki a munkafolyamatot](./docs/workflows.md). Ez összehasonlítja a helyi fordítást, a Python-automatizálást, a GitHub Actions-t, a konténereket, valamint az ügynök- és szerkesztőintegrációt.

Egyéni fordítási mappát használó dokumentációs webhelyek esetén használja ezt:
`translate -r docs --translations-dir i18n -l "ko" -md` az íráshoz ide:
`docs/i18n/ko/`. Az útvonalszabályokról lásd a [CLI-referenciát](./docs/cli.md#common-examples) .

Nagyobb szövegkötegekhez használja ezt: `translate -l "ko ja" -md --concurrency 4` fájl/nyelvi fordítás egyidejű feldolgozásához, legfeljebb négyesével. Az alapértelmezett érték egy. Lásd: [szövegfeldolgozási párhuzamosság](./docs/cli.md#text-concurrency) a hatókörrel és a használattal kapcsolatban.

Először egy fordítási lekéréses kérést szeretne? Kövesse ezt: [Az első README-fordítási PR](./docs/github-actions.md#your-first-readme-translation-pr): válasszon egy nyelvet, tekintse meg előnézetben a munkát, majd hozzon létre és ellenőrizzen egy README-fordítást az egyesítés előtt. Nincs szükség képszolgáltatás beállítására.

## A működés menete

1. **Tervezés:** vizsgálja át a tárolót, egységesítse a nyelvi kódokat, és azonosítsa az új vagy elavult forrástartalmat.
2. **Fordítás:** dolgozza fel a Markdown-fájlokat, a jegyzetfüzetcellákat és a képszöveget a beállított szolgáltatókkal. Az MCP-gazdaügynökök Markdown- és jegyzetfüzetrészeket is le tudnak fordítani.
3. **Szerkezet megőrzése:** védje a kódot és az URL-célokat, majd írja át a relatív útvonalakat a lefordított tárolóstruktúrához.
4. **Követés és ellenőrzés:** mentsen nyelvhez kötött metaadatokat, hogy a későbbi futtatások kihagyhassák a változatlan fájlokat, és jelezhessék a hiányzó, elavult vagy szerkezetileg hiányos fordításokat.

A lefordított tartalom a tárolóban marad, ahol áttekinthető, verziózható és a forrással együtt frissíthető.

A forrásfájlok és a jegyzetfüzetcellák mostantól SHA-256-ot használnak. Frissítéskor a régebbi MD5-metaadatok egyszer elavultként jelölik meg a fordításokat. A futtatás előtt tekintse meg az érintett fájlok előnézetét ezzel: `translate -l "ko" -md --dry-run` mielőtt elindítaná a fizetős fordítási köteget.

A nyelvhez kötött metaadatok követik a fordítások frissességét; olvasson többet a következőről: [a fordítások verziózott szoftvereszközként való kezelése](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## Válassza ki a felületet

| Felület | Ajánlott erre | Útmutató |
| --- | --- | --- |
| CLI | Helyi tárolókkal végzett munka és szkriptek | [CLI-referencia](./docs/cli.md) |
| Python API | Alkalmazások és egyéni automatizálás | [Python API](./docs/api.md) |
| MCP-kiszolgáló | Ügynök- és szerkesztői munkafolyamatok, beleértve a Markdown- és jegyzetfüzetrészek gazdaügynök általi fordítását | [MCP-kiszolgáló](./docs/mcp.md) |
| GitHub Actions | Tárolófordítás CI-folyamatban | [GitHub Actions](./docs/github-actions.md) |
| Konténer | Elkülönített vagy megismételhető CLI-futtatások | [Gyors futtatás](#container) |

### Konténer

Gyors konténeres futtatás Bash vagy Zsh használatával:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

Gyors konténeres futtatás PowerShell használatával:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## A Microsoft bemutatásában

- **A Microsoft MI jövője című sorozata:** [Globális együttműködés megvalósítása a Co-op Translatorral: Markdown- és képfordítások automatizálása az Azure AI Foundry használatával](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Megtekintés a Microsoftnál:** [A többnyelvű hozzáférhetőség megvalósítása a Co-op Translatorral: esettanulmány a Phi-3 Cookbookról](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [Többnyelvű fordítási készségek fejlesztése: ismerkedjen meg a Co-op Translatorral és az Azure-ral](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Megtekintés a Microsoftnál: Co-op Translator és Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## Esettanulmányok és részletes műszaki elemzések

### Esettanulmányok

- [Markdown- és képfordítások automatizálása a Co-op Translator használatával: Phi-3 Cookbook esettanulmány](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [MI- és gépi tanulási tantervek fordítása kezdőknek kevesebb mint egy nap alatt](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### Részletes műszaki elemzések

- [A dokumentáció fordításának újragondolása: a fordítások verziózott szoftvereszközként való kezelése](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [A hibás Markdown javítása MI-fordításban: éles üzemi folyamat megerősítése](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## Dokumentáció

- [Dokumentációs webhely](https://azure.github.io/co-op-translator/)
- [Munkafolyamat kiválasztása](./docs/workflows.md)
- [Konfiguráció](./docs/configuration.md)
- [Azure AI beállítása](./docs/azure-ai-setup.md)
- [CLI-referencia](./docs/cli.md)
- [Python API](./docs/api.md)
- [MCP-kiszolgáló](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [README-nyelvek sablonja](./docs/readme-languages-template.md)
- [Támogatott nyelvek](./docs/supported-languages.md)
- [Hibaelhárítás](./docs/troubleshooting.md)

### Microsoft-specifikus útmutató

> [!NOTE]
> Kizárólag a Microsoft „For Beginners” tárolóinak karbantartói számára.

- [Az „egyéb tanfolyamok” lista frissítése](./docs/microsoft-beginners.md)

## Támogatott nyelvek és klónozás

A Co-op Translator több mint 50 nyelvi és területi beállításkódot támogat. Nyissa le ezt a szakaszt a lefordított README-fájlok böngészéséhez, és annak megtekintéséhez, hogyan klónozhatja a tárolót a fordítási eszközök nélkül.

<details>
<summary>A támogatott nyelvek és a ritka checkout útmutatójának megtekintése</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[arab](../ar/README.md) | [bengáli](../bn/README.md) | [bolgár](../bg/README.md) | [burmai (mianmari)](../my/README.md) | [kínai (egyszerűsített)](../zh-CN/README.md) | [kínai (hagyományos, Hongkong)](../zh-HK/README.md) | [kínai (hagyományos, Makaó)](../zh-MO/README.md) | [kínai (hagyományos, Tajvan)](../zh-TW/README.md) | [horvát](../hr/README.md) | [cseh](../cs/README.md) | [dán](../da/README.md) | [holland](../nl/README.md) | [észt](../et/README.md) | [finn](../fi/README.md) | [francia](../fr/README.md) | [német](../de/README.md) | [görög](../el/README.md) | [héber](../he/README.md) | [hindi](../hi/README.md) | [magyar](./README.md) | [indonéz](../id/README.md) | [olasz](../it/README.md) | [japán](../ja/README.md) | [kannada](../kn/README.md) | [khmer](../km/README.md) | [koreai](../ko/README.md) | [litván](../lt/README.md) | [maláj](../ms/README.md) | [malajálam](../ml/README.md) | [maráthi](../mr/README.md) | [nepáli](../ne/README.md) | [nigériai pidzsin](../pcm/README.md) | [norvég](../no/README.md) | [perzsa (fárszi)](../fa/README.md) | [lengyel](../pl/README.md) | [portugál (Brazília)](../pt-BR/README.md) | [portugál (Portugália)](../pt-PT/README.md) | [pandzsábi (gurmukhi)](../pa/README.md) | [román](../ro/README.md) | [orosz](../ru/README.md) | [szerb (cirill)](../sr/README.md) | [szlovák](../sk/README.md) | [szlovén](../sl/README.md) | [spanyol](../es/README.md) | [szuahéli](../sw/README.md) | [svéd](../sv/README.md) | [tagalog (filippínó)](../tl/README.md) | [tamil](../ta/README.md) | [telugu](../te/README.md) | [thai](../th/README.md) | [török](../tr/README.md) | [ukrán](../uk/README.md) | [urdu](../ur/README.md) | [vietnámi](../vi/README.md)

> **Inkább helyben klónoznád??**
>
> Ez a tárház több mint 50 nyelvi fordítást tartalmaz, ami jelentősen megnöveli a letöltés méretét. A fordítások nélküli klónozáshoz használd a ritkított checkoutot:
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
> Így mindent megkapsz, amire szükséged van a kurzus elvégzéséhez, jóval gyorsabb letöltéssel.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## Közreműködés

Ismersz egy nyelvet, és fordítási problémát vettél észre? [Járulj hozzá elsőként kódolás nélkül](./CONTRIBUTING.md#your-first-contribution-no-coding-required) egy példa megosztásával vagy egy javasolt javítás ellenőrzésével.

A fejlesztési környezet beállításáról, a kódolási konvenciókról és a pull requestekre vonatkozó útmutatásról lásd a [CONTRIBUTING.md](./CONTRIBUTING.md) fájlt.

[![a co-op-translator közreműködői](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## Magatartási kódex

A projekt elfogadta a [Microsoft nyílt forráskódú projektekre vonatkozó magatartási kódexét](https://opensource.microsoft.com/codeofconduct/).
További információért tekintsd meg a [Magatartási kódex GYIK-et](https://opensource.microsoft.com/codeofconduct/faq/) vagy írj a [opencode@microsoft.com](mailto:opencode@microsoft.com) címre további kérdésekkel vagy észrevételekkel.

## Felelős mesterséges intelligencia

A Microsoft elkötelezett amellett, hogy segítse ügyfeleit a mesterséges intelligencián alapuló termékeinek felelős használatában, megossza tapasztalatait, valamint olyan eszközökkel, mint az átláthatósági tájékoztatók és a hatásvizsgálatok, bizalmon alapuló partnerségeket alakítson ki. Ezen források közül sok megtalálható a [https://aka.ms/RAI](https://aka.ms/RAI).
Microsoft felelős mesterséges intelligenciával kapcsolatos megközelítése a méltányosság, a megbízhatóság és biztonság, az adatvédelem és biztonság, a befogadás, az átláthatóság és az elszámoltathatóság elvein alapul.

A nagyméretű nyelvi, kép- és beszédmodellek – például az ebben a mintában használtak – esetenként méltánytalanul, megbízhatatlanul vagy sértő módon viselkedhetnek, ami károkat okozhat. Kérjük, olvasd el az [Azure OpenAI szolgáltatás átláthatósági tájékoztatóját](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) a kockázatok és korlátozások megismeréséhez.

E kockázatok mérséklésének ajánlott módja, ha az architektúrába olyan biztonsági rendszert építesz be, amely képes felismerni és megelőzni a káros viselkedést. [Az Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) független védelmi réteget biztosít, amely képes felismerni a felhasználók és a mesterséges intelligencia által létrehozott káros tartalmakat az alkalmazásokban és szolgáltatásokban. Az Azure AI Content Safety olyan szöveg- és kép-API-kat tartalmaz, amelyekkel felismerheted a káros anyagokat. Emellett rendelkezésre áll egy interaktív Content Safety Studio is, amelyben megtekintheted, felfedezheted és kipróbálhatod a különböző modalitásokban előforduló káros tartalmak felismerésére szolgáló mintakódokat. Az alábbi [rövid útmutató](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) végigvezet a szolgáltatásnak küldött kérések elkészítésén.

Egy másik figyelembe veendő szempont az alkalmazás általános teljesítménye. Többmodalitású és többmodelles alkalmazások esetén a teljesítmény alatt azt értjük, hogy a rendszer az elvárásaidnak és a felhasználók elvárásainak megfelelően működik, beleértve azt is, hogy nem állít elő káros kimeneteket. Fontos, hogy az alkalmazás egészének teljesítményét a [generálási minőségi, kockázati és biztonsági mérőszámok](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

segítségével értékeld. A mesterséges intelligencián alapuló alkalmazásodat a fejlesztői környezetedben a [prompt flow SDK](https://microsoft.github.io/promptflow/index.html)használatával értékelheted. Egy tesztadatkészlet vagy egy cél megadásával a generatív MI-alkalmazás által létrehozott tartalmak számszerűen mérhetők a beépített értékelőkkel vagy az általad választott egyéni értékelőkkel. A rendszer prompt flow SDK-val történő értékelésének megkezdéséhez kövesd a [rövid útmutatót](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk)Miután lefuttattál egy értékelést, [megjelenítheted az eredményeket az Azure AI Studio-ban](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## Védjegyek

Ez a projekt projektekkel, termékekkel vagy szolgáltatásokkal kapcsolatos védjegyeket vagy logókat tartalmazhat. A Microsoft
védjegyeinek vagy logóinak engedélyezett használatára a
[Microsoft védjegy- és márkaútmutatója](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
vonatkozik, amelyet be kell tartani. A projekt módosított változataiban használt Microsoft-védjegyek vagy -logók nem kelthetnek félreértést, és nem sugallhatják a Microsoft támogatását.
A harmadik felek védjegyeinek vagy logóinak használatára az adott harmadik felek irányelvei vonatkoznak.

## Segítség kérése

Ha problémád van a projekttel, nyiss egy [GitHub-issue-t](https://github.com/Azure/co-op-translator/issues). A mesterséges intelligencián alapuló alkalmazások fejlesztésével kapcsolatos kérdésekkel keresd fel a Microsoft Foundry közösségi csatornáit:

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Microsoft Foundry fejlesztői fórum](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)
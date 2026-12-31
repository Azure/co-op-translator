# Co-op Translator

Nuolat atnaujinkite daugiakalbę „GitHub“ dokumentaciją keičiantis jos šaltiniui.

Co-op Translator aptinka pasikeitusį šaltinio turinį, atnaujina pasenusius vertimus ir išsaugo „Markdown“, „Jupyter“ bloknotų bei vaizdų saitus ir struktūrą.

**Naudojant DI agentą?** Įdiekite [Co-op Translator įgūdį](./docs/agents.md) kad verstumėte saugyklos dokumentaciją, sinchronizuotumėte pakeistus failus ir peržiūrėtumėte rezultatus. Naudokite jį, kai reikia pakartojamos darbo eigos keliomis kalbomis, susietiems dokumentams ar pasikartojantiems atnaujinimams.

Verskite „Markdown“ failus ir bloknotus naudodami **Azure OpenAI, OpenAI arba Anthropic**. Pagal numatytuosius nustatymus vaizdai verčiami naudojant **GPT-6.1 Terra sistemoje Azure OpenAI**. Tekstas nuskaitomas ir išverčiamas per vieną užklausą, o esamas atvaizdavimo įrankis įrašo jį į pradinį vaizdą. [Sukonfigūruokite Terra arba pasirinkite Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Sukonfigūravus Document Intelligence kredencialus, netinkamas Azure OpenAI atsakymas apie vaizdą pakartotinai apdorojamas tam vaizdui ir kalbai, atskirai atliekant OCR ir teksto vertimą.

> [!WARNING]
> **Atnaujinimas iš 0.24.x versijos** — Jei vaizdų teikėjas nepasirinktas, vaizdų vertimo užduotys dabar siunčia visą vaizdą į Azure OpenAI. Prieš atnaujindami sukonfigūruokite Terra diegimą arba nustatykite `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` atskirai atliekamam OCR. Jei norite laikinai naudoti ankstesnį teikėją, aiškiai nustatykite `azure_computer_vision` „Microsoft“ [nutrauks Image Analysis 4.0 teikimą 2028 m. rugsėjo 25 d.](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). Tik tekstui skirtos užduotys nepaveikiamos.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![„Python“ paketas](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![Konteineris: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![Licencija: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![Atsisiuntimai per mėnesį](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[Pradėkite](#get-started)** · **[Peržiūrėkite realias saugyklas](#see-co-op-translator-in-real-repositories)** · **[Skaitykite dokumentaciją](https://azure.github.io/co-op-translator/)**

## Pamatykite rezultatą ir išbandykite

Pamatykite, kaip naudojamas Co-op Translator, saugykloje **DI agentai pradedantiesiems**: tas pats README skyrius anglų ir korėjiečių kalbomis.

| Anglų kalba | Korėjiečių kalba |
| --- | --- |
| [![README anglų kalba: darbo pradžia](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![README korėjiečių kalba: darbo pradžia](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[Šaltinis anglų kalba](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [Vertimas į korėjiečių kalbą](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[Išbandykite nedidelį vertimo pavyzdį](./docs/first-translation.md)**: peržiūrėkite du „Markdown“ failus be kredencialų, išverskite juos, redaguokite šaltinį ir patikrinkite vertimo pakeitimų skirtumą bei peržiūros rezultatus.

CLI atnaujina pakeistus failus ir praleidžia nepakeistus vertimus.

**Vertimų redagavimas rankomis?** Pasikeitus šaltiniui, numatytosios CLI ir „Actions“ darbo eigos iš naujo išverčia visą paveiktą failą ir gali perrašyti jūsų tekstą. Prieš sujungdami peržiūrėkite kiekvieną atnaujinimą. Norint išsaugoti priimtus žmonių atliktus pakeitimus „Markdown“ blokų lygmeniu, reikia papildomo [„Python“ API vertimo būsenos teikėjo](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

„Python“ integracijose galima pasirinkti atskirą [Azure diegimą „Markdown“ atkūrimui](./docs/api.md#configure-markdown-recovery-models).

## Kodėl verta rinktis Co-op Translator?

Vertimas nebaigtas, kai modelis pateikia tekstą. Didelės apimties saugyklų dokumentacija turi išlikti išsami, lengvai naršoma ir sinchronizuota po kiekvieno šaltinio pakeitimo.

| Problema | Kaip padeda Co-op Translator |
| --- | --- |
| Šaltinio turinys nuolat keičiasi | Šaltinių maišos ir konkrečios kalbos metaduomenys padeda nustatyti pasenusius failus ir praleisti nepakeistų failų vertimą. |
| Ilgi dokumentai netelpa į vieną patikimą modelio atsakymą | „Markdown“ suskaidomas į lengvai apdorojamas dalis; nepavykusioms dalims taikomi pakartotiniai bandymai ir suskaidymas iš naujo. |
| Modeliai gali pakeisti „Markdown“ struktūrą ar nuorodų paskirties vietas | Struktūros tikrinimas ir analizatoriumi pagrįsta apsauga išsaugo „Markdown“ URL adresus, kodą ir struktūrą. |
| Nuorodos turi atitikti išverstą saugyklos medį | Santykinės nuorodos į „Markdown“ failus, bloknotus, vaizdus ir README failus perrašomos `translations/<lang>/...`. |
| Saugykloje yra ne tik proza | Viena darbo eiga gali apdoroti „Markdown“ failus, „Jupyter“ bloknotus, vaizdų tekstą ir visos saugyklos peržiūrą. |

## Pamatykite Co-op Translator veikime tikrose saugyklose

Co-op Translator naudotas „Microsoft“ atvirojo kodo mokymo saugyklose, kuriose derinamos pamokos, kodo pavyzdžiai, nuorodos, bloknotai ir papildomi ištekliai.

| Saugykla | Vertimai |
| --- | --- |
| [DI agentai pradedantiesiems](https://github.com/microsoft/ai-agents-for-beginners) | [Peržiūrėti vertimus](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generatyvinis DI pradedantiesiems](https://github.com/microsoft/generative-ai-for-beginners) | [Peržiūrėti vertimus](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP pradedantiesiems](https://github.com/microsoft/mcp-for-beginners) | [Peržiūrėti vertimus](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Peržiūrėkite daugiau daugiakalbių „Microsoft“ mokymo saugyklų</summary>

- [LangChain4j pradedantiesiems](https://github.com/microsoft/LangChain4j-for-Beginners)
- [AZD pradedantiesiems](https://github.com/microsoft/AZD-for-beginners)
- [„Edge AI“ pradedantiesiems](https://github.com/microsoft/edgeai-for-beginners)
- [DI agentų kūrimas: nuo nulio iki gamybinės aplinkos](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [MCP serverio ir PostgreSQL pavyzdys – mažmeninės prekybos pardavimų analizė](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [Generatyvinis DI pradedantiesiems naudojant .NET](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [Generatyvinis DI pradedantiesiems naudojant Java](https://github.com/microsoft/generative-ai-for-beginners-java)
- [Mašininis mokymasis pradedantiesiems](https://aka.ms/ml-beginners)
- [Duomenų mokslas pradedantiesiems](https://aka.ms/datascience-beginners)
- [DI pradedantiesiems](https://aka.ms/ai-beginners)
- [Kibernetinis saugumas pradedantiesiems](https://github.com/microsoft/Security-101)
- [Saityno kūrimas pradedantiesiems](https://aka.ms/webdev-beginners)
- [Daiktų internetas pradedantiesiems](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## Pradėkite

Įdiekite Co-op Translator ir peržiūrėkite darbą nesukonfigūravę teikėjo kredencialų:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

Sukonfigūruokite [Azure OpenAI, OpenAI arba Anthropic kredencialus](./docs/configuration.md), tada paleiskite vertimą ir deterministinę peržiūrą:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Pirmą kartą paleisdami pradėkite nuo [Pasirinkite darbo eigą](./docs/workflows.md). Čia lyginamas vertimas vietoje, automatizavimas naudojant „Python“, „GitHub Actions“, konteineriai ir integracija su agentais ar redaktoriais.

Dokumentacijos svetainėms su tinkintu vertimų aplanku naudokite
`translate -r docs --translations-dir i18n -l "ko" -md` kad įrašytumėte į
`docs/i18n/ko/`. Žr. [CLI žinyną](./docs/cli.md#common-examples) apie kelių taisykles.

Didesniems teksto paketams naudokite `translate -l "ko ja" -md --concurrency 4` kad vienu metu apdorotumėte iki keturių failų/vertimų į skirtingas kalbas. Numatytoji reikšmė – vienas. Žr. [teksto lygiagretumą](./docs/cli.md#text-concurrency) dėl apimties ir naudojimo.

Pirmiausia norite vertimo „pull request“? Vadovaukitės instrukcija [Pirmasis README vertimo PR](./docs/github-actions.md#your-first-readme-translation-pr): pasirinkite kalbą, peržiūrėkite darbą, tada sukurkite ir peržiūrėkite README vertimą prieš sujungdami. Nereikia nustatyti vaizdų paslaugos.

## Kaip tai veikia

1. **Suplanuokite:** saugyklos nuskaitymą, kalbų kodų normalizavimą ir naujo arba pasenusio šaltinio turinio nustatymą.
2. **Verskite:** apdorokite „Markdown“, bloknotų langelius ir vaizdų tekstą naudodami sukonfigūruotus teikėjus. MCP pagrindinės sistemos agentai gali versti „Markdown“ ir bloknotų dalis.
3. **Išsaugokite struktūrą:** apsaugokite kodą ir URL paskirties vietas, tada perrašykite santykinius kelius pagal išverstą saugyklos medį.
4. **Sekite ir peržiūrėkite:** išsaugokite konkrečios kalbos metaduomenis, kad vėlesni paleidimai galėtų praleisti nepakeistus failus ir nurodyti trūkstamus, pasenusius arba struktūriškai neišsamius vertimus.

Išverstas turinys lieka saugykloje, kur jį galima peržiūrėti, versijuoti ir atnaujinti kartu su šaltiniu.

Šaltinio failams ir bloknotų langeliams dabar naudojama SHA-256. Atnaujinus versiją, dėl senesnių MD5 metaduomenų vertimai vieną kartą pažymimi kaip pasenę. Prieš vykdydami mokamą vertimo paketą peržiūrėkite paveiktus failus naudodami `translate -l "ko" -md --dry-run` prieš vykdydami mokamą vertimo paketą.

Konkrečios kalbos metaduomenys fiksuoja vertimo aktualumą; skaitykite daugiau apie [vertimų valdymą kaip versijuojamų programinės įrangos artefaktų](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## Pasirinkite sąsają

| Sąsaja | Geriausiai tinka | Vadovas |
| --- | --- | --- |
| CLI | Darbui su vietine saugykla ir scenarijams | [CLI žinynas](./docs/cli.md) |
| „Python“ API | Programoms ir pasirinktiniam automatizavimui | [„Python“ API](./docs/api.md) |
| MCP serveris | Darbo eigoms su agentais ir redaktoriais, įskaitant pagrindinės sistemos agentų atliekamą „Markdown“ ir bloknotų dalių vertimą | [MCP serveris](./docs/mcp.md) |
| „GitHub Actions“ | Saugyklos vertimui CI aplinkoje | [„GitHub Actions“](./docs/github-actions.md) |
| Konteineris | Izoliuotiems arba pakartojamiems CLI paleidimams | [Greitas paleidimas](#container) |

### Konteineris

Greitas konteinerio paleidimas naudojant „Bash“ arba „Zsh“:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

Greitas konteinerio paleidimas naudojant „PowerShell“:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## „Microsoft“ pristatomas

- **„Microsoft“ serija „The Future of AI“:** [Atverkite pasaulinį bendradarbiavimą su Co-op Translator: automatizuokite „Markdown“ ir vaizdų vertimus naudodami Azure AI Foundry](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Skaitykite „Microsoft“ svetainėje:** [Daugiakalbio prieinamumo užtikrinimas naudojant Co-op Translator: Phi-3 Cookbook atvejo analizė](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **„Microsoft Reactor“:** [Atraskite daugiakalbio meistriškumo galimybes: susipažinkite su Co-op Translator ir Azure](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Skaitykite „Microsoft“ svetainėje: Co-op Translator ir Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## Atvejų analizės ir išsamūs inžineriniai straipsniai

### Atvejų analizės

- [„Markdown“ ir vaizdų vertimų automatizavimas naudojant Co-op Translator: Phi-3 Cookbook atvejo analizė](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [DI ir mašininio mokymosi pradedantiesiems mokymo programų vertimas greičiau nei per dieną](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### Išsamūs inžineriniai straipsniai

- [Naujas požiūris į dokumentacijos vertimą: vertimai kaip versijuojami programinės įrangos ištekliai](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [Sugadinto „Markdown“ taisymas DI vertime: gamybinio konvejerio patikimumo stiprinimas](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## Dokumentacija

- [Dokumentacijos svetainė](https://azure.github.io/co-op-translator/)
- [Pasirinkite darbo eigą](./docs/workflows.md)
- [Konfigūracija](./docs/configuration.md)
- [Azure AI konfigūravimas](./docs/azure-ai-setup.md)
- [CLI žinynas](./docs/cli.md)
- [„Python“ API](./docs/api.md)
- [MCP serveris](./docs/mcp.md)
- [„GitHub Actions“](./docs/github-actions.md)
- [README kalbų šablonas](./docs/readme-languages-template.md)
- [Palaikomos kalbos](./docs/supported-languages.md)
- [Trikčių šalinimas](./docs/troubleshooting.md)

### „Microsoft“ skirtas vadovas

> [!NOTE]
> Skirtas tik „Microsoft“ „For Beginners“ saugyklų prižiūrėtojams.

- [Sąrašo „other courses“ atnaujinimas](./docs/microsoft-beginners.md)

## Palaikomos kalbos ir klonavimas

Co-op Translator palaiko daugiau nei 50 kalbų ir lokalės kodų. Išskleiskite šį skyrių, kad peržiūrėtumėte išverstus README failus ir sužinotumėte, kaip klonuoti saugyklą be vertimo išteklių.

<details>
<summary>Peržiūrėti palaikomas kalbas ir dalinio išsiregistravimo instrukcijas</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabų](../ar/README.md) | [Bengalų](../bn/README.md) | [Bulgarų](../bg/README.md) | [Birmiečių (Mianmaro)](../my/README.md) | [Kinų (supaprastintoji)](../zh-CN/README.md) | [Kinų (tradicinė, Honkongas)](../zh-HK/README.md) | [Kinų (tradicinė, Makao)](../zh-MO/README.md) | [Kinų (tradicinė, Taivanas)](../zh-TW/README.md) | [Kroatų](../hr/README.md) | [Čekų](../cs/README.md) | [Danų](../da/README.md) | [Olandų](../nl/README.md) | [Estų](../et/README.md) | [Suomių](../fi/README.md) | [Prancūzų](../fr/README.md) | [Vokiečių](../de/README.md) | [Graikų](../el/README.md) | [Hebrajų](../he/README.md) | [Hindi](../hi/README.md) | [Vengrų](../hu/README.md) | [Indoneziečių](../id/README.md) | [Italų](../it/README.md) | [Japonų](../ja/README.md) | [Kanadų](../kn/README.md) | [Khmerų](../km/README.md) | [Korėjiečių](../ko/README.md) | [Lietuvių](./README.md) | [Malajų](../ms/README.md) | [Malajalių](../ml/README.md) | [Maratų](../mr/README.md) | [Nepaliečių](../ne/README.md) | [Nigerijos pidžinų](../pcm/README.md) | [Norvegų](../no/README.md) | [Persų (Farsi)](../fa/README.md) | [Lenkų](../pl/README.md) | [Portugalų (Brazilija)](../pt-BR/README.md) | [Portugalų (Portugalija)](../pt-PT/README.md) | [Pendžabų (Gurmukhi raštas)](../pa/README.md) | [Rumunų](../ro/README.md) | [Rusų](../ru/README.md) | [Serbų (Kirilica)](../sr/README.md) | [Slovakų](../sk/README.md) | [Slovėnų](../sl/README.md) | [Ispanų](../es/README.md) | [Suahilių](../sw/README.md) | [Švedų](../sv/README.md) | [Tagalų (Filipinų)](../tl/README.md) | [Tamilų](../ta/README.md) | [Telugų](../te/README.md) | [Tajų](../th/README.md) | [Turkų](../tr/README.md) | [Ukrainiečių](../uk/README.md) | [Urdų](../ur/README.md) | [Vietnamiečių](../vi/README.md)

> **Geriau klonuokite vietoje?**
>
> Šioje saugykloje yra daugiau nei 50 vertimų į įvairias kalbas, todėl atsisiunčiamų duomenų apimtis gerokai padidėja. Jei norite klonuoti saugyklą be vertimų, naudokite dalinį išsiregistravimą:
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
> Taip gausite viską, ko reikia kursui užbaigti, ir atsisiuntimas bus daug greitesnis.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## Prisidėjimas

Mokate kokią nors kalbą ir pastebėjote vertimo klaidą? [Pirmą kartą prisidėkite nekoduodami](./CONTRIBUTING.md#your-first-contribution-no-coding-required) – pasidalykite pavyzdžiu arba peržiūrėkite pasiūlytą pataisą.

Žr. [CONTRIBUTING.md](./CONTRIBUTING.md) informaciją apie kūrimo aplinkos parengimą, kodavimo konvencijas ir „pull request“ teikimą.

[![„co-op-translator“ bendraautoriai](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## Elgesio kodeksas

Šiame projekte taikomas [„Microsoft“ atvirojo kodo elgesio kodeksas](https://opensource.microsoft.com/codeofconduct/).
Daugiau informacijos rasite [elgesio kodekso DUK](https://opensource.microsoft.com/codeofconduct/faq/) arba kreipkitės adresu [opencode@microsoft.com](mailto:opencode@microsoft.com) jei turite papildomų klausimų ar pastabų.

## Atsakingas DI

„Microsoft“ siekia padėti klientams atsakingai naudoti mūsų DI produktus, dalytis įgyta patirtimi ir kurti pasitikėjimu grįstas partnerystes, pasitelkdama tokius įrankius kaip skaidrumo pastabos ir poveikio vertinimai. Daugelį šių išteklių rasite [https://aka.ms/RAI](https://aka.ms/RAI).
„Microsoft“ atsakingo DI principai grindžiami sąžiningumu, patikimumu ir sauga, privatumu ir saugumu, įtraukumu, skaidrumu bei atskaitomybe.

Didelės apimties natūraliosios kalbos, vaizdų ir kalbos modeliai, tokie kaip naudojami šiame pavyzdyje, gali veikti nesąžiningai, nepatikimai ar įžeidžiamai ir taip padaryti žalos. Susipažinkite su [„Azure OpenAI“ paslaugos skaidrumo pastaba](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) kad žinotumėte apie riziką ir apribojimus.

Rekomenduojamas būdas šiai rizikai mažinti – į savo architektūrą įtraukti saugos sistemą, kuri gali aptikti ir užkirsti kelią žalingam elgesiui. [„Azure AI Content Safety“](https://learn.microsoft.com/azure/ai-services/content-safety/overview) suteikia nepriklausomą apsaugos sluoksnį, kuris gali aptikti programose ir paslaugose naudotojų bei DI sugeneruotą žalingą turinį. „Azure AI Content Safety“ apima teksto ir vaizdų API, leidžiančias aptikti žalingą turinį. Taip pat turime interaktyvią „Content Safety Studio“, kurioje galite peržiūrėti, tyrinėti ir išbandyti pavyzdinį kodą, skirtą žalingam turiniui įvairiose medijose aptikti. Toliau pateikiama [sparčiosios pradžios dokumentacija](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) padės pateikti užklausas paslaugai.

Dar vienas aspektas, į kurį reikia atsižvelgti, yra bendras programos našumas. Kurdami daugiarūšes ir kelis modelius naudojančias programas, našumą suprantame kaip tai, ar sistema veikia taip, kaip tikitės jūs ir jūsų naudotojai, įskaitant tai, ar ji negeneruoja žalingų rezultatų. Svarbu įvertinti bendrą programos našumą, naudojant [generavimo kokybės, rizikos ir saugos metrikas](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

Savo DI programą kūrimo aplinkoje galite įvertinti naudodami [„prompt flow“ SDK](https://microsoft.github.io/promptflow/index.html). Turint bandomąjį duomenų rinkinį arba tikslinę reikšmę, generatyviosios DI programos sugeneruoti rezultatai kiekybiškai įvertinami naudojant įtaisytuosius arba pasirinktus pasirinktinius vertintuvus. Norėdami pradėti vertinti savo sistemą naudodami „prompt flow“ SDK, vadovaukitės [sparčiosios pradžios vadovu](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). Atlikę vertinimą, galite [peržiūrėti rezultatus „Azure AI Studio“](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## Prekių ženklai

Šiame projekte gali būti projektų, produktų ar paslaugų prekių ženklų arba logotipų. Leidžiamas „Microsoft“ prekių ženklų ar logotipų naudojimas
turi atitikti ir vadovautis
[„Microsoft“ prekių ženklų ir prekės ženklo gairėmis](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
Naudojant „Microsoft“ prekių ženklus ar logotipus pakeistose šio projekto versijose negalima sudaryti klaidingo įspūdžio ar leisti manyti, kad projektą remia „Microsoft“.
Bet koks trečiųjų šalių prekių ženklų ar logotipų naudojimas turi atitikti tų trečiųjų šalių politiką.

## Pagalba

Jei kyla su projektu susijusių problemų, sukurkite [„GitHub“ problemos įrašą](https://github.com/Azure/co-op-translator/issues). Jei turite klausimų apie DI programų kūrimą, kreipkitės į „Microsoft Foundry“ bendruomenės kanalus:

[![„Microsoft Foundry“ „Discord“](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![„Microsoft Foundry“ kūrėjų forumas](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)
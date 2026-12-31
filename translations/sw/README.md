# Co-op Translator

Dumisha nyaraka za GitHub za lugha nyingi zikiwa za sasa kadiri maudhui chanzo chako yanavyobadilika.

Co-op Translator hutambua mabadiliko ya maudhui chanzo, husasisha tafsiri zilizopitwa na wakati, na huhifadhi viungo na muundo wa Markdown, daftari za Jupyter na picha.

**Kutumia wakala wa AI?** Sakinisha [ujuzi wa Co-op Translator](./docs/agents.md) ili kutafsiri nyaraka za hazina, kusawazisha faili zilizobadilika, na kukagua matokeo. Itumie wakati lugha nyingi, nyaraka zilizounganishwa au masasisho ya mara kwa mara yanahitaji mtiririko wa kazi unaoweza kurudiwa.

Tafsiri Markdown na daftari kwa kutumia **Azure OpenAI, OpenAI au Anthropic**. Tafsiri ya picha hutumia chaguo-msingi la **GPT-6.1 Terra kwenye Azure OpenAI**. Husoma na kutafsiri maandishi katika ombi moja, kisha kichoroaji kilichopo huyapanga kwenye picha asili. [Sanidi Terra au uchague Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Vitambulisho vya Document Intelligence vinapokuwa vimesanidiwa, jibu batili la picha kutoka Azure OpenAI hujaribiwa tena kwa picha na lugha hiyo kwa kutumia OCR na tafsiri ya maandishi kando.

> [!WARNING]
> **Kusasisha kutoka 0.24.x** — Bila kuchagua mtoa huduma wa picha, uchakataji wa picha sasa hutuma picha nzima kwa Azure OpenAI. Sanidi uwekaji wako wa Terra kabla ya kusasisha, au weka `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` kwa OCR tofauti. Ili kubaki kwa muda na mtoa huduma wa awali, weka `azure_computer_vision` waziwazi. Microsoft itasitisha [Image Analysis 4.0 tarehe 25 Septemba 2028](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). Uchakataji wa maandishi pekee hauathiriwi.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Kifurushi cha Python](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![Kontena: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![Leseni: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![Vipakuliwa vya kila mwezi](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[Anza](#get-started)** · **[Tazama hazina halisi](#see-co-op-translator-in-real-repositories)** · **[Soma nyaraka](https://azure.github.io/co-op-translator/)**

## Tazama matokeo, kisha ujaribu

Tazama Co-op Translator ikitumika katika **AI Agents for Beginners**: sehemu ileile ya README kwa Kiingereza na Kikorea.

| Kiingereza | Kikorea |
| --- | --- |
| [![README ya Kiingereza: Kuanza](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![README ya Kikorea: Kuanza](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[Chanzo cha Kiingereza](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [Tafsiri ya Kikorea](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[Jaribu mfano mfupi wa tafsiri](./docs/first-translation.md)**: hakiki faili mbili za Markdown bila vitambulisho, zitafsiri, hariri chanzo, na ukague tofauti ya tafsiri na matokeo ya ukaguzi.

CLI husasisha faili zilizobadilika na kuruka tafsiri ambazo hazijabadilika.

**Kuhariri tafsiri mwenyewe?** Chanzo kinapobadilika, CLI chaguo-msingi na mitiririko ya kazi ya Actions hutafsiri upya faili nzima iliyoathirika na huenda ikaondoa maneno yako. Kagua kila sasisho kabla ya kulichanganya. Kuhifadhi mabadiliko ya kibinadamu yaliyokubaliwa katika kiwango cha vizuizi vya Markdown kunahitaji hiari [mtoa huduma wa hali ya tafsiri ya Python API](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Miunganisho ya Python inaweza kuchagua [uwekaji tofauti wa Azure kwa urejeshaji wa Markdown](./docs/api.md#configure-markdown-recovery-models).

## Kwa nini Co-op Translator?

Tafsiri haikamiliki modeli inaporejesha maandishi. Nyaraka za kiwango cha hazina zinahitaji kubaki kamili, rahisi kupitia na kusawazishwa baada ya kila mabadiliko ya chanzo.

| Tatizo | Jinsi Co-op Translator inavyosaidia |
| --- | --- |
| Maudhui chanzo yanaendelea kubadilika | Hashi za chanzo na metadata inayohusishwa na lugha hutambua faili zilizopitwa na wakati na kuruka tafsiri ambazo hazijabadilika. |
| Nyaraka ndefu hazitoshei katika jibu moja la modeli linalotegemeka | Markdown hugawanywa katika vipande vinavyoweza kudhibitiwa, huku majaribio mapya na ugawaji upya wa vipande ukifanywa kwa sehemu zilizoshindwa. |
| Modeli zinaweza kubadilisha muundo wa Markdown au anwani za viungo | Ukaguzi wa muundo na ulinzi unaotegemea kichanganuzi huhifadhi URL, msimbo na muundo wa Markdown. |
| Viungo lazima vifuate mpangilio wa saraka wa hazina iliyotafsiriwa | Viungo vya njia husika vya Markdown, daftari, picha na faili za README huandikwa upya kwa ajili ya `translations/<lang>/...`. |
| Hazina ina zaidi ya maandishi ya kawaida | Mtiririko mmoja wa kazi unaweza kushughulikia Markdown, daftari za Jupyter, maandishi ya picha na ukaguzi wa kiwango cha hazina. |

## Tazama Co-op Translator katika hazina halisi

Co-op Translator imetumika katika hazina huria za Microsoft za kujifunzia, zinazojumuisha masomo, sampuli za msimbo, viungo, daftari na nyenzo saidizi.

| Hazina | Tafsiri |
| --- | --- |
| [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | [Vinjari tafsiri](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | [Vinjari tafsiri](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) | [Vinjari tafsiri](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Gundua hazina nyingine za Microsoft za kujifunzia kwa lugha nyingi</summary>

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

## Anza

Sakinisha Co-op Translator na hakiki kazi bila kusanidi vitambulisho vya mtoa huduma:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

Sanidi [vitambulisho vya Azure OpenAI, OpenAI au Anthropic](./docs/configuration.md), kisha endesha tafsiri na ukaguzi usiobadilika:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Kwa mara ya kwanza, anza na [Chagua mtiririko wako wa kazi](./docs/workflows.md). Hulinganisha tafsiri ya ndani, uotomatiki wa Python, GitHub Actions, kontena na ujumuishaji wa wakala au kihariri.

Kwa tovuti za nyaraka zilizo na folda maalum ya tafsiri, tumia
`translate -r docs --translations-dir i18n -l "ko" -md` kuandika kwenye
`docs/i18n/ko/`. Tazama [marejeleo ya CLI](./docs/cli.md#common-examples) kwa kanuni za njia.

Kwa makundi makubwa ya maandishi, tumia `translate -l "ko ja" -md --concurrency 4` kuchakata hadi tafsiri nne za faili za/lugha kwa wakati mmoja. Chaguo-msingi ni moja. Tazama [uchakataji sambamba wa maandishi](./docs/cli.md#text-concurrency) kwa maelezo ya wigo na matumizi.

Unataka kwanza ombi la kuvuta la tafsiri? Fuata [Ombi lako la kwanza la kuvuta tafsiri ya README](./docs/github-actions.md#your-first-readme-translation-pr): chagua lugha moja, hakiki kazi, kisha tengeneza na ukague tafsiri ya README kabla ya kuichanganya. Hakuna haja ya kusanidi huduma ya picha.

## Jinsi inavyofanya kazi

1. **Panga:** changanua hazina, sanifisha misimbo ya lugha, na utambue maudhui chanzo mapya au yaliyopitwa na wakati.
2. **Tafsiri:** chakata Markdown, seli za daftari na maandishi ya picha kwa kutumia watoa huduma waliosanidiwa. Mawakala wa seva pangishi ya MCP wanaweza kutafsiri Markdown na vipande vya daftari.
3. **Hifadhi muundo:** linda msimbo na anwani za URL, kisha andika upya njia husika kwa mpangilio wa saraka wa hazina iliyotafsiriwa.
4. **Fuatilia na ukague:** hifadhi metadata inayohusishwa na lugha ili shughuli zijazo ziruke faili ambazo hazijabadilika na kuripoti tafsiri zinazokosekana, zilizopitwa na wakati au zisizokamilika kimuundo.

Maudhui yaliyotafsiriwa hubaki katika hazina, ambako yanaweza kukaguliwa, kuwekewa matoleo na kusasishwa pamoja na chanzo.

Faili za chanzo na seli za daftari sasa hutumia SHA-256. Baada ya kusasisha, metadata ya zamani ya MD5 huashiria tafsiri kuwa zimepitwa na wakati mara moja. Hakiki faili zilizoathirika kwa kutumia `translate -l "ko" -md --dry-run` kabla ya kuendesha kundi la tafsiri lenye gharama.

Metadata inayohusishwa na lugha hufuatilia ubora wa sasa wa tafsiri; soma zaidi kuhusu [kudhibiti tafsiri kama vipengee vya programu vyenye matoleo](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## Chagua kiolesura chako

| Kiolesura | Kinachofaa zaidi kwa | Mwongozo |
| --- | --- | --- |
| CLI | Kazi na hati katika hazina ya ndani | [Marejeleo ya CLI](./docs/cli.md) |
| Python API | Programu na uotomatiki maalum | [Python API](./docs/api.md) |
| Seva ya MCP | Mitiririko ya kazi ya mawakala na vihariri, ikijumuisha tafsiri ya Markdown na vipande vya daftari na wakala mwenyeji | [Seva ya MCP](./docs/mcp.md) |
| GitHub Actions | Tafsiri ya hazina katika CI | [GitHub Actions](./docs/github-actions.md) |
| Kontena | Uendeshaji wa CLI uliotengwa au unaoweza kurudiwa | [Uendeshaji wa haraka](#container) |

### Kontena

Uendeshaji wa haraka wa kontena kwa Bash au Zsh:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

Uendeshaji wa haraka wa kontena kwa PowerShell:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Imeangaziwa na Microsoft

- **Mfululizo wa Microsoft wa The Future of AI:** [Fungua ushirikiano wa kimataifa kwa Co-op Translator: otomatisha tafsiri za Markdown na picha kwa kutumia Azure AI Foundry](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Fungua kwenye Microsoft:** [Kuboresha ufikivu wa lugha nyingi kwa Co-op Translator: uchunguzi kifani kuhusu Phi-3 Cookbook](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [Kufikia umahiri wa lugha nyingi: Gundua Co-op Translator na Azure](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Fungua kwenye Microsoft: Co-op Translator na Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## Uchunguzi kifani na uchambuzi wa kina wa uhandisi

### Uchunguzi kifani

- [Otomatisha tafsiri za Markdown na picha kwa kutumia Co-op Translator: Uchunguzi kifani wa Phi-3 Cookbook](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [Kutafsiri mitaala ya AI and ML for Beginners kwa chini ya siku moja](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### Uchambuzi wa kina wa uhandisi

- [Kufikiria upya tafsiri ya nyaraka: Kuzichukulia tafsiri kama vipengee vya programu vyenye matoleo](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [Kurekebisha Markdown iliyovunjika katika tafsiri ya AI: Kuimarisha mfumo wa uzalishaji](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## Nyaraka

- [Tovuti ya nyaraka](https://azure.github.io/co-op-translator/)
- [Chagua mtiririko wako wa kazi](./docs/workflows.md)
- [Usanidi](./docs/configuration.md)
- [Usanidi wa Azure AI](./docs/azure-ai-setup.md)
- [Marejeleo ya CLI](./docs/cli.md)
- [Python API](./docs/api.md)
- [Seva ya MCP](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [Kiolezo cha lugha za README](./docs/readme-languages-template.md)
- [Lugha zinazotumika](./docs/supported-languages.md)
- [Utatuzi wa matatizo](./docs/troubleshooting.md)

### Mwongozo mahususi wa Microsoft

> [!NOTE]
> Kwa wasimamizi wa hazina za Microsoft “For Beginners” pekee.

- [Kusasisha orodha ya “other courses”](./docs/microsoft-beginners.md)

## Lugha zinazotumika na kunakili hazina

Co-op Translator inasaidia zaidi ya misimbo 50 ya lugha na eneo. Panua sehemu hii ili kuvinjari faili za README zilizotafsiriwa na kuona jinsi ya kunakili hazina bila nyenzo za tafsiri.

<details>
<summary>Tazama lugha zinazotumika na maelekezo ya sparse-checkout</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Kiarabu](../ar/README.md) | [Kibengali](../bn/README.md) | [Kibulgaria](../bg/README.md) | [Kiburma (Myanmar)](../my/README.md) | [Kichina (Kilichorahisishwa)](../zh-CN/README.md) | [Kichina (Cha Jadi, Hong Kong)](../zh-HK/README.md) | [Kichina (Cha Jadi, Macau)](../zh-MO/README.md) | [Kichina (Cha Jadi, Taiwan)](../zh-TW/README.md) | [Kikroeshia](../hr/README.md) | [Kicheki](../cs/README.md) | [Kidenmaki](../da/README.md) | [Kiholanzi](../nl/README.md) | [Kiestonia](../et/README.md) | [Kifini](../fi/README.md) | [Kifaransa](../fr/README.md) | [Kijerumani](../de/README.md) | [Kigiriki](../el/README.md) | [Kiebrania](../he/README.md) | [Kihindi](../hi/README.md) | [Kihungaria](../hu/README.md) | [Kiindonesia](../id/README.md) | [Kiitaliano](../it/README.md) | [Kijapani](../ja/README.md) | [Kikanada](../kn/README.md) | [Kikambodia](../km/README.md) | [Kikorea](../ko/README.md) | [Kilithuania](../lt/README.md) | [Kimalei](../ms/README.md) | [Kimalealam](../ml/README.md) | [Kimarathi](../mr/README.md) | [Kinepali](../ne/README.md) | [Pidgin ya Nigeria](../pcm/README.md) | [Kinorwei](../no/README.md) | [Kiajemi (Farsi)](../fa/README.md) | [Kipolandi](../pl/README.md) | [Kireno (Brazili)](../pt-BR/README.md) | [Kireno (Ureno)](../pt-PT/README.md) | [Kipunjabi (Gurmukhi)](../pa/README.md) | [Kiromania](../ro/README.md) | [Kirusi](../ru/README.md) | [Kiserbia (Kiriliki)](../sr/README.md) | [Kislovakia](../sk/README.md) | [Kislovenia](../sl/README.md) | [Kihispania](../es/README.md) | [Kiswahili](./README.md) | [Kiswidi](../sv/README.md) | [Kitagalogi (Kifilipino)](../tl/README.md) | [Kitamil](../ta/README.md) | [Kitelugu](../te/README.md) | [Kithai](../th/README.md) | [Kituruki](../tr/README.md) | [Kiukraini](../uk/README.md) | [Kiurdu](../ur/README.md) | [Kivietinamu](../vi/README.md)

> **Unapendelea Kufanya Clone Kwenye Kompyuta Yako?**
>
> Hazina hii inajumuisha tafsiri katika lugha zaidi ya 50, jambo linaloongeza kwa kiasi kikubwa ukubwa wa upakuaji. Ili kufanya clone bila tafsiri, tumia sparse checkout:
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
> Hii itakupa kila kitu unachohitaji ili kukamilisha kozi kwa upakuaji wa haraka zaidi.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## Kuchangia

Je, unajua lugha na umeona tatizo katika tafsiri? [Toa mchango wako wa kwanza bila kuandika msimbo](./CONTRIBUTING.md#your-first-contribution-no-coding-required) kwa kushiriki mfano au kukagua pendekezo la marekebisho.

Tazama [CONTRIBUTING.md](./CONTRIBUTING.md) kwa maelekezo ya usanidi wa mazingira ya uendelezaji, kanuni za uandishi wa msimbo na mwongozo wa maombi ya kuvuta mabadiliko.

[![wachangiaji wa co-op-translator](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## Kanuni za Maadili

Mradi huu umefuata [Kanuni za Maadili za Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/).
Kwa maelezo zaidi, tazama [Maswali Yanayoulizwa Mara kwa Mara kuhusu Kanuni za Maadili](https://opensource.microsoft.com/codeofconduct/faq/) au wasiliana na [opencode@microsoft.com](mailto:opencode@microsoft.com) ukiwa na maswali au maoni zaidi.

## AI Inayowajibika

Microsoft imejitolea kuwasaidia wateja wetu kutumia bidhaa zetu za AI kwa uwajibikaji, kushiriki mafunzo tuliyopata na kujenga ushirikiano unaotegemea uaminifu kupitia zana kama vile Maelezo ya Uwazi na Tathmini za Athari. Nyingi za nyenzo hizi zinapatikana katika [https://aka.ms/RAI](https://aka.ms/RAI).
Mtazamo wa Microsoft kuhusu AI inayowajibika umejikita katika kanuni zetu za AI za usawa, kutegemewa na usalama, faragha na ulinzi, ujumuishaji, uwazi na uwajibikaji.

Miundo mikubwa ya lugha asilia, picha na sauti—kama ile iliyotumika katika mfano huu—inaweza kutenda kwa njia zisizo za haki, zisizotegemewa au za kukera, na hivyo kusababisha madhara. Tafadhali soma [Maelezo ya Uwazi ya huduma ya Azure OpenAI](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) ili ufahamu hatari na vikwazo.

Njia inayopendekezwa ya kupunguza hatari hizi ni kujumuisha mfumo wa usalama katika usanifu wako unaoweza kutambua na kuzuia tabia yenye madhara. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) hutoa safu huru ya ulinzi inayoweza kutambua maudhui yenye madhara yaliyoundwa na watumiaji na AI katika programu na huduma. Azure AI Content Safety inajumuisha API za maandishi na picha zinazokuwezesha kutambua maudhui yenye madhara. Pia tunatoa Content Safety Studio shirikishi inayokuwezesha kutazama, kuchunguza na kujaribu msimbo wa mfano wa kutambua maudhui yenye madhara katika aina mbalimbali za maudhui. Nyaraka zifuatazo za [mwongozo wa kuanza haraka](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) zinakuongoza jinsi ya kutuma maombi kwa huduma hiyo.

Jambo jingine la kuzingatia ni utendaji wa jumla wa programu. Kwa programu zinazotumia aina nyingi za maudhui na miundo mingi, tunamaanisha kuwa mfumo unafanya kazi kama wewe na watumiaji wako mnavyotarajia, ikiwemo kutotoa matokeo yenye madhara. Ni muhimu kutathmini utendaji wa programu yako kwa jumla kwa kutumia [vipimo vya ubora wa uzalishaji na hatari na usalama](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

Unaweza kutathmini programu yako ya AI katika mazingira yako ya uendelezaji kwa kutumia [prompt flow SDK](https://microsoft.github.io/promptflow/index.html). Ukiwa na seti ya data ya majaribio au lengo, matokeo yanayozalishwa na programu yako ya AI ya uzalishaji hupimwa kwa kiasi kwa kutumia vitathmini vilivyojengewa ndani au vitathmini maalum unavyochagua. Ili kuanza kutumia prompt flow sdk kutathmini mfumo wako, unaweza kufuata [mwongozo wa kuanza haraka](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). Baada ya kutekeleza tathmini, unaweza [kuonyesha matokeo kwa njia ya picha katika Azure AI Studio](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## Alama za biashara

Mradi huu unaweza kuwa na alama za biashara au nembo za miradi, bidhaa au huduma. Matumizi yaliyoidhinishwa ya alama za biashara au nembo za Microsoft
yanategemea na lazima yafuate
[Mwongozo wa Microsoft kuhusu Alama za Biashara na Chapa](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
Matumizi ya alama za biashara au nembo za Microsoft katika matoleo yaliyorekebishwa ya mradi huu hayapaswi kusababisha mkanganyiko au kudokeza kuwa Microsoft inafadhili mradi huo.
Matumizi yoyote ya alama za biashara au nembo za wahusika wengine yanategemea sera za wahusika hao.

## Kupata usaidizi

Kwa matatizo ya mradi, fungua [tatizo kwenye GitHub](https://github.com/Azure/co-op-translator/issues). Kwa maswali kuhusu kuunda programu za AI, tumia njia za jumuiya ya Microsoft Foundry:

[![Discord ya Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Jukwaa la Wasanidi Programu la Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)
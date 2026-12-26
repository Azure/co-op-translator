# Co-op Translator

Одржавајте вишејезичну GitHub документацију ажурном док се изворни садржај мења.

Co-op Translator открива измењен садржај извора, ажурира застареле преводе и чува везе и структуру Markdown-а, Jupyter бележница и слика.

**Коришћење AI агента?** Инсталирајте [Co-op Translator вештину](./docs/agents.md) да бисте превели документацију спремишта, синхронизовали измењене датотеке и прегледали резултате. Користите је када је потребан поновљив поступак за више језика, повезане документе или редовна ажурирања.

Преводите Markdown и бележнице помоћу **Azure OpenAI, OpenAI или Anthropic**. Подразумевани превод слика користи **GPT-6.1 Terra на Azure OpenAI**. Текст се чита и преводи у једном захтеву, а затим га постојећи приказивач поставља на оригиналну слику. [Конфигуришите Terra или изаберите Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Када су конфигурисани акредитиви за Document Intelligence, неважећи одговор Azure OpenAI за слику поново се обрађује за ту слику и језик, уз одвојени OCR и превод текста.

> [!WARNING]
> **Надоградња са верзије 0.24.x** — Ако није изабран ниједан добављач слика, обрада слика сада шаље целу слику Azure OpenAI-ју. Конфигуришите своју Terra имплементацију пре надоградње или подесите `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` за одвојени OCR. Да бисте привремено задржали претходног добављача, изричито подесите `azure_computer_vision` Microsoft ће [укинути Image Analysis 4.0 25. септембра 2028.](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). Обрада само текста није погођена.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Python пакет](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![Контејнер: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![Лиценца: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![Месечна преузимања](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[Почните](#get-started)** · **[Погледајте стварна спремишта](#see-co-op-translator-in-real-repositories)** · **[Прочитајте документацију](https://azure.github.io/co-op-translator/)**

## Погледајте резултат, па испробајте

Погледајте Co-op Translator у употреби у спремишту **AI Agents for Beginners**: исти одељак README датотеке на енглеском и корејском.

| Енглески | Корејски |
| --- | --- |
| [![Енглески README: Почетак рада](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![Корејски README: Почетак рада](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[Изворни текст на енглеском](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [Превод на корејски](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[Испробајте мали пример превођења](./docs/first-translation.md)**: прегледајте две Markdown датотеке без акредитива, преведите их, измените извор и прегледајте разлике у преводу и резултате провере.

CLI ажурира измењене датотеке и прескаче непромењене преводе.

**Ручно уређивање превода?** Када се извор промени, подразумевани CLI и Actions поступци поново преводе целу погођену датотеку и могу да препишу ваш текст. Прегледајте свако ажурирање пре спајања. Да бисте сачували прихваћене људске измене на нивоу Markdown блока, потребан је опциони [добављач стања превода за Python API](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Python интеграције могу да изаберу засебну [Azure имплементацију за опоравак Markdown садржаја](./docs/api.md#configure-markdown-recovery-models).

## Зашто Co-op Translator?

Превођење није завршено када модел врати текст. Документација на нивоу спремишта мора да остане потпуна, прегледна и синхронизована после сваке промене извора.

| Проблем | Како Co-op Translator помаже |
| --- | --- |
| Изворни садржај се стално мења | Хешеви извора и метаподаци везани за језик откривају застареле датотеке и прескачу преводе који нису измењени. |
| Дугачки документи не стају у један поуздан одговор модела | Markdown се дели на делове којима се може управљати, а неуспели одељци се поново покушавају и деле на мање делове. |
| Модели могу да измене структуру Markdown-а или одредишта веза | Провере структуре и заштита заснована на парсеру чувају URL адресе, код и структуру Markdown-а. |
| Везе морају да прате стабло преведеног спремишта | Релативне везе до Markdown датотека, бележница, слика и README датотека преписују се за `translations/<lang>/...`. |
| Спремиште садржи више од прозног текста | Један поступак може да обрађује Markdown, Jupyter бележнице, текст на сликама и проверу на нивоу спремишта. |

## Погледајте Co-op Translator у стварним спремиштима

Co-op Translator је коришћен у Microsoft спремиштима за учење отвореног кода која обједињују лекције, примере кода, везе, бележнице и пратеће материјале.

| Спремиште | Преводи |
| --- | --- |
| [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | [Прегледајте преводе](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | [Прегледајте преводе](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) | [Прегледајте преводе](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Истражите још вишејезичних Microsoft спремишта за учење</summary>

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

## Почните

Инсталирајте Co-op Translator и прегледајте рад без конфигурисања акредитива добављача:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

Конфигуришите [акредитиве за Azure OpenAI, OpenAI или Anthropic](./docs/configuration.md), а затим покрените превод и детерминистичку проверу:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

За прво покретање почните са [Изаберите поступак](./docs/workflows.md). Поређени су локални превод, Python аутоматизација, GitHub Actions, контејнери и интеграција са агентима или уређивачима.

За сајтове документације са прилагођеном фасциклом за преводе користите
`translate -r docs --translations-dir i18n -l "ko" -md` да бисте уписивали у
`docs/i18n/ko/`. Погледајте [CLI референцу](./docs/cli.md#common-examples) за правила путања.

За веће групе текстова користите `translate -l "ko ja" -md --concurrency 4` да бисте истовремено обрадили до четири превода датотека/на различите језике. Подразумевана вредност је један. Погледајте [истовременост обраде текста](./docs/cli.md#text-concurrency) за опсег и употребу.

Желите прво захтев за повлачење превода? Пратите упутство [Ваш први захтев за повлачење превода README датотеке](./docs/github-actions.md#your-first-readme-translation-pr): изаберите један језик, прегледајте рад, па направите и проверите превод README датотеке пре спајања. Није потребно подешавање услуге за слике.

## Како функционише

1. **Планирање:** скенирајте спремиште, нормализујте кодове језика и откријте нови или застарели изворни садржај.
2. **Превођење:** обрадите Markdown, ћелије бележница и текст на сликама помоћу конфигурисаних добављача. MCP агенти домаћини могу да преводе Markdown и делове бележница.
3. **Очување структуре:** заштитите код и одредишта URL адреса, па препишите релативне путање за стабло преведеног спремишта.
4. **Праћење и преглед:** сачувајте метаподатке везане за језик да би наредна покретања могла да прескоче непромењене датотеке и пријаве недостајуће, застареле или структурно непотпуне преводе.

Преведени садржај остаје у спремишту, где може да се прегледа, верзионише и ажурира заједно са извором.

Изворне датотеке и ћелије бележница сада користе SHA-256. После надоградње, старији MD5 метаподаци ће једном означити преводе као застареле. Прегледајте погођене датотеке помоћу `translate -l "ko" -md --dry-run` пре покретања плаћене групе превода.

Метаподаци везани за језик прате ажурност превода; сазнајте више о [управљању преводима као верзионисаним софтверским артефактима](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## Изаберите интерфејс

| Интерфејс | Најпогодније за | Водич |
| --- | --- | --- |
| CLI | Рад са локалним спремиштем и скрипте | [CLI референца](./docs/cli.md) |
| Python API | Апликације и прилагођена аутоматизација | [Python API](./docs/api.md) |
| MCP сервер | Поступци са агентима и уређивачима, укључујући превођење Markdown-а и делова бележница помоћу агента домаћина | [MCP сервер](./docs/mcp.md) |
| GitHub Actions | Превођење спремишта у CI окружењу | [GitHub Actions](./docs/github-actions.md) |
| Контејнер | Изолована или поновљива CLI покретања | [Брзо покретање](#container) |

### Контејнер

Брзо покретање контејнера у Bash-у или Zsh-у:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

Брзо покретање контејнера у PowerShell-у:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Издвојено на Microsoft-у

- **Microsoft-ов серијал The Future of AI:** [Омогућите глобалну сарадњу уз Co-op Translator: аутоматизујте превођење Markdown-а и слика помоћу Azure AI Foundry](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Отворите на Microsoft-у:** [Омогућавање вишејезичне приступачности уз Co-op Translator: студија случаја о Phi-3 Cookbook-у](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [Овладајте вишејезичношћу: упознајте Co-op Translator уз Azure](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Отворите на Microsoft-у: Co-op Translator и Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## Студије случаја и детаљни технички прикази

### Студије случаја

- [Аутоматизујте превођење Markdown-а и слика помоћу Co-op Translator-а: студија случаја Phi-3 Cookbook](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [Превођење наставних планова за AI и ML for Beginners за мање од једног дана](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### Детаљни технички прикази

- [Нови приступ превођењу документације: преводи као верзионисана софтверска средства](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [Исправљање неисправног Markdown-а у AI преводу: учвршћивање продукционог цевовода](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## Документација

- [Сајт документације](https://azure.github.io/co-op-translator/)
- [Изаберите поступак](./docs/workflows.md)
- [Конфигурација](./docs/configuration.md)
- [Подешавање Azure AI-ја](./docs/azure-ai-setup.md)
- [CLI референца](./docs/cli.md)
- [Python API](./docs/api.md)
- [MCP сервер](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [Шаблон језика за README](./docs/readme-languages-template.md)
- [Подржани језици](./docs/supported-languages.md)
- [Решавање проблема](./docs/troubleshooting.md)

### Водич за Microsoft-ова спремишта

> [!NOTE]
> Само за одржаваоце Microsoft спремишта „For Beginners“.

- [Ажурирање листе „other courses“](./docs/microsoft-beginners.md)

## Подржани језици и клонирање

Co-op Translator подржава више од 50 кодова језика и локалитета. Проширите овај одељак да бисте прегледали преведене README датотеке и сазнали како да клонирате спремиште без преводних материјала.

<details>
<summary>Погледајте подржане језике и упутства за sparse-checkout</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[арапски](../ar/README.md) | [бенгалски](../bn/README.md) | [бугарски](../bg/README.md) | [бурмански (Мјанмар)](../my/README.md) | [кинески (поједностављени)](../zh-CN/README.md) | [кинески (традиционални, Хонг Конг)](../zh-HK/README.md) | [кинески (традиционални, Макао)](../zh-MO/README.md) | [кинески (традиционални, Тајван)](../zh-TW/README.md) | [хрватски](../hr/README.md) | [чешки](../cs/README.md) | [дански](../da/README.md) | [холандски](../nl/README.md) | [естонски](../et/README.md) | [фински](../fi/README.md) | [француски](../fr/README.md) | [немачки](../de/README.md) | [грчки](../el/README.md) | [хебрејски](../he/README.md) | [хинди](../hi/README.md) | [мађарски](../hu/README.md) | [индонежански](../id/README.md) | [италијански](../it/README.md) | [јапански](../ja/README.md) | [канада](../kn/README.md) | [кмерски](../km/README.md) | [корејски](../ko/README.md) | [литвански](../lt/README.md) | [малајски](../ms/README.md) | [малајалам](../ml/README.md) | [марати](../mr/README.md) | [непалски](../ne/README.md) | [нигеријски пиџин](../pcm/README.md) | [норвешки](../no/README.md) | [персијски (фарси)](../fa/README.md) | [пољски](../pl/README.md) | [португалски (Бразил)](../pt-BR/README.md) | [португалски (Португал)](../pt-PT/README.md) | [панџапски (гурмуки)](../pa/README.md) | [румунски](../ro/README.md) | [руски](../ru/README.md) | [српски (ћирилица)](./README.md) | [словачки](../sk/README.md) | [словеначки](../sl/README.md) | [шпански](../es/README.md) | [свахили](../sw/README.md) | [шведски](../sv/README.md) | [тагалог (филипински)](../tl/README.md) | [тамилски](../ta/README.md) | [телугу](../te/README.md) | [тајландски](../th/README.md) | [турски](../tr/README.md) | [украјински](../uk/README.md) | [урду](../ur/README.md) | [вијетнамски](../vi/README.md)

> **Желите да клонирате локално?**
>
> Ово спремиште садржи преводе на више од 50 језика, што знатно повећава величину преузимања. Да бисте клонирали спремиште без превода, користите sparse checkout:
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
> Тако ћете добити све што вам је потребно да завршите курс, уз знатно брже преузимање.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## Допринесите

Знате неки језик и приметили сте проблем у преводу? [Дајте свој први допринос без програмирања](./CONTRIBUTING.md#your-first-contribution-no-coding-required) тако што ћете поделити пример или прегледати предложену исправку.

Погледајте [CONTRIBUTING.md](./CONTRIBUTING.md) за упутства за подешавање развојног окружења, смернице за писање кода и упутства за слање захтева за повлачење измена.

[![сарадници пројекта co-op-translator](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## Кодекс понашања

Овај пројекат је усвојио [Microsoft Open Source кодекс понашања](https://opensource.microsoft.com/codeofconduct/).
Више информација потражите у документу [Честа питања о кодексу понашања](https://opensource.microsoft.com/codeofconduct/faq/) или се обратите на адресу [opencode@microsoft.com](mailto:opencode@microsoft.com) ако имате додатна питања или коментаре.

## Одговорна вештачка интелигенција

Microsoft је посвећен томе да помогне својим клијентима да одговорно користе производе вештачке интелигенције, да дели своја сазнања и да гради партнерства заснована на поверењу помоћу алата као што су Белешке о транспарентности и Процене утицаја. Многи од ових ресурса доступни су на [https://aka.ms/RAI](https://aka.ms/RAI).
Microsoft-ов приступ одговорној вештачкој интелигенцији заснива се на принципима вештачке интелигенције: правичности, поузданости и безбедности, приватности и сигурности, инклузивности, транспарентности и одговорности.

Велики модели за обраду природног језика, слика и говора — попут оних коришћених у овом примеру — могу да се понашају неправично, непоуздано или увредљиво, што може довести до штетних последица. Погледајте [Белешку о транспарентности услуге Azure OpenAI](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) да бисте се упознали са ризицима и ограничењима.

Препоручени приступ за ублажавање ових ризика јесте да у архитектуру укључите систем за безбедност који може да открије и спречи штетно понашање. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) пружа независни слој заштите који може да открије штетан садржај који су генерисали корисници или вештачка интелигенција у апликацијама и услугама. Azure AI Content Safety обухвата API-је за текст и слике који вам омогућавају да откријете штетан садржај. На располагању је и интерактивни Content Safety Studio у ком можете да прегледате, истражујете и испробате примере кода за откривање штетног садржаја у различитим модалитетима. Следећа документација са [упутствима за брзи почетак](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) води вас кроз слање захтева услузи.

Још један аспект који треба узети у обзир јесу укупне перформансе апликације. Код мултимодалних апликација са више модела, перформансе подразумевају да систем ради онако како ви и ваши корисници очекујете, укључујући и то да не генерише штетне резултате. Важно је проценити перформансе целокупне апликације помоћу метрика за [квалитет генерисања, ризик и безбедност](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

Своју апликацију вештачке интелигенције можете да процените у развојном окружењу помоћу комплета за развој софтвера [prompt flow SDK](https://microsoft.github.io/promptflow/index.html). Ако имате тестни скуп података или циљну вредност, генерисање у вашој генеративној AI апликацији се квантитативно мери помоћу уграђених процењивача или прилагођених процењивача по вашем избору. Да бисте започели процену система помоћу prompt flow SDK-а, пратите [упутство за брзи почетак](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). Када покренете процену, можете да [прикажете резултате у Azure AI Studio-у](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## Заштитни знакови

Овај пројекат може да садржи заштитне знакове или логотипе пројеката, производа или услуга. Овлашћено коришћење заштитних знакова или логотипа компаније Microsoft
подлеже
[Microsoft-овим смерницама за заштитне знакове и брендирање](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
и мора да буде у складу са њима. Коришћење заштитних знакова или логотипа компаније Microsoft у измењеним верзијама овог пројекта не сме да доведе до забуне нити да наговести да Microsoft спонзорише пројекат.
Свако коришћење заштитних знакова или логотипа трећих страна подлеже смерницама тих трећих страна.

## Потражите помоћ

Ако наиђете на проблем са пројектом, отворите [пријаву на GitHub-у](https://github.com/Azure/co-op-translator/issues). За питања о изради AI апликација користите канале заједнице Microsoft Foundry:

[![Discord сервер Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![форум за програмере Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)
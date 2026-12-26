# Co-op Translator

Поддържайте многоезичната документация в GitHub актуална с развитието на изходните ви файлове.

Co-op Translator открива променено съдържание в изходните файлове, актуализира остарелите преводи и запазва връзките и структурата на Markdown, Jupyter notebooks и изображенията.

**Използване на AI агент?** Инсталирайте [умението Co-op Translator](./docs/agents.md) за превод на документацията в хранилището, синхронизиране на променените файлове и преглед на резултатите. Използвайте го, когато няколко езика, свързани документи или повтарящи се актуализации изискват възпроизводим работен процес.

Превеждайте Markdown и notebooks с **Azure OpenAI, OpenAI или Anthropic**. Преводът на изображения по подразбиране използва **GPT-6.1 Terra в Azure OpenAI**. Той прочита и превежда текста с една заявка, след което съществуващият визуализатор го поставя върху оригиналното изображение. [Конфигурирайте Terra или изберете Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Когато са конфигурирани идентификационни данни за Document Intelligence, невалиден отговор за изображение от Azure OpenAI се обработва повторно за съответното изображение и език чрез отделни OCR и превод на текста.

> [!WARNING]
> **Надстройка от 0.24.x** — Когато не е избран доставчик на изображения, изпълненията за изображения вече изпращат цялото изображение до Azure OpenAI. Конфигурирайте внедряването си на Terra преди надстройката или задайте `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` за отделен OCR. За временно запазване на предишния доставчик задайте `azure_computer_vision` изрично. Microsoft ще [прекрати Image Analysis 4.0 на 25 септември 2028 г.](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options)Изпълненията само с текст не са засегнати.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Пакет за Python](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![Контейнер: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![Лиценз: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![Изтегляния месечно](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[Първи стъпки](#get-started)** · **[Разгледайте реални хранилища](#see-co-op-translator-in-real-repositories)** · **[Прочетете документацията](https://azure.github.io/co-op-translator/)**

## Вижте резултата, а след това опитайте сами

Вижте Co-op Translator в действие в **AI Agents for Beginners**: една и съща секция от README на английски и корейски.

| Английски | Корейски |
| --- | --- |
| [![README на английски: Първи стъпки](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![README на корейски: Първи стъпки](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[Изходен текст на английски](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [Превод на корейски](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[Изпробвайте краткия пример за превод](./docs/first-translation.md)**: прегледайте два Markdown файла без идентификационни данни, преведете ги, редактирайте изходния текст и разгледайте разликите в превода и резултатите от прегледа.

CLI актуализира променените файлове и пропуска непроменените преводи.

**Ръчно редактиране на преводите?** Когато изходният текст се промени, CLI и работните процеси на Actions по подразбиране превеждат наново целия засегнат файл и могат да презапишат вашия текст. Прегледайте всяка актуализация, преди да я слеете. За запазване на приетите от хора редакции на ниво Markdown блок е необходим незадължителен [доставчик за състоянието на превода в Python API](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Python интеграциите могат да изберат отделно [внедряване на Azure за възстановяване на Markdown](./docs/api.md#configure-markdown-recovery-models).

## Защо Co-op Translator?

Преводът не е завършен, когато моделът върне текст. Документацията в мащаба на хранилището трябва да остане цялостна, лесна за навигация и синхронизирана след всяка промяна в изходните файлове.

| Проблем | Как помага Co-op Translator |
| --- | --- |
| Изходното съдържание непрекъснато се променя | Хешовете на изходните файлове и метаданните за отделните езици откриват остарелите файлове и пропускат непроменените преводи. |
| Дългите документи не се побират в един надежден отговор на модела | Markdown се разделя на управляеми части, като при неуспешни секции се правят повторни опити и се разделя отново. |
| Моделите могат да променят структурата на Markdown или адресите на връзките | Проверките на структурата и защитата чрез анализатор запазват URL адресите, кода и структурата на Markdown. |
| Връзките трябва да съответстват на дървото на преведеното хранилище | Относителните връзки към Markdown, notebooks, изображения и README файлове се пренаписват за `translations/<lang>/...`. |
| Хранилището съдържа не само проза | Един работен процес може да обработва Markdown, Jupyter notebooks, текст в изображения и преглед на ниво хранилище. |

## Вижте Co-op Translator в реални хранилища

Co-op Translator е използван в хранилища на Microsoft с образователни проекти с отворен код, които съчетават уроци, примери за код, връзки, notebooks и поддържащи ресурси.

| Хранилище | Преводи |
| --- | --- |
| [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | [Разгледайте преводите](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | [Разгледайте преводите](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) | [Разгледайте преводите](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Разгледайте още многоезични образователни хранилища на Microsoft</summary>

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

## Първи стъпки

Инсталирайте Co-op Translator и прегледайте работата, без да конфигурирате идентификационни данни за доставчик:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

Конфигурирайте [идентификационните данни за Azure OpenAI, OpenAI или Anthropic](./docs/configuration.md), след което изпълнете превода и детерминистичната проверка:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

За първо изпълнение започнете с [Изберете работния си процес](./docs/workflows.md). Той сравнява локалния превод, автоматизацията с Python, GitHub Actions, контейнерите и интеграцията с агенти или редактори.

За сайтове с документация и персонализирана папка за преводи използвайте
`translate -r docs --translations-dir i18n -l "ko" -md` за записване в
`docs/i18n/ko/`. Вижте [справочника за CLI](./docs/cli.md#common-examples) за правилата за пътищата.

За по-големи пакети текст използвайте `translate -l "ko ja" -md --concurrency 4` за обработка на преводите на до четири файла/и езика им едновременно. Стойността по подразбиране е едно. Вижте [паралелизма на текста](./docs/cli.md#text-concurrency) за обхвата и употребата.

Искате първо заявка за изтегляне с превод? Следвайте инструкциите в [Първата ви заявка за изтегляне с превод на README](./docs/github-actions.md#your-first-readme-translation-pr): изберете един език, прегледайте работата, след което създайте и прегледайте превод на README, преди да го слеете. Не е необходимо да настройвате услуга за изображения.

## Как работи

1. **Планиране:** сканирайте хранилището, нормализирайте езиковите кодове и открийте новото или остарялото изходно съдържание.
2. **Превод:** обработвайте Markdown, клетки на notebook и текст в изображения с конфигурираните доставчици. Хост агентите на MCP могат да превеждат Markdown и части от notebook.
3. **Запазване на структурата:** защитете кода и адресите на URL връзките, след което пренапишете относителните пътища за дървото на преведеното хранилище.
4. **Проследяване и преглед:** записвайте метаданни за отделните езици, така че следващите изпълнения да пропускат непроменените файлове и да посочват липсващите, остарелите или структурно непълните преводи.

Преведеното съдържание остава в хранилището, където може да бъде прегледано, версионирано и актуализирано заедно с изходния текст.

Изходните файлове и клетките на notebook вече използват SHA-256. При надстройка по-старите метаданни с MD5 еднократно маркират преводите като остарели. Прегледайте засегнатите файлове с `translate -l "ko" -md --dry-run` преди да изпълните платен пакетен превод.

Метаданните за отделните езици проследяват актуалността на преводите; научете повече за [управлението на преводите като версионирани софтуерни артефакти](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## Изберете интерфейс

| Интерфейс | Подходящ за | Ръководство |
| --- | --- | --- |
| CLI | Работа с локално хранилище и скриптове | [Справочник за CLI](./docs/cli.md) |
| Python API | Приложения и персонализирана автоматизация | [Python API](./docs/api.md) |
| MCP сървър | Работни процеси с агенти и редактори, включително превод на Markdown и части от notebook от хост агент | [MCP сървър](./docs/mcp.md) |
| GitHub Actions | Превод на хранилище в CI | [GitHub Actions](./docs/github-actions.md) |
| Контейнер | Изолирани или възпроизводими изпълнения на CLI | [Бързо изпълнение](#container) |

### Контейнер

Бързо изпълнение на контейнер с Bash или Zsh:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

Бързо изпълнение на контейнер с PowerShell:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Представено от Microsoft

- **Поредицата на Microsoft „The Future of AI“:** [Отключете глобалното сътрудничество с Co-op Translator: автоматизирайте превода на Markdown и изображения с Azure AI Foundry](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Отворете в Microsoft:** [Разширяване на многоезичната достъпност с Co-op Translator: казус за Phi-3 Cookbook](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [Постигнете многоезично майсторство: запознайте се с Co-op Translator и Azure](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Отворете в Microsoft: Co-op Translator и Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## Казуси и задълбочени инженерни анализи

### Казуси

- [Автоматизирайте превода на Markdown и изображения с Co-op Translator: казус за Phi-3 Cookbook](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [Превод на учебните програми по AI и ML for Beginners за по-малко от ден](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### Задълбочени инженерни анализи

- [Преосмисляне на превода на документация: третиране на преводите като версионирани софтуерни активи](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [Поправяне на повреден Markdown при AI превод: укрепване на производствен конвейер](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## Документация

- [Сайт с документация](https://azure.github.io/co-op-translator/)
- [Изберете работния си процес](./docs/workflows.md)
- [Конфигурация](./docs/configuration.md)
- [Настройване на Azure AI](./docs/azure-ai-setup.md)
- [Справочник за CLI](./docs/cli.md)
- [Python API](./docs/api.md)
- [MCP сървър](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [Шаблон за езиците в README](./docs/readme-languages-template.md)
- [Поддържани езици](./docs/supported-languages.md)
- [Отстраняване на неизправности](./docs/troubleshooting.md)

### Ръководство за Microsoft

> [!NOTE]
> Само за поддържащите хранилищата на Microsoft „For Beginners“.

- [Актуализиране на списъка „други курсове“](./docs/microsoft-beginners.md)

## Поддържани езици и клониране

Co-op Translator поддържа над 50 езикови и локални кода. Разгънете този раздел, за да разгледате преведените README файлове и да видите как да клонирате хранилището без ресурсите за превод.

<details>
<summary>Преглед на поддържаните езици и инструкциите за sparse checkout</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Арабски](../ar/README.md) | [Бенгалски](../bn/README.md) | [Български](./README.md) | [Бирмански (Мианмар)](../my/README.md) | [Китайски (Опростен)](../zh-CN/README.md) | [Китайски (Традиционен, Хонконг)](../zh-HK/README.md) | [Китайски (Традиционен, Макао)](../zh-MO/README.md) | [Китайски (Традиционен, Тайван)](../zh-TW/README.md) | [Хърватски](../hr/README.md) | [Чешки](../cs/README.md) | [Датски](../da/README.md) | [Нидерландски](../nl/README.md) | [Естонски](../et/README.md) | [Финландски](../fi/README.md) | [Френски](../fr/README.md) | [Немски](../de/README.md) | [Гръцки](../el/README.md) | [Иврит](../he/README.md) | [Хинди](../hi/README.md) | [Унгарски](../hu/README.md) | [Индонезийски](../id/README.md) | [Италиански](../it/README.md) | [Японски](../ja/README.md) | [Каннада](../kn/README.md) | [Кхмерски](../km/README.md) | [Корейски](../ko/README.md) | [Литовски](../lt/README.md) | [Малайски](../ms/README.md) | [Малаялам](../ml/README.md) | [Маратхи](../mr/README.md) | [Непалски](../ne/README.md) | [Нигерийски пиджин](../pcm/README.md) | [Норвежки](../no/README.md) | [Персийски (Фарси)](../fa/README.md) | [Полски](../pl/README.md) | [Португалски (Бразилия)](../pt-BR/README.md) | [Португалски (Португалия)](../pt-PT/README.md) | [Панджаби (Гурмукхи)](../pa/README.md) | [Румънски](../ro/README.md) | [Руски](../ru/README.md) | [Сръбски (Кирилица)](../sr/README.md) | [Словашки](../sk/README.md) | [Словенски](../sl/README.md) | [Испански](../es/README.md) | [Суахили](../sw/README.md) | [Шведски](../sv/README.md) | [Тагалог (Филипински)](../tl/README.md) | [Тамилски](../ta/README.md) | [Телугу](../te/README.md) | [Тайски](../th/README.md) | [Турски](../tr/README.md) | [Украински](../uk/README.md) | [Урду](../ur/README.md) | [Виетнамски](../vi/README.md)

> **Предпочитате да клонирате локално??**
>
> Това хранилище включва преводи на над 50 езика, което значително увеличава размера на изтеглянето. За да клонирате хранилището без преводите, използвайте частично извличане (sparse checkout):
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
> Така ще получите всичко необходимо, за да завършите курса, като изтеглите много по-бързо.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## Принос към проекта

Знаете език и сте забелязали проблем с превода? [Направете първия си принос, без да пишете код](./CONTRIBUTING.md#your-first-contribution-no-coding-required) като споделите пример или прегледате предложена корекция.

Вижте [CONTRIBUTING.md](./CONTRIBUTING.md) за настройване на средата за разработка, конвенциите за писане на код и указанията за заявките за изтегляне.

[![сътрудниците на co-op-translator](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## Кодекс на поведение

Този проект е приел [Кодекса на поведение за проекти с отворен код на Microsoft](https://opensource.microsoft.com/codeofconduct/).
За повече информация вижте [ЧЗВ за Кодекса на поведение](https://opensource.microsoft.com/codeofconduct/faq/) или се свържете с [opencode@microsoft.com](mailto:opencode@microsoft.com) ако имате допълнителни въпроси или коментари.

## Отговорен ИИ

Microsoft се ангажира да помага на клиентите си да използват отговорно продуктите ни с ИИ, да споделя наученото и да изгражда партньорства, основани на доверие, чрез инструменти като Бележките за прозрачност и оценките на въздействието. Много от тези ресурси можете да намерите на [https://aka.ms/RAI](https://aka.ms/RAI).
Подходът на Microsoft към отговорния ИИ се основава на нашите принципи за ИИ: справедливост, надеждност и безопасност, поверителност и сигурност, приобщаване, прозрачност и отчетност.

Мащабните модели за естествен език, изображения и реч — като използваните в този пример — могат да се държат по несправедлив, ненадежден или обиден начин и така да причинят вреда. Моля, запознайте се с [Бележката за прозрачност на услугата Azure OpenAI](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) за да се информирате за рисковете и ограниченията.

Препоръчителният подход за намаляване на тези рискове е във вашата архитектура да включите система за безопасност, която може да открива и предотвратява вредно поведение. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) осигурява независим слой на защита, който може да открива вредно съдържание, създадено от потребители или с ИИ, в приложения и услуги. Azure AI Content Safety включва API за текст и изображения, които ви позволяват да откривате вредни материали. Разполагаме и с интерактивно студио Content Safety Studio, където можете да разглеждате, изследвате и изпробвате примерен код за откриване на вредно съдържание в различни модалности. Следната документация за [бърз старт](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) ви превежда през изпращането на заявки към услугата.

Друг аспект, който трябва да се вземе предвид, е цялостната производителност на приложението. При приложения с множество модалности и модели под производителност разбираме дали системата работи според очакванията ви и тези на потребителите ви, включително дали не генерира вредни резултати. Важно е да оцените производителността на цялото си приложение, като използвате [показатели за качество на генерирането, риск и безопасност](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

Можете да оцените приложението си с ИИ в средата за разработка чрез [SDK на prompt flow](https://microsoft.github.io/promptflow/index.html). Независимо дали използвате тестов набор от данни или целеви резултат, генерираното от приложението ви с генеративен ИИ се измерва количествено с вградени оценители или с избрани от вас персонализирани оценители. За да започнете да оценявате системата си с SDK на prompt flow, следвайте [ръководството за бърз старт](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). След като изпълните оценяването, можете да [визуализирате резултатите в Azure AI Studio](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## Търговски марки

Този проект може да съдържа търговски марки или лога на проекти, продукти или услуги. Разрешеното използване на търговските марки или логата на Microsoft
е предмет на и трябва да отговаря на
[указанията на Microsoft за търговските марки и бранда](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
Използването на търговски марки или лога на Microsoft в изменени версии на този проект не трябва да създава объркване или да внушава, че Microsoft спонсорира проекта.
Всяко използване на търговски марки или лога на трети страни е предмет на правилата на съответните трети страни.

## Получаване на помощ

При проблеми с проекта отворете [заявка в GitHub](https://github.com/Azure/co-op-translator/issues). За въпроси относно създаването на приложения с ИИ използвайте каналите на общността на Microsoft Foundry:

[![Discord на Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Форум за разработчици на Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)
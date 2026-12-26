# Co-op Translator

Поддерживайте документацию GitHub на разных языках в актуальном состоянии по мере изменения исходников.

Co-op Translator обнаруживает изменения в исходном содержимом, обновляет устаревшие переводы и сохраняет ссылки и структуру Markdown, блокнотов Jupyter и изображений.

**Использование ИИ-агента?** Установите [навык Co-op Translator](./docs/agents.md) чтобы переводить документацию репозитория, синхронизировать изменённые файлы и проверять результаты. Используйте его, когда для нескольких языков, связанных документов или регулярных обновлений требуется воспроизводимый рабочий процесс.

Переводите Markdown и блокноты с помощью **Azure OpenAI, OpenAI или Anthropic**. По умолчанию для перевода изображений используется **GPT-6.1 Terra в Azure OpenAI**. Текст считывается и переводится за один запрос, после чего существующий механизм визуализации размещает его на исходном изображении. [Настройте Terra или выберите Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Если настроены учётные данные Document Intelligence, недопустимый ответ Azure OpenAI для изображения приводит к повторной попытке для этого изображения и языка с использованием отдельных этапов OCR и перевода текста.

> [!WARNING]
> **Обновление с версии 0.24.x** — Если поставщик перевода изображений не выбран, при обработке изображений теперь в Azure OpenAI отправляется изображение целиком. Перед обновлением настройте развёртывание Terra или задайте `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` для отдельного OCR. Чтобы временно сохранить прежнего поставщика, явно задайте `azure_computer_vision` Компания Microsoft [прекратит поддержку Image Analysis 4.0 25 сентября 2028 года](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). Обработка только текста не затрагивается.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Пакет Python](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![Контейнер: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![Лицензия: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![Загрузки за месяц](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[Начало работы](#get-started)** · **[Посмотреть реальные репозитории](#see-co-op-translator-in-real-repositories)** · **[Читать документацию](https://azure.github.io/co-op-translator/)**

## Посмотрите результат, а затем попробуйте сами

Посмотрите, как Co-op Translator используется в **ИИ-агенты для начинающих**: один и тот же раздел README на английском и корейском языках.

| Английский | Корейский |
| --- | --- |
| [![Английский README: Начало работы](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![Корейский README: Начало работы](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[Исходный текст на английском](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [Перевод на корейский](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[Попробуйте небольшой пример перевода](./docs/first-translation.md)**: предварительно просмотрите два файла Markdown без учётных данных, переведите их, отредактируйте исходник и изучите различия в переводе и результаты проверки.

Интерфейс командной строки обновляет изменённые файлы и пропускает переводы, которые не изменились.

**Ручное редактирование переводов?** Когда исходный текст меняется, стандартные сценарии CLI и Actions заново переводят весь затронутый файл и могут перезаписать ваши формулировки. Проверяйте каждое обновление перед слиянием. Для сохранения принятых правок человека на уровне блоков Markdown требуется дополнительный [поставщик состояния перевода для Python API](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Интеграции на Python могут выбрать отдельное [развёртывание Azure для восстановления Markdown](./docs/api.md#configure-markdown-recovery-models).

## Почему Co-op Translator?

Перевод не заканчивается, когда модель возвращает текст. Документация масштаба репозитория должна оставаться полной, удобной для навигации и синхронизированной после каждого изменения исходника.

| Проблема | Как помогает Co-op Translator |
| --- | --- |
| Исходное содержимое постоянно меняется | Хеши исходников и метаданные, привязанные к языку, позволяют выявлять устаревшие файлы и пропускать неизменившиеся переводы. |
| Длинные документы невозможно надёжно обработать одним ответом модели | Markdown разбивается на фрагменты подходящего размера; для неудачно обработанных разделов выполняются повторные попытки и новое разбиение. |
| Модели могут изменять структуру Markdown или адреса ссылок | Проверка структуры и защита на основе синтаксического анализатора сохраняют URL, код и структуру Markdown. |
| Ссылки должны соответствовать дереву переведённого репозитория | Относительные ссылки на файлы Markdown, блокноты, изображения и README преобразуются с учётом `translations/<lang>/...`. |
| Репозиторий содержит не только текст | Один рабочий процесс может обрабатывать Markdown, блокноты Jupyter, текст на изображениях и проверку на уровне репозитория. |

## Посмотрите, как Co-op Translator используется в реальных репозиториях

Co-op Translator использовался в учебных репозиториях Microsoft с открытым исходным кодом, объединяющих уроки, примеры кода, ссылки, блокноты и вспомогательные ресурсы.

| Репозиторий | Переводы |
| --- | --- |
| [ИИ-агенты для начинающих](https://github.com/microsoft/ai-agents-for-beginners) | [Посмотреть переводы](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Генеративный ИИ для начинающих](https://github.com/microsoft/generative-ai-for-beginners) | [Посмотреть переводы](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP для начинающих](https://github.com/microsoft/mcp-for-beginners) | [Посмотреть переводы](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Другие многоязычные учебные репозитории Microsoft</summary>

- [LangChain4j для начинающих](https://github.com/microsoft/LangChain4j-for-Beginners)
- [AZD для начинающих](https://github.com/microsoft/AZD-for-beginners)
- [Периферийный ИИ для начинающих](https://github.com/microsoft/edgeai-for-beginners)
- [Создание ИИ-агентов: от нуля до готового к эксплуатации решения](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [Пример MCP-сервера и PostgreSQL — анализ розничных продаж](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [Генеративный ИИ для начинающих на .NET](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [Генеративный ИИ для начинающих на Java](https://github.com/microsoft/generative-ai-for-beginners-java)
- [Машинное обучение для начинающих](https://aka.ms/ml-beginners)
- [Наука о данных для начинающих](https://aka.ms/datascience-beginners)
- [ИИ для начинающих](https://aka.ms/ai-beginners)
- [Кибербезопасность для начинающих](https://github.com/microsoft/Security-101)
- [Веб-разработка для начинающих](https://aka.ms/webdev-beginners)
- [Интернет вещей для начинающих](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## Начало работы

Установите Co-op Translator и предварительно просмотрите результат, не настраивая учётные данные поставщика:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

Настройте [учётные данные Azure OpenAI, OpenAI или Anthropic](./docs/configuration.md), затем выполните перевод и детерминированную проверку:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

При первом запуске начните с [Выбрать рабочий процесс](./docs/workflows.md). Здесь сравниваются локальный перевод, автоматизация на Python, GitHub Actions, контейнеры и интеграция с агентами или редакторами.

Для сайтов документации с пользовательской папкой переводов используйте
`translate -r docs --translations-dir i18n -l "ko" -md` для записи в
`docs/i18n/ko/`. Правила путей см. в [справочнике CLI](./docs/cli.md#common-examples) .

Для больших пакетов текстов используйте `translate -l "ko ja" -md --concurrency 4` для одновременной обработки до четырёх переводов файлов на/языки. По умолчанию используется один язык. Подробнее см. раздел [параллельная обработка текста](./docs/cli.md#text-concurrency) , где описаны её область действия и использование.

Сначала хотите создать запрос на слияние с переводом? Следуйте инструкции [Первый запрос на слияние с переводом README](./docs/github-actions.md#your-first-readme-translation-pr): выберите один язык, предварительно просмотрите результат, затем создайте и проверьте перевод README перед слиянием. Настраивать службу для обработки изображений не нужно.

## Как это работает

1. **Планирование:** сканирование репозитория, нормализация кодов языков и поиск нового или устаревшего исходного содержимого.
2. **Перевод:** обработка Markdown, ячеек блокнотов и текста на изображениях с помощью настроенных поставщиков. Агенты узла MCP могут переводить фрагменты Markdown и блокнотов.
3. **Сохранение структуры:** защита кода и адресов URL с последующим преобразованием относительных путей для дерева переведённого репозитория.
4. **Отслеживание и проверка:** сохранение метаданных, привязанных к языку, чтобы при последующих запусках пропускать неизменившиеся файлы и сообщать об отсутствующих, устаревших или структурно неполных переводах.

Переведённое содержимое остаётся в репозитории, где его можно проверять, версионировать и обновлять вместе с исходником.

Для исходных файлов и ячеек блокнотов теперь используются SHA-256. После обновления старые метаданные MD5 однократно помечают переводы как устаревшие. Предварительно просмотрите затронутые файлы с помощью `translate -l "ko" -md --dry-run` перед запуском платного пакета перевода.

Метаданные, привязанные к языку, отслеживают актуальность переводов; подробнее о том, как [управлять переводами как версионируемыми программными артефактами](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## Выберите интерфейс

| Интерфейс | Оптимальный вариант для | Руководство |
| --- | --- | --- |
| CLI | работы с локальным репозиторием и сценариями | [Справочник CLI](./docs/cli.md) |
| Python API | приложений и пользовательской автоматизации | [Python API](./docs/api.md) |
| Сервер MCP | рабочих процессов с агентами и редакторами, включая перевод агентами узла фрагментов Markdown и блокнотов | [Сервер MCP](./docs/mcp.md) |
| GitHub Actions | перевода репозитория в CI | [GitHub Actions](./docs/github-actions.md) |
| Контейнер | изолированных или воспроизводимых запусков CLI | [Быстрый запуск](#container) |

### Контейнер

Быстрый запуск контейнера с Bash или Zsh:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

Быстрый запуск контейнера с PowerShell:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## О Co-op Translator писали в Microsoft

- **Серия Microsoft «Будущее ИИ»:** [Откройте возможности глобального сотрудничества с Co-op Translator: автоматизируйте перевод Markdown и изображений с помощью Azure AI Foundry](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Публикация Microsoft:** [Расширение многоязычной доступности с Co-op Translator: пример использования Phi-3 Cookbook](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [Мастерство многоязычия: знакомство с Co-op Translator и Azure](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![На сайте Microsoft: Co-op Translator и Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## Практические примеры и подробный разбор инженерных решений

### Практические примеры

- [Автоматизация перевода Markdown и изображений с помощью Co-op Translator: пример использования Phi-3 Cookbook](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [Перевод учебных программ «ИИ и машинное обучение для начинающих» менее чем за день](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### Подробный разбор инженерных решений

- [Переосмысление перевода документации: переводы как версионируемые программные ресурсы](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [Исправление повреждённого Markdown при переводе с помощью ИИ: повышение надёжности производственного конвейера](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## Документация

- [Сайт документации](https://azure.github.io/co-op-translator/)
- [Выбрать рабочий процесс](./docs/workflows.md)
- [Настройка](./docs/configuration.md)
- [Настройка Azure AI](./docs/azure-ai-setup.md)
- [Справочник CLI](./docs/cli.md)
- [Python API](./docs/api.md)
- [Сервер MCP](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [Шаблон языков README](./docs/readme-languages-template.md)
- [Поддерживаемые языки](./docs/supported-languages.md)
- [Устранение неполадок](./docs/troubleshooting.md)

### Руководство для Microsoft

> [!NOTE]
> Только для сопровождающих репозиториев Microsoft «For Beginners».

- [Обновление списка «других курсов»](./docs/microsoft-beginners.md)

## Поддерживаемые языки и клонирование

Co-op Translator поддерживает более 50 кодов языков и региональных вариантов. Разверните этот раздел, чтобы просмотреть переведённые файлы README и узнать, как клонировать репозиторий без ресурсов переводов.

<details>
<summary>Просмотреть поддерживаемые языки и инструкции по sparse-checkout</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Арабский](../ar/README.md) | [Бенгальский](../bn/README.md) | [Болгарский](../bg/README.md) | [Бирманский (Мьянма)](../my/README.md) | [Китайский (Упрощенный)](../zh-CN/README.md) | [Китайский (Традиционный, Гонконг)](../zh-HK/README.md) | [Китайский (Традиционный, Макао)](../zh-MO/README.md) | [Китайский (Традиционный, Тайвань)](../zh-TW/README.md) | [Хорватский](../hr/README.md) | [Чешский](../cs/README.md) | [Датский](../da/README.md) | [Нидерландский](../nl/README.md) | [Эстонский](../et/README.md) | [Финский](../fi/README.md) | [Французский](../fr/README.md) | [Немецкий](../de/README.md) | [Греческий](../el/README.md) | [Иврит](../he/README.md) | [Хинди](../hi/README.md) | [Венгерский](../hu/README.md) | [Индонезийский](../id/README.md) | [Итальянский](../it/README.md) | [Японский](../ja/README.md) | [Каннада](../kn/README.md) | [Кхмерский](../km/README.md) | [Корейский](../ko/README.md) | [Литовский](../lt/README.md) | [Малайский](../ms/README.md) | [Малаялам](../ml/README.md) | [Маратхи](../mr/README.md) | [Непальский](../ne/README.md) | [Нигерийский пиджин](../pcm/README.md) | [Норвежский](../no/README.md) | [Персидский (Фарси)](../fa/README.md) | [Польский](../pl/README.md) | [Португальский (Бразилия)](../pt-BR/README.md) | [Португальский (Португалия)](../pt-PT/README.md) | [Панджаби (Гурмукхи)](../pa/README.md) | [Румынский](../ro/README.md) | [Русский](./README.md) | [Сербский (Кириллица)](../sr/README.md) | [Словацкий](../sk/README.md) | [Словенский](../sl/README.md) | [Испанский](../es/README.md) | [Суахили](../sw/README.md) | [Шведский](../sv/README.md) | [Тагальский (Филиппинский)](../tl/README.md) | [Тамильский](../ta/README.md) | [Телугу](../te/README.md) | [Тайский](../th/README.md) | [Турецкий](../tr/README.md) | [Украинский](../uk/README.md) | [Урду](../ur/README.md) | [Вьетнамский](../vi/README.md)

> **Предпочитаете клонировать репозиторий локально??**
>
> В этом репозитории содержится более 50 переводов, что значительно увеличивает размер загрузки. Чтобы клонировать репозиторий без переводов, используйте выборочную загрузку:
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
> Так вы получите все необходимое для прохождения курса, значительно ускорив загрузку.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## Участие в проекте

Знаете какой-либо язык и заметили проблему в переводе? [Внесите свой первый вклад без программирования](./CONTRIBUTING.md#your-first-contribution-no-coding-required) поделившись примером или проверив предложенное исправление.

См. [CONTRIBUTING.md](./CONTRIBUTING.md) инструкции по настройке среды разработки, соглашения о стиле кода и рекомендации по созданию запросов на вытягивание.

[![участники проекта co-op-translator](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## Кодекс поведения

В этом проекте принят [Кодекс поведения Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/).
Дополнительную информацию см. в разделе [Часто задаваемые вопросы о Кодексе поведения](https://opensource.microsoft.com/codeofconduct/faq/) или напишите по адресу [opencode@microsoft.com](mailto:opencode@microsoft.com) если у вас есть дополнительные вопросы или комментарии.

## Ответственный ИИ

Microsoft стремится помогать клиентам ответственно использовать наши продукты на основе ИИ, делиться полученными знаниями и выстраивать партнерские отношения, основанные на доверии, с помощью таких инструментов, как заметки о прозрачности и оценки воздействия. Многие из этих ресурсов можно найти на сайте [https://aka.ms/RAI](https://aka.ms/RAI).
Подход Microsoft к ответственному ИИ основан на наших принципах ИИ: справедливости, надежности и безопасности, конфиденциальности и защищенности, инклюзивности, прозрачности и подотчетности.

Крупномасштабные модели для обработки естественного языка, изображений и речи — например, используемые в этом примере — потенциально могут вести себя несправедливо, ненадежно или оскорбительно, причиняя тем самым вред. Ознакомьтесь с [заметкой о прозрачности службы Azure OpenAI](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) чтобы узнать о рисках и ограничениях.

Рекомендуемый способ снижения этих рисков — включить в архитектуру систему безопасности, которая обнаруживает и предотвращает вредоносное поведение. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) обеспечивает независимый уровень защиты, способный обнаруживать вредоносный контент, созданный пользователями или ИИ, в приложениях и службах. Azure AI Content Safety включает API для работы с текстом и изображениями, которые позволяют выявлять вредоносные материалы. Кроме того, у нас есть интерактивная студия Content Safety Studio, в которой можно просматривать, изучать и тестировать примеры кода для обнаружения вредоносного контента в разных модальностях. В следующей [документации по краткому руководству](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) показано, как отправлять запросы в службу.

Еще один аспект, который следует учитывать, — общая производительность приложения. При работе с мультимодальными приложениями и приложениями на основе нескольких моделей под производительностью мы понимаем то, насколько система работает так, как ожидаете вы и ваши пользователи, в том числе не создает ли она вредоносные результаты. Важно оценить производительность приложения в целом с помощью [показателей качества генерации, рисков и безопасности](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

Вы можете оценить приложение ИИ в среде разработки с помощью [SDK prompt flow](https://microsoft.github.io/promptflow/index.html). Для количественной оценки результатов работы генеративного приложения ИИ используйте тестовый набор данных или целевой показатель, а также встроенные оценщики или собственные оценщики на ваш выбор. Чтобы начать оценивать систему с помощью SDK prompt flow, следуйте [краткому руководству](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). После выполнения оценки вы можете [визуализировать результаты в Azure AI Studio](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## Товарные знаки

Этот проект может содержать товарные знаки или логотипы проектов, продуктов или служб. Разрешенное использование товарных знаков или логотипов Microsoft
регулируется и должно соответствовать
[Руководству Microsoft по товарным знакам и бренду](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
Использование товарных знаков или логотипов Microsoft в измененных версиях этого проекта не должно вводить в заблуждение или создавать впечатление о спонсорской поддержке со стороны Microsoft.
Использование любых товарных знаков или логотипов третьих лиц регулируется правилами соответствующих владельцев.

## Получение помощи

Чтобы сообщить о проблеме в проекте, создайте [обращение на GitHub](https://github.com/Azure/co-op-translator/issues). По вопросам создания приложений ИИ обращайтесь в сообщества Microsoft Foundry:

[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Форум разработчиков Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)
# Co-op Translator

Підтримуйте багатомовну документацію GitHub в актуальному стані в міру змін у джерелі.

Co-op Translator виявляє зміни у вихідному вмісті, оновлює застарілі переклади та зберігає посилання й структуру Markdown, блокнотів Jupyter та зображень.

**Використання агента ШІ?** Установіть [навичку Co-op Translator](./docs/agents.md) для перекладу документації репозиторію, синхронізації змінених файлів і перевірки результатів. Використовуйте її, коли для кількох мов, пов’язаних документів або регулярних оновлень потрібен відтворюваний робочий процес.

Перекладайте Markdown і блокноти за допомогою **Azure OpenAI, OpenAI або Anthropic**. Переклад зображень за замовчуванням використовує **GPT-6.1 Terra в Azure OpenAI**. Система зчитує й перекладає текст за один запит, а потім наявний засіб відтворення розміщує його на оригінальному зображенні. [Налаштуйте Terra або виберіть Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Якщо налаштовано облікові дані Document Intelligence, недійсна відповідь Azure OpenAI щодо зображення повторно обробляється для цього зображення та мови з використанням окремих етапів OCR і перекладу тексту.

> [!WARNING]
> **Перехід із версії 0.24.x** — Якщо постачальника зображень не вибрано, завдання з обробки зображень тепер надсилають повне зображення до Azure OpenAI. Перед оновленням налаштуйте розгортання Terra або задайте `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` для окремого OCR. Щоб тимчасово зберегти попереднього постачальника, задайте `azure_computer_vision` явно. Корпорація Microsoft [припинить підтримку Image Analysis 4.0 25 вересня 2028 року](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). На завдання, що обробляють лише текст, це не впливає.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Пакет Python](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![Контейнер: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![Ліцензія: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![Завантажень за місяць](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[Початок роботи](#get-started)** · **[Переглянути реальні репозиторії](#see-co-op-translator-in-real-repositories)** · **[Прочитати документацію](https://azure.github.io/co-op-translator/)**

## Перегляньте результат і спробуйте самі

Перегляньте Co-op Translator у дії в **Посібнику з агентів ШІ для початківців**: одному й тому самому розділі README англійською та корейською мовами.

| Англійська | Корейська |
| --- | --- |
| [![Англійський README: Початок роботи](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![Корейський README: Початок роботи](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[Джерело англійською](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [Переклад корейською](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[Спробуйте невеликий приклад перекладу](./docs/first-translation.md)**: перегляньте попередню версію двох файлів Markdown без облікових даних, перекладіть їх, змініть джерело та перевірте відмінності в перекладі й результати перевірки.

CLI оновлює змінені файли та пропускає незмінені переклади.

**Редагування перекладів вручну?** Коли джерело змінюється, стандартні робочі процеси CLI та Actions повторно перекладають увесь відповідний файл і можуть перезаписати ваш текст. Перевіряйте кожне оновлення перед злиттям. Щоб зберігати прийняті зміни перекладача на рівні блоків Markdown, потрібен необов’язковий [постачальник стану перекладу в Python API](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Python-інтеграції можуть вибрати окреме розгортання [Azure для відновлення Markdown](./docs/api.md#configure-markdown-recovery-models).

## Чому Co-op Translator?

Переклад не завершується, коли модель повертає текст. Документація на рівні репозиторію має залишатися повною, зручною для навігації та синхронізованою після кожної зміни джерела.

| Проблема | Як допомагає Co-op Translator |
| --- | --- |
| Вихідний вміст постійно змінюється | Хеші джерел і метадані з прив’язкою до мови дають змогу виявляти застарілі файли та пропускати незмінені переклади. |
| Довгі документи не вміщуються у відповідь моделі, якій можна довіряти | Markdown розбивається на зручні для обробки фрагменти; для невдалих розділів передбачено повторні спроби та повторне розбиття. |
| Моделі можуть змінювати структуру Markdown або адреси посилань | Перевірки структури й захист на основі синтаксичного аналізу зберігають URL-адреси, код і структуру Markdown. |
| Посилання мають відповідати дереву перекладеного репозиторію | Відносні посилання на Markdown, блокноти, зображення та файли README переписуються для `translations/<lang>/...`. |
| Репозиторій містить не лише прозовий текст | Один робочий процес може обробляти Markdown, блокноти Jupyter, текст на зображеннях і перевірку репозиторію. |

## Перегляньте Co-op Translator у реальних репозиторіях

Co-op Translator використовувався в навчальних репозиторіях Microsoft із відкритим кодом, що поєднують уроки, приклади коду, посилання, блокноти та допоміжні ресурси.

| Репозиторій | Переклади |
| --- | --- |
| [Агенти ШІ для початківців](https://github.com/microsoft/ai-agents-for-beginners) | [Переглянути переклади](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Генеративний ШІ для початківців](https://github.com/microsoft/generative-ai-for-beginners) | [Переглянути переклади](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP для початківців](https://github.com/microsoft/mcp-for-beginners) | [Переглянути переклади](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Перегляньте інші багатомовні навчальні репозиторії Microsoft</summary>

- [LangChain4j для початківців](https://github.com/microsoft/LangChain4j-for-Beginners)
- [AZD для початківців](https://github.com/microsoft/AZD-for-beginners)
- [Edge AI для початківців](https://github.com/microsoft/edgeai-for-beginners)
- [Створення агентів ШІ: від нуля до виробничого середовища](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [Приклад сервера MCP і PostgreSQL — аналіз роздрібних продажів](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [Генеративний ШІ для початківців із .NET](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [Генеративний ШІ для початківців із Java](https://github.com/microsoft/generative-ai-for-beginners-java)
- [Машинне навчання для початківців](https://aka.ms/ml-beginners)
- [Наука про дані для початківців](https://aka.ms/datascience-beginners)
- [ШІ для початківців](https://aka.ms/ai-beginners)
- [Кібербезпека для початківців](https://github.com/microsoft/Security-101)
- [Веброзробка для початківців](https://aka.ms/webdev-beginners)
- [Інтернет речей для початківців](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## Початок роботи

Установіть Co-op Translator і перегляньте роботу, не налаштовуючи облікові дані постачальника:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

Налаштуйте [облікові дані Azure OpenAI, OpenAI або Anthropic](./docs/configuration.md), а потім виконайте переклад і детерміновану перевірку:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Для першого запуску почніть із розділу [Виберіть робочий процес](./docs/workflows.md). У ньому порівнюються локальний переклад, автоматизація Python, GitHub Actions, контейнери та інтеграція з агентами або редакторами.

Для сайтів документації з власною папкою перекладів використовуйте
`translate -r docs --translations-dir i18n -l "ko" -md` для запису в
`docs/i18n/ko/`. Правила шляхів див. у [довідці з CLI](./docs/cli.md#common-examples) .

Для великих пакетів тексту використовуйте `translate -l "ko ja" -md --concurrency 4` для одночасної обробки перекладів до чотирьох файлів/мовами. За замовчуванням використовується одна мова. Докладніше див. у розділі [паралельність обробки тексту](./docs/cli.md#text-concurrency) про область застосування та використання.

Спершу потрібен запит на злиття з перекладом? Дотримуйтеся інструкцій у посібнику [Ваш перший запит на злиття перекладу README](./docs/github-actions.md#your-first-readme-translation-pr): виберіть одну мову, перегляньте роботу, а потім створіть і перевірте переклад README перед злиттям. Налаштовувати службу зображень не потрібно.

## Як це працює

1. **Планування:** сканує репозиторій, нормалізує коди мов і визначає новий або застарілий вихідний вміст.
2. **Переклад:** обробляє Markdown, клітинки блокнотів і текст на зображеннях за допомогою налаштованих постачальників. Агенти вузла MCP можуть перекладати фрагменти Markdown і блокнотів.
3. **Збереження структури:** захищає код і адреси URL, а потім переписує відносні шляхи відповідно до дерева перекладеного репозиторію.
4. **Відстеження та перевірка:** зберігає метадані з прив’язкою до мови, щоб під час наступних запусків пропускати незмінені файли та повідомляти про відсутні, застарілі або структурно неповні переклади.

Перекладений вміст залишається в репозиторії, де його можна перевіряти, версіонувати й оновлювати разом із джерелом.

Для вихідних файлів і клітинок блокнотів тепер використовуються SHA-256. Після оновлення старі метадані MD5 одноразово позначають переклади як застарілі. Перегляньте файли, яких це стосується, за допомогою `translate -l "ko" -md --dry-run` перед запуском платного пакета перекладу.

Метадані з прив’язкою до мови відстежують актуальність перекладу; докладніше про [керування перекладами як версіонованими програмними артефактами](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## Виберіть інтерфейс

| Інтерфейс | Найкраще підходить для | Посібник |
| --- | --- | --- |
| CLI | Роботи з локальним репозиторієм і сценаріїв | [Довідка з CLI](./docs/cli.md) |
| Python API | Застосунків і власної автоматизації | [Python API](./docs/api.md) |
| Сервер MCP | Робочих процесів з агентами й редакторами, зокрема перекладу Markdown і фрагментів блокнотів агентом вузла | [Сервер MCP](./docs/mcp.md) |
| GitHub Actions | Перекладу репозиторію в CI | [GitHub Actions](./docs/github-actions.md) |
| Контейнер | Ізольованих або відтворюваних запусків CLI | [Швидкий запуск](#container) |

### Контейнер

Швидкий запуск контейнера в Bash або Zsh:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

Швидкий запуск контейнера в PowerShell:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Рекомендовано Microsoft

- **Серія Microsoft «Майбутнє ШІ»:** [Відкрийте можливості глобальної співпраці з Co-op Translator: автоматизуйте переклад Markdown і зображень за допомогою Azure AI Foundry](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Відкрити на сайті Microsoft:** [Розширення багатомовної доступності за допомогою Co-op Translator: приклад використання Phi-3 Cookbook](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [Майстерність багатомовності: знайомство з Co-op Translator і Azure](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Відкрити на сайті Microsoft: Co-op Translator і Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## Практичні приклади та докладний розбір інженерних рішень

### Практичні приклади

- [Автоматизація перекладу Markdown і зображень за допомогою Co-op Translator: приклад Phi-3 Cookbook](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [Переклад навчальних програм «ШІ та машинне навчання для початківців» менш ніж за день](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### Докладний розбір інженерних рішень

- [Переосмислення перекладу документації: переклади як версіоновані програмні ресурси](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [Виправлення пошкодженого Markdown у перекладі ШІ: посилення виробничого конвеєра](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## Документація

- [Сайт документації](https://azure.github.io/co-op-translator/)
- [Виберіть робочий процес](./docs/workflows.md)
- [Налаштування](./docs/configuration.md)
- [Налаштування Azure AI](./docs/azure-ai-setup.md)
- [Довідка з CLI](./docs/cli.md)
- [Python API](./docs/api.md)
- [Сервер MCP](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [Шаблон мов README](./docs/readme-languages-template.md)
- [Підтримувані мови](./docs/supported-languages.md)
- [Виправлення неполадок](./docs/troubleshooting.md)

### Посібник для продуктів Microsoft

> [!NOTE]
> Лише для супроводжувачів репозиторіїв Microsoft «For Beginners».

- [Оновлення списку «Інші курси»](./docs/microsoft-beginners.md)

## Підтримувані мови та клонування

Co-op Translator підтримує понад 50 кодів мов і регіонів. Розгорніть цей розділ, щоб переглянути перекладені файли README та дізнатися, як клонувати репозиторій без ресурсів перекладу.

<details>
<summary>Переглянути підтримувані мови та інструкції щодо часткового отримання файлів</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Арабська](../ar/README.md) | [Бенгальська](../bn/README.md) | [Болгарська](../bg/README.md) | [Бірманська (М'янма)](../my/README.md) | [Китайська (Спрощена)](../zh-CN/README.md) | [Китайська (Традиційна, Гонконг)](../zh-HK/README.md) | [Китайська (Традиційна, Макао)](../zh-MO/README.md) | [Китайська (Традиційна, Тайвань)](../zh-TW/README.md) | [Хорватська](../hr/README.md) | [Чеська](../cs/README.md) | [Данська](../da/README.md) | [Нідерландська](../nl/README.md) | [Естонська](../et/README.md) | [Фінська](../fi/README.md) | [Французька](../fr/README.md) | [Німецька](../de/README.md) | [Грецька](../el/README.md) | [Іврит](../he/README.md) | [Гінді](../hi/README.md) | [Угорська](../hu/README.md) | [Індонезійська](../id/README.md) | [Італійська](../it/README.md) | [Японська](../ja/README.md) | [Каннада](../kn/README.md) | [Кхмерська](../km/README.md) | [Корейська](../ko/README.md) | [Литовська](../lt/README.md) | [Малайська](../ms/README.md) | [Малаялам](../ml/README.md) | [Маратхі](../mr/README.md) | [Непальська](../ne/README.md) | [Нігерійський піджин](../pcm/README.md) | [Норвезька](../no/README.md) | [Перська (Фарсі)](../fa/README.md) | [Польська](../pl/README.md) | [Португальська (Бразилія)](../pt-BR/README.md) | [Португальська (Португалія)](../pt-PT/README.md) | [Панджабі (Гурмукхі)](../pa/README.md) | [Румунська](../ro/README.md) | [Російська](../ru/README.md) | [Сербська (Кирилиця)](../sr/README.md) | [Словацька](../sk/README.md) | [Словенська](../sl/README.md) | [Іспанська](../es/README.md) | [Суахілі](../sw/README.md) | [Шведська](../sv/README.md) | [Тагальська (Філіппінська)](../tl/README.md) | [Тамільська](../ta/README.md) | [Телугу](../te/README.md) | [Тайська](../th/README.md) | [Турецька](../tr/README.md) | [Українська](./README.md) | [Урду](../ur/README.md) | [В'єтнамська](../vi/README.md)

> **Бажаєте клонувати локально??**
>
> У цьому репозиторії є переклади більш ніж 50 мовами, що значно збільшує розмір завантаження. Щоб клонувати репозиторій без перекладів, скористайтеся розрідженим отриманням:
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
> Так ви отримаєте все необхідне для проходження курсу й значно швидше завантажите файли.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## Участь у проєкті

Знаєте іншу мову й помітили проблему в перекладі? [Зробіть свій перший внесок без програмування](./CONTRIBUTING.md#your-first-contribution-no-coding-required) — поділіться прикладом або перевірте запропоноване виправлення.

Дивіться [CONTRIBUTING.md](./CONTRIBUTING.md) щоб дізнатися про налаштування середовища розробки, правила написання коду та рекомендації щодо запитів на злиття.

[![учасники co-op-translator](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## Кодекс поведінки

Цей проєкт дотримується [Кодексу поведінки Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/).
Докладніше дивіться в [розділі поширених запитань про Кодекс поведінки](https://opensource.microsoft.com/codeofconduct/faq/) або звертайтеся за адресою [opencode@microsoft.com](mailto:opencode@microsoft.com) якщо у вас є додаткові запитання чи коментарі.

## Відповідальний ШІ

Корпорація Microsoft прагне допомагати клієнтам відповідально використовувати продукти ШІ, ділитися отриманими знаннями та будувати партнерські відносини на основі довіри за допомогою таких інструментів, як примітки про прозорість і оцінювання впливу. Багато з цих ресурсів можна знайти за адресою [https://aka.ms/RAI](https://aka.ms/RAI).
Підхід Microsoft до відповідального ШІ ґрунтується на принципах справедливості, надійності й безпеки, конфіденційності й захищеності, інклюзивності, прозорості та підзвітності.

Масштабні моделі обробки природної мови, зображень і мовлення — як ті, що використовуються в цьому прикладі, — потенційно можуть поводитися несправедливо, ненадійно або образливо, завдаючи шкоди. Ознайомтеся з [приміткою про прозорість служби Azure OpenAI](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) щоб дізнатися про ризики та обмеження.

Рекомендований спосіб зменшити ці ризики — додати до архітектури систему безпеки, яка може виявляти й запобігати шкідливій поведінці. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) забезпечує незалежний рівень захисту, здатний виявляти шкідливий контент, створений користувачами й ШІ, у програмах і службах. Azure AI Content Safety містить API для тексту й зображень, які дають змогу виявляти шкідливі матеріали. Також доступна інтерактивна студія Content Safety Studio, де можна переглядати, досліджувати й випробовувати приклади коду для виявлення шкідливого контенту в різних модальностях. Наведена нижче [документація для швидкого початку роботи](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) допоможе надсилати запити до служби.

Також слід ураховувати загальну продуктивність програми. Для мультимодальних програм і програм із кількома моделями продуктивність означає, що система працює так, як очікуєте ви та ваші користувачі, зокрема не генерує шкідливих результатів. Важливо оцінювати продуктивність програми загалом за допомогою [показників якості генерації, ризиків і безпеки](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

Оцінити програму ШІ в середовищі розробки можна за допомогою [SDK prompt flow](https://microsoft.github.io/promptflow/index.html). Маючи тестовий набір даних або цільовий показник, можна кількісно оцінити результати генерації вашої програми генеративного ШІ за допомогою вбудованих оцінювачів або власних оцінювачів на ваш вибір. Щоб розпочати оцінювання системи за допомогою SDK prompt flow, дотримуйтеся [короткого посібника](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). Після виконання оцінювання ви можете [візуалізувати результати в Azure AI Studio](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## Торговельні марки

Цей проєкт може містити торговельні марки або логотипи проєктів, продуктів чи служб. Дозволене використання торговельних марок або логотипів Microsoft
має відповідати вимогам
[Правил Microsoft щодо торговельних марок і бренду](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
Використання торговельних марок або логотипів Microsoft у змінених версіях цього проєкту не повинно викликати плутанину чи створювати враження, що Microsoft підтримує проєкт.
Використання торговельних марок або логотипів третіх сторін регулюється політикою відповідних третіх сторін.

## Допомога

Якщо виникла проблема з проєктом, створіть [звернення на GitHub](https://github.com/Azure/co-op-translator/issues). Із запитаннями про створення програм ШІ звертайтеся до спільноти Microsoft Foundry:

[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Форум розробників Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)
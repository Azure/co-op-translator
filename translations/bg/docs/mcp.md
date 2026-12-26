# MCP сървър

Co-op Translator включва сървър на Model Context Protocol за агенти, редактори и клиенти, съвместими с MCP.

При стандартната локална настройка потребителите не поддържат отделен сървър, работещ ръчно. Те конфигурират своя MCP клиент, а клиентът стартира `co-op-translator-mcp` автоматично чрез `stdio` когато се нуждае от инструментите на Co-op Translator.

Ако се колебаете между CLI, Python API и MCP, започнете с [Изберете работния процес](workflows.md).

Използвайте MCP, когато агент или редактор трябва да извиква Co-op Translator директно:

| Цел на потребителя | Инструменти на MCP |
| --- | --- |
| Превод на един Markdown документ, бележник или изображение | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| Превод на съдържание от Markdown или бележник с помощта на модел на хост агента | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Пренаписване на връзките в преведен Markdown или бележник след избиране на пътя за изход | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Превод на цяло хранилище като с CLI | `run_translation`, `translate_project` |
| Преглед на преведения резултат без идентификационни данни за LLM | `run_review` |
| Преглед на възможностите и състоянието на средата | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

MCP сървърът обвива същия публичен Python API, описан в [Python API](api.md). Инструментите, базирани на доставчик, използват същите конфигурирани доставчици като CLI и Python API. Инструментите с помощта на агент подготвят фрагменти за превод от MCP хост агента, а след това използват Co-op Translator, за да възстановят окончателния Markdown или бележник.

## Стъпка 1: Инсталирайте и конфигурирайте Co-op Translator

Инсталирайте Co-op Translator в средата на Python, която ще използва вашият MCP клиент:

```bash
pip install co-op-translator
```

За локална разработка от това хранилище инсталирайте пакета в режим за редактиране:

```bash
pip install -e .
```

Изберете режима на превод, който ще използва вашият MCP клиент:

| Режим | Използвайте за | Идентификационни данни |
| --- | --- | --- |
| Базиран на доставчик | Co-op Translator извиква `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`или `run_translation`. | За превод са необходими Azure OpenAI, OpenAI или Anthropic. За превод на изображения е необходим и доставчик на изображения. |
| С помощта на агент | MCP хост агентът превежда фрагментите, върнати от `start_markdown_agent_translation` или `start_notebook_agent_translation`. | За фрагменти от Markdown или бележник не са необходими идентификационни данни за доставчик на LLM от Co-op Translator. Преводът на изображения все още не се поддържа в режим с помощта на агент. |

Ако започвате с превод на Markdown или бележник в агент като Codex или Claude Code, започнете с режима с помощта на агент. Използвайте режима, базиран на доставчик, когато искате Co-op Translator да извиква сам конфигурираните от вас доставчици, когато превеждате изображения или когато извършвате превод на ниво хранилище като с CLI.

Конфигурирайте един доставчик за работните процеси, базирани на доставчик:

```bash
# Azure OpenAI
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# Or OpenAI
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"

# Or Anthropic
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

За изображения по подразбиране се използва [GPT-6.1 Terra в Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). За да използвате отделен OCR, конфигурирайте Document Intelligence Read, както следва.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! бележка
    Режимът с помощта на агент понастоящем поддържа Markdown и Markdown клетките на бележници. За превод на изображения все още се използва конвейерът за изображения, базиран на доставчик, с избрания доставчик на изображения.

## Стъпка 2: Конфигурирайте MCP клиента си

За обичайната локална `stdio` настройка добавете Co-op Translator към конфигурацията на MCP клиента си. Клиентът ще стартира и спира процеса автоматично.

Конфигурация на инсталирания пакет:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "co-op-translator-mcp",
      "args": []
    }
  }
}
```

Конфигурация на изходното хранилище в Windows:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "C:\\Users\\you\\dev\\co-op-translator\\.venv\\Scripts\\python.exe",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "C:\\Users\\you\\dev\\co-op-translator"
    }
  }
}
```

Конфигурация на изходното хранилище в macOS или Linux:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "/Users/you/dev/co-op-translator/.venv/bin/python",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "/Users/you/dev/co-op-translator"
    }
  }
}
```

След промяна на конфигурацията на MCP клиента рестартирайте или презаредете клиента, за да може да открие новия сървър.

## Стъпка 3: Проверете сървъра в клиента

Помолете MCP клиента да покаже наличните инструменти или първо извикайте някой от помощните инструменти само за четене:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

Полезни първоначални проверки:

| Инструмент | Какво да проверите |
| --- | --- |
| `get_api_overview` | Потвърждава, че сървърът е достъпен, и показва наличните работни процеси. |
| `list_supported_languages` | Потвърждава, че езиковите данни в пакета могат да бъдат заредени. |
| `get_configuration_status` | Потвърждава наличността на доставчиците на LLM и Vision, без да разкрива тайни стойности. |

## Стъпка 4: Изберете работен процес

### Превод на отделни файлове или документи

Използвайте инструментите за съдържание, базирани на доставчик, когато MCP клиентът вече разполага със съдържанието на документа или пътя до изображението и Co-op Translator трябва да извика конфигурираните доставчици на превод.

За Markdown:

1. Извикайте `translate_markdown_content` с `document`, `language_code`, а по желание и `source_path`.
2. Ако преведеният резултат ще бъде записан в структурата на изхода на Co-op Translator, извикайте `rewrite_markdown_paths`.
3. Нека клиентът запише или върне окончателния `content`.

За бележници:

1. Извикайте `translate_notebook_content` с JSON на бележника и `language_code`.
2. Извикайте `rewrite_notebook_paths` ако връзките в преведения бележник трябва да бъдат променени спрямо целевия път.
3. Запишете или върнете окончателния JSON на бележника.

За изображения:

1. Извикайте `translate_image_content` с `image_path`, `language_code`, а по желание и `root_dir` или `fast_mode`.
2. Прочетете върнатия `data_base64` и `mime_type`.
3. Ако е зададен `output_path` преведеното изображение се записва и на този път.

Инструментите за съдържание не извършват откриване на проекти, актуализиране на метаданни, добавяне на откази от отговорност или автоматично пренаписване на пътища. Ако искате хост агентът да превежда фрагменти от Markdown или бележник без идентификационни данни за доставчик на LLM от Co-op Translator, използвайте описания по-долу работен процес с помощта на агент.

### Превод с модел на хост агента

Използвайте инструменти с помощта на агент, когато искате MCP хост агентът, например асистент за програмиране, да създаде преведения текст, вместо да конфигурирате доставчик на LLM за Co-op Translator.

В MCP клиент с чат обикновено не е необходимо сами да въвеждате JSON за инструмента. Помолете агента да използва работния процес с помощта на агент:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

За бележници използвайте същия подход:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

Ако MCP клиентът ви поддържа подкани на сървъра, използвайте `agent_assisted_markdown_translation_prompt` за да накарате клиента да зареди същите инструкции за работния процес.

За Markdown:

1. Извикайте `start_markdown_agent_translation` с `document`, `language_code`, а по желание и `source_path`.
2. Преведете всеки върнат фрагмент в хост агента, като следвате инструкциите за фрагмента `prompt`.
3. Извикайте `finish_markdown_agent_translation` с оригиналния `job` и преведените фрагменти, като използвате `chunk_id` и `translated_text`.
4. Ако съдържанието ще бъде записано на целевия път за превод, извикайте `rewrite_markdown_paths`.

За бележници:

1. Извикайте `start_notebook_agent_translation` с JSON на бележника и `language_code`.
2. Преведете всеки върнат фрагмент в хост агента.
3. Извикайте `finish_notebook_agent_translation` с оригиналния `job` и преведените фрагменти.
4. Извикайте `rewrite_notebook_paths` ако връзките в преведения бележник трябва да бъдат променени спрямо целевия път.

Инструментите с помощта на агент не извикват конфигурирания доставчик на LLM от Co-op Translator. Хост агентът отговаря за превода на върнатите фрагменти. Co-op Translator обработва разделянето на Markdown на фрагменти, запазването на заместителите, възстановяването на frontmatter, подмяната на клетките в бележника и нормализирането след превода.

### Превод на цяло хранилище

Използвайте `run_translation` когато потребителят иска Co-op Translator да работи като `translate` CLI.

Преводът на хранилище по подразбиране използва `dry_run=true` така че агентът да може да провери обхвата, преди да бъдат променени файлове:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

Резултатът `run_translation` включва масив `events` събития за напредъка с версии. MCP клиентите трябва да използват полета като
`co-op.translation.event.v1` за
и `type`, `stage_key`, `completed`, `total`, вместо да `current_path` анализират прихванат текст от конзолата. Подайте
за да запишете тези събития и `json_events_path` във файл NDJSON.
За да разреши записването, извикващият трябва да зададе и двете стойности

и `dry_run=false` се предоставя като псевдоним за съвместимост за `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` Преглед на преведения резултат `run_translation`.

### Използвайте

за детерминистични проверки, които не изискват идентификационни данни за LLM или Vision: `run_review` бележка „Бета“

!!! MCP предоставя бета версията на
    API. Безопасно е да се използва в работни процеси за преглед само за четене, но проверките при преглед и схемите за проблеми може да се променят. `run_review` Резултатът включва прихванатия текст и структурирано резюме от прегледа, когато е налично.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

Ръчно стартиране на сървъра

## Ръчното стартиране се използва най-вече за отстраняване на грешки или при транспортни механизми, които работят като дългосрочно активни сървъри.

Отстраняване на грешки в стандартния stdio сървър:

Стартиране от изходно хранилище:

```bash
co-op-translator-mcp
```

Стартиране на дългосрочно активен HTTP или SSE сървър:

```bash
python -m co_op_translator.mcp.server
```

За локални интеграции с редактори и агенти предпочитайте конфигурацията

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

на клиента от стъпка 2. `stdio` Инструменти

## Инструмент

| Предназначение | Записва файлове | Превежда низ Markdown. |
| --- | --- | --- |
| `translate_markdown_content` | Не | Превежда Markdown клетките в JSON на бележника. |
| `translate_notebook_content` | Не | Превежда текст в едно изображение и връща данните на изображението в base64. |
| `translate_image_content` | По избор, само ако е зададен | е зададен `output_path` Подготвя Markdown фрагменти за превод от хост агента без идентификационни данни за LLM от Co-op Translator. |
| `start_markdown_agent_translation` | Не | Възстановява Markdown от фрагментите, преведени от хост агента. |
| `finish_markdown_agent_translation` | Не | Подготвя фрагменти от Markdown клетките на бележника за превод от хост агента. |
| `start_notebook_agent_translation` | Не | Възстановява JSON на бележника от фрагментите, преведени от хост агента. |
| `finish_notebook_agent_translation` | Не | Пренаписва пътищата в основното съдържание на Markdown и във frontmatter за целевия превод. |
| `rewrite_markdown_paths` | Не | Пренаписва пътищата в Markdown клетките на бележника. |
| `rewrite_notebook_paths` | Не | Извършва превод на ниво проект като с CLI. |
| `run_translation` | Да, когато са зададени | и `dry_run=false` Псевдоним за съвместимост за `confirm_write=true` |
| `translate_project` | Да, когато са зададени `run_translation`. | и `dry_run=false` Изпълнява детерминистични проверки за преглед. `confirm_write=true` |
| `run_review` | Не | Отчита конфигурираните доставчици на LLM и Vision, без да разкрива тайни. |
| `get_configuration_status` | Не | Извежда списък с поддържаните кодове на целеви езици. |
| `list_supported_languages` | Не | Описва наличните работни процеси и инструменти на MCP. |
| `get_api_overview` | Не | Ресурси |

## URI на ресурса

| Предназначение | JSON обобщение на работните процеси и инструментите. |
| --- | --- |
| `co-op://api` | JSON списък с поддържаните кодове на езици. |
| `co-op://supported-languages` | JSON обобщение на наличността на доставчиците без тайни. |
| `co-op://configuration` | Подкани |

## Подкана

| Предназначение | Насочва MCP клиента при превода на съдържание и незадължителното пренаписване на пътища. |
| --- | --- |
| `translate_markdown_document_prompt` | Насочва MCP клиента при превода на Markdown от хост агента без идентификационни данни за доставчик на LLM от Co-op Translator. |
| `agent_assisted_markdown_translation_prompt` | Насочва MCP клиента при превод на хранилище с първоначално пробно изпълнение. |
| `translate_repository_prompt` | Примери за копиране и поставяне |

## Превод на Markdown съдържание:

Пренаписване на връзки в преведен Markdown:

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Hello\n\nWelcome to the course.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

Превод на Markdown с модела на хост агента:

```json
{
  "tool": "rewrite_markdown_paths",
  "arguments": {
    "content": "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
    "source_path": "docs/guide.md",
    "target_path": "translations/ko/docs/guide.md",
    "policy": {
      "language_code": "ko",
      "root_dir": ".",
      "translations_dir": "translations",
      "translated_images_dir": "translated_images",
      "translation_types": ["markdown", "images"]
    }
  }
}
```

След като хост агентът преведе всеки върнат фрагмент, завършете задачата с целия обект

```json
{
  "tool": "start_markdown_agent_translation",
  "arguments": {
    "document": "# Hello\n\nUse `pip install` to get started.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

върнат от `job` Предварителен преглед на превода на хранилище: `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

Отстраняване на неизправности

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": "ko",
    "root_dir": ".",
    "markdown": true,
    "dry_run": true
  }
}
```

## Проблем

| Какво да опитате | MCP клиентът не може да намери |
| --- | --- |
| Използвайте абсолютния път до изпълнимия файл на Python и конфигурацията `co-op-translator-mcp`. | за изходното хранилище. `["-m", "co_op_translator.mcp.server"]` Сървърът е в списъка, но преводът е неуспешен. |
| Извикайте | и потвърдете, че има наличен доставчик на LLM. `get_configuration_status` Искате да превеждате Markdown или бележници без идентификационни данни за доставчик. |
| Използвайте | или съответните инструменти за бележници, така че хост агентът да превежда фрагментите. `start_markdown_agent_translation` / `finish_markdown_agent_translation` Преводът на изображения е неуспешен. |
| Проверете идентификационните данни за избрания доставчик на изображения и извикайте | Преводът на хранилище не записва файлове. `get_configuration_status`. |
| Задайте | и `dry_run=false` само след изрично одобрение от потребителя. `confirm_write=true` Промените в конфигурацията на клиента не се отразяват. |
| Рестартирайте или презаредете MCP клиента. | Бележки за безопасността |

## Извикванията на инструменти на MCP се управляват от модела в хост приложението, затова преводът на хранилище по подразбиране е пробно изпълнение.

- Извикванията на инструменти на MCP се управляват от модела в хост приложението, затова преводът на хранилище по подразбиране е пробно изпълнение.
- Пълният превод на хранилището може да създаде, актуализира или премахне много файлове. Изисквайте изрично одобрение от потребителя, преди да зададете `confirm_write=true`.
- Инструментът за състоянието на конфигурацията никога не връща API ключове, крайни точки или други секретни стойности.
- Преводът на изображения връща данни за изображения в base64. Големите изображения могат да доведат до големи отговори от инструмента.
- Инструментите с помощ от агент изпращат изходни фрагменти и подкани към хоста на MCP. Използвайте ги само със съдържание, което потребителят няма нищо против да изпрати към модела на агента на този хост.
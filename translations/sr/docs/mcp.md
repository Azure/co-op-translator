# MCP сервер

Co-op Translator укључује сервер Model Context Protocol за агенте, уређиваче и клијенте компатибилне са MCP-ом.

У подразумеваном локалном подешавању корисници не морају ручно да покрећу посебан сервер. Они конфигуришу свој MCP клијент, а клијент покреће `co-op-translator-mcp` аутоматски преко `stdio` када су му потребне алатке Co-op Translator-а.

Ако бирате између CLI-ја, Python API-ја и MCP-а, почните од одељка [Изаберите ток рада](workflows.md).

Користите MCP када агент или уређивач треба директно да позове Co-op Translator:

| Циљ корисника | MCP алатке |
| --- | --- |
| Преведите један Markdown документ, бележницу или слику | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| Преведите Markdown или садржај бележнице помоћу модела агента хоста | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Препишите везе у преведеном Markdown-у или бележници након избора излазне путање | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Преведите читаво складиште као помоћу CLI-ја | `run_translation`, `translate_project` |
| Прегледајте преведени излаз без LLM акредитива | `run_review` |
| Прегледајте могућности и стање окружења | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

MCP сервер обједињује исти јавни Python API документован у одељку [Python API](api.md). Алати који користе добављаче користе исте конфигурисане добављаче као CLI и Python API. Алати уз помоћ агента припремају делове за превођење помоћу MCP агента хоста, а затим користе Co-op Translator за реконструкцију коначног Markdown-а или бележнице.

## 1. корак: инсталирајте и конфигуришите Co-op Translator

Инсталирајте Co-op Translator у Python окружење које ће користити ваш MCP клијент:

```bash
pip install co-op-translator
```

За локални развој из овог складишта, инсталирајте пакет у режиму за уређивање:

```bash
pip install -e .
```

Изаберите режим превођења који ће користити ваш MCP клијент:

| Режим | Користите за | Акредитиви |
| --- | --- | --- |
| Уз подршку добављача | Co-op Translator позива `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, или `run_translation`. | За превођење су потребни Azure OpenAI, OpenAI или Anthropic. За превођење слика потребан је и добављач слика. |
| Уз помоћ агента | MCP агент хоста преводи делове које враћа `start_markdown_agent_translation` или `start_notebook_agent_translation`. | За Markdown или делове бележнице нису потребни акредитиви добављача LLM-а у Co-op Translator-у. Превођење слика још није подржано у режиму уз помоћ агента. |

Ако тек почињете да преводите Markdown или бележнице унутар агента као што су Codex или Claude Code, почните са режимом уз помоћ агента. Користите режим уз подршку добављача када желите да сам Co-op Translator позива конфигурисане добављаче, када преводите слике или када извршавате превођење на нивоу складишта као помоћу CLI-ја.

Конфигуришите једног добављача за токове рада уз подршку добављача:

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

За слике је подразумевано подешен [GPT-6.1 Terra на Azure OpenAI-ју](azure-ai-setup.md#translate-images-with-azure-openai). Да бисте уместо тога користили засебан OCR, конфигуришите Document Intelligence Read на следећи начин.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! напомена
    Режим уз помоћ агента тренутно подржава Markdown и Markdown ћелије бележнице. За превођење слика и даље се користи процес превођења слика уз подршку добављача, са изабраним добављачем слика.

## 2. корак: конфигуришите MCP клијент

За уобичајено локално `stdio` подешавање, додајте Co-op Translator у конфигурацију MCP клијента. Клијент ће аутоматски покретати и заустављати процес.

Конфигурација инсталираног пакета:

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

Конфигурација преузетог изворног кода у оперативном систему Windows:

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

Конфигурација преузетог изворног кода у оперативном систему macOS или Linux:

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

Након измене конфигурације MCP клијента, поново покрените или учитајте клијент да би открио нови сервер.

## 3. корак: проверите сервер у клијенту

Затражите од MCP клијента да наведе доступне алатке или прво позовите једну од помоћних функција само за читање:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

Корисне почетне провере:

| Алатка | Шта проверити |
| --- | --- |
| `get_api_overview` | Потврђује да је сервер доступан и приказује доступне токове рада. |
| `list_supported_languages` | Потврђује да се подаци о језицима из пакета могу учитати. |
| `get_configuration_status` | Потврђује доступност LLM и Vision добављача без откривања тајних вредности. |

## 4. корак: изаберите ток рада

### Преведите појединачне датотеке или документе

Користите алатке за садржај уз подршку добављача када MCP клијент већ има садржај документа или путању до слике, а желите да Co-op Translator позива конфигурисане добављаче превођења.

За Markdown:

1. Позовите `translate_markdown_content` са `document`, `language_code`, а опционо и `source_path`.
2. Ако ће преведени резултат бити уписан у излазни распоред Co-op Translator-а, позовите `rewrite_markdown_paths`.
3. Нека клијент упише или врати коначни `content`.

За бележнице:

1. Позовите `translate_notebook_content` са JSON-ом бележнице и `language_code`.
2. Позовите `rewrite_notebook_paths` ако је потребно прилагодити везе у преведеној бележници за циљну путању.
3. Упишите или вратите коначни JSON бележнице.

За слике:

1. Позовите `translate_image_content` са `image_path`, `language_code`, и опционо `root_dir` или `fast_mode`.
2. Прочитајте враћени `data_base64` и `mime_type`.
3. Ако је наведен `output_path` , преведена слика се такође чува на тој путањи.

Алатке за садржај не обављају откривање пројеката, ажурирање метаподатака, додавање одрицања одговорности нити аутоматско преписивање путања. Ако желите да агент хоста преводи делове Markdown-а или бележнице без акредитива добављача LLM-а у Co-op Translator-у, користите ток рада уз помоћ агента у наставку.

### Превод помоћу модела агента хоста

Користите алатке уз помоћ агента када желите да MCP агент хоста, као што је помоћник за програмирање, направи преведени текст уместо да конфигуришете добављача LLM-а за Co-op Translator.

У MCP клијенту заснованом на ћаскању обично не морате сами да пишете JSON за алатку. Затражите од агента да користи ток рада уз помоћ агента:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

За бележнице користите исти образац:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

Ако ваш MCP клијент подржава упите сервера, користите `agent_assisted_markdown_translation_prompt` да би клијент учитао иста упутства за ток рада.

За Markdown:

1. Позовите `start_markdown_agent_translation` са `document`, `language_code`, а опционо и `source_path`.
2. Преведите сваки враћени део у MCP агенту хоста пратећи упутства за део `prompt`.
3. Позовите `finish_markdown_agent_translation` са оригиналним `job` и преведеним деловима помоћу `chunk_id` и `translated_text`.
4. Ако ће садржај бити уписан на циљну путању за превод, позовите `rewrite_markdown_paths`.

За бележнице:

1. Позовите `start_notebook_agent_translation` са JSON-ом бележнице и `language_code`.
2. Преведите сваки враћени део у MCP агенту хоста.
3. Позовите `finish_notebook_agent_translation` са оригиналним `job` и преведеним деловима.
4. Позовите `rewrite_notebook_paths` ако је потребно прилагодити путању за преведене везе у бележници.

Алатке уз помоћ агента не позивају конфигурисаног добављача LLM-а из Co-op Translator-а. За превођење враћених делова задужен је агент хоста. Co-op Translator обрађује сегментацију Markdown-а, очување резервисаних места, реконструкцију frontmatter-а, замену ћелија бележнице и нормализацију након превођења.

### Преведите читаво складиште

Користите `run_translation` када корисник жели да се Co-op Translator понаша као `translate` CLI.

Превођење складишта подразумевано користи `dry_run=true` како би агент могао да прегледа обим пре измене датотека:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

Резултат `run_translation` садржи низ `events` догађаја напретка са верзијама. MCP клијенти треба да користе поља као што су
`co-op.translation.event.v1` а не
да рашчлањују ухваћени текст конзоле. Проследите `type`, `stage_key`, `completed`, `total`, и `current_path` уместо тога
да бисте те догађаје записали и `json_events_path` у NDJSON датотеку.
Да би се омогућило уписивање, позивалац мора да постави оба

и `dry_run=false` доступан је као псеудоним ради компатибилности за `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` Прегледајте преведени излаз `run_translation`.

### Користите

за детерминистичке провере за које нису потребни акредитиви LLM-а или Vision-а: `run_review` напомена „Бета“

!!! MCP излаже бета
    API. Безбедан је за токове рада прегледа само за читање, али провере прегледа и шеме проблема могу да се мењају. `run_review` Резултат садржи ухваћени текстуални излаз и структурирани сажетак прегледа када је доступан.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

Ручно покретање сервера

## Ручно покретање је углавном намењено отклањању грешака или транспортима који раде као дуготрајни сервери.

Отклоните грешке подразумеваног stdio сервера:

Покрените из преузетог изворног кода:

```bash
co-op-translator-mcp
```

Покрените дуготрајни HTTP или SSE сервер:

```bash
python -m co_op_translator.mcp.server
```

За локалне интеграције уређивача и агената, предност дајте конфигурацији

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

којом управља клијент, из 2. корака. `stdio` Алатке

## Алатка

| Намена | Уписује датотеке | Преводи Markdown ниску. |
| --- | --- | --- |
| `translate_markdown_content` | Не | Преводи Markdown ћелије у JSON-у бележнице. |
| `translate_notebook_content` | Не | Преводи текст на једној слици и враћа податке слике у формату base64. |
| `translate_image_content` | Опционо, само када је | наведен `output_path` Припрема Markdown делове за превођење помоћу агента хоста, без акредитива LLM-а у Co-op Translator-у. |
| `start_markdown_agent_translation` | Не | Реконструише Markdown од делова које је превео агент хоста. |
| `finish_markdown_agent_translation` | Не | Припрема делове Markdown ћелија бележнице за превођење помоћу агента хоста. |
| `start_notebook_agent_translation` | Не | Реконструише JSON бележнице од делова које је превео агент хоста. |
| `finish_notebook_agent_translation` | Не | Преписује путање у телу Markdown документа и frontmatter-у за циљну путању превода. |
| `rewrite_markdown_paths` | Не | Преписује путање унутар Markdown ћелија бележнице. |
| `rewrite_notebook_paths` | Не | Покреће превођење на нивоу пројекта као помоћу CLI-ја. |
| `run_translation` | Да, када су | и `dry_run=false` Псеудоним ради компатибилности за `confirm_write=true` |
| `translate_project` | Да, када су `run_translation`. | и `dry_run=false` Покреће детерминистичке провере прегледа. `confirm_write=true` |
| `run_review` | Не | Приказује конфигурисане LLM и Vision добављаче без откривања тајни. |
| `get_configuration_status` | Не | Наводи подржане кодове циљних језика. |
| `list_supported_languages` | Не | Описује доступне MCP токове рада и алатке. |
| `get_api_overview` | Не | Ресурси |

## URI ресурса

| Намена | JSON преглед токова рада и алатки. |
| --- | --- |
| `co-op://api` | JSON листа подржаних кодова језика. |
| `co-op://supported-languages` | JSON сажетак доступности добављача без тајни. |
| `co-op://configuration` | Упити |

## Упит

| Намена | Води MCP клијента кроз превођење садржаја и опционо преписивање путања. |
| --- | --- |
| `translate_markdown_document_prompt` | Води MCP клијента кроз превођење Markdown-а помоћу агента хоста, без акредитива добављача LLM-а у Co-op Translator-у. |
| `agent_assisted_markdown_translation_prompt` | Води MCP клијента кроз превођење складишта са пробним покретањем као првим кораком. |
| `translate_repository_prompt` | Примери за копирање и лепљење |

## Преведите Markdown садржај:

Препишите везе у преведеном Markdown-у:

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

Преведите Markdown помоћу модела агента хоста:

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

Када агент хоста преведе сваки враћени део, довршите задатак помоћу целог објекта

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

који је вратио `job` Прегледајте превођење складишта: `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

Решавање проблема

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

| Шта покушати | MCP клијент не може да пронађе |
| --- | --- |
| Користите апсолутну путању до извршне датотеке Python-а и `co-op-translator-mcp`. | конфигурацију преузетог изворног кода. `["-m", "co_op_translator.mcp.server"]` Сервер је на списку, али превођење не успева. |
| Позовите | и потврдите да је LLM добављач доступан. `get_configuration_status` Желите да преведете Markdown или бележницу без акредитива добављача. |
| Користите | или одговарајуће алатке за бележнице како би агент хоста превео делове. `start_markdown_agent_translation` / `finish_markdown_agent_translation` Превођење слике не успева. |
| Проверите акредитиве изабраног добављача слика и позовите | Превођење складишта не уписује датотеке. `get_configuration_status`. |
| Поставите | и `dry_run=false` само након изричитог одобрења корисника. `confirm_write=true` Измене конфигурације клијента се не приказују. |
| Поново покрените или учитајте MCP клијент. | Напомене о безбедности |

## Позивима MCP алатки управља модел у апликацији домаћину, па је превођење складишта подразумевано у режиму пробног покретања.

- Позивима MCP алатки управља модел у апликацији домаћину, па је превођење складишта подразумевано у режиму пробног покретања.
- Превод целог спремишта може да креира, ажурира или уклони много датотека. Захтевајте изричито одобрење корисника пре подешавања `confirm_write=true`.
- Алатка за проверу статуса конфигурације никада не враћа API кључеве, крајње тачке нити друге тајне вредности.
- Превод слика враћа податке слике у формату base64. Велике слике могу да доведу до великих одговора алатке.
- Алати уз помоћ агента шаљу изворне делове и упите MCP хосту. Користите их само са садржајем који је кориснику прихватљиво да пошаље моделу агента на том хосту.
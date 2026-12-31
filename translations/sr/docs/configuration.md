# Конфигурација

Co-op Translator захтева једног добављача језичког модела. За превођење слика потребан је и [добављач слика](#azure-ai-vision).

Конфигурација се чита из променљивих окружења. За локалне пројекте сместите их у `.env` датотеку у корену пројекта.

За подешавање Azure ресурса погледајте [Azure AI Setup](azure-ai-setup.md).

## Подешавање локалног окружења

Користите виртуелно окружење пре локалног покретања CLI-ја. Co-op Translator подржава Python од верзије 3.11 до 3.14.

За уобичајено коришћење CLI-ја, инсталирајте објављени пакет у виртуелно окружење:

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install co-op-translator
translate --help
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install co-op-translator
translate --help
```

### Развој репозиторијума

За развој репозиторијума, уместо тога инсталирајте зависности из корена пројекта:

```bash
poetry install
poetry run translate --help
```

Када CLI буде доступан, конфигуришите једног добављача језичког модела у `.env`.

## Избор добављача

Алат аутоматски открива добављаче следећим редоследом:

1. Azure OpenAI
2. OpenAI
3. Anthropic

За превођење су потребни акредитиви добављача, осим за прегледе као што су `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`, као и `run_review` су детерминистичке операције одржавања и не захтевају акредитиве добављача.

## Позадински систем клијента модела

Почев од Co-op Translator 0.22.0, Azure OpenAI, OpenAI и Anthropic подразумевано користе Microsoft Agent Framework. За уобичајено коришћење није потребно подешавање позадинског система.

Semantic Kernel је привремено доступан ради компатибилности. Да бисте га изричито изабрали, поставите:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Коришћење Semantic Kernel-а издаје упозорење о застаревању. Планирано је да пакет у верзији 0.23.0 премести Semantic Kernel у опционалну зависност, а да у верзији 0.24.0 уклони интеграцију, у зависности од резултата провере компатибилности и повратних информација корисника. Anthropic захтева `agent-framework`; изричит избор `semantic-kernel` са Anthropic-ом изазива грешку конфигурације. Неважеће вредности доводе до грешке током покретања преводиоца који користи добављача, уместо да се неприметно пређе на подразумевану опцију. Пратите увођење промена и пријавите препреке у [GitHub пријави проблема #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

Користите Azure OpenAI када је ваш модел распоређен у Azure AI Foundry или Azure OpenAI Service.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Провера повезаности користи крајњу тачку, API кључ, верзију API-ја и назив распоређивања пре почетка превођења.

## OpenAI

Користите OpenAI када директно позивате OpenAI API.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` је обавезан јер су преводиоцу потребни изричито наведени модел за ћаскање за API позиве.

Оставите `OPENAI_ORG_ID` и `OPENAI_BASE_URL` неподешене за подразумевану конфигурацију. Додајте ID организације само ако је потребан вашем налогу, а основни URL само ако користите прилагођену крајњу тачку. Не копирајте вредности-прихватнице за опционална подешавања.

## Anthropic Claude

Користите Anthropic када директно позивате Claude API. Направите [Anthropic API кључ](https://platform.claude.com/docs/en/get-started) и изаберите подржани [Claude ID модела](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` и `ANTHROPIC_MODEL` су обавезни. Није потребно да подесите `CO_OP_TRANSLATOR_MODEL_CLIENT`; Agent Framework је подразумевани позадински систем.

Оставите `ANTHROPIC_BASE_URL` неподешено за Anthropic API. Подесите га само ако користите прилагођену крајњу тачку.

`ANTHROPIC_MAX_TOKENS` је подразумевано постављено на `8192`, чиме остаје довољно простора за скрипте са густим записом токена, попут оних на писму Меитеј Мајек. Смањите вредност ако ваш модел или крајња тачка компатибилна са Anthropic-ом ограничава излаз на мању вредност.

## Azure AI Vision

Превођење слика подразумевано користи [GPT-6.1 Terra на Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Користи Terra распоређивање за ћаскање или, за други текстуални модел, распоређивање под називом `gpt-6.1-terra`. Поставите `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` за прилагођено распоређивање. Одвојени OCR кључеви не мењају подразумевану вредност.

За одвојени OCR, конфигуришите Document Intelligence Read уз постојећег добављача текста (Azure OpenAI, OpenAI или Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

Застарели добављач захтева `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. Microsoft ће повући Image Analysis 4.0 **25. септембра 2028.**. [Погледајте кораке за миграцију](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Ако је изабрано превођење слика са `-img`, `images=True`, или без филтера типа садржаја, алат проверава конфигурацију Vision-а пре почетка превођења.

## Више скупова акредитива

Слој конфигурације подржава више скупова акредитива додавањем истог индекса у суфикс променљивих:

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"

AZURE_OPENAI_API_KEY_2="..."
AZURE_OPENAI_ENDPOINT_2="https://<resource-2>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_2="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_2="<deployment-2>"
AZURE_OPENAI_API_VERSION_2="2024-12-01-preview"
```

Сваки скуп мора бити потпун. Провера исправности бира функционалан скуп пре него што се превођење настави.

OpenAI и Anthropic подржавају исту конвенцију суфикса. Задржите све променљиве у скупу акредитива на истом суфиксу, укључујући опционалне вредности као што су `OPENAI_BASE_URL_1` или `ANTHROPIC_BASE_URL_1`.

## Захтеви команди

| Команда или API | Потребан LLM | Потребан Vision | Напомене |
| --- | --- | --- | --- |
| `translate -md` | Да | Не | Преводи само Markdown. |
| `translate -nb` | Да | Не | Преводи само бележнице. |
| `translate -img` | Да | Да | Преводи само слике. |
| `translate` без заставица типа | Да | Да | Подразумевани режим обухвата Markdown, бележнице и слике. |
| `evaluate` | Да | Не | Користи LLM процену осим ако није изабрано `--fast` . |
| `migrate-links` | Не | Не | Обавља локалну миграцију веза без позива добављачу. |
| `co-op-review` | Не | Не | Покреће детерминистичке провере структуре превода, актуелности, Markdown-а, бележница и локалних веза. |
| `run_translation(markdown=True)` | Да | Не | Програмско превођење Markdown-а. |
| `run_translation(images=True)` | Да | Да | Програмско превођење слика. |
| `run_review(...)` | Не | Не | Програмски детерминистички преглед. |

## Излазни директоријуми

Подразумевани излаз за превод текста:

```text
translations/<language-code>/<source-relative-path>
```

Подразумевани излаз за преведене слике:

```text
translated_images/<language-code>/<source-relative-path>
```

Python API може да замени ове директоријуме помоћу `translations_dir` и `image_dir`.
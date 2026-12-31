# MCP-сервер

Co-op Translator включает сервер Model Context Protocol для агентов, редакторов и клиентов, совместимых с MCP.

Для стандартной локальной настройки пользователям не нужно вручную запускать отдельный сервер. Они настраивают свой MCP-клиент, а клиент запускает `co-op-translator-mcp` автоматически через `stdio` при необходимости использовать инструменты Co-op Translator.

Если вы выбираете между CLI, Python API и MCP, начните с раздела [Выбор рабочего процесса](workflows.md).

Используйте MCP, если агент или редактор должен напрямую обращаться к Co-op Translator:

| Цель пользователя | Инструменты MCP |
| --- | --- |
| Перевести один документ Markdown, блокнот или изображение | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| Перевести содержимое Markdown или блокнота с помощью модели агента-хоста | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Изменить ссылки в переведенном Markdown или блокноте после выбора выходного пути | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Перевести весь репозиторий, как с помощью CLI | `run_translation`, `translate_project` |
| Проверить переведенные результаты без учетных данных LLM | `run_review` |
| Проверить возможности и состояние среды | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

Сервер MCP оборачивает тот же публичный Python API, который описан в разделе [Python API](api.md). Инструменты, использующие провайдеров, задействуют те же настроенные провайдеры, что и CLI и Python API. Инструменты с помощью агента подготавливают фрагменты для перевода агентом-хостом MCP, а затем используют Co-op Translator для восстановления итогового Markdown или блокнота.

## Шаг 1. Установка и настройка Co-op Translator

Установите Co-op Translator в среду Python, которую будет использовать ваш MCP-клиент:

```bash
pip install co-op-translator
```

Для локальной разработки из этого репозитория установите пакет в редактируемом режиме:

```bash
pip install -e .
```

Выберите режим перевода, который будет использовать ваш MCP-клиент:

| Режим | Назначение | Учетные данные |
| --- | --- | --- |
| С использованием провайдера | Co-op Translator вызывает `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`или `run_translation`. | Для перевода требуются Azure OpenAI, OpenAI или Anthropic. Для перевода изображений также требуется провайдер изображений. |
| С помощью агента | Агент-хост MCP переводит фрагменты, возвращаемые вызовом `start_markdown_agent_translation` или `start_notebook_agent_translation`. | Для перевода фрагментов Markdown или блокнота учетные данные провайдера LLM Co-op Translator не требуются. Режим с помощью агента пока не поддерживает перевод изображений. |

Если вы начинаете с перевода Markdown или блокнотов с помощью агента, например Codex или Claude Code, выберите режим с помощью агента. Используйте режим с провайдером, если хотите, чтобы Co-op Translator сам вызывал настроенных вами провайдеров, если переводите изображения или если выполняете перевод на уровне репозитория, как с помощью CLI.

Настройте одного провайдера для рабочих процессов с использованием провайдера:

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

Для изображений по умолчанию используется [GPT-6.1 Terra в Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Чтобы использовать отдельно OCR, настройте Document Intelligence Read следующим образом.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! примечание
    В настоящее время режим с помощью агента поддерживает Markdown и ячейки Markdown в блокнотах. Для перевода изображений по-прежнему используется конвейер перевода изображений с провайдером, выбранным в настройках.

## Шаг 2. Настройка MCP-клиента

Для стандартной локальной `stdio` настройки добавьте Co-op Translator в конфигурацию MCP-клиента. Клиент будет автоматически запускать и останавливать процесс.

Конфигурация установленного пакета:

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

Конфигурация исходного кода в Windows:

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

Конфигурация исходного кода в macOS или Linux:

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

После изменения конфигурации MCP-клиента перезапустите или перезагрузите клиент, чтобы он обнаружил новый сервер.

## Шаг 3. Проверка сервера в клиенте

Попросите MCP-клиент перечислить доступные инструменты или сначала вызовите одну из вспомогательных функций только для чтения:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

Удобные первые проверки:

| Инструмент | Что проверяет |
| --- | --- |
| `get_api_overview` | Подтверждает доступность сервера и показывает доступные рабочие процессы. |
| `list_supported_languages` | Подтверждает, что языковые данные пакета можно загрузить. |
| `get_configuration_status` | Подтверждает доступность провайдеров LLM и Vision, не раскрывая секретные значения. |

## Шаг 4. Выбор рабочего процесса

### Перевод отдельных файлов или документов

Используйте инструменты перевода содержимого с провайдером, если у MCP-клиента уже есть содержимое документа или путь к изображению и Co-op Translator должен вызвать настроенных провайдеров перевода.

Для Markdown:

1. Вызовите `translate_markdown_content` с помощью `document`, `language_code`, а также при необходимости `source_path`.
2. Если переведенный результат будет записан в выходную структуру Co-op Translator, вызовите `rewrite_markdown_paths`.
3. Попросите клиента записать или вернуть итоговый `content`.

Для блокнотов:

1. Вызовите `translate_notebook_content` с JSON блокнота и `language_code`.
2. Вызовите `rewrite_notebook_paths` если нужно изменить ссылки в переведенном блокноте в соответствии с целевым путем.
3. Запишите или верните итоговый JSON блокнота.

Для изображений:

1. Вызовите `translate_image_content` с помощью `image_path`, `language_code`и, при необходимости, `root_dir` или `fast_mode`.
2. Прочитайте возвращенный результат `data_base64` и `mime_type`.
3. Если `output_path` указан, переведенное изображение также сохраняется по этому пути.

Инструменты работы с содержимым не выполняют поиск проекта, обновление метаданных, добавление уведомлений или автоматическое изменение путей. Если вы хотите, чтобы агент-хост переводил фрагменты Markdown или блокнота без учетных данных провайдера LLM Co-op Translator, используйте приведенный ниже рабочий процесс с помощью агента.

### Перевод с помощью модели агента-хоста

Используйте инструменты с помощью агента, если хотите, чтобы агент-хост MCP, например помощник по программированию, создал переведенный текст вместо настройки провайдера LLM для Co-op Translator.

В чат-клиенте MCP обычно не нужно самостоятельно писать JSON вызовов инструментов. Попросите агента использовать рабочий процесс с помощью агента:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

Для блокнотов используйте тот же подход:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

Если ваш MCP-клиент поддерживает подсказки сервера, используйте `agent_assisted_markdown_translation_prompt` чтобы клиент загрузил те же инструкции рабочего процесса.

Для Markdown:

1. Вызовите `start_markdown_agent_translation` с помощью `document`, `language_code`, а также при необходимости `source_path`.
2. Переведите каждый возвращенный фрагмент в агенте-хосте, следуя инструкциям для фрагментов `prompt`.
3. Вызовите `finish_markdown_agent_translation` с исходным `job` и переведенными фрагментами, используя `chunk_id` и `translated_text`.
4. Если содержимое будет записано по целевому пути перевода, вызовите `rewrite_markdown_paths`.

Для блокнотов:

1. Вызовите `start_notebook_agent_translation` с JSON блокнота и `language_code`.
2. Переведите каждый возвращенный фрагмент в агенте-хосте.
3. Вызовите `finish_notebook_agent_translation` с исходным `job` и переведенными фрагментами.
4. Вызовите `rewrite_notebook_paths` если нужно изменить ссылки в переведенном блокноте в соответствии с целевым путем.

Инструменты с помощью агента не вызывают настроенного провайдера LLM из Co-op Translator. Агент-хост отвечает за перевод возвращенных фрагментов. Co-op Translator выполняет разбиение Markdown на фрагменты, сохранение заполнителей, восстановление frontmatter, замену ячеек блокнота и нормализацию после перевода.

### Перевод всего репозитория

Используйте `run_translation` если пользователь хочет, чтобы Co-op Translator работал как `translate` CLI.

Для перевода репозитория по умолчанию используется режим `dry_run=true` чтобы агент мог оценить объем работ до изменения файлов:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

Результат `run_translation` содержит `events` массив с версионируемыми
`co-op.translation.event.v1` событиями выполнения. MCP-клиентам следует использовать такие поля, как
и `type`, `stage_key`, `completed`, `total`, а также `current_path` вместо
анализа захваченного текста консоли. Передайте `json_events_path` чтобы также записать эти события
в файл NDJSON.

Чтобы разрешить запись, вызывающий код должен задать оба параметра `dry_run=false` и `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` доступен как псевдоним для совместимости для `run_translation`.

### Проверка переведенных результатов

Используйте `run_review` для детерминированных проверок, не требующих учетных данных LLM или Vision:

!!! примечание «Бета»
    MCP предоставляет бета-версию `run_review` API. Она подходит для проверки результатов только для чтения, однако проверки и схемы проблем могут изменяться.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

Результат содержит захваченный текстовый вывод и структурированную сводку проверки, если она доступна.

## Запуск сервера вручную

Ручной запуск предназначен главным образом для отладки или транспортов, работающих как долгоживущие серверы.

Отладка стандартного сервера stdio:

```bash
co-op-translator-mcp
```

Запуск из рабочей копии исходного кода:

```bash
python -m co_op_translator.mcp.server
```

Запуск долгоживущего сервера HTTP или SSE:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

Для локальной интеграции с редакторами и агентами предпочтительнее конфигурация `stdio` с управлением со стороны клиента, описанная в шаге 2.

## Инструменты

| Инструмент | Назначение | Записывает файлы |
| --- | --- | --- |
| `translate_markdown_content` | Переводит строку Markdown. | Нет |
| `translate_notebook_content` | Переводит ячейки Markdown в JSON блокнота. | Нет |
| `translate_image_content` | Переводит текст на одном изображении и возвращает данные изображения в формате base64. | Необязательно, только если `output_path` указан |
| `start_markdown_agent_translation` | Подготавливает фрагменты Markdown для перевода агентом-хостом без учетных данных провайдера LLM Co-op Translator. | Нет |
| `finish_markdown_agent_translation` | Восстанавливает Markdown из фрагментов, переведенных агентом-хостом. | Нет |
| `start_notebook_agent_translation` | Подготавливает фрагменты ячеек Markdown блокнота для перевода агентом-хостом. | Нет |
| `finish_notebook_agent_translation` | Восстанавливает JSON блокнота из фрагментов, переведенных агентом-хостом. | Нет |
| `rewrite_markdown_paths` | Изменяет пути в основном содержимом Markdown и frontmatter для целевого пути перевода. | Нет |
| `rewrite_notebook_paths` | Изменяет пути в ячейках Markdown блокнота. | Нет |
| `run_translation` | Запускает перевод на уровне проекта, как CLI. | Да, если заданы `dry_run=false` и `confirm_write=true` |
| `translate_project` | Псевдоним для совместимости для `run_translation`. | Да, если заданы `dry_run=false` и `confirm_write=true` |
| `run_review` | Запускает детерминированные проверки. | Нет |
| `get_configuration_status` | Сообщает о настроенных провайдерах LLM и Vision, не раскрывая секреты. | Нет |
| `list_supported_languages` | Перечисляет поддерживаемые коды целевых языков. | Нет |
| `get_api_overview` | Описывает доступные рабочие процессы и инструменты MCP. | Нет |

## Ресурсы

| URI ресурса | Назначение |
| --- | --- |
| `co-op://api` | Обзор рабочих процессов и инструментов в формате JSON. |
| `co-op://supported-languages` | Список поддерживаемых кодов языков в формате JSON. |
| `co-op://configuration` | Сводка доступности провайдеров в формате JSON без секретов. |

## Подсказки

| Подсказка | Назначение |
| --- | --- |
| `translate_markdown_document_prompt` | Инструкции для MCP-клиента по переводу содержимого и, при необходимости, изменению путей. |
| `agent_assisted_markdown_translation_prompt` | Инструкции для MCP-клиента по переводу Markdown агентом-хостом без учетных данных провайдера LLM Co-op Translator. |
| `translate_repository_prompt` | Инструкции для MCP-клиента по переводу репозитория с предварительным пробным запуском. |

## Примеры для копирования и вставки

Перевод содержимого Markdown:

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

Изменение ссылок в переведенном Markdown:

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

Перевод Markdown с помощью модели агента-хоста:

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

После того как агент-хост переведет каждый возвращенный фрагмент, завершите задачу с полным объектом `job` объектом, возвращенным вызовом `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

Предварительный просмотр перевода репозитория:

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

## Устранение неполадок

| Проблема | Что попробовать |
| --- | --- |
| MCP-клиент не может найти `co-op-translator-mcp`. | Используйте абсолютный путь к исполняемому файлу Python и `["-m", "co_op_translator.mcp.server"]` конфигурацию рабочей копии исходного кода. |
| Сервер отображается в списке, но перевод не удается. | Вызовите `get_configuration_status` и убедитесь, что провайдер LLM доступен. |
| Требуется перевод Markdown или блокнота без учетных данных провайдера. | Используйте `start_markdown_agent_translation` / `finish_markdown_agent_translation` или соответствующие инструменты для блокнотов, чтобы агент-хост переводил фрагменты. |
| Не удается перевести изображение. | Проверьте учетные данные выбранного провайдера изображений и вызовите `get_configuration_status`. |
| При переводе репозитория файлы не записываются. | Установите `dry_run=false` и `confirm_write=true` только после явного подтверждения пользователя. |
| Изменения конфигурации клиента не отображаются. | Перезапустите или перезагрузите MCP-клиент. |

## Примечания по безопасности

- Вызовы инструментов MCP контролируются моделью хост-приложения, поэтому по умолчанию перевод репозитория выполняется в режиме пробного запуска.
- Полный перевод репозитория может привести к созданию, обновлению или удалению множества файлов. Прежде чем задать `confirm_write=true`.
- Инструмент проверки состояния конфигурации никогда не возвращает ключи API, конечные точки или другие секретные значения.
- Перевод изображений возвращает данные изображения в формате base64. Большие изображения могут привести к большим ответам инструмента.
- Инструменты с поддержкой агента передают исходные фрагменты и подсказки хосту MCP. Используйте их только с содержимым, которое пользователь готов отправить модели агента этого хоста.
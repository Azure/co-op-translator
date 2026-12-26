# GitHub Actions

Используйте GitHub Actions, если хотите, чтобы репозиторий автоматически переводил измененную документацию и открывал pull request с готовыми переводами.

Начните со стандартной `GITHUB_TOKEN` настройки, в том числе для репозиториев организации, если это разрешено политикой. См. [Настройка GitHub App](#github-app-setup) если в вашей организации требуется идентификация через App или нужны автоматические запуски последующих workflow.

**Правки, внесенные вручную:** эти workflow заново переводят измененные исходные файлы целиком и могут перезаписать формулировки, отредактированные в переводах. Проверяйте каждый PR перед слиянием. Чтобы сохранять принятые изменения на уровне блоков Markdown, требуется специальная интеграция с [поставщиком состояний перевода Python API](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Ваш первый PR с переводом README

Начните с одного корневого `README.md` файла и одного целевого языка. Этот workflow переводит только Markdown, поэтому Azure AI Vision не требуется.

1. Скопируйте [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([посмотреть шаблон на GitHub](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) в `.github/workflows/translate-readme.yml` репозиторий, который нужно переводить, и зафиксируйте файл в ветке по умолчанию этого репозитория. Шаблон использует корневой Action из `Azure/co-op-translator@main`, который устанавливает CLI из той же ссылки на исходный код. Для воспроизводимых запусков укажите проверенный коммит.
2. Откройте **Actions > Перевести README > Запустить workflow**, выберите язык и оставьте флажок **Только предварительный просмотр** установленным. Проверьте оценку числа токенов на этапе предварительного просмотра. Предварительный просмотр не вызывает поставщиков моделей, не записывает переводы и не создает PR.
3. Добавьте секреты для одного [поставщика перевода текста](#prerequisites)и включите параметр **Разрешить GitHub Actions создавать и утверждать pull request** в разделе **Настройки > Actions > Общие**. Шаблон запрашивает разрешения `contents: write` и `pull-requests: write` для своего задания; менять разрешения по умолчанию для каждого workflow не нужно. Если политика организации блокирует эти разрешения или этот параметр, попросите администратора одобрить использование [GitHub App](#github-app-setup).
4. Запустите workflow еще раз, сняв флажок **Только предварительный просмотр** Workflow выполняет предварительный просмотр, переводит, запускает `co-op-review --readme-only`и создает или обновляет PR с переводом, только если перевод и проверка завершились успешно. В сводке workflow есть ссылка на PR.
5. Проверьте формулировки и изменения файлов в PR, а затем выполните слияние, когда будете готовы. Workflow не выполняет слияние автоматически.

PR содержит только `translations/<language>/README.md` и файл метаданных языка. Исходный README остается без изменений, а ссылки на другие документы по-прежнему ведут на исходные документы. В описании PR перечислены измененные файлы и результаты структурной проверки. Если перевод или проверка завершились с ошибкой, изучите сводку workflow и журналы неудачного шага; PR не создается. Если изменений нет, новый PR не нужен.

**Примечание об организациях и CI:** GitHub App необязателен и не является требованием для организаций. При использовании `GITHUB_TOKEN`для запуска workflow pull request при открытии, обновлении или повторном открытии PR пользователю необходимо иметь доступ на запись и выбрать параметр **Разрешить запуск workflow**. Workflow, запускаемые отправкой изменений, не запускаются этим токеном. Информацию о запуске последующих CI-процессов без участия пользователя см. в разделе [Настройка GitHub App](#github-app-setup) и правилах GitHub для запуска [workflow](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## Предварительные требования

Прежде чем создавать workflow, настройте секреты службы ИИ, необходимые для перевода.

Для перевода текста требуется один поставщик языковой модели:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, а также необязательные `OPENAI_ORG_ID` и `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, а также необязательные `ANTHROPIC_BASE_URL`

По умолчанию для перевода изображений используется GPT-6.1 Terra. [Перед обновлением workflow, в которых не указан](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) изучите этапы миграции `CO_OP_TRANSLATOR_VISION_PROVIDER`. Чтобы переопределить поставщика, задайте его в параметре `env` шага перевода.

- `azure_document_intelligence` использует `AZURE_AI_SERVICE_API_KEY` и `AZURE_AI_SERVICE_ENDPOINT` секреты вместе с поставщиком перевода текста.
- `azure_openai` (по умолчанию) использует указанные выше секреты Azure OpenAI. Чтобы использовать отдельное развертывание Terra вместо модели чата, задайте `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` .
- `azure_computer_vision` устарел. Image Analysis 4.0 будет выведен из эксплуатации 25 сентября 2028 года.

Подробности о локальной настройке см. в разделах [Настройка](configuration.md) и [Настройка Azure AI](azure-ai-setup.md) .

## Стандартная настройка

После того как вы попробуете workflow для README, воспользуйтесь этой настройкой, чтобы переводить Markdown-файлы репозитория на несколько языков. Перед открытием PR запускается проверка Markdown; Azure AI Vision не требуется.

### Шаг 1. Добавьте секреты репозитория

В целевом репозитории откройте раздел **Настройки** > **Секреты и переменные** > **Actions**, и добавьте секреты поставщика, который будет использовать workflow.

![Выберите секреты Actions](../../../docs/assets/github-actions/select-setting-action.png)

### Шаг 2. Включите разрешения workflow

Откройте **Настройки** > **Actions** > **Общие**.

В разделе **Разрешения workflow**:

1. включите параметр **Разрешить GitHub Actions создавать и утверждать pull request**.
2. Сохраните настройку.

Приведенное ниже задание явно запрашивает разрешения `contents: write` и `pull-requests: write` . Не меняйте разрешения workflow по умолчанию для репозитория. Если политика организации блокирует создание PR, попросите администратора одобрить использование [GitHub App](#github-app-setup).

### Шаг 3. Добавьте workflow

Создайте файл `.github/workflows/co-op-translator.yml`:

```yaml
name: Co-op Translator

on:
  push:
    branches:
      - main

jobs:
  co-op-translator:
    runs-on: ubuntu-latest
    env:
      TARGET_LANGUAGES: "es fr de"

    permissions:
      contents: write
      pull-requests: write

    steps:
      - name: Checkout repository
        uses: actions/checkout@v4
        with:
          fetch-depth: 0

      - name: Set up Python
        uses: actions/setup-python@v7
        with:
          python-version: "3.11"

      - name: Install Co-op Translator
        run: |
          python -m pip install --upgrade pip
          pip install co-op-translator

      - name: Run Co-op Translator
        env:
          PYTHONIOENCODING: utf-8
          AZURE_OPENAI_API_KEY: ${{ secrets.AZURE_OPENAI_API_KEY }}
          AZURE_OPENAI_ENDPOINT: ${{ secrets.AZURE_OPENAI_ENDPOINT }}
          AZURE_OPENAI_MODEL_NAME: ${{ secrets.AZURE_OPENAI_MODEL_NAME }}
          AZURE_OPENAI_CHAT_DEPLOYMENT_NAME: ${{ secrets.AZURE_OPENAI_CHAT_DEPLOYMENT_NAME }}
          AZURE_OPENAI_API_VERSION: ${{ secrets.AZURE_OPENAI_API_VERSION }}
          OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
          OPENAI_ORG_ID: ${{ secrets.OPENAI_ORG_ID }}
          OPENAI_CHAT_MODEL_ID: ${{ secrets.OPENAI_CHAT_MODEL_ID }}
          OPENAI_BASE_URL: ${{ secrets.OPENAI_BASE_URL }}
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
          ANTHROPIC_MODEL: ${{ secrets.ANTHROPIC_MODEL }}
          ANTHROPIC_BASE_URL: ${{ secrets.ANTHROPIC_BASE_URL }}
        run: |
          translate -l "$TARGET_LANGUAGES" -md -y

      - name: Review Markdown translations
        run: |
          python - <<'PY'
          import os
          from co_op_translator.api import run_review

          run_review(
              language_codes=os.environ["TARGET_LANGUAGES"].split(),
              markdown=True,
              notebook=False,
              output_format="github",
          )
          PY

      - name: Create Pull Request with translations
        uses: peter-evans/create-pull-request@v5
        with:
          token: ${{ secrets.GITHUB_TOKEN }}
          commit-message: "Update translations via Co-op Translator"
          title: "Update translations via Co-op Translator"
          body: |
            This PR updates translations for recent changes to the main branch.
            Markdown structure, freshness, and local links were reviewed.
            Review translation wording before merging.

            Generated by Co-op Translator.
          branch: update-translations
          base: main
          labels: translation, automated-pr
          delete-branch: true
          add-paths: |
            translations/
```

Измените `TARGET_LANGUAGES` на языки, необходимые вашему проекту. Для проверки используется Python API, который проверяет только Markdown, как и шаг перевода. Ошибка перевода или проверки останавливает задание до создания PR. Workflow не выполняет слияние PR автоматически. Для больших репозиториев добавьте фильтр `paths:` в разделе `on.push` , чтобы workflow запускался только при изменении документации.

### Необязательно: блокноты и изображения

Для блокнотов добавьте `-nb` в команду перевода и задайте `notebook=True` в шаге проверки. Для текста на изображениях передайте [селектор поставщика и необходимые секреты](#prerequisites) в параметр шага перевода `env`, добавьте `-img` в команду и добавьте `translated_images/` в параметр шага PR `add-paths`. Визуально проверяйте переведенные изображения: детерминированная проверка не подтверждает правильность текста на изображениях или точность перевода.

## Настройка GitHub App

Используйте одобренное приложение GitHub, если в организации требуется идентификация через App или если созданный PR должен запускать последующие CI-процессы без `GITHUB_TOKEN` этапа утверждения. App не обходит политику организации: администраторы по-прежнему контролируют его установку и разрешения.

### Шаг 1. Создайте или установите GitHub App

Если возможно, используйте уже предоставленное организацией приложение или создайте приложение с доступом на чтение и/запись к **содержимому** и **pull request**. Установите приложение в целевой репозиторий, получив необходимые разрешения организации.

Сохраните:

- ID приложения
- содержимое закрытого ключа

Сохраните их в секретах репозитория:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### Шаг 2. Создайте токен приложения

Добавьте этот шаг непосредственно перед существующим шагом создания pull request. Для шаблона README используйте то же условие успешного выполнения, чтобы предварительные просмотры и неудачные переводы не запрашивали токен приложения:

```yaml
      - name: Authenticate GitHub App
        id: generate_token
        if: ${{ !inputs.preview && steps.translate.outcome == 'success' && steps.review.outcome == 'success' }}
        uses: actions/create-github-app-token@v2
        with:
          app-id: ${{ secrets.GH_APP_ID }}
          private-key: ${{ secrets.GH_APP_PRIVATE_KEY }}
          permission-contents: write
          permission-pull-requests: write
```

Затем измените только параметр `token` существующего шага создания pull request на `${{ steps.generate_token.outputs.token }}`. Не меняйте условие успешного выполнения, ветку, описание PR и `add-paths` . По умолчанию токен ограничен текущим репозиторием. При адаптации стандартной настройки вместо шаблона README не указывайте приведенное выше `if` : в этом workflow используется условие успешного выполнения по умолчанию, поэтому создание токена и PR выполняется только после успешного перевода и проверки.

Официальную информацию см. в описании [Action create-github-app-token](https://github.com/actions/create-github-app-token/tree/v2) для установки и разрешений токена.

## Ограничения runner

У заданий на runner GitHub-hosted есть ограничение на максимальную продолжительность. Большие репозитории или множество целевых языков могут превысить это ограничение.

Для крупных задач по переводу:

- Переводите меньше языков за один запуск.
- Используйте параметры содержимого, например `-md`, `-nb`, или `-img`.
- Используйте self-hosted runner, если размер репозитория или задержка модели делают hosted runner ненадежными.

## Проверка в CI

Используйте `co-op-review` , если pull request должен проверять готовые переводы без вызова поставщиков LLM или Vision.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` — это бета-версия команды детерминированной проверки. Ее проверки и схема вывода могут меняться, но она разработана для безопасного использования в CI, поскольку не записывает файлы и не вызывает поставщиков моделей.
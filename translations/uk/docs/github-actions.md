# GitHub Actions

Використовуйте GitHub Actions, якщо хочете автоматично перекладати змінену документацію в репозиторії та відкривати pull request зі згенерованими перекладами.

Почніть зі стандартного `GITHUB_TOKEN` налаштування, зокрема для репозиторіїв організації, якщо це дозволяє політика. Дивіться [Налаштування GitHub App](#github-app-setup) якщо для вашої організації потрібна ідентифікація через App або вам потрібно автоматично запускати наступні робочі процеси.

**Редагування вручну:** ці робочі процеси повторно перекладають змінені вихідні файли повністю й можуть перезаписати текст, відредагований у перекладах. Переглядайте кожен PR перед злиттям. Для збереження прийнятих змін на рівні блоків Markdown потрібна спеціальна інтеграція з [постачальником стану перекладу Python API](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Ваш перший PR із перекладом README

Почніть з одного кореневого `README.md` та однієї цільової мови. Цей робочий процес перекладає лише Markdown, тому Azure AI Vision не потрібен.

1. Скопіюйте [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([перегляньте шаблон на GitHub](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) до `.github/workflows/translate-readme.yml` у репозиторій, який потрібно перекласти, і зафіксуйте його в гілці за замовчуванням цього репозиторію. Шаблон використовує кореневий Action із `Azure/co-op-translator@main`, де CLI встановлюється з того самого посилання на джерело. Для відтворюваних запусків закріпіть перевірений коміт.
2. Відкрийте **Actions > Translate README > Run workflow**, виберіть мову й залиште прапорець **Лише попередній перегляд** увімкненим. Перегляньте оцінку кількості токенів на кроці попереднього перегляду. Попередній перегляд не викликає постачальників моделей, не записує переклади й не створює PR.
3. Додайте секрети для одного [постачальника текстового перекладу](#prerequisites)і ввімкніть параметр **Дозволити GitHub Actions створювати й затверджувати pull request** у розділі **Settings > Actions > General**. Шаблон запитує `contents: write` і `pull-requests: write` для свого завдання; вам не потрібно змінювати дозволи за замовчуванням для кожного робочого процесу. Якщо політика організації блокує ці дозволи або цей параметр, попросіть адміністратора налаштувати затверджений [GitHub App](#github-app-setup).
4. Запустіть робочий процес знову, вимкнувши параметр **Лише попередній перегляд** . Він виконує попередній перегляд, переклад і `co-op-review --readme-only`, а також створює або оновлює PR із перекладом лише після успішного перекладу й перевірки. У зведенні робочого процесу є посилання на PR.
5. Перегляньте текст і зміни у файлах у PR, а потім злийте його, коли будете готові. Робочий процес не зливає PR автоматично.

PR містить лише `translations/<language>/README.md` і файл метаданих мови. Вихідний README залишається незмінним, а посилання на інші документи й далі ведуть до вихідних документів. В описі PR наведено перелік змінених файлів і результати структурної перевірки. Якщо переклад або перевірка не вдасться, перегляньте зведення робочого процесу й журнали невдалого кроку; PR не буде створено. Якщо змін немає, новий PR не потрібен.

**Примітка щодо організацій і CI:** GitHub App необов’язковий, а не вимога для власників організації. За наявності `GITHUB_TOKEN`, для запуску робочих процесів pull request, які відкривають, оновлюють або повторно відкривають PR, користувач із правами на запис має вибрати параметр **Затверджувати запуск робочих процесів**. Робочі процеси push не запускаються цим токеном. Щоб запускати наступні процеси без нагляду, дивіться [Налаштування GitHub App](#github-app-setup) і [правила запуску робочих процесів GitHub](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## Попередні вимоги

Перш ніж створювати робочий процес, налаштуйте секрети служб ШІ, потрібні для запуску перекладу.

Для перекладу тексту потрібен один постачальник мовної моделі:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, а також за бажанням `OPENAI_ORG_ID` і `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, а також за бажанням `ANTHROPIC_BASE_URL`

За замовчуванням для перекладу зображень використовується GPT-6.1 Terra. [Перегляньте кроки міграції](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) перед оновленням робочих процесів, у яких не вказано `CO_OP_TRANSLATOR_VISION_PROVIDER`. Щоб перевизначити його, задайте постачальника в параметрі `env` кроку перекладу.

- `azure_document_intelligence` використовує `AZURE_AI_SERVICE_API_KEY` і `AZURE_AI_SERVICE_ENDPOINT` секрети разом із постачальником текстового перекладу.
- `azure_openai` (за замовчуванням) використовує наведені вище секрети Azure OpenAI. Щоб указати окреме розгортання Terra, відмінне від моделі чату, задайте `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` .
- `azure_computer_vision` є застарілим. Image Analysis 4.0 буде виведено з експлуатації 25 вересня 2028 року.

Дивіться [Налаштування](configuration.md) і [Налаштування Azure AI](azure-ai-setup.md) для отримання відомостей про локальну конфігурацію.

## Стандартне налаштування

Після випробування робочого процесу README скористайтеся цим налаштуванням, щоб перекласти файли Markdown у репозиторії кількома мовами. Перед відкриттям PR виконується перевірка Markdown; Azure AI Vision не потрібен.

### Крок 1. Додайте секрети репозиторію

У цільовому репозиторії відкрийте **Settings** > **Secrets and variables** > **Actions**, і додайте секрети постачальників, які використовуватиме ваш робочий процес.

![Виберіть секрети Actions](../../../docs/assets/github-actions/select-setting-action.png)

### Крок 2. Увімкніть дозволи робочого процесу

Відкрийте **Settings** > **Actions** > **General**.

У розділі **Workflow permissions**:

1. Увімкніть параметр **Дозволити GitHub Actions створювати й затверджувати pull request**.
2. Збережіть налаштування.

Наведене нижче завдання явно запитує дозволи `contents: write` і `pull-requests: write` . Залиште дозволи робочого процесу за замовчуванням у репозиторії без змін. Якщо політика організації блокує створення PR, попросіть адміністратора налаштувати затверджений [GitHub App](#github-app-setup).

### Крок 3. Додайте робочий процес

Створіть `.github/workflows/co-op-translator.yml`:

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

Змініть `TARGET_LANGUAGES` на мови, потрібні вашому проєкту. Для перевірки використовується Python API, який перевіряє лише Markdown, як і крок перекладу. Помилка перекладу або перевірки зупиняє завдання до створення PR. Робочий процес не зливає PR автоматично. Для великих репозиторіїв додайте фільтр `paths:` у розділі `on.push` , щоб робочий процес запускався лише за змін у документації.

### Необов’язково: блокноти й зображення

Для блокнотів додайте `-nb` до команди перекладу та задайте `notebook=True` у кроці перевірки. Для тексту на зображеннях передайте [вибір постачальника й потрібні секрети](#prerequisites) у параметрі кроку перекладу `env`, додайте `-img` до команди, а також додайте `translated_images/` до параметра кроку PR `add-paths`. Перевіряйте перекладені зображення візуально; детермінована перевірка не засвідчує точність тексту на зображеннях або мовну точність.

## Налаштування GitHub App

Використовуйте затверджений GitHub App, якщо для вашої організації потрібна ідентифікація через App або якщо згенерований PR має запускати наступний CI без `GITHUB_TOKEN` кроку затвердження. App не обходить політику організації: адміністратори й надалі контролюють його встановлення та дозволи.

### Крок 1. Створіть або встановіть GitHub App

Якщо доступний App, наданий організацією, скористайтеся ним; інакше створіть App із дозволами на читання та/запис для **Contents** і **Pull requests**. Установіть його в цільовому репозиторії, отримавши необхідне схвалення організації.

Збережіть:

- ідентифікатор App
- вміст приватного ключа

Збережіть їх як секрети репозиторію:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### Крок 2. Згенеруйте токен App

Додайте цей крок безпосередньо перед наявним кроком pull request. Для шаблону README використовуйте ту саму умову успішного виконання, щоб для попереднього перегляду й невдалих перекладів не запитувався токен App:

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

Потім змініть лише параметр наявного кроку pull request `token` на `${{ steps.generate_token.outputs.token }}`. Залиште без змін умову успішного виконання, гілку, опис PR і `add-paths` . За замовчуванням токен обмежено поточним репозиторієм. Якщо ви адаптуєте стандартне налаштування, а не шаблон README, не додавайте наведений вище `if` : цей робочий процес використовує умову успішного виконання за замовчуванням, тому створення токена й PR відбувається лише після успішного перекладу та перевірки.

Дивіться офіційну дію [create-github-app-token](https://github.com/actions/create-github-app-token/tree/v2) щоб дізнатися про встановлення та дозволи токена.

## Обмеження середовища виконання

Максимальна тривалість завдання на засобах виконання GitHub-hosted обмежена. Великі репозиторії або багато цільових мов можуть перевищити це обмеження.

Для великих обсягів перекладу:

- Перекладайте менше мов за один запуск.
- Використовуйте прапорці вмісту, наприклад `-md`, `-nb`, або `-img`.
- Використовуйте власний засіб виконання, якщо через розмір репозиторію або затримку моделі засоби виконання GitHub-hosted працюють ненадійно.

## Перевірка в CI

Використовуйте `co-op-review` , коли pull request має перевіряти згенеровані переклади без викликів постачальників LLM або Vision.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` — це бета-версія команди детермінованої перевірки. Її перевірки й схема виводу можуть змінюватися, але команда призначена для безпечного використання в CI, оскільки вона не записує файли й не викликає постачальників моделей.
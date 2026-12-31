# GitHub Actions

Използвайте GitHub Actions, когато искате хранилището автоматично да превежда променената документация и да отваря заявка за изтегляне с генерираните резултати.

Започнете със стандартната `GITHUB_TOKEN` настройка, включително за хранилища на организации, където правилата го позволяват. Вижте [Настройване на GitHub App](#github-app-setup) ако организацията ви изисква идентичност на App или са ви нужни автоматични изпълнения на последващи работни потоци.

**Ръчни редакции:** тези работни потоци превеждат отново изцяло променените изходни файлове и може да презапишат текст, редактиран в преводите им. Прегледайте всяка заявка за изтегляне, преди да я слеете. За запазване на приети редакции на ниво Markdown блок е необходима персонализирана интеграция с [доставчика на състоянието на превода на Python API](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Първата ви заявка за изтегляне с превод на README

Започнете с един файл `README.md` и един целеви език. Този работен поток превежда само Markdown, затова Azure AI Vision не е необходим.

1. Копирайте [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([вижте шаблона в GitHub](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) в `.github/workflows/translate-readme.yml` хранилището, което искате да преведете, и го добавете с commit към клона по подразбиране на това хранилище. Шаблонът използва основното действие в `Azure/co-op-translator@main`, което инсталира CLI от същия референтен източник. Закрепете проверен commit за възпроизводими изпълнения.
2. Отворете **Действия > Превод на README > Изпълни работен поток**, изберете език и оставете отметнато **Само визуализация** . Прегледайте оценката за броя токени в стъпката за визуализация. Визуализацията не извиква доставчици на модели, не записва преводи и не създава заявка за изтегляне.
3. Добавете тайните за един [доставчик на текстови преводи](#prerequisites)и включете настройката **Разрешаване на GitHub Actions да създава и одобрява заявки за изтегляне** в **Настройки > Действия > Общи**. Шаблонът изисква разрешенията `contents: write` и `pull-requests: write` за задачата си; не е нужно да променяте разрешенията по подразбиране за всеки работен поток. Ако правилата на организацията блокират тези разрешения или тази настройка, попитайте администратор за одобрено [GitHub App](#github-app-setup).
4. Изпълнете работния поток отново, като **Само визуализация** не е отметнато. Той прави визуализация, превежда, изпълнява `co-op-review --readme-only`и създава или актуализира заявка за изтегляне на превода само след успешно завършване на превода и проверката. Обобщението на работния поток съдържа връзка към заявката за изтегляне.
5. Прегледайте формулировките и промените във файловете в заявката за изтегляне, след което я слейте, когато сте готови. Работният поток не извършва сливането автоматично.

Заявката за изтегляне съдържа само `translations/<language>/README.md` и файла с метаданни за езика му. Изходният README остава непроменен, а връзките към други документи продължават да сочат към изходните документи. В описанието на заявката са изброени променените файлове и резултатите от структурната проверка. Ако преводът или проверката се провалят, прегледайте обобщението на работния поток и регистрационните файлове на неуспешната стъпка; заявка за изтегляне няма да бъде създадена. Ако няма промени, няма нужда от нова заявка за изтегляне.

**Бележка за организации и CI:** GitHub App е незадължително, а не изискване за собственост на организация. При `GITHUB_TOKEN`работните потоци за заявки за изтегляне, които отварят, актуализират или подновяват заявка, изискват потребител с достъп за запис да избере настройката **Одобряване на изпълнението на работни потоци**. Работните потоци за push не се задействат от този токен. За последващо CI без надзор вижте [Настройване на GitHub App](#github-app-setup) и правилата на GitHub за [задействане на работни потоци](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## Предварителни изисквания

Преди да създадете работния поток, конфигурирайте тайните за AI услугите, от които се нуждае изпълнението на превода.

За текстов превод е необходим един доставчик на езиков модел:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, плюс незадължителните `OPENAI_ORG_ID` и `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, плюс незадължителните `ANTHROPIC_BASE_URL`

По подразбиране за превод на изображения се използва GPT-6.1 Terra. [Проверете стъпките за миграция](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) преди да надстроите работни потоци, в които липсва `CO_OP_TRANSLATOR_VISION_PROVIDER`. Задайте доставчика в `env` на стъпката за превод, за да го замените.

- `azure_document_intelligence` използва `AZURE_AI_SERVICE_API_KEY` и `AZURE_AI_SERVICE_ENDPOINT` тайните заедно с доставчика на текстови преводи.
- `azure_openai` (по подразбиране) използва посочените по-горе тайни за Azure OpenAI. Задайте `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` за персонализирано внедряване на Terra, отделно от модела за чат.
- `azure_computer_vision` е отхвърлен. Image Analysis 4.0 се извежда от употреба на 25 септември 2028 г.

Вижте [Конфигурация](configuration.md) и [Настройване на Azure AI](azure-ai-setup.md) за подробности относно локалната конфигурация.

## Стандартна настройка

След като изпробвате работния поток за README, използвайте тази настройка, за да преведете Markdown файловете в хранилището на няколко езика. Тя изпълнява проверка на Markdown преди отваряне на заявка за изтегляне и не изисква Azure AI Vision.

### Стъпка 1: Добавяне на тайни в хранилището

В целевото хранилище отворете **Настройки** > **Тайни и променливи** > **Действия**, след което добавете тайните на доставчика, които ще използва работният ви поток.

![Изберете тайните за Actions](../../../docs/assets/github-actions/select-setting-action.png)

### Стъпка 2: Включване на разрешенията за работни потоци

Отворете **Настройки** > **Действия** > **Общи**.

В раздела **Разрешения за работни потоци**:

1. включете **Разрешаване на GitHub Actions да създава и одобрява заявки за изтегляне**.
2. Запазете настройката.

Задачата по-долу изисква изрично разрешенията `contents: write` и `pull-requests: write` . Оставете непроменени разрешенията за работни потоци по подразбиране на хранилището. Ако правилата на организацията блокират създаването на заявки за изтегляне, попитайте администратор за одобрено [GitHub App](#github-app-setup).

### Стъпка 3: Добавяне на работния поток

Създайте `.github/workflows/co-op-translator.yml`:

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

Променете `TARGET_LANGUAGES` на езиците, от които се нуждае проектът ви. Проверката използва Python API, за да проверява само Markdown, както и стъпката за превод. Грешка при превод или проверка спира задачата преди създаването на заявка за изтегляне. Работният поток не слива заявката автоматично. За големи хранилища добавете филтър `paths:` в раздела `on.push` , така че работният поток да се изпълнява само при промени в документацията.

### Незадължително: бележници и изображения

За бележници добавете `-nb` към командата за превод и задайте `notebook=True` в стъпката за проверка. За текст в изображенията подайте [избор на доставчик и необходимите тайни](#prerequisites) в `env`на стъпката за превод, добавете `-img` към командата и добавете `translated_images/` към `add-paths`на стъпката за заявка за изтегляне. Прегледайте визуално преведените изображения; детерминистичната проверка не удостоверява текста в изображенията или езиковата точност.

## Настройване на GitHub App

Използвайте одобрено GitHub App, когато организацията ви изисква идентичност на App или когато генерираната заявка за изтегляне трябва да задейства последващ CI без стъпката за `GITHUB_TOKEN` одобрение. App не заобикаля правилата на организацията; администраторите продължават да контролират инсталирането и разрешенията му.

### Стъпка 1: Създаване или инсталиране на GitHub App

Използвайте предоставено от организацията App, ако е налично, или създайте такова с достъп за четене/и запис до **Contents** и **Pull requests**. Инсталирайте го в целевото хранилище с всички необходими одобрения от организацията.

Запишете:

- ИД на App
- Съдържание на частния ключ

Съхранете ги като тайни на хранилището:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### Стъпка 2: Генериране на токен за App

Добавете тази стъпка непосредствено преди съществуващата стъпка за заявка за изтегляне. За шаблона README използвайте същото условие за успех, за да не се изисква токен на App при визуализация или неуспешен превод:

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

След това променете само `token` входа на съществуващата стъпка за заявка за изтегляне на `${{ steps.generate_token.outputs.token }}`. Оставете условието за успех, клона, описанието на заявката и `add-paths` непроменени. По подразбиране токенът е ограничен до текущото хранилище. Когато адаптирате стандартната настройка вместо шаблона README, пропуснете горното `if` : този работен поток използва условието за успех по подразбиране, така че създаването на токен и заявка за изтегляне се изпълнява само след успешно завършване на превода и проверката.

Вижте официалното действие [create-github-app-token](https://github.com/actions/create-github-app-token/tree/v2) за подробности относно инсталирането и разрешенията на токена.

## Ограничения на изпълнителите

Изпълнителите, хоствани от GitHub, имат максимална продължителност на задачата. Големите хранилища или многото целеви езици може да надхвърлят това ограничение.

За големи натоварвания от преводи:

- Превеждайте по-малко езици при всяко изпълнение.
- Използвайте флагове за съдържание, като например `-md`, `-nb`, или `-img`.
- Използвайте самостоятелно хостван изпълнител, когато размерът на хранилището или забавянето на модела правят хостваните изпълнители ненадеждни.

## Проверка в CI

Използвайте `co-op-review` когато заявката за изтегляне трябва да проверява генерираните преводи, без да извиква доставчици на LLM или Vision.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` е бета команда за детерминистична проверка. Проверките и схемата на изходните данни може да се променят, но командата е проектирана да бъде безопасна за CI, защото не записва файлове и не извиква доставчици на модели.
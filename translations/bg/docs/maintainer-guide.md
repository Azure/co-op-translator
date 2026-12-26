# Ръководство за поддържащите

Тази страница обобщава как са свързани API, CLI и сайтът с документацията.

## Граница на публичния API

Стабилният Python API се експортира от:

```python
co_op_translator.api
```

Публичният API е организиран около помощни функции за превод на съдържание, пренаписване на пътища, оркестриране на проекти и преглед:

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

`TranslationStateProvider` е границата за съхранение на данни за хоствани интеграции.
Той трябва да държи генерираните кандидати отделно от приетите базови версии, така че
необединен превод да не може да стане източник на истина.

Когато добавяте нови публични API, актуализирайте:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- съответните тестове на API в `tests/co_op_translator/`, например `test_api.py` или `test_review_api.py`

Избягвайте да документирате модулите от по-ниско ниво `core` като стабилен API, освен ако проектът не възнамерява да ги поддържа пряко.

## Точки за вход на CLI

Пакетът дефинира следните скриптове на Poetry:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` извършва маршрутизиране според името на скрипта:

- `translate` извиква `co_op_translator.cli.translate.translate_command`
- `evaluate` извиква `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` извиква `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` извиква `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` заобикаля `__main__.py` и извиква `co_op_translator.mcp.server:main` директно.

Когато добавяте или променяте опции на CLI, актуализирайте:

- съответната команда `src/co_op_translator/cli/*.py` команда
- `docs/cli.md`
- тестовете, свързани с CLI, ако поведението се променя

## MCP сървър

MCP сървърът е реализиран в:

```python
co_op_translator.mcp.server
```

Сървърът умишлено обгръща публичния Python API, вместо да извиква модулите `core` от по-ниско ниво. Запазете тази граница, за да споделят MCP клиентите, извикващите от Python и CLI едно и също поведение.

Когато добавяте или променяте MCP инструменти, актуализирайте:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` ако се промени повърхността на публичния API

Инструментите за превод в хранилището могат да бъдат извиквани от модели чрез MCP и могат да записват много файлове. Запазете `dry_run=True` като стойност по подразбиране и изисквайте `confirm_write=True` преди превод на проект без режим на пробно изпълнение.

## Поток на превода

Общият поток за превод на проект е следният:

1. Анализирайте аргументите на CLI или параметрите на API.
2. Проверете конфигурацията на LLM с `LLMConfig`.
3. Проверете конфигурирания доставчик на изображения, ако е избран превод на изображения.
4. Нормализирайте езиковите кодове.
5. Открийте псевдонимите на остарелите езикови папки.
6. Оценете обема на превода.
7. Актуализирайте езиковите/секции на курса в README, когато е приложимо.
8. Възложете превода на проекта на `ProjectTranslator`.
9. `ProjectTranslator` възлага обработката на файлове на `TranslationManager`.

`TranslationManager` е съставен от специализирани примеси за файлови типове:

- `ProjectMarkdownTranslationMixin` обработва четенето на Markdown файлове, превода на съдържание, пренаписването на пътища, метаданните, отказите от отговорност и записването.
- `ProjectNotebookTranslationMixin` обработва четенето на файлове на бележници, превода на Markdown клетки, пренаписването на пътища, метаданните, отказите от отговорност и записването.
- `ProjectImageTranslationMixin` обработва откриването на изображения, извличането на текст/и превода, записването на визуализирани изображения и метаданните.

API-тата за съдържание от по-ниско ниво пропускат работния поток на проекта:

1. `translate_markdown_content` и `translate_notebook_content` превеждат само съдържание в паметта.
2. `translate_image_content` превежда текст в едно изображение и връща визуализиран обект на изображение.
3. `rewrite_markdown_paths` и `rewrite_notebook_paths` са помощни функции за последваща обработка. Те не извършват превод и не записват файлове на проекта.

## Работен поток за преглед

Детерминистичният работен поток за преглед е следният:

1. Анализирайте аргументите на CLI или параметрите на API.
2. Нормализирайте поисканите езикови кодове.
3. Създайте една или повече цели за преглед от `root_dir`, `root_dirs`, или `groups`.
4. По избор ограничете изходните файлове с `--changed-from`.
5. Изпълнете детерминистични проверки на структурата, актуалността на превода, целостта на Markdown и локалните пътища към връзки/и изображения.
6. Изведете текстов резултат или Markdown във формат GitHub Flavored Markdown.
7. Излезте с грешка, ако бъдат открити проблеми при прегледа.

Работният поток за преглед не изисква API ключове и остава достъпен за локални проверки или CI на потребителите при изрично включване. Това хранилище не изпълнява `co-op-review` автоматично при всяка заявка за изтегляне.

## Актуализиране на фиксираните зависимости

След промяна на зависимост в `pyproject.toml`, изпълнете `poetry lock` и генерирайте отново двата експорта с `poetry-plugin-export`. Запазете SHA-256 хешовете.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

Запазете `az-ai-healthcheck[vision]` и `pyjwt[crypto]` в `requirements.txt` ако експортерът пропусне допълнителните имена. Изпълнете `python -m pytest tests/test_dependency_manifests.py` за да проверите версиите, хешовете и допълнителните зависимости спрямо заключващия файл.

Средите за компилация, документация и зареждане на Poetry имат отделни `requirements-*.in` файлове. За да обновите някой от тях, изпълнете командата в съответната `.txt` заглавна секция с `--upgrade`. Задачата за fuzz тестване използва колелото за Linux x86-64 за Python 3.12 в `requirements-fuzz.txt`.

## Сайт с документация

Сайтът с документацията се конфигурира чрез:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

Директорията `docs/` е каноничният източник на документацията. Не добавяйте нови ръководства за крайни потребители извън тази директория, освен ако проектът умишлено не въвежда друга публикувана документация.

Компилирайте локално:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

Прегледайте локално:

```bash
python -m mkdocs serve
```

Генерираният сайт се записва в `site/`, която се игнорира от git.

## Работен поток на GitHub Pages

`.github/workflows/docs.yml` компилира сайта при заявки за изтегляне и го разгръща при качвания в `main`.

Работният поток инсталира:

```bash
pip install --require-hashes -r requirements-docs.txt
```

Работният поток за документацията инсталира само инструментариума за документация. `mkdocs.yml` насочва `mkdocstrings` към `src/` за да могат страниците на публичния API да се визуализират от дървото с изходния код, без да се инсталира пълният набор от зависимости по време на изпълнение. Ако в бъдеще документацията на API изисква импортиране на незадължителни доставчици по време на компилацията, актуализирайте и `.github/workflows/docs.yml` това ръководство заедно.

## Критерии за качество на документацията

Преди да обедините промени в документацията, изпълнете:

```bash
python -m mkdocs build --strict
git diff --check
```

Използвайте строги компилации, така че неработещите връзки, невалидните записи за навигация и проблемите при визуализиране на API да бъдат открити навреме.
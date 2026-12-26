# Настанова супровідника

Ця сторінка підсумовує, як пов’язані API, CLI та сайт документації.

## Межа публічного API

Стабільний API Python експортується з:

```python
co_op_translator.api
```

Публічний API організовано навколо допоміжних засобів перекладу вмісту, переписування шляхів, оркестрації проєкту та рецензування:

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

`TranslationStateProvider` є межею збереження даних для інтеграцій із хостингом.
Він має зберігати згенеровані варіанти окремо від прийнятих базових версій, щоб
непідтверджений переклад не став джерелом істини.

Під час додавання нових публічних API оновлюйте:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- відповідні тести API у `tests/co_op_translator/`, наприклад `test_api.py` або `test_review_api.py`

Уникайте документування низькорівневих `core` модулів як стабільного API, якщо проєкт не має наміру безпосередньо їх підтримувати.

## Точки входу CLI

Пакет визначає такі скрипти Poetry:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` виконує диспетчеризацію за назвою скрипту:

- `translate` викликає `co_op_translator.cli.translate.translate_command`
- `evaluate` викликає `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` викликає `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` викликає `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` обходить `__main__.py` і викликає `co_op_translator.mcp.server:main` безпосередньо.

Під час додавання або зміни параметрів CLI оновлюйте:

- відповідну `src/co_op_translator/cli/*.py` команду
- `docs/cli.md`
- тести, пов’язані з CLI, якщо поведінка змінюється

## Сервер MCP

Сервер MCP реалізовано в:

```python
co_op_translator.mcp.server
```

Сервер навмисно обгортає публічний API Python, а не викликає низькорівневі `core` модулі. Зберігайте цю межу, щоб клієнти MCP, користувачі Python та CLI мали однакову поведінку.

Під час додавання або зміни інструментів MCP оновлюйте:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` якщо змінюється поверхня публічного API

Інструменти перекладу репозиторію можуть викликатися моделями через MCP і записувати багато файлів. Залишайте `dry_run=True` стандартним значенням і вимагайте `confirm_write=True` перед перекладом проєкту без режиму попереднього перегляду.

## Потік перекладу

Загальний потік перекладу проєкту:

1. Розібрати аргументи CLI або параметри API.
2. Перевірити конфігурацію LLM за допомогою `LLMConfig`.
3. Перевірити налаштованого постачальника зображень, якщо вибрано переклад зображень.
4. Нормалізувати коди мов.
5. Виявити застарілі псевдоніми мовних каталогів.
6. Оцінити обсяг перекладу.
7. Оновити мовні/розділи курсів у README, якщо це застосовно.
8. Делегувати переклад проєкту до `ProjectTranslator`.
9. `ProjectTranslator` делегує обробку файлів до `TranslationManager`.

`TranslationManager` складається зі спеціалізованих міксинів для типів файлів:

- `ProjectMarkdownTranslationMixin` обробляє читання файлів Markdown, переклад вмісту, переписування шляхів, метадані, застереження та запис.
- `ProjectNotebookTranslationMixin` обробляє читання файлів notebook, переклад комірок Markdown, переписування шляхів, метадані, застереження та запис.
- `ProjectImageTranslationMixin` обробляє пошук зображень, вилучення тексту/його переклад, запис відрендерених зображень і метадані.

Низькорівневі API для вмісту пропускають робочий процес проєкту:

1. `translate_markdown_content` і `translate_notebook_content` перекладають лише вміст у пам’яті.
2. `translate_image_content` перекладає текст в одному зображенні та повертає відрендерений об’єкт зображення.
3. `rewrite_markdown_paths` і `rewrite_notebook_paths` є явними допоміжними засобами постобробки. Вони не виконують переклад і не записують дані проєкту.

## Процес рецензування

Детермінований процес рецензування:

1. Розібрати аргументи CLI або параметри API.
2. Нормалізувати запитані коди мов.
3. Створити одну або кілька цілей рецензування з `root_dir`, `root_dirs`, або `groups`.
4. За бажанням обмежити вихідні файли за допомогою `--changed-from`.
5. Виконати детерміновані перевірки структури, актуальності перекладу, цілісності Markdown та локальних шляхів до посилань/і зображень.
6. Вивести текстовий результат або Markdown у форматі GitHub.
7. Завершитися з помилкою, якщо знайдено помилки рецензування.

Процес рецензування не потребує ключів API та залишається доступним для локальних перевірок або CI споживачів за їхнім бажанням. Цей репозиторій не запускає `co-op-review` автоматично під час кожного pull request.

## Оновлення зафіксованих залежностей

Після зміни залежності в `pyproject.toml`запустіть `poetry lock` і перегенеруйте обидва експорти за допомогою `poetry-plugin-export`. Збережіть хеші SHA-256.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

Залиште `az-ai-healthcheck[vision]` і `pyjwt[crypto]` у `requirements.txt` якщо експортер пропускає додаткові назви. Запустіть `python -m pytest tests/test_dependency_manifests.py` щоб звірити версії, хеші та додаткові залежності з lock-файлом.

Середовища збірки, документації та початкового завантаження Poetry мають окремі `requirements-*.in` файли. Щоб оновити одне з них, виконайте команду у відповідному `.txt` заголовку за допомогою `--upgrade`. Завдання fuzz використовує колесо Linux x86-64 для Python 3.12 у `requirements-fuzz.txt`.

## Сайт документації

Конфігурацію сайту документації задано в:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

Каталог `docs/` є канонічним джерелом документації. Не додавайте нові посібники для кінцевих користувачів за межами цього каталогу, якщо проєкт навмисно не створює ще одну опубліковану поверхню документації.

Зібрати локально:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

Переглянути локально:

```bash
python -m mkdocs serve
```

Згенерований сайт записується в `site/`, який ігнорується git.

## Робочий процес GitHub Pages

`.github/workflows/docs.yml` збирає сайт під час pull request і розгортає його під час push до `main`.

Робочий процес встановлює:

```bash
pip install --require-hashes -r requirements-docs.txt
```

Робочий процес документації встановлює лише інструментарій документації. `mkdocs.yml` вказує `mkdocstrings` на `src/` щоб сторінки публічного API можна було відобразити з дерева вихідного коду без встановлення повного набору залежностей середовища виконання. Якщо для майбутньої документації API потрібно буде імпортувати необов’язкові постачальники середовища виконання під час збірки, оновіть разом і `.github/workflows/docs.yml` та цей посібник.

## Критерії якості документації

Перш ніж зливати зміни документації, виконайте:

```bash
python -m mkdocs build --strict
git diff --check
```

Використовуйте суворий режим збірки, щоб непрацюючі посилання, недійсні записи навігації та проблеми рендерингу API виявлялися завчасно.
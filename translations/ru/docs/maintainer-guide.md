# Руководство сопровождающего

На этой странице кратко описано, как связаны API, CLI и сайт документации.

## Граница публичного API

Стабильный API Python экспортируется из:

```python
co_op_translator.api
```

Публичный API организован вокруг вспомогательных средств перевода содержимого, переписывания путей, оркестрации проектов и проверки:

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

`TranslationStateProvider` служит границей хранения данных для интеграций с размещёнными сервисами.
Он должен хранить сгенерированные варианты отдельно от принятых базовых версий, чтобы
непринятый перевод не мог стать источником истины.

При добавлении новых публичных API обновите:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- соответствующие тесты API в `tests/co_op_translator/`, например `test_api.py` или `test_review_api.py`

Не документируйте низкоуровневые `core` модули как стабильный API, если проект не намерен поддерживать их напрямую.

## Точки входа CLI

В пакете определены следующие скрипты Poetry:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` выполняет диспетчеризацию по имени скрипта:

- `translate` вызывает `co_op_translator.cli.translate.translate_command`
- `evaluate` вызывает `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` вызывает `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` вызывает `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` обходит `__main__.py` и напрямую вызывает `co_op_translator.mcp.server:main` .

При добавлении или изменении параметров CLI обновите:

- соответствующую `src/co_op_translator/cli/*.py` команду
- `docs/cli.md`
- тесты, связанные с CLI, если изменилось поведение

## Сервер MCP

Сервер MCP реализован в:

```python
co_op_translator.mcp.server
```

Сервер намеренно использует публичный API Python, а не вызывает низкоуровневые `core` модули. Сохраняйте эту границу, чтобы клиенты MCP, вызывающие Python и CLI работали одинаково.

При добавлении инструментов MCP или изменении существующих обновите:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` если изменяется поверхность публичного API

Инструменты перевода репозитория доступны моделям через MCP и могут записывать множество файлов. Используйте `dry_run=True` как значение по умолчанию и требуйте `confirm_write=True` перед переводом проекта без режима dry-run.

## Процесс перевода

Процесс перевода проекта на высоком уровне выглядит так:

1. Разобрать аргументы CLI или параметры API.
2. Проверить конфигурацию LLM с помощью `LLMConfig`.
3. Проверить настроенного поставщика изображений, если выбран перевод изображений.
4. Нормализовать коды языков.
5. Обнаружить псевдонимы устаревших папок языков.
6. Оценить объём перевода.
7. При необходимости обновить разделы языков/и курсов в README.
8. Передать перевод проекта в `ProjectTranslator`.
9. `ProjectTranslator` передаёт обработку файлов в `TranslationManager`.

`TranslationManager` составлен из специализированных примесей для разных типов файлов:

- `ProjectMarkdownTranslationMixin` обрабатывает чтение файлов Markdown, перевод содержимого, переписывание путей, метаданные, предупреждения и запись файлов.
- `ProjectNotebookTranslationMixin` обрабатывает чтение файлов ноутбуков, перевод ячеек Markdown, переписывание путей, метаданные, предупреждения и запись файлов.
- `ProjectImageTranslationMixin` обрабатывает поиск изображений, извлечение текста/и его перевод, запись обработанных изображений и метаданные.

Низкоуровневые API содержимого пропускают рабочий процесс проекта:

1. `translate_markdown_content` и `translate_notebook_content` переводят только содержимое в памяти.
2. `translate_image_content` переводит текст на одном изображении и возвращает объект обработанного изображения.
3. `rewrite_markdown_paths` и `rewrite_notebook_paths` являются явными вспомогательными средствами постобработки. Они не выполняют перевод и не записывают данные проекта.

## Процесс проверки

Детерминированный процесс проверки выглядит так:

1. Разобрать аргументы CLI или параметры API.
2. Нормализовать запрошенные коды языков.
3. Сформировать одну или несколько целей проверки из `root_dir`, `root_dirs`, или `groups`.
4. При необходимости ограничить набор исходных файлов с помощью `--changed-from`.
5. Выполнить детерминированные проверки структуры, актуальности перевода, целостности Markdown и локальных путей к/изображениям.
6. Вывести результат в виде обычного текста или Markdown в формате GitHub.
7. Завершить работу с ошибкой, если обнаружены ошибки проверки.

Для проверки не нужны ключи API; она доступна для локальных проверок и может быть включена в CI потребителей по их желанию. Этот репозиторий не запускает `co-op-review` автоматически при каждом запросе на слияние.

## Обновление зафиксированных зависимостей

После изменения зависимости в `pyproject.toml`выполните `poetry lock` и заново сгенерируйте оба экспорта с помощью `poetry-plugin-export`. Сохраняйте хеши SHA-256.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

Сохраните `az-ai-healthcheck[vision]` и `pyjwt[crypto]` в `requirements.txt` если экспортер не включит дополнительные имена. Выполните `python -m pytest tests/test_dependency_manifests.py` , чтобы сверить версии, хеши и дополнительные зависимости с файлом блокировки.

Для сред сборки, документации и начальной настройки Poetry используются отдельные `requirements-*.in` файлы. Чтобы обновить один из них, выполните команду из соответствующего заголовка `.txt` . Задача fuzz-тестирования использует колесо Linux x86-64 для Python 3.12 в `--upgrade`Документация `requirements-fuzz.txt`.

## Сайт документации

Конфигурация сайта документации задаётся в:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

Каталог `docs/` является каноническим источником документации. Не добавляйте новые руководства для конечных пользователей за пределами этого каталога, если только проект намеренно не создаёт ещё одну публикуемую площадку документации.

Соберите локально:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

Предварительный просмотр локально:

```bash
python -m mkdocs serve
```

Сгенерированный сайт записывается в `site/`, который исключён из системы контроля версий Git.

## Рабочий процесс GitHub Pages

`.github/workflows/docs.yml` собирает сайт при создании запросов на слияние и публикует его при отправке изменений в `main`.

Рабочий процесс устанавливает:

```bash
pip install --require-hashes -r requirements-docs.txt
```

Рабочий процесс документации устанавливает только набор инструментов для документации. `mkdocs.yml` ссылается `mkdocstrings` на `src/` чтобы страницы публичного API можно было сформировать из дерева исходного кода без установки полного набора зависимостей среды выполнения. Если для будущей документации API при сборке потребуется импортировать необязательные поставщики среды выполнения, обновите одновременно и `.github/workflows/docs.yml` и это руководство.

## Требования к качеству документации

Перед слиянием изменений документации выполните:

```bash
python -m mkdocs build --strict
git diff --check
```

Используйте строгий режим сборки, чтобы ошибки ссылок, недопустимые записи навигации и проблемы отображения API обнаруживались сразу.
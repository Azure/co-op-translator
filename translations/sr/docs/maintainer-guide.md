# Водич за одржаваоце

На овој страници је дат преглед повезаности API-ја, CLI-ја и сајта документације.

## Граница јавног API-ја

Стабилни Python API се извози из:

```python
co_op_translator.api
```

Јавни API је организован у помоћне функције за превођење садржаја, преписивање путања, оркестрацију пројеката и преглед:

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

`TranslationStateProvider` представља границу перзистентности за интеграције са хостингом.
Мора да држи генерисане кандидате одвојено од прихваћених основних верзија како
неприхваћени превод не би постао извор истине.

Приликом додавања нових јавних API-ја, ажурирајте:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- одговарајуће API тестове у `tests/co_op_translator/`, као што су `test_api.py` или `test_review_api.py`

Избегавајте да документујете модуле нижег нивоа `core` као стабилан API, осим ако пројекат намерава да их непосредно подржава.

## Улазне тачке CLI-ја

Пакет дефинише следеће Poetry скрипте:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` бира шта ће се покренути на основу назива скрипте:

- `translate` позива `co_op_translator.cli.translate.translate_command`
- `evaluate` позива `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` позива `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` позива `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` заобилази `__main__.py` и непосредно позива `co_op_translator.mcp.server:main` .

Приликом додавања или измене опција CLI-ја, ажурирајте:

- одговарајућу `src/co_op_translator/cli/*.py` команду
- `docs/cli.md`
- тестове повезане са CLI-јем, ако се понашање мења

## MCP сервер

MCP сервер је имплементиран у:

```python
co_op_translator.mcp.server
```

Сервер намерно обавија јавни Python API, уместо да позива модуле `core` нижег нивоа. Задржите ову границу како би MCP клијенти, Python позиваоци и CLI делили исто понашање.

Приликом додавања или измене MCP алата, ажурирајте:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` ако се површина јавног API-ја мења

Алати за превођење спремишта могу да се позивају моделом преко MCP-а и могу да уписују велики број датотека. Нека `dry_run=True` буде подразумевана поставка и захтевајте `confirm_write=True` пре превођења пројекта без пробног режима.

## Ток превођења

Ток превођења пројекта на високом нивоу је следећи:

1. Рашчланите аргументе CLI-ја или параметре API-ја.
2. Проверите конфигурацију LLM-а помоћу `LLMConfig`.
3. Проверите конфигурисаног добављача слика када је изабрано превођење слика.
4. Нормализујте језичке кодове.
5. Откријте старе алијасе директоријума језика.
6. Процените обим превођења.
7. Ажурирајте језичке одељке README-а/за курсеве, где је применљиво.
8. Проследите превођење пројекта функцији `ProjectTranslator`.
9. `ProjectTranslator` прослеђује обраду датотека функцији `TranslationManager`.

`TranslationManager` састављен је од миксина усмерених на појединачне типове датотека:

- `ProjectMarkdownTranslationMixin` обрађује читање Markdown датотека, превођење садржаја, преписивање путања, метаподатке, одрицања одговорности и уписивање.
- `ProjectNotebookTranslationMixin` обрађује читање датотека бележница, превођење Markdown ћелија, преписивање путања, метаподатке, одрицања одговорности и уписивање.
- `ProjectImageTranslationMixin` обрађује проналажење слика, издвајање текста/и превођење, уписивање приказаних слика и метаподатке.

API-ји за садржај нижег нивоа прескачу ток рада на нивоу пројекта:

1. `translate_markdown_content` и `translate_notebook_content` преводе само садржај у меморији.
2. `translate_image_content` преводи текст на једној слици и враћа приказани објекат слике.
3. `rewrite_markdown_paths` и `rewrite_notebook_paths` су изричито намењене помоћне функције за накнадну обраду. Не обављају превођење нити уписују измене у пројекат.

## Ток прегледа

Детерминистички ток прегледа је следећи:

1. Рашчланите аргументе CLI-ја или параметре API-ја.
2. Нормализујте тражене језичке кодове.
3. Направите један или више циљева прегледа на основу `root_dir`, `root_dirs`, или `groups`.
4. По жељи ограничите изворне датотеке помоћу `--changed-from`.
5. Покрените детерминистичке провере структуре, актуелности превода, интегритета Markdown-а и локалних путања/слика.
6. Одштампајте резултат као обичан текст или Markdown у GitHub формату.
7. Завршите рад са грешком ако су пронађене грешке при прегледу.

За ток прегледа нису потребни API кључеви; доступан је за локалне провере или за CI потрошача који се укључује по избору. Ово спремиште не покреће га `co-op-review` аутоматски при сваком захтеву за повлачење.

## Ажурирање закључаних зависности

Након измене зависности у `pyproject.toml`, покрените `poetry lock` и поново генеришите оба извоза помоћу `poetry-plugin-export`. Сачувајте SHA-256 хешеве.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

Задржите `az-ai-healthcheck[vision]` и `pyjwt[crypto]` у `requirements.txt` ако их извозник изостави. Покрените `python -m pytest tests/test_dependency_manifests.py` да бисте проверили верзије, хешеве и додатне зависности у односу на lock датотеку.

Окружења за изградњу, документацију и иницијализацију Poetry-ја имају засебне `requirements-*.in` датотеке. Да бисте освежили неку од њих, покрените команду у одговарајућем одељку `.txt` заглавља са `--upgrade`. Задатак fuzz користи Linux x86-64 wheel за Python 3.12 у `requirements-fuzz.txt`.

## Сајт документације

Конфигурација сајта документације је дефинисана у:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

Директоријум `docs/` је канонски извор документације. Не додајте нове водиче за крајње кориснике изван овог директоријума, осим ако пројекат намерно не уводи још једну објављену целину документације.

Локална изградња:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

Локални преглед:

```bash
python -m mkdocs serve
```

Генерисани сајт се уписује у `site/`, који Git игнорише.

## GitHub Pages ток рада

`.github/workflows/docs.yml` гради сајт при захтевима за повлачење и објављује га при слању измена у `main`.

Ток рада инсталира:

```bash
pip install --require-hashes -r requirements-docs.txt
```

Ток рада за документацију инсталира само алате за документацију. `mkdocs.yml` упућује `mkdocstrings` на `src/` како би странице јавног API-ја могле да се прикажу из стабла изворног кода без инсталирања целог скупа зависности за време извршавања. Ако будућа документација API-ја буде захтевала увоз опционих добављача за време извршавања током изградње, ажурирајте и `.github/workflows/docs.yml` и овај водич заједно.

## Стандарди квалитета документације

Пре спајања измена документације, покрените:

```bash
python -m mkdocs build --strict
git diff --check
```

Користите строгу изградњу како би неисправне везе, неважеће ставке навигације и проблеми са приказивањем API-ја били рано откривени.
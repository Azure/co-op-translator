# មគ្គុទ្ទេសក៍អ្នកថែទាំ

ទំព័រនេះសង្ខេបពីរបៀបដែល API, CLI និងគេហទំព័រឯកសារត្រូវបានភ្ជាប់គ្នា។

## ព្រំដែន API សាធារណៈ

API Python ដែលមានស្ថិរភាពត្រូវបាននាំចេញពី៖

```python
co_op_translator.api
```

API សាធារណៈត្រូវបានរៀបចំជា ឧបករណ៍ជំនួយបកប្រែមាតិកា ឧបករណ៍ជំនួយកែសម្រួលផ្លូវ ការរៀបចំដំណើរការគម្រោង និងការពិនិត្យឡើងវិញ៖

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

`TranslationStateProvider` គឺជាព្រំដែននៃការរក្សាទុកសម្រាប់ការរួមបញ្ចូលដែលបង្ហោះ។
វាត្រូវរក្សាបេក្ខភាពដែលបានបង្កើតឱ្យដាច់ដោយឡែកពីបន្ទាត់មូលដ្ឋានដែលបានទទួលយក ដើម្បីកុំឱ្យ
ការបកប្រែដែលមិនទាន់បានបញ្ចូលរួម ក្លាយជាប្រភពការពិត។

នៅពេលបន្ថែម API សាធារណៈថ្មី សូមធ្វើបច្ចុប្បន្នភាព៖

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- តេស្ត API ដែលពាក់ព័ន្ធនៅក្នុង `tests/co_op_translator/`ដូចជា `test_api.py` ឬ `test_review_api.py`

ជៀសវាងការចងក្រងឯកសារអំពីម៉ូឌុលកម្រិតទាប `core` ជាផ្នែកនៃ API ដែលមានស្ថិរភាព លុះត្រាតែគម្រោងមានបំណងគាំទ្រម៉ូឌុលទាំងនោះដោយផ្ទាល់។

## ចំណុចចូល CLI

កញ្ចប់នេះកំណត់ស្គ្រីប Poetry ដូចខាងក្រោម៖

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` បញ្ជូនការដំណើរការតាមឈ្មោះស្គ្រីប៖

- `translate` ហៅ `co_op_translator.cli.translate.translate_command`
- `evaluate` ហៅ `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` ហៅ `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` ហៅ `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` រំលង `__main__.py` ហើយហៅ `co_op_translator.mcp.server:main` ដោយផ្ទាល់។

នៅពេលបន្ថែម ឬកែប្រែជម្រើស CLI សូមធ្វើបច្ចុប្បន្នភាព៖

- ពាក្យបញ្ជា `src/co_op_translator/cli/*.py` ដែលពាក់ព័ន្ធ
- `docs/cli.md`
- តេស្តដែលទាក់ទងនឹង CLI ប្រសិនបើឥរិយាបថមានការផ្លាស់ប្តូរ

## ម៉ាស៊ីនមេ MCP

ម៉ាស៊ីនមេ MCP ត្រូវបានអនុវត្តនៅក្នុង៖

```python
co_op_translator.mcp.server
```

ម៉ាស៊ីនមេនេះមានចេតនាប្រើ API Python សាធារណៈជាស្រទាប់រុំ ជំនួសឱ្យការហៅ `core` ម៉ូឌុលកម្រិតទាប។ រក្សាព្រំដែននេះឱ្យនៅដដែល ដើម្បីឱ្យកម្មវិធីប្រើប្រាស់ MCP អ្នកហៅពី Python និង CLI មានឥរិយាបថដូចគ្នា។

នៅពេលបន្ថែម ឬកែប្រែឧបករណ៍ MCP សូមធ្វើបច្ចុប្បន្នភាព៖

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` ប្រសិនបើផ្ទៃ API សាធារណៈមានការផ្លាស់ប្តូរ

ឧបករណ៍បកប្រែឃ្លាំងកូដអាចត្រូវបានហៅដោយម៉ូដែលតាមរយៈ MCP ហើយអាចសរសេរឯកសារជាច្រើន។ កំណត់ `dry_run=True` ជាលំនាំដើម ហើយទាមទារ `confirm_write=True` មុនពេលបកប្រែគម្រោងដែលមិនមែនជាការដំណើរការសាកល្បងប៉ុណ្ណោះ។

## លំហូរការបកប្រែ

លំហូរបកប្រែគម្រោងកម្រិតខ្ពស់មានដូចខាងក្រោម៖

1. ញែកអាគុយម៉ង់ CLI ឬប៉ារ៉ាម៉ែត្រ API។
2. ផ្ទៀងផ្ទាត់ការកំណត់ LLM ដោយប្រើ `LLMConfig`.
3. ផ្ទៀងផ្ទាត់អ្នកផ្តល់សេវារូបភាពដែលបានកំណត់ នៅពេលជ្រើសរើសការបកប្រែរូបភាព។
4. ធ្វើឱ្យកូដភាសាមានទម្រង់ស្តង់ដារ។
5. រកឃើញឈ្មោះក្លែងក្លាយថតភាសាចាស់ៗ។
6. ប៉ាន់ប្រមាណបរិមាណការបកប្រែ។
7. ធ្វើបច្ចុប្បន្នភាពផ្នែកភាសា/និងវគ្គសិក្សានៅក្នុង README នៅពេលអាចអនុវត្តបាន។
8. ប្រគល់ការបកប្រែគម្រោងទៅឱ្យ `ProjectTranslator`.
9. `ProjectTranslator` ប្រគល់ការដំណើរការឯកសារទៅឱ្យ `TranslationManager`.

`TranslationManager` ត្រូវបានផ្សំពី mixin តាមប្រភេទឯកសារដែលផ្តោតជាក់លាក់៖

- `ProjectMarkdownTranslationMixin` គ្រប់គ្រងការអានឯកសារ Markdown ការបកប្រែមាតិកា ការកែសម្រួលផ្លូវ ទិន្នន័យមេតា សេចក្តីបដិសេធ និងការសរសេរឯកសារ។
- `ProjectNotebookTranslationMixin` គ្រប់គ្រងការអានឯកសារ notebook ការបកប្រែក្រឡា Markdown ការកែសម្រួលផ្លូវ ទិន្នន័យមេតា សេចក្តីបដិសេធ និងការសរសេរឯកសារ។
- `ProjectImageTranslationMixin` គ្រប់គ្រងការស្វែងរករូបភាព ការទាញយកអត្ថបទ/ការបកប្រែ ការសរសេររូបភាពដែលបានបង្ហាញ និងទិន្នន័យមេតា។

API មាតិកាកម្រិតទាបរំលងលំហូរការងារគម្រោង៖

1. `translate_markdown_content` និង `translate_notebook_content` បកប្រែមាតិកាក្នុងអង្គចងចាំតែប៉ុណ្ណោះ។
2. `translate_image_content` បកប្រែអត្ថបទក្នុងរូបភាពតែមួយ ហើយត្រឡប់វត្ថុរូបភាពដែលបានបង្ហាញ។
3. `rewrite_markdown_paths` និង `rewrite_notebook_paths` ជាឧបករណ៍ជំនួយដំណើរការក្រោយដែលកំណត់ច្បាស់លាស់។ ពួកវាមិនធ្វើការបកប្រែ និងមិនសរសេរឯកសារក្នុងគម្រោងទេ។

## លំហូរពិនិត្យឡើងវិញ

លំហូរពិនិត្យឡើងវិញដែលមានលទ្ធផលកំណត់ច្បាស់លាស់មានដូចខាងក្រោម៖

1. ញែកអាគុយម៉ង់ CLI ឬប៉ារ៉ាម៉ែត្រ API។
2. ធ្វើឱ្យកូដភាសាដែលបានស្នើសុំមានទម្រង់ស្តង់ដារ។
3. បង្កើតគោលដៅពិនិត្យឡើងវិញមួយ ឬច្រើនពី `root_dir`, `root_dirs`, ឬ `groups`.
4. កំណត់ឯកសារប្រភពតាមជម្រើសដោយប្រើ `--changed-from`.
5. ដំណើរការការត្រួតពិនិត្យដែលមានលទ្ធផលកំណត់ច្បាស់លាស់លើរចនាសម្ព័ន្ធ ភាពទាន់សម័យនៃការបកប្រែ ភាពត្រឹមត្រូវរបស់ Markdown និងតំណមូលដ្ឋាន/និងផ្លូវរូបភាព។
6. បង្ហាញលទ្ធផលជាអត្ថបទ ឬជា Markdown ទម្រង់ GitHub។
7. បញ្ចប់ដោយបរាជ័យ នៅពេលរកឃើញកំហុសក្នុងការពិនិត្យឡើងវិញ។

លំហូរពិនិត្យឡើងវិញមិនត្រូវការសោ API ទេ ហើយនៅតែអាចប្រើបានសម្រាប់ការត្រួតពិនិត្យក្នុងមូលដ្ឋាន ឬ CI របស់អ្នកប្រើប្រាស់ដែលជ្រើសរើសបើក។ ឃ្លាំងកូដនេះមិនដំណើរការ `co-op-review` ដោយស្វ័យប្រវត្តិនៅរាល់ pull request ទេ។

## ការធ្វើបច្ចុប្បន្នភាពភាពអាស្រ័យដែលបានបិទកំណែ

បន្ទាប់ពីផ្លាស់ប្តូរភាពអាស្រ័យនៅក្នុង `pyproject.toml`សូមដំណើរការ `poetry lock` ហើយបង្កើតការនាំចេញទាំងពីរឡើងវិញដោយប្រើ `poetry-plugin-export`។ រក្សាទុក hash SHA-256។

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

រក្សា `az-ai-healthcheck[vision]` និង `pyjwt[crypto]` នៅក្នុង `requirements.txt` ប្រសិនបើកម្មវិធីនាំចេញមិនបញ្ចូលឈ្មោះបន្ថែម។ ដំណើរការ `python -m pytest tests/test_dependency_manifests.py` ដើម្បីពិនិត្យកំណែ hash និងធាតុបន្ថែមធៀបនឹងឯកសារចាក់សោ។

បរិស្ថាន build ឯកសារណែនាំ និង bootstrap របស់ Poetry មានឯកសារ `requirements-*.in` ដាច់ដោយឡែកពីគ្នា។ ដើម្បីធ្វើបច្ចុប្បន្នភាពមួយ សូមដំណើរការពាក្យបញ្ជាក្នុង `.txt` ក្បាលផ្នែកដែលត្រូវគ្នា ដោយប្រើ `--upgrade`។ ការងារ fuzz ប្រើ wheel Linux x86-64 សម្រាប់ Python 3.12 នៅក្នុង `requirements-fuzz.txt`.

## គេហទំព័រឯកសារ

គេហទំព័រឯកសារត្រូវបានកំណត់រចនាសម្ព័ន្ធដោយ៖

```text
mkdocs.yml
requirements-docs.txt
docs/
```

ថត `docs/` គឺជាប្រភពឯកសារដែលមានសុពលភាពជាផ្លូវការ។ កុំបន្ថែមមគ្គុទ្ទេសក៍ថ្មីសម្រាប់អ្នកប្រើប្រាស់ចុងក្រោយនៅក្រៅថតនេះ លុះត្រាតែគម្រោងមានចេតនាបង្កើតផ្ទៃឯកសារបោះពុម្ពផ្សាយថ្មីមួយទៀត។

បង្កើតក្នុងមូលដ្ឋាន៖

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

មើលជាមុនក្នុងមូលដ្ឋាន៖

```bash
python -m mkdocs serve
```

គេហទំព័រដែលបានបង្កើតត្រូវបានសរសេរទៅក្នុង `site/`ដែលត្រូវបាន git មិនរាប់បញ្ចូល។

## លំហូរការងារ GitHub Pages

`.github/workflows/docs.yml` បង្កើតគេហទំព័រនៅលើ pull request ហើយដាក់ឱ្យប្រើនៅពេល push ទៅកាន់ `main`.

លំហូរការងារនេះដំឡើង៖

```bash
pip install --require-hashes -r requirements-docs.txt
```

លំហូរការងារឯកសារដំឡើងតែខ្សែឧបករណ៍សម្រាប់ឯកសារប៉ុណ្ណោះ។ `mkdocs.yml` ចង្អុល `mkdocstrings` ទៅកាន់ `src/` ដើម្បីឱ្យទំព័រ API សាធារណៈអាចបង្ហាញបានពីមែកធាងប្រភព ដោយមិនចាំបាច់ដំឡើងសំណុំភាពអាស្រ័យពេញលេញសម្រាប់ runtime។ ប្រសិនបើឯកសារ API នាពេលអនាគតតម្រូវឱ្យនាំចូលអ្នកផ្តល់សេវា runtime ជាជម្រើសក្នុងអំឡុងពេល build សូមធ្វើបច្ចុប្បន្នភាពទាំង `.github/workflows/docs.yml` និងមគ្គុទ្ទេសក៍នេះជាមួយគ្នា។

## កម្រិតគុណភាពឯកសារ

មុនពេលបញ្ចូលការផ្លាស់ប្តូរឯកសារ សូមដំណើរការ៖

```bash
python -m mkdocs build --strict
git diff --check
```

ប្រើ build តឹងរ៉ឹង ដើម្បីឱ្យតំណខូច ធាតុរុករកមិនត្រឹមត្រូវ និងបញ្ហាការបង្ហាញ API ត្រូវបានរកឃើញតាំងពីដំបូង។
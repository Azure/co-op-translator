# Prižiūrėtojo vadovas

Šiame puslapyje apžvelgiama, kaip susieti API, CLI ir dokumentacijos svetainė.

## Viešosios API ribos

Stabili Python API eksportuojama iš:

```python
co_op_translator.api
```

Viešoji API suskirstyta į turinio vertimo pagalbines funkcijas, kelių perrašymo pagalbines funkcijas, projektų valdymą ir peržiūrą:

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

`TranslationStateProvider` yra prieglobos integracijų duomenų saugojimo riba.
Ji turi atskirti sugeneruotus kandidatus nuo priimtų bazinių versijų, kad
nesujungtas vertimas netaptų tiesos šaltiniu.

Pridėdami naujų viešųjų API, atnaujinkite:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- susijusius API testus kataloge `tests/co_op_translator/`, pavyzdžiui, `test_api.py` arba `test_review_api.py`

Venkite dokumentuoti žemesnio lygio `core` modulius kaip stabilią API, nebent projektas ketina juos tiesiogiai palaikyti.

## CLI įėjimo taškai

Pakete apibrėžti šie Poetry scenarijai:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` parenka vykdomąją funkciją pagal scenarijaus pavadinimą:

- `translate` iškviečia `co_op_translator.cli.translate.translate_command`
- `evaluate` iškviečia `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` iškviečia `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` iškviečia `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` apeina `__main__.py` ir tiesiogiai iškviečia `co_op_translator.mcp.server:main` .

Pridėdami arba keisdami CLI parinktis, atnaujinkite:

- atitinkamą `src/co_op_translator/cli/*.py` komandą
- `docs/cli.md`
- su CLI susijusius testus, jei keičiasi veikimas

## MCP serveris

MCP serveris įgyvendintas faile:

```python
co_op_translator.mcp.server
```

Serveris sąmoningai apgaubia viešąją Python API, o ne iškviečia žemesnio lygio `core` modulius. Išlaikykite šią ribą, kad MCP klientai, Python naudotojai ir CLI veiktų vienodai.

Pridėdami arba keisdami MCP įrankius, atnaujinkite:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` jei keičiasi viešosios API apimtis

Vertimo įrankius saugykloje galima iškviesti naudojant modelį, pasitelkus MCP, ir jie gali įrašyti daug failų. Išlaikykite `dry_run=True` kaip numatytąjį režimą ir reikalaukite `confirm_write=True` prieš versdami projektą ne bandomuoju režimu.

## Vertimo eiga

Aukšto lygio projekto vertimo eiga:

1. Išanalizuokite CLI argumentus arba API parametrus.
2. Patikrinkite LLM konfigūraciją naudodami `LLMConfig`.
3. Jei pasirinktas vaizdų vertimas, patikrinkite sukonfigūruotą vaizdų teikėją.
4. Normalizuokite kalbų kodus.
5. Aptikite senus kalbų aplankų pavadinimų slapyvardžius.
6. Įvertinkite vertimo apimtį.
7. Atnaujinkite README kalbų/kursų skiltis, jei taikoma.
8. Perduokite projekto vertimą funkcijai `ProjectTranslator`.
9. `ProjectTranslator` perduoda failų apdorojimą funkcijai `TranslationManager`.

`TranslationManager` sudarytas iš specializuotų, konkretiems failų tipams skirtų mišinių:

- `ProjectMarkdownTranslationMixin` apdoroja Markdown failų skaitymą, turinio vertimą, kelių perrašymą, metaduomenis, atsakomybės apribojimus ir įrašymą.
- `ProjectNotebookTranslationMixin` apdoroja bloknotų failų skaitymą, Markdown langelių vertimą, kelių perrašymą, metaduomenis, atsakomybės apribojimus ir įrašymą.
- `ProjectImageTranslationMixin` apdoroja vaizdų paiešką, teksto išgavimą/ir vertimą, atvaizduotų vaizdų įrašymą bei metaduomenis.

Žemesnio lygio turinio API praleidžia projekto darbo eigą:

1. `translate_markdown_content` ir `translate_notebook_content` verčia tik atmintyje esantį turinį.
2. `translate_image_content` išverčia tekstą viename vaizde ir grąžina atvaizduoto vaizdo objektą.
3. `rewrite_markdown_paths` ir `rewrite_notebook_paths` yra aiškiai iškviečiamos poapdorojimo pagalbinės funkcijos. Jos neverčia ir neįrašo projekto failų.

## Peržiūros eiga

Deterministinė peržiūros eiga:

1. Išanalizuokite CLI argumentus arba API parametrus.
2. Normalizuokite prašomų kalbų kodus.
3. Sukurkite vieną ar daugiau peržiūros tikslų iš `root_dir`, `root_dirs`, arba `groups`.
4. Pasirinktinai apribokite šaltinio failus naudodami `--changed-from`.
5. Atlikite deterministines struktūros, vertimo aktualumo, Markdown vientisumo, vietinių nuorodų/ir vaizdų kelių patikras.
6. Išveskite tekstą arba „GitHub“ stiliaus Markdown formatą.
7. Užbaikite darbą su klaida, jei aptikta peržiūros klaidų.

Peržiūros eigai nereikia API raktų; ji ir toliau prieinama vietinėms patikroms arba pasirenkamoms vartotojų CI užduotims. Šioje saugykloje `co-op-review` ji nevykdoma automatiškai kiekvienoje pull request užklausoje.

## Prisegtųjų priklausomybių atnaujinimas

Pakeitę priklausomybę faile `pyproject.toml`, paleiskite `poetry lock` ir iš naujo sugeneruokite abu eksportus naudodami `poetry-plugin-export`. Išsaugokite SHA-256 maišas.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

Palikite `az-ai-healthcheck[vision]` ir `pyjwt[crypto]` faile `requirements.txt` jei eksportavimo įrankis praleidžia papildomus pavadinimus. Paleiskite `python -m pytest tests/test_dependency_manifests.py` kad patikrintumėte versijas, maišas ir papildomas priklausomybes pagal užrakinimo failą.

Aplinkos, skirtos kūrimui, dokumentacijai ir Poetry įkrovikliui, turi atskirus `requirements-*.in` failus. Norėdami atnaujinti vieną iš jų, paleiskite atitinkamoje antraštėje nurodytą `.txt` komandą su `--upgrade`. Fuzz testų užduotis naudoja Linux x86-64 ratą, skirtą Python 3.12, faile `requirements-fuzz.txt`.

## Dokumentacijos svetainė

Dokumentacijos svetainės konfigūraciją nustato:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

Katalogas `docs/` yra pagrindinis dokumentacijos šaltinis. Nedėkite naujų galutiniams naudotojams skirtų vadovų už šio katalogo ribų, nebent projektas sąmoningai sukuria kitą skelbiamą dokumentacijos vietą.

Sukurti vietoje:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

Peržiūrėti vietoje:

```bash
python -m mkdocs serve
```

Sugeneruota svetainė įrašoma į `site/`; šio katalogo Git neseka.

## „GitHub Pages“ darbo eiga

`.github/workflows/docs.yml` sukuria svetainę pull request užklausose ir ją paskelbia išsiuntus pakeitimus į `main`.

Darbo eiga įdiegia:

```bash
pip install --require-hashes -r requirements-docs.txt
```

Dokumentacijos darbo eiga įdiegia tik dokumentacijos įrankių grandinę. `mkdocs.yml` nukreipia `mkdocstrings` į `src/` kad viešosios API puslapius būtų galima atvaizduoti iš šaltinio medžio neįdiegus viso vykdymo aplinkos priklausomybių rinkinio. Jei ateityje API dokumentacijai kuriant reikės importuoti pasirenkamus vykdymo aplinkos teikėjus, atnaujinkite kartu ir `.github/workflows/docs.yml` ir šį vadovą.

## Dokumentacijos kokybės kartelė

Prieš sujungdami dokumentacijos pakeitimus, paleiskite:

```bash
python -m mkdocs build --strict
git diff --check
```

Naudokite griežtą kūrimo režimą, kad neveikiančios nuorodos, netinkami navigacijos įrašai ir API atvaizdavimo problemos būtų aptiktos iš anksto.
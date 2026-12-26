# Karbantartói útmutató

Ez az oldal összefoglalja, hogyan kapcsolódik egymáshoz az API, a CLI és a dokumentációs webhely.

## A nyilvános API határa

A stabil Python API exportálása innen történik:

```python
co_op_translator.api
```

A nyilvános API tartalomfordító segédfüggvényekből, útvonal-átíró segédfüggvényekből, projektkoordinációból és ellenőrzésből áll:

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

`TranslationStateProvider` a hosztolt integrációk perzisztenciahatára.
A generált javaslatokat külön kell kezelnie az elfogadott alapverzióktól, hogy egy
be nem olvasztott fordítás ne válhasson hiteles forrássá.

Új nyilvános API-k hozzáadásakor frissítsd a következőket:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- a releváns API-tesztek a következő helyen: `tests/co_op_translator/`, például `test_api.py` vagy `test_review_api.py`

Kerüld az alacsonyabb szintű `core` modulok stabil API-ként való dokumentálását, kivéve, ha a projekt közvetlen támogatásukat kívánja biztosítani.

## CLI-belépési pontok

A csomag a következő Poetry-szkripteket határozza meg:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` a szkript neve alapján irányítja a hívást:

- `translate` meghívja a következőt: `co_op_translator.cli.translate.translate_command`
- `evaluate` meghívja a következőt: `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` meghívja a következőt: `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` meghívja a következőt: `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` megkerüli a következőt: `__main__.py` és közvetlenül meghívja a következőt: `co_op_translator.mcp.server:main` .

CLI-beállítások hozzáadásakor vagy módosításakor frissítsd a következőket:

- a vonatkozó `src/co_op_translator/cli/*.py` parancsot
- `docs/cli.md`
- a CLI-hez kapcsolódó teszteket, ha változik a működés

## MCP-kiszolgáló

Az MCP-kiszolgáló megvalósítása itt található:

```python
co_op_translator.mcp.server
```

A kiszolgáló szándékosan az alacsonyabb szintű `core` modulok közvetlen hívása helyett a nyilvános Python API-t burkolja be. Tartsd fenn ezt a határt, hogy az MCP-kliensek, a Python-hívók és a CLI azonos módon működjenek.

MCP-eszközök hozzáadásakor vagy módosításakor frissítsd a következőket:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` ha változik a nyilvános API felülete

A tároló fordítóeszközei MCP-n keresztül modellből is meghívhatók, és számos fájlt írhatnak. Tartsd meg a `dry_run=True` beállítást alapértelmezettként, és követeld meg a `confirm_write=True` használatát a projekt nem próbaüzemű fordítása előtt.

## Fordítási folyamat

A projektfordítás magas szintű folyamata a következő:

1. Parancssori argumentumok vagy API-paraméterek feldolgozása.
2. Az LLM-konfiguráció ellenőrzése a következővel: `LLMConfig`.
3. A beállított képszolgáltató ellenőrzése, ha képfrodítást választottak.
4. Nyelvkódok normalizálása.
5. Régi nyelvmappa-aliasok felderítése.
6. A fordítási mennyiség becslése.
7. A README nyelvi/kurzusszakaszainak frissítése, ha alkalmazható.
8. A projekt fordításának átadása a következőnek: `ProjectTranslator`.
9. `ProjectTranslator` a fájlfeldolgozást a következőre bízza: `TranslationManager`.

`TranslationManager` célzott fájltípus-mixinek alkotják:

- `ProjectMarkdownTranslationMixin` Markdown-fájlok beolvasását, a tartalom fordítását, az útvonalak átírását, a metaadatokat, a jogi nyilatkozatokat és a fájlok írását kezeli.
- `ProjectNotebookTranslationMixin` Jegyzetfüzetfájlok beolvasását, a Markdown-cellák fordítását, az útvonalak átírását, a metaadatokat, a jogi nyilatkozatokat és a fájlok írását kezeli.
- `ProjectImageTranslationMixin` a képek felderítését és a szövegkinyerést/a fordítást, a renderelt képek írását és a metaadatokat kezeli.

Az alacsonyabb szintű tartalom-API-k kihagyják a projektfolyamatot:

1. `translate_markdown_content` és `translate_notebook_content` csak a memóriában lévő tartalmat fordítják.
2. `translate_image_content` egy képen lévő szöveget fordít le, és renderelt képobjektumot ad vissza.
3. `rewrite_markdown_paths` és `rewrite_notebook_paths` kifejezett utófeldolgozó segédfüggvények. Nem végeznek fordítást, és nem írnak a projektbe.

## Ellenőrzési folyamat

A determinisztikus ellenőrzési folyamat a következő:

1. Parancssori argumentumok vagy API-paraméterek feldolgozása.
2. A kért nyelvkódok normalizálása.
3. Egy vagy több ellenőrzési cél létrehozása a következőkből: `root_dir`, `root_dirs`, vagy `groups`.
4. A forrásfájlok opcionális korlátozása a következővel: `--changed-from`.
5. Döntéses ellenőrzések futtatása a szerkezetre, a fordítás naprakészségére, a Markdown épségére, valamint a helyi hivatkozásokra és/képutakra vonatkozóan.
6. Szöveges vagy GitHub-flavored Markdown-kimenet megjelenítése.
7. Sikertelen kilépés, ha az ellenőrzés hibákat talál.

Az ellenőrzési folyamathoz nincs szükség API-kulcsokra, ezért helyi ellenőrzésre vagy opcionális fogyasztói CI-re is használható. Ez a tároló nem futtatja automatikusan a `co-op-review` minden pull request esetén.

## Rögzített függőségek frissítése

A függőség módosítása után a következőben: `pyproject.toml`, futtasd a következőt: `poetry lock` és generáld újra mindkét exportot a következővel: `poetry-plugin-export`. Őrizd meg az SHA-256-kivonatokat.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

Tartsd meg a következőt: `az-ai-healthcheck[vision]` és a következőt: `pyjwt[crypto]` a következőben: `requirements.txt` , ha az exportáló kihagyja a további neveket. Futtasd a következőt: `python -m pytest tests/test_dependency_manifests.py` a verziók, kivonatok és kiegészítők lock fájllal való összevetéséhez.

A build-, dokumentációs és Poetry-bootstrap-környezetek külön `requirements-*.in` fájlokat használnak. Az egyik frissítéséhez futtasd a megfelelő `.txt` fejlécben szereplő parancsot a következővel: `--upgrade`. A fuzz-feladat a Python 3.12-höz készült Linux x86-64 wheel-t használja a következőben: `requirements-fuzz.txt`.

## Dokumentációs webhely

A dokumentációs webhely konfigurációja itt található:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

A `docs/` könyvtár a dokumentáció hivatalos forrása. Ne adj hozzá új, végfelhasználóknak szóló útmutatókat ezen a könyvtáron kívül, kivéve, ha a projekt szándékosan egy másik közzétett dokumentációs felületet hoz létre.

Helyi build:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

Helyi előnézet:

```bash
python -m mkdocs serve
```

A generált webhely ide kerül: `site/`, amit a git figyelmen kívül hagy.

## GitHub Pages munkafolyamat

`.github/workflows/docs.yml` pull requestek esetén buildeli a webhelyet, push esetén pedig telepíti a következőre: `main`.

A munkafolyamat a következőket telepíti:

```bash
pip install --require-hashes -r requirements-docs.txt
```

A dokumentációs munkafolyamat csak a dokumentációs eszközláncot telepíti. `mkdocs.yml` hivatkozik `mkdocstrings` a következőre: `src/` így a nyilvános API-oldalak a forrásfából jeleníthetők meg a teljes futásidejű függőségkészlet telepítése nélkül. Ha a jövőbeli API-dokumentáció a build során opcionális futásidejű szolgáltatók importálását igényli, frissítsd együtt a következőket: `.github/workflows/docs.yml` és ezt az útmutatót.

## Dokumentációs minőségi elvárások

A dokumentációs módosítások beolvasztása előtt futtasd a következőt:

```bash
python -m mkdocs build --strict
git diff --check
```

Használj szigorú buildet, hogy a hibás hivatkozások, érvénytelen navigációs bejegyzések és API-megjelenítési problémák időben kiderüljenek.
# Průvodce pro správce

Tato stránka shrnuje, jak spolu souvisejí API, CLI a web dokumentace.

## Rozhraní veřejného API

Stabilní Python API se exportuje z:

```python
co_op_translator.api
```

Veřejné API je rozděleno na pomocné funkce pro překlad obsahu, přepis cest, koordinaci projektů a kontrolu:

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

`TranslationStateProvider` je hranicí perzistence pro hostované integrace.
Musí oddělovat vygenerované kandidáty od přijatých výchozích verzí, aby se
nesloučený překlad nemohl stát zdrojem pravdy.

Při přidávání nových veřejných API aktualizujte:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- příslušné testy API v `tests/co_op_translator/`, například `test_api.py` nebo `test_review_api.py`

Nedokumentujte nízkoúrovňové `core` moduly jako stabilní API, pokud je projekt nemá v úmyslu přímo podporovat.

## Vstupní body CLI

Balíček definuje tyto skripty Poetry:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` provádí dispatch podle názvu skriptu:

- `translate` volá `co_op_translator.cli.translate.translate_command`
- `evaluate` volá `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` volá `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` volá `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` obchází `__main__.py` a volá `co_op_translator.mcp.server:main` přímo.

Při přidávání nebo změně možností CLI aktualizujte:

- příslušné `src/co_op_translator/cli/*.py` příkazy
- `docs/cli.md`
- testy související s CLI, pokud se změní chování

## Server MCP

Server MCP je implementován v:

```python
co_op_translator.mcp.server
```

Server záměrně obaluje veřejné Python API, místo aby volal nízkoúrovňové `core` moduly. Toto rozhraní zachovejte, aby klienti MCP, volající z Pythonu a CLI používali stejné chování.

Při přidávání nebo změně nástrojů MCP aktualizujte:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` pokud se změní rozhraní veřejného API

Nástroje pro překlad repozitáře lze volat z modelů přes MCP a mohou zapisovat do mnoha souborů. Ponechte `dry_run=True` jako výchozí a před `confirm_write=True` překladem projektu mimo režim dry-run jej vyžadujte.

## Průběh překladu

Průběh překladu projektu na vysoké úrovni je následující:

1. Analyzujte argumenty CLI nebo parametry API.
2. Ověřte konfiguraci LLM pomocí `LLMConfig`.
3. Pokud je vybrán překlad obrázků, ověřte nakonfigurovaného poskytovatele obrázků.
4. Normalizujte kódy jazyků.
5. Zjistěte aliasy starších jazykových složek.
6. Odhadněte objem překladu.
7. V případě potřeby aktualizujte jazykové sekce/kurzu v souboru README.
8. Delegujte překlad projektu na `ProjectTranslator`.
9. `ProjectTranslator` předává zpracování souborů `TranslationManager`.

`TranslationManager` se skládá ze specializovaných mixinů pro jednotlivé typy souborů:

- `ProjectMarkdownTranslationMixin` zpracovává čtení souborů Markdown, překlad obsahu, přepis cest, metadata, prohlášení a zápis.
- `ProjectNotebookTranslationMixin` zpracovává čtení souborů notebooků, překlad buněk Markdown, přepis cest, metadata, prohlášení a zápis.
- `ProjectImageTranslationMixin` zpracovává vyhledávání obrázků, extrakci textu/a překlad, zápis vykreslených obrázků a metadata.

Nízkoúrovňová API pro obsah obcházejí pracovní postup projektu:

1. `translate_markdown_content` a `translate_notebook_content` překládají pouze obsah v paměti.
2. `translate_image_content` překládá text v jednom obrázku a vrací vykreslený objekt obrázku.
3. `rewrite_markdown_paths` a `rewrite_notebook_paths` jsou explicitní pomocné funkce pro následné zpracování. Neprovádějí překlad ani zápis do projektu.

## Průběh kontroly

Deterministický průběh kontroly je následující:

1. Analyzujte argumenty CLI nebo parametry API.
2. Normalizujte požadované kódy jazyků.
3. Sestavte jeden nebo více cílů kontroly z `root_dir`, `root_dirs`, případně z `groups`.
4. Volitelně omezte zdrojové soubory pomocí `--changed-from`.
5. Spusťte deterministické kontroly struktury, aktuálnosti překladu, integrity Markdownu a místních cest k odkazům/obrázkům.
6. Vypište výstup buď jako prostý text, nebo jako Markdown ve stylu GitHubu.
7. Pokud jsou nalezeny chyby kontroly, skončete s chybovým kódem.

Průběh kontroly nevyžaduje klíče API a zůstává dostupný pro místní kontroly nebo volitelné CI uživatelů. Tento repozitář nespouští `co-op-review` automaticky při každém pull requestu.

## Aktualizace připnutých závislostí

Po změně závislosti v `pyproject.toml`spusťte `poetry lock` a znovu vygenerujte oba exporty pomocí `poetry-plugin-export`. Zachovejte kontrolní součty SHA-256.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

Ponechte `az-ai-healthcheck[vision]` a `pyjwt[crypto]` v `requirements.txt` pro případ, že exportér vynechá další názvy. Spusťte `python -m pytest tests/test_dependency_manifests.py` a ověřte verze, kontrolní součty a další závislosti podle souboru lock.

Prostředí pro sestavení, dokumentaci a zavádění Poetry mají samostatné soubory `requirements-*.in` . Chcete-li některý aktualizovat, spusťte příkaz uvedený v příslušné `.txt` hlavičce pomocí `--upgrade`. Úloha fuzz používá wheel pro Linux x86-64 a Python 3.12 v `requirements-fuzz.txt`.

## Web dokumentace

Konfigurace webu dokumentace je definována v:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

Adresář `docs/` je kanonickým zdrojem dokumentace. Nepřidávejte nové příručky pro koncové uživatele mimo tento adresář, pokud projekt záměrně nezavede další publikovanou plochu dokumentace.

Sestavení lokálně:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

Náhled lokálně:

```bash
python -m mkdocs serve
```

Vygenerovaný web se zapisuje do `site/`, který Git ignoruje.

## Pracovní postup GitHub Pages

`.github/workflows/docs.yml` sestavuje web při pull requestech a nasazuje jej při pushích do `main`.

Pracovní postup instaluje:

```bash
pip install --require-hashes -r requirements-docs.txt
```

Pracovní postup dokumentace instaluje pouze nástroje pro dokumentaci. `mkdocs.yml` směřuje `mkdocstrings` na `src/` aby bylo možné vykreslit stránky veřejného API ze zdrojového stromu bez instalace celé sady běhových závislostí. Pokud bude budoucí dokumentace API při sestavení vyžadovat import volitelných poskytovatelů běhu, aktualizujte společně `.github/workflows/docs.yml` i tuto příručku.

## Požadavky na kvalitu dokumentace

Před sloučením změn dokumentace spusťte:

```bash
python -m mkdocs build --strict
git diff --check
```

Používejte sestavení v přísném režimu, aby se včas odhalily nefunkční odkazy, neplatné položky navigace a problémy s vykreslováním API.
# Sprievodca pre správcov

Táto stránka sumarizuje, ako sú navzájom prepojené API, CLI a webová stránka dokumentácie.

## Hranica verejného API

Stabilné Python API sa exportuje z:

```python
co_op_translator.api
```

Verejné API je rozdelené na pomocné funkcie na preklad obsahu, prepisovanie ciest, orchestráciu projektu a kontrolu:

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

`TranslationStateProvider` je hranicou trvalého ukladania pre hostované integrácie.
Musí udržiavať vygenerované kandidáty oddelene od schválených základných verzií, aby sa
nezlúčený preklad nemohol stať zdrojom pravdy.

Pri pridávaní nových verejných API aktualizujte:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- príslušné testy API v `tests/co_op_translator/`napríklad `test_api.py` alebo `test_review_api.py`

Vyhnite sa dokumentovaniu modulov nižšej úrovne `core` ako stabilného API, pokiaľ ich projekt nemá v úmysle priamo podporovať.

## Vstupné body CLI

Balík definuje tieto skripty Poetry:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` dispečuje podľa názvu skriptu:

- `translate` volá `co_op_translator.cli.translate.translate_command`
- `evaluate` volá `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` volá `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` volá `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` obchádza `__main__.py` a volá `co_op_translator.mcp.server:main` priamo.

Pri pridávaní alebo zmene možností CLI aktualizujte:

- príslušný `src/co_op_translator/cli/*.py` príkaz
- `docs/cli.md`
- testy súvisiace s CLI, ak sa zmení správanie

## Server MCP

Server MCP je implementovaný v:

```python
co_op_translator.mcp.server
```

Server zámerne obaľuje verejné Python API namiesto priameho volania modulov nižšej úrovne `core` . Zachovajte túto hranicu, aby klienti MCP, volajúci Python a CLI mali rovnaké správanie.

Pri pridávaní alebo zmene nástrojov MCP aktualizujte:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` ak sa zmení verejný povrch API

Nástroje na preklad repozitára možno vyvolávať modelom cez MCP a môžu zapisovať do mnohých súborov. Ponechajte `dry_run=True` ako predvolenú možnosť a vyžadujte `confirm_write=True` pred prekladom projektu bez režimu dry-run.

## Tok prekladu

Vysokoúrovňový tok prekladu projektu je takýto:

1. Analyzujte argumenty CLI alebo parametre API.
2. Overte konfiguráciu LLM pomocou `LLMConfig`.
3. Overte nakonfigurovaného poskytovateľa obrázkov, ak je zvolený preklad obrázkov.
4. Normalizujte jazykové kódy.
5. Zistite aliasy starších jazykových priečinkov.
6. Odhadnite objem prekladu.
7. Aktualizujte jazykové sekcie README/kurzu, ak sa to týka.
8. Delegujte preklad projektu na `ProjectTranslator`.
9. `ProjectTranslator` deleguje spracovanie súborov na `TranslationManager`.

`TranslationManager` sa skladá z modulov mixinov zameraných na jednotlivé typy súborov:

- `ProjectMarkdownTranslationMixin` zabezpečuje čítanie súborov Markdown, preklad obsahu, prepisovanie ciest, metadáta, upozornenia a zápis.
- `ProjectNotebookTranslationMixin` zabezpečuje čítanie súborov notebookov, preklad buniek Markdown, prepisovanie ciest, metadáta, upozornenia a zápis.
- `ProjectImageTranslationMixin` zabezpečuje vyhľadávanie obrázkov a extrakciu textu/preklad, zápis vykreslených obrázkov a metadáta.

API obsahu nižšej úrovne vynechávajú pracovný postup projektu:

1. `translate_markdown_content` a `translate_notebook_content` prekladajú iba obsah v pamäti.
2. `translate_image_content` prekladá text na jednom obrázku a vracia vykreslený objekt obrázka.
3. `rewrite_markdown_paths` a `rewrite_notebook_paths` sú explicitné pomocné funkcie následného spracovania. Nevykonávajú preklad ani zápisy do projektu.

## Proces kontroly

Deterministický proces kontroly je takýto:

1. Analyzujte argumenty CLI alebo parametre API.
2. Normalizujte požadované jazykové kódy.
3. Vytvorte jeden alebo viac cieľov kontroly z `root_dir`, `root_dirs`, prípadne z `groups`.
4. Voliteľne obmedzte zdrojové súbory pomocou `--changed-from`.
5. Spustite deterministické kontroly štruktúry, aktuálnosti prekladu, integrity Markdownu a lokálnych odkazov na/obrázky.
6. Vypíšte buď textový výstup, alebo Markdown vo formáte GitHub Flavored Markdown.
7. Ak sa nájdu chyby kontroly, ukončite beh s chybovým kódom.

Proces kontroly nevyžaduje kľúče API a je k dispozícii na lokálne kontroly alebo na použitie v CI používateľov, ktorí sa preň rozhodnú. Tento repozitár nespúšťa `co-op-review` automaticky pri každom pull requeste.

## Aktualizácia pripnutých závislostí

Po zmene závislosti v `pyproject.toml`spustite `poetry lock` a znovu vygenerujte oba exporty pomocou `poetry-plugin-export`. Zachovajte hash SHA-256.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

Zachovajte `az-ai-healthcheck[vision]` a `pyjwt[crypto]` v `requirements.txt` ak exportér vynechá doplňujúce názvy. Spustite `python -m pytest tests/test_dependency_manifests.py` na overenie verzií, hashov a doplnkov oproti súboru zámku.

Prostredia zostavovania, dokumentácie a bootstrapu Poetry majú samostatné `requirements-*.in` súbory. Ak chcete obnoviť jedno z nich, spustite príkaz uvedený v príslušnej `.txt` hlavičke pomocou `--upgrade`. Úloha fuzz používa linuxový wheel x86-64 pre Python 3.12 v `requirements-fuzz.txt`.

## Webová stránka dokumentácie

Stránka docs sa konfiguruje pomocou:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

Adresár `docs/` je kanonickým zdrojom dokumentácie. Nepridávajte nové príručky pre koncových používateľov mimo tohto adresára, pokiaľ projekt zámerne nezavedie ďalšiu publikovanú dokumentačnú sekciu.

Zostavte lokálne:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

Zobrazte ukážku lokálne:

```bash
python -m mkdocs serve
```

Vygenerovaná stránka sa zapisuje do `site/`, ktorý Git ignoruje.

## Workflow GitHub Pages

`.github/workflows/docs.yml` zostavuje stránku pri pull requestoch a nasadzuje ju pri pushoch do `main`.

Workflow nainštaluje:

```bash
pip install --require-hashes -r requirements-docs.txt
```

Workflow dokumentácie inštaluje iba sadu nástrojov dokumentácie. `mkdocs.yml` odkazuje `mkdocstrings` na `src/` aby bolo možné vykresliť stránky verejného API zo stromu zdrojových kódov bez inštalácie úplnej sady runtime závislostí. Ak budú budúce dokumenty API vyžadovať importovanie voliteľných runtime poskytovateľov počas zostavovania, aktualizujte spoločne `.github/workflows/docs.yml` aj túto príručku.

## Požiadavky na kvalitu dokumentácie

Pred zlúčením zmien dokumentácie spustite:

```bash
python -m mkdocs build --strict
git diff --check
```

Používajte prísne zostavenia, aby sa nefunkčné odkazy, neplatné položky navigácie a problémy s vykresľovaním API odhalili včas.
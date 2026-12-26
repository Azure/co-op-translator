# Vodnik za vzdrževalce

Ta stran povzema, kako so povezani API, CLI in spletno mesto z dokumentacijo.

## Meja javnega API-ja

Stabilni Python API je izvožen iz:

```python
co_op_translator.api
```

Javni API je organiziran v pomočnike za prevajanje vsebine, prepisovanje poti, orkestracijo projektov in pregled:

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

`TranslationStateProvider` je meja trajnega shranjevanja za gostovane integracije.
Hraniti mora ustvarjene predloge ločeno od sprejetih osnovnih različic, da
nezdružen prevod ne more postati vir resnice.

Pri dodajanju novih javnih API-jev posodobite:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- ustrezne teste API-ja v `tests/co_op_translator/`, na primer `test_api.py` ali `test_review_api.py`

Izogibajte se dokumentiranju nižjenivojskih `core` modulov kot stabilnega API-ja, razen če jih projekt namerava neposredno podpirati.

## Vstopne točke CLI

Paket določa naslednje skripte Poetry:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` razpošilja klice glede na ime skripta:

- `translate` pokliče `co_op_translator.cli.translate.translate_command`
- `evaluate` pokliče `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` pokliče `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` pokliče `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` zaobide `__main__.py` in neposredno pokliče `co_op_translator.mcp.server:main` .

Pri dodajanju ali spreminjanju možnosti CLI posodobite:

- ustrezni `src/co_op_translator/cli/*.py` ukaz
- `docs/cli.md`
- teste, povezane s CLI, če se vedenje spremeni

## Strežnik MCP

Strežnik MCP je implementiran v:

```python
co_op_translator.mcp.server
```

Strežnik namerno ovija javni Python API, namesto da bi klical nižjenivojske `core` module. Ohranite to mejo, da bodo odjemalci MCP, klicatelji Python in CLI delovali enako.

Pri dodajanju ali spreminjanju orodij MCP posodobite:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` če se spremeni površina javnega API-ja

Orodja za prevajanje repozitorija je mogoče priklicati prek modela prek MCP in lahko zapisujejo veliko datotek. Ohranite `dry_run=True` kot privzeto in zahtevajte `confirm_write=True` pred prevajanjem projekta, ki ni v načinu dry-run.

## Potek prevajanja

Potek prevajanja projekta na visoki ravni je naslednji:

1. Razčlenite argumente CLI ali parametre API-ja.
2. Preverite konfiguracijo LLM z `LLMConfig`.
3. Preverite konfiguriranega ponudnika slik, kadar je izbrano prevajanje slik.
4. Normalizirajte jezikovne kode.
5. Zaznajte podedovane vzdevke map jezikov.
6. Ocenite obseg prevajanja.
7. posodobite razdelke README-ja o jezikih/in tečajih, kadar je to ustrezno.
8. Prenesite prevajanje projekta na `ProjectTranslator`.
9. `ProjectTranslator` prenese obdelavo datotek na `TranslationManager`.

`TranslationManager` je sestavljen iz namenskih miksinov za vrste datotek:

- `ProjectMarkdownTranslationMixin` obravnava branje datotek Markdown, prevajanje vsebine, prepisovanje poti, metapodatke, izjave o omejitvi odgovornosti in zapisovanje.
- `ProjectNotebookTranslationMixin` obravnava branje datotek zvezkov, prevajanje celic Markdown, prepisovanje poti, metapodatke, izjave o omejitvi odgovornosti in zapisovanje.
- `ProjectImageTranslationMixin` obravnava iskanje slik, pridobivanje besedila/prevajanje, zapis upodobljenih slik in metapodatke.

API-ji za vsebino nižje ravni preskočijo potek dela projekta:

1. `translate_markdown_content` in `translate_notebook_content` prevajata samo vsebino v pomnilniku.
2. `translate_image_content` prevede besedilo v eni sliki in vrne upodobljen slikovni objekt.
3. `rewrite_markdown_paths` in `rewrite_notebook_paths` sta izrecna pomočnika za naknadno obdelavo. Ne izvajata prevajanja in ne zapisujeta v projekt.

## Potek pregleda

Deterministični potek pregleda je naslednji:

1. Razčlenite argumente CLI ali parametre API-ja.
2. Normalizirajte zahtevane jezikovne kode.
3. Ustvarite enega ali več ciljev pregleda na podlagi `root_dir`, `root_dirs`ali `groups`.
4. Po želji omejite izvorne datoteke z `--changed-from`.
5. Zaženite deterministična preverjanja strukture, ažurnosti prevoda, celovitosti Markdowna ter lokalnih povezav in/poti do slik.
6. Izpišite besedilni izhod ali Markdown z okusom GitHuba.
7. Ob napakah pri pregledu zaključite z napako.

Potek pregleda ne zahteva ključev API-ja in je še naprej na voljo za lokalna preverjanja ali vključitev v CI uporabnikov po izbiri. Ta repozitorij ne izvaja `co-op-review` samodejno ob vsakem zahtevku za spajanje.

## Posodabljanje pripetih odvisnosti

Po spremembi odvisnosti v `pyproject.toml`zaženite `poetry lock` in znova ustvarite oba izvoza z `poetry-plugin-export`. Ohranite zgoščene vrednosti SHA-256.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

Ohranite `az-ai-healthcheck[vision]` in `pyjwt[crypto]` v `requirements.txt` , če izvoznik izpusti dodatna imena. Zaženite `python -m pytest tests/test_dependency_manifests.py` , da preverite različice, zgoščene vrednosti in dodatke glede na datoteko lock.

Okolja za gradnjo, dokumentacijo in zagonski program Poetry imajo ločene `requirements-*.in` datoteke. Če želite osvežiti eno, zaženite ukaz v ustrezni `.txt` glavi z `--upgrade`. Opravilo fuzz uporablja kolo Linux x86-64 za Python 3.12 v `requirements-fuzz.txt`.

## Spletno mesto z dokumentacijo

Spletno mesto z dokumentacijo je konfigurirano v:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

Mapa `docs/` je kanonični vir dokumentacije. Ne dodajajte novih priročnikov za končne uporabnike zunaj te mape, razen če projekt namerno uvede še eno objavljeno mesto z dokumentacijo.

Lokalna gradnja:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

Lokalni predogled:

```bash
python -m mkdocs serve
```

Ustvarjeno spletno mesto se zapiše v `site/`, ki ga git prezre.

## Potek GitHub Pages

`.github/workflows/docs.yml` zgradi spletno mesto ob zahtevkih za spajanje in ga objavi ob potiskih v `main`.

Potek dela namesti:

```bash
pip install --require-hashes -r requirements-docs.txt
```

Potek dela za dokumentacijo namesti samo nabor orodij za dokumentacijo. `mkdocs.yml` kaže `mkdocstrings` na `src/` , tako da je mogoče strani javnega API-ja upodobiti iz izvornega drevesa brez namestitve celotnega nabora izvajalnih odvisnosti. Če bodo prihodnji dokumenti API-ja med gradnjo zahtevali uvoz izbirnih izvajalnih ponudnikov, posodobite skupaj `.github/workflows/docs.yml` in ta vodnik.

## Merila kakovosti dokumentacije

Pred spajanjem sprememb dokumentacije zaženite:

```bash
python -m mkdocs build --strict
git diff --check
```

Uporabljajte stroge gradnje, da se napake v povezavah, neveljavni navigacijski vnosi in težave pri upodabljanju API-ja odkrijejo zgodaj.
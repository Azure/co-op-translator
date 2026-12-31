# Vodič za održavatelje

Ova stranica sažima kako su povezani API, CLI i web-mjesto s dokumentacijom.

## Granica javnog API-ja

Stabilni Python API izvozi se iz:

```python
co_op_translator.api
```

Javni API organiziran je u pomoćne funkcije za prevođenje sadržaja, prepisivanje putanja, orkestraciju projekata i pregled:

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

`TranslationStateProvider` predstavlja granicu trajne pohrane za integracije s hostanim uslugama.
Mora držati generirane prijedloge odvojeno od prihvaćenih osnovnih vrijednosti kako
neobjavljeni prijevod ne bi mogao postati izvor istine.

Prilikom dodavanja novih javnih API-ja ažurirajte:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- odgovarajuće API testove u `tests/co_op_translator/`kao što su `test_api.py` ili `test_review_api.py`

Izbjegavajte dokumentiranje nižerazinskih `core` modula kao stabilnog API-ja, osim ako ih projekt namjerava izravno podržavati.

## Ulazne točke CLI-ja

Paket definira ove Poetry skripte:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` usmjerava prema nazivu skripte:

- `translate` poziva `co_op_translator.cli.translate.translate_command`
- `evaluate` poziva `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` poziva `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` poziva `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` zaobilazi `__main__.py` i izravno poziva `co_op_translator.mcp.server:main` .

Prilikom dodavanja ili izmjene opcija CLI-ja ažurirajte:

- odgovarajuću `src/co_op_translator/cli/*.py` naredbu
- `docs/cli.md`
- testove povezane s CLI-jem, ako se ponašanje promijeni

## MCP poslužitelj

MCP poslužitelj implementiran je u:

```python
co_op_translator.mcp.server
```

Poslužitelj namjerno omata javni Python API umjesto da poziva nižerazinske `core` module. Očuvajte ovu granicu kako bi MCP klijenti, pozivatelji iz Pythona i CLI imali isto ponašanje.

Prilikom dodavanja ili izmjene MCP alata ažurirajte:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` ako se promijeni površina javnog API-ja

Alati za prevođenje repozitorija mogu se pozivati modelom putem MCP-a i mogu zapisivati mnogo datoteka. Zadržite `dry_run=True` kao zadanu vrijednost i zahtijevajte `confirm_write=True` prije prevođenja projekta koje nije probno.

## Tijek prevođenja

Visokorazinski tijek prevođenja projekta:

1. Raščlanite argumente CLI-ja ili parametre API-ja.
2. Provjerite konfiguraciju LLM-a pomoću `LLMConfig`.
3. Provjerite konfiguriranog davatelja slikovnih usluga ako je odabrano prevođenje slika.
4. Normalizirajte jezične kodove.
5. Otkrijte zastarjele pseudonime mapa jezika.
6. Procijenite obujam prevođenja.
7. Ažurirajte jezične odjeljke datoteke README/i odjeljke tečajeva kada je primjenjivo.
8. Delegirajte prevođenje projekta na `ProjectTranslator`.
9. `ProjectTranslator` delegira obradu datoteka na `TranslationManager`.

`TranslationManager` sastoji se od namjenskih mikseva za vrste datoteka:

- `ProjectMarkdownTranslationMixin` obrađuje čitanje Markdown datoteka, prevođenje sadržaja, prepisivanje putanja, metapodatke, izjave o odricanju odgovornosti i zapisivanje.
- `ProjectNotebookTranslationMixin` obrađuje čitanje datoteka bilježnica, prevođenje Markdown ćelija, prepisivanje putanja, metapodatke, izjave o odricanju odgovornosti i zapisivanje.
- `ProjectImageTranslationMixin` obrađuje pronalaženje slika, izdvajanje teksta,/prevođenje, zapisivanje prikazanih slika i metapodatke.

Nižerazinski API-ji za sadržaj preskaču tijek rada projekta:

1. `translate_markdown_content` i `translate_notebook_content` prevode samo sadržaj u memoriji.
2. `translate_image_content` prevodi tekst na jednoj slici i vraća objekt prikazane slike.
3. `rewrite_markdown_paths` i `rewrite_notebook_paths` izričite su pomoćne funkcije za naknadnu obradu. Ne obavljaju prevođenje ni zapisivanje u projekt.

## Tijek pregleda

Deterministički tijek pregleda:

1. Raščlanite argumente CLI-ja ili parametre API-ja.
2. Normalizirajte zatražene jezične kodove.
3. Izradite jedan ili više ciljeva pregleda na temelju `root_dir`, `root_dirs`, ili `groups`.
4. Po želji ograničite izvorne datoteke pomoću `--changed-from`.
5. Pokrenite determinističke provjere strukture, ažurnosti prijevoda, integriteta Markdowna te lokalnih poveznica i/putanja do slika.
6. Ispišite tekstualni izlaz ili Markdown oblikovan za GitHub.
7. Završite neuspješno ako se pronađu pogreške pregleda.

Tijek pregleda ne zahtijeva API ključeve i ostaje dostupan za lokalne provjere ili CI potrošača po izboru. Ovaj repozitorij ne pokreće `co-op-review` automatski pri svakom zahtjevu za povlačenje.

## Ažuriranje zakvačenih ovisnosti

Nakon izmjene ovisnosti u `pyproject.toml`pokrenite `poetry lock` i ponovno generirajte oba izvoza pomoću `poetry-plugin-export`. Sačuvajte SHA-256 sažetke.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

Zadržite `az-ai-healthcheck[vision]` i `pyjwt[crypto]` u `requirements.txt` ako ih izvoznik izostavi. Pokrenite `python -m pytest tests/test_dependency_manifests.py` kako biste provjerili verzije, sažetke i dodatne ovisnosti u odnosu na datoteku zaključavanja.

Okruženja za izgradnju, dokumentaciju i pokretanje Poetryja imaju zasebne `requirements-*.in` datoteke. Da biste osvježili jednu, pokrenite naredbu iz odgovarajućeg `.txt` zaglavlja pomoću `--upgrade`. Posao fuzz testiranja koristi Linux x86-64 kotač za Python 3.12 u `requirements-fuzz.txt`.

## Web-mjesto s dokumentacijom

Konfiguraciju web-mjesta s dokumentacijom određuju:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

Mapa `docs/` kanonski je izvor dokumentacije. Nemojte dodavati nove vodiče za krajnje korisnike izvan ove mape, osim ako projekt namjerno ne uvede još jedno objavljeno mjesto s dokumentacijom.

Izradite lokalno:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

Pregledajte lokalno:

```bash
python -m mkdocs serve
```

Generirano web-mjesto zapisuje se u `site/`, što Git zanemaruje.

## Tijek rada za GitHub Pages

`.github/workflows/docs.yml` izrađuje web-mjesto na zahtjevima za povlačenje i objavljuje ga pri slanju promjena u `main`.

Tijek rada instalira:

```bash
pip install --require-hashes -r requirements-docs.txt
```

Tijek rada za dokumentaciju instalira samo alatni lanac za dokumentaciju. `mkdocs.yml` upućuje `mkdocstrings` na `src/` kako bi se stranice javnog API-ja mogle prikazati iz izvornog stabla bez instaliranja cijelog skupa ovisnosti za vrijeme izvođenja. Ako buduća dokumentacija API-ja bude zahtijevala uvoz neobaveznih davatelja usluga za vrijeme izvođenja tijekom izgradnje, ažurirajte i `.github/workflows/docs.yml` i ovaj vodič.

## Kriteriji kvalitete dokumentacije

Prije spajanja izmjena dokumentacije pokrenite:

```bash
python -m mkdocs build --strict
git diff --check
```

Koristite stroge izgradnje kako bi se neispravne poveznice, nevaljani navigacijski unosi i problemi s prikazivanjem API-ja rano otkrili.
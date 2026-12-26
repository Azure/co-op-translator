# Handbok för underhållare

Den här sidan sammanfattar hur API:t, CLI:t och dokumentationswebbplatsen hänger ihop.

## Gränsen för det offentliga API:t

Det stabila Python-API:t exporteras från:

```python
co_op_translator.api
```

Det offentliga API:t är organiserat i hjälpfunktioner för innehållsöversättning, hjälpfunktioner för omskrivning av sökvägar, projektorkestrering och granskning:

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

`TranslationStateProvider` är lagringsgränsen för värdtjänstintegreringar.
Det måste hålla genererade kandidater åtskilda från accepterade baslinjer så att en
ointegrerad översättning inte kan bli sanningskälla.

När du lägger till nya offentliga API:er ska du uppdatera:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- relevanta API-tester under `tests/co_op_translator/`, till exempel `test_api.py` eller `test_review_api.py`

Undvik att dokumentera moduler på lägre nivå `core` som stabila API:er om projektet inte avser att stödja dem direkt.

## CLI-ingångspunkter

Paketet definierar följande Poetry-skript:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` skickar vidare baserat på skriptnamn:

- `translate` anropar `co_op_translator.cli.translate.translate_command`
- `evaluate` anropar `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` anropar `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` anropar `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` kringgår `__main__.py` och anropar `co_op_translator.mcp.server:main` direkt.

När du lägger till eller ändrar CLI-alternativ ska du uppdatera:

- relevanta `src/co_op_translator/cli/*.py` kommandotester
- `docs/cli.md`
- CLI-relaterade tester, om beteendet ändras

## MCP-server

MCP-servern implementeras i:

```python
co_op_translator.mcp.server
```

Servern omsluter avsiktligt det offentliga Python-API:t i stället för att anropa moduler på lägre nivå `core` . Behåll den här gränsen intakt så att MCP-klienter, Python-anropare och CLI:t har samma beteende.

När du lägger till eller ändrar MCP-verktyg ska du uppdatera:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` om den offentliga API-ytan ändras

Översättningsverktyg för kodförrådet kan anropas av modeller via MCP och kan skriva till många filer. Behåll `dry_run=True` som standard och kräv `confirm_write=True` före projektöversättning som inte körs i torrkörningsläge.

## Översättningsflöde

Det övergripande projektöversättningsflödet är:

1. Tolka CLI-argument eller API-parametrar.
2. Validera LLM-konfigurationen med `LLMConfig`.
3. Validera den konfigurerade bildleverantören när bildöversättning har valts.
4. Normalisera språkkoder.
5. Identifiera alias för äldre språkmappnamn.
6. Uppskatta översättningsvolymen.
7. Uppdatera språkavsnitten i README/kursavsnitten där så är tillämpligt.
8. Delegera projektöversättningen till `ProjectTranslator`.
9. `ProjectTranslator` delegerar filbearbetningen till `TranslationManager`.

`TranslationManager` består av fokuserade mixiner för filtyper:

- `ProjectMarkdownTranslationMixin` hanterar läsning av Markdown-filer, innehållsöversättning, omskrivning av sökvägar, metadata, ansvarsfriskrivningar och skrivning.
- `ProjectNotebookTranslationMixin` hanterar läsning av notebook-filer, översättning av Markdown-celler, omskrivning av sökvägar, metadata, ansvarsfriskrivningar och skrivning.
- `ProjectImageTranslationMixin` hanterar identifiering av bilder, texteextrahering/översättning, skrivning av renderade bilder och metadata.

De underliggande innehålls-API:erna hoppar över projektarbetsflödet:

1. `translate_markdown_content` och `translate_notebook_content` översätter endast innehåll i minnet.
2. `translate_image_content` översätter text i en enskild bild och returnerar ett renderat bildobjekt.
3. `rewrite_markdown_paths` och `rewrite_notebook_paths` är uttryckliga hjälpfunktioner för efterbearbetning. De utför ingen översättning och skriver inte till projektet.

## Granskningsflöde

Det deterministiska granskningsflödet är:

1. Tolka CLI-argument eller API-parametrar.
2. Normalisera begärda språkkoder.
3. Skapa ett eller flera granskningsmål från `root_dir`, `root_dirs`, eller `groups`.
4. Begränsa valfritt källfilerna med `--changed-from`.
5. Kör deterministiska kontroller av struktur, översättningens aktualitet, Markdown-integritet och lokala länkar/bildsökvägar.
6. Skriv ut antingen textutdata eller Markdown med GitHub-smak.
7. Avsluta med felstatus när granskningsfel hittas.

Granskningsflödet kräver inga API-nycklar och är fortsatt tillgängligt för lokala kontroller eller valfri CI hos konsumenter. Det här kodförrådet kör inte `co-op-review` automatiskt vid varje pull-begäran.

## Uppdatera låsta beroenden

När du har ändrat ett beroende i `pyproject.toml`kör du `poetry lock` och genererar om båda exporterna med `poetry-plugin-export`. Behåll SHA-256-hasharna.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

Behåll `az-ai-healthcheck[vision]` och `pyjwt[crypto]` i `requirements.txt` om exportören utelämnar de extra namnen. Kör `python -m pytest tests/test_dependency_manifests.py` för att kontrollera versionerna, hashvärdena och tilläggen mot låsfilen.

Bygg-, dokumentations- och Poetry-bootstrapmiljöerna har separata `requirements-*.in` filer. Om du vill uppdatera en av dem kör du kommandot i motsvarande `.txt` rubrik med `--upgrade`. Fuzz-jobbet använder Linux x86-64-hjulet för Python 3.12 i `requirements-fuzz.txt`.

## Dokumentationswebbplats

Dokumentationswebbplatsen konfigureras av:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

Den `docs/` katalogen är den kanoniska dokumentationskällan. Lägg inte till nya slutanvändarguider utanför den här katalogen om inte projektet avsiktligt inför en annan publicerad dokumentationsyta.

Bygg lokalt:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

Förhandsgranska lokalt:

```bash
python -m mkdocs serve
```

Den genererade webbplatsen skrivs till `site/`, som ignoreras av git.

## GitHub Pages-arbetsflöde

`.github/workflows/docs.yml` bygger webbplatsen vid pull-begäranden och distribuerar den vid pushar till `main`.

Arbetsflödet installerar:

```bash
pip install --require-hashes -r requirements-docs.txt
```

Dokumentationsarbetsflödet installerar endast dokumentationsverktygskedjan. `mkdocs.yml` pekar `mkdocstrings` på `src/` så att offentliga API-sidor kan renderas från källträdet utan att installera hela körningsberoendeuppsättningen. Om framtida API-dokumentation kräver import av valfria körningsleverantörer under bygget ska du uppdatera både `.github/workflows/docs.yml` och den här handboken tillsammans.

## Kvalitetskrav för dokumentation

Innan du sammanfogar dokumentationsändringar ska du köra:

```bash
python -m mkdocs build --strict
git diff --check
```

Använd strikta byggen så att trasiga länkar, ogiltiga navigeringsposter och problem med API-rendering upptäcks tidigt.
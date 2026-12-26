# Vedligeholdervejledning

Denne side opsummerer, hvordan API'en, CLI'en og dokumentationswebstedet er forbundet.

## Offentlig API-grænse

Den stabile Python-API eksporteres fra:

```python
co_op_translator.api
```

Den offentlige API er organiseret i hjælpefunktioner til indholdsoversættelse, omskrivning af stier, projektorkestrering og gennemgang:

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

`TranslationStateProvider` er grænsen for persistens i hostede integrationer.
Den skal holde genererede kandidater adskilt fra accepterede baselines, så en
ikke-sammenflettet oversættelse ikke kan blive sandhedskilden.

Når du tilføjer nye offentlige API'er, skal du opdatere:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- relevante API-tests under `tests/co_op_translator/`, f.eks. `test_api.py` eller `test_review_api.py`

Undgå at dokumentere moduler på lavere niveau `core` som stabil API, medmindre projektet har til hensigt at understøtte dem direkte.

## CLI-indgange

Pakken definerer disse Poetry-scripts:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` sender videre ud fra scriptnavnet:

- `translate` kalder `co_op_translator.cli.translate.translate_command`
- `evaluate` kalder `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` kalder `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` kalder `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` går uden om `__main__.py` og kalder `co_op_translator.mcp.server:main` direkte.

Når du tilføjer eller ændrer CLI-indstillinger, skal du opdatere:

- den relevante `src/co_op_translator/cli/*.py` kommando
- `docs/cli.md`
- CLI-relaterede tests, hvis funktionsmåden ændres

## MCP-server

MCP-serveren er implementeret i:

```python
co_op_translator.mcp.server
```

Serveren indpakker bevidst den offentlige Python-API i stedet for at kalde moduler på lavere niveau `core` . Bevar denne grænse, så MCP-klienter, Python-kaldere og CLI'en har samme funktionsmåde.

Når du tilføjer eller ændrer MCP-værktøjer, skal du opdatere:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` hvis den offentlige API-overflade ændres

Oversættelsesværktøjer til repositories kan kaldes af modeller via MCP og kan skrive til mange filer. Behold `dry_run=True` som standard, og kræv `confirm_write=True` før projektoversættelse uden dry-run.

## Oversættelsesflow

Det overordnede flow for projektoversættelse er:

1. Analysér CLI-argumenter eller API-parametre.
2. Validér LLM-konfigurationen med `LLMConfig`.
3. Validér den konfigurerede billedudbyder, når billedoversættelse er valgt.
4. Normalisér sprogkoder.
5. Find ældre aliaser for sprogmappen.
6. Estimér oversættelsesvolumen.
7. Opdatér README-afsnittene om sprog/og kurser, hvor det er relevant.
8. Uddelegér projektoversættelsen til `ProjectTranslator`.
9. `ProjectTranslator` uddelegerer filbehandlingen til `TranslationManager`.

`TranslationManager` er sammensat af specialiserede mixins til filtyper:

- `ProjectMarkdownTranslationMixin` håndterer læsning af Markdown-filer, indholdsoversættelse, omskrivning af stier, metadata, ansvarsfraskrivelser og skrivning.
- `ProjectNotebookTranslationMixin` håndterer læsning af notebook-filer, oversættelse af Markdown-celler, omskrivning af stier, metadata, ansvarsfraskrivelser og skrivning.
- `ProjectImageTranslationMixin` håndterer billedregistrering, tekstudtræk/og -oversættelse, skrivning af gengivne billeder samt metadata.

Indholds-API'erne på lavere niveau springer projektarbejdsgangen over:

1. `translate_markdown_content` og `translate_notebook_content` oversætter kun indhold i hukommelsen.
2. `translate_image_content` oversætter tekst i et enkelt billede og returnerer et gengivet billedobjekt.
3. `rewrite_markdown_paths` og `rewrite_notebook_paths` er eksplicitte hjælpefunktioner til efterbehandling. De udfører ingen oversættelse og skriver ikke til projekter.

## Gennemgangsflow

Det deterministiske gennemgangsflow er:

1. Analysér CLI-argumenter eller API-parametre.
2. Normalisér de ønskede sprogkoder.
3. Opret et eller flere gennemgangsmål ud fra `root_dir`, `root_dirs`, eller `groups`.
4. Begræns eventuelt kildefilerne med `--changed-from`.
5. Kør deterministiske kontroller af struktur, oversættelsens aktualitet, Markdown-integritet og lokale links/samt billedstier.
6. Udskriv enten tekst eller GitHub Flavored Markdown.
7. Afslut med fejlstatus, hvis der findes fejl i gennemgangen.

Gennemgangsflowet kræver ikke API-nøgler og er fortsat tilgængeligt til lokale kontroller eller tilvalgt CI hos forbrugere. Dette repository kører ikke `co-op-review` automatisk på hver pull request.

## Opdatering af fastlåste afhængigheder

Når du ændrer en afhængighed i `pyproject.toml`, skal du køre `poetry lock` og gendanne begge eksporter med `poetry-plugin-export`. Behold SHA-256-hashene.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

Behold `az-ai-healthcheck[vision]` og `pyjwt[crypto]` i `requirements.txt` , hvis eksportøren udelader de ekstra navne. Kør `python -m pytest tests/test_dependency_manifests.py` for at kontrollere versionerne, hashene og de ekstra afhængigheder i forhold til låsefilen.

Miljøerne til build, docs og Poetry-bootstrap har separate `requirements-*.in` filer. Hvis du vil opdatere et af dem, skal du køre kommandoen i den tilsvarende `.txt` header med `--upgrade`. Fuzz-jobbet bruger Linux x86-64-hjulet til Python 3.12 i `requirements-fuzz.txt`.

## Dokumentationswebsted

Dokumentationswebstedet konfigureres af:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

Mappen `docs/` er den kanoniske dokumentationskilde. Tilføj ikke nye vejledninger til slutbrugere uden for denne mappe, medmindre projektet bevidst indfører en anden offentlig dokumentationsflade.

Byg lokalt:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

Se en forhåndsvisning lokalt:

```bash
python -m mkdocs serve
```

Det genererede websted skrives til `site/`, som ignoreres af git.

## GitHub Pages-arbejdsgang

`.github/workflows/docs.yml` bygger webstedet på pull requests og publicerer det ved pushes til `main`.

Arbejdsgangen installerer:

```bash
pip install --require-hashes -r requirements-docs.txt
```

Dokumentationsarbejdsgangen installerer kun værktøjskæden til dokumentation. `mkdocs.yml` peger `mkdocstrings` på `src/` så offentlige API-sider kan gengives fra kildetræet uden at installere hele sættet af runtime-afhængigheder. Hvis API-dokumentationen fremover kræver, at valgfrie runtime-udbydere importeres under buildet, skal du opdatere både `.github/workflows/docs.yml` og denne vejledning samtidig.

## Kvalitetskrav til dokumentation

Kør følgende, før du fletter dokumentationsændringer:

```bash
python -m mkdocs build --strict
git diff --check
```

Brug strenge builds, så brudte links, ugyldige navigationsposter og problemer med API-gengivelse opdages tidligt.
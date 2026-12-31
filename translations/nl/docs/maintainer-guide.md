# Handleiding voor beheerders

Deze pagina geeft een overzicht van hoe de API, CLI en documentatiesite met elkaar verbonden zijn.

## Grens van de publieke API

De stabiele Python-API wordt geëxporteerd vanuit:

```python
co_op_translator.api
```

De publieke API is ingedeeld in hulpfuncties voor inhoudsvertaling, hulpfuncties voor het herschrijven van paden, projectorkestratie en beoordeling:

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

`TranslationStateProvider` vormt de persistentiegrens voor gehoste integraties.
Deze moet gegenereerde kandidaten gescheiden houden van geaccepteerde basisversies, zodat een
niet-samengevoegde vertaling niet de gezaghebbende bron kan worden.

Werk bij het toevoegen van nieuwe publieke API's het volgende bij:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- relevante API-tests onder `tests/co_op_translator/`, zoals `test_api.py` of `test_review_api.py`

Documenteer onderliggende `core` modules niet als stabiele API, tenzij het project van plan is deze rechtstreeks te ondersteunen.

## CLI-ingangspunten

Het pakket definieert deze Poetry-scripts:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` stuurt door op basis van de scriptnaam:

- `translate` roept aan: `co_op_translator.cli.translate.translate_command`
- `evaluate` roept aan: `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` roept aan: `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` roept aan: `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` omzeilt `__main__.py` en roept `co_op_translator.mcp.server:main` rechtstreeks aan.

Werk bij het toevoegen of wijzigen van CLI-opties het volgende bij:

- het betreffende `src/co_op_translator/cli/*.py` commando
- `docs/cli.md`
- CLI-gerelateerde tests, als het gedrag verandert

## MCP-server

De MCP-server is geïmplementeerd in:

```python
co_op_translator.mcp.server
```

De server gebruikt bewust de publieke Python-API in plaats van rechtstreeks onderliggende `core` modules aan te roepen. Houd deze grens intact, zodat MCP-clients, Python-aanroepers en de CLI hetzelfde gedrag delen.

Werk bij het toevoegen of wijzigen van MCP-tools het volgende bij:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` als de publieke API verandert

Tools voor repositoryvertaling kunnen via MCP door een model worden aangeroepen en kunnen veel bestanden schrijven. Behoud `dry_run=True` als standaard en vereis `confirm_write=True` voordat een projectvertaling zonder dry-run wordt uitgevoerd.

## Vertaalproces

Het vertaalproces voor projecten verloopt op hoofdlijnen als volgt:

1. Verwerk CLI-argumenten of API-parameters.
2. Valideer de LLM-configuratie met `LLMConfig`.
3. Valideer de geconfigureerde afbeeldingsprovider wanneer afbeeldingsvertaling is geselecteerd.
4. Normaliseer taalcodes.
5. Detecteer oude aliassen voor taalmappen.
6. Schat de omvang van de vertaling.
7. Werk waar van toepassing de README-taal/cursussecties bij.
8. Delegeer projectvertaling aan `ProjectTranslator`.
9. `ProjectTranslator` delegeert bestandsverwerking aan `TranslationManager`.

`TranslationManager` is samengesteld uit mixins voor specifieke bestandstypen:

- `ProjectMarkdownTranslationMixin` verzorgt het lezen van Markdown-bestanden, inhoudsvertaling, het herschrijven van paden, metadata, disclaimers en het schrijven van bestanden.
- `ProjectNotebookTranslationMixin` verzorgt het lezen van notebookbestanden, vertaling van Markdown-cellen, het herschrijven van paden, metadata, disclaimers en het schrijven van bestanden.
- `ProjectImageTranslationMixin` verzorgt het vinden van afbeeldingen, tekstextractie/vertaling, het schrijven van gerenderde afbeeldingen en metadata.

De onderliggende inhouds-API's slaan de projectworkflow over:

1. `translate_markdown_content` en `translate_notebook_content` vertalen alleen inhoud in het geheugen.
2. `translate_image_content` vertaalt tekst in één afbeelding en retourneert een gerenderd afbeeldingsobject.
3. `rewrite_markdown_paths` en `rewrite_notebook_paths` zijn specifieke hulpfuncties voor nabewerking. Ze vertalen niets en schrijven niets naar het project.

## Beoordelingsproces

Het deterministische beoordelingsproces verloopt als volgt:

1. Verwerk CLI-argumenten of API-parameters.
2. Normaliseer de aangevraagde taalcodes.
3. Stel een of meer beoordelingsdoelen samen op basis van `root_dir`, `root_dirs`, of `groups`.
4. Beperk optioneel de bronbestanden met `--changed-from`.
5. Voer deterministische controles uit op structuur, actualiteit van vertalingen, Markdown-integriteit en lokale link/afbeeldingspaden.
6. Geef tekstuitvoer of GitHub-flavored Markdown weer.
7. Sluit af met een foutstatus wanneer beoordelingsfouten worden gevonden.

Het beoordelingsproces vereist geen API-sleutels en blijft beschikbaar voor lokale controles of CI van gebruikers die daarvoor kiezen. Deze repository voert `co-op-review` niet automatisch uit bij elke pullrequest.

## Vastgezette afhankelijkheden bijwerken

Voer na het wijzigen van een afhankelijkheid in `pyproject.toml`, `poetry lock` uit en genereer beide exports opnieuw met `poetry-plugin-export`. Behoud de SHA-256-hashes.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

Behoud `az-ai-healthcheck[vision]` en `pyjwt[crypto]` in `requirements.txt` als de exporter de extra namen weglaat. Voer `python -m pytest tests/test_dependency_manifests.py` uit om de versies, hashes en extra's te controleren aan de hand van het lockbestand.

De build-, documentatie- en Poetry-bootstrapomgevingen hebben afzonderlijke `requirements-*.in` bestanden. Voer om er één te vernieuwen het commando in de bijbehorende `.txt` header uit met `--upgrade`. De fuzz-job gebruikt de Linux x86-64-wheel voor Python 3.12 in `requirements-fuzz.txt`.

## Documentatiesite

De documentatiesite wordt geconfigureerd door:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

De map `docs/` is de officiële documentatiebron. Voeg geen nieuwe handleidingen voor eindgebruikers buiten deze map toe, tenzij het project bewust een andere gepubliceerde documentatielocatie introduceert.

Lokaal bouwen:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

Lokaal bekijken:

```bash
python -m mkdocs serve
```

De gegenereerde site wordt weggeschreven naar `site/`, dat door git wordt genegeerd.

## GitHub Pages-workflow

`.github/workflows/docs.yml` bouwt de site bij pullrequests en publiceert deze bij pushes naar `main`.

De workflow installeert:

```bash
pip install --require-hashes -r requirements-docs.txt
```

De documentatieworkflow installeert alleen de documentatietoolchain. `mkdocs.yml` laat `mkdocstrings` verwijzen naar `src/` zodat publieke API-pagina's vanuit de broncode kunnen worden gerenderd zonder de volledige set runtime-afhankelijkheden te installeren. Als toekomstige API-documentatie vereist dat optionele runtime-providers tijdens de build worden geïmporteerd, werk dan zowel `.github/workflows/docs.yml` als deze handleiding bij.

## Kwaliteitsnorm voor documentatie

Voer het volgende uit voordat je documentatiewijzigingen samenvoegt:

```bash
python -m mkdocs build --strict
git diff --check
```

Gebruik strikte builds zodat defecte links, ongeldige navigatie-items en problemen met API-rendering vroegtijdig tot fouten leiden.
# Vedlikeholderveiledning

Denne siden oppsummerer hvordan API-et, CLI-et og dokumentasjonsnettstedet henger sammen.

## Offentlig API-grense

Det stabile Python-API-et eksporteres fra:

```python
co_op_translator.api
```

Det offentlige API-et er organisert i hjelpefunksjoner for innholdsoversettelse, omskriving av baner, prosjektorkestrering og gjennomgang:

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

`TranslationStateProvider` er persistensgrensen for integrasjoner som driftes eksternt.
Det må holde genererte forslag adskilt fra godkjente grunnlinjer, slik at en
ikke-sammenslått oversettelse ikke kan bli den autoritative kilden.

Når du legger til nye offentlige API-er, må du oppdatere:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- relevante API-tester under `tests/co_op_translator/`, for eksempel `test_api.py` eller `test_review_api.py`

Unngå å dokumentere moduler på lavere nivå som et stabilt API `core` med mindre prosjektet har til hensikt å støtte dem direkte.

## CLI-inngangspunkter

Pakken definerer disse Poetry-skriptene:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` sender videre basert på skriptnavnet:

- `translate` kaller `co_op_translator.cli.translate.translate_command`
- `evaluate` kaller `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` kaller `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` kaller `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` går utenom `__main__.py` og kaller `co_op_translator.mcp.server:main` direkte.

Når du legger til eller endrer CLI-alternativer, må du oppdatere:

- de relevante `src/co_op_translator/cli/*.py` kommando
- `docs/cli.md`
- CLI-relaterte tester hvis oppførselen endres

## MCP-server

MCP-serveren er implementert i:

```python
co_op_translator.mcp.server
```

Serveren bruker med hensikt det offentlige Python-API-et som et omslag i stedet for å kalle moduler på lavere nivå `core` . Behold denne grensen slik at MCP-klienter, Python-kallere og CLI-et har samme oppførsel.

Når du legger til eller endrer MCP-verktøy, må du oppdatere:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` hvis den offentlige API-flaten endres

Verktøyene for oversettelse av repositoriet kan kalles av modeller via MCP og kan skrive til mange filer. Behold `dry_run=True` som standard, og krev `confirm_write=True` før prosjektoversettelse uten tørrkjøring.

## Oversettelsesflyt

Den overordnede flyten for prosjektoversettelse er:

1. Analyser CLI-argumenter eller API-parametere.
2. Valider LLM-konfigurasjonen med `LLMConfig`.
3. Valider den konfigurerte bildeleverandøren når bildeoversettelse er valgt.
4. Normaliser språkkoder.
5. Finn aliaser for eldre språkmapper.
6. Beregn oversettelsesvolumet.
7. Oppdater språkseksjonene i README/for kurs når det er aktuelt.
8. Overlat prosjektoversettelsen til `ProjectTranslator`.
9. `ProjectTranslator` delegerer filbehandlingen til `TranslationManager`.

`TranslationManager` er satt sammen av spesialiserte miksiner for filtyper:

- `ProjectMarkdownTranslationMixin` håndterer lesing av Markdown-filer, innholdsoversettelse, omskriving av baner, metadata, ansvarsfraskrivelser og skriving.
- `ProjectNotebookTranslationMixin` håndterer lesing av notatbokfiler, oversettelse av Markdown-celler, omskriving av baner, metadata, ansvarsfraskrivelser og skriving.
- `ProjectImageTranslationMixin` håndterer oppdagelse av bilder, uttrekk av tekst/oversettelse, skriving av gjengitte bilder og metadata.

API-ene på lavere nivå for innhold hopper over prosjektarbeidsflyten:

1. `translate_markdown_content` og `translate_notebook_content` oversetter bare innhold i minnet.
2. `translate_image_content` oversetter tekst i ett enkelt bilde og returnerer et gjengitt bildeobjekt.
3. `rewrite_markdown_paths` og `rewrite_notebook_paths` er eksplisitte hjelpefunksjoner for etterbehandling. De utfører ingen oversettelse og skriver ikke til prosjekter.

## Gjennomgangsflyt

Den deterministiske gjennomgangsflyten er:

1. Analyser CLI-argumenter eller API-parametere.
2. Normaliser de forespurte språkkodene.
3. Bygg ett eller flere mål for gjennomgang fra `root_dir`, `root_dirs`, eller `groups`.
4. Begrens eventuelt kildefilene med `--changed-from`.
5. Kjør deterministiske kontroller av struktur, oversettelsens aktualitet, Markdown-integritet og lokale lenker/og bildefilstier.
6. Skriv ut enten ren tekst eller GitHub-smaksatt Markdown.
7. Avslutt med feilstatus hvis det finnes feil i gjennomgangen.

Gjennomgangsflyten krever ikke API-nøkler og er fortsatt tilgjengelig for lokale kontroller eller forbruker-CI som velges aktivt. Dette repositoriet kjører ikke `co-op-review` automatisk ved hver pull-forespørsel.

## Oppdatere låste avhengigheter

Når du har endret en avhengighet i `pyproject.toml`, kjør `poetry lock` og generer begge eksportene på nytt med `poetry-plugin-export`. Behold SHA-256-kontrollsummene.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

Behold `az-ai-healthcheck[vision]` og `pyjwt[crypto]` i `requirements.txt` hvis eksportøren utelater de ekstra navnene. Kjør `python -m pytest tests/test_dependency_manifests.py` for å kontrollere versjonene, kontrollsummene og ekstravalgene mot låsefilen.

Bygge-, dokumentasjons- og Poetry-bootstrap-miljøene har separate `requirements-*.in` filer. Hvis du vil oppdatere en av dem, kjører du kommandoen i den tilhørende `.txt` overskriften med `--upgrade`. Fuzz-jobben bruker Linux x86-64-hjulet for Python 3.12 i `requirements-fuzz.txt`.

## Dokumentasjonsnettsted

Dokumentasjonsnettstedet konfigureres av:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

Katalogen `docs/` er den autoritative kilden for dokumentasjonen. Ikke legg til nye veiledninger for sluttbrukere utenfor denne katalogen med mindre prosjektet bevisst innfører en annen publisert dokumentasjonsflate.

Bygg lokalt:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

Forhåndsvis lokalt:

```bash
python -m mkdocs serve
```

, som ignoreres av git. `site/`GitHub Pages-arbeidsflyt

## GitHub Pages-arbeidsflyt

`.github/workflows/docs.yml` bygger nettstedet ved pull-forespørsler og distribuerer det ved push til `main`.

Arbeidsflyten installerer:

```bash
pip install --require-hashes -r requirements-docs.txt
```

Dokumentasjonsarbeidsflyten installerer bare verktøykjeden for dokumentasjon. `mkdocs.yml` peker `mkdocstrings` på `src/` slik at sider for offentlige API-er kan gjengis fra kildetreet uten å installere hele settet med kjøretidsavhengigheter. Hvis fremtidig API-dokumentasjon krever import av valgfrie kjøretidsleverandører under byggingen, må du oppdatere både `.github/workflows/docs.yml` og denne veiledningen samtidig.

## Krav til dokumentasjonskvalitet

Før du slår sammen dokumentasjonsendringer, kjør:

```bash
python -m mkdocs build --strict
git diff --check
```

Bruk strenge bygg slik at ødelagte lenker, ugyldige navigasjonsoppføringer og problemer med API-gjengivelse oppdages tidlig.
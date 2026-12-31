# Leitfaden für Maintainer

Diese Seite fasst zusammen, wie API, CLI und Dokumentationswebsite miteinander verbunden sind.

## Grenze der öffentlichen API

Die stabile Python-API wird exportiert aus:

```python
co_op_translator.api
```

Die öffentliche API ist in Hilfsfunktionen für die Inhaltsübersetzung, Hilfsfunktionen zur Pfadumschreibung, die Projektorchestrierung und die Überprüfung gegliedert:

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

`TranslationStateProvider` ist die Persistenzgrenze für gehostete Integrationen.
Sie muss generierte Vorschläge von akzeptierten Ausgangswerten getrennt halten, damit
eine nicht zusammengeführte Übersetzung nicht zur maßgeblichen Quelle werden kann.

Wenn du neue öffentliche APIs hinzufügst, aktualisiere:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- die relevanten API-Tests unter `tests/co_op_translator/`, zum Beispiel `test_api.py` oder `test_review_api.py`

Vermeide es, untergeordnete `core` Module als stabile API zu dokumentieren, sofern das Projekt nicht beabsichtigt, sie direkt zu unterstützen.

## CLI-Einstiegspunkte

Das Paket definiert diese Poetry-Skripte:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` leitet anhand des Skriptnamens weiter:

- `translate` ruft `co_op_translator.cli.translate.translate_command`
- `evaluate` ruft `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` ruft `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` ruft `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` umgeht `__main__.py` und ruft `co_op_translator.mcp.server:main` direkt auf.

Wenn du CLI-Optionen hinzufügst oder änderst, aktualisiere:

- den entsprechenden `src/co_op_translator/cli/*.py` Befehl
- `docs/cli.md`
- CLI-bezogene Tests, sofern sich das Verhalten ändert

## MCP-Server

Der MCP-Server ist implementiert in:

```python
co_op_translator.mcp.server
```

Der Server bindet absichtlich die öffentliche Python-API ein, statt untergeordnete `core` Module aufzurufen. Behalte diese Abgrenzung bei, damit MCP-Clients, Python-Aufrufer und die CLI dasselbe Verhalten aufweisen.

Wenn du MCP-Tools hinzufügst oder änderst, aktualisiere:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` wenn sich die öffentliche API-Oberfläche ändert

Die Repository-Übersetzungstools können über MCP von Modellen aufgerufen werden und viele Dateien ändern. Behalte `dry_run=True` als Standard bei und verlange `confirm_write=True` vor einer Projektübersetzung, die nicht im Dry-Run-Modus ausgeführt wird.

## Übersetzungsablauf

Der übergeordnete Ablauf für die Projektübersetzung ist:

1. CLI-Argumente oder API-Parameter parsen.
2. Die LLM-Konfiguration mit `LLMConfig`.
3. Den konfigurierten Bildanbieter validieren, wenn eine Bildübersetzung ausgewählt wurde.
4. Sprachcodes vereinheitlichen.
5. Aliase älterer Sprachordner erkennen.
6. Das Übersetzungsvolumen schätzen.
7. Die README-Sprach-/Kursabschnitte aktualisieren, sofern zutreffend.
8. Die Projektübersetzung delegieren an `ProjectTranslator`.
9. `ProjectTranslator` delegiert die Dateiverarbeitung an `TranslationManager`.

`TranslationManager` setzt sich aus spezialisierten Mixins für Dateitypen zusammen:

- `ProjectMarkdownTranslationMixin` verarbeitet das Lesen von Markdown-Dateien, die Inhaltsübersetzung, die Pfadumschreibung, Metadaten, Haftungsausschlüsse und das Schreiben.
- `ProjectNotebookTranslationMixin` verarbeitet das Lesen von Notebook-Dateien, die Übersetzung von Markdown-Zellen, die Pfadumschreibung, Metadaten, Haftungsausschlüsse und das Schreiben.
- `ProjectImageTranslationMixin` verarbeitet das Auffinden von Bildern und die Textextraktion/übersetzung, das Schreiben gerenderter Bilder und Metadaten.

Die untergeordneten Inhalts-APIs überspringen den Projektworkflow:

1. `translate_markdown_content` und `translate_notebook_content` übersetzen ausschließlich Inhalte im Arbeitsspeicher.
2. `translate_image_content` übersetzt den Text in einem einzelnen Bild und gibt ein gerendertes Bildobjekt zurück.
3. `rewrite_markdown_paths` und `rewrite_notebook_paths` sind explizite Hilfsfunktionen für die Nachverarbeitung. Sie führen weder Übersetzungen noch Schreibvorgänge am Projekt aus.

## Überprüfungsablauf

Der deterministische Überprüfungsablauf ist:

1. CLI-Argumente oder API-Parameter parsen.
2. Angeforderte Sprachcodes vereinheitlichen.
3. Ein oder mehrere Prüfziele erstellen aus `root_dir`, `root_dirs`, oder `groups`.
4. Quelldateien bei Bedarf mit `--changed-from`.
5. Deterministische Prüfungen der Struktur, Aktualität der Übersetzungen, Markdown-Integrität sowie lokaler Link- und/Bildpfade ausführen.
6. Entweder eine Textausgabe oder Markdown im GitHub-Format ausgeben.
7. Mit einem Fehlerstatus beenden, wenn bei der Überprüfung Fehler gefunden werden.

Der Überprüfungsablauf erfordert keine API-Schlüssel und steht weiterhin für lokale Prüfungen oder optional aktivierte CI in nutzenden Projekten zur Verfügung. Dieses Repository führt `co-op-review` nicht automatisch bei jedem Pull Request aus.

## Angeheftete Abhängigkeiten aktualisieren

Nachdem du eine Abhängigkeit in `pyproject.toml`geändert hast, führe `poetry lock` aus und generiere beide Exporte erneut mit `poetry-plugin-export`. Behalte die SHA-256-Hashes bei.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

Behalte `az-ai-healthcheck[vision]` und `pyjwt[crypto]` in `requirements.txt` bei, falls der Exporter die zusätzlichen Namen weglässt. Führe `python -m pytest tests/test_dependency_manifests.py` aus, um Versionen, Hashes und Extras mit der Lockdatei abzugleichen.

Für die Build-, Docs- und Poetry-Bootstrap-Umgebungen gibt es separate `requirements-*.in` Dateien. Um eine davon zu aktualisieren, führe den Befehl im entsprechenden `.txt` Header aus mit `--upgrade`. Der Fuzz-Job verwendet das Linux-x86-64-Wheel für Python 3.12 in `requirements-fuzz.txt`.

## Dokumentationswebsite

Die Docs-Website wird konfiguriert durch:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

Das `docs/` Verzeichnis ist die maßgebliche Quelle für die Dokumentation. Füge außerhalb dieses Verzeichnisses keine neuen Leitfäden für Endnutzer hinzu, sofern das Projekt nicht absichtlich eine weitere veröffentlichte Dokumentationsfläche einführt.

Lokal erstellen:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

Lokal in der Vorschau anzeigen:

```bash
python -m mkdocs serve
```

Die generierte Website wird geschrieben nach `site/`, das von Git ignoriert wird.

## GitHub-Pages-Workflow

`.github/workflows/docs.yml` erstellt die Website bei Pull Requests und stellt sie bei Pushes auf `main`.

Der Workflow installiert:

```bash
pip install --require-hashes -r requirements-docs.txt
```

Der Docs-Workflow installiert nur die Dokumentations-Toolchain. `mkdocs.yml` verweist `mkdocstrings` auf `src/` damit öffentliche API-Seiten aus dem Quellverzeichnis gerendert werden können, ohne den vollständigen Satz an Laufzeitabhängigkeiten zu installieren. Falls zukünftige API-Dokumentation beim Build den Import optionaler Laufzeitanbieter erfordert, aktualisiere sowohl `.github/workflows/docs.yml` als auch diesen Leitfaden.

## Qualitätsanspruch an die Dokumentation

Führe vor dem Zusammenführen von Dokumentationsänderungen Folgendes aus:

```bash
python -m mkdocs build --strict
git diff --check
```

Verwende strikte Builds, damit fehlerhafte Links, ungültige Navigationseinträge und Probleme beim Rendern der API frühzeitig erkannt werden.
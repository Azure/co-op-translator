# Python-API

Die stabile öffentliche Python-API wird exportiert aus `co_op_translator.api`. Die meisten Integrationen verwenden einen dieser Abläufe:

| Szenario | Verwenden, wenn | Wichtige APIs |
| --- | --- | --- |
| Einzelne Dateien oder Dokumente übersetzen | Ihre Anwendung liest den Quellinhalt, ruft Co-op Translator zur Übersetzung auf und entscheidet, wo das Ergebnis gespeichert wird. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Inhalte für die Übersetzung durch einen Host-Agent vorbereiten | Ihr MCP-Host oder Anwendungsmodell übersetzt die Segmente, während Co-op Translator die Aufteilung in Segmente und deren Zusammensetzen übernimmt. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Ein ganzes Repository übersetzen | Sie möchten, dass sich die Python-API wie die CLI verhält und Erkennung, Ausgabepfade, Metadaten, Bereinigung und Schreibvorgänge übernimmt. | `run_translation` |

Die meisten Low-Level-Module unter `core`, `config`, `review`sowie `utils` sind Implementierungsdetails, die von diesen API-Einstiegspunkten verwendet werden.

MCP-Clients verwenden dieselbe öffentliche API über den [MCP-Server](mcp.md). Verwenden Sie diese Seite, wenn Sie Python direkt aufrufen, und den MCP-Leitfaden, wenn Sie Co-op Translator einem Agent oder Editor bereitstellen. Wenn Sie zwischen CLI, Python-API und MCP wählen, beginnen Sie mit [Den passenden Arbeitsablauf auswählen](workflows.md).

## Erster API-Ablauf

Beginnen Sie hier, wenn Sie Co-op Translator aus Python-Code aufrufen:

1. Konfigurieren Sie einen LLM-Anbieter wie unter [Konfiguration](configuration.md), sofern Sie nicht nur Markdown- oder Notebook-Segmente für die Übersetzung durch einen Host-Agent vorbereiten.
2. Entscheiden Sie, ob Ihre Anwendung die Datei-I/O übernimmt.
3. Verwenden Sie Inhalts-APIs, wenn Ihre Anwendung einzelne Dateien liest und schreibt.
4. Verwenden Sie `run_translation` , wenn Co-op Translator ein Repository wie die CLI verarbeiten soll.
5. Verwenden Sie `run_review` nach der Übersetzung, wenn Sie deterministische Prüfungen in der Automatisierung benötigen.

| Ziel | API für den Einstieg |
| --- | --- |
| Einen Markdown-String oder eine Datei übersetzen | `translate_markdown_content` |
| Eine Notebook-Nutzlast übersetzen | `translate_notebook_content` |
| Ein Bild übersetzen | `translate_image_content` |
| Einen Host-Agent Markdown- oder Notebook-Segmente übersetzen lassen | `start_markdown_agent_translation` oder `start_notebook_agent_translation` |
| Übersetzte Links umschreiben, nachdem ein Ausgabepfad ausgewählt wurde | `rewrite_markdown_paths` oder `rewrite_notebook_paths` |
| Ein ganzes Repository übersetzen | `run_translation` |
| Übersetzte Ausgabe überprüfen | `run_review` |

## Szenario 1: Einzelne Dateien oder Dokumente übersetzen

Verwenden Sie diesen Ablauf, wenn Sie bereits eine Datei, einen Editor-Puffer, eine Notebook-Nutzlast, eine MCP-Anfrage oder eine Eingabe für eine benutzerdefinierte Pipeline haben. Ihr Code übernimmt die Datei-I//O:

1. Quellinhalt lesen.
2. Eine Inhaltsübersetzungs-API aufrufen.
3. Optional eine API zum Umschreiben von Pfaden aufrufen, wenn der übersetzte Inhalt in einen Projektübersetzungsordner geschrieben wird.
4. Das Ergebnis in Ihrer Anwendung speichern oder zurückgeben.

Die Inhaltsübersetzungs-APIs erkennen keine Projekte, schreiben keine Metadaten, fügen keine Haftungsausschlüsse an und schreiben Links nicht automatisch um.

### Markdown-Datei

```python
import asyncio
from pathlib import Path

from co_op_translator.api import (
    rewrite_markdown_paths,
    translate_markdown_content,
)


async def main() -> None:
    source_path = Path("docs/guide.md")
    target_path = Path("translations/ko/docs/guide.md")

    translated = await translate_markdown_content(
        source_path.read_text(encoding="utf-8"),
        "ko",
        {"source_path": source_path},
    )

    rewritten = rewrite_markdown_paths(
        translated,
        source_path=source_path,
        target_path=target_path,
        policy={
            "language_code": "ko",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["markdown", "images"],
        },
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

Wenn das übersetzte Markdown nicht in einer Co-op-Translator-Projektstruktur abgelegt wird, lassen Sie `rewrite_markdown_paths` aus und speichern Sie den übersetzten String direkt.

### Notebook-Datei

```python
import asyncio
from pathlib import Path

from co_op_translator.api import (
    rewrite_notebook_paths,
    translate_notebook_content,
)


async def main() -> None:
    source_path = Path("docs/tutorial.ipynb")
    target_path = Path("translations/ja/docs/tutorial.ipynb")

    translated_json = await translate_notebook_content(
        source_path.read_text(encoding="utf-8"),
        "ja",
        {"source_path": source_path},
    )

    rewritten_json = rewrite_notebook_paths(
        translated_json,
        source_path=source_path,
        target_path=target_path,
        policy={
            "language_code": "ja",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["notebook", "images"],
        },
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten_json, encoding="utf-8")


asyncio.run(main())
```

`translate_notebook_content` übersetzt Markdown-Zellen und behält Nicht-Markdown-Zellen bei. Das Umschreiben von Pfaden wird nur auf Markdown-Zellen angewendet.

### Bilddatei

```python
from pathlib import Path

from co_op_translator.api import translate_image_content

source_path = Path("docs/images/hero.png")
target_path = Path("translated_images/fr/hero.png")

translated_image = translate_image_content(
    source_path,
    "fr",
    {
        "root_dir": ".",
        "fast_mode": False,
    },
)

target_path.parent.mkdir(parents=True, exist_ok=True)
translated_image.save(target_path)
```

`translate_image_content` liest das Quellbild und gibt ein gerendertes `PIL.Image.Image`zurück. Es schreibt keine übersetzten Bildmetadaten.

## Szenario 2: Ein ganzes Repository übersetzen

Verwenden Sie diesen Ablauf, wenn sich die Python-API wie die `translate` CLI verhalten soll. `run_translation` erkennt unterstützte Dateien, übersetzt ausgewählte Inhaltstypen, schreibt Pfade um, speichert Ausgabedateien, aktualisiert Metadaten und führt Wartungsaufgaben für Übersetzungen wie die Bereinigung durch.

`run_translation` ist der empfohlene Einstiegspunkt für die Projektorchestrierung. `translate_project` wird als Kompatibilitätsalias mit demselben Verhalten exportiert.

Markdown-Dateien im aktuellen Repository ins Koreanische und Japanische übersetzen:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

Nur Notebooks aus einem bestimmten Projektstammverzeichnis übersetzen:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

Das Übersetzungsvolumen anzeigen, ohne Dateien zu schreiben:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

Für eine Agent-Ausführung explizite Einstellungen für Quelle, Ausgabe, Erkennung und Kontext verwenden:

```python
run_translation(
    language_codes="ko ja",
    source="docs",
    output="docs/i18n",
    include=["guides/**/*.md"],
    exclude=["archive/**"],
    markdown=True,
    context_file="translation-context.md",
    dry_run=True,
    plan_json_path="artifacts/translation-plan.json",
)
```

`source` und `output` sind Aliase für `root_dir` und `translations_dir`.
Der gemeinsame Pfadauflöser schließt automatisch ein Ausgabeverzeichnis aus, das innerhalb des Quellverzeichnisses liegt. Eine Kontextzeichenfolge oder eine UTF-8-Kontextdatei wird nach den obligatorischen Regeln zur Syntaxerhaltung und vor dem Quellinhalt eingefügt.
Eine Kontextzeichenfolge oder eine UTF-8-Kontextdatei wird nach den obligatorischen Regeln zur Syntaxerhaltung und vor dem Quellinhalt eingefügt.
Eine Kontextzeichenfolge oder eine UTF-8-Kontextdatei wird nach den obligatorischen Regeln zur Syntaxerhaltung und vor dem Quellinhalt eingefügt.

Textdateien innerhalb jeder Übersetzungsphase gleichzeitig übersetzen:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` muss eine positive Ganzzahl sein und hat standardmäßig den Wert `1`. Sie begrenzt die Anzahl aktiver
Datei-/Sprachaufträge, einschließlich veralteter Übersetzungen und Sprachen, für die nur eine README-Datei vorhanden ist.
Für Bilder bleibt die bestehende Parallelität erhalten, und Stammverzeichnisse sowie Gruppen werden weiterhin sequenziell verarbeitet.
Wählen Sie einen Grenzwert, der zu den Kontingenten Ihres Anbieters passt; dies ist keine Begrenzung der Anfragen pro Minute.
Die Ergebnisse bleiben dem jeweiligen Eingabe-
Datei-/Sprachenpaar zugeordnet, auch wenn die Aufträge in anderer Reihenfolge abgeschlossen werden.

Strukturierte Fortschrittsereignisse für eine Integration erfassen:

```python
from co_op_translator.api import TranslationEvent, run_translation


def on_event(event: TranslationEvent) -> None:
    payload = event.to_dict()
    # Store payload in your job-event table or stream it to your UI.


run_translation(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    progress_callback=on_event,
)
```

Ereignisse verwenden das versionierte Schema `co-op.translation.event.v1`. Integrationen sollten sich auf stabile Felder wie
und `type` stützen, nicht auf nutzerseitig sichtbare `stage_key`Konsolentexte oder
. Jedes Ereignis enthält `stage_label`und `schema`, `type`,
`run_id`; typabhängige Felder umfassen Datei und Sprache, `timestamp`Wiederholungssegment und Versuch, Phasenfortschritt, Schätzwerte sowie die abschließende Anzahl übersetzter und fehlgeschlagener Dateien.
Wiederholungssegment und Versuch, Phasenfortschritt, Schätzwerte sowie die abschließende Anzahl übersetzter und fehlgeschlagener Dateien.
Ereignisse enthalten keine Anmeldedaten für Anbieter, Prompts oder übersetzte Dokumentinhalte.
Ereignisse enthalten keine Anmeldedaten für Anbieter, Prompts oder übersetzte Dokumentinhalte.

Wenn `plan_json_path` festgelegt ist, verwendet der Plan
`co-op.translation.plan.v1`. Er erfasst aufgelöste Pfade, Einschluss- und Ausschlussmuster, Sprachen, neue
und veraltete/sowie aktuelle Datei-Sprachen-Paare, Schätzwerte und/ob ein Zugriff auf den Anbieter erforderlich ist. Ein Plan mit mehreren Stammverzeichnissen enthält ein
Array mit Einträgen für jedes Stammverzeichnis. `plans`
Array mit Einträgen für jedes Stammverzeichnis.

Mehrere Inhaltsstammverzeichnisse in einem Aufruf übersetzen:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

Übersetzungen in expliziten Ausgabegruppen speichern:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ja",
    markdown=True,
    groups=[
        ("./course-a", "./localized/course-a"),
        ("./course-b", "./localized/course-b"),
    ],
)
```

Einen Platzhalter pro Sprache verwenden, wenn jede Sprache ein verschachteltes Unterverzeichnis enthalten soll:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    groups=[
        ("./course", "./translations/<lang>/course"),
    ],
)
```

Wenn keine der folgenden Optionen `markdown`, `notebook`, oder `images` festgelegt ist, übersetzt die API alle unterstützten Typen: Markdown, Notebooks und Bilder.

<a id="configure-markdown-recovery-models"></a>

**Markdown-Wiederherstellungsmodelle konfigurieren**

Übergeben Sie Bereitstellungsnamen aus der ersten konfigurierten Azure-OpenAI-Ressource, um
ein primäres und ein Wiederherstellungsmodell für eine Python-Übersetzungsausführung auszuwählen.

```python
from co_op_translator.api import MarkdownModelOptions, run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    markdown_models=MarkdownModelOptions(
        primary_deployment="markdown-primary",
        recovery_deployment="markdown-recovery",
        max_recovery_calls=20,
    ),
)
```

Wenn die Bereitstellung des primären Modells die Ausgabeprüfungen für ein Segment zweimal nicht besteht, verwendet Co-op Translator einmalig die Wiederherstellungsbereitstellung für dieses Segment.
Wenn der Übersetzer den Anfang des Segments verifiziert hat, sendet er nur den fehlenden Teil.
Das Kontingent gilt für alle Dateien und Gruppen in dieser Ausführung.
Wenn mehrere Sprachen angefordert werden, wird das Kontingent gleichmäßig aufgeteilt; zusätzliche Aufrufe werden entsprechend der Anfragereihenfolge zugewiesen.
Wenn mehrere Sprachen angefordert werden, wird das Kontingent gleichmäßig aufgeteilt; zusätzliche Aufrufe werden entsprechend der Anfragereihenfolge zugewiesen.
Wenn die Anzahl der Sprachen das Kontingent übersteigt, kann jede Sprache einen Aufruf verwenden, solange für die Ausführung noch Kontingent verfügbar ist.
Wenn die Anzahl der Sprachen das Kontingent übersteigt, kann jede Sprache einen Aufruf verwenden, solange für die Ausführung noch Kontingent verfügbar ist.

Wenn die Validierung der Link- oder Codeposition fehlschlägt, übersetzt die Wiederholung bearbeitbare Textfragmente, setzt sie im ursprünglichen Markdown wieder zusammen und validiert das Ergebnis.
Wenn die Validierung der Link- oder Codeposition fehlschlägt, übersetzt die Wiederholung bearbeitbare Textfragmente, setzt sie im ursprünglichen Markdown wieder zusammen und validiert das Ergebnis.
Bei expliziter Markdown-Modellweiterleitung behält die Validierung die ursprüngliche Reihenfolge der geschützten Link- und Code-Markierungen in jeder Zeile bei und weist neu eingeführten Markdown-Code außerhalb dieser Markierungen zurück.
Bei expliziter Markdown-Modellweiterleitung behält die Validierung die ursprüngliche Reihenfolge der geschützten Link- und Code-Markierungen in jeder Zeile bei und weist neu eingeführten Markdown-Code außerhalb dieser Markierungen zurück.
Bei expliziter Markdown-Modellweiterleitung behält die Validierung die ursprüngliche Reihenfolge der geschützten Link- und Code-Markierungen in jeder Zeile bei und weist neu eingeführten Markdown-Code außerhalb dieser Markierungen zurück.

### Akzeptierte menschliche Änderungen mit einem Übersetzungsstatusanbieter beibehalten

Standardmäßig wird Co-op Translator auf Dateiebene fortgesetzt. Abgeschlossene Dateien mit übereinstimmenden Quell-Hashes werden übersprungen, und fehlgeschlagene Dateien werden beim nächsten Durchlauf erneut versucht.
Standardmäßig wird Co-op Translator auf Dateiebene fortgesetzt. Abgeschlossene Dateien mit übereinstimmenden Quell-Hashes werden übersprungen, und fehlgeschlagene Dateien werden beim nächsten Durchlauf erneut versucht.
Wenn eine Markdown-Quelle veraltet ist, wird die gesamte übersetzte Datei neu erstellt.
Ein gespeicherter Wiederaufnahmestatus auf Blockebene ist derzeit nicht verfügbar. Gehostete Integrationen können optional einen
übergeben, um menschliche `TranslationStateProvider` Änderungen in nicht veränderten Quellblöcken beizubehalten.
Änderungen in nicht veränderten Quellblöcken beizubehalten.

Der Anbieter stellt das zuletzt akzeptierte Quell-Ziel-Paar bereit und protokolliert jeden neuen/Kandidaten.
Die Annahme liegt weiterhin in der Verantwortung der Integration – beispielsweise nach dem Zusammenführen eines Übersetzungs-Pull-Requests:
Die Annahme liegt weiterhin in der Verantwortung der Integration – beispielsweise nach dem Zusammenführen eines Übersetzungs-Pull-Requests:

```python
from pathlib import Path

from co_op_translator.api import (
    TranslationBaseline,
    TranslationUpdate,
    run_translation,
)


class DatabaseTranslationState:
    def load_baseline(
        self,
        *,
        source_path: Path,
        translation_path: Path,
        language_code: str,
    ) -> TranslationBaseline | None:
        row = load_accepted_translation(
            source_path=source_path,
            translation_path=translation_path,
            language_code=language_code,
        )
        if row is None:
            return None
        return TranslationBaseline(
            source_text=row.source_text,
            target_text=row.target_text,
            revision=row.accepted_revision,
        )

    def record_candidate(
        self,
        *,
        source_path: Path,
        translation_path: Path,
        language_code: str,
        source_text: str,
        target_text: str,
        update: TranslationUpdate,
    ) -> None:
        save_translation_candidate(
            source_path=source_path,
            translation_path=translation_path,
            language_code=language_code,
            source_text=source_text,
            target_text=target_text,
            mode=update.mode,
            fallback_reason=update.fallback_reason,
        )


run_translation(
    language_codes="ko",
    root_dir="./course",
    markdown=True,
    translation_state_provider=DatabaseTranslationState(),
)
```

Bei Markdown-Dateien mit einer gültigen akzeptierten Baseline richtet Co-op Translator die obersten Markdown-Blöcke aneinander aus.
Unveränderte Quellblöcke verwenden die aktuellen übersetzten Blöcke wieder, einschließlich menschlicher Änderungen; geänderte oder hinzugefügte Quellblöcke werden zur Übersetzung gesendet; gelöschte Quellblöcke werden entfernt.
Unveränderte Quellblöcke verwenden die aktuellen übersetzten Blöcke wieder, einschließlich menschlicher Änderungen; geänderte oder hinzugefügte Quellblöcke werden zur Übersetzung gesendet; gelöschte Quellblöcke werden entfernt.
Wenn die Zuordnung mehrdeutig ist, sich die Zielstruktur geändert hat, eine Blockübersetzung ungültig ist oder keine Baseline verfügbar ist, greift Co-op Translator sicher auf den bestehenden Ablauf zur Übersetzung der gesamten Datei zurück.
Wenn die Zuordnung mehrdeutig ist, sich die Zielstruktur geändert hat, eine Blockübersetzung ungültig ist oder keine Baseline verfügbar ist, greift Co-op Translator sicher auf den bestehenden Ablauf zur Übersetzung der gesamten Datei zurück.
Wenn die Zuordnung mehrdeutig ist, sich die Zielstruktur geändert hat, eine Blockübersetzung ungültig ist oder keine Baseline verfügbar ist, greift Co-op Translator sicher auf den bestehenden Ablauf zur Übersetzung der gesamten Datei zurück.
Wenn die Zuordnung mehrdeutig ist, sich die Zielstruktur geändert hat, eine Blockübersetzung ungültig ist oder keine Baseline verfügbar ist, greift Co-op Translator sicher auf den bestehenden Ablauf zur Übersetzung der gesamten Datei zurück.

Diese API speichert den Übersetzungsstatus von Dokumenten, nicht ein dokumentübergreifendes Übersetzungsgedächtnis für Begriffe oder Segmente.
Derzeit gilt sie für die Projektübersetzung von Markdown.
Das Verhalten für Notebooks und Bilder bleibt unverändert. Die Übergabe von `update=True`
fordert weiterhin eine vollständige Neuerstellung an.

Wenn eine oder mehrere Dateien nicht übersetzt werden können, `run_translation` löst nach Abschluss des Projektablaufs einen
`PartialTranslationError` aus, statt eine erfolgreiche Ausführung mit fehlender Ausgabe
zu melden. Die Felder `translated`, `failed`,
und `errors` beschreiben das Teilergebnis. Integrationen sollten für fehlgeschlagene Dateien den zuvor akzeptierten Übersetzungsstatus beibehalten.
Integrationen sollten für fehlgeschlagene Dateien den zuvor akzeptierten Übersetzungsstatus beibehalten.

## Übersetzte Ausgabe überprüfen

`run_review` führt deterministische Übersetzungsprüfungen ohne LLM- oder Vision-Anmeldedaten durch.

!!! Hinweis „Beta“
    `run_review` ist eine deterministische Beta-API zur Überprüfung. Sie ruft keine Modellanbieter auf und schreibt keine Dateien, aber Prüfungen und Fehlerschemas können sich ändern.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

Verwenden Sie nach einer Übersetzung, die nur README-Dateien umfasst, denselben Geltungsbereich für die Überprüfung:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` überprüft nur `README.md` unter jedem konfigurierten Quellstammverzeichnis,
einschließlich benutzerdefinierter `groups` und Ausgabeverzeichnisse. Andere Dokumente und verschachtelte README-Dateien werden ausgeschlossen. Wenn eine Quell-README-Datei fehlt, wird
ausgelöst; fehlgeschlagene `ValueError`Übersetzungsprüfungen lösen
aus. `RuntimeError`.

Nur Dateien überprüfen, die sich gegenüber einer Basisreferenz geändert haben, und die Ausgabe im GitHub-Format ausgeben:

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    changed_from="origin/main",
    output_format="github",
)
```

## API-Beispiele zum Kopieren und Einfügen

Markdown-Inhalt übersetzen, ohne Dateien zu schreiben:

```python
import asyncio

from co_op_translator.api import translate_markdown_content


async def main() -> None:
    translated = await translate_markdown_content(
        "# Hello\n\nWelcome to the course.",
        "ko",
    )
    print(translated)


asyncio.run(main())
```

Bei der Markdown-Übersetzung werden umschlossene, eingerückte und Inline-Codeblöcke, HTTP-(S-) URLs,
GitHub-Fragmentziele, Markdown-Link- und Bildziele sowie HTML-Attribute geschützt, bevor Text an das Modell gesendet wird. Sichtbare Linkbeschriftungen, HTML-Text und umgebender Fließtext bleiben übersetzbar.
`href`/`src` Beschriftungen, HTML-Text und umgebender Fließtext bleiben übersetzbar. Setzen Sie Umgebungsvariablennamen, Shell-Befehle, Dateipfade und Programmierbezeichner in Codebereiche oder geben Sie über
Umgebungsvariablennamen, Shell-Befehle, Dateipfade und Programmierbezeichner in Codebereiche oder geben Sie über
Umgebungsvariablennamen, Shell-Befehle, Dateipfade und Programmierbezeichner in Codebereiche oder geben Sie über
oder `context` explizite Hinweise zum Beibehalten an.
`context_file`.

Markdown-Links übersetzen und umschreiben:

```python
import asyncio

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


async def main() -> None:
    translated = await translate_markdown_content(
        "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
        "ko",
        {"source_path": "docs/guide.md"},
    )
    rewritten = rewrite_markdown_paths(
        translated,
        source_path="docs/guide.md",
        target_path="translations/ko/docs/guide.md",
        policy={
            "language_code": "ko",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["markdown", "images"],
        },
    )
    print(rewritten)


asyncio.run(main())
```

Ein Repository aus Python heraus übersetzen:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

Mehrere Stammverzeichnisse übersetzen:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=[
        "./docs",
        "./labs",
    ],
)
```

Glossarbegriffe beibehalten:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    markdown=True,
    glossaries=[
        "Co-op Translator",
        "Azure AI Foundry",
        "GitHub Actions",
    ],
)
```

## Öffentliche Einstiegspunkte

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    finish_markdown_agent_translation,
    finish_notebook_agent_translation,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    start_markdown_agent_translation,
    start_notebook_agent_translation,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

::: co_op_translator.api.translate_markdown_content

::: co_op_translator.api.translate_notebook_content

::: co_op_translator.api.translate_image_content

::: co_op_translator.api.start_markdown_agent_translation

::: co_op_translator.api.finish_markdown_agent_translation

::: co_op_translator.api.start_notebook_agent_translation

::: co_op_translator.api.finish_notebook_agent_translation

::: co_op_translator.api.rewrite_markdown_paths

::: co_op_translator.api.rewrite_notebook_paths

::: co_op_translator.api.MarkdownTranslationOptions

::: co_op_translator.api.NotebookTranslationOptions

::: co_op_translator.api.ImageTranslationOptions

::: co_op_translator.api.TranslationBaseline

::: co_op_translator.api.TranslationStateProvider

::: co_op_translator.api.TranslationUpdate

::: co_op_translator.api.run_translation

::: co_op_translator.api.translate_project

::: co_op_translator.api.run_review

## Inhaltsübersetzungs-APIs

Inhaltsübersetzungs-APIs sind für Integrationen gedacht, die Inhalte bereits im Speicher haben, etwa eine Editor-Erweiterung, ein MCP-Tool, einen Notebook-Prozessor oder eine benutzerdefinierte Pipeline.

| Funktion | Eingabe | Ausgabe | Datei-I/O | Hinweise |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | Nein | Asynchron. Übersetzt nur Markdown-Inhalte. Schreibt Links nicht um, schreibt keine Metadaten und fügt keine Haftungsausschlüsse an. |
| `translate_notebook_content` | Notebook-JSON `str` oder `dict` | Notebook-JSON `str` | Nein | Asynchron. Übersetzt Markdown-Zellen und behält Nicht-Markdown-Zellen bei. Schreibt Links nicht um, schreibt keine Metadaten und fügt keine Haftungsausschlüsse an. |
| `translate_image_content` | Bildpfad | `PIL.Image.Image` | Liest nur das Quellbild | Synchron. Extrahiert und übersetzt Bildtext und gibt anschließend ein gerendertes Bild zurück. Übersetzte Bildmetadaten werden nicht gespeichert. |

`translate_markdown_content` und `translate_notebook_content` akzeptieren über ihre Optionen einen optionalen `source_path` . Der Pfad wird dem Übersetzer als Kontext übergeben; Aufrufer bleiben nach der Übersetzung für projektspezifische Pfadänderungen verantwortlich.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

Dieselben Optionen können als Dictionaries übergeben werden:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## Agentengestützte Übersetzungs-APIs

Agentengestützte APIs rufen den konfigurierten LLM-Anbieter nicht über Co-op Translator auf. Sie bereiten Markdown- oder Notebook-Blöcke für die Übersetzung durch einen Host-Agenten vor und setzen anschließend aus den übersetzten Blöcken den endgültigen Inhalt wieder zusammen.

| Funktion | Zweck |
| --- | --- |
| `start_markdown_agent_translation` | Gibt einen eigenständigen Markdown-Auftrag mit Blöcken, Prompts und Rekonstruktionsstatus zurück. |
| `finish_markdown_agent_translation` | Setzt Markdown aus einem Auftrag und den vom Host-Agenten übersetzten Blöcken wieder zusammen. |
| `start_notebook_agent_translation` | Gibt einen Notebook-Auftrag mit Markdown-Zellenblöcken zur Übersetzung durch einen Host-Agenten zurück. |
| `finish_notebook_agent_translation` | Setzt das Notebook-JSON wieder zusammen und erhält dabei Codezellen, Ausgaben und Metadaten. |

Dieser Workflow ist hauptsächlich für MCP-Hosts gedacht. Wenn Sie eine produktive Repository-Übersetzung benötigen, bei der Co-op Translator die Aufrufe des Anbieters verwaltet, verwenden Sie `translate_markdown_content`, `translate_notebook_content`, oder `run_translation`.

## APIs zur Pfadänderung

APIs zur Pfadänderung führen keine Übersetzung durch. Sie aktualisieren Links und Frontmatter-Pfade, nachdem den Aufrufern der Quellpfad, der übersetzte Zielpfad und das Projektlayout bekannt sind.

| Funktion | Geltungsbereich | Hinweise |
| --- | --- | --- |
| `rewrite_markdown_paths` | Markdown-Text und Frontmatter | Ändert Markdown-Links und unterstützte Pfadfelder im Frontmatter für ein übersetztes Ziel. |
| `rewrite_notebook_paths` | Markdown-Zellen in Notebook-JSON | Wendet die Änderung von Markdown-Pfaden auf jede Markdown-Zelle an und lässt Nicht-Markdown-Zellen unverändert. |

Das Argument `policy` kann ein Dictionary mit den folgenden Feldern sein:

| Feld | Erforderlich | Zweck |
| --- | --- | --- |
| `language_code` | Ja | Zielsprachcode, zum Beispiel `"ko"` oder `"pt-BR"`. |
| `root_dir` | Nein | Quellprojektstammverzeichnis. Standardmäßig `"."`. |
| `translations_dir` | Nein | Ausgabeverzeichnis für Textübersetzungen. Standardmäßig `translations` unter `root_dir`. |
| `translated_images_dir` | Nein | Ausgabeverzeichnis für übersetzte Bilder. Standardmäßig `translated_images` unter `root_dir`. |
| `translation_types` | Nein | Aktivierte Übersetzungstypen. Standardmäßig Markdown, Notebooks und Bilder. |
| `lang_subdir` | Nein | Optionales Unterverzeichnis im jeweiligen Sprachordner. |

## Parameter für die Projektübersetzung

| Parameter | Typ | Standard | Zweck |
| --- | --- | --- | --- |
| `language_codes` | `str` | Erforderlich | Durch Leerzeichen getrennte Zielsprachcodes, zum Beispiel `"ko ja fr"`, oder `"all"`. Alias-Codes werden in kanonische BCP-47-Werte umgewandelt. |
| `root_dir` | `str` | `"."` | Projektstammverzeichnis für ein einzelnes Übersetzungsziel. Wird ignoriert, wenn `root_dirs` oder `groups` angegeben werden. |
| `source` | `str \| Path \| None` | `None` | Alias für `root_dir` für ein einzelnes Übersetzungsziel. |
| `update` | `bool` | `False` | Vorhandene Übersetzungen für die ausgewählten Sprachen löschen und neu erstellen. |
| `images` | `bool` | `False` | Bildübersetzung mit dem [konfigurierten Anbieter einschließen](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Markdown-Übersetzung einschließen. |
| `notebook` | `bool` | `False` | Jupyter-Notebook-Übersetzung einschließen. |
| `debug` | `bool` | `False` | Debug-Protokollierung aktivieren. |
| `save_logs` | `bool` | `False` | DEBUG-Protokolldateien im Stammverzeichnis `logs/` speichern. |
| `yes` | `bool` | `True` | Aufforderungen bei programmgesteuerter Nutzung und CI automatisch bestätigen. |
| `add_disclaimer` | `bool` | `False` | Übersetzungshinweise zu maschineller Übersetzung in übersetzte Markdown-Dateien und Notebooks einfügen. |
| `translations_dir` | `str \| None` | `None` | Benutzerdefiniertes Ausgabeverzeichnis für Textübersetzungen. Relative Pfade werden relativ zu jedem Stammverzeichnis aufgelöst. |
| `output` | `str \| Path \| None` | `None` | Alias für `translations_dir`. |
| `image_dir` | `str \| None` | `None` | Benutzerdefiniertes Ausgabeverzeichnis für übersetzte Bilder. Relative Pfade werden relativ zu jedem Stammverzeichnis aufgelöst. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Mehrere Stammverzeichnisse mit denselben Ausgabeeinstellungen. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Explizite `(root_dir, translations_dir)` Paare. Haben Vorrang vor `root_dirs`. |
| `repo_url` | `str \| None` | `None` | Repository-URL, die beim Rendern der Hinweise zur README-Sprachtabelle verwendet wird. |
| `glossaries` | `Iterable[str] \| None` | `None` | Glossarbegriffe, die während der Übersetzung beibehalten werden sollen. Duplikate und leere Begriffe werden bereinigt. |
| `dry_run` | `bool` | `False` | Übersetzungsumfang schätzen und das Migrationsverhalten in der Vorschau anzeigen, ohne Dateien zu schreiben. |
| `concurrency` | `int` | `1` | Maximale Anzahl gleichzeitiger Textdatei-/Sprachübersetzungen innerhalb jeder Phase. Muss eine positive Ganzzahl sein; ändert nicht die Bildparallelität. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Optionale Azure-Bereitstellungsnamen und ein laufübergreifendes Budget für die Wiederherstellung von Markdown-Blöcken. |
| `include` | `Iterable[str] \| None` | `None` | Quellpfade einschließen, die einem der angegebenen Glob-Muster entsprechen. |
| `exclude` | `Iterable[str] \| None` | `None` | Quellpfade ausschließen, die einem der angegebenen Glob-Muster entsprechen. Der aufgelöste Ausgabebaum wird immer ausgeschlossen, wenn er innerhalb des Quellbaums liegt. |
| `context` | `str \| None` | `None` | Terminologie- und Stilvorgaben, die nach den verbindlichen Syntaxregeln angewendet werden. |
| `context_file` | `str \| Path \| None` | `None` | UTF-8-Datei mit Übersetzungskontext. Wenn auch `context` festgelegt ist, wird der Dateiinhalt daran angehängt. |
| `progress_callback` | `Callable \| None` | `None` | Empfängt `co-op.translation.event.v1` Objekte. |
| `json_events_path` | `str \| Path \| None` | `None` | Schreibt Fortschrittsereignisse im NDJSON-Format. Bei einem Probelauf deaktiviert. |
| `plan_json_path` | `str \| Path \| None` | `None` | Schreibt einen `co-op.translation.plan.v1` Plan, auch bei einem Probelauf. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | Optionaler Persistenzadapter für akzeptierte Ausgangsbasis und Kandidaten bei inkrementellen Markdown-Aktualisierungen. Ohne diesen Adapter bleibt das bisherige Verhalten mit vollständigen Dateien erhalten. |

## Parameter für die Überprüfung

`run_review` spiegelt bewusst nach Möglichkeit die `run_translation` Signatur wider, damit die Automatisierung mit minimaler Verzweigungslogik zwischen Übersetzungs- und Überprüfungsabläufen wechseln kann.

| Parameter | Typ | Standard | Zweck |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | Zu überprüfende Zielsprachordner. Zeichenfolgen mit durch Leerzeichen getrennten Werten und Iterables werden akzeptiert. `"all"` überprüft alle ermittelten Übersetzungssprachen. |
| `root_dir` | `str` | `"."` | Projektstammverzeichnis für ein einzelnes Überprüfungsziel. Wird ignoriert, wenn `root_dirs` oder `groups` angegeben werden. |
| `markdown` | `bool` | `False` | Markdown- und MDX-Quelldateien einschließen. |
| `notebook` | `bool` | `False` | Jupyter-Notebook-Quelldateien einschließen. |
| `images` | `bool` | `False` | Für die Entsprechung zu den Übersetzungsoptionen reserviert. Bildverweise in Links werden in Markdown überprüft. |
| `translations_dir` | `str \| None` | `None` | Benutzerdefiniertes Ausgabeverzeichnis für Textübersetzungen. Relative Pfade werden relativ zu jedem Stammverzeichnis aufgelöst. |
| `include` | `Iterable[str] \| None` | `None` | Quellpfade einschließen, die einem der angegebenen Glob-Muster entsprechen. |
| `exclude` | `Iterable[str] \| None` | `None` | Quellpfade ausschließen, die einem der angegebenen Glob-Muster entsprechen. Der verschachtelte Ausgabebaum wird automatisch ausgeschlossen. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Mehrere Stammverzeichnisse mit denselben Ausgabeeinstellungen. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Explizite `(root_dir, translations_dir)` Paare. Haben Vorrang vor `root_dirs`. |
| `changed_from` | `str \| None` | `None` | Git-Referenz, um die Überprüfung auf geänderte Quelldateien zu beschränken. |
| `readme_only` | `bool` | `False` | Nur `README.md` unter jedem Quellstammverzeichnis überprüfen. Fehlt eine Quell-README, wird `ValueError`. |
| `output_format` | `str` | `"text"` | Ausgabeformat der Überprüfung. Unterstützte Werte sind `"text"`, `"github"`, und `"json"`. |
| `fail_on_warnings` | `bool` | `False` | Warnungen zusätzlich zu Fehlern als Fehlschläge behandeln. |
| `debug` | `bool` | `False` | Debug-Protokollierung aktivieren. |
| `save_logs` | `bool` | `False` | DEBUG-Protokolldateien im Stammverzeichnis `logs/` speichern. |

Wenn keine der Angaben `markdown`, `notebook`, oder `images` gesetzt ist, überprüft die API Markdown, Notebooks und gegebenenfalls Bildverweise. Die Überprüfung ruft keinen LLM-Anbieter auf und erfordert keine API-Schlüssel.

Die JSON-Ausgabe der Überprüfung verwendet `co-op.translation.verification.v1`. Sie enthält
aufgelöste Quelldateien und Sprachen, Status- und Problemzahlen sowie boolesche Werte für
Aktualität der Quelle, Markdown-Struktur, scheinbare Vollständigkeit, geschützte
Literale und Links, gefolgt von strukturierten Problemdatensätzen. Die Erkennung fehlender Blöcke,
doppelter Blöcke und verdächtig unübersetzter Prosa verwendet deterministische
Heuristiken. Diese Prüfungen weisen auf wahrscheinliche Beschädigungen oder Auslassungen hin; sie messen weder
sprachliche Korrektheit noch Stilqualität.

## Konfigurationsanforderungen

Für übersetzende APIs, die Anbieter verwenden, muss vor der Übersetzung die Anbieterkonfiguration eingerichtet sein:

- Für die Markdown- und Notebook-Übersetzung ist ein LLM-Anbieter erforderlich. Konfigurieren Sie Azure OpenAI, OpenAI oder Anthropic.
- Für die Bildübersetzung wird der [konfigurierte Bildanbieter verwendet](configuration.md#azure-ai-vision).
- `run_translation` führt vor Beginn der Projektübersetzung einfache Verbindungstests durch.
- Agentengestützte `start_*_agent_translation` und `finish_*_agent_translation` APIs rufen keine LLM-Anbieter von Co-op Translator auf. Die Hostanwendung oder der MCP-Agent übersetzt die vorbereiteten Blöcke.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, und `run_review` sind deterministisch und benötigen keine Anbieteranmeldedaten.

Erforderliche Azure-OpenAI-Variablen:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Erforderliche OpenAI-Variablen:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

Erforderliche Anthropic-Variablen:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` und `ANTHROPIC_MAX_TOKENS` sind optional. Ab Co-op Translator 0.22.0 ist Microsoft Agent Framework der Standardmodellclient für alle Anbieter. Semantic Kernel kann vorübergehend weiterhin mit `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`ausgewählt werden; dies gibt jedoch eine Deprecation-Warnung aus. Siehe [Konfiguration](configuration.md#model-client-backend) für den schrittweisen Entfernungsplan.

Bilder verwenden standardmäßig [GPT-6.1 Terra auf Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Um stattdessen eine separate OCR zu verwenden, konfigurieren Sie Document Intelligence Read wie folgt.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` ist deterministisch und erfordert keine Konfiguration von LLM oder Azure AI Vision.

## Hinweise zum Verhalten

- Inhaltsübersetzungs-APIs halten die Übersetzung von der Umschreibung von Projektpfaden getrennt. Rufen Sie `rewrite_markdown_paths` oder `rewrite_notebook_paths` explizit auf, wenn bei übersetzten Inhalten projektrelative Links an ein Ziel angepasst werden müssen.
- Projekt-Orchestrierungs-APIs ergänzen die Inhaltsübersetzung um Projektfunktionen, darunter Dateisuche, Schreibvorgänge, Pfadumschreibung, Metadaten, Bereinigung und optionale Haftungshinweise.
- `run_translation` gibt Fortschritts- und Zusammenfassungsschätzungen über denselben auf Rich basierenden Reporter wie die CLI aus. Bei nicht interaktiver Ausgabe wird auf einfachen Text zurückgegriffen.
- `dry_run=True` berechnet Schätzungen anhand virtueller README-Aktualisierungen, schreibt jedoch weder die README-Datei noch Übersetzungsdateien.
- `groups` werden nacheinander verarbeitet. Vor Beginn der Arbeit wird eine Gesamtschätzung ausgegeben.
- Wenn die Bildübersetzung ausgewählt ist, führt eine fehlende Vision-Konfiguration zu einem Fehler, bevor die Übersetzung beginnt.
- Vorhandene sprachspezifische Ordner mit Aliasnamen werden erkannt und können im Rahmen des Vorgangs in kanonische Sprachnamen umbenannt werden.
- `run_review` bricht ab, wenn übersetzte Dateien fehlen, Übersetzungsmetadaten fehlen oder veraltet sind, Markdown-Frontmatter fehlerhaft ist/Code-Fences fehlerhaft sind oder übersetzte Notebooks ungültiges JSON enthalten.
- `run_review` meldet fehlende lokale Markdown- und Bild-Linkziele standardmäßig als Warnungen.

## Interner Aufrufpfad

Die API delegiert an dieselbe Kernimplementierung wie die CLI:

Übersetzung:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, oder `translate_image_content` für die In-Memory-Übersetzung.
2. `co_op_translator.api.translation.rewrite_markdown_paths` oder `rewrite_notebook_paths` für die explizite Nachbearbeitung von Pfaden.
3. `co_op_translator.api.translation.run_translation` für die vollständige Projektorchestrierung.
4. `co_op_translator.config.Config`, `LLMConfig`, und `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Spezialisierte Projektübersetzungs-Mixins für Markdown, Notebooks und Bilder.
8. Markdown-, Notebook-, Text- und Bildübersetzer unter `co_op_translator.core`.

Überprüfung:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. Deterministische Prüfungen unter `co_op_translator.review.checks`

Die folgenden Klassen sind für die Wartung hilfreich, werden jedoch nicht als stabile API auf Paketebene exportiert.

| Klasse | Modul | Aufgabe |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | Koordiniert die Übersetzung auf Projektebene, die Verzeichnisverwaltung, die Normalisierung sprachspezifischer Metadaten und die Delegierung an Markdown-, Notebook- und Bildübersetzer. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Führt die asynchrone Dateiverarbeitung für Markdown, Notebooks und Bilder sowie die Erkennung veralteter Übersetzungen und die Aktualisierung von Übersetzungsmetadaten durch. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Orchestriert das Lesen von Markdown-Dateien, die Inhaltsübersetzung, die Pfadumschreibung, Metadaten, Haftungshinweise und Schreibvorgänge. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | Orchestriert das Lesen von Notebook-Dateien, die Übersetzung von Markdown-Zellen, die Pfadumschreibung, Metadaten, Haftungshinweise und Schreibvorgänge. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | Orchestriert die Suche nach Quellbildern, die Bildübersetzung, Ausgabeziele, Metadaten und Schreibvorgänge. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | Findet übersetzte Markdown-Paare, bewertet die Übersetzungsqualität und liest Konfidenzmetadaten für Reparaturabläufe bei geringer Konfidenz. |
| `ReviewRunner` | `co_op_translator.review.runner` | Koordiniert deterministische Überprüfungen von Quelldateien, Zielsprachen und konfigurierten Übersetzungsstammpfaden. |
| `ReviewTarget` | `co_op_translator.review.targets` | Beschreibt einen Quellstammpfad und das für diesen geprüfte Übersetzungsausgabeverzeichnis. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | Erkennt Sprachordner mit alten Aliasnamen und erstellt Pläne zur Migration auf kanonische BCP-47-Ordner. |
| `Config` | `co_op_translator.config.base_config` | Lädt `.env` Dateien und prüft, ob die erforderlichen LLM- und optionalen Vision-Anbieter konfiguriert sind. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Erkennt Azure OpenAI, OpenAI oder Anthropic automatisch, validiert erforderliche Umgebungsvariablen und führt Verbindungstests für Anbieter aus. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | Erkennt den ausgewählten Bildanbieter und führt Verbindungstests für die Bildübersetzung aus. |
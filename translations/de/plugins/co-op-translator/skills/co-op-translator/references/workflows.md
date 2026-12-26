# Workflow-Befehle

Führen Sie Befehle mit der Python-Umgebung des Projekts und aus dem Quellverzeichnis aus,
sofern kein explizites Stammverzeichnis angegeben ist. Ersetzen Sie die Beispielsprachen durch die
Auswahl des Benutzers.

## Übersetzung und Synchronisierung des Repositorys

Für Markdown-Dateien und Notebooks im standardmäßigen `translations/<lang>/` Layout:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

Verwenden Sie ausschließlich `-md` wenn Notebooks nicht zum Umfang gehören. Ohne einen Flag für den Inhaltstyp
umfasst die Übersetzung Bilder und erfordert eine Vision-Konfiguration.
Die Review-CLI prüft Markdown-Dateien und Notebooks gemeinsam; verwenden Sie `run_review` mit
expliziten Typen, wenn eine gezieltere Prüfung erforderlich ist. Bei Fehlern liefert die Prüfung einen von null verschiedenen Exit-
Status oder löst über Python eine `RuntimeError` aus. Prüfen Sie
die gemeldeten Probleme, bevor Sie dies als Ausführungsfehler einstufen.

Der zweite Befehl stellt Anbieteraufrufe her und schreibt Dateien. Die normale Orchestrierung
kann außerdem README-Sprachtabellen aktualisieren, alte Sprachordner migrieren und
verwaiste Übersetzungen bereinigen. Prüfen Sie den abschließenden Diff. `-y` entfernt interaktive
Eingabeaufforderungen; dadurch wird die Autorisierung des Benutzers nicht erweitert.

Strukturierte Fortschrittsmeldungen verwenden `co-op.translation.event.v1`Lesen Sie `type`, `stage_key`,
`language`, `current_path`, `completed`, und `total` sofern vorhanden. Die Zählungen gelten jeweils für eine
bestimmte Phase. Prüfen Sie Fehler und das abschließende Review, nicht nur das letzte Ereignis.
`--dry-run` schreibt keine Ereignisdatei.

Verwenden Sie bei benutzerdefinierten Layouts die öffentliche API. Das funktioniert, ohne von neueren
CLI-Flags für Ausgabeverzeichnisse abhängig zu sein:

```python
from co_op_translator.api import run_review, run_translation

settings = dict(
    language_codes="ko ja",
    root_dir="./docs",
    translations_dir="i18n",
    markdown=True,
)
run_translation(**settings, dry_run=True)
# After checking the preview, run these in the same environment:
run_translation(**settings, json_events_path="translation-events.ndjson")
run_translation(**settings, dry_run=True)
run_review(**settings)
```

Prüfen Sie benutzerdefinierte Layouts sorgfältig: Wenn eine Diagnose generierte Übersetzungen
als Quelldateien behandelt, überprüfen Sie Erkennung und Ausschlüsse, bevor Sie die Anzahl interpretieren.
Löschen Sie keine Übersetzungen und unterdrücken Sie keine ganze Warnungsklasse, nur damit das Review erfolgreich ist.

Rufen Sie bei vorhandenem MCP `run_translation` mit denselben Einstellungen und
`dry_run=true`auf. Um bereits autorisierte Arbeit auszuführen, setzen Sie `dry_run=false` und
`confirm_write=true`Prüfen Sie `ok`, `error`, und `events`. Verwenden Sie anschließend `run_review`
. Toolnamen können je nach Host einen eigenen Namensraum haben.

## Agentengestütztes Markdown

Die öffentliche Python-API und MCP verwenden denselben prepare/finish-Vertrag. Verwenden Sie mit Python
Speichern Sie den Auftrag und die übersetzten Textabschnitte als UTF-8-JSON außerhalb des Quellscans, wenn
separate Befehle denselben Zustand gemeinsam nutzen müssen. Bewahren Sie den Auftragszustand nicht ausschließlich im Arbeitsspeicher
zwischen Shell-Prozessen auf.

```python
from co_op_translator.api import (
    start_markdown_agent_translation,
    finish_markdown_agent_translation,
)

job = start_markdown_agent_translation(
    document=source_text,
    language_code="ko",
    source_path="docs/guide.md",
)
# Read job["chunks"]. Translate each chunk["source"] using chunk["prompt"].
# Keep every placeholder exactly as returned. Use chunk["id"] as chunk_id.
translated_chunks = [
    {"chunk_id": chunk_id, "translated_text": translated_text}
    for chunk_id, translated_text in completed_translations
]
result = finish_markdown_agent_translation(job, translated_chunks)
# Inspect result["warnings"], then use result["content"].
```

`source_text` und `completed_translations` oben sind die vom Host-Agenten bereitgestellten Quelltexte und tatsächlichen
Übersetzungen. Sie bilden keine automatische Anbieterschleife. Wenn sich das Ziel ändert und dadurch relative Pfade betroffen sind, rufen Sie
auf, bevor Sie speichern, und prüfen Sie die umgeschriebenen Codebeispiele: `rewrite_markdown_paths`
Bevor Sie speichern, rufen Sie

```python
from co_op_translator.api import rewrite_markdown_paths

content = rewrite_markdown_paths(
    result["content"],
    source_path="docs/guide.md",
    target_path="translations/ko/docs/guide.md",
    policy={
        "language_code": "ko",
        "root_dir": ".",
        "translations_dir": "translations",
        "translation_types": ["markdown"],
    },
)
```

Senden Sie mit MCP das vollständige Original `job` und die übersetzten Textabschnitte an
`finish_markdown_agent_translation`und schreiben Sie anschließend das zurückgegebene `content`.

## Agentengestützte Notebooks

Verwenden Sie stattdessen `start_notebook_agent_translation(notebook, language_code, source_path)` und
`finish_notebook_agent_translation(job, translated_chunks)` . Übersetzen Sie
die zurückgegebenen Textabschnitte der Markdown-Zellen. Bewahren Sie Zell-IDs, Code, Ausgaben, Ausführungszähler und Notebook-Metadaten unverändert. Verwenden Sie
bei geänderten Pfaden. `rewrite_notebook_paths` Das Ergebnis von finish speichert den JSON-String in
; Markdown `result["notebook"]`verwendet
. Prüfen Sie `result["content"]`, parsen Sie das Notebook- `result["warnings"]`JSON und vergleichen Sie die Nicht-Markdown-Zellen mit der Quelle.
Konfiguration und aktuelle Referenz

## Verwenden Sie die vorhandene Konfiguration. Für Repository-Batches sind Azure OpenAI-, OpenAI- oder

Anthropic-Zugangsdaten erforderlich; Bildtext erfordert zusätzlich Azure AI Vision. Der oben beschriebene
Host-Agent-Modus verwendet diese Anbieter-Zugangsdaten nicht.
Anbieterkonfiguration

- [Python-API](https://azure.github.io/co-op-translator/configuration/)
- [MCP-Einrichtung und -Tools](https://azure.github.io/co-op-translator/api/)
- [CLI-Referenz](https://azure.github.io/co-op-translator/mcp/)
- [Ziehen Sie bei abweichendem Verhalten die Hilfe der installierten Version und diese Referenzen heran.](https://azure.github.io/co-op-translator/cli/)

Verwenden Sie bei abweichendem Verhalten die Hilfe der installierten Version und diese Referenzen.
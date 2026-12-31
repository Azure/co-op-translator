# CLI-Referenz

Co-op Translator installiert die folgenden Befehlszeileneinstiegspunkte:

- `translate`
- `evaluate`
- `migrate-links`
- `co-op-review`
- `co-op-translator-mcp`

Die `translate`, `evaluate`, `migrate-links`- und `co-op-review` Befehle werden über `co_op_translator.__main__`aufgerufen, das die Befehlsimplementierung anhand des aufgerufenen Skriptnamens auswählt. Der MCP-Server verwendet `co_op_translator.mcp.server` direkt.

Wenn Sie sich zwischen CLI, Python-API und MCP entscheiden, beginnen Sie mit [Workflow auswählen](workflows.md).

## Konsolenausgabe

Interaktive Terminals verwenden Rich-Formatierung für Befehlsüberschrift, Fortschritt und Zusammenfassungen. CI- und nicht interaktive Ausgaben werden automatisch als einfacher Text ausgegeben.

Setzen Sie `CO_OP_TRANSLATOR_OUTPUT_STYLE=plain` , um einfache Textausgabe zu erzwingen, oder `CO_OP_TRANSLATOR_OUTPUT_STYLE=rich` , um Rich-Ausgabe zu erzwingen. Setzen Sie `CO_OP_TRANSLATOR_NO_PROGRESS=1` , um Zusammenfassungen beizubehalten und gleichzeitig laufende Fortschrittsbalken zu unterdrücken.

Verwenden Sie `translate --json-events progress.ndjson` , wenn ein anderes System
maschinenlesbaren Fortschritt benötigt. Die CLI gibt weiterhin für Menschen lesbare Ausgaben aus, während
die versionierten `co-op.translation.event.v1` Ereignisse mit
stabilen Feldern wie `type`, `stage_key`, `completed`, `total`und
`current_path`.

## Erster CLI-Durchlauf

Beginnen Sie hier, wenn Sie Co-op Translator über ein Terminal verwenden:

1. Konfigurieren Sie einen LLM-Anbieter wie beschrieben unter [Konfiguration](configuration.md).
2. Wählen Sie den Inhaltstyp aus, den Sie übersetzen möchten.
3. Führen Sie zuerst einen gezielten Befehl aus, z. B. eine Übersetzung ausschließlich von Markdown.
4. Verwenden Sie `--dry-run` vor größeren Änderungen am Repository.
5. Verwenden Sie `co-op-review` nach der Übersetzung, um Struktur und Aktualität zu prüfen.

| Ziel | Zu verwendender Befehl |
| --- | --- |
| Markdown-Dokumente übersetzen | `translate -l "ko" -md` |
| Notebooks übersetzen | `translate -l "ko" -nb` |
| Bildtext übersetzen | `translate -l "ko" -img` |
| Arbeit in der Vorschau anzeigen, ohne Dateien zu schreiben | `translate -l "ko" -md --dry-run` |
| Vorhandene Übersetzungen überprüfen | `co-op-review -l "ko"` |
| Notebook- und Markdown-Links aktualisieren | `migrate-links -l "ko" --dry-run` |
| Tools für einen MCP-Client bereitstellen | Konfigurieren Sie den [MCP-Server](mcp.md) anstatt CLI-Befehle direkt auszuführen. |

## translate

Übersetzt Markdown-Dateien, Notebooks und Bildtext in eine oder mehrere Zielsprachen.

```bash
translate -l "ko ja fr"
```

### Häufige Beispiele

Nur Markdown übersetzen:

```bash
translate -l "de" -md
```

Nur Notebooks übersetzen:

```bash
translate -l "zh-CN" -nb
```

Dokumentationsübersetzungen schreiben nach `docs/i18n/<lang>/`:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md
```

`--source` ist ein Alias für `--root-dir`, und `--output` ist ein Alias für
`--translations-dir`. Ein Ausgabepfad, der bereits im Quellverzeichnis liegt, etwa
`--source docs --output docs/i18n`, wird korrekt aufgelöst und automatisch
von der Quellenermittlung ausgeschlossen. Dasselbe Pfadmodell wird für Übersetzung,
Überprüfung und Linkmigration verwendet. Die Bildausgabe bleibt unter
`<source>/translated_images/`. Ohne `--output`wird die Textausgabe standardmäßig nach
`<source>/translations/`.

begrenzt die Suche und stellt Projektterminologie über eine UTF-8-Kontextdatei bereit:

```bash
translate --source docs --output docs/i18n -l "ko" -md \
  --include "guides/**/*.md" --exclude "archive/**" \
  --context-file translation-context.md --non-interactive
```

Der Kontext wird nach den obligatorischen Markdown-Schutzregeln von Co-op Translator eingefügt,
sodass er den Schutz von Code oder Linkzielen nicht deaktivieren kann.

Markdown und Bilder übersetzen:

```bash
translate -l "pt-BR" -md -img
```

Vorhandene Übersetzungen aktualisieren, indem sie gelöscht und neu erstellt werden:

```bash
translate -l "ko" -u
```

Ohne interaktive Eingabeaufforderungen ausführen:

```bash
translate -l "ko ja" -md -y
```

Protokolle speichern:

```bash
translate -l "ko" -s
```

Strukturierte Fortschrittsereignisse schreiben:

```bash
translate -l "ko ja" -md --json-events progress.ndjson
```

Vor einem umfangreichen Durchlauf einen Plan erstellen:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md \
  --include "**/*.md" --dry-run --plan-json plan.json
```

Während `--dry-run`, `--plan-json` ist die einzige angeforderte Ausgabedatei, die
geschrieben wird. Anmeldedaten des Anbieters sind nicht erforderlich.

### Textparallelität

Verwenden Sie `--concurrency` , um mehrere Textdatei-/Sprachpaare gleichzeitig zu verarbeiten:

```bash
translate -l "ko ja fr" -md -nb --concurrency 4
```

Der Standardwert ist `1`, wodurch die sequenzielle Ausführung beibehalten wird. Der Wert muss eine positive
Ganzzahl sein. Die Begrenzung gilt innerhalb jeder Textphase für neue und veraltete Markdown-
und Notebook-Übersetzungen, Formatierungswiederholungen, `--fix`und README-only-Sprachen.
Chunks und Notebook-Zellen innerhalb einer Datei behalten ihre bestehende Verarbeitungsreihenfolge bei.
Die Parallelität der Bildübersetzung bleibt unverändert.

Wählen Sie einen Wert, der zu den Anforderungs- und Tokenkontingenten Ihres Anbieters passt; verringern Sie ihn, wenn
der Anbieter Anforderungen drosselt. Diese Einstellung begrenzt aktive Datei-/Sprachaufträge,
nicht Anforderungen pro Minute. `--dry-run` bleibt eine lokale Schätzung und startet keine
Übersetzungs-Worker.

### Optionen

| Option | Erforderlich | Beschreibung |
| --- | --- | --- |
| `-l`, `--language-codes` | Ja | Durch Leerzeichen getrennte Sprachcodes, z. B. `"es fr de"`oder `"all"`. |
| `-r`, `--root-dir`, `--source` | Nein | Quellverzeichnis. Standardmäßig das aktuelle Verzeichnis. |
| `--translations-dir`, `--output` | Nein | Ausgabeverzeichnis für Markdown und Notebooks. Relative Pfade werden im Quellverzeichnis aufgelöst, sofern sie nicht bereits das Quellverzeichnispräfix enthalten; standardmäßig `translations`. |
| `--include` | Nein | Quellpfade einschließen, die diesem Glob-Muster entsprechen. Für mehrere Muster wiederholen. |
| `--exclude` | Nein | Quellpfade ausschließen, die diesem Glob-Muster entsprechen. Für mehrere Muster wiederholen. |
| `--context-file` | Nein | UTF-8-Terminologie und Stilvorgaben, die nach den obligatorischen Regeln zur Syntaxerhaltung angewendet werden. |
| `--concurrency` | Nein | Maximale Anzahl gleichzeitiger Textdatei-/Sprachübersetzungen. Positive Ganzzahl; Standardwert `1`. |
| `-u`, `--update` | Nein | Vorhandene Übersetzungen für ausgewählte Sprachen löschen und neu erstellen. |
| `-img`, `--images` | Nein | Nur Bilddateien übersetzen. |
| `-md`, `--markdown` | Nein | Nur Markdown-Dateien übersetzen. |
| `-nb`, `--notebook` | Nein | Nur Jupyter-Notebook-Dateien übersetzen. |
| `-d`, `--debug` | Nein | Debug-Protokollierung in der Konsole aktivieren. |
| `-s`, `--save-logs` | Nein | DEBUG-Protokolle speichern unter `<root-dir>/logs/`. |
| `--json-events` | Nein | Maschinenlesbare Fortschrittsereignisse der Übersetzung als NDJSON schreiben. |
| `--plan-json` | Nein | Einen versionierten JSON-Übersetzungsplan schreiben. Diese Option bleibt während `--dry-run`. |
| `-x`, `--fix` | Nein | Markdown-Dateien mit geringer Konfidenz anhand vorheriger Auswertungsergebnisse erneut übersetzen. |
| `-c`, `--min-confidence` | Nein | Konfidenzschwellenwert für `--fix`. Standardwert `0.7`. |
| `--add-disclaimer`, `--no-disclaimer` | Nein | Hinweise zur maschinellen Übersetzung hinzufügen oder unterdrücken. In der CLI standardmäßig aktiviert. |
| `-f`, `--fast` | Nein | Veralteter schneller Bildmodus. |
| `-y`, `--yes`, `--non-interactive` | Nein | Eingabeaufforderungen automatisch bestätigen; nützlich für CI und Agentenläufe. |
| `--repo-url` | Nein | Repository-URL für den Hinweis zum Sparse-Checkout in der README-Sprachentabelle. |
| `--migrate-language-folders` | Nein | Veraltete Alias-Ordner umbenennen, z. B. `cn` oder `tw`, in kanonische BCP-47-Ordner. |
| `--dry-run` | Nein | Sprachordnermigration und Übersetzungsschätzungen in der Vorschau anzeigen, ohne Dateien zu schreiben. |

Wenn kein Typ-Flag angegeben ist, `translate` verarbeitet Markdown, Notebooks und Bilder. Für Bilder ist GPT-6.1 Terra auf Azure OpenAI voreingestellt. [Terra konfigurieren oder separate OCR auswählen](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

## evaluate

Bewertet die Qualität übersetzter Markdown-Texte für eine Sprache.

!!! warning "Experimentell"
    `evaluate` ist experimentell. Das Tool kann regelbasierte und LLM-basierte Qualitätsprüfungen verwenden, schreibt Auswertungsergebnisse in die Übersetzungsmetadaten, und sein Bewertungsmodell sowie das Verhalten der Metadaten können sich ändern.

```bash
evaluate -l "ko"
```

### Häufige Beispiele

Einen strengeren Schwellenwert für geringe Konfidenz verwenden:

```bash
evaluate -l "es" -c 0.8
```

Nur regelbasierte Prüfungen ausführen:

```bash
evaluate -l "fr" -f
```

Nur LLM-basierte Prüfungen ausführen:

```bash
evaluate -l "ja" -D
```

### Optionen

| Option | Erforderlich | Beschreibung |
| --- | --- | --- |
| `-l`, `--language-code` | Ja | Einzelner auszuwertender Sprachcode. Alias-Codes werden normalisiert. |
| `-r`, `--root-dir` | Nein | Projektverzeichnis. Standardmäßig das aktuelle Verzeichnis. |
| `-c`, `--min-confidence` | Nein | Schwellenwert beim Auflisten von Übersetzungen mit geringer Konfidenz. Standardwert `0.7`. |
| `-d`, `--debug` | Nein | Debug-Protokollierung aktivieren. |
| `-s`, `--save-logs` | Nein | DEBUG-Protokolle speichern unter `<root-dir>/logs/`. |
| `-f`, `--fast` | Nein | Nur regelbasierte Auswertung. |
| `-D`, `--deep` | Nein | Nur LLM-basierte Auswertung. |

Standardmäßig `evaluate` verwendet sowohl regelbasierte als auch LLM-basierte Auswertung. Die Ergebnisse werden in die Übersetzungsmetadaten geschrieben und in der Konsole zusammengefasst.

## co-op-review

Führt deterministische Wartungsprüfungen für Übersetzungen ohne API-Anmeldedaten aus.

!!! note "Beta"
    `co-op-review` ist ein deterministischer Überprüfungsbefehl in der Beta-Phase. Er ruft keine Modellanbieter auf und schreibt keine Dateien, aber seine Prüfungen und das Ausgabeschema für Probleme können sich weiterentwickeln.

```bash
co-op-review -l "ko"
```

### Häufige Beispiele

Koreanische und japanische Übersetzungen aus dem aktuellen Verzeichnis überprüfen:

```bash
co-op-review -l "ko ja"
```

Ein bestimmtes Projektverzeichnis überprüfen:

```bash
co-op-review -l "fr" -r ./my-course
```

Nach einer README-only-Übersetzung nur die README überprüfen:

```bash
translate -l "ko" --readme-only -y
co-op-review -l "ko" --readme-only --format github
```

`--readme-only` ignoriert andere Dokumente und verschachtelte READMEs. Der Befehl schlägt fehl, wenn die Stamm-
`README.md` fehlt. In Kombination mit `--changed-from`wird nur die README überprüft,
wenn sich die Quelldatei geändert hat. Eine README-only-Übersetzung lässt die Quell-README
unverändert, einschließlich aller Markierungen für gemeinsame Abschnitte.

Nur Quelldateien überprüfen, die sich gegenüber einer Basisreferenz geändert haben:

```bash
co-op-review -l "ko" --changed-from origin/main
```

GitHub-Flavored-Markdown-Ausgabe für CI-Zusammenfassungen ausgeben:

```bash
co-op-review -l "ko ja" --changed-from origin/main --format github
```

Einen versionierten Prüfbericht als JSON ausgeben:

```bash
co-op-review --source docs --output docs/i18n -l "ko" --format json
```

### Optionen

| Option | Erforderlich | Beschreibung |
| --- | --- | --- |
| `-l`, `--language-code` | Nein | Zu überprüfender Sprachcode. Kann mehrfach oder als durch Leerzeichen getrennter Wert angegeben werden. Standardmäßig alle erkannten Übersetzungssprachen. |
| `-r`, `--root-dir`, `--source` | Nein | Quellverzeichnis. Standardmäßig das aktuelle Verzeichnis. |
| `--translations-dir`, `--output` | Nein | Ausgabeverzeichnis für Übersetzungen. Standardmäßig `translations` im Quellverzeichnis. |
| `--include` | Nein | Quellpfade einschließen, die diesem Glob-Muster entsprechen. Für mehrere Muster wiederholen. |
| `--exclude` | Nein | Quellpfade ausschließen, die diesem Glob-Muster entsprechen. Für mehrere Muster wiederholen. |
| `--changed-from` | Nein | Git-Referenz, mit der die Überprüfung auf geänderte Quelldateien beschränkt wird. |
| `--readme-only` | Nein | Nur die Stamm- `README.md` Übersetzung überprüfen. |
| `--format` | Nein | Ausgabeformat: `text`, `github`, oder `json`. Standardmäßig `text`. |

`co-op-review` prüft auf fehlende oder veraltete Übersetzungen, Markdown- und Notebook-
Struktur, geschützte Code-Literale, lokale Links, fehlende oder doppelte Text-
blöcke und verdächtige, unverändert gebliebene englische Textpassagen. Prüfungen auf Vollständigkeit und nicht übersetzte
Textpassagen beruhen auf deterministischen Heuristiken; sie erkennen verdächtige Ausgaben, beweisen aber
nicht deren sprachliche Qualität. Fehlende Links und verdächtige Textpassagen sind standardmäßig Warnungen; strukturelle Probleme, Aktualitätsprobleme, fehlende Textblöcke
und Probleme mit geschützten Literalen lassen den Befehl fehlschlagen.
und Fehler bei geschützten Literalen lassen den Befehl fehlschlagen.

## co-op-translator-mcp

Führt den Co-op Translator MCP-Server für Agenten, Editoren und MCP-kompatible Clients aus.

```bash
co-op-translator-mcp
```

Der Standardtransport ist `stdio`. Siehe die Anleitung [MCP-Server](mcp.md) für Clientkonfiguration, Tools, Ressourcen und Sicherheitshinweise.

### Optionen

| Option | Erforderlich | Beschreibung |
| --- | --- | --- |
| `--transport` | Nein | MCP-Transport: `stdio`, `streamable-http`, oder `sse`. Standardmäßig `stdio`. |

## migrate-links

Verarbeitet übersetzte Markdown-Dateien erneut und aktualisiert Notebook-Links, sodass sie auf übersetzte Notebooks verweisen, sofern verfügbar.

```bash
migrate-links -l "ko ja"
```

### Häufige Beispiele

Linkaktualisierungen in der Vorschau anzeigen:

```bash
migrate-links -l "ko" --dry-run
```

Alle unterstützten Sprachen ohne Bestätigung verarbeiten:

```bash
migrate-links -l "all" -y
```

Links nur umschreiben, wenn übersetzte Notebooks vorhanden sind:

```bash
migrate-links -l "ko" --no-fallback-to-original
```

### Optionen

| Option | Erforderlich | Beschreibung |
| --- | --- | --- |
| `-l`, `--language-codes` | Ja | Durch Leerzeichen getrennte Sprachcodes oder `"all"`. |
| `-r`, `--root-dir`, `--source` | Nein | Quellverzeichnis. Standardmäßig das aktuelle Verzeichnis. |
| `--translations-dir`, `--output` | Nein | Ausgabeverzeichnis für Übersetzungen. Standardmäßig `translations` unter dem Quellverzeichnis. |
| `--include` | Nein | Quellpfade einschließen, die diesem Glob-Muster entsprechen. Für mehrere Muster wiederholen. |
| `--exclude` | Nein | Quellpfade ausschließen, die diesem Glob-Muster entsprechen. Für mehrere Muster wiederholen. |
| `--image-dir` | Nein | Verzeichnis für übersetzte Bilder relativ zum Stammverzeichnis. Standardmäßig `translated_images`. |
| `--dry-run` | Nein | Dateien anzeigen, die geändert würden, ohne Aktualisierungen zu schreiben. |
| `--fallback-to-original`, `--no-fallback-to-original` | Nein | Originale Notebook-Links verwenden, wenn übersetzte Notebooks fehlen. Standardmäßig aktiviert. |
| `-d`, `--debug` | Nein | Debug-Protokollierung aktivieren. |
| `-s`, `--save-logs` | Nein | Protokolle der Stufe DEBUG speichern unter `<root-dir>/logs/`. |
| `-y`, `--yes`, `--non-interactive` | Nein | Eingabeaufforderungen bei der Verarbeitung aller Sprachen automatisch bestätigen. |

## Maschinenlesbare Schemas

Alle Schemanamen sind versioniert. Innerhalb einer
Version können additive Felder eingeführt werden; Verbraucher sollten ihnen unbekannte Felder ignorieren.

- `co-op.translation.plan.v1` enthält `source`, `output`, `include`,
  `exclude`, `languages`, `new_files`, `outdated_files`, `current_files`,
  `estimated_words`, `estimated_tokens`, und `api_required`. Jedes Dateielement
  enthält `file` und `language`. Pläne für mehrere Stammverzeichnisse umschließen einzelne Pläne in
  `plans`.
- `co-op.translation.event.v1` ist ein JSON-Objekt pro NDJSON-Zeile. Jedes Ereignis
  enthält `schema`, `type`, `run_id`, und `timestamp`. Je nach `type`kann es
  enthalten `file`, `language`, `block`, `attempt`, Fortschritt der Phase, Token-
  und Wortschätzungen oder abschließende `translated` und `failed` Zählwerte. Ereignisse enthalten niemals
  Anmeldedaten, Geheimnisse von Anbietern, Prompts oder übersetzte Dokument-
  inhalte.
- `co-op.translation.verification.v1` enthält das aufgelöste Stammverzeichnis, Quelldateien,
  Sprachen, Status, Fehleranzahl, Verifizierungswerte und Fehlerdatensätze.
  Die Verifizierungswerte beziehen sich auf die Aktualität der Quelle, die Markdown-Struktur,
  Vollständigkeitsheuristiken, geschützte Literale und Links.

## Exitcodes

Befehle für die Automatisierung verwenden die folgenden Prozess-Exitcodes:

| Code | Bedeutung |
| ---: | --- |
| `0` | Erfolg. |
| `1` | Validierungsbefunde, einschließlich eines fehlgeschlagenen Verifizierungsberichts. |
| `2` | Teilweiser Übersetzungsfehler, nachdem andere Dateien verarbeitet wurden. |
| `3` | Ungültige Konfiguration oder Pfade oder fehlende erforderliche Anbietereinrichtung. |
| `4` | Schwerwiegender Ausführungsfehler. |

Erfolgreiche, unveränderte Dateien werden anhand ihrer Quell-Hashes übersprungen, sodass ein
unterbrochener Lauf auf Dateiebene fortgesetzt wird. Fehlgeschlagene Dateien werden beim
nächsten Lauf erneut verarbeitet. Ein gespeicherter Fortsetzungsstatus auf Blockebene ist derzeit nicht verfügbar.

Bei der Markdown-Übersetzung werden umzäunte, eingerückte und Inline-Codebereiche vor Modellaufrufen
geschützt. Außerdem werden HTTP(S) -URLs, GitHub-Fragmentziele, Markdown-
Link- und Bildziele sowie `href`/`src` HTML-Attribute geschützt. Für Menschen lesbare
Beschriftungen und Fließtext können weiterhin übersetzt werden. Behalten Sie Namen von Umgebungsvariablen
, Befehle, Pfade, Produktnamen und Programmierbezeichner in Code-Spans bei
oder fügen Sie explizite Regeln zur Beibehaltung hinzu mit `--context-file`.

## Umgebung

Wenn ein Befehl Anmeldedaten für einen Anbieter benötigt, konfigurieren Sie einen dieser Anbietersätze. `translate --dry-run` und `co-op-review` benötigen keine Anmeldedaten für Anbieter:

```bash
# Azure OpenAI
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# Or OpenAI
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"

# Or Anthropic
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

Bilder verwenden standardmäßig [GPT-6.1 Terra auf Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Um stattdessen eine separate OCR zu verwenden, konfigurieren Sie Document Intelligence Read wie folgt.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

## Ausgabelayout

Textübersetzungen werden gespeichert unter:

```text
translations/<language-code>/<original-path>
```

Übersetzte Bilder werden gespeichert unter:

```text
translated_images/<language-code>/<original-path>
```

Zum Beispiel ergibt die Übersetzung von `README.md` und `docs/setup.md` ins Koreanische Folgendes:

```text
translations/ko/README.md
translations/ko/docs/setup.md
```

## CLI-Beispiele zum Kopieren und Einfügen

Markdown in drei Sprachen übersetzen:

```bash
translate -l "ko ja fr" -md
```

Nur Notebooks übersetzen:

```bash
translate -l "zh-CN" -nb
```

Nur Bilder übersetzen:

```bash
translate -l "pt-BR" -img
```

Markdown-Übersetzung in der Vorschau anzeigen, ohne Dateien zu schreiben:

```bash
translate -l "de es" -md --dry-run
```

Übersetzungen von Markdown mit geringer Konfidenz korrigieren:

```bash
evaluate -l "ko" -c 0.8
translate -l "ko" --fix -c 0.8 -md
```

Markdown-Übersetzung CI-freundlich ausführen:

```bash
translate -l "ko ja" -md -y -s
```

Übersetzte Ausgabe überprüfen:

```bash
co-op-review -l "ko ja"
```

Linkmigration in der Vorschau anzeigen:

```bash
migrate-links -l "ko" --dry-run
```
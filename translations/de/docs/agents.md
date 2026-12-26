# Co-op Translator mit einem KI-Agenten verwenden

Repository-Dokumentation übersetzen und aktuell halten, wenn sich die Quelle ändert.
Der Co-op-Translator-Skill zeigt einem Agenten, wie er den Umfang prüft, eine Vorschau erstellt,
die Inhalte übersetzt und das Ergebnis überprüft.

## Wann er verwendet werden sollte

| Anfrage | Co-op Translator verwenden? |
| --- | --- |
| Verknüpfte Markdown-Lektionen in mehrere Sprachen übersetzen | Ja: Repository-Struktur beibehalten und Ausgabe überprüfen. |
| Vorhandene Übersetzungen nach einem Merge aktualisieren | Ja: fehlende oder veraltete Dateien erkennen und unveränderte Übersetzungen überspringen. |
| Ein Notebook übersetzen und dabei Codezellen und Ausgaben beibehalten | Ja: die agentengestützte Content-API oder einen konfigurierten Anbieter verwenden. |
| Übersetzungsaktualität prüfen, ohne Modellaufrufe auszuführen | Ja: eine deterministische Prüfung ausführen. |
| Einen kurzen Satz im Chat übersetzen | Normalerweise ist kein Tool erforderlich. |
| UI-Zeichenfolgen einer Anwendung in Ressourcenbündeln lokalisieren | Einen Workflow für dieses Ressourcenformat verwenden. |

Es gibt keine feste Schwelle für die Dokumentgröße. Aussagekräftig sind mehrere
Dateien oder Sprachen, Links und Code, die beim Übersetzen erhalten bleiben müssen, sowie wiederholte
Aktualisierungen. Auch ein kleines Repository kann von der Synchronisierung profitieren.

## Skill installieren

Das Paket befindet sich unter
[`plugins/co-op-translator`](https://github.com/Azure/co-op-translator/tree/main/plugins/co-op-translator).
Es enthält ein portables Plugin-Manifest und einen Skill. Erfordert wird ein Agent mit
Zugriff auf lokale Dateien und Befehle. Python, Modellzugangsdaten oder einen
MCP-Server enthält es nicht.

### Codex-Plugin

Registriere in einem Checkout, der das Plugin enthält, dessen Marketplace und installiere es:

```bash
codex plugin marketplace add .
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Sobald das Paket im Upstream-Standard-Branch verfügbar ist, kann eine Remote-Installation
Folgendes verwenden:

```bash
codex plugin marketplace add Azure/co-op-translator --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
```

Die Sparse-Pfade beschränken den Checkout auf die Marketplace- und Plugin-Dateien. Füge
`--ref <branch-or-tag>` hinzu, wenn du ein Paket testest, bevor es den Standard-
Branch erreicht.

Öffne nach der Installation eine neue Agentensitzung. In einem unterstützten Desktop-Client
wird das Plugin im Marketplace des Repositorys außerdem im Plugin-Browser angezeigt.
Wenn Änderungen nicht angezeigt werden, lade den Client wie in der Plugin-Dokumentation beschrieben neu.

### Andere Clients, die Agent Skills unterstützen

Kopiere das vollständige `plugins/co-op-translator/skills/co-op-translator` Verzeichnis
an einen von deinem Client unterstützten Skill-Speicherort. Belasse `references/` zusammen mit
`SKILL.md`. Befolge die Installationsanweisungen des Clients; wenn du einen Skill
irgendwo in einem Repository ablegst, heißt das nicht, dass der Client ihn lädt.

Für Clients, die MCP verwenden, stellt der vorhandene [MCP-Server](mcp.md) dieselben
Übersetzungs-APIs bereit. Konfiguriere ihn separat, wenn du statt lokaler Python-Befehle
Tool-Aufrufe verwenden möchtest.

## Den Agenten mit einer Übersetzung beauftragen

Für die erste ausdrückliche Verwendung mit dem Codex-Plugin:

```text
Use $co-op-translator:co-op-translator to translate this repository's Markdown
docs into Korean and Japanese. Preview the work, run the translation, and check
the results.
```

Codex bezeichnet Plugin-Skills als `plugin-name:skill-name`. Wenn du stattdessen den
eigenständigen Skill kopiert hast, lautet sein Name `co-op-translator`. Verwende den Namen, der im
Skill-Auswahlmenü deines Clients angezeigt wird.

Probiere anschließend eine Anfrage ohne den Produktnamen aus:

```text
The English docs changed after the merge. Sync the existing Korean and Japanese
translations and show any remaining issues.
```

Der Skill unterstützt implizite Aufrufe. Ob er ausgewählt wird, hängt vom
Host, der Anfrage und den anderen verfügbaren Skills ab. Durch die Installation wird der Skill
verfügbar, aber seine Auswahl bei jeder Übersetzungsanfrage ist nicht garantiert.

## Festlegen, wer die Modellaufrufe ausführt

| Modus | Was geschieht | Zugangsdaten |
| --- | --- | --- |
| Repository-Stapelverarbeitung | Co-op Translator erkennt Dateien, ruft einen Anbieter auf, schreibt Übersetzungen und Aktualisierungsmetadaten. | [Azure OpenAI, OpenAI oder Anthropic](configuration.md) |
| Agentengestützte Inhalte | Der Host-Agent übersetzt vorbereitete Markdown- oder Notebook-Abschnitte; Co-op Translator setzt die Inhalte wieder zusammen. | Kein separater LLM-Schlüssel für Co-op Translator |
| Prüfung oder Probelauf | Co-op Translator prüft lokale Dateien oder schätzt den Arbeitsaufwand. | Keine Zugangsdaten für Anbieter |

Ein Agentenabonnement stellt keine Zugangsdaten für Anbieter für Repository-
Stapelverarbeitungen bereit. Agentengestützte Inhalte erzeugen keine Repository-Synchronisierungsmetadaten.
Agentengestützte Übersetzungen verbrauchen weiterhin das Modellkontingent des Host-Agenten.
Bei Repository-Stapelverarbeitungen gelten Abrechnung und Kontingent des konfigurierten Anbieters. Prüfungen und
Probeläufe führen keine Übersetzungsmodellaufrufe aus. Wenn du einen Agenten damit beauftragst,
werden dennoch dessen Kontingentressourcen beansprucht.
Für die Übersetzung von Bildtext wird der [konfigurierte Bildanbieter verwendet](configuration.md#azure-ai-vision). Siehe die [API-](api.md) und [MCP-Beispiele](mcp.md) für die genauen Verträge.

Bei der normalen Synchronisierung werden veraltete Dateien erneut übersetzt und akzeptierte
menschliche Formulierungen können überschrieben werden. Überprüfe den Diff. Integrationen, die akzeptierte Änderungen beibehalten, können
den optionalen [Übersetzungsstatusanbieter](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## verwenden

Wenn dein Repository Co-op Translator bereits nutzt, füge den Agentenhinweisen eine kurze Anweisung hinzu,
die dein Client tatsächlich liest. Zum Beispiel:

```text
For repository documentation translation or synchronization, use the
co-op-translator skill when available. Keep our existing source root, language
selection, and output layout. Preview the work, run the authorized translation,
then review freshness and run our documentation checks.
```

Dies ist ein Routing-Hinweis für dieses Repository. Er installiert das Paket nicht und
registriert den Skill auch nicht global.

## Entdeckung vor der Installation

Dies sind getrennte Schritte:

1. **Das Projekt finden.** Durchsuchbare Dokumentation, Paketmetadaten, Links aus
   verwendenden Repositorys und ein veröffentlichtes Verzeichnis bieten Agenten Möglichkeiten,
   auf Co-op Translator zu stoßen.
2. **Die Integration installieren oder aktivieren.** Ein Benutzer oder Agent lädt den Skill über
   einen unterstützten Installationspfad.
3. **Den Skill für eine Aufgabe auswählen.** Der Host sieht dessen Beschreibung und kann ihn für eine passende
   Anfrage auswählen.

Eine README-Änderung allein kann nicht dafür sorgen, dass jeder Agent ein Tool entdeckt und installiert. Der
Repository-Marketplace ist ein Verteilungsweg, kein öffentliches Verzeichnis.
Die Veröffentlichung in einem öffentlichen Verzeichnis erfordert eine separate Einreichung und Prüfung. Siehe
[Plugin-Wartung](agent-plugin-maintenance.md) für Paketierung und Validierung.
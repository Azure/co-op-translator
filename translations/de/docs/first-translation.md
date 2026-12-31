# Ein kleines Projekt übersetzen, bearbeiten und prüfen

Beginne mit zwei kurzen Markdown-Dateien und einer Zielsprache. Du siehst, wo Übersetzungen gespeichert werden, was passiert, wenn sich der Quelltext ändert, und wie du das Ergebnis überprüfst.

## Aufgezeichnete Ergebnisse

Das Beispiel wurde am 19. September 2026 mit Co-op Translator 0.21.0 und Azure OpenAI ausgeführt (`gpt-5-mini`). Die unveränderten CLI-Befehle wurden über Clicks `CliRunner` ausgeführt, wobei das erstellte Wheel und die vorhandenen Python-Abhängigkeiten verwendet wurden.

| Schritt | Ergebnis |
| --- | --- |
| Vorschau | Exit 0; keine Modellübersetzung angefordert |
| Erstübersetzung | Exit 0; 27,36 Sekunden |
| Erstprüfung | Exit 0 |
| README bearbeiten und prüfen | Exit 1; veraltete Übersetzung erkannt |
| Übersetzung aktualisieren | Exit 0; 22,17 Sekunden |
| Prüfung nach der Aktualisierung | Exit 0; keine Fehler oder Warnungen |
| Unveränderte Anleitung | Identische Bytes vor und nach der README-Aktualisierung |
| Erneut ausführen | Exit 0; identische Hashes für alle Übersetzungsdateien |

Dies sind einzelne Laufzeitmessungen und keine Leistungsgarantien. Die Einrichtungszeit ist nicht enthalten; die Abrechnung durch den Anbieter wurde nicht erfasst. Auch bei einem unveränderten Lauf kann weiterhin eine Verfügbarkeitsprüfung des Anbieters erfolgen.

Sieh dir die [Erstübersetzung](../../../docs/assets/demo/before.txt), [aktualisierte Übersetzung](../../../docs/assets/demo/after.txt), [vollständigen Übersetzungs-Diff](../../../docs/assets/demo/update.diff), [Prüfung auf veraltete Übersetzung](../../../docs/assets/demo/review-stale.txt), [abschließende Prüfung](../../../docs/assets/demo/review-after.txt)sowie die [Ausführungsdetails](../../../docs/assets/demo/results.json)an. Bei einer Übersetzung der gesamten Datei können sich auch andere Formulierungen ändern, wie der aufgezeichnete Diff zeigt. Beide Textartefakte enthalten weiterhin den generierten Haftungsausschluss.

Eine menschliche Prüfung ist weiterhin wichtig: In der aufgezeichneten Aktualisierung wird `[사용 가이드](guide.md)을`verwendet; das koreanische Partikel sollte `[사용 가이드](guide.md)를`lauten. Die Textartefakte übernehmen diese Ausgabe unverändert, statt eine bearbeitete Übersetzung als Modellausgabe auszugeben. Die strukturelle Prüfung besteht trotz dieses Formulierungsproblems.

## 1. Einen kleinen Ordner vorbereiten

Verwende Python 3.11–3.14 und die [Einrichtung der virtuellen Umgebung](configuration.md#local-runtime-setup). Die unten angegebene feste Version reproduziert das aufgezeichnete Beispiel mit 0.21.0; sie ist nicht die empfohlene Version für ein neues Projekt. Befolge für eine neue Einrichtung die Konfigurationsanleitung. [Agenten-Workflows](agents.md) erfordern Version 0.22.0 oder höher.

Um dieses Beispiel zu reproduzieren, installiere die aufgezeichnete Version:

```bash
python -m pip install co-op-translator==0.21.0
mkdir translation-demo
cd translation-demo
git init
```

Lade [README.txt](../../../docs/assets/demo/README.txt) und [guide.txt](../../../docs/assets/demo/guide.txt) in diesen Ordner herunter und speichere sie unter den Namen `README.md` und `guide.md`. Es handelt sich um kleine fiktive Projektdokumente; die Installation einer Anwendung ist nicht erforderlich.

Die README enthält einen Codeblock und einen Link zu `guide.md`. Ihr letzter Satz lautet:

```text
Notes are saved locally.
```

Behalte nur diese beiden Quelldokumente in diesem Ordner. Alle folgenden Befehle werden in `translation-demo` ausgeführt und funktionieren in Bash und PowerShell.

## 2. Vorschau ohne Zugangsdaten

```bash
translate -l "ko" -md --dry-run
```

Die Vorschau schätzt den Übersetzungsaufwand, ohne ein Modell aufzurufen oder Übersetzungen zu schreiben. Die Token-Schätzungen sind kein Abrechnungsangebot. Beim ersten Lauf sollten beide Markdown-Dateien als neue Aufgaben erkannt werden.

## 3. Einen Anbieter auswählen und übersetzen

Richte einen Anbieter mithilfe der [Konfigurationsanleitung](configuration.md)ein: Azure OpenAI, OpenAI oder Anthropic. Für Textübersetzungen mit OpenAI und Anthropic ist kein Azure-Konto erforderlich. Für dieses Beispiel werden keine Bilddienste benötigt.

Wenn du eine lokale `.env` Datei verwendest, füge sie `.env` zu diesem Ordner hinzu. Die `.gitignore`Übersetzungsaufrufe verwenden dein Anbieterkonto und können Kosten verursachen.

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Öffne `translations/ko/README.md` und `translations/ko/guide.md`. Überprüfe die koreanische Formulierung, den Codeblock und den Link in der übersetzten README zur übersetzten Anleitung. Die Ausgabeformulierung variiert je nach Modell.

`co-op-review` überprüft Aktualität, Struktur und lokale Links. Ein erfolgreiches Ergebnis bestätigt nicht die sprachliche Richtigkeit. Behebe alle gemeldeten Fehler, bevor du fortfährst.

Halte den erfolgreichen Ausgangszustand mit Git fest (konfiguriere bei Bedarf zuerst deine Git-Identität):

```bash
git add README.md guide.md translations
git commit -m "Record initial Korean translation"
```

## 4. Den Quelltext ändern

Ersetze in `README.md`den Inhalt von `Notes are saved locally.` durch:

```text
Notes are saved locally as Markdown files.
```

Lass `guide.md` unverändert. Führe dann Folgendes aus:

```bash
co-op-review -l "ko"
translate -l "ko" -md --dry-run
```

Die Prüfung sollte melden, dass die README-Übersetzung veraltet ist, und erfolglos beendet werden. Dies ist der erwartete Zwischenzustand. Die Vorschau sollte für die geänderte README neue Aufgaben erkennen.

## 5. Aktualisieren und den Diff prüfen

```bash
translate -l "ko" -md
git diff -- README.md translations/ko/README.md
git diff -- translations/ko/guide.md
co-op-review -l "ko"
```

Sieh dir den tatsächlichen Diff an: Die CLI übersetzt die geänderte Datei standardmäßig erneut, sodass das Modell auch andere Formulierungen in dieser Datei überarbeiten kann. Für die unveränderte Anleitung sollte es keinen Diff geben. Die Prüfung sollte die README nicht mehr als veraltet melden; untersuche alle weiteren Meldungen, statt sie zu ignorieren.

Die blockweise Beibehaltung menschlicher Markdown-Bearbeitungen erfordert einen optionalen Übersetzungsstatusanbieter in der [Python-API](api.md). Dieser ist bei diesen CLI-Befehlen nicht aktiviert.

## 6. Ohne Änderungen erneut ausführen

Übernimm den aktualisierten Quelltext und die Übersetzung in Git:

```bash
git add README.md translations
git commit -m "Update Korean translation after source edit"
translate -l "ko" -md
git diff --exit-code -- translations
```

Wenn die Übersetzungen aktuell und die Konfiguration unverändert ist, überspringt der Übersetzer die Dateien. Der letzte Git-Befehl sollte keinen Diff ausgeben und erfolgreich beendet werden.

## Nächste Schritte

- [Nur eine README übersetzen und einen Pull Request eröffnen](github-actions.md#your-first-readme-translation-pr).
- [CLI, Python-API oder MCP auswählen](workflows.md).
- [Ein Übersetzungsproblem melden, ohne Code zu schreiben](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml).
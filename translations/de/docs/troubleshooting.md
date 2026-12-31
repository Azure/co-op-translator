# Fehlerbehebung

Verwenden Sie diese Seite, wenn ein Übersetzungslauf unerwartet erfolgreich ist, während der Konfiguration fehlschlägt oder eine Ausgabe erzeugt, die überprüft werden muss.

## Erste Schritte

1. Führen Sie zuerst einen gezielten Befehl aus, zum Beispiel `translate -l "ko" -md`.
2. Fügen Sie `-d` für Debug-Protokolle in der Konsole hinzu.
3. Fügen Sie `-s` hinzu, um Debug-Protokolle unter `<root-dir>/logs/`.
4. Führen Sie `co-op-review` nach der Übersetzung aus, um Aktualität, Struktur und lokale Links zu überprüfen.

```bash
translate -l "ko" -md -d -s
co-op-review -l "ko"
```

## Konfigurationsfehler

### Kein Sprachmodell-Anbieter

Fehler:

```text
No language model configuration found.
```

Behebung:

- Konfigurieren Sie Azure OpenAI, OpenAI oder Anthropic.
- Vergewissern Sie sich, dass die Variablen in der Umgebung verfügbar sind, in der der Befehl ausgeführt wird.
- Für die lokale Verwendung legen Sie sie in `.env` im Stammverzeichnis des Projekts ab.

Siehe [Konfiguration](configuration.md).

### Warnung zur Einstellung der Bildanalyse

Die Warnung bedeutet, dass für die Bildübersetzung Azure Vision Image Analysis 4.0 verwendet wird. Microsoft wird diesen Dienst am 25. September 2028 einstellen. Bestehende Aufrufe können bis zur Einstellung weiterhin ausgeführt werden. [Wählen Sie einen Ersatz](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) in Ihrer lokalen Umgebung und in Ihren CI-Workflows.

### Anmeldedaten des Bildanbieters fehlen

- Legen Sie für Document Intelligence Read `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`, `AZURE_AI_SERVICE_API_KEY` und `AZURE_AI_SERVICE_ENDPOINT`.
- fest. Prüfen Sie beim standardmäßigen GPT-6.1 Terra-Anbieter die Azure-OpenAI-Anmeldedaten und die Bereitstellung. Falls die Bereitstellung fehlt, überprüfen Sie `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` für die konfigurierte Ressource.
- Um nur Text zu übersetzen, verwenden Sie `-md`, `-nb` oder beides.

### Ungültiger Schlüssel oder Endpunkt

Zu den Symptomen gehören `401`, geschwärzte Berechtigungsfehler oder Fehler beim Zugriff auf den Endpunkt.

Behebung:

- Vergewissern Sie sich, dass der Schlüssel zu derselben Azure-Ressource gehört wie der Endpunkt.
- Vergewissern Sie sich bei Verwendung von `-img`.
- dass der Azure-OpenAI-Bereitstellungsname und die API-Version mit Ihrer Bereitstellung übereinstimmen.
- Führen Sie den Befehl mit Debug-Protokollen aus: `translate -l "ko" -md -d -s`.

## Es wurden keine Dateien übersetzt

Häufige Ursachen:

- Die ausgewählten Flags passen nicht zu Ihren Dateien.
- Übersetzte Dateien sind bereits vorhanden.
- Die Quelldateien befinden sich in ausgeschlossenen Verzeichnissen.
- Der Befehl wird im falschen Projektstammverzeichnis ausgeführt.

Prüfungen:

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -nb --dry-run
translate -l "ko" -img --dry-run
```

Verwenden Sie `--root-dir` wenn der Befehl außerhalb des Projektstammverzeichnisses ausgeführt wird.

## Unerwartetes Linkverhalten

Das Umschreiben von Links hängt von den ausgewählten Inhaltstypen ab:

- `-nb` einbezogen: Notebook-Links können auf übersetzte Notebooks verweisen.
- `-nb` ausgeschlossen: Notebook-Links können weiterhin auf Quell-Notebooks verweisen.
- `-img` einbezogen: Bildlinks können auf übersetzte Bilder verweisen.
- `-img` ausgeschlossen: Bildlinks können weiterhin auf Quellbilder verweisen.

Führen Sie eine vollständige Inhaltsübersetzung aus, wenn alle internen Links bevorzugt auf übersetzte Ausgaben verweisen sollen:

```bash
translate -l "ko" -md -nb -img
```

Führen Sie nach der Übersetzung eine Linküberprüfung aus:

```bash
co-op-review -l "ko"
```

## Probleme bei der Markdown-Darstellung

Wenn übersetztes Markdown falsch dargestellt wird:

- Prüfen Sie, ob der Frontmatter-Block mit `---`.
- beginnt und endet.
- Führen Sie `co-op-review` aus, um häufige Strukturprobleme zu erkennen.
- Übersetzen Sie die betreffende Datei erneut, wenn die Ausgabe beschädigt wurde.

```bash
co-op-review -l "ko" --format github
```

## GitHub Action wurde ausgeführt, aber es wurde kein Pull Request erstellt

Wenn `peter-evans/create-pull-request` meldet, dass der Branch nicht vor dem Basis-Branch liegt, wurden im Workflow keine Dateien zum Committen gefunden.

Mögliche Ursachen:

- Der Übersetzungslauf hat keine Änderungen erzeugt.
- `.gitignore` schließt `translations/`, `translated_images/`, oder übersetzte Notebooks aus.
- `add-paths` stimmt nicht mit den generierten Ausgabeverzeichnissen überein.
- Der Übersetzungsschritt wurde vorzeitig beendet.

Lösungen:

1. Vergewissern Sie sich, dass generierte Dateien in `translations/` oder `translated_images/`.
2. vorhanden sind. `.gitignore` Vergewissern Sie sich, dass
3. generierte Ausgaben nicht ignoriert. `add-paths`:

   ```yaml
   with:
     add-paths: |
       translations/
       translated_images/
   ```

4. Verwenden Sie passende

   ```bash
   translate -l "ko" -md -d -s
   ```

5. Fügen Sie dem Übersetzungsbefehl vorübergehend Debug-Flags hinzu:

   ```yaml
   permissions:
     contents: write
     pull-requests: write
   ```

## Übersetzungsqualität

Maschinelle Übersetzungen müssen möglicherweise von Menschen überprüft werden. Verwenden Sie `evaluate` nur, wenn Sie experimentelle Qualitätsbewertungen und Workflows zur Überarbeitung von Übersetzungen mit geringer Konfidenz wünschen.

!!! Warnung „Experimentell“
    `evaluate` kann regelbasierte und LLM-basierte Prüfungen verwenden; das Bewertungsmodell und das Verhalten der Metadaten können sich ändern. Verwenden Sie es nicht in verpflichtenden CI-Prüfungen, es sei denn, Ihr Workflow ist auf Änderungen vorbereitet.

Verwenden Sie für deterministische CI-Prüfungen stattdessen `co-op-review` .
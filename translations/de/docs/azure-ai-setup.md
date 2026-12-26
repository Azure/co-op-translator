# Azure AI-Einrichtung

Verwenden Sie diese Anleitung, um Azure OpenAI für die Übersetzung von Texten und Bildern zu konfigurieren oder einen separaten OCR-Dienst hinzuzufügen.

## Von Azure Vision Image Analysis migrieren

!!! warning "Azure Vision Image Analysis 4.0 wird am 25. September 2028 eingestellt"
    Microsoft hat [Image Analysis 4.0 eingestellt](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis). Anfragen schlagen nach der Einstellung fehl. Um diesen Anbieter vorübergehend beizubehalten, legen Sie explizit `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` fest und behalten Sie die Azure AI Service-Anmeldedaten bei.

Ab Version 0.25.0 wird bei einem nicht festgelegten oder leeren Anbieter **GPT-6.1 Terra in Azure OpenAI**. Dadurch wird das vollständige Bild an Ihre konfigurierte Azure OpenAI-Ressource gesendet, selbst wenn separate OCR-Schlüssel vorhanden sind. Prüfen Sie vor dem Upgrade Ihre Anforderungen an die Datenverarbeitung und Ihre Bereitstellung. Dies betrifft `translate -img`, Ausführungen ohne Content-Type-Flags und API-Workflows, die Bilder übersetzen. Nur Text betreffende Ausführungen sind nicht betroffen.

Wählen Sie eine dieser Optionen in der `.env` Datei Ihres Projekts oder im Übersetzungsschritt `env` in GitHub Actions aus.

| Anbieter | Legen Sie `CO_OP_TRANSLATOR_VISION_PROVIDER` auf | Zu prüfen |
| --- | --- | --- |
| [GPT-6.1 Terra in Azure OpenAI](#translate-images-with-azure-openai) | `azure_openai` (Standard) | Konfigurieren Sie Ihre Terra-Bereitstellung. Ein separater OCR-Schlüssel oder Endpunkt ist nicht erforderlich. |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | Behalten Sie Ihr Textmodell bei. Prüfen Sie, ob die Ressource hinter `AZURE_AI_SERVICE_ENDPOINT` Read unterstützt und ob der Schlüssel zu dieser Ressource gehört. |


Der [OCR-Migrationsleitfaden von Microsoft](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) führt Document Intelligence als Alternative auf. Testen Sie den neuen Anbieter mit einem frischen Bild, bevor Sie einen vollständigen Workflow umstellen. Vorhandene Übersetzungen können aus dem Cache wiederverwendet werden.

## Voraussetzungen

- Ein Azure-Abonnement.
- Berechtigung zum Erstellen oder Verwenden von Azure AI-Ressourcen und Modellbereitstellungen.
- Zugriff auf die für den ausgewählten Anbieter erforderlichen Azure-Ressourcen.

## Ein Azure AI-Projekt erstellen

1. Öffnen Sie [Azure AI Foundry](https://ai.azure.com).
2. Erstellen Sie ein Projekt oder wählen Sie eines aus.
3. Erstellen Sie einen AI-Hub für das Projekt oder wählen Sie einen aus.
4. Öffnen Sie nach der Erstellung die Projektübersicht.

## Ein Azure OpenAI-Modell bereitstellen

1. Öffnen Sie im Projekt **Modelle + Endpunkte**.
2. Wählen Sie **Modell bereitstellen**.
3. Wählen Sie `gpt-6.1-terra` für den standardmäßigen Bild-Workflow oder Ihr bevorzugtes Modell für Text aus.
4. Stellen Sie das Modell bereit.
5. Notieren Sie sich den Endpunkt, den Bereitstellungsnamen, den Modellnamen, den API-Schlüssel und die API-Version.

!!! note
    Die Azure OpenAI-API-Version ist von der in Azure AI Foundry angezeigten Modellversion getrennt. Wählen Sie eine für Ihre Bereitstellung unterstützte API-Version aus.

## Bilder mit Azure OpenAI übersetzen

Wenn `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`werden Bilder mit Ihrer Chat-Bereitstellung verarbeitet. Bei einem anderen Textmodell werden Bilder standardmäßig an die Bereitstellung mit dem Namen `gpt-6.1-terra` auf derselben Azure-Ressource gesendet. Legen Sie `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` fest, um einen der beiden Namen zu überschreiben. Verwenden Sie für nummerierte Anmeldedatensätze das passende Suffix, zum Beispiel `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`. Diese Einstellung ändert niemals die Textübersetzung. Co-op Translator stellt keine Bereitstellungen bereit und wechselt nicht automatisch zwischen Anbietern.

Verwenden Sie eine Bereitstellung, die Bildeingaben, JSON-Objektantworten und einen geringen Reasoning-Aufwand am Azure OpenAI v1 Chat Completions-Endpunkt unterstützt. Das folgende Beispiel verwendet GPT-6.1 Terra. Ersetzen Sie den Bereitstellungsnamen durch den Namen, den Sie in Foundry ausgewählt haben.

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Führen Sie `translate -l ko -img --root-dir ./sample-images --concurrency 1` mit einem kleinen Ordner mit frischen Bildern aus. Vorhandene Übersetzungen werden anhand der Quelle zwischengespeichert. Ein bloßer Anbieterwechsel aktualisiert sie daher nicht.

- Dieser Modus sendet das vollständige erste Bild an Ihre konfigurierte Azure OpenAI-Bereitstellung. Sie können die separate OCR-Einrichtung überspringen und `AZURE_AI_SERVICE_*`weglassen. Behalten Sie die API-Version für die standardmäßige Azure OpenAI-Konfiguration und die Zustandsprüfung bei.
- Nach den Startprüfungen, einschließlich einer kleinen Bildprüfung, liefert eine Anfrage pro Bild und Zielsprache den Quelltext, die Übersetzung und die Rechtecke zurück. Ein Fallback auf einen nummerierten Anmeldedatensatz kann zusätzliche Anfragen verursachen. Jede Bereitstellung muss dieselben Funktionen unterstützen.
- Der Renderer lässt unveränderten Text an seiner Stelle. Fehlende, ungültige oder zusammengefallene Rechtecke sowie unvollständige Antworten führen dazu, dass das Bild vor dem Speichern fehlschlägt. Eine explizit leere Liste behält das Original bei.
- Prüfen Sie die Ergebnisse vor der Veröffentlichung. Kleine Beschriftungen, gedrehter Text, umgebrochene Sätze und nahegelegene Symbole können falsch platziert sein, auch wenn die Wörter stimmen.

## Separate Bild-OCR konfigurieren

Bei der Bildübersetzung werden Text und Pixelpolygone extrahiert, der Text übersetzt und anschließend die übersetzten Zeilen wieder in das Quellbild eingefügt. Das gesamte Bild wird nicht neu generiert.

Für eine optionale separate OCR verwenden Sie **Document Intelligence Read** mit der API-Version `2024-11-30`. Verwenden Sie eine Document Intelligence-Ressource oder eine Foundry-/Azure AI Services-Ressource, die diese API unterstützt. Wählen Sie sie mit `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`aus. Für OCR-Anmeldedaten werden dieselben `AZURE_AI_SERVICE_*` Variablen wie unten verwendet, einschließlich nummerierter Fallback-Sätze.

PNG-, JPEG- und WebP-Quellbilder werden für die OCR in PNG normalisiert, ohne das Pixelraster des Renderers zu verändern. Wie beim vorhandenen Renderer wird bei animierten Bildern nur das erste Bild übersetzt.

Bei der Auswahl von Document Intelligence wird die Verbindung zu Read direkt geprüft.

Suchen Sie in Ihrem Azure AI-Projekt nach dem Azure AI Services-Schlüssel und -Endpunkt.

![Azure AI Service-Informationen finden](../../../docs/assets/find-azure-ai-info.png)

Notieren Sie sich:

- Azure AI Service-Endpunkt
- Azure AI Service-API-Schlüssel

## Umgebungsvariablen

Fügen Sie die Anmeldedaten zu Ihrer `.env` Datei oder zu den CI-Secrets hinzu.

```bash
# Separate OCR with Document Intelligence Read
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"

# Example text provider for translating extracted lines
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Das Textmodell bleibt konfigurierbar: Terra ist ein Beispiel und keine fest codierte Vorgabe. Um Luna zu verwenden, setzen Sie die Modell- und Bereitstellungsvariablen auf Ihre verfügbare Luna-Bereitstellung. Die ausgewählte Bereitstellung muss strukturierte Übersetzungsausgaben unterstützen und eine Ausgabe pro OCR-Zeile beibehalten.

Sie können auch `azure_openai` ausgewählt lassen und dieselben `AZURE_AI_SERVICE_*` Anmeldedaten als Fallback konfigurieren. Wenn Azure OpenAI eine ungültige oder abgeschnittene Bildantwort zurückgibt, versucht Co-op Translator es nur für dieses Bild und diese Sprache erneut mit Document Intelligence Read und übersetzt die extrahierten Zeilen in kleinen Stapeln. Ohne OCR-Anmeldedaten wird der ursprüngliche Antwortfehler gemeldet.

Führen Sie zuerst eine kleine Übersetzung nur mit Bildern aus:

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

Fehlgeschlagene Bilder werden als Fehler mit einem Exit-Code ungleich null für teilweise fehlgeschlagene Vorgänge gemeldet. Sie werden nicht durch scheinbar erfolgreiche Kopien des Originals ersetzt und beim nächsten Lauf erneut verarbeitet. Erfolgreiche Bilder, bei denen kein Text erkannt wurde, können weiterhin das Original beibehalten. Bildmetadaten, die vor der Erfassung eines expliziten Erfolgsstatus erstellt wurden, werden einmal erneut verarbeitet, da ältere Metadaten möglicherweise einen fehlgeschlagenen Fallback auf das Originalbild beschreiben.

Co-op Translator unterstützt außerdem optionale Fallback-Anmeldedatensätze. Duplizieren Sie einen vollständigen Anbietersatz mit Suffixen wie `_1` oder `_2`; alle Variablen in einem Fallback-Satz müssen dasselbe Suffix haben.

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## Nächste Schritte

- Kehren Sie zu [Konfiguration](configuration.md) zurück, um lokale Umgebungsvariablen oder CI-Umgebungsvariablen einzurichten.
- Verwenden Sie die [CLI-Referenz](cli.md) für Übersetzungsbefehle.
- Verwenden Sie [GitHub Actions](github-actions.md) zum Automatisieren von Übersetzungs-Pull-Requests.
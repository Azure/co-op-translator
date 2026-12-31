# Konfiguration

Co-op Translator benötigt einen Sprachmodellanbieter. Für die Bildübersetzung ist außerdem ein [Bildanbieter](#azure-ai-vision).

Die Konfiguration wird aus Umgebungsvariablen gelesen. Für lokale Projekte legen Sie sie in einer `.env` Datei im Projektstammverzeichnis ab.

Informationen zur Einrichtung von Azure-Ressourcen finden Sie unter [Azure-AI-Einrichtung](azure-ai-setup.md).

## Einrichtung der lokalen Laufzeit

Verwenden Sie eine virtuelle Umgebung, bevor Sie die CLI lokal ausführen. Co-op Translator unterstützt Python 3.11 bis 3.14.

Für die normale CLI-Nutzung installieren Sie das veröffentlichte Paket in einer virtuellen Umgebung:

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install co-op-translator
translate --help
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install co-op-translator
translate --help
```

### Entwicklung des Repositorys

Für die Entwicklung des Repositorys installieren Sie die Abhängigkeiten stattdessen im Projektstammverzeichnis:

```bash
poetry install
poetry run translate --help
```

Sobald die CLI verfügbar ist, konfigurieren Sie einen Sprachmodellanbieter in `.env`.

## Anbieterauswahl

Das Tool erkennt Anbieter automatisch in dieser Reihenfolge:

1. Azure OpenAI
2. OpenAI
3. Anthropic

Für Übersetzungen sind Anmeldeinformationen des Anbieters erforderlich, ausgenommen Vorschauen wie `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`, und `run_review` sind deterministische Wartungsvorgänge und erfordern keine Anmeldeinformationen des Anbieters.

## Modellclient-Backend

Ab Co-op Translator 0.22.0 verwenden Azure OpenAI, OpenAI und Anthropic standardmäßig das Microsoft Agent Framework. Für die normale Verwendung ist keine Backend-Einstellung erforderlich.

Semantic Kernel bleibt vorübergehend aus Kompatibilitätsgründen verfügbar. Um es explizit auszuwählen, setzen Sie:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Anthropic erfordert `agent-framework`; die explizite Auswahl von `semantic-kernel` mit Anthropic führt zu einem Konfigurationsfehler. Ungültige Werte schlagen bei der Initialisierung des anbietergestützten Übersetzers fehl, statt stillschweigend auf einen anderen Wert zurückzufallen. Verfolgen Sie die Einführung und melden Sie Hindernisse in [GitHub-Issue #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

Verwenden Sie Azure OpenAI, wenn Ihr Modell in Azure AI Foundry oder Azure OpenAI Service bereitgestellt wird.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Der Konnektivitätstest verwendet Endpunkt, API-Schlüssel, API-Version und Bereitstellungsnamen, bevor die Übersetzung beginnt.

## OpenAI

Verwenden Sie OpenAI, wenn Sie die OpenAI-API direkt aufrufen.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` ist erforderlich, da der Übersetzer ein explizites Chatmodell für API-Aufrufe benötigt.

Lassen Sie `OPENAI_ORG_ID` und `OPENAI_BASE_URL` für die Standardeinrichtung ungesetzt. Fügen Sie eine Organisations-ID nur hinzu, wenn Ihr Konto eine benötigt, oder eine Basis-URL nur bei Verwendung eines benutzerdefinierten Endpunkts. Übernehmen Sie keine Platzhalterwerte für optionale Einstellungen.

## Anthropic Claude

Verwenden Sie Anthropic, wenn Sie die Claude-API direkt aufrufen. Erstellen Sie einen [Anthropic-API-Schlüssel](https://platform.claude.com/docs/en/get-started) und wählen Sie eine unterstützte [Claude-Modell-ID](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` und `ANTHROPIC_MODEL` sind erforderlich. Sie müssen nicht `CO_OP_TRANSLATOR_MODEL_CLIENT`festlegen; Agent Framework ist das Standard-Backend.

Lassen Sie `ANTHROPIC_BASE_URL` für die Anthropic-API ungesetzt. Legen Sie den Wert nur fest, wenn Sie einen benutzerdefinierten Endpunkt verwenden.

`ANTHROPIC_MAX_TOKENS` ist standardmäßig auf `8192`, wodurch Platz für tokenreiche Skripte wie Meitei Mayek bleibt. Verringern Sie den Wert, wenn Ihr Modell oder ein Anthropic-kompatibler Endpunkt die Ausgabe stärker begrenzt.

## Azure AI Vision

Die Bildübersetzung verwendet standardmäßig [GPT-6.1 Terra auf Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Es verwendet die Terra-Chatbereitstellung oder bei einem anderen Textmodell die Bereitstellung namens `gpt-6.1-terra`Legen Sie `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` für eine benutzerdefinierte Bereitstellung fest. Separate OCR-Schlüssel ändern den Standard nicht.

Für separates OCR konfigurieren Sie Document Intelligence Read zusätzlich zu Ihrem bestehenden Textanbieter (Azure OpenAI, OpenAI oder Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

Der Legacy-Anbieter erfordert `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. Microsoft stellt Image Analysis 4.0 am **25. September 2028**. [Prüfen Sie die Migrationsschritte](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Wenn die Bildübersetzung mit `-img`, `images=True`oder ohne Inhaltsfilter ausgewählt wird, überprüft das Tool die Vision-Konfiguration, bevor die Übersetzung beginnt.

## Mehrere Anmeldeinformationssätze

Die Konfigurationsebene unterstützt mehrere Anmeldeinformationssätze, indem Variablen mit demselben Index versehen werden:

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"

AZURE_OPENAI_API_KEY_2="..."
AZURE_OPENAI_ENDPOINT_2="https://<resource-2>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_2="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_2="<deployment-2>"
AZURE_OPENAI_API_VERSION_2="2024-12-01-preview"
```

Jeder Satz muss vollständig sein. Die Integritätsprüfung wählt einen funktionierenden Satz aus, bevor die Übersetzung fortgesetzt wird.

OpenAI und Anthropic unterstützen dieselbe Suffixkonvention. Belassen Sie alle Variablen eines Anmeldeinformationssatzes beim gleichen Suffix, einschließlich optionaler Werte wie `OPENAI_BASE_URL_1` oder `ANTHROPIC_BASE_URL_1`.

## Anforderungen der Befehle

| Befehl oder API | LLM erforderlich | Vision erforderlich | Hinweise |
| --- | --- | --- | --- |
| `translate -md` | Ja | Nein | Übersetzt nur Markdown. |
| `translate -nb` | Ja | Nein | Übersetzt nur Notebooks. |
| `translate -img` | Ja | Ja | Übersetzt nur Bilder. |
| `translate` ohne Typ-Flags | Ja | Ja | Der Standardmodus umfasst Markdown, Notebooks und Bilder. |
| `evaluate` | Ja | Nein | Verwendet die LLM-Auswertung, sofern nicht `--fast` ausgewählt ist. |
| `migrate-links` | Nein | Nein | Führt eine lokale Linkmigration ohne Anbieteraufrufe durch. |
| `co-op-review` | Nein | Nein | Führt deterministische Prüfungen der Übersetzungsstruktur, Aktualität, Markdown- und Notebook-Dateien sowie lokaler Links aus. |
| `run_translation(markdown=True)` | Ja | Nein | Programmgesteuerte Markdown-Übersetzung. |
| `run_translation(images=True)` | Ja | Ja | Programmgesteuerte Bildübersetzung. |
| `run_review(...)` | Nein | Nein | Programmgesteuerte deterministische Überprüfung. |

## Ausgabeverzeichnisse

Standardausgabe für Textübersetzungen:

```text
translations/<language-code>/<source-relative-path>
```

Standardausgabe für übersetzte Bilder:

```text
translated_images/<language-code>/<source-relative-path>
```

Die Python-API kann diese Verzeichnisse mit `translations_dir` und überschreiben. `image_dir`.
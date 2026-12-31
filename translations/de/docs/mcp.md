# MCP-Server

Co-op Translator umfasst einen Model Context Protocol-Server für Agents, Editoren und MCP-kompatible Clients.

Bei der standardmäßigen lokalen Einrichtung lassen Benutzer keinen separaten Server manuell laufen. Sie konfigurieren ihren MCP-Client, und der Client startet `co-op-translator-mcp` automatisch über `stdio` , wenn er Co-op Translator-Tools benötigt.

Wenn Sie zwischen CLI, Python API und MCP wählen, beginnen Sie mit [Workflow auswählen](workflows.md).

Verwenden Sie MCP, wenn ein Agent oder Editor Co-op Translator direkt aufrufen soll:

| Benutzerziel | MCP-Tools |
| --- | --- |
| Ein Markdown-Dokument, Notebook oder Bild übersetzen | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| Markdown- oder Notebook-Inhalte mit dem Host-Agent-Modell übersetzen | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Links im übersetzten Markdown oder Notebook nach Auswahl des Ausgabepfads umschreiben | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Ein gesamtes Repository wie mit der CLI übersetzen | `run_translation`, `translate_project` |
| Übersetzte Ausgabe ohne LLM-Anmeldedaten überprüfen | `run_review` |
| Funktionen und Umgebungsstatus untersuchen | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

Der MCP-Server kapselt dieselbe öffentliche Python API, die in [Python API](api.md)dokumentiert ist. Anbieterbasierte Tools verwenden dieselben konfigurierten Anbieter wie CLI und Python API. Agent-gestützte Tools bereiten Chunks vor, die der MCP-Host-Agent übersetzt, und verwenden anschließend Co-op Translator, um das endgültige Markdown oder Notebook zu rekonstruieren.

## Schritt 1: Co-op Translator installieren und konfigurieren

Installieren Sie Co-op Translator in der Python-Umgebung, die Ihr MCP-Client verwenden wird:

```bash
pip install co-op-translator
```

Für die lokale Entwicklung aus diesem Repository installieren Sie das Paket im bearbeitbaren Modus:

```bash
pip install -e .
```

Wählen Sie den Übersetzungsmodus, den Ihr MCP-Client verwenden soll:

| Modus | Verwendungszweck | Anmeldedaten |
| --- | --- | --- |
| Anbieterbasiert | Aufrufe durch Co-op Translator `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`oder `run_translation`. | Für die Übersetzung sind Azure OpenAI, OpenAI oder Anthropic erforderlich. Die Bildübersetzung erfordert außerdem einen Bildanbieter. |
| Agent-gestützt | Der MCP-Host-Agent übersetzt Chunks, die von `start_markdown_agent_translation` oder `start_notebook_agent_translation`. | Für Markdown- oder Notebook-Chunks sind keine LLM-Anbieter-Anmeldedaten von Co-op Translator erforderlich. Die Bildübersetzung wird vom agent-gestützten Modus noch nicht unterstützt. |

Wenn Sie mit der Markdown- oder Notebook-Übersetzung in einem Agent wie Codex oder Claude Code beginnen, starten Sie mit dem agent-gestützten Modus. Verwenden Sie den anbietergestützten Modus, wenn Co-op Translator selbst Ihre konfigurierten Anbieter aufrufen soll, wenn Sie Bilder übersetzen oder wenn Sie eine Übersetzung auf Repository-Ebene wie mit der CLI ausführen.

Konfigurieren Sie einen Anbieter für anbietergestützte Workflows:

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

Für Bilder ist standardmäßig [GPT-6.1 Terra auf Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai)eingestellt. Wenn Sie stattdessen eine separate OCR verwenden möchten, konfigurieren Sie Document Intelligence Read wie folgt.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! Hinweis
    Der agent-gestützte Modus unterstützt derzeit Markdown und Markdown-Zellen in Notebooks. Für die Bildübersetzung wird weiterhin die anbieterbasierte Bildpipeline mit dem ausgewählten Bildanbieter verwendet.

## Schritt 2: MCP-Client konfigurieren

Fügen Sie für die normale lokale `stdio` Einrichtung Co-op Translator zur MCP-Clientkonfiguration hinzu. Der Client startet und beendet den Prozess automatisch.

Konfiguration des installierten Pakets:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "co-op-translator-mcp",
      "args": []
    }
  }
}
```

Konfiguration eines Source-Checkouts unter Windows:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "C:\\Users\\you\\dev\\co-op-translator\\.venv\\Scripts\\python.exe",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "C:\\Users\\you\\dev\\co-op-translator"
    }
  }
}
```

Konfiguration eines Source-Checkouts unter macOS oder Linux:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "/Users/you/dev/co-op-translator/.venv/bin/python",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "/Users/you/dev/co-op-translator"
    }
  }
}
```

Starten Sie nach dem Ändern der MCP-Clientkonfiguration den Client neu oder laden Sie ihn erneut, damit er den neuen Server erkennen kann.

## Schritt 3: Server im Client überprüfen

Bitten Sie den MCP-Client, verfügbare Tools aufzulisten, oder rufen Sie zunächst eine der schreibgeschützten Hilfsfunktionen auf:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

Nützliche erste Prüfungen:

| Tool | Was geprüft wird |
| --- | --- |
| `get_api_overview` | Bestätigt, dass der Server erreichbar ist, und zeigt verfügbare Workflows an. |
| `list_supported_languages` | Bestätigt, dass Sprachdaten des Pakets geladen werden können. |
| `get_configuration_status` | Bestätigt die Verfügbarkeit von LLM- und Vision-Anbietern, ohne geheime Werte offenzulegen. |

## Schritt 4: Workflow auswählen

### Einzelne Dateien oder Dokumente übersetzen

Verwenden Sie anbietergestützte Inhaltstools, wenn der MCP-Client bereits den Dokumentinhalt oder einen Bildpfad hat und Co-op Translator die konfigurierten Übersetzungsanbieter aufrufen soll.

Für Markdown:

1. Rufen Sie `translate_markdown_content` mit `document`, `language_code`und optional `source_path`.
2. auf. Wenn das übersetzte Ergebnis in ein Co-op Translator-Ausgabelayout geschrieben wird, rufen Sie `rewrite_markdown_paths`.
3. auf. Lassen Sie den Client das endgültige `content`.

Für Notebooks:

1. Rufen Sie `translate_notebook_content` mit Notebook-JSON und `language_code`.
2. auf. Rufen Sie `rewrite_notebook_paths` auf, wenn übersetzte Notebook-Links an einen Zielpfad angepasst werden müssen.
3. Schreiben Sie das endgültige Notebook-JSON oder geben Sie es zurück.

Für Bilder:

1. Rufen Sie `translate_image_content` mit `image_path`, `language_code`und optional `root_dir` oder `fast_mode`.
2. auf. Lesen Sie das zurückgegebene `data_base64` und `mime_type`.
3. Wenn `output_path` angegeben ist, wird das übersetzte Bild ebenfalls unter diesem Pfad gespeichert.

Die Inhaltstools führen keine Projekterkennung, Metadatenaktualisierungen, Haftungsausschlüsse oder automatische Pfadumschreibungen durch. Wenn der Host-Agent Markdown- oder Notebook-Chunks ohne LLM-Anbieter-Anmeldedaten von Co-op Translator übersetzen soll, verwenden Sie den unten beschriebenen agent-gestützten Workflow.

### Mit dem Host-Agent-Modell übersetzen

Verwenden Sie agent-gestützte Tools, wenn der MCP-Host-Agent, etwa ein Programmierassistent, den übersetzten Text erstellen soll, anstatt einen LLM-Anbieter für Co-op Translator zu konfigurieren.

In einem chatbasierten MCP-Client müssen Sie Tool-JSON normalerweise nicht selbst schreiben. Bitten Sie den Agenten, den agent-gestützten Workflow zu verwenden:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

Für Notebooks verwenden Sie dasselbe Muster:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

Wenn Ihr MCP-Client Server-Prompts unterstützt, verwenden Sie `agent_assisted_markdown_translation_prompt` damit der Client dieselben Workflow-Anweisungen lädt.

Für Markdown:

1. Rufen Sie `start_markdown_agent_translation` mit `document`, `language_code`und optional `source_path`.
2. auf. Übersetzen Sie jeden zurückgegebenen Chunk im Host-Agenten gemäß den Chunk-Anweisungen. `prompt`.
3. Rufen Sie `finish_markdown_agent_translation` mit dem ursprünglichen `job` und den übersetzten Chunks mithilfe von `chunk_id` und `translated_text`.
4. auf. Wenn der Inhalt in einen übersetzten Zielpfad geschrieben wird, rufen Sie `rewrite_markdown_paths`.

Für Notebooks:

1. Rufen Sie `start_notebook_agent_translation` mit Notebook-JSON und `language_code`.
2. auf. Übersetzen Sie jeden zurückgegebenen Chunk im Host-Agenten.
3. Rufen Sie `finish_notebook_agent_translation` mit dem ursprünglichen `job` und den übersetzten Chunks auf.
4. Rufen Sie `rewrite_notebook_paths` auf, wenn übersetzte Notebook-Links an den Zielpfad angepasst werden müssen.

Agent-gestützte Tools rufen den konfigurierten LLM-Anbieter nicht über Co-op Translator auf. Der Host-Agent ist für die Übersetzung der zurückgegebenen Chunks verantwortlich. Co-op Translator übernimmt die Markdown-Aufteilung in Chunks, die Beibehaltung von Platzhaltern, die Rekonstruktion des Frontmatters, den Austausch von Notebook-Zellen und die Normalisierung nach der Übersetzung.

### Ein gesamtes Repository übersetzen

Verwenden Sie `run_translation` wenn Co-op Translator sich wie die `translate` CLI verhalten soll.

Die Repository-Übersetzung verwendet standardmäßig `dry_run=true` damit ein Agent den Umfang vor Dateiänderungen prüfen kann:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

Das `run_translation` Ergebnis enthält ein `events` Array mit versionierten
`co-op.translation.event.v1` Fortschrittsereignissen. MCP-Clients sollten Felder wie
und `type`, `stage_key`, `completed`, `total`sowie `current_path` verwenden, statt
erfassten Konsolentext zu analysieren. Übergeben Sie `json_events_path` um diese Ereignisse auch
in eine NDJSON-Datei zu schreiben.

Um Schreibvorgänge zuzulassen, muss der Aufrufer sowohl `dry_run=false` als auch `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` festlegen. Dies wird als Kompatibilitätsalias für `run_translation`.

### Übersetzte Ausgabe überprüfen

Verwenden Sie `run_review` für deterministische Prüfungen, die keine LLM- oder Vision-Anmeldedaten benötigen:

!!! Hinweis „Beta“
    MCP stellt die Beta- `run_review` API bereit. Sie eignet sich für schreibgeschützte Überprüfungs-Workflows, aber Prüfungen und Issueschemas können sich ändern.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

Das Ergebnis enthält erfasste Textausgaben und, sofern verfügbar, eine strukturierte Prüfungszusammenfassung.

## Manuelle Serverstarts

Manuelle Starts dienen hauptsächlich dem Debugging oder Transporten, die sich wie dauerhaft laufende Server verhalten.

Den standardmäßigen stdio-Server debuggen:

```bash
co-op-translator-mcp
```

Aus einem Source-Checkout ausführen:

```bash
python -m co_op_translator.mcp.server
```

Einen dauerhaft laufenden HTTP- oder SSE-Server ausführen:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

Für lokale Editor- und Agent-Integrationen wird die vom Client verwaltete `stdio` Konfiguration aus Schritt 2 empfohlen.

## Tools

| Tool | Zweck | Schreibt Dateien |
| --- | --- | --- |
| `translate_markdown_content` | Eine Markdown-Zeichenfolge übersetzen. | Nein |
| `translate_notebook_content` | Markdown-Zellen in Notebook-JSON übersetzen. | Nein |
| `translate_image_content` | Text in einem Bild übersetzen und Bilddaten in Base64 zurückgeben. | Optional, nur wenn `output_path` angegeben ist |
| `start_markdown_agent_translation` | Markdown-Chunks vorbereiten, die der Host-Agent ohne LLM-Anmeldedaten von Co-op Translator übersetzt. | Nein |
| `finish_markdown_agent_translation` | Markdown aus vom Host-Agenten übersetzten Chunks rekonstruieren. | Nein |
| `start_notebook_agent_translation` | Markdown-Zellen-Chunks für Notebooks vorbereiten, die der Host-Agent übersetzt. | Nein |
| `finish_notebook_agent_translation` | Notebook-JSON aus vom Host-Agenten übersetzten Chunks rekonstruieren. | Nein |
| `rewrite_markdown_paths` | Markdown-Textkörper und Frontmatter-Pfade für einen übersetzten Zielpfad umschreiben. | Nein |
| `rewrite_notebook_paths` | Pfade in Markdown-Zellen von Notebooks umschreiben. | Nein |
| `run_translation` | Eine Übersetzung auf Projektebene wie mit der CLI ausführen. | Ja, wenn `dry_run=false` und `confirm_write=true` |
| `translate_project` | Kompatibilitätsalias für `run_translation`. | Ja, wenn `dry_run=false` und `confirm_write=true` |
| `run_review` | Deterministische Prüfungen durchführen. | Nein |
| `get_configuration_status` | Konfigurierte LLM- und Vision-Anbieter melden, ohne Geheimnisse offenzulegen. | Nein |
| `list_supported_languages` | Unterstützte Zielsprachcodes auflisten. | Nein |
| `get_api_overview` | Verfügbare MCP-Workflows und -Tools beschreiben. | Nein |

## Ressourcen

| Ressourcen-URI | Zweck |
| --- | --- |
| `co-op://api` | JSON-Übersicht über Workflows und Tools. |
| `co-op://supported-languages` | JSON-Liste unterstützter Sprachcodes. |
| `co-op://configuration` | JSON-Zusammenfassung der Verfügbarkeit von Anbietern ohne Geheimnisse. |

## Prompts

| Prompt | Zweck |
| --- | --- |
| `translate_markdown_document_prompt` | Einen MCP-Client durch die Inhaltsübersetzung und optionales Umschreiben von Pfaden führen. |
| `agent_assisted_markdown_translation_prompt` | Einen MCP-Client durch die Markdown-Übersetzung durch einen Host-Agenten ohne LLM-Anbieter-Anmeldedaten von Co-op Translator führen. |
| `translate_repository_prompt` | Einen MCP-Client durch eine Repository-Übersetzung mit Probelauf zuerst führen. |

## Beispiele zum Kopieren und Einfügen

Markdown-Inhalt übersetzen:

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Hello\n\nWelcome to the course.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

Übersetzte Markdown-Links umschreiben:

```json
{
  "tool": "rewrite_markdown_paths",
  "arguments": {
    "content": "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
    "source_path": "docs/guide.md",
    "target_path": "translations/ko/docs/guide.md",
    "policy": {
      "language_code": "ko",
      "root_dir": ".",
      "translations_dir": "translations",
      "translated_images_dir": "translated_images",
      "translation_types": ["markdown", "images"]
    }
  }
}
```

Markdown mit dem Host-Agent-Modell übersetzen:

```json
{
  "tool": "start_markdown_agent_translation",
  "arguments": {
    "document": "# Hello\n\nUse `pip install` to get started.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

Nachdem der Host-Agent jeden zurückgegebenen Chunk übersetzt hat, schließen Sie den Vorgang mit dem vollständigen `job` Objekt ab, das von `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

zurückgegeben wird:

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": "ko",
    "root_dir": ".",
    "markdown": true,
    "dry_run": true
  }
}
```

## Fehlerbehebung

| Problem | Was Sie versuchen sollten |
| --- | --- |
| Der MCP-Client kann `co-op-translator-mcp`. | nicht finden. Verwenden Sie den absoluten Pfad zur Python-Ausführungsdatei und die `["-m", "co_op_translator.mcp.server"]` Konfiguration des Source-Checkouts. |
| Der Server wird aufgelistet, aber die Übersetzung schlägt fehl. | Rufen Sie `get_configuration_status` auf und bestätigen Sie, dass ein LLM-Anbieter verfügbar ist. |
| Sie möchten Markdown- oder Notebook-Übersetzungen ohne Anbieter-Anmeldedaten. | Verwenden Sie `start_markdown_agent_translation` / `finish_markdown_agent_translation` oder die entsprechenden Notebook-Tools, damit der Host-Agent die Chunks übersetzt. |
| Die Bildübersetzung schlägt fehl. | Prüfen Sie die Anmeldedaten des ausgewählten Bildanbieters und rufen Sie `get_configuration_status`. |
| auf. Die Repository-Übersetzung schreibt keine Dateien. | Setzen Sie `dry_run=false` und `confirm_write=true` erst nach ausdrücklicher Zustimmung des Benutzers. |
| Änderungen an der Clientkonfiguration werden nicht angezeigt. | Starten Sie den MCP-Client neu oder laden Sie ihn erneut. |

## Sicherheitshinweise

- MCP-Tool-Aufrufe werden von der Host-Anwendung modellgesteuert, daher ist die Repository-Übersetzung standardmäßig ein Probelauf.
- Eine vollständige Übersetzung des Repositorys kann viele Dateien erstellen, aktualisieren oder entfernen. Fordere ausdrücklich die Zustimmung des Benutzers zum Festlegen von `confirm_write=true`.
- Das Tool für den Konfigurationsstatus gibt niemals API-Schlüssel, Endpunkte oder andere Geheimnisse zurück.
- Die Bildübersetzung gibt Bilddaten im Base64-Format zurück. Große Bilder können umfangreiche Tool-Antworten erzeugen.
- Agentengestützte Tools senden Quelltextabschnitte und Prompts an den MCP-Host. Verwende sie nur mit Inhalten, die der Benutzer bedenkenlos an das Agentenmodell dieses Hosts übermitteln kann.
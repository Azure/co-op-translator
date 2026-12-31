# Wählen Sie Ihren Workflow

Co-op Translator kann auf drei Arten verwendet werden: über die CLI, die Python-API und den MCP-Server. Sie bieten dieselben Übersetzungsfunktionen, eignen sich aber jeweils für unterschiedliche Workflows.

Nutzen Sie diese Seite, wenn Sie entscheiden möchten, wo Sie anfangen.

**Wenn Sie Übersetzungen manuell bearbeiten:** übersetzen die standardmäßigen CLI- und Actions-Workflows geänderte Quelldateien vollständig neu, sodass Ihre Formulierungen in diesen Dateien überschrieben werden können. Prüfen Sie die Unterschiede, bevor Sie eine Aktualisierung übernehmen. Für die blockweise Erhaltung übernommener Änderungen in Markdown verwenden Sie den optionalen [Python-API-Anbieter für den Übersetzungsstatus](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Schnelle Entscheidungshilfe

| Wenn Sie Folgendes möchten … | Verwenden Sie | Hier beginnen |
| --- | --- | --- |
| Ein Repository über ein Terminal übersetzen oder überprüfen | CLI | [CLI-Referenz](cli.md) |
| Übersetzungen in ein Python-Skript, einen Dienst, ein Notebook oder einen CI-Job integrieren | Python-API | [Python-API](api.md) |
| Einen KI-Agenten Dokumentation in einem Repository übersetzen oder synchronisieren lassen | Agent-Skill | [Workflow für KI-Agenten](agents.md) |
| Einem Editor oder einem MCP-kompatiblen Client den Aufruf von Übersetzungswerkzeugen ermöglichen | MCP-Server | [MCP-Server](mcp.md) |
| Ein einzelnes Markdown-Dokument, Notebook oder Bild übersetzen, das Ihre App bereits geladen hat | Python-API oder MCP-Server | [Python-API](api.md) oder [MCP-Server](mcp.md) |
| Ein ganzes Repository mit standardmäßigen Ausgabeordnern und Metadaten übersetzen | CLI oder `run_translation` | [CLI-Referenz](cli.md) oder [Python-API](api.md) |

## Verwenden Sie die CLI, wenn

Wählen Sie die CLI, wenn eine Person oder ein CI-Job die Übersetzung des Repositorys über eine Shell steuert.

Die CLI ist der direkteste Weg, wenn Co-op Translator Projektdateien erkennen, übersetzte Ausgaben erstellen, die Projektstruktur beibehalten, Metadaten aktualisieren und Überprüfungsbefehle ausführen soll.

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

Dieses Beispiel übersetzt Markdown-Dateien und Notebooks. Fügen Sie `-img` nur hinzu, nachdem Sie [einen Bildanbieter](configuration.md#azure-ai-vision)konfiguriert haben. Folgen Sie für einen ersten Durchlauf nur mit Markdown den Anweisungen unter [Ihre erste Übersetzung](first-translation.md).

Geeignet, wenn:

- Sie ein Repository über Ihr Terminal übersetzen.
- Sie einen wiederholbaren Befehl für CI- oder Release-Workflows möchten.
- Sie integrierte Projekterkennung, Ausgabepfade, Metadaten, Bereinigung und Überprüfung möchten.
- Sie eine Befehlszeilenschnittstelle dem Schreiben von Python-Code vorziehen.

## Verwenden Sie die Python-API, wenn

Wählen Sie die Python-API, wenn Ihr eigener Code den Workflow steuern soll.

Die API eignet sich für Anwendungen, Automatisierungsskripte, Notebooks, Dienste und benutzerdefinierte Pipelines. Damit können Sie Übersetzungs-APIs für einzelne Dateien direkt aufrufen oder dieselbe Orchestrierung auf Repository-Ebene ausführen, die auch von der CLI verwendet wird.

Ein einzelnes Markdown-Dokument übersetzen und selbst festlegen, wo es gespeichert wird:

```python
import asyncio
from pathlib import Path

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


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
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

Eine Übersetzung eines Repositorys mit Python ausführen:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    notebook=True,
    images=False,
    dry_run=True,
)
```

Geeignet, wenn:

- Ihre Anwendung bereits Dateien, Puffer, Notebooks oder Bilddaten einliest.
- Sie benutzerdefinierte Validierung, Speicherung, Protokollierung, Wiederholungsversuche oder Genehmigungsabläufe benötigen.
- Sie ein einzelnes Dokument, Notebook oder Bild übersetzen möchten, ohne ein ganzes Repository zu verarbeiten.
- Sie ein Repository übersetzen möchten, aber mit Python-Automatisierung statt einem Shell-Befehl.

## Verwenden Sie den MCP-Server, wenn

Wählen Sie den MCP-Server, wenn ein Agent, ein Editor oder ein MCP-kompatibler Client die Werkzeuge von Co-op Translator aufrufen soll.

Bei der üblichen lokalen Einrichtung muss der Benutzer nicht manuell dafür sorgen, dass ein Server läuft. Der MCP-Client startet `co-op-translator-mcp` über `stdio` bei Bedarf, wenn er die Werkzeuge benötigt.

Beispiele für Benutzeranfragen, die ein Agent bearbeiten könnte:

- „Übersetze diese Markdown-Datei ins Koreanische und behalte die Links bei.“
- „Übersetze diese Markdown-Datei mit dem agentengestützten MCP-Workflow ins Koreanische und verwende für die übersetzten Abschnitte dein eigenes Modell.“
- „Übersetze dieses Notebook ins Koreanische, bewahre die Codezellen und verwende Co-op Translator MCP, um das Notebook wieder zusammenzusetzen.“
- „Übersetze den Text in diesem Bild ins Japanische und speichere das Ergebnis.“
- „Führe einen Probelauf für die Übersetzung eines Repositorys ins Spanische durch und teile mir mit, was sich ändern würde.“
- „Prüfe, ob die koreanische Übersetzung aktuell ist.“

Für Markdown-Dateien und Notebooks kann MCP in zwei Modi arbeiten:

| Modus | Verwenden, wenn | Wichtige Werkzeuge |
| --- | --- | --- |
| Agentengestützt | Der MCP-Host-Agent soll Abschnitte mit seinem eigenen Modell übersetzen, ohne Zugangsdaten für einen LLM-Anbieter von Co-op Translator. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Mit Anbieter | Co-op Translator soll Azure OpenAI, OpenAI oder Anthropic direkt aufrufen. | `translate_markdown_content`, `translate_notebook_content` |

Aufbau eines MCP-Aufrufs für ein anbieterbasiertes Markdown-Werkzeug:

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Setup\n\nInstall Co-op Translator first.",
    "language_code": "ko",
    "options": {
      "source_path": "docs/setup.md"
    }
  }
}
```

Aufbau eines MCP-Aufrufs für ein Bildwerkzeug:

```json
{
  "tool": "translate_image_content",
  "arguments": {
    "image_path": "assets/architecture.png",
    "language_code": "ko",
    "output_path": "translated_images/ko/assets/architecture.png"
  }
}
```

Übersetzungen von Repositorys werden über MCP standardmäßig als Probelauf ausgeführt:

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": ["ko"],
    "translate_markdown": true,
    "translate_notebooks": true,
    "translate_images": false,
    "dry_run": true
  }
}
```

Geeignet, wenn:

- Sie natürlichsprachige Übersetzungs-Workflows in einem Agenten oder Editor verwenden möchten.
- Sie Markdown- oder Notebook-Übersetzungen möchten, bei denen das Modell des Host-Agenten vorbereitete Abschnitte übersetzt.
- Sie möchten, dass der Agent ausgewählte Inhalte statt eines ganzen Repositorys übersetzt.
- Sie vor Schreibvorgängen am gesamten Repository einen Genehmigungsschritt möchten.
- Sie eine einzige Schnittstelle wünschen, die Werkzeuge für Markdown, Notebooks, Bilder, Überprüfung und Pfadumschreibungen bereitstellt.

## Wie sie zusammenpassen

Die CLI ist die beste Standardwahl für Menschen, die Repositorys übersetzen. Die Python-API eignet sich am besten, wenn Ihr Code den Workflow steuert. Der MCP-Server ist am besten geeignet, wenn ein Agent oder Editor den Workflow steuert.

Alle drei Wege verwenden dieselbe öffentliche Co-op-Translator-API. Sie können also mit der CLI beginnen, später mit Python automatisieren und bei Bedarf dieselben Funktionen MCP-Clients für agentengesteuerte Workflows bereitstellen.
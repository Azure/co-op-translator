# Zu Co-op Translator beitragen

## Dein erster Beitrag: keine Programmierung erforderlich

Du kennst eine Sprache und hast ein Übersetzungsproblem entdeckt? Du kannst helfen, ohne Python zu installieren, eine API zu konfigurieren oder einen Prompt zu schreiben.

Öffne einen [Bericht zum Übersetzungsfeedback](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml) und teile Folgendes mit:

1. Welche Sprache überprüfst du?
2. Wo hast du das Problem gefunden? Füge einen Dokumentlink und den Abschnitt hinzu.
3. Was steht im Originaltext und in der aktuellen Übersetzung?
4. Was würdest du ändern und warum? Wenn du dir nicht sicher bist, beschreibe stattdessen, was unklar ist.

Du kannst auch den Vorschlag einer anderen Person überprüfen: Erkläre, ob er die Bedeutung bewahrt, liefere Kontext und weise auf regionale Unterschiede oder Unterschiede in der Terminologie hin. Ein kleines Beispiel reicht für den Anfang. Verwende öffentlich zugängliche Auszüge und füge keine Zugangsdaten oder privaten Dokumente bei.

Für eine Formulierungskorrektur, die sich auf einen bestimmten Kurs bezieht, verwende den Beitragsprozess dieses Kurses. Melde wiederkehrendes Übersetzungsverhalten, fehlerhafte Strukturen oder wiederverwendbare Sprachregeln hier und verlinke alle zugehörigen Kursprobleme, anstatt die gesamte Diskussion zu kopieren. Wenn du dir nicht sicher bist, sag es einfach; die Maintainer können dabei helfen, den Umfang festzulegen.

Siehe [Sprachliche Verbesserungen beitragen](docs/language-contributions.md) für einen Bericht der japanischen Community und ein Beispiel für eine bestehende Sprachregel. Beispiele zu melden und zu überprüfen sind wertvolle Beiträge, auch wenn du keine Codeänderung einreichst. Maintainer sollten beim Beschreiben der daraus resultierenden Korrekturen den Meldenden und Prüfenden danken.

## Vereinbarung für Pull Requests

Dieses Projekt freut sich über Beiträge und Vorschläge. Für die meisten Beiträge musst du einer
Contributor License Agreement (CLA) zustimmen, in der du erklärst, dass du berechtigt bist, uns die Rechte zur Nutzung deines Beitrags einzuräumen, und dies tatsächlich tust. Weitere Informationen findest du unter
den Rechten zur Nutzung deines Beitrags. Weitere Informationen findest du unter https://cla.opensource.microsoft.com.

Wenn du einen Pull Request einreichst, stellt ein CLA-Bot automatisch fest, ob du eine
CLA einreichen musst, und kennzeichnet den PR entsprechend (z. B. mit einer Statusprüfung oder einem Kommentar). Folge einfach den Anweisungen
des Bots. Dies musst du nur einmal für alle Repos erledigen, die unsere CLA verwenden.

## Entwicklungsumgebung einrichten

Für die Einrichtung der Entwicklungsumgebung dieses Projekts empfehlen wir Poetry zur Verwaltung der Abhängigkeiten. Wir verwenden `pyproject.toml` zur Verwaltung der Projektabhängigkeiten. Verwende daher Poetry, um die Abhängigkeiten zu installieren.

### Virtuelle Umgebung erstellen

#### Mit pip

```bash
python -m venv .venv
```

#### Mit Poetry

Poetry erstellt und verwaltet die virtuelle Projektumgebung, wenn Abhängigkeiten installiert werden:

```bash
poetry install
```

### Virtuelle Umgebung aktivieren

#### Sowohl für pip als auch für Poetry

- Windows:

    ```bash
    .venv\Scripts\activate.bat
    ```

- Mac/Linux:

    ```bash
    source .venv/bin/activate
    ```

#### Mit Poetry

```bash
poetry shell
```

### Paket und erforderliche Pakete installieren

#### Mit Poetry (aus pyproject.toml)

```bash
poetry install
```

### Manuelle Tests

Vor dem Einreichen eines PRs ist es wichtig, die Übersetzungsfunktion mit echten Dokumentationen zu testen:

1. Erstelle im Stammverzeichnis ein Testverzeichnis:
    ```bash
    mkdir test_docs
    ```

2. Kopiere Markdown-Dokumentationen und Bilder, die du übersetzen möchtest, in das Testverzeichnis. Zum Beispiel:
    ```bash
    cp /path/to/your/docs/*.md test_docs/
    cp /path/to/your/images/*.png test_docs/
    ```

3. Installiere das Paket lokal:
    ```bash
    pip install -e .
    ```

4. Führe Co-op Translator für deine Testdokumente aus:
    ```bash
    python -m co_op_translator --language-codes ko --root-dir test_docs
    ```

5. Überprüfe die übersetzten Dateien in `test_docs/translations` und `test_docs/translated_images` um Folgendes zu überprüfen:
   - Die Übersetzungsqualität
   - Die Metadatenkommentare sind korrekt
   - Die ursprüngliche Markdown-Struktur bleibt erhalten
   - Links und Bilder funktionieren ordnungsgemäß

Durch diese manuellen Tests wird sichergestellt, dass deine Änderungen in realen Szenarien gut funktionieren.

### Umgebungsvariablen

1. Erstelle eine `.env` Datei im Stammverzeichnis, indem du die bereitgestellte `.env.template` Datei kopierst.
1. Fülle die Umgebungsvariablen gemäß den Anweisungen aus.

> [!TIP]
>
> ### Weitere Optionen für die Entwicklungsumgebung
>
> Zusätzlich zur lokalen Ausführung des Projekts kannst du GitHub Codespaces oder VS Code Dev Containers als alternative Entwicklungsumgebung verwenden.
>
> #### GitHub Codespaces
>
> Du kannst diese Beispiele virtuell mit GitHub Codespaces ausführen; zusätzliche Einstellungen oder eine Einrichtung sind nicht erforderlich.
>
> Über die Schaltfläche wird eine webbasierte VS-Code-Instanz in deinem Browser geöffnet:
>
> 1. Öffne die Vorlage (Dies kann mehrere Minuten dauern):
>
>     [![In GitHub Codespaces öffnen](https://github.com/codespaces/badge.svg)](https://codespaces.new/azure/co-op-translator)
>
> #### Lokal mit VS Code Dev Containers ausführen
>
> ⚠️ Diese Option funktioniert nur, wenn Docker Desktop mindestens 16 GB RAM zugewiesen sind. Wenn du weniger als 16 GB RAM hast, kannst du es mit der [Option GitHub Codespaces](#github-codespaces) oder [lokalen Einrichtung](#development-environment-setup).
>
> versuchen. Eine ähnliche Option sind VS Code Dev Containers, mit denen das Projekt in deinem lokalen VS Code geöffnet wird. Dazu wird die [Dev Containers-Erweiterung](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers):
>
> 1. Starte Docker Desktop (installiere es, falls es noch nicht installiert ist)
> 2. Öffne das Projekt:
>
>    [![In Dev Containers öffnen](https://img.shields.io/static/v1?style=for-the-badge&label=Dev%20Containers&message=Open&color=blue&logo=visualstudiocode)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/azure/co-op-translator)


### Code-Stil

Wir verwenden [Black](https://github.com/psf/black) als Python-Codeformatierer, um einen einheitlichen Code-Stil im gesamten Projekt zu gewährleisten. Black ist ein kompromissloser Codeformatierer, der Python-Code automatisch neu formatiert, damit er dem Black-Code-Stil entspricht.

Bei Paketmodulen, die Exporte erneut bereitstellen, wie `__init__.py`, solltest du explizite Importe und eine explizite `__all__` Liste anstelle von Platzhalterimporten verwenden.

#### Konfiguration

Die Black-Konfiguration ist in unserer `pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
```

#### Black installieren

Du kannst Black entweder mit Poetry ((empfohlen)) oder pip installieren:

##### Mit Poetry

Black wird bei der Einrichtung der Entwicklungsumgebung automatisch installiert:
```bash
poetry install
```

##### Mit pip

Wenn du pip verwendest, kannst du Black direkt installieren:
```bash
pip install black
```

#### Black verwenden

##### Mit Poetry

1. Alle Python-Dateien im Projekt formatieren:
    ```bash
    poetry run black .
    ```

2. Eine bestimmte Datei oder ein bestimmtes Verzeichnis formatieren:
    ```bash
    poetry run black path/to/file_or_directory
    ```

##### Mit pip

1. Alle Python-Dateien im Projekt formatieren:
    ```bash
    black .
    ```

2. Eine bestimmte Datei oder ein bestimmtes Verzeichnis formatieren:
    ```bash
    black path/to/file_or_directory
    ```

> [!TIP]
> Wir empfehlen, deinen Editor so einzurichten, dass er Code beim Speichern automatisch mit Black formatiert. Die meisten modernen Editoren unterstützen dies über Erweiterungen oder Plugins.

## Co-op Translator ausführen

Gehe wie folgt vor, um Co-op Translator in deiner Umgebung mit Poetry auszuführen:

1. Wechsle in das Verzeichnis, in dem du Übersetzungstests durchführen möchtest, oder erstelle zu Testzwecken einen temporären Ordner.

2. Führe den folgenden Befehl aus. Ersetze `-l ko` durch den Sprachcode der Zielsprache, in die du übersetzen möchtest. Das Flag `-d` gibt den Debug-Modus an.

    ```bash
    poetry run co-op-translator translate -l ko -d
    ```

> [!NOTE]
> Stelle sicher, dass deine Poetry-Umgebung aktiviert ist (poetry shell) bevor du den Befehl ausführst.

## Eine neue Sprache hinzufügen

Wir freuen uns über Beiträge, die Unterstützung für neue Sprachen hinzufügen. Führe vor dem Öffnen eines PRs die folgenden Schritte aus, damit die Überprüfung reibungslos verläuft.

1. Sprache der Schriftartenzuordnung hinzufügen
   - Bearbeite `src/co_op_translator/fonts/font_language_mappings.yml`
   - Füge einen Eintrag hinzu mit:
     - `code`: ISO-ähnlicher Sprachcode (z. B. `vi`)
     - `name`: Menschenlesbarer Anzeigename
     - `font`: Eine in `src/co_op_translator/fonts/` enthaltene Schriftart, die das Schriftsystem unterstützt
     - `rtl`: `true` bei Schreibrichtung von rechts nach links, andernfalls `false`

2. Erforderliche Schriftartdateien hinzufügen (falls erforderlich)
   - Falls eine neue Schriftart benötigt wird, überprüfe, ob ihre Lizenz mit einer Open-Source-Verbreitung vereinbar ist
   - Füge die Schriftartdatei zu `src/co_op_translator/fonts/`

3. Lokal überprüfen
   - Führe Übersetzungen für ein kleines Beispiel aus (Markdown, Bilder und Notebooks, falls zutreffend)
   - Überprüfe, ob die Ausgabe korrekt dargestellt wird, einschließlich Schriftarten und gegebenenfalls RTL-Layout

4. Dokumentation aktualisieren
   - Stelle sicher, dass die Sprache in `docs/supported-languages.md`
   - Es sind keine Änderungen an `docs/readme-languages-template.md` erforderlich; sie wird aus der Liste der unterstützten Sprachen generiert

5. Einen PR öffnen
   - Beschreibe die hinzugefügte Sprache und etwaige Überlegungen zu Schriftart/und Lizenzierung
   - Füge nach Möglichkeit Screenshots der gerenderten Ausgaben bei

Beispieleintrag im YAML-Format:

```yaml
new_lang(code):
  name: "New Language"
  font: "NotoSans-Medium.ttf"
  rtl: false
```

### Neue Sprache testen

Du kannst die neue Sprache testen, indem du den folgenden Befehl ausführst:

```bash
# Create and activate a virtual environment
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
# Install the development package
pip install -e .
# Run the translation
translate -l "new_lang"
```

## Maintainer

### Commit-Nachricht und Merge-Strategie

Um Einheitlichkeit und Klarheit im Commit-Verlauf unseres Projekts sicherzustellen, verwenden wir ein bestimmtes Format für Commit-Nachrichten **für die abschließende Commit-Nachricht** bei Verwendung der Strategie **Squash and Merge** .

Wenn ein Pull Request (PR) zusammengeführt wird, werden die einzelnen Commits zu einem einzigen Commit zusammengefasst. Die abschließende Commit-Nachricht sollte dem folgenden Format entsprechen, damit der Verlauf übersichtlich und einheitlich bleibt.

#### Format der Commit-Nachricht (für Squash and Merge)

Wir verwenden das folgende Format für Commit-Nachrichten:

```bash
<type>: <description> (#<PR number>)
```

- **Typ**: Gibt die Kategorie des Commits an. Wir verwenden folgende Typen:
  - `Docs`: Für Aktualisierungen der Dokumentation.
  - `Build`: Für Änderungen am Build-System oder an Abhängigkeiten, einschließlich Aktualisierungen von Konfigurationsdateien, CI-Workflows oder der Dockerfile.
  - `Core`: Für Änderungen an den Kernfunktionen oder Features des Projekts, insbesondere an Dateien im `src/co_op_translator/core` Verzeichnis.

- **Beschreibung**: Eine kurze Zusammenfassung der Änderung.
- **PR-Nummer**: Die Nummer des Pull Requests, der mit dem Commit verknüpft ist.

**Beispiele**:

- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

> [!NOTE]
> Derzeit werden die **`Docs`**, **`Core`**, und **`Build`** Präfixe den PR-Titeln automatisch anhand der Labels hinzugefügt, die auf den geänderten Quellcode angewendet wurden. Solange das richtige Label angewendet wird, musst du den PR-Titel normalerweise nicht manuell aktualisieren. Du musst lediglich überprüfen, ob alles stimmt und das Präfix korrekt generiert wurde.

#### Merge-Strategie

Wir verwenden **Squash and Merge** als Standardstrategie für Pull Requests. So wird sichergestellt, dass Commit-Nachrichten unserem Format entsprechen, auch wenn einzelne Commits es nicht tun.

**Gründe**:

- Ein übersichtlicher, linearer Projektverlauf.
- Einheitliche Commit-Nachrichten.
- Weniger Rauschen durch kleinere Commits (z. B. „Tippfehler korrigieren“).

Achte beim Zusammenführen darauf, dass die abschließende Commit-Nachricht dem oben beschriebenen Format entspricht.

**Beispiel für Squash and Merge**
Wenn ein PR die folgenden Commits enthält:

- `fix typo`
- `update README`
- `adjust formatting`

sollten sie zu folgendem Commit zusammengefasst werden:
`Docs: Improve documentation clarity and formatting (#65)`

### Release-Prozess

In diesem Abschnitt wird die einfachste Möglichkeit beschrieben, wie Maintainer eine neue Version von Co-op Translator veröffentlichen können.

#### 1. Version in `pyproject.toml`

1. Nächste Versionsnummer festlegen (Wir verwenden semantische Versionierung: `MAJOR.MINOR.PATCH`).
2. Bearbeite `pyproject.toml` und aktualisiere das Feld `version` unter `[tool.poetry]`.
3. Öffne einen eigenen Pull Request, der ausschließlich die Version ändert (sowie gegebenenfalls automatisch aktualisierte Sperrdatei-/Metadatendateien).
4. Verwende nach der Überprüfung **Squash and Merge** und stelle sicher, dass die abschließende Commit-Nachricht dem oben beschriebenen Format entspricht.

#### 2. Ein GitHub-Release erstellen

Richte vor der ersten vertrauenswürdigen Veröffentlichung aus diesem Repository PyPI Trusted Publishing für das Projekt ein, damit der GitHub-Actions-Workflow die GitHub-OIDC-Identität für einen PyPI-Upload verwenden kann. Dadurch werden repositorybezogene API-Tokens im Veröffentlichungsworkflow ersetzt.

1. Rufe die GitHub-Repository-Seite auf und öffne **Releases** → **Einen neuen Release-Entwurf erstellen**.
2. Ein neues Tag erstellen (zum Beispiel `v0.13.0`) aus dem Branch `main` .
3. Lege für den Release denselben Titel wie für die Version fest (zum Beispiel `v0.13.0`).
4. Klicke auf **Release Notes generieren** um das Änderungsprotokoll automatisch auszufüllen.
5. Bearbeite den Text bei Bedarf (zum Beispiel, um neu unterstützte Sprachen oder wichtige Änderungen hervorzuheben).
6. Veröffentliche den Release.
7. Vergewissere dich, dass der PyPI-Veröffentlichungsworkflow erfolgreich ist und das neue Paket auf der Projektseite erscheint.
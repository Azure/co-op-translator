# GitHub Actions

Verwenden Sie GitHub Actions, wenn ein Repository geänderte Dokumentation automatisch übersetzen und einen Pull Request mit den generierten Ausgaben öffnen soll.

Beginnen Sie mit dem standardmäßigen `GITHUB_TOKEN` Setup, auch für Organisations-Repositorys, sofern die Richtlinien dies erlauben. Siehe [GitHub App Setup](#github-app-setup) wenn Ihre Organisation eine App-Identität erfordert oder Sie automatische nachgelagerte Workflow-Ausführungen benötigen.

**Manuelle Bearbeitungen:** Diese Workflows übersetzen geänderte Quelldateien erneut vollständig und können dabei in den Übersetzungen bearbeitete Formulierungen überschreiben. Prüfen Sie jeden PR vor dem Zusammenführen. Die Erhaltung akzeptierter Änderungen auf Markdown-Blockebene erfordert eine benutzerdefinierte Integration mit dem [Python API translation state provider](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Ihr erster README-Übersetzungs-PR

Beginnen Sie mit einem einzelnen Root- `README.md` und einer Zielsprache. Dieser Workflow übersetzt ausschließlich Markdown, daher ist Azure AI Vision nicht erforderlich.

1. Kopieren Sie [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([die Vorlage auf GitHub anzeigen](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) nach `.github/workflows/translate-readme.yml` in das Repository, das Sie übersetzen möchten, und committen Sie die Datei in den Standardbranch dieses Repositorys. Die Vorlage verwendet die Root-Action in `Azure/co-op-translator@main`, die die CLI aus derselben Quell-Referenz installiert. Fixieren Sie einen geprüften Commit, um reproduzierbare Ausführungen zu gewährleisten.
2. Öffnen Sie **Actions > Translate README > Run workflow**, wählen Sie eine Sprache aus und lassen Sie **Preview only** aktiviert. Prüfen Sie die Token-Schätzung im Vorschauschritt. Die Vorschau ruft keine Modellanbieter auf, schreibt keine Übersetzungen und erstellt keinen PR.
3. Fügen Sie die Secrets für einen [Textanbieter](#prerequisites)hinzu und aktivieren Sie **Allow GitHub Actions to create and approve pull requests** unter **Settings > Actions > General**. Die Vorlage fordert `contents: write` und `pull-requests: write` für ihren Job an; Sie müssen die Standardberechtigungen für nicht ändern. Wenn Organisationsrichtlinien diese Berechtigungen oder diese Einstellung blockieren, fragen Sie einen Administrator nach einer genehmigten [GitHub App](#github-app-setup).
4. Führen Sie den Workflow erneut aus, wobei **Preview only** deaktiviert ist. Der Workflow erstellt eine Vorschau, übersetzt, führt `co-op-review --readme-only`aus und erstellt oder aktualisiert einen Übersetzungs-PR erst, wenn Übersetzung und Prüfung erfolgreich waren. Die Workflow-Zusammenfassung enthält einen Link zum PR.
5. Prüfen Sie die Formulierungen und Dateiänderungen im PR und führen Sie ihn anschließend zusammen, wenn alles bereit ist. Der Workflow führt keine automatische Zusammenführung durch.

Der PR enthält ausschließlich `translations/<language>/README.md` und die zugehörige Sprachmetadatendatei. Das Quell-README bleibt unverändert, und Links zu anderen Dokumenten verweisen weiterhin auf die Quelldokumente. Der PR-Text führt geänderte Dateien und Ergebnisse der Strukturprüfung auf. Wenn die Übersetzung oder Prüfung fehlschlägt, sehen Sie sich die Workflow-Zusammenfassung und die Protokolle der fehlgeschlagenen Schritte an; es wird kein PR erstellt. Wenn keine Änderungen vorliegen, ist kein neuer PR erforderlich.

**Hinweis zu Organisationen und CI:** Eine GitHub App ist optional und keine Voraussetzung für Organisations-Repositorys. Bei `GITHUB_TOKEN`erfordern Pull-Request-Workflows zum Öffnen, Aktualisieren oder erneuten Öffnen eines PRs, dass ein Benutzer mit Schreibzugriff die Option **Approve workflows to run**. Push-Workflows werden durch dieses Token nicht ausgelöst. Informationen zu unbeaufsichtigter nachgelagerter CI finden Sie unter [GitHub App Setup](#github-app-setup) und in GitHubs [Regeln zum Auslösen von Workflows](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## Voraussetzungen

Konfigurieren Sie vor dem Erstellen des Workflows die Secrets für den KI-Dienst, die Ihre Übersetzungsausführung benötigt.

Für die Textübersetzung ist ein Sprachmodellanbieter erforderlich:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, optional außerdem `OPENAI_ORG_ID` und `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, optional außerdem `ANTHROPIC_BASE_URL`

Die Bildübersetzung verwendet standardmäßig GPT-6.1 Terra. [Lesen Sie die Migrationsschritte](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) bevor Sie Workflows aktualisieren, die `CO_OP_TRANSLATOR_VISION_PROVIDER`nicht enthalten. Legen Sie den Anbieter im Übersetzungsschritt unter `env` fest, um ihn zu überschreiben.

- `azure_document_intelligence` verwendet `AZURE_AI_SERVICE_API_KEY` und `AZURE_AI_SERVICE_ENDPOINT` Secrets zusätzlich zu Ihrem Textanbieter.
- `azure_openai` (standardmäßig) verwendet die obigen Azure-OpenAI-Secrets. Legen Sie `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` für eine benutzerdefinierte Terra-Bereitstellung getrennt vom Chatmodell fest.
- `azure_computer_vision` ist veraltet. Image Analysis 4.0 wird am 25. September 2028 eingestellt.

Weitere Informationen finden Sie unter [Konfiguration](configuration.md) und [Azure AI Setup](azure-ai-setup.md) zu lokalen Konfigurationsdetails.

## Standard-Setup

Nachdem Sie den README-Workflow ausprobiert haben, verwenden Sie dieses Setup, um die Markdown-Dateien eines Repositorys in mehrere Sprachen zu übersetzen. Vor dem Öffnen eines PRs wird eine Markdown-Prüfung ausgeführt; Azure AI Vision ist nicht erforderlich.

### Schritt 1: Repository-Secrets hinzufügen

Öffnen Sie in Ihrem Ziel-Repository **Settings** > **Secrets and variables** > **Actions**, und fügen Sie dann die Secrets für die Anbieter hinzu, die Ihr Workflow verwenden wird.

![Actions secrets auswählen](../../../docs/assets/github-actions/select-setting-action.png)

### Schritt 2: Workflow-Berechtigungen aktivieren

Öffnen Sie **Settings** > **Actions** > **General**.

Aktivieren Sie unter **Workflow permissions**:

1. die Option **Allow GitHub Actions to create and approve pull requests**.
2. Speichern Sie die Einstellung.

Der folgende Job fordert `contents: write` und `pull-requests: write` explizit an. Lassen Sie die standardmäßigen Workflow-Berechtigungen des Repositorys unverändert. Wenn Organisationsrichtlinien die Erstellung von PRs blockieren, fragen Sie einen Administrator nach einer genehmigten [GitHub App](#github-app-setup).

### Schritt 3: Workflow hinzufügen

Erstellen Sie `.github/workflows/co-op-translator.yml`:

```yaml
name: Co-op Translator

on:
  push:
    branches:
      - main

jobs:
  co-op-translator:
    runs-on: ubuntu-latest
    env:
      TARGET_LANGUAGES: "es fr de"

    permissions:
      contents: write
      pull-requests: write

    steps:
      - name: Checkout repository
        uses: actions/checkout@v4
        with:
          fetch-depth: 0

      - name: Set up Python
        uses: actions/setup-python@v7
        with:
          python-version: "3.11"

      - name: Install Co-op Translator
        run: |
          python -m pip install --upgrade pip
          pip install co-op-translator

      - name: Run Co-op Translator
        env:
          PYTHONIOENCODING: utf-8
          AZURE_OPENAI_API_KEY: ${{ secrets.AZURE_OPENAI_API_KEY }}
          AZURE_OPENAI_ENDPOINT: ${{ secrets.AZURE_OPENAI_ENDPOINT }}
          AZURE_OPENAI_MODEL_NAME: ${{ secrets.AZURE_OPENAI_MODEL_NAME }}
          AZURE_OPENAI_CHAT_DEPLOYMENT_NAME: ${{ secrets.AZURE_OPENAI_CHAT_DEPLOYMENT_NAME }}
          AZURE_OPENAI_API_VERSION: ${{ secrets.AZURE_OPENAI_API_VERSION }}
          OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
          OPENAI_ORG_ID: ${{ secrets.OPENAI_ORG_ID }}
          OPENAI_CHAT_MODEL_ID: ${{ secrets.OPENAI_CHAT_MODEL_ID }}
          OPENAI_BASE_URL: ${{ secrets.OPENAI_BASE_URL }}
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
          ANTHROPIC_MODEL: ${{ secrets.ANTHROPIC_MODEL }}
          ANTHROPIC_BASE_URL: ${{ secrets.ANTHROPIC_BASE_URL }}
        run: |
          translate -l "$TARGET_LANGUAGES" -md -y

      - name: Review Markdown translations
        run: |
          python - <<'PY'
          import os
          from co_op_translator.api import run_review

          run_review(
              language_codes=os.environ["TARGET_LANGUAGES"].split(),
              markdown=True,
              notebook=False,
              output_format="github",
          )
          PY

      - name: Create Pull Request with translations
        uses: peter-evans/create-pull-request@v5
        with:
          token: ${{ secrets.GITHUB_TOKEN }}
          commit-message: "Update translations via Co-op Translator"
          title: "Update translations via Co-op Translator"
          body: |
            This PR updates translations for recent changes to the main branch.
            Markdown structure, freshness, and local links were reviewed.
            Review translation wording before merging.

            Generated by Co-op Translator.
          branch: update-translations
          base: main
          labels: translation, automated-pr
          delete-branch: true
          add-paths: |
            translations/
```

Ändern Sie `TARGET_LANGUAGES` in die Sprachen, die Ihr Projekt benötigt. Bei der Prüfung wird die Python API verwendet, um ausschließlich Markdown zu überprüfen, passend zum Übersetzungsschritt. Ein Übersetzungs- oder Prüfungsfehler beendet den Job, bevor ein PR erstellt wird. Der Workflow führt den PR nicht automatisch zusammen. Fügen Sie bei großen Repositorys einen `paths:` Filter unter `on.push` hinzu, damit der Workflow nur ausgeführt wird, wenn sich die Dokumentation ändert.

### Optional: Notebooks und Bilder

Fügen Sie für Notebooks `-nb` zum Übersetzungsbefehl hinzu und legen Sie `notebook=True` im Prüfungsschritt fest. Übergeben Sie für Bildtext den [Anbieterauswahlparameter und die erforderlichen Secrets](#prerequisites) im Übersetzungsschritt unter `env`und fügen Sie `-img` zum Befehl sowie `translated_images/` zum PR-Schritt unter `add-paths`hinzu. Prüfen Sie übersetzte Bilder visuell; die deterministische Prüfung bestätigt weder den Bildtext noch die sprachliche Genauigkeit.

## GitHub App Setup

Verwenden Sie eine genehmigte GitHub App, wenn Ihre Organisation eine App-Identität erfordert oder wenn der generierte PR nachgelagerte CI auslösen muss, ohne dass der `GITHUB_TOKEN` Genehmigungsschritt erforderlich ist. Eine App setzt Organisationsrichtlinien nicht außer Kraft; Administratoren kontrollieren weiterhin ihre Installation und Berechtigungen.

### Schritt 1: GitHub App erstellen oder installieren

Verwenden Sie, sofern vorhanden, eine von Ihrer Organisation bereitgestellte App oder erstellen Sie eine App mit Lese- und/Schreibzugriff auf **Contents** und **Pull requests**. Installieren Sie die App mit allen erforderlichen Genehmigungen der Organisation im Ziel-Repository.

Notieren Sie sich:

- App-ID
- Inhalt des privaten Schlüssels

Speichern Sie diese Werte als Repository-Secrets:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### Schritt 2: App-Token generieren

Fügen Sie diesen Schritt direkt vor dem vorhandenen Pull-Request-Schritt ein. Verwenden Sie für die README-Vorlage dieselbe Erfolgsbedingung, damit bei Vorschauen und fehlgeschlagenen Übersetzungen kein App-Token angefordert wird:

```yaml
      - name: Authenticate GitHub App
        id: generate_token
        if: ${{ !inputs.preview && steps.translate.outcome == 'success' && steps.review.outcome == 'success' }}
        uses: actions/create-github-app-token@v2
        with:
          app-id: ${{ secrets.GH_APP_ID }}
          private-key: ${{ secrets.GH_APP_PRIVATE_KEY }}
          permission-contents: write
          permission-pull-requests: write
```

Ändern Sie anschließend ausschließlich die vorhandene Eingabe `token` des Pull-Request-Schritts in `${{ steps.generate_token.outputs.token }}`. Behalten Sie dessen Erfolgsbedingung, Branch, PR-Text und `add-paths` unverändert bei. Das Token ist standardmäßig auf das aktuelle Repository beschränkt. Wenn Sie statt der README-Vorlage das Standard-Setup anpassen, lassen Sie das obige `if` weg: Dieser Workflow verwendet die standardmäßige Erfolgsbedingung, sodass die Token- und PR-Erstellung erst nach erfolgreicher Übersetzung und Prüfung ausgeführt werden.

Siehe die offizielle [create-github-app-token-Action](https://github.com/actions/create-github-app-token/tree/v2) zu Installation und Tokenberechtigungen.

## Runner-Limits

Für GitHub-gehostete Runner gilt eine maximale Jobdauer. Große Repositorys oder viele Zielsprachen können dieses Limit überschreiten.

Für umfangreiche Übersetzungsaufträge:

- Übersetzen Sie pro Ausführung weniger Sprachen.
- Verwenden Sie Inhaltsflags wie `-md`, `-nb`, oder `-img`.
- Verwenden Sie einen selbstgehosteten Runner, wenn die Größe des Repositorys oder die Modelllatenz gehostete Runner unzuverlässig macht.

## Prüfung in CI

Verwenden Sie `co-op-review` wenn ein Pull Request generierte Übersetzungen überprüfen soll, ohne LLM- oder Vision-Anbieter aufzurufen.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` ist ein deterministischer Prüfungsbefehl in der Betaphase. Seine Prüfungen und sein Ausgabeschema können sich noch ändern. Er ist jedoch für den sicheren Einsatz in CI konzipiert, da er weder Dateien schreibt noch Modellanbieter aufruft.
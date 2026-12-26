# Co-op Translator

Halten Sie mehrsprachige GitHub-Dokumentation auf dem neuesten Stand, während sich Ihre Quelle weiterentwickelt.

Co-op Translator erkennt geänderte Quellinhalte, aktualisiert veraltete Übersetzungen und bewahrt Links und Struktur von Markdown, Jupyter-Notebooks und Bildern.

**Einen KI-Agenten verwenden?** Installieren Sie den [Co-op Translator-Skill](./docs/agents.md) um Repository-Dokumentation zu übersetzen, geänderte Dateien zu synchronisieren und die Ergebnisse zu prüfen. Verwenden Sie ihn, wenn mehrere Sprachen, verknüpfte Dokumente oder wiederkehrende Aktualisierungen einen reproduzierbaren Workflow erfordern.

Übersetzen Sie Markdown und Notebooks mit **Azure OpenAI, OpenAI oder Anthropic**. Die Bildübersetzung verwendet standardmäßig **GPT-6.1 Terra in Azure OpenAI**. Es liest und übersetzt Text in einer einzigen Anfrage. Anschließend platziert der vorhandene Renderer den Text auf dem Originalbild. [Konfigurieren Sie Terra oder wählen Sie Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Wenn Anmeldedaten für Document Intelligence konfiguriert sind, wird eine ungültige Azure OpenAI-Bildantwort für das betreffende Bild und die Sprache mit separater OCR und Textübersetzung erneut verarbeitet.

> [!WARNING]
> **Upgrade von 0.24.x** — Wenn kein Bildanbieter ausgewählt ist, senden Bildläufe jetzt das vollständige Bild an Azure OpenAI. Konfigurieren Sie vor dem Upgrade Ihre Terra-Bereitstellung oder legen Sie `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` für separate OCR fest. Um vorübergehend den vorherigen Anbieter beizubehalten, legen Sie `azure_computer_vision` explizit fest. Microsoft wird [Image Analysis 4.0 am 25. September 2028 einstellen](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). Läufe, die nur Text verarbeiten, sind davon nicht betroffen.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Python-Paket](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![Container: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![Lizenz: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![Monatliche Downloads](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[Erste Schritte](#get-started)** · **[Echte Repositories ansehen](#see-co-op-translator-in-real-repositories)** · **[Dokumentation lesen](https://azure.github.io/co-op-translator/)**

## Sehen Sie sich das Ergebnis an und probieren Sie es aus

Sehen Sie Co-op Translator im Einsatz in **KI-Agenten für Einsteiger**: demselben README-Abschnitt auf Englisch und Koreanisch.

| Englisch | Koreanisch |
| --- | --- |
| [![Englische README-Datei: Erste Schritte](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![Koreanische README-Datei: Erste Schritte](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[Englische Quelle](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [Koreanische Übersetzung](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[Probieren Sie das kleine Übersetzungsbeispiel aus](./docs/first-translation.md)**: Sehen Sie sich eine Vorschau von zwei Markdown-Dateien ohne Anmeldedaten an, übersetzen Sie sie, bearbeiten Sie die Quelle und prüfen Sie die Übersetzungs-Diffs und Prüfergebnisse.

Die CLI aktualisiert geänderte Dateien und überspringt unveränderte Übersetzungen.

**Übersetzungen manuell bearbeiten?** Wenn sich die Quelle ändert, übersetzen die standardmäßigen CLI- und Actions-Workflows die gesamte betroffene Datei erneut und können Ihre Formulierungen überschreiben. Prüfen Sie jede Aktualisierung vor dem Zusammenführen. Zum Beibehalten akzeptierter menschlicher Änderungen auf Markdown-Blockebene ist ein optionaler [Anbieter für den Übersetzungsstatus der Python API](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Python-Integrationen können eine separate [Azure-Bereitstellung für die Markdown-Wiederherstellung](./docs/api.md#configure-markdown-recovery-models).

## Warum Co-op Translator?

Die Übersetzung ist nicht abgeschlossen, wenn ein Modell Text zurückgibt. Dokumentation im Repository-Maßstab muss nach jeder Änderung an der Quelle vollständig, navigierbar und synchronisiert bleiben.

| Problem | So hilft Co-op Translator |
| --- | --- |
| Quellinhalte ändern sich ständig | Quell-Hashes und sprachspezifische Metadaten erkennen veraltete Dateien und überspringen unveränderte Übersetzungen. |
| Lange Dokumente passen nicht in eine zuverlässige Modellantwort | Markdown wird in überschaubare Abschnitte aufgeteilt. Fehlgeschlagene Abschnitte werden erneut versucht und neu aufgeteilt. |
| Modelle können die Markdown-Struktur oder Linkziele verändern | Strukturprüfungen und parserbasierter Schutz bewahren URLs, Code und die Markdown-Struktur. |
| Links müssen dem übersetzten Repository-Baum folgen | Relative Links für Markdown, Notebooks, Bilder und README-Dateien werden für `translations/<lang>/...`. |
| Ein Repository enthält mehr als Prosa | Ein Workflow kann Markdown, Jupyter-Notebooks, Bildtext und Prüfungen auf Repository-Ebene verarbeiten. |

## Co-op Translator in echten Repositories ansehen

Co-op Translator wurde in Microsoft-Open-Source-Lern-Repositories eingesetzt, die Lektionen, Codebeispiele, Links, Notebooks und unterstützende Assets kombinieren.

| Repository | Übersetzungen |
| --- | --- |
| [KI-Agenten für Einsteiger](https://github.com/microsoft/ai-agents-for-beginners) | [Übersetzungen durchsuchen](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generative KI für Einsteiger](https://github.com/microsoft/generative-ai-for-beginners) | [Übersetzungen durchsuchen](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP für Einsteiger](https://github.com/microsoft/mcp-for-beginners) | [Übersetzungen durchsuchen](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Weitere mehrsprachige Microsoft-Lern-Repositories entdecken</summary>

- [LangChain4j für Einsteiger](https://github.com/microsoft/LangChain4j-for-Beginners)
- [AZD für Einsteiger](https://github.com/microsoft/AZD-for-beginners)
- [Edge-KI für Einsteiger](https://github.com/microsoft/edgeai-for-beginners)
- [KI-Agenten von Grund auf bis zur Produktion entwickeln](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [MCP-Server und PostgreSQL-Beispiel – Einzelhandelsumsatzanalyse](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [Generative KI für Einsteiger mit .NET](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [Generative KI für Einsteiger mit Java](https://github.com/microsoft/generative-ai-for-beginners-java)
- [Maschinelles Lernen für Einsteiger](https://aka.ms/ml-beginners)
- [Data Science für Einsteiger](https://aka.ms/datascience-beginners)
- [KI für Einsteiger](https://aka.ms/ai-beginners)
- [Cybersicherheit für Einsteiger](https://github.com/microsoft/Security-101)
- [Webentwicklung für Einsteiger](https://aka.ms/webdev-beginners)
- [IoT für Einsteiger](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## Erste Schritte

Installieren Sie Co-op Translator und sehen Sie sich die Arbeit in der Vorschau an, ohne Anmeldedaten für Anbieter konfigurieren zu müssen:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

Konfigurieren Sie [Anmeldedaten für Azure OpenAI, OpenAI oder Anthropic](./docs/configuration.md)und führen Sie dann die Übersetzung und die deterministische Prüfung aus:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Beginnen Sie bei der ersten Ausführung mit [Wählen Sie Ihren Workflow](./docs/workflows.md). Hier werden lokale Übersetzung, Python-Automatisierung, GitHub Actions, Container sowie Agenten- oder Editor-Integration verglichen.

Verwenden Sie für Dokumentationswebsites mit einem benutzerdefinierten Übersetzungsordner
`translate -r docs --translations-dir i18n -l "ko" -md` um in
`docs/i18n/ko/`zu schreiben. Siehe die [CLI-Referenz](./docs/cli.md#common-examples) zu Pfadregeln.

Verwenden Sie für größere Textchargen `translate -l "ko ja" -md --concurrency 4` um bis zu vier Datei/übersetzungen gleichzeitig zu verarbeiten. Der Standardwert ist eins. Siehe [Textgleichzeitigkeit](./docs/cli.md#text-concurrency) zu Umfang und Verwendung.

Möchten Sie zuerst einen Übersetzungs-Pull-Request? Folgen Sie [Ihrem ersten README-Übersetzungs-PR](./docs/github-actions.md#your-first-readme-translation-pr): Wählen Sie eine Sprache aus, sehen Sie sich die Arbeit in der Vorschau an und erstellen und prüfen Sie dann eine README-Übersetzung, bevor Sie sie zusammenführen. Die Einrichtung eines Bilddienstes ist nicht erforderlich.

## Funktionsweise

1. **Planen:** das Repository scannen, Sprachcodes normalisieren und neue oder veraltete Quellinhalte erkennen.
2. **Übersetzen:** Markdown, Notebook-Zellen und Bildtext mit konfigurierten Anbietern verarbeiten. MCP-Host-Agenten können Markdown- und Notebook-Abschnitte übersetzen.
3. **Struktur bewahren:** Code und URL-Ziele schützen und anschließend relative Pfade für den übersetzten Repository-Baum anpassen.
4. **Nachverfolgen und prüfen:** sprachspezifische Metadaten speichern, damit spätere Durchläufe unveränderte Dateien überspringen und fehlende, veraltete oder strukturell unvollständige Übersetzungen melden können.

Übersetzte Inhalte bleiben im Repository und können dort geprüft, versioniert und zusammen mit der Quelle aktualisiert werden.

Quelldateien und Notebook-Zellen verwenden jetzt SHA-256. Beim Upgrade kennzeichnen ältere MD5-Metadaten Übersetzungen einmalig als veraltet. Sehen Sie sich die betroffenen Dateien in der Vorschau an mit `translate -l "ko" -md --dry-run` bevor Sie einen kostenpflichtigen Übersetzungslauf starten.

Sprachspezifische Metadaten verfolgen die Aktualität von Übersetzungen; erfahren Sie mehr über [die Verwaltung von Übersetzungen als versionierte Softwareartefakte](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## Wählen Sie Ihre Oberfläche

| Oberfläche | Am besten geeignet für | Leitfaden |
| --- | --- | --- |
| CLI | Lokale Repository-Arbeit und Skripte | [CLI-Referenz](./docs/cli.md) |
| Python API | Anwendungen und benutzerdefinierte Automatisierung | [Python API](./docs/api.md) |
| MCP-Server | Agenten- und Editor-Workflows, einschließlich der Übersetzung von Markdown- und Notebook-Abschnitten durch Host-Agenten | [MCP-Server](./docs/mcp.md) |
| GitHub Actions | Repository-Übersetzung in CI | [GitHub Actions](./docs/github-actions.md) |
| Container | Isolierte oder reproduzierbare CLI-Läufe | [Schnellstart](#container) |

### Container

Schnellstart für Container mit Bash oder Zsh:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

Schnellstart für Container mit PowerShell:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Vorgestellt von Microsoft

- **Microsofts Reihe „The Future of AI“:** [Globale Zusammenarbeit mit Co-op Translator ermöglichen: Markdown- und Bildübersetzungen mit Azure AI Foundry automatisieren](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Bei Microsoft ansehen:** [Mehrsprachige Barrierefreiheit mit Co-op Translator ermöglichen: Eine Fallstudie zum Phi-3 Cookbook](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [Mehrsprachige Kompetenz erschließen: Co-op Translator mit Azure kennenlernen](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Bei Microsoft ansehen: Co-op Translator und Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## Fallstudien und ausführliche Einblicke in die Entwicklung

### Fallstudien

- [Markdown- und Bildübersetzungen mit Co-op Translator automatisieren: Fallstudie zum Phi-3 Cookbook](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [Lehrpläne für KI und maschinelles Lernen für Einsteiger in weniger als einem Tag übersetzen](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### Ausführliche Einblicke in die Entwicklung

- [Dokumentationsübersetzung neu denken: Übersetzungen als versionierte Software-Assets behandeln](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [Defektes Markdown in KI-Übersetzungen beheben: Eine Produktionspipeline robuster machen](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## Dokumentation

- [Dokumentationswebsite](https://azure.github.io/co-op-translator/)
- [Workflow auswählen](./docs/workflows.md)
- [Konfiguration](./docs/configuration.md)
- [Einrichtung von Azure AI](./docs/azure-ai-setup.md)
- [CLI-Referenz](./docs/cli.md)
- [Python API](./docs/api.md)
- [MCP-Server](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [README-Vorlage für Sprachen](./docs/readme-languages-template.md)
- [Unterstützte Sprachen](./docs/supported-languages.md)
- [Problembehandlung](./docs/troubleshooting.md)

### Microsoft-spezifischer Leitfaden

> [!NOTE]
> Nur für Betreuer der Microsoft-„For Beginners“-Repositories.

- [Die Liste „Weitere Kurse“ aktualisieren](./docs/microsoft-beginners.md)

## Unterstützte Sprachen und Klonen

Co-op Translator unterstützt mehr als 50 Sprach- und Gebietsschemacodes. Klappen Sie diesen Abschnitt auf, um übersetzte README-Dateien zu durchsuchen und zu erfahren, wie Sie das Repository ohne Übersetzungsdateien klonen.

<details>
<summary>Anweisungen zu unterstützten Sprachen und Sparse-Checkout anzeigen</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabisch](../ar/README.md) | [Bengalisch](../bn/README.md) | [Bulgarisch](../bg/README.md) | [Birmanisch (Myanmar)](../my/README.md) | [Chinesisch (Vereinfacht)](../zh-CN/README.md) | [Chinesisch (Traditionell, Hongkong)](../zh-HK/README.md) | [Chinesisch (Traditionell, Macau)](../zh-MO/README.md) | [Chinesisch (Traditionell, Taiwan)](../zh-TW/README.md) | [Kroatisch](../hr/README.md) | [Tschechisch](../cs/README.md) | [Dänisch](../da/README.md) | [Niederländisch](../nl/README.md) | [Estnisch](../et/README.md) | [Finnisch](../fi/README.md) | [Französisch](../fr/README.md) | [Deutsch](./README.md) | [Griechisch](../el/README.md) | [Hebräisch](../he/README.md) | [Hindi](../hi/README.md) | [Ungarisch](../hu/README.md) | [Indonesisch](../id/README.md) | [Italienisch](../it/README.md) | [Japanisch](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Koreanisch](../ko/README.md) | [Litauisch](../lt/README.md) | [Malaiisch](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepalesisch](../ne/README.md) | [Nigerianisches Pidgin](../pcm/README.md) | [Norwegisch](../no/README.md) | [Persisch (Farsi)](../fa/README.md) | [Polnisch](../pl/README.md) | [Portugiesisch (Brasilien)](../pt-BR/README.md) | [Portugiesisch (Portugal)](../pt-PT/README.md) | [Panjabi (Gurmukhi)](../pa/README.md) | [Rumänisch](../ro/README.md) | [Russisch](../ru/README.md) | [Serbisch (Kyrillisch)](../sr/README.md) | [Slowakisch](../sk/README.md) | [Slowenisch](../sl/README.md) | [Spanisch](../es/README.md) | [Swahili](../sw/README.md) | [Schwedisch](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thailändisch](../th/README.md) | [Türkisch](../tr/README.md) | [Ukrainisch](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamesisch](../vi/README.md)

> **Lieber lokal klonen?**
>
> Dieses Repository enthält Übersetzungen in über 50 Sprachen, wodurch sich die Downloadgröße erheblich erhöht. Um das Repository ohne Übersetzungen zu klonen, verwenden Sie Sparse Checkout:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Damit erhalten Sie alles, was Sie für den Kurs benötigen, und der Download ist deutlich schneller.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## Mitwirken

Kennen Sie eine Sprache und haben ein Übersetzungsproblem entdeckt? [Leisten Sie Ihren ersten Beitrag ganz ohne Programmierkenntnisse](./CONTRIBUTING.md#your-first-contribution-no-coding-required) indem Sie ein Beispiel teilen oder einen vorgeschlagenen Korrekturvorschlag prüfen.

Weitere Informationen finden Sie in [CONTRIBUTING.md](./CONTRIBUTING.md) mit Informationen zur Entwicklungsumgebung, zu Programmierkonventionen und zum Erstellen von Pull Requests.

[![Mitwirkende an co-op-translator](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## Verhaltenskodex

Dieses Projekt hat den [Microsoft Open Source-Verhaltenskodex](https://opensource.microsoft.com/codeofconduct/).
Weitere Informationen finden Sie in den [FAQ zum Verhaltenskodex](https://opensource.microsoft.com/codeofconduct/faq/) oder wenden Sie sich mit weiteren Fragen oder Anmerkungen an [opencode@microsoft.com](mailto:opencode@microsoft.com) .

## Verantwortungsvolle KI

Microsoft setzt sich dafür ein, Kunden bei der verantwortungsvollen Nutzung seiner KI-Produkte zu unterstützen, Erkenntnisse weiterzugeben und durch Tools wie Transparenzhinweise und Folgenabschätzungen vertrauensvolle Partnerschaften aufzubauen. Viele dieser Ressourcen finden Sie unter [https://aka.ms/RAI](https://aka.ms/RAI).
Microsofts Ansatz für verantwortungsvolle KI basiert auf unseren KI-Grundsätzen: Fairness, Zuverlässigkeit und Sicherheit, Datenschutz und Sicherheit, Inklusion, Transparenz und Rechenschaftspflicht.

Sprach-, Bild- und Sprachmodelle großen Maßstabs – wie die in diesem Beispiel verwendeten – können sich möglicherweise auf ungerechte, unzuverlässige oder beleidigende Weise verhalten und dadurch Schaden verursachen. Bitte lesen Sie die [Transparenzhinweise zum Azure OpenAI Service](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) , um sich über Risiken und Einschränkungen zu informieren.

Der empfohlene Ansatz zur Minderung dieser Risiken besteht darin, eine Sicherheitsebene in Ihre Architektur einzubinden, die schädliches Verhalten erkennen und verhindern kann. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) bietet eine unabhängige Schutzebene, die schädliche, von Nutzern oder KI generierte Inhalte in Anwendungen und Diensten erkennen kann. Azure AI Content Safety umfasst Text- und Bild-APIs, mit denen Sie schädliche Inhalte erkennen können. Außerdem gibt es ein interaktives Content Safety Studio, in dem Sie Beispielcode zur Erkennung schädlicher Inhalte in verschiedenen Modalitäten anzeigen, erkunden und ausprobieren können. Die folgenden [Schnellstartanleitungen](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) führen Sie durch das Senden von Anforderungen an den Dienst.

Ein weiterer Aspekt, den es zu berücksichtigen gilt, ist die Gesamtleistung der Anwendung. Bei Anwendungen mit mehreren Modalitäten und Modellen verstehen wir unter Leistung, dass das System wie von Ihnen und Ihren Nutzern erwartet funktioniert – auch dahingehend, dass keine schädlichen Ausgaben generiert werden. Es ist wichtig, die Leistung Ihrer gesamten Anwendung anhand von [Metriken zur Generierungsqualität sowie zu Risiken und Sicherheit](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

Sie können Ihre KI-Anwendung in Ihrer Entwicklungsumgebung mithilfe des [prompt flow SDK](https://microsoft.github.io/promptflow/index.html). Mit einem Testdatensatz oder einem Ziel werden die Ausgaben Ihrer generativen KI-Anwendung quantitativ anhand integrierter oder selbst gewählter Evaluatoren gemessen. Um mit der Evaluation Ihres Systems mithilfe des prompt flow SDK zu beginnen, folgen Sie der [Schnellstartanleitung](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). Nach dem Ausführen eines Evaluierungslaufs können Sie die [Ergebnisse in Azure AI Studio visualisieren](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## Marken

Dieses Projekt kann Marken oder Logos von Projekten, Produkten oder Diensten enthalten. Die autorisierte Verwendung von Marken oder Logos von Microsoft
unterliegt den
[Marken- und Markenrichtlinien von Microsoft](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
Die Verwendung von Marken oder Logos von Microsoft in geänderten Versionen dieses Projekts darf weder Verwirrung stiften noch den Eindruck einer Unterstützung durch Microsoft erwecken.
Die Verwendung von Marken oder Logos Dritter unterliegt den Richtlinien der jeweiligen Dritten.

## Hilfe erhalten

Bei Problemen mit dem Projekt erstellen Sie ein [GitHub-Issue](https://github.com/Azure/co-op-translator/issues). Bei Fragen zur Entwicklung von KI-Anwendungen nutzen Sie die Community-Kanäle von Microsoft Foundry:

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Microsoft Foundry-Entwicklerforum](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)
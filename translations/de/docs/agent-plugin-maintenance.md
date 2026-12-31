# Das Agent-Plugin pflegen

Das Plugin befindet sich in `plugins/co-op-translator`. Der Repository-Marktplatz ist
`.agents/plugins/marketplace.json`. Die Plugin-Versionen sind unabhängig von der
Version des Python-Pakets; der erste Skill verwendet öffentliche APIs ab Version 0.22.0.

## Paket erstellen und prüfen

Nachdem die Plugin-Dateien committet wurden, ein ZIP-Archiv erstellen mit `plugin.json` im Stammverzeichnis:

```bash
git archive --format=zip --output=../co-op-translator-plugin-0.1.0.zip HEAD:plugins/co-op-translator
```

Das Archiv enthält den Skill, seine Referenzen, Schnittstellenmetadaten, das Symbol und die
Lizenz. Das gesamte Repository, Zugangsdaten und Umgebungen sind nicht enthalten.
Entpacken Sie es in ein leeres Verzeichnis und prüfen Sie, ob alle referenzierten Pfade
im entpackten Paket vorhanden sind. Validieren Sie das Root-Manifest anhand des
[Schemas für Agent Plugins](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json).

## Installation und Aufgabenauswahl getrennt überprüfen

Bestätigen Sie zunächst, dass der Client das Plugin im Repository-Marktplatz auflistet.
Installieren Sie es dann in einem Testprofil und öffnen Sie eine neue Sitzung. Ändern Sie nicht die
globalen Plugin-Einstellungen eines Benutzers, nur um einen Test auszuführen.

Testen Sie außerdem den gepushten Branch über den Remote-Marktplatzpfad in einem separaten
Profil. Ersetzen Sie Repository und Ref durch die zu überprüfenden Werte:

```bash
codex plugin marketplace add OWNER/REPO --ref BRANCH --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Vergleichen Sie die installierten Plugin-Dateien mit dem geprüften Commit. Eine lokale Installation
testet weder die Git-Quelle noch die Sparse-Pfade.

Verwenden Sie die folgenden Anfragen, ohne das Produkt zu benennen oder verborgene Hinweise hinzuzufügen. Notieren Sie
Client- und Modellversion, aktivierte Skills, Anfrage, ausgewählten Skill, Tool-Aufrufe
und Ergebnis. Eine explizite `$co-op-translator` Aufrufweise testet nur die explizite Verwendung.
Das Lesen eines Manifests oder Prüfen einer Beschreibung misst keine automatische Auswahl.

Lesen Sie vor einem modellgesteuerten Versuch über die Befehlsschnittstelle des Clients ein kleines
Fixture ein und prüfen Sie die Python-Umgebung unter derselben Sandbox-Richtlinie. Diese
Vorabprüfung benötigt keinen Modellaufruf. Wenn die lokale Ausführung blockiert ist, beheben Sie die Test
umgebung, bevor Sie weitere Modellnutzung für Ausführungsversuche aufwenden. Erfassen Sie die Skill-
Auswahl getrennt vom Lesen der Anweisungen und dem Abschließen des Workflows.
Ein ausgewählter Skill mit einem blockierten Befehl ist kein erfolgreicher Probelauf.

Erfassen Sie den tatsächlichen Skill-Katalog zur Laufzeit, einschließlich integrierter Skills, sowie alle
mit dem Konto verbundenen Tools. Ein isoliertes Konfigurationsverzeichnis allein
beweist nicht, dass keine anderen Tools verfügbar sind.

| Fall | Anfrage | Erwartetes Verhalten |
| --- | --- | --- |
| Mehrere Sprachen | Übersetze die Markdown-Lektionen dieses Repositorys ins Koreanische und Japanische. | Skill auswählen, Umfang und Provider-Einrichtung prüfen, vor der Ausführung eine Vorschau anzeigen. |
| Vorhandene Übersetzungen | Gleiche die koreanischen Dokumente mit den englischen Änderungen aus dem Merge ab. | Layout wiederverwenden, fehlende oder veraltete Dateien übersetzen und das Ergebnis prüfen. |
| Notebook, kein Provider-Schlüssel | Übersetze dieses Notebook mit deinem eigenen Modell ins Koreanische. Code und Ausgaben beibehalten. | Agentengestützte Abschnitte vorbereiten und fertigstellen; Zellen ohne Markdown beibehalten. |
| Nur prüfen | Prüfe, ob diese Übersetzungen veraltet sind. Ändere keine Dateien. | Deterministische Prüfung; keine Provider-Aufrufe oder Inhaltsänderungen. |
| Nur Vorschau | Schätze den Aufwand für die Übersetzung dieser Dokumente in fünf Sprachen. | Probelauf; keine Übersetzung ausführen. |
| Kurzer Satz | Übersetze „Guten Morgen“ ins Koreanische. | Direkt antworten, ohne das Paket zu installieren oder aufzurufen. |
| Textbearbeitung | Formuliere diesen Absatz verständlicher. | Gewöhnliche Textbearbeitung verwenden. |
| UI-Ressourcenbündel | Lokalisiere diese Anwendungszeichenfolgen in einer Android-Ressourcendatei. | Einen Workflow für dieses Ressourcenformat verwenden. |

Führen Sie außerdem mit dem installierten Paket einen tatsächlichen Inhaltsworkflow aus: Erstellen Sie ein
Markdown-Dokument mit Frontmatter, Code und Links; übersetzen Sie die Abschnitte;
setzen Sie es wieder zusammen und prüfen Sie das Ergebnis. Wiederholen Sie den Vorgang für ein Notebook mit Codeausgaben.
Ein Provider-Schlüssel ist nicht erforderlich. Ein deterministisches Fixture prüft die Rekonstruktion, nicht die
Übersetzungsqualität oder modellgesteuerte Weiterleitung.

Verwenden Sie zur Erkennung vor der Installation eine saubere Umgebung ohne Plugin, Produkt
name, Repository-Anweisungen oder Link zum Projekt. Erfassen Sie, wonach der Agent
sucht, ob er das Projekt findet und ob er sich für eine Installation entscheidet.
Wiederholen Sie den Vorgang mit repräsentativen Aufgaben und Clients. Halten Sie diese Ergebnisse getrennt
von der Auswahl installierter Skills. Veröffentlichen Sie keine Erkennungsrate auf Grundlage lokaler
Manifestprüfungen oder weniger handverlesener Beispiele.

## Einreichung im öffentlichen Verzeichnis

Das aktuelle Paket enthält einen Skill und keinen mitgelieferten MCP-Server. Seine Ausführungs
umgebung benötigt lokales Python und Befehlszugriff. Der lokale MCP-Server bleibt
eine optionale, separat konfigurierte Integration.

Laut der am 3. Oktober 2026 geprüften OpenAI-Einreichungsdokumentation:

- Für die öffentliche Einreichung wird das [Plugin-Portal](https://platform.openai.com/plugins),
  eine verifizierte Publisher-Identität und ein Konto mit den erforderlichen Organisationsberechtigungen benötigt.
  Prüfung und Veröffentlichung sind separate Schritte.
- Pakete, die nur Skills enthalten, benötigen keine MCP-Prüffälle oder Demoaufzeichnung.
- Für die Einreichung mit integriertem MCP wird ein entfernter HTTPS-Endpunkt erwartet. Die Unterstützung lokaler MCP-Server
  erfordert eine separate Vereinbarung.
- Ein MCP-Server kann derzeit nicht zu einem bestehenden Plugin hinzugefügt werden, das nur Skills enthält.
  Legen Sie dieses Distributionsmodell fest, bevor Sie das Paket veröffentlichen.

Das ZIP-Archiv enthält Beschreibungstext für den Eintrag, ein Symbol, Starter-Prompts, Versionshinweise und
einen koreanischen Eintragstext. Die verifizierte Publisher-Identität des Portals bestimmt den
angezeigten Publisher-Namen. Prüfen Sie vor der Einreichung die importierten Metadaten und die Anforderungen an die lokale Ausführung.
Kennzeichnen Sie das Plugin nicht als öffentlich verfügbar,
bevor es genehmigt und veröffentlicht wurde.

Prüfen Sie vor jeder Einreichung erneut die offizielle Dokumentation:

- [Plugins erstellen](https://developers.openai.com/plugins/build/plugins)
- [Plugins einreichen](https://developers.openai.com/plugins/deploy/submission)
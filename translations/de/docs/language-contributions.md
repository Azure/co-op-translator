# Sprachliche Verbesserungen beitragen

Deine Sprachkenntnisse können helfen, Co-op Translator zu verbessern. Beginne mit einem Beispiel, einem Korrekturvorschlag und einer Erklärung über das [Formular für Übersetzungsfeedback](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml). Du musst weder Code schreiben noch für einen Modelldurchlauf bezahlen.

## Von einer Meldung zu einer gemeinsamen Verbesserung

1. Ein Beitragender liefert einen Quelltextauszug, dessen Übersetzung und den Kontext.
2. Ein Sprachprüfer kontrolliert die Bedeutung, die Natürlichkeit und ob der Vorschlag von einer bestimmten Region oder einem bestimmten Kurs abhängt.
3. Ein Maintainer entscheidet, ob die Korrektur in den Quellkurs, eine gemeinsame Sprachanweisung, eine Terminologiekonfiguration oder den Übersetzungscode gehört.
4. Bei einer gemeinsamen Regel vergleicht ein Maintainer die Ausgaben vor und nach der Änderung anhand des gemeldeten Beispiels und nicht zusammenhängender Beispiele. Beitragende können diese Ausgaben prüfen, ohne das Tool selbst auszuführen.
5. Der resultierende PR verlinkt die Meldung und nennt die Personen, die Beispiele und Prüfungen beigesteuert haben. Die Bereitstellung oder erneute Generierung in darauf aufbauenden Repositories ist ein separater Schritt.

Eine Meldung ändert nicht automatisch Prompts und generiert auch keine Kursübersetzungen neu. Kursspezifische Korrekturen sollten mit dem Kurs-Repository verknüpft bleiben. Geh nicht davon aus, dass eine manuelle Änderung eine spätere Neuübersetzung übersteht; prüfe das Verhalten für diesen Workflow.

## Bestehendes Beispiel: japanische Markdown-Links

Die [japanische Anweisungsdatei](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/templates/language/ja.md) weist das Modell an, den Linktext zu übersetzen und dabei die Markdown-Syntax und das Linkziel beizubehalten. Zum Beispiel darf ein Link der Form `[text](../../../docs/URL)` nicht zu `「text」（URL）`.

werden. Dies ist ein gezieltes Beispiel für eine Sprachregel, veranschaulicht durch eine korrekte und eine inkorrekte Ausgabe. Es belegt nicht, dass Prompt-Anweisungen allein korrektes Markdown garantieren.

Der [Markdown-Prompt-Builder](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/utils/markdown/prompts.py) lädt `templates/language/<language_code>.md` mithilfe eines kleingeschriebenen, von Leerzeichen bereinigten Sprachcodes. Wenn keine Datei vorhanden ist, verwendet er die allgemeinen Anweisungen. Dies beschreibt den Markdown-Prompt-Pfad; geh nicht davon aus, dass für Bilder oder andere Übersetzungspfade dieselben Anweisungen gelten.

Die [Prompt-Tests](https://github.com/Azure/co-op-translator/blob/main/tests/co_op_translator/utils/markdown/test_prompts.py) prüfen, ob die japanischen Anweisungen enthalten sind. Damit wird der Prompt-Aufbau überprüft, nicht die Übersetzungsqualität.

## Was gehört in eine Sprachregel?

Schlage eine eng umrissene, wiederholbare Korrektur vor und nenne dazu ein Quellbeispiel, das erwartete Verhalten sowie ein Gegenbeispiel, auf das die Regel nicht zutreffen darf. Bewahre Bedeutung, Platzhalter, Code, URLs und Dokumentstruktur. Mache aus der Stilpräferenz einer einzelnen Person oder der Terminologie eines einzelnen Kurses keine allgemeingültige Regel.

Die aktuelle [Glossar-Implementierung](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/glossary.py) schützt Begriffe vor der Übersetzung. Sie ist kein Quell-Ziel-Terminologiewörterbuch. Besprich neues Terminologieverhalten, bevor du es Beitragenden versprichst.

## Beispiel aus der Community: eine Meldung zu einem japanischen Produktnamen

Im [Bericht #527 #527](https://github.com/Azure/co-op-translator/issues/527)wies @hyoshioka0128 auf eine japanische Übersetzung hin, in der der Produktname verändert wurde `Co-op Translator` in `Co-op 翻訳`. Die Meldung enthielt einen Link zum betroffenen Dokument und einen Screenshot, sodass das Problem leicht zu finden war.

Der Beitragende verlinkte außerdem einen [zugehörigen Kurs-PR](https://github.com/microsoft/AZD-for-beginners/pull/109). In der Issue-Diskussion bestätigte der Maintainer die Meldung und schlug vor, zu untersuchen, warum der Name verändert wurde, unter anderem mit Blick auf den Terminologieschutz, das Glossarverhalten und den Übersetzungspfad.

Dies zeigt, wie eine kleine Meldung eine Untersuchung unterstützen kann, die über eine einzelne Wortlautkorrektur hinausgeht. Es handelt sich nicht um ein bestätigtes Vorher-/Nachher-Ergebnis oder einen Beleg dafür, dass die obigen Anweisungen zu japanischen Markdown-Links dieses Problem mit dem Produktnamen behoben haben.

Du kannst auf dieselbe Weise beitragen: Teile den Originaltext, die aktuelle Übersetzung, deinen Korrekturvorschlag und den Grund, warum er wichtig ist. Füge bei Bedarf einen Dokumentlink oder Screenshot hinzu. Du musst die Ursache weder diagnostizieren noch vor der Meldung einen Prompt verfassen.

## Validierung vor der Übernahme einer Regel

Verwende für die Basis- und Kandidatenläufe dieselben Quellbeispiele, dieselbe Übersetzerrevision und denselben Anbieter// dasselbe Modell und dieselben Generierungseinstellungen; ändere nur die vorgeschlagene Anweisung. Dokumentiere die tatsächliche Prompt-Änderung und die Ausgaben; wiederhole Beispiele bei Bedarf, um einen konsistenten Effekt von variablen Ausgaben unterscheiden zu können. Berücksichtige den gemeldeten Fehler, kontrastierende Kontexte und Beispiele, die bereits korrekt übersetzt werden.

| Beispiel | Quell-/kontext | Basis-Ausgabe | Kandidaten-Ausgabe | Bewertung durch Prüfende |
| --- | --- | --- | --- | --- |
| Gemeldeter Fehler | Zu erfassen | Nicht ausgeführt | Nicht ausgeführt | Ausstehend |
| Gegenbeispiel | Zu erfassen | Nicht ausgeführt | Nicht ausgeführt | Ausstehend |
| Nicht betroffenes Beispiel | Zu erfassen | Nicht ausgeführt | Nicht ausgeführt | Ausstehend |

Prüfe strukturelle Invarianten getrennt von sprachlichen Einschätzungen. Ein erfolgreicher Test zum Laden des Prompts ist keine Qualitätsbewertung, und ein einzelner exakter Zielsatz ist nicht die einzig gültige Übersetzung. Wenn Kontext, Modellläufe oder eine sprachliche Prüfung fehlen, lass den Vorschlag ausstehend, statt zu behaupten, das Problem sei behoben.
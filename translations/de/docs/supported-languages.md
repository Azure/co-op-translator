# Unterstützte Sprachen

Co-op Translator unterstützt die folgenden Sprachcodes für Text-, Notebook- und Bildübersetzungen.

Wenn Sie eine neue Sprache hinzufügen möchten, aktualisieren Sie die Sprach- und Schriftartzuordnungen unter `src/co_op_translator/fonts/` und testen Sie die Sprache, bevor Sie einen Pull Request öffnen.

| Sprachcode | Sprachname | Schriftart | RTL-Unterstützung | Bekannte Probleme |
| --- | --- | --- | --- | --- |
| en | Englisch | NotoSans-Medium.ttf | Nein | Nein |
| fr | Französisch | NotoSans-Medium.ttf | Nein | Nein |
| es | Spanisch | NotoSans-Medium.ttf | Nein | Nein |
| de | Deutsch | NotoSans-Medium.ttf | Nein | Nein |
| ru | Russisch | NotoSans-Medium.ttf | Nein | Nein |
| ar | Arabisch | NotoSansArabic-Medium.ttf | Ja | Nein |
| fa | Persisch (Farsi) | NotoSansArabic-Medium.ttf | Ja | Nein |
| ur | Urdu | NotoSansArabic-Medium.ttf | Ja | Nein |
| zh-CN | Chinesisch (Vereinfacht) | NotoSansCJK-Medium.ttc | Nein | Nein |
| zh-MO | Chinesisch (Traditionell, Macau) | NotoSansCJK-Medium.ttc | Nein | Nein |
| zh-HK | Chinesisch (Traditionell, Hongkong) | NotoSansCJK-Medium.ttc | Nein | Nein |
| zh-TW | Chinesisch (Traditionell, Taiwan) | NotoSansCJK-Medium.ttc | Nein | Nein |
| ja | Japanisch | NotoSansCJK-Medium.ttc | Nein | Nein |
| ko | Koreanisch | NotoSansCJK-Medium.ttc | Nein | Nein |
| hi | Hindi | NotoSansDevanagari-Medium.ttf | Nein | Nein |
| bn | Bengalisch | NotoSansBengali-Medium.ttf | Nein | Nein |
| mr | Marathi | NotoSansDevanagari-Medium.ttf | Nein | Nein |
| ne | Nepalesisch | NotoSansDevanagari-Medium.ttf | Nein | Nein |
| pa | Punjabi (Gurmukhi) | NotoSansGurmukhi-Medium.ttf | Nein | Nein |
| pt-PT | Portugiesisch (Portugal) | NotoSans-Medium.ttf | Nein | Nein |
| pt-BR | Portugiesisch (Brasilien) | NotoSans-Medium.ttf | Nein | Nein |
| it | Italienisch | NotoSans-Medium.ttf | Nein | Nein |
| lt | Litauisch | NotoSans-Medium.ttf | Nein | Nein |
| pl | Polnisch | NotoSans-Medium.ttf | Nein | Nein |
| tr | Türkisch | NotoSans-Medium.ttf | Nein | Nein |
| el | Griechisch | NotoSans-Medium.ttf | Nein | Nein |
| th | Thailändisch | NotoSansThai-Medium.ttf | Nein | Nein |
| sv | Schwedisch | NotoSans-Medium.ttf | Nein | Nein |
| da | Dänisch | NotoSans-Medium.ttf | Nein | Nein |
| no | Norwegisch | NotoSans-Medium.ttf | Nein | Nein |
| fi | Finnisch | NotoSans-Medium.ttf | Nein | Nein |
| nl | Niederländisch | NotoSans-Medium.ttf | Nein | Nein |
| he | Hebräisch | NotoSansHebrew-Medium.ttf | Ja | Nein |
| vi | Vietnamesisch | NotoSans-Medium.ttf | Nein | Nein |
| id | Indonesisch | NotoSans-Medium.ttf | Nein | Nein |
| ms | Malaiisch | NotoSans-Medium.ttf | Nein | Nein |
| tl | Tagalog (Filipino) | NotoSans-Medium.ttf | Nein | Nein |
| sw | Suaheli | NotoSans-Medium.ttf | Nein | Nein |
| hu | Ungarisch | NotoSans-Medium.ttf | Nein | Nein |
| cs | Tschechisch | NotoSans-Medium.ttf | Nein | Nein |
| sk | Slowakisch | NotoSans-Medium.ttf | Nein | Nein |
| ro | Rumänisch | NotoSans-Medium.ttf | Nein | Nein |
| bg | Bulgarisch | NotoSans-Medium.ttf | Nein | Nein |
| sr | Serbisch (Kyrillisch) | NotoSans-Medium.ttf | Nein | Nein |
| hr | Kroatisch | NotoSans-Medium.ttf | Nein | Nein |
| sl | Slowenisch | NotoSans-Medium.ttf | Nein | Nein |
| uk | Ukrainisch | NotoSans-Medium.ttf | Nein | Nein |
| my | Birmanisch (Myanmar) | NotoSansMyanmar-Medium.ttf | Nein | Nein |
| ta | Tamil | NotoSansTamil-Medium.ttf | Nein | Nein |
| et | Estnisch | NotoSans-Medium.ttf | Nein | Nein |
| pcm | Nigerianisches Pidgin | NotoSans-Medium.ttf | Nein | Nein |
| te | Telugu | NotoSans-Medium.ttf | Nein | Nein |
| ml | Malayalam | NotoSans-Medium.ttf | Nein | Nein |
| kn | Kannada | NotoSans-Medium.ttf | Nein | Nein |
| km | Khmer | NotoSansKhmer-Medium.ttf | Nein | Nein |

## Vorübergehend nicht unterstützte Sprachen

| Sprachcode | Sprachname | Status | Grund |
| --- | --- | --- | --- |
| mni | Manipuri (Meitei Mayek) | Vorübergehend nicht unterstützt | Aktuelle Modellbereitstellungen erzeugen keine zuverlässig gültige Ausgabe in Meitei Mayek. Es ist ausgeschlossen von `all` Übersetzungen und explizite Anfragen schlagen fehl, bevor ein Modellaufruf erfolgt. Die Unterstützung wird nach künftigen Modellaktualisierungen neu bewertet und wiederhergestellt, sobald die Übersetzungsqualität die Prüfungen besteht. |

## Validierung der Schriftqualität

Einige Sprachen verwenden Schriftsysteme, die von Modellen nicht zuverlässig erzeugt werden. Ein schwaches Modell kann den englischen Ausgangstext unverändert lassen, die Zielsprache mit lateinischen Buchstaben umschreiben oder auf ein anderes Schriftsystem zurückgreifen. Damit solche Ausgaben nicht als erfolgreiche Übersetzung gespeichert werden, kann eine Sprache eine `script_quality` Richtlinie in `src/co_op_translator/fonts/font_language_mappings.yml`:

```yaml
mni:
  name: "Manipuri (Meitei Mayek)"
  font: "NotoSansMeeteiMayek-Medium.ttf"
  script_quality:
    required_blocks: ["ABC0-ABFF", "AAE0-AAFF"]   # Meetei Mayek + Extensions
    forbidden_blocks: ["0980-09FF"]               # Bengali script
    min_required_share: 0.6
    max_forbidden_share: 0.02
```

Nach der Übersetzung jedes Abschnitts werden Code-Spannen, Platzhalter, URLs, Linkziele und HTML-Tags entfernt und die verbleibenden Buchstaben nach Unicode-Block klassifiziert. Der Abschnitt wird abgelehnt, wenn weniger als `min_required_share` der Buchstaben in `required_blocks`liegen oder mehr als `max_forbidden_share` in `forbidden_blocks`liegen. Lateinische Buchstaben sind bis zum verbleibenden Anteil zulässig, damit Produktnamen, Bezeichner und Akronyme in lateinischer Schrift erhalten bleiben können. Abschnitte mit weniger als `min_letters` Buchstaben (standardmäßig 20) werden nicht bewertet.

Ein abgelehnter Abschnitt wird einmal mit derselben Eingabeaufforderung erneut versucht. Wenn auch der erneute Versuch fehlschlägt, schlägt die Datei mit einem `script_quality` Fehler fehl, statt geschrieben zu werden, und das `block_retry` Übersetzungsereignis enthält die gemessenen Anteile. Auf Agent-Framework-Aufträge wird dieselbe Prüfung in `finish_markdown_agent_translation` angewendet; sie lösen einen `ValueError` aus, der die fehlgeschlagenen Abschnitte nennt.

Sprachen ohne einen `script_quality` Block sind nicht betroffen.

## Eine Sprache hinzufügen

So fügen Sie Unterstützung für eine neue Sprache hinzu:

1. Fügen Sie den Sprachcode und den Anzeigenamen zu den Sprachdienstprogrammen hinzu.
2. Fügen Sie eine Schriftart hinzu oder ordnen Sie eine zu in `src/co_op_translator/fonts/font_language_mappings.yml`.
3. Testen Sie die Markdown- und Bildübersetzungsausgabe.
4. Öffnen Sie einen Pull Request mit der Zuordnung und den Validierungshinweisen.
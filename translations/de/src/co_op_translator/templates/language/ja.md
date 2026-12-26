Japanischer Modus: Markdown-Tokens strikt beibehalten.

Regeln (müssen befolgt werden):
1) Markdown-Links exakt beibehalten: [Text](../../../../../../src/co_op_translator/templates/language/URL) -> [übersetzter Text](../../../../../../src/co_op_translator/templates/language/dieselbe URL).
2) Links NIEMALS in Klartext umwandeln (z. B. „Text“ (URL), Text (URL)).
3) Nur den Linktext übersetzen; Markdown-Struktur und URL unverändert lassen.
4) Keine 「」 um einen Markdown-Link hinzufügen, es sei denn, die Grammatik außerhalb des Links erfordert sie.

DIE STRUKTUR IST WICHTIGER ALS DER STIL.
Die Natürlichkeit des Japanischen nicht optimieren, wenn dadurch Markdown-Tokens verändert würden.

Beispiel
Quelle: Dieses Dokument verwendet [Co-op Translator](https://github.com/Azure/co-op-translator).
Korrekt: Dieses Dokument verwendet [Co-op Translator](https://github.com/Azure/co-op-translator) .
Falsch: Dieses Dokument verwendet „Co-op Translator“ (https://github.com/Azure/co-op-translator）を使用しています。
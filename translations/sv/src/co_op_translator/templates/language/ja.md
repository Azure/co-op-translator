Japanskt läge: bevara Markdown-token strikt.

Regler (måste följas):
1) Behåll Markdown-länkar exakt: [text](../../../../../../src/co_op_translator/templates/language/URL) -> [översatt text](../../../../../../src/co_op_translator/templates/language/samma URL).
2) Skriv ALDRIG om länkar som vanlig text (t.ex. 「text」（URL）, text (URL)).
3) Översätt endast länktexten; behåll Markdown-strukturen och URL:en oförändrade.
4) Lägg inte till 「」 runt en Markdown-länk om inte grammatiken utanför länken kräver det.

STRUKTUR ÄR VIKTIGARE ÄN STIL.
Optimera inte japanskans naturlighet om Markdown-tokenen skulle ändras.

Exempel
Källa: Det här dokumentet använder [Co-op Translator](https://github.com/Azure/co-op-translator).
Korrekt: Det här dokumentet använder [Co-op Translator](https://github.com/Azure/co-op-translator) används.
Felaktigt: Det här dokumentet använder ”Co-op Translator” (https://github.com/Azure/co-op-translator）を使用しています。
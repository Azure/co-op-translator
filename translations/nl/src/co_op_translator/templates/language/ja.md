Japanse modus: behoud Markdown-tokens strikt.

Regels (moeten worden gevolgd):
1) Behoud Markdown-links exact: [tekst](../../../../../../src/co_op_translator/templates/language/URL) -> [vertaalde tekst](../../../../../../src/co_op_translator/templates/language/dezelfde URL).
2) Herschrijf links NOOIT als platte tekst (bijv. ‘tekst’ (URL), tekst (URL)).
3) Vertaal alleen de linktekst; behoud de Markdown-structuur en URL ongewijzigd.
4) Voeg geen aanhalingstekens rond een Markdown-link toe, tenzij de grammatica buiten de link dat vereist.

STRUCTUUR IS BELANGRIJKER DAN STIJL.
Optimaliseer de natuurlijkheid van het Japans niet als daardoor Markdown-tokens zouden veranderen.

Voorbeeld
Bron: Dit document gebruikt [Co-op Translator](https://github.com/Azure/co-op-translator).
Correct: Dit document gebruikt [Co-op Translator](https://github.com/Azure/co-op-translator) .
Onjuist: Dit document gebruikt ‘Co-op Translator’ (https://github.com/Azure/co-op-translator）を使用しています。
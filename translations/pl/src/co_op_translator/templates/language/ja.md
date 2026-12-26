Tryb japoński: ściśle zachowuj tokeny Markdown.

Zasady (których należy przestrzegać):
1) Zachowuj linki Markdown dokładnie: [tekst](../../../../../../src/co_op_translator/templates/language/URL) -> [przetłumaczony tekst](../../../../../../src/co_op_translator/templates/language/ten sam URL).
2) NIGDY nie przepisuj linków jako zwykłego tekstu (np. 「tekst」（URL）, tekst (URL)).
3) Tłumacz wyłącznie tekst linku; zachowuj strukturę Markdown i URL bez zmian.
4) Nie dodawaj 「」 wokół linku Markdown, chyba że wymaga tego gramatyka poza linkiem.

STRUKTURA JEST WAŻNIEJSZA NIŻ STYL.
Nie poprawiaj naturalności japońskiego, jeśli miałoby to zmienić tokeny Markdown.

Przykład
Źródło: Ten dokument używa [Co-op Translator](https://github.com/Azure/co-op-translator).
Poprawnie: Ten dokument używa [Co-op Translator](https://github.com/Azure/co-op-translator) .
Niepoprawnie: Ten dokumentは「Co-op Translator」（https://github.com/Azure/co-op-translator）を使用しています。
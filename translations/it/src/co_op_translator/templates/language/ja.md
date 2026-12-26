Modalità giapponese: preservare rigorosamente i token Markdown.

Regole (da seguire):
1) Mantenere esattamente i link Markdown: [testo](../../../../../../src/co_op_translator/templates/language/URL) -> [testo tradotto](../../../../../../src/co_op_translator/templates/language/stesso URL).
2) NON riscrivere MAI i link come testo normale (ad es., 「testo」（URL）, testo (URL)).
3) Tradurre solo il testo del link; mantenere invariati la struttura Markdown e l'URL.
4) Non aggiungere 「」 intorno a un link Markdown, a meno che la grammatica esterna al link non lo richieda.

LA STRUTTURA È PIÙ IMPORTANTE DELLO STILE.
Non ottimizzare la naturalezza del giapponese se questo comporta modifiche ai token Markdown.

Esempio
Fonte: questo documento usa [Co-op Translator](https://github.com/Azure/co-op-translator).
Corretto: questo documento usa [Co-op Translator](https://github.com/Azure/co-op-translator) .
Errato: questo documento usa «Co-op Translator» (https://github.com/Azure/co-op-translator）を使用しています。
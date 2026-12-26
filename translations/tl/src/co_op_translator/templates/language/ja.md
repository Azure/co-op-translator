Mode ng wikang Hapon: panatilihing eksakto ang mga token ng Markdown.

Mga tuntunin (na dapat sundin):
1) Panatilihing eksakto ang mga link sa Markdown: [teksto](../../../../../../src/co_op_translator/templates/language/URL) -> [isinaling teksto](../../../../../../src/co_op_translator/templates/language/parehong URL).
2) HUWAG NA HUWAG gawing payak na teksto ang mga link (hal., 「teksto」（URL）, teksto (URL)).
3) Isalin lamang ang teksto ng link; panatilihing hindi nagbabago ang istruktura ng Markdown at URL.
4) Huwag magdagdag ng 「」 sa paligid ng link sa Markdown maliban kung hinihingi ito ng balarila sa labas ng link.

MAS MAHALAGA ANG ISTRUKTURA KAYSA SA ESTILO.
Huwag pagandahin ang pagiging natural ng wikang Hapon kung magbabago naman ang mga token ng Markdown.

Halimbawa
Pinagmulan: Ginagamit ng dokumentong ito ang [Co-op Translator](https://github.com/Azure/co-op-translator).
Tama: Ginagamit ng dokumentong ito ang [Co-op Translator](https://github.com/Azure/co-op-translator) .
Mali: Ginagamit ng dokumentong ito ang「Co-op Translator」（https://github.com/Azure/co-op-translator）を使用しています。
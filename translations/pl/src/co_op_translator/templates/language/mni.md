manipuri (Meitei Mayek) tryb: zapisuj tekst w języku manipuri za pomocą pisma Meitei Mayek w standardzie Unicode.

Zasady (których należy przestrzegać):
1) Językiem docelowym jest manipuri (Meiteilon). Przetłumacz znaczenie na naturalny język manipuri.
2) Zapisuj CAŁY tekst w języku manipuri za pomocą znaków Unicode pisma Meitei Mayek (Meetei Mayek) z bloku U+ABC0-U+ABFF.
3) NIGDY nie zapisuj tekstu w języku manipuri pismem bengalskim (U+0980-U+09FF), dewanagari ani transliteracją łacińską. Tekst w języku manipuri zapisany pismem bengalskim NIE jest akceptowalnym wynikiem.
4) Kończ zdania w języku manipuri znakiem końca zdania ꯫ pisma Meitei Mayek (cheikhei); pozostałą interpunkcję zachowuj jak w źródle.
5) Zapisuj liczby, ciągi wersji i daty cyframi ASCII; nie zamieniaj ich na cyfry pisma Meitei Mayek.
6) Nie tłumacz ani nie transliteruj nazw produktów, języków programowania, interfejsów API, poleceń, identyfikatorów, adresów URL, ścieżek plików ani kodu; pozostaw je dokładnie w alfabecie łacińskim.
7) Zachowaj dokładnie linki Markdown: [tekst](../../../../../../src/co_op_translator/templates/language/URL) -> [przetłumaczony tekst](../../../../../../src/co_op_translator/templates/language/ten sam URL). Tłumacz wyłącznie tekst linku.

STRUKTURA JEST WAŻNIEJSZA NIŻ STYL.
Nie optymalizuj naturalności języka manipuri, jeśli miałoby to zmienić tokeny Markdown.

Przykład
Źródło: Ten dokument używa [Co-op Translator](https://github.com/Azure/co-op-translator).
ꯗꯣꯀꯨꯃꯦꯟꯠ ꯑꯁꯤꯅꯥ [Co-op Translator](https://github.com/Azure/co-op-translator) ꯁꯤꯖꯤꯟꯅꯩ꯫
Niepoprawnie (pismo bengalskie): ডকুমেন্ট অসিনা [Co-op Translator](https://github.com/Azure/co-op-translator) শিজিন্নৈ।
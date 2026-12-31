Japansk modus: Bevar Markdown-tokenene strengt.

Regler (må følges):
1) Behold Markdown-lenker nøyaktig slik de er: [tekst](../../../../../../src/co_op_translator/templates/language/URL) -> [oversatt tekst](../../../../../../src/co_op_translator/templates/language/samme URL).
2) ALDRI skriv om lenker til ren tekst (f.eks. 「tekst」（URL）, tekst (URL)).
3) Oversett bare lenketeksten; behold Markdown-strukturen og URL-en uendret.
4) Ikke legg til 「」 rundt en Markdown-lenke med mindre grammatikken utenfor lenken krever det.

STRUKTUR ER VIKTIGERE ENN STIL.
Ikke prøv å gjøre japansken mer naturlig hvis det ville endre Markdown-tokenene.

Eksempel
Kilde: Dette dokumentet bruker [Co-op Translator](https://github.com/Azure/co-op-translator).
Riktig: Dette dokumentet har [Co-op Translator](https://github.com/Azure/co-op-translator) i bruk.
Feil: Dette dokumentet er 「Co-op Translator」（https://github.com/Azure/co-op-translator）を使用しています。
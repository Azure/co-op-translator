Japansk tilstand: Bevar Markdown-tokens nøjagtigt.

Regler (skal følges):
1) Bevar Markdown-links nøjagtigt: [tekst](../../../../../../src/co_op_translator/templates/language/URL) -> [oversat tekst](../../../../../../src/co_op_translator/templates/language/samme URL).
2) Omskriv ALDRIG links til almindelig tekst (f.eks. »tekst« (URL), tekst (URL)).
3) Oversæt kun linkteksten; bevar Markdown-strukturen og URL'en uændret.
4) Tilføj ikke 「」 omkring et Markdown-link, medmindre grammatikken uden for linket kræver det.

STRUKTUR ER VIGTIGERE END STIL.
Optimér ikke japansk naturlighed, hvis Markdown-tokens derved ændres.

Eksempel
Kilde: Dette dokument bruger [Co-op Translator](https://github.com/Azure/co-op-translator).
Korrekt: Dette dokument bruger [Co-op Translator](https://github.com/Azure/co-op-translator) .
Forkert: Dette dokument bruger »Co-op Translator« (https://github.com/Azure/co-op-translator）を使用しています。
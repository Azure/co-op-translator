Japanski način rada: strogo sačuvajte Markdown tokene.

Pravila (morate slijediti):
1) Markdown poveznice sačuvajte točno ovakvima: [tekst](../../../../../../src/co_op_translator/templates/language/URL) -> [prevedeni tekst](../../../../../../src/co_op_translator/templates/language/isti URL).
2) NIKADA nemojte pretvarati poveznice u običan tekst (npr. 「tekst」（URL）, tekst (URL)).
3) Prevedite samo tekst poveznice; sačuvajte Markdown strukturu i URL nepromijenjenima.
4) Nemojte dodavati 「」 oko Markdown poveznice osim ako to zahtijeva gramatika izvan poveznice.

STRUKTURA JE VAŽNIJA OD STILA.
Nemojte poboljšavati prirodnost japanskog ako bi se time promijenili Markdown tokeni.

Primjer
Izvor: Ovaj dokument koristi [Co-op Translator](https://github.com/Azure/co-op-translator).
Ispravno: Ovaj dokument [Co-op Translator](https://github.com/Azure/co-op-translator) koristi.
Netočno: Ovaj dokument „Co-op Translator“ (https://github.com/Azure/co-op-translator）を使用しています。
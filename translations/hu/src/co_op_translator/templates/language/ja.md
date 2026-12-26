Japán mód: a Markdown-tokeneket szigorúan meg kell őrizni.

Szabályok (betartandók):
1) A Markdown-hivatkozásokat pontosan így kell megőrizni: [szöveg](../../../../../../src/co_op_translator/templates/language/URL) -> [lefordított szöveg](../../../../../../src/co_op_translator/templates/language/ugyanaz az URL).
2) Soha ne írd át a hivatkozásokat egyszerű szöveggé (pl. „szöveg” (URL), szöveg (URL)).
3) Csak a hivatkozás szövegét fordítsd le; a Markdown-struktúrát és az URL-t hagyd változatlanul.
4) Ne tegyél 「」 jeleket egy Markdown-hivatkozás köré, kivéve, ha a hivatkozáson kívüli nyelvtan ezt megköveteli.

A STRUKTÚRA FONTOSABB A STÍLUSNÁL.
Ne optimalizáld a japán nyelv természetességét, ha emiatt megváltoznának a Markdown-tokenek.

Példa
Forrás: E dokumentum a következő eszközt használja: [Co-op Translator](https://github.com/Azure/co-op-translator).
Helyes: E dokumentum a [Co-op Translator](https://github.com/Azure/co-op-translator) programot használja.
Helytelen: E dokumentum a „Co-op Translator” (https://github.com/Azure/co-op-translator）を使用しています。
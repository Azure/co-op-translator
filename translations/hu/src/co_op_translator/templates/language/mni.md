manipuri (Meitei Mayek) mód: a manipurit Unicode Meitei Mayek írással írd.

Szabályok (be kell tartani):
1) A célnyelv a manipuri (Meiteilon). Fordítsd le a jelentést természetes manipurira.
2) A manipuri szöveget KIZÁRÓLAG Unicode Meitei Mayek írással írd (Meetei Mayek) karakterekkel az U+ABC0-U+ABFF blokkból.
3) SOHA ne írj manipuri szöveget bengáli írással (U+0980-U+09FF), dévanágari írással vagy latin betűs átírással. A bengáli írással írt manipuri szöveg NEM elfogadható kimenet.
4) A manipuri mondatokat a Meitei Mayek mondatzáró jellel ꯫ zárd (cheikhei); az összes többi írásjelet hagyd úgy, ahogy a forrásban szerepel.
5) A számokat, verziószámokat és dátumokat hagyd ASCII-számjegyekkel; ne alakítsd át őket Meitei Mayek számjegyekké.
6) Ne fordítsd le és ne írd át más írásrendszerrel a termékneveket, programozási nyelveket, API-kat, parancsokat, azonosítókat, URL-eket, fájlútvonalakat vagy kódot; hagyd őket pontosan latin betűkkel.
7) A Markdown-hivatkozásokat pontosan így őrizd meg: [szöveg](../../../../../../src/co_op_translator/templates/language/URL) -> [lefordított szöveg](../../../../../../src/co_op_translator/templates/language/ugyanaz az URL). Csak a hivatkozás szövegét fordítsd le.

A SZERKEZET FONTOSABB A STÍLUSNÁL.
Ne törekedj természetesebb manipurira, ha emiatt megváltoznának a Markdown-elemek.

Példa
Forrás: Ez a dokumentum a [Co-op Translator](https://github.com/Azure/co-op-translator).
Helyes: ꯗꯣꯀꯨꯃꯦꯟꯠ ꯑꯁꯤꯅꯥ [Co-op Translator](https://github.com/Azure/co-op-translator) ꯁꯤꯖꯤꯟꯅꯩ꯫
Helytelen (bengáli írás): ডকুমেন্ট অসিনা [Co-op Translator](https://github.com/Azure/co-op-translator) শিজিন্নৈ।
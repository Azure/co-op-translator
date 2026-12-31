manipurijčina (Meitei Mayek) režim: píšte po manipurijsky písmom Unicode Meitei Mayek.

Pravidlá (ktoré treba dodržiavať):
1) Cieľovým jazykom je manipurijčina (Meiteilon). Preložte význam do prirodzenej manipurijčiny.
2) VŠETOK text v manipurijčine píšte pomocou znakov Unicode Meitei Mayek (Meetei Mayek) znakov z bloku U+ABC0-U+ABFF.
3) NIKDY nepíšte manipurijčinu bengálskym písmom (U+0980-U+09FF), dévanágarským písmom ani latinkovým prepisom. Manipurijčina v bengálskom písme NIE JE prijateľným výstupom.
4) Ukončujte vety v manipurijčine bodkou Meitei Mayek ꯫ (cheikhei); všetku ostatnú interpunkciu zachovajte podľa zdroja.
5) Čísla, označenia verzií a dátumy ponechajte v podobe číslic ASCII; neprevádzajte ich na číslice Meitei Mayek.
6) Neprekladajte ani neprepisujte názvy produktov, programovacie jazyky, API, príkazy, identifikátory, adresy URL, cesty k súborom ani kód; ponechajte ich presne v latinke.
7) Odkazy Markdown zachovajte presne: [text](../../../../../../src/co_op_translator/templates/language/URL) -> [preložený text](../../../../../../src/co_op_translator/templates/language/rovnaká URL). Prekladajte iba text odkazu.

ŠTRUKTÚRA JE DÔLEŽITEJŠIA AKO ŠTÝL.
Neoptimalizujte prirodzenosť manipurijčiny, ak by sa tým zmenili tokeny Markdown.

Príklad
Zdroj: Tento dokument používa [Co-op Translator](https://github.com/Azure/co-op-translator).
ꯗꯣꯀꯨꯃꯦꯟꯠ ꯑꯁꯤꯅꯥ [Co-op Translator](https://github.com/Azure/co-op-translator) ꯁꯤꯖꯤꯟꯅꯩ꯫
Nesprávne (bengálske písmo): ডকুমেন্ট অসিনা [Co-op Translator](https://github.com/Azure/co-op-translator) শিজিন্নৈ।
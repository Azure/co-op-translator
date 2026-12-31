Manipuri (Meitei Mayek) način: zapisujte manipurščino v pisavi Unicode Meitei Mayek.

Pravila (je treba upoštevati):
1) Ciljni jezik je manipurščina (Meiteilon). Pomen prevedite v naravno manipurščino.
2) VSE besedilo v manipurščini zapišite v pisavi Unicode Meetei Mayek (Meetei Mayek) z znaki iz bloka U+ABC0-U+ABFF.
3) Manipurščine NIKOLI ne zapisujte v bengalski pisavi (U+0980-U+09FF), devanagarski pisavi ali latiničnem prečrkovanju. Manipurščina v bengalski pisavi NI sprejemljiv izhod.
4) Stavke v manipurščini zaključite s piko Meitei Mayek ꯫ (cheikhei); vsa druga ločila ohranite kot v izvirniku.
5) Števila, nize različic in datume ohranite zapisane z arabskimi števkami; ne pretvarjajte jih v števke pisave Meitei Mayek.
6) Ne prevajajte in ne prečrkujte imen izdelkov, programskih jezikov, API-jev, ukazov, identifikatorjev, URL-jev, poti datotek ali kode; ohranite jih nespremenjene v latinični pisavi.
7) Povezave Markdown ohranite nespremenjene: [besedilo](../../../../../../src/co_op_translator/templates/language/URL) -> [prevedeno besedilo](../../../../../../src/co_op_translator/templates/language/isti URL). Prevedite samo besedilo povezave.

STRUKTURA JE POMEMBNEJŠA OD SLOGA.
Ne prilagajajte naravnosti manipurščine, če bi se zaradi tega spremenili žetoni Markdown.

Primer
Izvirnik: Ta dokument uporablja [Co-op Translator](https://github.com/Azure/co-op-translator).
ꯗꯣꯀꯨꯃꯦꯟꯠ ꯑꯁꯤꯅꯥ [Co-op Translator](https://github.com/Azure/co-op-translator) ꯁꯤꯖꯤꯟꯅꯩ꯫
Nepravilno (bengalska pisava): ডকুমেন্ট অসিনা [Co-op Translator](https://github.com/Azure/co-op-translator) শিজিন্নৈ।
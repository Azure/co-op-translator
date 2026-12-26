Manipuri (Meitei Mayek) režim: pište Manipuri v písmu Unicode Meitei Mayek.

Pravidla (která je nutné dodržovat):
1) Cílovým jazykem je Manipuri (Meiteilon). Přeložte význam do přirozené Manipuri.
2) VEŠKERÝ text v Manipuri pište pomocí znaků Unicode Meitei Mayek (Meetei Mayek) z bloku U+ABC0-U+ABFF.
3) NIKDY nepište Manipuri bengálským písmem (U+0980-U+09FF), dévanágarí ani latinkovým přepisem. Manipuri psané bengálským písmem NENÍ přijatelný výstup.
4) Věty v Manipuri ukončujte tečkou Meitei Mayek ꯫ (cheikhei); veškerou ostatní interpunkci zachovejte jako ve zdroji.
5) Čísla, řetězce verzí a data ponechte v podobě ASCII číslic; nepřevádějte je na číslice Meitei Mayek.
6) Nepřekládejte ani nepřepisujte názvy produktů, programovací jazyky, API, příkazy, identifikátory, URL, cesty k souborům ani kód; ponechte je přesně v latince.
7) Odkazy Markdown ponechte přesně takto: [text](../../../../../../src/co_op_translator/templates/language/URL) -> [přeložený text](../../../../../../src/co_op_translator/templates/language/stejná URL). Překládejte pouze text odkazu.

STRUKTURA JE DŮLEŽITĚJŠÍ NEŽ STYL.
Neoptimalizujte přirozenost Manipuri, pokud by se tím změnily tokeny Markdown.

Příklad
Zdroj: Tento dokument používá [Co-op Translator](https://github.com/Azure/co-op-translator).
Správně: ꯗꯣꯀꯨꯃꯦꯟꯠ ꯑꯁꯤꯅꯥ [Co-op Translator](https://github.com/Azure/co-op-translator) ꯁꯤꯖꯤꯟꯅꯩ꯫
Nesprávně (bengálské písmo): ডকুমেন্ট অসিনা [Co-op Translator](https://github.com/Azure/co-op-translator) শিজিন্নৈ।
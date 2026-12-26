# Toetatud keeled

Co-op Translator toetab teksti, märkmike ja piltide tõlke väljundites järgmisi keelekoode.

Uue keele lisamiseks uuendage keele- ja fondiseoseid failis `src/co_op_translator/fonts/` ning testige keelt enne tõmbepäringu avamist.

| Keelekood | Keele nimi | Font | Paremalt vasakule kirjutamise tugi | Teadaolevad probleemid |
| --- | --- | --- | --- | --- |
| en | inglise keel | NotoSans-Medium.ttf | Ei | Ei |
| fr | prantsuse keel | NotoSans-Medium.ttf | Ei | Ei |
| es | hispaania keel | NotoSans-Medium.ttf | Ei | Ei |
| de | saksa keel | NotoSans-Medium.ttf | Ei | Ei |
| ru | vene keel | NotoSans-Medium.ttf | Ei | Ei |
| ar | araabia keel | NotoSansArabic-Medium.ttf | Jah | Ei |
| fa | pärsia keel (farsi) | NotoSansArabic-Medium.ttf | Jah | Ei |
| ur | urdu keel | NotoSansArabic-Medium.ttf | Jah | Ei |
| zh-CN | hiina keel (lihtsustatud) | NotoSansCJK-Medium.ttc | Ei | Ei |
| zh-MO | hiina keel (traditsiooniline, Macau) | NotoSansCJK-Medium.ttc | Ei | Ei |
| zh-HK | hiina keel (traditsiooniline, Hongkong) | NotoSansCJK-Medium.ttc | Ei | Ei |
| zh-TW | hiina keel (traditsiooniline, Taiwan) | NotoSansCJK-Medium.ttc | Ei | Ei |
| ja | jaapani keel | NotoSansCJK-Medium.ttc | Ei | Ei |
| ko | korea keel | NotoSansCJK-Medium.ttc | Ei | Ei |
| hi | hindi keel | NotoSansDevanagari-Medium.ttf | Ei | Ei |
| bn | bengali keel | NotoSansBengali-Medium.ttf | Ei | Ei |
| mr | marathi keel | NotoSansDevanagari-Medium.ttf | Ei | Ei |
| ne | nepali keel | NotoSansDevanagari-Medium.ttf | Ei | Ei |
| pa | pandžabi keel (gurmukhi kiri) | NotoSansGurmukhi-Medium.ttf | Ei | Ei |
| pt-PT | portugali keel (Portugal) | NotoSans-Medium.ttf | Ei | Ei |
| pt-BR | portugali keel (Brasiilia) | NotoSans-Medium.ttf | Ei | Ei |
| it | itaalia keel | NotoSans-Medium.ttf | Ei | Ei |
| lt | leedu keel | NotoSans-Medium.ttf | Ei | Ei |
| pl | poola keel | NotoSans-Medium.ttf | Ei | Ei |
| tr | türgi keel | NotoSans-Medium.ttf | Ei | Ei |
| el | kreeka keel | NotoSans-Medium.ttf | Ei | Ei |
| th | tai keel | NotoSansThai-Medium.ttf | Ei | Ei |
| sv | rootsi keel | NotoSans-Medium.ttf | Ei | Ei |
| da | taani keel | NotoSans-Medium.ttf | Ei | Ei |
| no | norra keel | NotoSans-Medium.ttf | Ei | Ei |
| fi | soome keel | NotoSans-Medium.ttf | Ei | Ei |
| nl | hollandi keel | NotoSans-Medium.ttf | Ei | Ei |
| he | heebrea keel | NotoSansHebrew-Medium.ttf | Jah | Ei |
| vi | vietnami keel | NotoSans-Medium.ttf | Ei | Ei |
| id | indoneesia keel | NotoSans-Medium.ttf | Ei | Ei |
| ms | malai keel | NotoSans-Medium.ttf | Ei | Ei |
| tl | tagalogi keel (filipino keel) | NotoSans-Medium.ttf | Ei | Ei |
| sw | suahiili keel | NotoSans-Medium.ttf | Ei | Ei |
| hu | ungari keel | NotoSans-Medium.ttf | Ei | Ei |
| cs | tšehhi keel | NotoSans-Medium.ttf | Ei | Ei |
| sk | slovaki keel | NotoSans-Medium.ttf | Ei | Ei |
| ro | rumeenia keel | NotoSans-Medium.ttf | Ei | Ei |
| bg | bulgaaria keel | NotoSans-Medium.ttf | Ei | Ei |
| sr | serbia keel (kirillitsa) | NotoSans-Medium.ttf | Ei | Ei |
| hr | horvaadi keel | NotoSans-Medium.ttf | Ei | Ei |
| sl | sloveeni keel | NotoSans-Medium.ttf | Ei | Ei |
| uk | ukraina keel | NotoSans-Medium.ttf | Ei | Ei |
| my | birma keel (birma kiri) | NotoSansMyanmar-Medium.ttf | Ei | Ei |
| ta | tamili keel | NotoSansTamil-Medium.ttf | Ei | Ei |
| et | eesti keel | NotoSans-Medium.ttf | Ei | Ei |
| pcm | Nigeeria pidžini keel | NotoSans-Medium.ttf | Ei | Ei |
| te | telugu keel | NotoSans-Medium.ttf | Ei | Ei |
| ml | malajalami keel | NotoSans-Medium.ttf | Ei | Ei |
| kn | kannada keel | NotoSans-Medium.ttf | Ei | Ei |
| km | khmeeri keel | NotoSansKhmer-Medium.ttf | Ei | Ei |

## Ajutiselt toetamata keeled

| Keelekood | Keele nimi | Olek | Põhjus |
| --- | --- | --- | --- |
| mni | manipuri keel (meitei mayeki kiri) | Ajutiselt toetamata | Praegused mudelijuurutused ei väljasta meitei mayeki kirjas teksti piisavalt usaldusväärselt. See keel on välja jäetud `all` tõlgetest ja selgesõnalised päringud tõrjutakse tagasi enne mudeli poole pöördumist. Tuge hinnatakse pärast tulevasi mudeliuuendusi uuesti ning see taastatakse, kui tõlkekvaliteedi kontrollid läbivad. |

## Kirja kvaliteedi valideerimine

Mõnes keeles kasutatakse kirjasüsteeme, mida mudelid ei loo usaldusväärselt. Nõrk mudel võib jätta ingliskeelse lähteteksti muutmata, translitereerida sihtkeele ladina tähtedega või kasutada mõnda muud kirja. Et sellist väljundit ei salvestataks õnnestunud tõlkena, saab keele jaoks määrata `script_quality` poliitika failis `src/co_op_translator/fonts/font_language_mappings.yml`:

```yaml
mni:
  name: "Manipuri (Meitei Mayek)"
  font: "NotoSansMeeteiMayek-Medium.ttf"
  script_quality:
    required_blocks: ["ABC0-ABFF", "AAE0-AAFF"]   # Meetei Mayek + Extensions
    forbidden_blocks: ["0980-09FF"]               # Bengali script
    min_required_share: 0.6
    max_forbidden_share: 0.02
```

Pärast iga tekstiosa tõlkimist eemaldatakse koodilõigud, kohatäitjad, URL-id, linkide sihtkohad ja HTML-sildid ning ülejäänud tähed liigitatakse Unicode'i ploki järgi. Tekstiosa lükatakse tagasi, kui vähem kui `min_required_share` tähtedest jääb määratud kirja plokki `required_blocks`või kui rohkem kui `max_forbidden_share` tähtedest jääb `forbidden_blocks`plokki. Ladina tähti lubatakse ülejäänud osas, et tootenimed, identifikaatorid ja akronüümid saaksid jääda ladina kirja. Tekstilõike, milles on vähem kui `min_letters` tähte (vaikimisi 20) ei hinnata.

Tagasi lükatud tekstiosa proovitakse sama viiba abil veel kord tõlkida. Kui ka korduskatse ebaõnnestub, nurjub fail veaga `script_quality` selle asemel, et see salvestataks, ning `block_retry` tõlkesündmus sisaldab mõõdetud osakaale. Agent Frameworki tööde puhul tehakse sama kontroll `finish_markdown_agent_translation` ja väljastatakse viga `ValueError` mis nimetab nurjunud tekstiosad.

Keeled, millel puudub `script_quality` plokk, ei ole mõjutatud.

## Keele lisamine

Uue keele toe lisamiseks tehke järgmist:

1. Lisage keelekood ja kuvatav nimi keeleutiliitidesse.
2. Lisage font või määrake sellele vastendus failis `src/co_op_translator/fonts/font_language_mappings.yml`.
3. Testige Markdowni ja piltide tõlke väljundit.
4. Avage tõmbepäring, lisades vastenduse ja valideerimise märkused.
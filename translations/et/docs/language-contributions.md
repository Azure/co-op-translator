# Keeletäiustustesse panustamine

Sinu keeleoskus aitab Co-op Translatorit täiustada. Alusta näite, soovitatud paranduse ja selgitusega, kasutades [tõlke tagasiside vormi](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml). Koodi kirjutada ega mudeli käivitamise eest maksta pole vaja.

## Raportist ühise täiustuseni

1. Kaastööline esitab lähteteksti katkendi, selle tõlke ja konteksti.
2. Keeleülevaataja kontrollib tähendust ja loomulikkust ning seda, kas soovitus sõltub kindlast piirkonnasättest või kursusest.
3. Hooldaja otsustab, kas parandus peaks kuuluma lähtematerjali kursusesse, ühisesse keelejuhisesse, terminikonfiguratsiooni või tõlkekoodi.
4. Ühise reegli puhul võrdleb hooldaja väljundeid enne muudatust ja pärast seda nii rapordis toodud näite kui ka mitteseotud näidete põhjal. Kaastöölised saavad väljundeid üle vaadata, ilma et peaksid tööriista ise käivitama.
5. Tulemuseks olev PR viitab raportile ja tänab inimesi, kes näiteid esitasid ja neid üle vaatasid. Juurutamine või tõlgete uuesti genereerimine neid kasutavates hoidlates on eraldi samm.

Raport ei muuda automaatselt viipasid ega genereeri kursuste tõlkeid uuesti. Kursusepõhised parandused tuleks hoida seotuna kursuse hoidlaga. Ära eelda, et käsitsi tehtud muudatus jääb hilisema uuesti tõlkimise järel alles; kontrolli vastava töövoo käitumist.

## Olemasolev näide: jaapanikeelsed Markdowni lingid

Jaapani [juhisefail annab mudelile juhise](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/templates/language/ja.md) tõlkida lingi tekst, säilitades samal ajal Markdowni süntaksi ja lingi sihtkoha. Näiteks selliselt kirjutatud link `[text](../../../docs/URL)` ei tohi muutuda kujule `「text」（URL）`.

See on konkreetne näide keelereeglist, mida illustreerivad õiged ja valed väljundid. See ei tõenda, et viibajuhised üksi tagavad korrektse Markdowni.

Markdowni [viipade koostaja](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/utils/markdown/prompts.py) laeb juhised `templates/language/<language_code>.md` kasutades väiketähtedeks teisendatud ja tühikutest puhastatud keelekoodi. Kui faili pole, kasutab see ühiseid juhiseid. See kirjeldab Markdowni viipade rada; ära eelda, et iga pildi- või muu tõlkerada kasutab samu juhiseid.

Samuti [viipade testid](https://github.com/Azure/co-op-translator/blob/main/tests/co_op_translator/utils/markdown/test_prompts.py) kontrollivad, et jaapanikeelsed juhised oleksid kaasatud. See kontrollib viiba koostamist, mitte tõlke kvaliteeti.

## Mis kuulub keelereegli alla?

Paku välja kitsas ja korratav parandus koos lähteteksti näite, eeldatava käitumise ja vastunäitega, mille puhul reegel ei tohi kehtida. Säilita tähendus, kohatäitjad, kood, URL-id ja dokumendi struktuur. Ära muuda ühe inimese stiilieelistust või ühe kursuse terminoloogiat universaalseks reegliks.

Praegune [sõnastiku teostus](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/glossary.py) kaitseb termineid tõlkimise eest. See pole lähtekeele ja sihtkeele terminisõnastik. Aruta uue terminoloogiakäitumise üle, enne kui seda kaastöölistele lubad.

## Kogukonna näide: raport jaapanikeelse tootenime kohta

Juhtumis [raportis #527 #527](https://github.com/Azure/co-op-translator/issues/527)tuvastas @hyoshioka0128 jaapanikeelse tõlke, milles tootenimi muudeti `Co-op Translator` nimeks `Co-op 翻訳`. Raport sisaldas linki mõjutatud dokumendile ja ekraanipilti, mistõttu oli probleemi lihtne leida.

Kaastööline lisas lingi ka [seotud kursuse PR-ile](https://github.com/microsoft/AZD-for-beginners/pull/109). Probleemi arutelus tunnistas hooldaja raporti olulisust ja tegi ettepaneku uurida, miks nimi muutus, sealhulgas terminikaitset, sõnastiku käitumist ja tõlkerada.

See näitab, kuidas väike raport võib toetada uurimist, mis ulatub üksikust sõnastusparandusest kaugemale. See ei ole kinnitatud enne/ja pärast tulemus ega tõend selle kohta, et ülaltoodud jaapanikeelsed Markdowni lingijuhised lahendasid selle tootenime probleemi.

Saad samamoodi panustada: jaga algteksti, praegust tõlget, soovitatud parandust ja selgitust, miks see oluline on. Vajaduse korral lisa dokumendi link või ekraanipilt. Sa ei pea põhjust välja selgitama ega enne raporteerimist viipa kirjutama.

## Valideerimine enne reegli kasutuselevõttu

Kasuta lähte- ja kandidaatkäivitustes samu lähtenäidiseid, tõlkija versiooni ja teenusepakkuja/mudelit ning genereerimisseadeid; muuda ainult pakutud juhist. Pane kirja tegelik viibamuudatus ja väljundid; vajaduse korral korda näiteid, et eristada püsivat mõju väljundi varieeruvusest. Lisa raporteeritud tõrge, vastandlikud kontekstid ja näited, mis juba tõlgitakse õigesti.

| Näidis | Lähtekontekst/kontekst | Lähteväljund | Kandidaadi väljund | Ülevaataja hinnang |
| --- | --- | --- | --- | --- |
| Raporteeritud tõrge | Koguda | Käivitamata | Käivitamata | Ootel |
| Vastunäide | Koguda | Käivitamata | Käivitamata | Ootel |
| Mõjutamata näide | Koguda | Käivitamata | Käivitamata | Ootel |

Kontrolli struktuuri invariandid keelelistest hinnangutest eraldi. Edukas viiba laadimise test ei ole kvaliteedihinnang ning üks täpselt etteantud lause pole ainus kehtiv tõlge. Kui kontekst, mudeli käivitused või keeleülevaatus puuduvad, jäta ettepanek ootele, selle asemel et väita, et probleem on lahendatud.
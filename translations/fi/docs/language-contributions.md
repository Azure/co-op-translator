# Kieliparannusten tekeminen

Kielitaitosi voi auttaa parantamaan Co-op Translatoria. Aloita esimerkillä, ehdotetulla korjauksella ja selityksellä käyttämällä [käännöspalautelomaketta](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml). Sinun ei tarvitse kirjoittaa koodia tai maksaa mallin ajosta.

## Raportista yhteiseksi parannukseksi

1. Avustaja toimittaa lähdetekstikatkelman, sen käännöksen ja asiayhteyden.
2. Kielentarkastaja tarkistaa merkityksen, luontevuuden ja sen, riippuuko ehdotus tietystä kielialueesta tai kurssista.
3. Ylläpitäjä päättää, kuuluuko korjaus lähdekurssiin, yhteiseen kieliohjeeseen, terminologian määrityksiin vai käännöskoodiin.
4. Yhteisen säännön kohdalla ylläpitäjä vertaa tuloksia ennen muutosta ja sen jälkeen sekä raportoidun esimerkin että siihen liittymättömien esimerkkien avulla. Avustajat voivat tarkastella näitä tuloksia ajamatta työkalua itse.
5. Tuloksena syntyvä PR linkittää raporttiin ja mainitsee esimerkit toimittaneet ja niitä tarkastelleet henkilöt. Käyttöönotto tai käännösten uudelleenluonti niitä käyttävissä tietovarastoissa on erillinen vaihe.

Raportti ei muuta kehotteita automaattisesti eikä luo kurssikäännöksiä uudelleen. Kurssikohtaisten korjausten tulisi pysyä yhteydessä kurssin tietovarastoon. Älä oleta, että käsin tehty muokkaus säilyy myöhemmässä uudelleenkäännöksessä; varmista kyseisen työnkulun toiminta.

## Olemassa oleva esimerkki: japaninkieliset Markdown-linkit

Japaninkielinen [ohjetiedosto](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/templates/language/ja.md) ohjeistaa mallia kääntämään linkkitekstin säilyttäen Markdown-syntaksin ja linkin kohteen. Esimerkiksi linkki, joka on kirjoitettu muodossa `[text](../../../docs/URL)` ei saa muuttua muotoon `「text」（URL）`.

Tämä on rajattu esimerkki kielisäännöstä, jonka tueksi annetaan esimerkki oikeasta ja väärästä tulosteesta. Se ei todista, että pelkät kehotteen ohjeet takaavat Markdownin oikean käsittelyn.

Tämä [Markdown-kehotteen muodostin](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/utils/markdown/prompts.py) lataa `templates/language/<language_code>.md` käyttäen pieniksi kirjaimiksi muunnettua ja ympäröivistä välilyönneistä siistittyä kielikoodia. Jos tiedostoa ei ole, muodostin käyttää yhteisiä ohjeita. Tämä kuvaa Markdown-kehotteen käsittelypolkua; älä oleta, että kaikki kuva- tai muut käännöspolut käyttävät samoja ohjeita.

Nämä [kehotetestit](https://github.com/Azure/co-op-translator/blob/main/tests/co_op_translator/utils/markdown/test_prompts.py) tarkistavat, että japaninkieliset ohjeet sisältyvät kehotteeseen. Tämä varmistaa kehotteen kokoamisen, ei käännöksen laatua.

## Mitä kielisääntöön kuuluu?

Ehdota rajattua ja toistettavaa korjausta, johon sisältyvät lähde-esimerkki, odotettu toiminta ja vastaesimerkki tilanteesta, jossa sääntöä ei pidä soveltaa. Säilytä merkitys, paikkamerkit, koodi, URL-osoitteet ja dokumentin rakenne. Älä muuta yhden henkilön tyylimieltymystä tai yhden kurssin terminologiaa yleispäteväksi säännöksi.

Nykyinen [sanaston toteutus](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/glossary.py) suojaa termejä kääntämiseltä. Se ei ole lähdekielen ja kohdekielen välinen termisanakirja. Keskustele uudesta terminologiatoiminnallisuudesta ennen kuin lupaat sitä avustajille.

## Yhteisön esimerkki: raportti japaninkielisestä tuotenimestä

Tässä [raportissa #527](https://github.com/Azure/co-op-translator/issues/527), @hyoshioka0128 huomasi japaninkielisen käännöksen, jossa tuotenimi oli muuttunut `Co-op Translator` muotoon `Co-op 翻訳`. Raportissa oli linkki kyseiseen dokumenttiin ja kuvakaappaus, joiden avulla ongelma oli helppo löytää.

Avustaja linkitti myös [kurssiin liittyvän PR:n](https://github.com/microsoft/AZD-for-beginners/pull/109). Ongelman keskustelussa ylläpitäjä kiitti raportista ja ehdotti sen selvittämistä, miksi nimi oli muuttunut, mukaan lukien terminologian suojauksen, sanaston toiminnan ja käännöspolun tarkastelun.

Tämä osoittaa, miten pieni raportti voi tukea yksittäistä sanamuodon korjausta laajempaa selvitystä. Kyseessä ei ole vahvistettu ennen/–jälkeen-tulos eikä näyttöä siitä, että yllä kuvatut japaninkieliset Markdown-linkkiohjeet korjasivat tämän tuotenimiin liittyvän ongelman.

Voit osallistua samalla tavalla: jaa alkuperäinen teksti, nykyinen käännös, ehdottamasi korjaus ja sen perustelut. Lisää tarvittaessa linkki dokumenttiin tai kuvakaappaus. Sinun ei tarvitse selvittää syytä tai kirjoittaa kehotetta ennen raportointia.

## Tarkistus ennen säännön käyttöönottoa

Käytä perustason ja ehdokasversion ajoissa samoja lähdetekstinäytteitä, kääntäjän versiota, palveluntarjoajan/mallia ja generointiasetuksia ja muuta ainoastaan ehdotettua ohjetta. Kirjaa varsinainen kehotteen muutos ja tulokset; toista esimerkkejä tarvittaessa, jotta voit erottaa johdonmukaisen vaikutuksen tulosten vaihtelusta. Sisällytä raportoitu virhe, erilaiset asiayhteydet ja esimerkkejä, jotka kääntyvät jo oikein.

| Esimerkki | Lähteen/asiayhteys | Perustason tulos | Ehdokasversion tulos | Tarkastajan arvio |
| --- | --- | --- | --- | --- |
| Raportoitu virhe | Kerättävä | Ei ajettu | Ei ajettu | Odottaa |
| Vastaesimerkki | Kerättävä | Ei ajettu | Ei ajettu | Odottaa |
| Esimerkki, johon ei vaikuteta | Kerättävä | Ei ajettu | Ei ajettu | Odottaa |

Tarkista rakenteelliset invarianssit erillään kielellisistä arvioista. Onnistunut kehotteen lataustesti ei ole laadun arviointia, eikä yksi täsmällinen odotettu lause ole ainoa kelvollinen käännös. Jos asiayhteys, malliajot tai kielentarkastus puuttuvat, jätä ehdotus odottamaan sen sijaan, että väittäisit ongelman ratkenneen.
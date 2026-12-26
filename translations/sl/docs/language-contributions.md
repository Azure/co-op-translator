# Prispevanje jezikovnih izboljšav

S svojim znanjem jezika lahko pomagate izboljšati Co-op Translator. Začnite s primerom, predlaganim popravkom in pojasnilom v [obrazcu za povratne informacije o prevodu](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml). Ni vam treba pisati kode ali plačati za izvedbo modela.

## Od prijave do skupne izboljšave

1. Sodelujoči predloži odlomek izvirnika, njegov prevod in kontekst.
2. Jezikovni pregledovalec preveri pomen, naravnost izražanja in to, ali je predlog odvisen od določene jezikovne različice ali tečaja.
3. Vzdrževalec odloči, ali popravek sodi v izvorni tečaj, skupna jezikovna navodila, konfiguracijo terminologije ali kodo za prevajanje.
4. Pri skupnem pravilu vzdrževalec primerja rezultate pred spremembo in po njej na prijavljenem primeru ter na primerih, ki niso povezani z njim. Sodelujoči lahko te rezultate pregledajo, ne da bi sami zagnali orodje.
5. Nastali PR vsebuje povezavo do prijave in zahvalo osebam, ki so prispevale primere in jih pregledale. Uvedba ali ponovna generacija v repozitorijih, ki uporabljajo te rezultate, je ločen korak.

Prijava ne spremeni samodejno pozivov in ne sproži ponovne generacije prevodov tečajev. Popravki, specifični za tečaj, morajo ostati povezani z njegovim repozitorijem. Ne predvidevajte, da bo ročni popravek ohranjen pri poznejšem ponovnem prevajanju; preverite, kako to poteka v danem delovnem procesu.

## Obstoječi primer: japonske povezave Markdown

Datoteka z [navodili za japonščino](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/templates/language/ja.md) modelu naroča, naj prevede besedilo povezave, pri tem pa ohrani sintakso Markdown in cilj povezave. Na primer, povezava, zapisana kot `[text](../../../docs/URL)` ne sme postati `「text」（URL）`.

To je nazoren primer jezikovnega pravila, podprt s prikazom pravilnega in nepravilnega rezultata. Ni dokaz, da že sama navodila v pozivu zagotavljajo pravilno oblikovanje Markdown.

Gradnik [poziva za Markdown](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/utils/markdown/prompts.py) naloži `templates/language/<language_code>.md` z uporabo kode jezika, pretvorjene v male črke in očiščene presledkov. Če datoteka ne obstaja, uporabi skupna navodila. To opisuje pot poziva Markdown; ne predvidevajte, da enaka navodila veljajo tudi za vse poti prevajanja slik ali drugih vsebin.

Preizkusi za [sestavljanje poziva](https://github.com/Azure/co-op-translator/blob/main/tests/co_op_translator/utils/markdown/test_prompts.py) preverjajo, ali so vključena japonska navodila. S tem se preveri sestavljanje poziva, ne pa kakovost prevoda.

## Kaj sodi v jezikovno pravilo?

Predlagajte ozko opredeljen popravek, ki ga je mogoče ponoviti, in mu priložite primer izvirnika, pričakovano vedenje ter nasprotni primer, za katerega pravilo ne sme veljati. Ohranite pomen, nadomestne oznake, kodo, URL-je in strukturo dokumenta. Osebnih slogovnih preferenc ali terminologije enega tečaja ne spreminjajte v univerzalno pravilo.

Trenutna [implementacija glosarja](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/glossary.py) ščiti izraze pred prevajanjem. Ne gre za terminološki slovar izvornega in ciljnega jezika. O novi funkcionalnosti za terminologijo se pogovorite, preden jo obljubite sodelujočim.

## Primer iz skupnosti: prijava o japonskem imenu izdelka

V [prijavi #527](https://github.com/Azure/co-op-translator/issues/527), je @hyoshioka0128 opozoril na japonski prevod, v katerem se je spremenilo ime izdelka `Co-op Translator` v `Co-op 翻訳`. Prijava je vsebovala povezavo do zadevnega dokumenta in posnetek zaslona, zato je bilo težavo preprosto najti.

Sodelujoči je dodal tudi povezavo do [povezanega PR-ja za tečaj](https://github.com/microsoft/AZD-for-beginners/pull/109). V razpravi o težavi je vzdrževalec potrdil prejem prijave in predlagal raziskavo vzroka spremembe imena, vključno z zaščito terminologije, delovanjem glosarja in potjo prevajanja.

To kaže, kako lahko majhna prijava pomaga pri raziskavi, ki presega popravek posamezne formulacije. Ne gre za preverjen rezultat pred/in po spremembi ali za dokaz, da so zgornja navodila za japonske povezave Markdown odpravila to težavo z imenom izdelka.

Prispevate lahko na enak način: delite izvirno besedilo, trenutni prevod, predlagani popravek in razlog, zakaj je pomemben. Po potrebi dodajte povezavo do dokumenta ali posnetek zaslona. Ni vam treba ugotoviti vzroka ali pred prijavo napisati poziva.

## Preverjanje pred uvedbo pravila

Za osnovne in poskusne izvedbe uporabite iste vzorce izvornega besedila, isto različico prevajalnika, istega ponudnika//model in enake nastavitve generiranja; spremenite samo predlagano navodilo. Zabeležite dejansko spremembo poziva in rezultate; po potrebi ponovite primere, da ločite dosleden učinek od variabilnosti rezultatov. Vključite prijavljeno napako, primerjave kontekstov in primere, ki so že pravilno prevedeni.

| Vzorec | Izvorno besedilo/kontekst | Osnovni rezultat | Rezultat poskusa | Ocena pregledovalca |
| --- | --- | --- | --- | --- |
| Prijavljena napaka | Za zbrati | Ni izvedeno | Ni izvedeno | V čakanju |
| Nasprotni primer | Za zbrati | Ni izvedeno | Ni izvedeno | V čakanju |
| Primer brez vpliva | Za zbrati | Ni izvedeno | Ni izvedeno | V čakanju |

Strukturne nespremenljivke preverjajte ločeno od jezikovnih presoj. Uspešen preizkus nalaganja poziva ni ocena kakovosti, en sam natančno določen pričakovani stavek pa ni edini veljaven prevod. Če manjkajo kontekst, izvedbe modela ali jezikovni pregled, naj predlog ostane v čakanju, namesto da trdite, da je težava odpravljena.
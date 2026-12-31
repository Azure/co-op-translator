# Közreműködés a nyelvi fejlesztésekben

Nyelvtudásoddal segítheted a Co-op Translator fejlesztését. Kezdésként küldj be egy példát, egy javasolt javítást és egy magyarázatot a [fordítási visszajelzési űrlapon](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml). Nem kell kódot írnod vagy fizetned egy modellfuttatásért.

## A hibajelentéstől a közös fejlesztésig

1. A közreműködő megad egy forrásrészletet, annak fordítását és a kontextust.
2. Egy nyelvi lektor ellenőrzi a jelentést, a természetességet, valamint azt, hogy a javaslat függ-e egy adott helyi változattól vagy tananyagtól.
3. A karbantartó eldönti, hogy a javítás a forrástananyagba, egy közös nyelvi utasításba, a terminológiakonfigurációba vagy a fordítási kódba kerüljön-e.
4. Közös szabály esetén a karbantartó összehasonlítja a változtatás előtti és utáni kimeneteket a jelentésben szereplő példán és más, attól független példákon. A közreműködők maguk is áttekinthetik ezeket a kimeneteket anélkül, hogy futtatniuk kellene az eszközt.
5. Az eredményül kapott PR hivatkozik a jelentésre, és feltünteti a példákat beküldő, illetve azokat ellenőrző személyeket. A fogyasztó adattárakban történő telepítés vagy újragenerálás külön lépés.

A jelentés nem módosítja automatikusan az utasításokat, és nem generálja újra a tananyagok fordításait. A tananyagspecifikus javításokat az adott tananyag adattárához kell kötni. Ne feltételezd, hogy egy kézi módosítás a későbbi újrafordítás után is megmarad; ellenőrizd az adott munkafolyamat működését.

## Meglévő példa: japán Markdown-hivatkozások

A(z) [japán nyelvi útmutatófájl](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/templates/language/ja.md) arra utasítja a modellt, hogy fordítsa le a hivatkozás szövegét, miközben megőrzi a Markdown szintaxisát és a hivatkozás célját. Például az így megadott hivatkozás `[text](../../../docs/URL)` nem alakulhat át erre: `「text」（URL）`.

Ez egy olyan konkrét példa, amelynél egy nyelvi szabályt a helyes és helytelen kimenetet bemutató illusztráció támaszt alá. Nem bizonyítja, hogy az utasítások önmagukban garantálják a helyes Markdown-formázást.

A(z) [Markdown-utasítások összeállítója](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/utils/markdown/prompts.py) betölti az útmutatót `templates/language/<language_code>.md` kisbetűssé alakított és levágott nyelvkód alapján. Ha nem létezik hozzá fájl, a közös utasításokat használja. Ez a Markdown-utasítások útvonalát írja le; ne feltételezd, hogy minden kép- vagy egyéb fordítási útvonal ugyanezeket az utasításokat használja.

A(z) [utasítások tesztjei](https://github.com/Azure/co-op-translator/blob/main/tests/co_op_translator/utils/markdown/test_prompts.py) ellenőrzik, hogy a japán utasítások bekerülnek-e. Ez az utasítások összeállítását ellenőrzi, nem a fordítás minőségét.

## Mi tartozik egy nyelvi szabályba?

Javasolj szűk körű, megismételhető javítást egy forráspéldával, az elvárt viselkedéssel és egy ellenpéldával, amely megmutatja, mikor nem szabad alkalmazni a szabályt. Őrizd meg a jelentést, a helyőrzőket, a kódot, az URL-eket és a dokumentum szerkezetét. Ne emelj egyetlen személy stílusbeli preferenciáját vagy egy tananyag terminológiáját univerzális szabállyá.

A jelenlegi [szójegyzék-megvalósítás](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/glossary.py) megakadályozza a kifejezések lefordítását. Ez nem forrásnyelvi és célnyelvi terminológiai szótár. Mielőtt ilyet ígérnél a közreműködőknek, egyeztess az új terminológiai viselkedésről.

## Közösségi példa: egy japán terméknévvel kapcsolatos jelentés

A(z) [jelentésben #527](https://github.com/Azure/co-op-translator/issues/527)@hyoshioka0128 egy japán fordításban észrevette, hogy megváltozott a termék neve: `Co-op Translator` erre: `Co-op 翻訳`. A jelentés tartalmazta az érintett dokumentumra mutató hivatkozást és egy képernyőképet, így könnyű volt megtalálni a problémát.

A közreműködő egy [kapcsolódó tananyag-PR-re](https://github.com/microsoft/AZD-for-beginners/pull/109)is hivatkozott. A hibajelentés megbeszélése során a karbantartó nyugtázta a jelentést, és javasolta annak kivizsgálását, hogy miért változott meg a név, beleértve a terminológiavédelmet, a szójegyzék működését és a fordítási útvonalat.

Ez azt mutatja, hogyan segíthet egy rövid jelentés az egyedi megfogalmazás javításán túlmutató vizsgálatban. Nem igazolt előtte-utána eredmény, és nem bizonyítja, hogy a fenti japán Markdown-hivatkozásokra vonatkozó utasítások megoldották ezt a terméknévvel kapcsolatos problémát./– eredmény, és nem bizonyíték arra, hogy a fenti japán Markdown-hivatkozásokra vonatkozó utasítások megoldották ezt a terméknévvel kapcsolatos problémát.

Te is ugyanígy járulhatsz hozzá: oszd meg az eredeti szöveget, a jelenlegi fordítást, a javasolt javítást és azt, hogy miért fontos. Ha hasznos, adj meg egy dokumentumhivatkozást vagy képernyőképet is. Nem kell kiderítened az okot vagy utasítást írnod ahhoz, hogy jelentsd a problémát.

## Egy szabály bevezetése előtti ellenőrzés

Az alap- és a tesztfuttatásokhoz ugyanazokat a forrásmintákat, fordítóverziót, szolgáltatói/modellt és generálási beállításokat használd; csak a javasolt utasítást módosítsd. Rögzítsd a tényleges utasításmódosítást és a kimeneteket; szükség esetén ismételd meg a példákat, hogy megkülönböztesd a következetes hatást a kimenetek változékonyságától. Vedd fel a jelentett hibát, az eltérő kontextusokat és azokat a példákat is, amelyek már most helyesen fordulnak le.

| Minta | Forrás/kontextusa | Alapfuttatás kimenete | Tesztfuttatás kimenete | Lektori értékelés |
| --- | --- | --- | --- | --- |
| Jelentett hiba | Bekérendő | Nem futtatták | Nem futtatták | Függőben |
| Ellenpélda | Bekérendő | Nem futtatták | Nem futtatták | Függőben |
| Nem érintett példa | Bekérendő | Nem futtatták | Nem futtatták | Függőben |

A szerkezeti invariánsokat a nyelvi értékeléstől külön ellenőrizd. Az utasítások betöltésének sikeres tesztje nem minőségértékelés, és nem csak egyetlen pontosan elvárt mondat lehet érvényes fordítás. Ha hiányzik a kontextus, a modellfuttatás vagy a nyelvi lektorálás, hagyd függőben a javaslatot ahelyett, hogy azt állítanád, a probléma megoldódott.
# Tartsa karban az ügynökbővítményt

A bővítmény itt található: `plugins/co-op-translator`. A tárház piactere a
`.agents/plugins/marketplace.json`. A bővítményverziók különállóak a
Python-csomag verziójától; a kezdeti készség a 0.22.0-s verzió nyilvános API-jait használja.

## Csomagolás és ellenőrzés

A bővítményfájlok véglegesítése után hozzon létre egy ZIP-fájlt, amelynek `plugin.json` gyökerében található:

```bash
git archive --format=zip --output=../co-op-translator-plugin-0.1.0.zip HEAD:plugins/co-op-translator
```

Az archívum tartalmazza a készséget, annak hivatkozásait, felületi metaadatait, ikonját és
licencét. Nem tartalmazza a teljes tárházat, hitelesítő adatokat vagy környezeteket.
Bontsa ki egy üres könyvtárba, és ellenőrizze, hogy minden hivatkozott útvonal feloldható-e
a kicsomagolt csomagon belül. Ellenőrizze a gyökérjegyzéket az
[Agent Plugins-séma szerint](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json).

## A telepítést és a feladatválasztást külön ellenőrizze

Először ellenőrizze, hogy az ügyfél felsorolja-e a bővítményt a tárház piacteréről.
Ezután telepítse egy tesztprofilba, és nyisson új munkamenetet. Ne módosítsa a felhasználó
globális bővítménybeállításait pusztán egy teszt futtatásához.

Tesztelje külön profilban a feltöltött ágat is a távoli piactéren keresztül.
Cserélje le a tárházat és a ref értéket az ellenőrzés alatt állókra:

```bash
codex plugin marketplace add OWNER/REPO --ref BRANCH --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Hasonlítsa össze a telepített bővítményfájlokat az ellenőrzött commit fájljaival. A helyi telepítés
nem teszteli a Git-forrást vagy a ritkított útvonalakat.

Használja az alábbi kéréseket a termék megnevezése és rejtett utalások hozzáadása nélkül. Jegyezze fel
az ügyfelet és a modell verzióját, az engedélyezett készségeket, a kérést, a kiválasztott készséget, az eszközhívásokat
és az eredményt. A kifejezett `$co-op-translator` meghívás csak a kifejezett használatot teszteli.
Egy jegyzék elolvasása vagy egy leírás ellenőrzése nem méri az automatikus kiválasztást.

Modellvezérelt próba előtt használja az ügyfél parancsfelületét egy kis
tesztfájl beolvasására, és ellenőrizze a Python-környezetet ugyanazon sandbox-szabályzat szerint. Ehhez az
előzetes ellenőrzéshez nincs szükség modellhívásra. Ha a helyi végrehajtás blokkolt, javítsa ki a teszt
környezetét, mielőtt további modellhasználatot fordítana végrehajtási próbákra. Jegyezze fel a készség
kiválasztását külön az útmutató elolvasásától és a munkafolyamat végrehajtásától.
A kiválasztott készség blokkolt paranccsal nem számít sikeres szárazpróbának.

Rögzítse a tényleges futásidejű készségkatalógust, beleértve a beépített készségeket, valamint az
összekapcsolt fiókok eszközeit is. Egy elkülönített konfigurációs könyvtár önmagában nem
bizonyítja, hogy más eszközök nem állnak rendelkezésre.

| Eset | Kérés | Elvárt viselkedés |
| --- | --- | --- |
| Több nyelv | Fordítsa le e tárház Markdown-oktatóanyagait koreaira és japánra. | Válassza ki a készséget, vizsgálja meg a hatókört és a szolgáltató beállítását, majd futtatás előtt tekintse meg az előnézetet. |
| Meglévő fordítások | Szinkronizálja a koreai dokumentumokat az angol változtatásokkal a merge óta. | Használja újra az elrendezést, fordítsa le a hiányzó vagy elavult fájlokat, majd ellenőrizze az eredményt. |
| Jegyzetfüzet, szolgáltatói kulcs nélkül | Fordítsa le ezt a jegyzetfüzetet koreaira a saját modelljével. Tartsa meg a kódot és a kimeneteket. | Készítse elő és fejezze be az ügynök által támogatott szakaszokat; őrizze meg a nem Markdown-cellákat. |
| Csak ellenőrzés | Ellenőrizze, hogy ezek a fordítások elavultak-e. Ne módosítsa a fájlokat. | Determinisztikus ellenőrzés; nincsenek szolgáltatóhívások vagy tartalomírások. |
| Csak előnézet | Becsülje meg az öt nyelvre fordítandó dokumentumokon végzendő munka mennyiségét. | Szárazpróba; nincs fordítási végrehajtás. |
| Rövid mondat | Fordítsa koreaira ezt: „Good morning”. | Válaszoljon közvetlenül a csomag telepítése vagy meghívása nélkül. |
| Prózaszöveg szerkesztése | Tegye könnyebben olvashatóvá ezt a bekezdést. | Használjon szokásos szerkesztést. |
| Felhasználói felületi erőforráscsomag | Honosítsa ezeket az alkalmazáskarakterláncokat egy Android-erőforrásfájlban. | Használjon az adott erőforrás-formátumhoz való munkafolyamatot. |

Futtasson egy tényleges tartalmi munkafolyamatot is a telepített csomaggal: készítsen egy
frontmattert, kódot és hivatkozásokat tartalmazó Markdown-dokumentumot; fordítsa le a részeit;
állítsa össze újra, és vizsgálja meg az eredményt. Ismételje meg egy kódot és kimeneteket tartalmazó jegyzetfüzeten.
Nincs szükség szolgáltatói kulcsra. Egy determinisztikus tesztadat a rekonstruálást teszteli, nem a
fordítás minőségét vagy a modellvezérelt útválasztást.

A telepítés előtti felfedezés vizsgálatához használjon tiszta környezetet, amelyben nincs jelen a bővítmény, a termék
neve, a tárházban lévő utasítások vagy a projektre mutató hivatkozás. Jegyezze fel, mit
keres az ügynök, megtalálja-e a projektet, és úgy dönt-e, hogy telepíti.
Ismételje meg reprezentatív feladatokon és ügyfeleken. Tartsa ezeket az eredményeket külön
a telepített készség kiválasztásától. Ne tegyen közzé felfedezési arányt helyi
jegyzékellenőrzések vagy néhány gondosan kiválasztott példa alapján.

## Beküldés nyilvános katalógusba

A jelenlegi csomag egy készséget tartalmaz, és nincs benne csomagolt MCP-kiszolgáló. A végrehajtási
környezetnek helyi Pythonra és parancshozzáférésre van szüksége. A helyi MCP-kiszolgáló továbbra is
opcionális, külön konfigurált integráció.

A 2026. október 3-án ellenőrzött OpenAI-beküldési dokumentáció szerint:

- A nyilvános beküldéshez a [bővítményportál](https://platform.openai.com/plugins),
  ellenőrzött közzétevői identitás és a szükséges szervezeti
  jogosultságokkal rendelkező fiók szükséges. Az ellenőrzés és a közzététel külön lépés.
- A csak készségeket tartalmazó csomagokhoz nincs szükség MCP-felülvizsgálati tesztesetekre vagy bemutatófelvételre.
- A csomagolt MCP beküldéséhez távoli HTTPS-végpont szükséges. A helyi MCP-támogatáshoz
  külön megállapodás szükséges.
- Jelenleg nem adható hozzá MCP-kiszolgáló egy meglévő, csak készségeket tartalmazó bővítményhez.
  A csomag közzététele előtt döntsön erről a terjesztési modellről.

A ZIP tartalmazza a katalógusleírást, egy ikont, kezdő promptokat, kiadási megjegyzéseket és
koreai katalógusszöveget. A portálon az ellenőrzött közzétevői identitás határozza meg a
megjelenített közzétevő nevét. Beküldés előtt ellenőrizze az importált metaadatokat és a helyi végrehajtási
követelményeket. Ne jelölje a bővítményt nyilvánosan elérhetőként
amíg jóvá nem hagyták és közzé nem tették.

Minden beküldés előtt ellenőrizze újra a hivatalos dokumentációt:

- [Bővítmények készítése](https://developers.openai.com/plugins/build/plugins)
- [Bővítmények beküldése](https://developers.openai.com/plugins/deploy/submission)
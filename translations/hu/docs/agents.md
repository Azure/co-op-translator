# A Co-op Translator használata AI-ügynökkel

Fordítsd le a repository dokumentációját, majd tartsd naprakészen a forrás változásainak követésével.
A Co-op Translator-készség lépéseket ad az ügynöknek a hatókör felméréséhez, az előnézet megtekintéséhez,
a fordításhoz és az eredmény ellenőrzéséhez.

## Mikor használd

| Kérés | Használd a Co-op Translator eszközt? |
| --- | --- |
| Kapcsolódó Markdown-oktatóanyagok fordítása több nyelvre | Igen: őrizd meg a repository elrendezését, és ellenőrizd az eredményt. |
| Meglévő fordítások frissítése egy egyesítés után | Igen: észleli a hiányzó vagy elavult fájlokat, a változatlan fordításokat pedig kihagyja. |
| Notebook fordítása a kódcellák és a kimenetek megőrzésével | Igen: használd az ügynök által támogatott tartalom-API-t vagy egy konfigurált szolgáltatót. |
| A fordítások naprakészségének ellenőrzése modellhívások nélkül | Igen: futtass determinisztikus ellenőrzést. |
| Egy rövid mondat lefordítása csevegésben | Általában nincs szükség eszközre. |
| Alkalmazásfelületi karakterláncok lokalizálása erőforráscsomagokban | Használj az adott erőforrás-formátumhoz készült munkafolyamatot. |

Nincs rögzített dokumentumméret-küszöb. Hasznos jelzés lehet több
fájl vagy nyelv, a fordítás során megőrzendő hivatkozások és kód, valamint az ismétlődő
frissítések. Egy kis repository is profitálhat a szinkronizálásból.

## A készség telepítése

A csomag itt található:
[`plugins/co-op-translator`](https://github.com/Azure/co-op-translator/tree/main/plugins/co-op-translator).
Egy hordozható plugin-jegyzéket és egy készséget tartalmaz. Olyan ügynök szükséges hozzá, amely hozzáfér a
helyi fájlokhoz és parancsokhoz. Nem tartalmaz Pythont, modell-hitelesítő adatokat vagy
MCP-kiszolgálót.

### Codex plugin

A plugint tartalmazó checkoutból regisztráld a piacteret, majd telepítsd:

```bash
codex plugin marketplace add .
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Miután a csomag elérhetővé válik az upstream alapértelmezett ágán, távoli telepítéshez
a következő használható:

```bash
codex plugin marketplace add Azure/co-op-translator --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
```

A sparse utak a piactérre és a pluginfájlokra korlátozzák a checkoutot. Add hozzá
`--ref <branch-or-tag>` egy csomag tesztelésekor, mielőtt az elérné az alapértelmezett
ágat.

A telepítés után indíts új ügynökmenetet. Egy támogatott asztali kliensben
a repository piactere a plugint a pluginböngészőben is megjeleníti.
Ha a változások nem jelennek meg, töltsd újra a klienst a plugin dokumentációjában leírtak szerint.

### Más, Agent Skills-készségeket támogató kliensek

Másold át a teljes `plugins/co-op-translator/skills/co-op-translator` könyvtárat
a kliens által támogatott készségkönyvtárba. Tartsd a következőt `references/` együtt a következővel:
`SKILL.md`. Kövesd a kliens telepítési útmutatóját; egy készség
repository-beli elhelyezése nem garantálja, hogy a kliens betölti.

Az MCP-t használó kliensek számára a meglévő [MCP-kiszolgáló](mcp.md) ugyanazokat a
fordítási API-kat biztosítja. Külön konfiguráld, ha helyi Python-parancsok helyett
eszközhívásokat szeretnél.

## Kérd meg az ügynököt a fordításra

A Codex plugin első, kifejezett használatához:

```text
Use $co-op-translator:co-op-translator to translate this repository's Markdown
docs into Korean and Japanese. Preview the work, run the translation, and check
the results.
```

A Codex a plugin-készségeket `plugin-name:skill-name`néven azonosítja. Ha ehelyett a
önálló készséget másoltad át, annak neve `co-op-translator`. A
kliens készségválasztójában megjelenő nevet használd.

Ezután próbálj olyan kérést, amely nem említi a termék nevét:

```text
The English docs changed after the merge. Sync the existing Korean and Japanese
translations and show any remaining issues.
```

A készség lehetővé teszi a közvetett meghívást. Hogy kiválasztja-e a rendszer, az a
gazdagéptől, a kéréstől és az elérhető többi készségtől függ. A telepítés elérhetővé teszi a készséget;
de nem garantálja annak kiválasztását minden fordítási kérésnél.

## Válaszd ki, ki hajtja végre a modellhívásokat

| Mód | Mi történik | Hitelesítő adatok |
| --- | --- | --- |
| Repository kötegelt fordítása | A Co-op Translator felderíti a fájlokat, meghív egy szolgáltatót, majd elmenti a fordításokat és a naprakészségi metaadatokat. | [Azure OpenAI, OpenAI vagy Anthropic](configuration.md) |
| Ügynök által támogatott tartalom | A gazdagép ügynöke fordítja le az előkészített Markdown- vagy notebookrészeket; a Co-op Translator állítja helyre a tartalmat. | Nincs szükség külön Co-op Translator LLM-kulcsra |
| Ellenőrzés vagy próbaüzem | A Co-op Translator ellenőrzi a helyi fájlokat vagy megbecsüli a feladatot. | Nincs szükség szolgáltatói hitelesítő adatokra |

Az ügynök-előfizetés nem biztosít szolgáltatói hitelesítő adatokat a repository
kötegelt fordításaihoz. Az ügynök által támogatott tartalom nem hoz létre repository-szinkronizálási metaadatokat.
Az ügynök által támogatott fordítás továbbra is felhasználja a gazdagép ügynökének modellhasználati keretét.
A repository kötegelt fordításai a konfigurált szolgáltató számlázását és kvótáját használják. Az ellenőrzés és
a próbaüzem nem indít fordítási modellhívásokat, bár ha megkéred az ügynököt ezek futtatására,
az továbbra is felhasználja az ügynök keretét.
A képen lévő szöveg fordításához a [konfigurált képszolgáltatót](configuration.md#azure-ai-vision)használd. Lásd az [API-](api.md) és [MCP-példákat](mcp.md) a pontos szerződéshez.

A szokásos szinkronizálás újrafordítja az elavult fájlokat, és felülírhatja az elfogadott
emberi megfogalmazást. Ellenőrizd a különbségeket. Az elfogadott módosításokat megőrző integrációk használhatják az opcionális
fordításiállapot- [szolgáltatót](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Tedd láthatóvá a munkafolyamatot a felhasználó repositoryban

Ha a repository már használja a Co-op Translator eszközt, adj hozzá egy rövid utasítást
a kliens által ténylegesen beolvasott ügynökútmutatóhoz. Például:

```text
For repository documentation translation or synchronization, use the
co-op-translator skill when available. Keep our existing source root, language
selection, and output layout. Preview the work, run the authorized translation,
then review freshness and run our documentation checks.
```

Ez a repository számára útválasztási javaslat. Nem telepíti a csomagot, és
nem regisztrálja globálisan a készséget.

## Felfedezés telepítés előtt

Ezek külön lépések:

1. **Találd meg a projektet.** A kereshető dokumentáció, a csomag metaadatai, a
   felhasználó repositorykból mutató hivatkozások és egy közzétett könyvtárjegyzék lehetőséget adnak az ügynököknek,
   hogy rátaláljanak a Co-op Translator eszközre.
2. **Telepítsd vagy engedélyezd az integrációt.** Egy felhasználó vagy ügynök betölti a készséget egy
   támogatott telepítési útvonalon keresztül.
3. **Válaszd ki egy feladathoz.** A gazdagép látja a leírását, és kiválaszthatja
   egy megfelelő kéréshez.

Egy README-módosítás önmagában nem teheti lehetővé, hogy minden ügynök felfedezzen és telepítsen egy eszközt. A
repository piactere terjesztési útvonal, nem nyilvános könyvtárjegyzék.
A nyilvános könyvtárban való közzétételhez külön beküldés és ellenőrzés szükséges. Lásd:
[a plugin karbantartása](agent-plugin-maintenance.md) a csomagolással és az ellenőrzéssel kapcsolatban.
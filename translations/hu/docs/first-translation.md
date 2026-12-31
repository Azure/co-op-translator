# Fordítson le, szerkesszen és tekintsen át egy kis projektet

Kezdjen két rövid Markdown-fájllal és egy célnyelvvel. Megnézheti, hová kerülnek a fordítások, mi történik a forrás módosításakor, és hogyan ellenőrizheti az eredményt.

## Rögzített eredmények

A példát 2026. szeptember 19-én futtattuk a Co-op Translator 0.21.0 és az Azure OpenAI használatával (`gpt-5-mini`). A módosítatlan CLI-parancsokat a Click `CliRunner` modulján keresztül, a lefordított kerék és a meglévő Python-függőségek használatával hívtuk meg.

| Lépés | Eredmény |
| --- | --- |
| Előnézet | Kilépési kód: 0; nem kértünk fordítást a modelltől |
| Kezdeti fordítás | Kilépési kód: 0; 27,36 másodperc |
| Kezdeti ellenőrzés | Kilépési kód: 0 |
| A README szerkesztése és ellenőrzése | Kilépési kód: 1; elavult fordítást észleltünk |
| Fordítás frissítése | Kilépési kód: 0; 22,17 másodperc |
| Frissítés utáni ellenőrzés | Kilépési kód: 0; nincs hiba vagy figyelmeztetés |
| Változatlan útmutató | A bájtok azonosak a README frissítése előtt és után |
| Újrafuttatás | A fordítási fájlok kivonatai mind azonosak |

Ezek egyedi futtatások mért eredményei, nem teljesítménygaranciák. A beállítás ideje nincs beleszámítva; a szolgáltató díját nem mértük. Változatlan fájlok esetén is lefuthat a szolgáltató állapotának ellenőrzése.

Tekintse meg a [kezdeti fordítást](../../../docs/assets/demo/before.txt), [frissített fordítást](../../../docs/assets/demo/after.txt), [teljes fordítási diffet](../../../docs/assets/demo/update.diff), [elavult ellenőrzést](../../../docs/assets/demo/review-stale.txt), [végső ellenőrzést](../../../docs/assets/demo/review-after.txt), valamint a [futtatás részleteit](../../../docs/assets/demo/results.json). A teljes fájl fordítása más szövegrészeket is módosíthat, ahogy a rögzített diff mutatja. Mindkét szöveges melléklet tartalmazza a generált felelősségkizáró nyilatkozatot.

Az emberi ellenőrzés továbbra is fontos: a rögzített frissítésben ez szerepel: `[사용 가이드](guide.md)을`; a koreai nyelvi partikula helyesen `[사용 가이드](guide.md)를`lenne. A szöveges mellékletek változatlanul megőrzik ezt a kimenetet, ahelyett hogy a szerkesztett fordítást modellkimenetként tüntetnék fel. A szerkezeti ellenőrzés a megfogalmazási probléma ellenére sikeres.

## 1. Készítsen elő egy kis mappát

Használja a Python 3.11–3.14 verzióját, valamint a [virtuális környezet beállítására vonatkozó útmutatót](configuration.md#local-runtime-setup). Az alábbi rögzített verzióval reprodukálható a rögzített 0.21.0-s példa; új projekthez nem ezt a verziót ajánljuk. Új beállításhoz kövesse a konfigurációs útmutatót. [Ügynöki munkafolyamatok](agents.md) esetén a 0.22.0-s vagy újabb verzió szükséges.

A példa reprodukálásához telepítse a rögzített verziót:

```bash
python -m pip install co-op-translator==0.21.0
mkdir translation-demo
cd translation-demo
git init
```

Töltse le a [README.txt](../../../docs/assets/demo/README.txt) és a [guide.txt](../../../docs/assets/demo/guide.txt) fájlokat ebbe a mappába, és mentse őket `README.md` néven, illetve `guide.md`néven. Ezek kitalált, rövid projektleíró dokumentumok; nincs szükség alkalmazás telepítésére.

A README kódblokkot és egy hivatkozást tartalmaz erre: `guide.md`. Az utolsó mondata:

```text
Notes are saved locally.
```

Csak ezt a két forrásdokumentumot tartsa ebben a mappában. Az összes további parancsot a `translation-demo` mappában futtassa; Bash és PowerShell alatt is működnek.

## 2. Előnézet hitelesítő adatok nélkül

```bash
translate -l "ko" -md --dry-run
```

Az előnézet megbecsüli a fordítási munkát anélkül, hogy modellt hívna meg vagy fordítást írna ki. A tokenbecslés nem díjajánlat. Az első futtatásnak mindkét Markdown-fájlt új munkaként kell azonosítania.

## 3. Válasszon szolgáltatót, és fordítson

Állítson be egy szolgáltatót a [konfigurációs útmutató](configuration.md)alapján: Azure OpenAI, OpenAI vagy Anthropic. Az OpenAI és az Anthropic szövegfordításához nincs szükség Azure-fiókra. Ehhez a példához nincs szükség képszolgáltatásokra.

Ha helyi `.env` fájlt használ, adja hozzá a `.env` elemet ennek a mappának a `.gitignore`fájljához. A fordítási hívások a szolgáltatói fiókját használják, és költségekkel járhatnak.

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Nyissa meg a `translations/ko/README.md` és a `translations/ko/guide.md`fájlt. Ellenőrizze a koreai megfogalmazást, a kódblokkot, valamint a lefordított README-ből a lefordított útmutatóra mutató hivatkozást. A kimenet megfogalmazása modellenként eltér.

`co-op-review` ellenőrzi a fájlok frissességét, szerkezetét és a helyi hivatkozásokat. A sikeres ellenőrzés nem igazolja a nyelvi pontosságot. A folytatás előtt javítsa ki a jelentett hibákat.

Rögzítse a sikeres kiindulási állapotot a Gitben (szükség esetén előbb állítsa be a Git-identitását):

```bash
git add README.md guide.md translations
git commit -m "Record initial Korean translation"
```

## 4. Módosítsa a forrást

A `README.md`fájlban cserélje le a `Notes are saved locally.` részt erre:

```text
Notes are saved locally as Markdown files.
```

Hagyja változatlanul a `guide.md` fájlt. Ezután futtassa:

```bash
co-op-review -l "ko"
translate -l "ko" -md --dry-run
```

Az ellenőrzésnek elavultként kell jeleznie a README fordítását, és sikertelen kilépési kódot kell adnia. Ez a várt köztes állapot. Az előnézetnek jeleznie kell, hogy a módosított README-vel van teendő.

## 5. Frissítsen, majd vizsgálja meg a diffet

```bash
translate -l "ko" -md
git diff -- README.md translations/ko/README.md
git diff -- translations/ko/guide.md
co-op-review -l "ko"
```

Vizsgálja meg a tényleges diffet: az alapértelmezett CLI újrafordítja a módosított fájlt, ezért a modell a fájl más részeit is átírhatja. A változatlan útmutatóban nem lehet diff. Az ellenőrzés már nem jelezheti elavultként a README-t; az esetleges további megállapításokat vizsgálja ki, ne hagyja őket figyelmen kívül.

Az ember által végzett Markdown-módosítások blokkszintű megőrzéséhez opcionális fordítási állapotszolgáltató szükséges a [Python API-ban](api.md). Ezek a CLI-parancsok nem kapcsolják be.

## 6. Futtassa újra módosítások nélkül

Véglegesítse a frissített forrást és fordítást:

```bash
git add README.md translations
git commit -m "Update Korean translation after source edit"
translate -l "ko" -md
git diff --exit-code -- translations
```

Ha a fordítások naprakészek és a konfiguráció változatlan, a fordító kihagyja a fájlokat. Az utolsó Git-parancsnak nem szabad diffet előállítania, és sikeresen kell lefutnia.

## Következő lépések

- [Fordítson le csak egy README-fájlt, és nyisson pull requestet](github-actions.md#your-first-readme-translation-pr).
- [Válasszon a CLI, a Python API vagy az MCP közül](workflows.md).
- [Jelentsen fordítási problémát kódolás nélkül](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml).
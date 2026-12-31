# Közreműködés a Co-op Translatorban

## Az első hozzájárulásod: programozás nélkül

Ismersz egy nyelvet, és fordítási problémát vettél észre? A Python telepítése, API konfigurálása vagy prompt írása nélkül is segíthetsz.

Nyiss egy [fordítási visszajelzési jelentést](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml) és oszd meg a következőket:

1. Melyik nyelvet ellenőrzöd?
2. Hol találtad a problémát? Adj meg egy dokumentumhivatkozást és a szakaszt.
3. Mit mond az eredeti szöveg és a jelenlegi fordítás?
4. Min változtatnál, és miért? Ha nem vagy biztos benne, inkább írd le, mi okoz bizonytalanságot.

Mások javaslatát is ellenőrizheted: magyarázd el, hogy megőrzi-e a jelentést, adj kontextust, és említsd meg a regionális vagy terminológiai különbségeket. Kezdésként egy kis példa is elegendő. Nyilvános részleteket használj, és ne adj meg hitelesítő adatokat vagy bizalmas dokumentumokat.

Ha egy adott kurzus megfogalmazásának javításáról van szó, használd az adott kurzus közreműködési folyamatát. Visszatérő fordítási viselkedés, hibás szerkezet vagy újra felhasználható nyelvi szabály esetén itt jelentsd a problémát, és a teljes beszélgetés másolása helyett hivatkozz a kapcsolódó kurzusproblémára. Ha nem vagy biztos benne, jelezd; a karbantartók segítenek meghatározni a hatókört.

Lásd: [Nyelvi fejlesztésekhez való hozzájárulás](docs/language-contributions.md) egy japán közösségi jelentésért és a meglévő nyelvi szabályra vonatkozó példáért. A példák jelentése és ellenőrzése is értékes hozzájárulás, még akkor is, ha nem küldesz be kódmódosítást. A karbantartóknak az eredményül kapott javítások ismertetésekor meg kell említeniük a jelentést beküldőket és az ellenőrzőket.

## Pull request megállapodás

A projekt örömmel fogadja a közreműködéseket és javaslatokat. A legtöbb közreműködéshez el kell fogadnod egy
Közreműködői licencszerződést ((CLA),) amelyben kijelented, hogy jogosult vagy megadni nekünk, és ténylegesen meg is adod nekünk
a hozzájárulásod felhasználásához szükséges jogokat. Részletekért látogass el ide: https://cla.opensource.microsoft.com.

Pull request beküldésekor egy CLA-bot automatikusan megállapítja, hogy be kell-e nyújtanod
egy CLA-t, és ennek megfelelően jelöli meg a PR-t ((például állapotellenőrzéssel vagy megjegyzéssel)). Egyszerűen kövesd a
bot által megadott utasításokat. Ezt csak egyszer kell megtenned az összes olyan repó esetében, amely a CLA-nkat használja.

## A fejlesztői környezet beállítása

A projekt fejlesztői környezetének beállításához a függőségek kezelésére a Poetry használatát javasoljuk. A projekt függőségeinek kezelésére a `pyproject.toml` eszközt használjuk, ezért a függőségek telepítéséhez a Poetryt használd.

### Virtuális környezet létrehozása

#### pip használatával

```bash
python -m venv .venv
```

#### Poetry használatával

A Poetry létrehozza és kezeli a projekt virtuális környezetét a függőségek telepítésekor:

```bash
poetry install
```

### A virtuális környezet aktiválása

#### pip és Poetry esetén is

- Windows:

    ```bash
    .venv\Scripts\activate.bat
    ```

- Mac/Linux:

    ```bash
    source .venv/bin/activate
    ```

#### Poetry használatával

```bash
poetry shell
```

### A csomag és a szükséges csomagok telepítése

#### Poetry használatával (a pyproject.toml fájlból)

```bash
poetry install
```

### Manuális tesztelés

A PR beküldése előtt fontos, hogy a fordítási funkciót valódi dokumentációval teszteld:

1. Hozz létre egy tesztkönyvtárat a gyökérkönyvtárban:
    ```bash
    mkdir test_docs
    ```

2. Másolj a tesztkönyvtárba néhány lefordítani kívánt Markdown-dokumentumot és képet. Például:
    ```bash
    cp /path/to/your/docs/*.md test_docs/
    cp /path/to/your/images/*.png test_docs/
    ```

3. Telepítsd helyben a csomagot:
    ```bash
    pip install -e .
    ```

4. Futtasd a Co-op Translator programot a tesztdokumentumokon:
    ```bash
    python -m co_op_translator --language-codes ko --root-dir test_docs
    ```

5. Ellenőrizd a lefordított fájlokat itt: `test_docs/translations` és `test_docs/translated_images` ellenőrizd a következőket:
   - A fordítás minősége
   - A metaadat-megjegyzések helyessége
   - Az eredeti Markdown-szerkezet megőrzése
   - A hivatkozások és képek megfelelő működése

Ez a manuális tesztelés segít biztosítani, hogy a módosításaid valós helyzetekben is megfelelően működjenek.

### Környezeti változók

1. Hozz létre egy `.env` fájlt a gyökérkönyvtárban a megadott `.env.template` fájl másolatával.
1. Töltsd ki a környezeti változókat az útmutatás szerint.

> [!TIP]
>
> ### További fejlesztői környezet-beállítási lehetőségek
>
> A projekt helyi futtatása mellett a GitHub Codespaces vagy a VS Code Dev Containers használatával is beállíthatsz alternatív fejlesztői környezetet.
>
> #### GitHub Codespaces
>
> A mintákat virtuálisan futtathatod a GitHub Codespaces használatával; ehhez nincs szükség további beállításokra.
>
> A gomb egy webalapú VS Code-példányt nyit meg a böngésződben:
>
> 1. Nyisd meg a sablont (ez több percig is eltarthat):
>
>     [![Megnyitás GitHub Codespacesben](https://github.com/codespaces/badge.svg)](https://codespaces.new/azure/co-op-translator)
>
> #### Helyi futtatás VS Code Dev Containers használatával
>
> ⚠️ Ez a lehetőség csak akkor működik, ha legalább 16 GB RAM-ot rendeltél a Docker Desktophoz. Ha 16 GB-nál kevesebb RAM-mal rendelkezel, megpróbálhatod a [GitHub Codespaces lehetőséget](#github-codespaces) vagy [helyben is beállíthatod](#development-environment-setup).
>
> A kapcsolódó lehetőség a VS Code Dev Containers, amellyel a projektet a helyi VS Code-ban nyithatod meg a [Dev Containers bővítménnyel](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers):
>
> 1. Indítsd el a Docker Desktopot (ha még nincs telepítve, telepítsd)
> 2. Nyisd meg a projektet:
>
>    [![Megnyitás Dev Containersben](https://img.shields.io/static/v1?style=for-the-badge&label=Dev%20Containers&message=Open&color=blue&logo=visualstudiocode)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/azure/co-op-translator)


### Kódstílus

A [Black](https://github.com/psf/black) eszközt használjuk Python-kódformázóként, hogy egységes legyen a projekt kódstílusa. A Black szigorú kódformázó, amely automatikusan úgy formázza át a Python-kódot, hogy megfeleljen a Black kódstílusának.

Az olyan csomag-újraexportáló modulokban, mint a `__init__.py`esetében részesítsd előnyben az explicit importokat és az explicit `__all__` listát a helyettesítő karakteres importokkal szemben.

#### Konfiguráció

A Black konfigurációját a következő fájlban adjuk meg: `pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
```

#### A Black telepítése

A Blacket Poetryvel ((ajánlott)) vagy pippel is telepítheted:

##### Poetry használatával

A Black automatikusan települ a fejlesztői környezet beállításakor:
```bash
poetry install
```

##### pip használatával

Ha pipet használsz, a Blacket közvetlenül is telepítheted:
```bash
pip install black
```

#### A Black használata

##### Poetryvel

1. A projekt összes Python-fájljának formázása:
    ```bash
    poetry run black .
    ```

2. Egy adott fájl vagy könyvtár formázása:
    ```bash
    poetry run black path/to/file_or_directory
    ```

##### pippel

1. A projekt összes Python-fájljának formázása:
    ```bash
    black .
    ```

2. Egy adott fájl vagy könyvtár formázása:
    ```bash
    black path/to/file_or_directory
    ```

> [!TIP]
> Javasoljuk, hogy úgy állítsd be a szerkesztődet, hogy mentéskor automatikusan formázza a kódot a Blackkel. A legtöbb modern szerkesztő bővítményekkel vagy kiegészítőkkel támogatja ezt.

## A Co-op Translator futtatása

A Co-op Translator Poetryvel való futtatásához kövesd az alábbi lépéseket a környezetedben:

1. Lépj abba a könyvtárba, ahol fordítási teszteket szeretnél végezni, vagy hozz létre erre a célra egy ideiglenes mappát.

2. Futtasd a következő parancsot. Cseréld le a `-l ko` részt a fordítás célnyelvének kódjára. A `-d` jelző a hibakeresési módot jelöli.

    ```bash
    poetry run co-op-translator translate -l ko -d
    ```

> [!NOTE]
> Győződj meg arról, hogy aktiválva van a Poetry-környezeted (poetry shell) a parancs futtatása előtt.

## Új nyelv hozzáadása

Örömmel fogadjuk az új nyelvek támogatását hozzáadó közreműködéseket. A PR megnyitása előtt végezd el az alábbi lépéseket, hogy gördülékeny legyen az ellenőrzés.

1. Add hozzá a nyelvet a betűkészlet-leképezéshez
   - Szerkeszd a `src/co_op_translator/fonts/font_language_mappings.yml`
   - fájlt, és adj hozzá egy bejegyzést a következőkkel:
     - `code`: ISO-szerű nyelvkód (például: `vi`)
     - `name`: Felhasználóbarát megjelenítési név
     - `font`: Egy, a `src/co_op_translator/fonts/` fájllal szállított, az írásrendszert támogató betűkészlet
     - `rtl`: `true` ha jobbról balra író nyelvről van szó, egyébként `false`

2. A szükséges betűkészletfájlok hozzáadása (ha szükséges)
   - Ha új betűkészletre van szükség, ellenőrizd, hogy licencelése összeegyeztethető-e a nyílt forráskódú terjesztéssel
   - Add hozzá a betűkészletfájlt ide: `src/co_op_translator/fonts/`

3. Helyi ellenőrzés
   - Futtass fordításokat egy kis mintán (a megfelelő Markdown-, kép- és jegyzetfüzetfájlokkal)
   - Ellenőrizd, hogy a kimenet megfelelően jelenik-e meg, beleértve a betűkészleteket és az esetleges RTL-elrendezést

4. A dokumentáció frissítése
   - Győződj meg róla, hogy a nyelv szerepel a `docs/supported-languages.md`
   - fájlban; a `docs/readme-languages-template.md` fájlt nem kell módosítani, mert a támogatott nyelvek listájából készül

5. Nyiss egy PR-t
   - Írd le, milyen nyelvet adtál hozzá, és említsd meg az esetleges betűkészlet-/licencelési szempontokat
   - Ha lehetséges, csatolj képernyőképeket a megjelenített kimenetről

Példa egy YAML-bejegyzésre:

```yaml
new_lang(code):
  name: "New Language"
  font: "NotoSans-Medium.ttf"
  rtl: false
```

### Az új nyelv tesztelése

Az új nyelvet a következő parancs futtatásával tesztelheted:

```bash
# Create and activate a virtual environment
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
# Install the development package
pip install -e .
# Run the translation
translate -l "new_lang"
```

## Karbantartók

### Commitüzenet és összevonási stratégia

A projekt commitelőzményeinek egységessége és egyértelműsége érdekében meghatározott commitüzenet-formátumot használunk **a végleges commitüzenethez** a **Squash and Merge** stratégia használatakor.

Amikor egy pull requestet ((PR-t)) összevonunk, az egyes commitok egyetlen commitba kerülnek. A tiszta és egységes előzmények érdekében a végleges commitüzenetnek az alábbi formátumot kell követnie.

#### Commitüzenet-formátum (squash and merge esetén)

A commitüzenetekhez a következő formátumot használjuk:

```bash
<type>: <description> (#<PR number>)
```

- **típus**: A commit kategóriáját jelöli. A következő típusokat használjuk:
  - `Docs`: Dokumentációs frissítésekhez.
  - `Build`: Az összeállítási rendszerrel vagy a függőségekkel kapcsolatos módosításokhoz, beleértve a konfigurációs fájlok, a CI-munkafolyamatok vagy a Dockerfile frissítéseit.
  - `Core`: A projekt alapvető funkcióit vagy szolgáltatásait érintő módosításokhoz, különösen a következő könyvtárban található fájlok esetén: `src/co_op_translator/core` .

- **leírás**: A módosítás rövid összefoglalása.
- **PR-szám**: A commithez kapcsolódó pull request száma.

**Példák**:

- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

> [!NOTE]
> Jelenleg a **`Docs`**, **`Core`**, és a **`Build`** előtagok automatikusan hozzáadódnak a PR-címekhez a módosított forráskódra alkalmazott címkék alapján. Ha a megfelelő címke van alkalmazva, általában nem kell kézzel módosítanod a PR címét. Csak ellenőrizd, hogy minden rendben van-e, és az előtag megfelelően létrejött-e.

#### Összevonási stratégia

A pull requestek alapértelmezett összevonási stratégiájaként a **Squash and Merge** módszert használjuk. Ez a stratégia biztosítja, hogy a commitüzenetek a formátumunkat kövessék akkor is, ha az egyes commitok nem.

**Indokok**:

- Tiszta, lineáris projektelőzmények.
- Egységes commitüzenetek.
- Kevesebb zaj az apró commitokból (például: „elgépelés javítása”).

Összevonáskor győződj meg róla, hogy a végleges commitüzenet a fent leírt formátumot követi.

**Példa a Squash and Merge használatára**
Ha egy PR a következő commitokat tartalmazza:

- `fix typo`
- `update README`
- `adjust formatting`

Ezeket egyetlen commitba kell összevonni:
`Docs: Improve documentation clarity and formatting (#65)`

### Kiadási folyamat

Ez a szakasz a Co-op Translator új kiadásának közzétételéhez szükséges legegyszerűbb eljárást ismerteti a karbantartók számára.

#### 1. Növeld a verziószámot ebben: `pyproject.toml`

1. Döntsd el a következő verziószámot (a szemantikus verziózás szabályait követjük: `MAJOR.MINOR.PATCH`).
2. Szerkeszd a `pyproject.toml` fájlt, és frissítsd a `version` mezőt a következő szakaszban: `[tool.poetry]`.
3. Nyiss egy külön pull requestet, amely kizárólag a verziószámot módosítja (és az automatikusan frissülő lockfájlok/metaadatait, ha vannak ilyenek).
4. Az ellenőrzést követően használd a **Squash and Merge** módszert, és győződj meg róla, hogy a végleges commitüzenet a fent leírt formátumot követi.

#### 2. Hozz létre egy GitHub-kiadást

A tárházból történő első megbízható közzététel előtt állítsd be a PyPI Trusted Publishing szolgáltatást a projekthez, hogy a GitHub Actions munkafolyamata a GitHub OIDC-azonosság használatával tölthessen fel csomagot a PyPI-re. Ez kiváltja a közzétételi munkafolyamatban használt, tárházhoz kötött API-tokeneket.

1. Lépj a GitHub-tárház oldalára, és nyisd meg a **Releases** → **Draft a new release**.
2. Hozz létre egy új címkét (például: `v0.13.0`) a `main` ágból.
3. Állítsd be a kiadás címét ugyanarra a verziószámra (például: `v0.13.0`).
4. Kattints a **Generate release notes** gombra a változásnapló automatikus kitöltéséhez.
5. Szükség esetén szerkeszd a szöveget (például az újonnan támogatott nyelvek vagy fontos változások kiemeléséhez).
6. Tedd közzé a kiadást.
7. Ellenőrizd, hogy a PyPI-közzétételi munkafolyamat sikeresen lefutott-e, és az új csomag megjelenik-e a projekt oldalán.
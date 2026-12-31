# Co-op Translatorisse panustamine

## Sinu esimene panus: programmeerimisoskusi pole vaja

Kas oskad mõnda keelt ja märkasid tõlkeprobleemi? Saad aidata ilma Pythoni installimise, API seadistamise või prompti kirjutamiseta.

Ava [tõlke tagasisideraport](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml) ja jaga järgmist teavet:

1. Millist keelt sa üle vaatad?
2. Kust probleemi leidsid? Lisa dokumendi link ja jaotis.
3. Mida ütlevad algtekst ja praegune tõlge?
4. Mida muudaksid ja miks? Kui sa pole kindel, kirjelda selle asemel, mis jääb segaseks.

Saad üle vaadata ka kellegi teise ettepaneku: selgita, kas see säilitab tähenduse, lisa konteksti ning maini piirkondlikke või terminoloogilisi erinevusi. Alustuseks piisab väikesest näitest. Kasuta avalikke tekstinäiteid ning ära lisa mandaate ega privaatseid dokumente.

Kursusepõhise sõnastusparanduse jaoks järgi selle kursuse panustamisprotsessi. Korduva tõlkekäitumise, vigase struktuuri või taaskasutatava keele-eeskirja korral teata sellest siin ja lisa link seotud kursuse probleemile, selle asemel et kogu arutelu kopeerida. Kui sa pole kindel, ütle seda; hooldajad saavad aidata ulatust kindlaks teha.

Vaata [Keeletäiustuste panustamine](docs/language-contributions.md) Jaapani kogukonna raporti ja olemasoleva keele-eeskirja näite kohta. Näidetest teatamine ja nende ülevaatamine on väärtuslik panus ka siis, kui sa koodimuudatust ei esita. Hooldajad peaksid parandusi kirjeldades tunnustama raportite esitajaid ja ülevaatajaid.

## Tõmbetaotluse leping

See projekt ootab panuseid ja ettepanekuid. Enamiku panuste puhul tuleb nõustuda
Contributor License Agreementiga (CLA) mis kinnitab, et sul on õigus anda meile ja sa annadki meile
õiguse sinu panust kasutada. Üksikasju vaata lehelt https://cla.opensource.microsoft.com.

Tõmbetaotluse esitamisel teeb CLA-bot automaatselt kindlaks, kas pead esitama
CLA ja märgistab tõmbetaotluse vastavalt (nt olekukontrolli või kommentaariga). Järgi lihtsalt juhiseid,
mille bot annab. Seda tuleb teha ainult üks kord kõigi meie CLA-d kasutavate hoidlatega.

## Arenduskeskkonna seadistamine

Selle projekti arenduskeskkonna seadistamiseks soovitame sõltuvuste haldamiseks kasutada Poetryt. Kasutame seda `pyproject.toml` projekti sõltuvuste haldamiseks ja seetõttu tuleks sõltuvuste installimiseks kasutada Poetryt.

### Virtuaalkeskkonna loomine

#### pip-i kasutamine

```bash
python -m venv .venv
```

#### Poetry kasutamine

Poetry loob ja haldab projekti virtuaalkeskkonda sõltuvuste installimise käigus:

```bash
poetry install
```

### Virtuaalkeskkonna aktiveerimine

#### Nii pip-i kui ka Poetry puhul

- Windows:

    ```bash
    .venv\Scripts\activate.bat
    ```

- Mac/Linux:

    ```bash
    source .venv/bin/activate
    ```

#### Poetry kasutamine

```bash
poetry shell
```

### Paketi ja vajalike pakettide installimine

#### Poetry kasutamine (failist pyproject.toml)

```bash
poetry install
```

### Käsitsi testimine

Enne PR-i esitamist on oluline katsetada tõlkefunktsiooni päris dokumentatsiooniga:

1. Loo testkataloog juurkataloogis:
    ```bash
    mkdir test_docs
    ```

2. Kopeeri testkataloogi mõni tõlgitav Markdowni dokument ja pildid. Näiteks:
    ```bash
    cp /path/to/your/docs/*.md test_docs/
    cp /path/to/your/images/*.png test_docs/
    ```

3. Installi pakett kohapeal:
    ```bash
    pip install -e .
    ```

4. Käivita Co-op Translator oma testdokumentidega:
    ```bash
    python -m co_op_translator --language-codes ko --root-dir test_docs
    ```

5. Kontrolli tõlgitud faile asukohas `test_docs/translations` ja `test_docs/translated_images` veendumaks, et:
   - tõlke kvaliteet on hea
   - metaandmete kommentaarid on õiged
   - algne Markdowni struktuur on säilinud
   - lingid ja pildid töötavad korrektselt

Käsitsi testimine aitab tagada, et muudatused toimivad hästi tegelikes olukordades.

### Keskkonnamuutujad

1. Loo juurkataloogi `.env` fail, kopeerides selleks kaasasoleva `.env.template` faili.
1. Täida keskkonnamuutujad vastavalt juhistele.

> [!TIP]
>
> ### Arenduskeskkonna täiendavad valikud
>
> Lisaks projekti kohapeal käivitamisele saad alternatiivse arenduskeskkonnana kasutada ka GitHub Codespacesit või VS Code Dev Containereid.
>
> #### GitHub Codespaces
>
> Saad neid näidiseid virtuaalselt käitada GitHub Codespacesi abil ning lisaseadistusi ega häälestust pole vaja.
>
> Nupp avab sinu brauseris veebipõhise VS Code'i keskkonna:
>
> 1. Ava mall (selleks võib kuluda mitu minutit):
>
>     [![Ava GitHub Codespacesis](https://github.com/codespaces/badge.svg)](https://codespaces.new/azure/co-op-translator)
>
> #### Kohapeal käitamine VS Code Dev Containersiga
>
> ⚠️ See valik töötab ainult siis, kui Docker Desktopile on eraldatud vähemalt 16 GB RAM-i. Kui RAM-i on vähem kui 16 GB, võid proovida [GitHub Codespacesi valikut](#github-codespaces) või [seadistada selle kohapeal](#development-environment-setup).
>
> Seotud võimalus on VS Code Dev Containers, mis avab projekti sinu kohalikus VS Code'is, kasutades [Dev Containersi laiendust](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers):
>
> 1. Käivita Docker Desktop (installi see, kui see pole veel installitud)
> 2. Ava projekt:
>
>    [![Ava Dev Containersis](https://img.shields.io/static/v1?style=for-the-badge&label=Dev%20Containers&message=Open&color=blue&logo=visualstudiocode)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/azure/co-op-translator)


### Koodistiil

Kasutame [Blacki](https://github.com/psf/black) Pythoni koodi vormindamiseks, et kogu projekti koodistiil oleks ühtne. Black on kompromissitu koodivormindaja, mis vormindab Pythoni koodi automaatselt Blacki koodistiili järgi.

Paketi uuesti eksportimise moodulites, näiteks `__init__.py`, eelista selgesõnalisi impordilauseid ja selgesõnalist `__all__` loendit metamärkidega importimise asemel.

#### Konfiguratsioon

Blacki konfiguratsioon on määratud failis `pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
```

#### Blacki installimine

Blacki saab installida kas Poetryga ((soovitatav)) või pip-iga:

##### Poetry kasutamine

Black installitakse automaatselt arenduskeskkonna seadistamisel:
```bash
poetry install
```

##### pip-i kasutamine

Kui kasutad pip-i, saad Blacki otse installida:
```bash
pip install black
```

#### Blacki kasutamine

##### Poetryga

1. Vorminda kõik projekti Pythoni failid:
    ```bash
    poetry run black .
    ```

2. Vorminda konkreetne fail või kataloog:
    ```bash
    poetry run black path/to/file_or_directory
    ```

##### pip-iga

1. Vorminda kõik projekti Pythoni failid:
    ```bash
    black .
    ```

2. Vorminda konkreetne fail või kataloog:
    ```bash
    black path/to/file_or_directory
    ```

> [!TIP]
> Soovitame seadistada redaktori koodi automaatseks vormindamiseks Blackiga salvestamisel. Enamik tänapäevaseid redaktoreid toetab seda laienduste või pluginate abil.

## Co-op Translatori käivitamine

Co-op Translatori käivitamiseks Poetry abil oma keskkonnas järgi neid juhiseid:

1. Liigu kataloogi, kus soovid tõlketeste teha, või loo testimiseks ajutine kaust.

2. Käivita järgmine käsk. Asenda `-l ko` keelega, millesse soovid tõlkida. Lipp `-d` tähistab silumisrežiimi.

    ```bash
    poetry run co-op-translator translate -l ko -d
    ```

> [!NOTE]
> Veendu, et Poetry keskkond oleks aktiveeritud (poetry shell) enne käsu käivitamist.

## Uue keele lisamine

Ootame panuseid uute keelte toe lisamiseks. Enne PR-i avamist järgi alltoodud juhiseid, et ülevaatus kulgeks sujuvalt.

1. Lisa keel fondi vastendusse
   - Muuda faili `src/co_op_translator/fonts/font_language_mappings.yml`
   - Lisa kirje järgmiste andmetega:
     - `code`: ISO-laadne keelekood (nt `vi`)
     - `name`: kasutajasõbralik kuvanimi
     - `font`: fondifail, mis sisaldub paketis `src/co_op_translator/fonts/` ja toetab vastavat kirja
     - `rtl`: `true` kui kiri on paremalt vasakule, muul juhul `false`

2. Lisa vajalikud fondifailid (vajaduse korral)
   - Kui vaja on uut fonti, kontrolli selle litsentsi sobivust avatud lähtekoodiga levitamiseks
   - Lisa fondifail asukohta `src/co_op_translator/fonts/`

3. Kohapealne kontrollimine
   - Käivita tõlked väikese näidisega (vajaduse korral Markdowni, piltide ja märkmikega)
   - Kontrolli, et väljund kuvatakse korrektselt, sealhulgas fondid ja vajaduse korral paremalt vasakule paigutus

4. Uuenda dokumentatsiooni
   - Veendu, et keel oleks loetletud failis `docs/supported-languages.md`
   - Faili `docs/readme-languages-template.md` pole vaja muuta; see luuakse toetatud keelte loendi põhjal

5. Ava PR
   - Kirjelda lisatud keelt ja fondiga seotud/litsentsiküsimusi
   - Võimaluse korral lisa ekraanipildid renderdatud väljunditest

YAML-kirje näide:

```yaml
new_lang(code):
  name: "New Language"
  font: "NotoSans-Medium.ttf"
  rtl: false
```

### Testi uut keelt

Uut keelt saad testida järgmise käsuga:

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

## Hooldajad

### Kinnituse sõnum ja ühendamisstrateegia

Projekti kinnituste ajaloo ühtsuse ja selguse tagamiseks järgime kindlat kinnituse sõnumi vormingut **lõpliku kinnituse sõnumi jaoks** kui kasutad strateegiat **Squash and Merge** .

Kui tõmbetaotlus ((PR)) ühendatakse, liidetakse üksikud kinnitused üheks kinnituseks. Puhta ja ühtse ajaloo säilitamiseks peaks lõplik kinnituse sõnum järgima allolevat vormingut.

#### Kinnituse sõnumi vorming (Squash and Merge'i jaoks)

Kinnituse sõnumites kasutame järgmist vormingut:

```bash
<type>: <description> (#<PR number>)
```

- **tüüp**: Määrab kinnituse kategooria. Kasutame järgmisi tüüpe:
  - `Docs`: dokumentatsiooni uuendused.
  - `Build`: muudatused ehitussüsteemis või sõltuvustes, sealhulgas konfiguratsioonifailide, CI töövoogude või Dockerfile'i uuendused.
  - `Core`: projekti põhifunktsioonide või võimaluste muudatused, eelkõige need, mis puudutavad kataloogis `src/co_op_translator/core` asuvaid faile.

- **kirjeldus**: Muudatuse lühike kokkuvõte.
- **PR-i number**: Kinnitusega seotud tõmbetaotluse number.

**Näited**:

- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

> [!NOTE]
> Praegu lisatakse **`Docs`**, **`Core`**, ja **`Build`** eesliited PR-ide pealkirjadele automaatselt muudetud lähtekoodile lisatud siltide alusel. Kui õige silt on lisatud, pole PR-i pealkirja tavaliselt vaja käsitsi muuta. Pead vaid kontrollima, et kõik oleks õige ja eesliide oleks lisatud asjakohaselt.

#### Ühendamisstrateegia

Kasutame **Squash and Merge'i** tõmbetaotluste vaikeühendamisstrateegiana. See tagab, et kinnituse sõnumid järgivad meie vormingut ka siis, kui üksikud kinnitused seda ei tee.

**Põhjused**:

- Puhas ja lineaarne projekti ajalugu.
- Ühtne kinnituste sõnastus.
- Vähem müra väiksematest kinnitustest (nt „kirjaviga parandatud“).

Ühendamisel veendu, et lõplik kinnituse sõnum järgiks eespool kirjeldatud vormingut.

**Squash and Merge'i näide**
Kui PR sisaldab järgmisi kinnitusi:

- `fix typo`
- `update README`
- `adjust formatting`

tuleks need liita järgmiseks kinnituseks:
`Docs: Improve documentation clarity and formatting (#65)`

### Väljalaskeprotsess

Selles jaotises kirjeldatakse lihtsaimat viisi, kuidas hooldajad saavad avaldada Co-op Translatori uue väljalaske.

#### 1. Suurenda versiooninumbrit failis `pyproject.toml`

1. Otsusta järgmine versiooninumber (järgime semantilist versioonimist: `MAJOR.MINOR.PATCH`).
2. Muuda faili `pyproject.toml` ja uuenda `version` välja jaotises `[tool.poetry]`.
3. Ava eraldi tõmbetaotlus, mis muudab ainult versiooni (ja vajaduse korral automaatselt uuendatavaid lukustusfailide/metaandmeid).
4. Pärast ülevaatust kasuta strateegiat **Squash and Merge** ning veendu, et lõplik kinnituse sõnum järgiks eespool kirjeldatud vormingut.

#### 2. Loo GitHubi väljalase

Enne selle hoidla esimest usaldatud avaldamist seadista projekti jaoks PyPI Trusted Publishing, et GitHub Actionsi töövoog saaks vahetada GitHubi OIDC-identiteedi üleslaadimiseks PyPI-sse. See asendab avaldamise töövoos hoidlapõhised API-tokenid.

1. Ava GitHubi hoidla leht ja vali **Releases** → **Draft a new release**.
2. Loo uus silt (näiteks `v0.13.0`) harust `main` .
3. Määra väljalaske pealkirjaks sama versioon (näiteks `v0.13.0`).
4. Klõpsa **Generate release notes** muudatuste loendi automaatseks täitmiseks.
5. Soovi korral muuda teksti (näiteks, et esile tõsta äsja lisatud keelte tuge või olulisi muudatusi).
6. Avalda väljalase.
7. Veendu, et PyPI avaldamise töövoog lõpeks edukalt ja uus pakett ilmuks projekti lehele.
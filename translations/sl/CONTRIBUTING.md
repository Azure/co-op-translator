# Prispevanje k projektu Co-op Translator

## Vaš prvi prispevek: programiranje ni potrebno

Poznate jezik in ste opazili težavo v prevodu? Pomagate lahko, ne da bi namestili Python, konfigurirali API ali napisali poziv.

Odprite [poročilo o povratnih informacijah glede prevoda](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml) in navedite:

1. Kateri jezik pregledujete?
2. Kje ste našli težavo? Dodajte povezavo do dokumenta in razdelka.
3. Kaj pravita izvirno besedilo in trenutni prevod?
4. Kaj bi spremenili in zakaj? Če niste prepričani, opišite, kaj vas bega.

Pregledate lahko tudi predlog nekoga drugega: pojasnite, ali ohranja pomen, navedite kontekst ter omenite regionalne ali terminološke razlike. Za začetek zadostuje majhen primer. Uporabljajte javno dostopne odlomke in ne vključujte poverilnic ali zasebnih dokumentov.

Za popravek besedila, ki se nanaša na določen tečaj, uporabite postopek za prispevke tega tečaja. Če gre za ponavljajoče se vedenje prevoda, porušeno strukturo ali splošno uporabno jezikovno pravilo, to prijavite tukaj in dodajte povezavo do morebitne povezane težave s tečajem, namesto da kopirate celotno razpravo. Če niste prepričani, to povejte; vzdrževalci vam lahko pomagajo določiti obseg.

Oglejte si [Prispevanje jezikovnih izboljšav](docs/language-contributions.md) za primer prijave japonske skupnosti in obstoječega jezikovnega pravila. Prijavljanje primerov in njihov pregled sta dragocena prispevka, tudi če ne predložite spremembe kode. Vzdrževalci naj ob opisu popravkov, ki izhajajo iz tega, navedejo prijavitelje in pregledovalce.

## Sporazum za zahteve za vključitev

Projekt z veseljem sprejema prispevke in predloge. Za večino prispevkov se morate strinjati s
Licenčno pogodbo za sodelavce (CLA) in izjaviti, da imate pravico podeliti in da nam dejansko podeljujete
pravice za uporabo vašega prispevka. Podrobnosti so na voljo na https://cla.opensource.microsoft.com.

Ko oddate zahtevo za vključitev, bo bot CLA samodejno ugotovil, ali morate predložiti
CLA, in ustrezno označil zahtevo za vključitev (npr. preverjanje stanja, komentar). Preprosto upoštevajte navodila,
ki jih poda bot. To morate storiti samo enkrat za vse repozitorije, ki uporabljajo naš CLA.

## Nastavitev razvojnega okolja

Za nastavitev razvojnega okolja za ta projekt priporočamo uporabo orodja Poetry za upravljanje odvisnosti. Za upravljanje odvisnosti projekta uporabljamo `pyproject.toml` zato morate za namestitev odvisnosti uporabiti Poetry.

### Ustvarjanje navideznega okolja

#### Uporaba orodja pip

```bash
python -m venv .venv
```

#### Uporaba orodja Poetry

Poetry ob namestitvi odvisnosti ustvari in upravlja navidezno okolje projekta:

```bash
poetry install
```

### Aktiviranje navideznega okolja

#### Za pip in Poetry

- Windows:

    ```bash
    .venv\Scripts\activate.bat
    ```

- Mac/Linux:

    ```bash
    source .venv/bin/activate
    ```

#### Uporaba orodja Poetry

```bash
poetry shell
```

### Namestitev paketa in zahtevanih paketov

#### Uporaba orodja Poetry (iz datoteke pyproject.toml)

```bash
poetry install
```

### Ročno testiranje

Pred oddajo zahteve za vključitev je pomembno, da funkcionalnost prevajanja preizkusite z resnično dokumentacijo:

1. V korenskem imeniku ustvarite testni imenik:
    ```bash
    mkdir test_docs
    ```

2. V testni imenik kopirajte dokumentacijo Markdown in slike, ki jih želite prevesti. Na primer:
    ```bash
    cp /path/to/your/docs/*.md test_docs/
    cp /path/to/your/images/*.png test_docs/
    ```

3. Namestite paket lokalno:
    ```bash
    pip install -e .
    ```

4. Zaženite Co-op Translator za testne dokumente:
    ```bash
    python -m co_op_translator --language-codes ko --root-dir test_docs
    ```

5. Preverite prevedene datoteke v `test_docs/translations` in `test_docs/translated_images` ter preverite:
   - Kakovost prevoda
   - Pravilnost metapodatkovnih komentarjev
   - Ohranjeno strukturo izvirnega dokumenta Markdown
   - Pravilno delovanje povezav in slik

To ročno testiranje pomaga zagotoviti, da vaše spremembe dobro delujejo v resničnih okoliščinah.

### Spremenljivke okolja

1. Ustvarite datoteko `.env` v korenskem imeniku tako, da kopirate priloženo datoteko `.env.template` .
1. Vnesite spremenljivke okolja, kot je navedeno v navodilih.

> [!TIP]
>
> ### Dodatne možnosti za razvojno okolje
>
> Poleg lokalnega zagona projekta lahko za alternativno nastavitev razvojnega okolja uporabite tudi GitHub Codespaces ali VS Code Dev Containers.
>
> #### GitHub Codespaces
>
> Te vzorce lahko zaženete v navideznem okolju z GitHub Codespaces; dodatne nastavitve ali konfiguracija niso potrebne.
>
> Gumb bo v brskalniku odprl spletno različico VS Code:
>
> 1. Odprite predlogo (to lahko traja več minut):
>
>     [![Odprite v GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/azure/co-op-translator)
>
> #### Lokalni zagon z VS Code Dev Containers
>
> ⚠️ Ta možnost deluje samo, če ima Docker Desktop na voljo vsaj 16 GB RAM-a. Če imate manj kot 16 GB RAM-a, lahko poskusite z možnostjo [GitHub Codespaces](#github-codespaces) ali [jo nastavite lokalno](#development-environment-setup).
>
> Sorodna možnost je VS Code Dev Containers, ki odpre projekt v vašem lokalnem VS Code z uporabo razširitve [Dev Containers](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers):
>
> 1. Zaženite Docker Desktop (če še ni nameščen, ga namestite)
> 2. Odprite projekt:
>
>    [![Odpri v Dev Containers](https://img.shields.io/static/v1?style=for-the-badge&label=Dev%20Containers&message=Open&color=blue&logo=visualstudiocode)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/azure/co-op-translator)


### Slog kode

Uporabljamo [Black](https://github.com/psf/black) kot oblikovalnik kode Python, da ohranjamo dosleden slog kode v celotnem projektu. Black je nepopustljiv oblikovalnik kode, ki samodejno preoblikuje kodo Python v skladu s slogom Black.

Pri modulih za ponovno izvažanje paketov, kot je `__init__.py`, raje uporabite izrecne uvoze in izrecen seznam `__all__` namesto nadomestnih uvozov.

#### Konfiguracija

Konfiguracija Black je določena v naši datoteki `pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
```

#### Namestitev Black

Black lahko namestite z orodjem Poetry (priporočeno) ali pip:

##### Uporaba orodja Poetry

Black se namesti samodejno, ko nastavite razvojno okolje:
```bash
poetry install
```

##### Uporaba orodja pip

Če uporabljate pip, lahko Black namestite neposredno:
```bash
pip install black
```

#### Uporaba Black

##### Z orodjem Poetry

1. Oblikujte vse datoteke Python v projektu:
    ```bash
    poetry run black .
    ```

2. Oblikujte določeno datoteko ali imenik:
    ```bash
    poetry run black path/to/file_or_directory
    ```

##### Z orodjem pip

1. Oblikujte vse datoteke Python v projektu:
    ```bash
    black .
    ```

2. Oblikujte določeno datoteko ali imenik:
    ```bash
    black path/to/file_or_directory
    ```

> [!TIP]
> Priporočamo, da urejevalnik nastavite tako, da ob shranjevanju samodejno oblikuje kodo z Black. Večina sodobnih urejevalnikov to omogoča z razširitvami ali vtičniki.

## Zagon Co-op Translator

Za zagon Co-op Translator z orodjem Poetry v vašem okolju sledite tem korakom:

1. Pomaknite se do imenika, v katerem želite izvajati preizkuse prevajanja, ali ustvarite začasno mapo za testiranje.

2. Izvedite naslednji ukaz. Zamenjajte `-l ko` z jezikovno kodo jezika, v katerega želite prevajati. Zastavica `-d` označuje način za odpravljanje napak.

    ```bash
    poetry run co-op-translator translate -l ko -d
    ```

> [!NOTE]
> Pred zagonom ukaza se prepričajte, da je vaše okolje Poetry aktivirano (poetry shell) .

## Prispevanje novega jezika

Veseli bomo prispevkov, ki dodajo podporo za nove jezike. Preden odprete zahtevo za vključitev, opravite spodnje korake, da zagotovite nemoten pregled.

1. Dodajte jezik v preslikavo pisav
   - Uredite `src/co_op_translator/fonts/font_language_mappings.yml`
   - Dodajte vnos z naslednjimi podatki:
     - `code`: jezikovna koda, podobna kodi ISO (npr. `vi`)
     - `name`: človeku prijazno prikazno ime
     - `font`: pisava, vključena v `src/co_op_translator/fonts/` ki podpira pisavo
     - `rtl`: `true` če je zapis od desne proti levi, sicer `false`

2. Vključite zahtevane datoteke pisav (če so potrebne)
   - Če je potrebna nova pisava, preverite združljivost licence z distribucijo odprtokodne programske opreme
   - Dodajte datoteko pisave v `src/co_op_translator/fonts/`

3. Lokalno preverjanje
   - Zaženite prevode za majhen vzorec (po potrebi dokumente Markdown, slike in zvezke)
   - Preverite, ali je izhod pravilno upodobljen, vključno s pisavami in morebitno postavitvijo RTL

4. Posodobite dokumentacijo
   - Prepričajte se, da je jezik naveden v `docs/supported-languages.md`
   - Datoteke ni treba spreminjati `docs/readme-languages-template.md` ; ta se ustvari iz seznama podprtih jezikov

5. Odprite zahtevo za vključitev
   - Opišite dodani jezik in morebitne pomisleke glede/licenciranja pisave
   - Po možnosti priložite posnetke zaslona upodobljenih izhodov

Primer vnosa YAML:

```yaml
new_lang(code):
  name: "New Language"
  font: "NotoSans-Medium.ttf"
  rtl: false
```

### Preizkusite novi jezik

Novi jezik lahko preizkusite z zagonom naslednjega ukaza:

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

## Vzdrževalci

### Sporočila objav in strategija združevanja

Da bi zagotovili doslednost in jasnost zgodovine objav projekta, upoštevamo določeno obliko sporočil objav **za končno sporočilo objave** pri uporabi strategije **Squash and Merge** .

Ko je zahteva za vključitev (PR) združena, se posamezne objave združijo v eno samo objavo. Končno sporočilo objave mora biti oblikovano, kot je prikazano spodaj, da ostane zgodovina urejena in dosledna.

#### Oblika sporočila objave (za strategijo squash and merge)

Za sporočila objav uporabljamo naslednjo obliko:

```bash
<type>: <description> (#<PR number>)
```

- **vrsta**: Določa kategorijo objave. Uporabljamo naslednje vrste:
  - `Docs`: za posodobitve dokumentacije.
  - `Build`: za spremembe sistema gradnje ali odvisnosti, vključno s posodobitvami konfiguracijskih datotek, potekov CI ali datoteke Dockerfile.
  - `Core`: za spremembe osnovnega delovanja ali funkcij projekta, zlasti tiste, ki vključujejo datoteke v imeniku `src/co_op_translator/core` .

- **opis**: Kratek povzetek spremembe.
- **številka PR**: Številka zahteve za vključitev, povezane z objavo.

**Primeri**:

- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

> [!NOTE]
> Trenutno se predponi **`Docs`**, **`Core`**, in **`Build`** samodejno dodata naslovom zahtev za vključitev glede na oznake, uporabljene za spremenjeno izvorno kodo. Če je uporabljena ustrezna oznaka, naslova zahteve za vključitev običajno ni treba ročno posodobiti. Preveriti morate le, ali je vse pravilno in ali je predpona ustrezno ustvarjena.

#### Strategija združevanja

Kot privzeto strategijo za zahteve za vključitev uporabljamo **Squash and Merge** . Ta strategija zagotavlja, da so sporočila objav skladna z našo obliko, tudi če posamezne objave niso.

**Razlogi**:

- Urejena linearna zgodovina projekta.
- Doslednost sporočil objav.
- Manj šuma zaradi manjših objav (npr. »popravek tipkarske napake«).

Pri združevanju zagotovite, da končno sporočilo objave upošteva zgoraj opisano obliko.

**Primer strategije Squash and Merge**
Če zahteva za vključitev vsebuje naslednje objave:

- `fix typo`
- `update README`
- `adjust formatting`

jih združite v eno objavo:
`Docs: Improve documentation clarity and formatting (#65)`

### Postopek izdaje

V tem razdelku je opisan najpreprostejši način, kako lahko vzdrževalci objavijo novo izdajo Co-op Translator.

#### 1. Povečajte različico v `pyproject.toml`

1. Določite naslednjo številko različice (uporabljamo semantično različicanje: `MAJOR.MINOR.PATCH`).
2. Uredite `pyproject.toml` in posodobite polje `version` v razdelku `[tool.poetry]`.
3. Odprite namensko zahtevo za vključitev, ki spreminja samo različico (in morebitne samodejno posodobljene datoteke zaklepa/z metapodatki).
4. Po pregledu uporabite strategijo **Squash and Merge** ter poskrbite, da končno sporočilo objave upošteva zgoraj opisano obliko.

#### 2. Ustvarite izdajo GitHub

Pred prvo zaupanja vredno objavo iz tega repozitorija nastavite PyPI Trusted Publishing za projekt, da bo potek dela GitHub Actions lahko identiteto GitHub OIDC zamenjal za dovoljenje za prenos v PyPI. S tem se v poteku dela za objavo nadomestijo žetoni API, vezani na repozitorij.

1. Odprite stran repozitorija GitHub in izberite **Releases** → **Ustvari novo izdajo**.
2. Ustvarite novo oznako (na primer `v0.13.0`) iz veje `main` .
3. Za naslov izdaje nastavite isto različico (na primer `v0.13.0`).
4. Kliknite **Generate release notes** za samodejno izpolnitev dnevnika sprememb.
5. Po želji uredite besedilo (na primer, da izpostavite na novo podprte jezike ali pomembne spremembe).
6. Objavite izdajo.
7. Potrdite, da se je potek dela za objavo v PyPI uspešno izvedel in da se je novi paket pojavil na strani projekta.
# Doprinos projektu Co-op Translator

## Vaš prvi doprinos: nije potrebno programirati

Znate neki jezik i primijetili ste problem s prijevodom? Možete pomoći bez instaliranja Pythona, konfiguriranja API-ja ili pisanja prompta.

Otvorite [prijavu za povratne informacije o prijevodu](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml) i navedite:

1. Koji jezik pregledavate?
2. Gdje ste pronašli problem? Navedite poveznicu na dokument i odjeljak.
3. Što piše u izvornom tekstu, a što u trenutačnom prijevodu?
4. Što biste promijenili i zašto? Ako niste sigurni, opišite što vas zbunjuje.

Možete pregledati i tuđi prijedlog: objasnite čuva li značenje, navedite kontekst te spomenite regionalne razlike ili razlike u terminologiji. Za početak je dovoljan i mali primjer. Koristite javno dostupne izvatke i nemojte uključivati vjerodajnice ni privatne dokumente.

Za ispravak formulacije koji se odnosi na određeni tečaj upotrijebite postupak za doprinos tom tečaju. Za ponavljajuće probleme s prijevodom, neispravnu strukturu ili pravilo za jezik koje se može ponovno upotrijebiti, prijavite ih ovdje i dodajte poveznicu na sve povezane probleme tečaja umjesto da kopirate cijelu raspravu. Ako niste sigurni, recite to; održavatelji vam mogu pomoći odrediti opseg.

Pogledajte [Doprinos poboljšanjima jezika](docs/language-contributions.md) za prijavu japanske zajednice i primjer postojećeg jezičnog pravila. Prijavljivanje i pregledavanje primjera vrijedan je doprinos čak i ako ne pošaljete izmjenu koda. Održavatelji bi trebali navesti zasluge prijavitelja i recenzenata pri opisivanju proizašlih ispravaka.

## Ugovor za pull requestove

Ovaj projekt pozdravlja doprinose i prijedloge. Za većinu doprinosa potrebno je prihvatiti
Ugovor o licenci za doprinositelje (CLA) kojim izjavljujete da imate pravo dodijeliti nam, i da nam doista dodjeljujete,
prava na upotrebu vašeg doprinosa. Pojedinosti potražite na https://cla.opensource.microsoft.com.

Kada pošaljete pull request, CLA bot automatski će utvrditi trebate li dostaviti
CLA i primjereno označiti PR (npr. provjerom statusa ili komentarom). Samo slijedite upute
koje bot prikaže. To ćete morati učiniti samo jednom za sve repozitorije koji upotrebljavaju naš CLA.

## Postavljanje razvojnog okruženja

Za postavljanje razvojnog okruženja za ovaj projekt preporučujemo upotrebu Poetryja za upravljanje ovisnostima. Upotrebljavamo `pyproject.toml` za upravljanje ovisnostima projekta, stoga za njihovu instalaciju trebate upotrijebiti Poetry.

### Stvaranje virtualnog okruženja

#### Upotrebom pip-a

```bash
python -m venv .venv
```

#### Upotrebom Poetryja

Poetry stvara virtualno okruženje projekta i upravlja njime prilikom instalacije ovisnosti:

```bash
poetry install
```

### Aktiviranje virtualnog okruženja

#### Za pip i Poetry

- Windows:

    ```bash
    .venv\Scripts\activate.bat
    ```

- Mac/Linux:

    ```bash
    source .venv/bin/activate
    ```

#### Upotrebom Poetryja

```bash
poetry shell
```

### Instalacija paketa i potrebnih paketa

#### Upotrebom Poetryja (iz pyproject.toml)

```bash
poetry install
```

### Ručno testiranje

Prije slanja PR-a važno je testirati funkcionalnost prijevoda na stvarnoj dokumentaciji:

1. Stvorite testni direktorij u korijenskom direktoriju:
    ```bash
    mkdir test_docs
    ```

2. Kopirajte u testni direktorij dokumentaciju u Markdownu i slike koje želite prevesti. Na primjer:
    ```bash
    cp /path/to/your/docs/*.md test_docs/
    cp /path/to/your/images/*.png test_docs/
    ```

3. Instalirajte paket lokalno:
    ```bash
    pip install -e .
    ```

4. Pokrenite Co-op Translator na testnim dokumentima:
    ```bash
    python -m co_op_translator --language-codes ko --root-dir test_docs
    ```

5. Provjerite prevedene datoteke u `test_docs/translations` i `test_docs/translated_images` kako biste provjerili:
   - kvalitetu prijevoda
   - jesu li komentari metapodataka točni
   - je li sačuvana izvorna struktura Markdowna
   - rade li poveznice i slike ispravno

Ovo ručno testiranje pomaže osigurati da vaše izmjene dobro funkcioniraju u stvarnim okolnostima.

### Varijable okruženja

1. Stvorite datoteku `.env` u korijenskom direktoriju tako da kopirate priloženu `.env.template` datoteku.
1. Ispunite varijable okruženja prema uputama.

> [!TIP]
>
> ### Dodatne mogućnosti razvojnog okruženja
>
> Osim lokalnog pokretanja projekta, možete upotrijebiti i GitHub Codespaces ili VS Code Dev Containers kao alternativno razvojno okruženje.
>
> #### GitHub Codespaces
>
> Ovaj primjer možete pokrenuti virtualno pomoću GitHub Codespacesa; nisu potrebne dodatne postavke ni konfiguracija.
>
> Gumb će u vašem pregledniku otvoriti instancu VS Codea na webu:
>
> 1. Otvorite predložak (to može potrajati nekoliko minuta):
>
>     [![Otvori u GitHub Codespacesu](https://github.com/codespaces/badge.svg)](https://codespaces.new/azure/co-op-translator)
>
> #### Lokalno pokretanje pomoću VS Code Dev Containersa
>
> ⚠️ Ova će mogućnost funkcionirati samo ako je Docker Desktopu dodijeljeno najmanje 16 GB RAM-a. Ako imate manje od 16 GB RAM-a, možete isprobati mogućnost [GitHub Codespaces](#github-codespaces) ili [postaviti ga lokalno](#development-environment-setup).
>
> Srodna je mogućnost VS Code Dev Containers, koja će projekt otvoriti u vašem lokalnom VS Codeu pomoću proširenja [Dev Containers](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers):
>
> 1. Pokrenite Docker Desktop (instalirajte ga ako već nije instaliran)
> 2. Otvorite projekt:
>
>    [![Otvori u Dev Containersu](https://img.shields.io/static/v1?style=for-the-badge&label=Dev%20Containers&message=Open&color=blue&logo=visualstudiocode)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/azure/co-op-translator)


### Stil koda

Upotrebljavamo [Black](https://github.com/psf/black) kao alat za formatiranje Python koda kako bismo održali dosljedan stil koda u cijelom projektu. Black je nepopustljiv alat za formatiranje koda koji automatski preoblikuje Python kod kako bi bio usklađen sa stilom Black.

Za module koji ponovno izvoze pakete, kao što je `__init__.py`, radije upotrijebite eksplicitne uvoze i eksplicitan popis `__all__` umjesto uvoza zamjenskim znakom.

#### Konfiguracija

Konfiguracija alata Black navedena je u našoj datoteci `pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
```

#### Instalacija alata Black

Black možete instalirati pomoću Poetryja (preporučeno) ili pip-a:

##### Upotrebom Poetryja

Black se automatski instalira prilikom postavljanja razvojnog okruženja:
```bash
poetry install
```

##### Upotrebom pip-a

Ako upotrebljavate pip, Black možete instalirati izravno:
```bash
pip install black
```

#### Upotreba alata Black

##### Uz Poetry

1. Formatirajte sve Python datoteke u projektu:
    ```bash
    poetry run black .
    ```

2. Formatirajte određenu datoteku ili direktorij:
    ```bash
    poetry run black path/to/file_or_directory
    ```

##### Uz pip

1. Formatirajte sve Python datoteke u projektu:
    ```bash
    black .
    ```

2. Formatirajte određenu datoteku ili direktorij:
    ```bash
    black path/to/file_or_directory
    ```

> [!TIP]
> Preporučujemo da urednik postavite tako da automatski formatira kod pomoću alata Black pri spremanju. Većina suvremenih uređivača podržava tu mogućnost putem proširenja ili dodataka.

## Pokretanje alata Co-op Translator

Za pokretanje alata Co-op Translator pomoću Poetryja u vašem okruženju slijedite ove korake:

1. Idite u direktorij u kojem želite provoditi testove prijevoda ili stvorite privremenu mapu za testiranje.

2. Pokrenite sljedeću naredbu. Zamijenite `-l ko` kodom jezika na koji želite prevesti. Zastavica `-d` označava način rada za otklanjanje pogrešaka.

    ```bash
    poetry run co-op-translator translate -l ko -d
    ```

> [!NOTE]
> Provjerite je li vaše Poetry okruženje aktivirano (poetry shell) prije pokretanja naredbe.

## Dodavanje novog jezika

Pozdravljamo doprinose kojima se dodaje podrška za nove jezike. Prije otvaranja PR-a dovršite korake u nastavku kako biste olakšali pregled.

1. Dodajte jezik u mapiranje fontova
   - Uredite `src/co_op_translator/fonts/font_language_mappings.yml`
   - Dodajte unos koji sadrži:
     - `code`: jezični kod nalik ISO kodu (npr. `vi`)
     - `name`: ljudima razumljiv naziv za prikaz
     - `font`: font isporučen u `src/co_op_translator/fonts/` koji podržava pismo
     - `rtl`: `true` ako se piše zdesna nalijevo, a u suprotnom `false`

2. Uključite potrebne datoteke fontova (ako su potrebne)
   - Ako je potreban novi font, provjerite je li njegova licenca kompatibilna s distribucijom otvorenog koda
   - Dodajte datoteku fonta u `src/co_op_translator/fonts/`

3. Lokalna provjera
   - Pokrenite prijevode za mali uzorak (Markdown, slike i bilježnice prema potrebi)
   - Provjerite prikazuje li se izlaz ispravno, uključujući fontove i raspored zdesna nalijevo ako je primjenjivo

4. Ažurirajte dokumentaciju
   - Provjerite pojavljuje li se jezik u `docs/supported-languages.md`
   - Nisu potrebne izmjene `docs/readme-languages-template.md` ; generira se s popisa podržanih jezika

5. Otvorite PR
   - Opišite dodani jezik i sve pojedinosti o fontu/i njegovu licenciranju
   - Ako je moguće, priložite snimke zaslona prikazanog izlaza

Primjer unosa YAML-a:

```yaml
new_lang(code):
  name: "New Language"
  font: "NotoSans-Medium.ttf"
  rtl: false
```

### Testiranje novog jezika

Novi jezik možete testirati pokretanjem sljedeće naredbe:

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

## Održavatelji

### Poruka predaje i strategija spajanja

Kako bismo osigurali dosljednost i jasnoću povijesti predaja projekta, slijedimo određeni format poruke predaje **za završnu poruku predaje** pri upotrebi strategije **Squash and Merge** .

Kada se pull request (PR) spoji, pojedinačne će se predaje objediniti u jednu predaju. Završna poruka predaje trebala bi slijediti format u nastavku kako bi povijest bila uredna i dosljedna.

#### Format poruke predaje (za squash and merge)

Za poruke predaje upotrebljavamo sljedeći format:

```bash
<type>: <description> (#<PR number>)
```

- **vrsta**: Određuje kategoriju predaje. Upotrebljavamo sljedeće vrste:
  - `Docs`: za ažuriranja dokumentacije.
  - `Build`: za promjene povezane sa sustavom izgradnje ili ovisnostima, uključujući ažuriranja konfiguracijskih datoteka, tijekova rada CI-ja ili Dockerfilea.
  - `Core`: za izmjene temeljnih funkcija ili značajki projekta, osobito onih koje obuhvaćaju datoteke u direktoriju `src/co_op_translator/core` .

- **opis**: Sažet prikaz promjene.
- **broj PR-a**: Broj pull requesta povezanog s predajom.

**Primjeri**:

- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

> [!NOTE]
> Trenutačno se prefiksi **`Docs`**, **`Core`**, i **`Build`** automatski dodaju naslovima PR-ova na temelju oznaka primijenjenih na izmijenjeni izvorni kod. Ako je primijenjena ispravna oznaka, obično ne morate ručno ažurirati naslov PR-a. Trebate samo provjeriti je li sve točno i je li prefiks ispravno generiran.

#### Strategija spajanja

Upotrebljavamo strategiju **Squash and Merge** kao zadanu strategiju za pull requestove. Ta strategija osigurava da poruke predaja slijede naš format, čak i ako ga pojedinačne predaje ne slijede.

**Razlozi**:

- Čista, linearna povijest projekta.
- Dosljednost poruka predaje.
- Manje šuma zbog manjih predaja (npr. „ispravak tipfelera”).

Pri spajanju provjerite slijedi li završna poruka predaje gore opisani format poruke predaje.

**Primjer strategije Squash and Merge**
Ako PR sadrži sljedeće predaje:

- `fix typo`
- `update README`
- `adjust formatting`

Treba ih objediniti u:
`Docs: Improve documentation clarity and formatting (#65)`

### Postupak izdavanja

Ovaj odjeljak opisuje najjednostavniji način na koji održavatelji mogu objaviti novo izdanje alata Co-op Translator.

#### 1. Povećajte broj verzije u `pyproject.toml`

1. Odredite broj sljedeće verzije (slijedimo semantičko verzioniranje: `MAJOR.MINOR.PATCH`).
2. Uredite `pyproject.toml` i ažurirajte polje `version` u odjeljku `[tool.poetry]`.
3. Otvorite zaseban pull request koji mijenja samo verziju (i sve automatski ažurirane datoteke zaključavanja/metapodataka, ako postoje).
4. Nakon pregleda upotrijebite strategiju **Squash and Merge** i provjerite slijedi li završna poruka predaje gore opisani format.

#### 2. Stvorite izdanje na GitHubu

Prije prvog pouzdanog objavljivanja iz ovog repozitorija konfigurirajte PyPI Trusted Publishing za projekt kako bi tijek rada GitHub Actions mogao zamijeniti GitHubov OIDC identitet za prijenos na PyPI. Time se u tijeku rada za objavljivanje zamjenjuju API tokeni ograničeni na repozitorij.

1. Otvorite stranicu repozitorija na GitHubu i odaberite **Releases** → **Draft a new release**.
2. Stvorite novu oznaku (na primjer, `v0.13.0`) iz grane `main` .
3. Kao naslov izdanja postavite istu verziju (na primjer, `v0.13.0`).
4. Kliknite **Generate release notes** kako biste automatski popunili zapis promjena.
5. Po želji uredite tekst (na primjer, kako biste istaknuli novopodržane jezike ili važne promjene).
6. Objavite izdanje.
7. Potvrdite da je tijek rada za objavljivanje na PyPI-ju uspješno dovršen i da se novi paket pojavljuje na stranici projekta.
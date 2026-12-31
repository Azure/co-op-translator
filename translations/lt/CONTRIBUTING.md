# Prisidėjimas prie „Co-op Translator“

## Jūsų pirmasis indėlis: koduoti nereikia

Mokate kalbą ir pastebėjote vertimo problemą? Galite padėti neįdiegę „Python“, nesukonfigūravę API ir nerašydami raginimo.

Pateikite [vertimo atsiliepimo ataskaitą](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml) ir nurodykite:

1. Kurią kalbą peržiūrite?
2. Kur radote problemą? Pateikite dokumento nuorodą ir skyriaus pavadinimą.
3. Ką sako originalus tekstas ir dabartinis vertimas?
4. Ką pakeistumėte ir kodėl? Jei nesate tikri, apibūdinkite, kas neaišku.

Taip pat galite peržiūrėti kito asmens pasiūlymą: paaiškinkite, ar išsaugoma prasmė, pateikite kontekstą ir paminėkite regioninius ar terminologinius skirtumus. Pradžiai pakanka nedidelio pavyzdžio. Naudokite viešai prieinamas ištraukas ir neįtraukite prisijungimo duomenų ar privačių dokumentų.

Jei norite pataisyti konkretaus kurso formuluotę, vadovaukitės to kurso prisidėjimo procesu. Apie pasikartojančias vertimo problemas, sugadintą struktūrą ar pakartotinai taikomą kalbos taisyklę praneškite čia ir pateikite nuorodą į susijusią kurso problemą, o ne nukopijuokite visą diskusiją. Jei nesate tikri, taip ir pasakykite; prižiūrėtojai padės nustatyti problemos apimtį.

Žr. [Kalbos tobulinimo pasiūlymai](docs/language-contributions.md) japonų bendruomenės pranešimą ir esamos kalbos taisyklės pavyzdį. Pranešimai ir pavyzdžių peržiūra yra vertingi indėliai, net jei nepateikiate kodo pakeitimo. Aprašydami atliktus pataisymus, prižiūrėtojai turėtų padėkoti pranešimų autoriams ir peržiūrėtojams.

## Sutikimas dėl užklausų įtraukti pakeitimus

Šiame projekte laukiame indėlių ir pasiūlymų. Daugumai indėlių reikia sutikti su
Bendraautorio licencijos sutartimi (CLA) kuria patvirtinate, kad turite teisę suteikti mums ir iš tikrųjų suteikiate
teises naudoti jūsų indėlį. Daugiau informacijos rasite https://cla.opensource.microsoft.com.

Kai pateiksite užklausą įtraukti pakeitimus, CLA robotas automatiškai nustatys, ar jums reikia pateikti
CLA, ir atitinkamai pažymės užklausą (pvz., būsenos patikra, komentaras). Tiesiog vykdykite roboto pateiktas
instrukcijas. Tai reikės atlikti tik vieną kartą visoms saugykloms, kuriose naudojama mūsų CLA.

## Kūrimo aplinkos paruošimas

Šio projekto kūrimo aplinkai paruošti rekomenduojame naudoti „Poetry“ priklausomybėms tvarkyti. Naudojame `pyproject.toml` projekto priklausomybėms tvarkyti, todėl priklausomybėms įdiegti turėtumėte naudoti „Poetry“.

### Virtualiosios aplinkos kūrimas

#### Naudojant pip

```bash
python -m venv .venv
```

#### Naudojant „Poetry“

Įdiegus priklausomybes, „Poetry“ sukuria ir tvarko projekto virtualiąją aplinką:

```bash
poetry install
```

### Virtualiosios aplinkos aktyvinimas

#### Naudojant tiek pip, tiek „Poetry“

- „Windows“:

    ```bash
    .venv\Scripts\activate.bat
    ```

- „Mac“/„Linux“:

    ```bash
    source .venv/bin/activate
    ```

#### Naudojant „Poetry“

```bash
poetry shell
```

### Paketo ir reikalingų paketų diegimas

#### Naudojant „Poetry“ (iš pyproject.toml)

```bash
poetry install
```

### Rankinis testavimas

Prieš pateikiant PR, svarbu išbandyti vertimo funkciją su tikrais dokumentais:

1. Pagrindiniame kataloge sukurkite bandomąjį katalogą:
    ```bash
    mkdir test_docs
    ```

2. Nukopijuokite į bandomąjį katalogą norimus išversti „Markdown“ dokumentus ir vaizdus. Pavyzdžiui:
    ```bash
    cp /path/to/your/docs/*.md test_docs/
    cp /path/to/your/images/*.png test_docs/
    ```

3. Įdiekite paketą vietoje:
    ```bash
    pip install -e .
    ```

4. Paleiskite „Co-op Translator“ su bandomaisiais dokumentais:
    ```bash
    python -m co_op_translator --language-codes ko --root-dir test_docs
    ```

5. Patikrinkite išverstus failus kataloguose `test_docs/translations` ir `test_docs/translated_images` įsitikindami, kad:
   - Vertimo kokybė tinkama
   - Metaduomenų komentarai teisingi
   - Išsaugota pradinė „Markdown“ struktūra
   - Nuorodos ir vaizdai veikia tinkamai

Šis rankinis testavimas padeda įsitikinti, kad pakeitimai gerai veikia realiomis sąlygomis.

### Aplinkos kintamieji

1. Pagrindiniame kataloge sukurkite `.env` failą, nukopijuodami pateiktą `.env.template` failą.
1. Vadovaudamiesi nurodymais užpildykite aplinkos kintamuosius.

> [!TIP]
>
> ### Papildomos kūrimo aplinkos parinktys
>
> Projektą galite vykdyti ne tik vietoje, bet ir naudoti „GitHub Codespaces“ arba „VS Code Dev Containers“ kaip alternatyvią kūrimo aplinką.
>
> #### „GitHub Codespaces“
>
> Šį pavyzdį galite paleisti virtualiai naudodami „GitHub Codespaces“; papildomų nustatymų ar paruošimo nereikia.
>
> Mygtuku naršyklėje atidarysite žiniatinklio „VS Code“ aplinką:
>
> 1. Atidarykite šabloną (tai gali užtrukti kelias minutes):
>
>     [![Atidaryti „GitHub Codespaces“](https://github.com/codespaces/badge.svg)](https://codespaces.new/azure/co-op-translator)
>
> #### Vietinis paleidimas naudojant „VS Code Dev Containers“
>
> ⚠️ Ši parinktis veiks tik jei „Docker Desktop“ skirta bent 16 GB RAM. Jei turite mažiau nei 16 GB RAM, galite išbandyti [„GitHub Codespaces“ parinktį](#github-codespaces) arba [paruošti aplinką vietoje](#development-environment-setup).
>
> Kita galimybė – „VS Code Dev Containers“, kuri leis atidaryti projektą vietiniame „VS Code“, naudojant [„Dev Containers“ plėtinį](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers):
>
> 1. Paleiskite „Docker Desktop“ (jei dar neįdiegta, įdiekite)
> 2. Atidarykite projektą:
>
>    [![Atidaryti „Dev Containers“ aplinkoje](https://img.shields.io/static/v1?style=for-the-badge&label=Dev%20Containers&message=Open&color=blue&logo=visualstudiocode)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/azure/co-op-translator)


### Kodo stilius

Naudojame [„Black“](https://github.com/psf/black) kaip „Python“ kodo formatavimo priemonę, kad visame projekte būtų išlaikytas nuoseklus kodo stilius. „Black“ yra griežta kodo formatavimo priemonė, kuri automatiškai performatuoja „Python“ kodą pagal „Black“ stilių.

Pakartotinio eksportavimo moduliuose, pavyzdžiui, `__init__.py`, pirmenybę teikite aiškiems importams ir aiškiam `__all__` sąrašui, o ne pakaitos simbolių importams.

#### Konfigūracija

„Black“ konfigūracija nurodyta faile `pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
```

#### „Black“ diegimas

„Black“ galite įdiegti naudodami „Poetry“ (rekomenduojama) arba pip:

##### Naudojant „Poetry“

„Black“ įdiegiamas automatiškai, kai paruošiate kūrimo aplinką:
```bash
poetry install
```

##### Naudojant pip

Jei naudojate pip, galite įdiegti „Black“ tiesiogiai:
```bash
pip install black
```

#### „Black“ naudojimas

##### Su „Poetry“

1. Suformatuokite visus projekto „Python“ failus:
    ```bash
    poetry run black .
    ```

2. Suformatuokite konkretų failą arba katalogą:
    ```bash
    poetry run black path/to/file_or_directory
    ```

##### Su pip

1. Suformatuokite visus projekto „Python“ failus:
    ```bash
    black .
    ```

2. Suformatuokite konkretų failą arba katalogą:
    ```bash
    black path/to/file_or_directory
    ```

> [!TIP]
> Rekomenduojame sukonfigūruoti redaktorių taip, kad išsaugojant failą jis automatiškai formatuotų kodą naudodamas „Black“. Dauguma šiuolaikinių redaktorių tai palaiko per plėtinius arba papildinius.

## „Co-op Translator“ paleidimas

Norėdami paleisti „Co-op Translator“ savo aplinkoje naudodami „Poetry“, atlikite šiuos veiksmus:

1. Pereikite į katalogą, kuriame norite atlikti vertimo bandymus, arba bandymams sukurkite laikiną aplanką.

2. Vykdykite šią komandą. Pakeiskite `-l ko` kalbos kodu, į kurią norite versti. Žyma `-d` nurodo derinimo režimą.

    ```bash
    poetry run co-op-translator translate -l ko -d
    ```

> [!NOTE]
> Įsitikinkite, kad „Poetry“ aplinka aktyvinta (poetry shell) prieš vykdydami komandą.

## Prisidėkite prie naujos kalbos

Laukiame indėlių, kuriais pridedamas naujų kalbų palaikymas. Prieš atidarydami PR, atlikite toliau nurodytus veiksmus, kad peržiūra vyktų sklandžiai.

1. Įtraukite kalbą į šriftų susiejimo sąrašą
   - Redaguokite `src/co_op_translator/fonts/font_language_mappings.yml`
   - Pridėkite įrašą, kuriame būtų:
     - `code`: į ISO panašus kalbos kodas (pvz., `vi`)
     - `name`: žmonėms suprantamas rodomas pavadinimas
     - `font`: šriftas, pateikiamas su `src/co_op_translator/fonts/` ir palaikantis rašto sistemą
     - `rtl`: `true` jei rašoma iš dešinės į kairę, kitu atveju `false`

2. Įtraukite reikalingus šriftų failus (jei reikia)
   - Jei reikia naujo šrifto, patikrinkite, ar jo licencija suderinama su platinimu kaip atvirojo kodo
   - Pridėkite šrifto failą į `src/co_op_translator/fonts/`

3. Vietinis patikrinimas
   - Paleiskite vertimą nedideliam pavyzdžiui (atitinkamai pasirinkdami „Markdown“, vaizdus ir bloknotus)
   - Patikrinkite, ar rezultatas atvaizduojamas teisingai, įskaitant šriftus ir, jei taikoma, RTL išdėstymą

4. Atnaujinkite dokumentaciją
   - Įsitikinkite, kad kalba įtraukta į `docs/supported-languages.md`
   - Keisti `docs/readme-languages-template.md` nereikia; jis generuojamas iš palaikomų kalbų sąrašo

5. Atidarykite PR
   - Aprašykite pridėtą kalbą ir šriftų/licencijavimo aspektus
   - Jei įmanoma, pridėkite atvaizduotų rezultatų ekrano kopijas

YAML įrašo pavyzdys:

```yaml
new_lang(code):
  name: "New Language"
  font: "NotoSans-Medium.ttf"
  rtl: false
```

### Išbandykite naują kalbą

Naują kalbą galite išbandyti vykdydami šią komandą:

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

## Prižiūrėtojai

### Įrašo pranešimas ir sujungimo strategija

Siekdami užtikrinti nuoseklią ir aiškią projekto įrašų istoriją, naudojame konkretų įrašo pranešimo formatą **galutiniam įrašo pranešimui** kai naudojama **„Squash and Merge“** strategija.

Kai užklausa įtraukti pakeitimus (PR) sujungiama, atskiri įrašai sujungiami į vieną. Kad istorija būtų tvarkinga ir nuosekli, galutinis įrašo pranešimas turi atitikti toliau pateiktą formatą.

#### Įrašo pranešimo formatas (sujungiant „Squash and Merge“ būdu)

Įrašų pranešimams naudojame tokį formatą:

```bash
<type>: <description> (#<PR number>)
```

- **tipas**: Nurodo įrašo kategoriją. Naudojame šiuos tipus:
  - `Docs`: dokumentacijos atnaujinimams.
  - `Build`: pakeitimams, susijusiems su kūrimo sistema ar priklausomybėmis, įskaitant konfigūracijos failų, CI procesų ar „Dockerfile“ atnaujinimus.
  - `Core`: pagrindinių projekto funkcijų ar galimybių pakeitimams, ypač susijusiems su failais, esančiais kataloge `src/co_op_translator/core` .

- **aprašas**: Trumpa pakeitimo santrauka.
- **PR numeris**: Su įrašu susijusios užklausos įtraukti pakeitimus numeris.

**Pavyzdžiai**:

- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

> [!NOTE]
> Šiuo metu **`Docs`**, **`Core`**, ir **`Build`** priešdėliai automatiškai pridedami prie PR pavadinimų pagal pakeistam šaltinio kodui priskirtas žymas. Jei priskirta tinkama žyma, PR pavadinimo paprastai nereikia atnaujinti rankiniu būdu. Tereikia patikrinti, ar viskas teisinga ir ar priešdėlis tinkamai sugeneruotas.

#### Sujungimo strategija

Naudojame **„Squash and Merge“** kaip numatytąją užklausų įtraukti pakeitimus sujungimo strategiją. Taip užtikrinama, kad įrašų pranešimai atitiktų mūsų formatą, net jei atskiri įrašai jo neatitinka.

**Priežastys**:

- Tvarkinga, nuosekli projekto istorija.
- Nuoseklūs įrašų pranešimai.
- Mažiau smulkių įrašų keliamo triukšmo (pvz., „rašybos klaidos taisymas“).

Sujungdami įsitikinkite, kad galutinis įrašo pranešimas atitinka pirmiau aprašytą formatą.

**„Squash and Merge“ pavyzdys**
Jei PR yra šie įrašai:

- `fix typo`
- `update README`
- `adjust formatting`

juos reikėtų sujungti į:
`Docs: Improve documentation clarity and formatting (#65)`

### Leidimo procesas

Šiame skyriuje aprašomas paprasčiausias būdas prižiūrėtojams paskelbti naują „Co-op Translator“ leidimą.

#### 1. Padidinkite versiją faile `pyproject.toml`

1. Nuspręskite, koks bus kitas versijos numeris (laikomės semantinio versijavimo: `MAJOR.MINOR.PATCH`).
2. Redaguokite `pyproject.toml` ir atnaujinkite `version` laukelį, esantį skiltyje `[tool.poetry]`.
3. Atidarykite atskirą užklausą įtraukti pakeitimus, kurioje keičiama tik versija (ir visi automatiškai atnaujinami užrakinimo/metaduomenų failai, jei tokių yra).
4. Po peržiūros naudokite **„Squash and Merge“** ir įsitikinkite, kad galutinis įrašo pranešimas atitinka pirmiau aprašytą formatą.

#### 2. Sukurkite „GitHub“ leidimą

Prieš pirmą kartą patikimai paskelbdami paketą iš šios saugyklos, sukonfigūruokite projektui „PyPI Trusted Publishing“, kad „GitHub Actions“ darbo eiga galėtų apsikeisti „GitHub“ OIDC tapatybe įkėlimui į „PyPI“. Taip leidybos darbo eigoje nebereikės saugyklos lygmens API prieigos raktų.

1. Atidarykite „GitHub“ saugyklos puslapį ir pasirinkite **Leidimai** → **Sukurti naują leidimo juodraštį**.
2. Sukurkite naują žymą (pavyzdžiui, `v0.13.0`) iš šakos `main` .
3. Nustatykite tokį patį leidimo pavadinimą kaip versijos numeris (pavyzdžiui, `v0.13.0`).
4. Spustelėkite **Generuoti leidimo pastabas** kad pakeitimų žurnalas būtų užpildytas automatiškai.
5. Jei norite, redaguokite tekstą (pavyzdžiui, pabrėžkite naujai palaikomas kalbas arba svarbius pakeitimus).
6. Paskelbkite leidimą.
7. Patikrinkite, ar „PyPI“ paskelbimo darbo eiga sėkmingai baigta ir ar naujas paketas rodomas projekto puslapyje.
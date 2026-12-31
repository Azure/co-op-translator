# Osallistuminen Co-op Translator -projektiin

## Ensimmäinen kontribuutiosi: koodausta ei tarvita

Osaatko jotakin kieltä ja huomasit käännösongelman? Voit auttaa asentamatta Pythonia, määrittämättä API:a tai kirjoittamatta kehotetta.

Avaa [käännöspalauteraportti](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml) ja kerro:

1. Mitä kieltä tarkastelet?
2. Mistä löysit ongelman? Lisää dokumentin linkki ja osio.
3. Mitä alkuperäisessä tekstissä ja nykyisessä käännöksessä sanotaan?
4. Mitä muuttaisit ja miksi? Jos et ole varma, kuvaile sen sijaan, mikä on epäselvää.

Voit myös tarkastella jonkun toisen ehdotusta: kerro, säilyttääkö se merkityksen, anna taustatietoa ja mainitse alueelliset tai terminologiset erot. Pieni esimerkki riittää alkuun. Käytä julkisia tekstikatkelmia äläkä sisällytä tunnistetietoja tai yksityisiä asiakirjoja.

Jos korjaus koskee tietyn kurssin sanamuotoa, käytä kyseisen kurssin kontribuutioprosessia. Ilmoita täällä toistuvasta käännöskäyttäytymisestä, rakenteen rikkoutumisesta tai uudelleenkäytettävästä kielisäännöstä ja linkitä siihen liittyvä kurssin ongelma sen sijaan, että kopioisit koko keskustelun. Jos et ole varma, kerro se; ylläpitäjät voivat auttaa määrittämään asian laajuuden.

Katso [Kieliparannusten tekeminen](docs/language-contributions.md) japaninkielinen yhteisöraportti ja esimerkki olemassa olevasta kielisäännöstä. Esimerkkien ilmoittaminen ja tarkistaminen ovat arvokkaita kontribuutioita, vaikka et tekisi koodimuutoksia. Ylläpitäjien tulisi mainita ilmoittajat ja tarkistajat kertoessaan tehdyistä korjauksista.

## Pull request -sopimus

Tämä projekti toivottaa kontribuutiot ja ehdotukset tervetulleiksi. Useimmat kontribuutiot edellyttävät, että hyväksyt
Contributor License Agreement -sopimuksen (CLA:n) , jossa ilmoitat, että sinulla on oikeus myöntää meille ja tosiasiallisesti myönnät meille
oikeudet käyttää kontribuutiotasi. Lisätietoja on osoitteessa https://cla.opensource.microsoft.com.

Kun lähetät pull requestin, CLA-botti selvittää automaattisesti, tarvitseeko sinun toimittaa
CLA, ja merkitsee pull requestin asianmukaisesti (esim. tilatarkistuksella tai kommentilla). Noudata vain
botin antamia ohjeita. Tämä tarvitsee tehdä vain kerran kaikissa CLA:tamme käyttävissä repositorioissa.

## Kehitysympäristön määritys

Suosittelemme käyttämään Poetrya tämän projektin kehitysympäristön määrittämiseen ja riippuvuuksien hallintaan. Käytämme `pyproject.toml` projektin riippuvuuksien hallintaan, joten riippuvuudet tulee asentaa Poetryn avulla.

### Luo virtuaaliympäristö

#### pipin käyttäminen

```bash
python -m venv .venv
```

#### Poetryn käyttäminen

Poetry luo ja hallinnoi projektin virtuaaliympäristöä riippuvuuksia asennettaessa:

```bash
poetry install
```

### Aktivoi virtuaaliympäristö

#### Sekä pipille että Poetrylle

- Windows:

    ```bash
    .venv\Scripts\activate.bat
    ```

- Mac/Linux:

    ```bash
    source .venv/bin/activate
    ```

#### Poetryn käyttäminen

```bash
poetry shell
```

### Paketin ja vaadittujen pakettien asentaminen

#### Poetryn käyttäminen (tiedostosta pyproject.toml)

```bash
poetry install
```

### Manuaalinen testaus

Ennen pull requestin lähettämistä on tärkeää testata käännöstoiminto oikeiden dokumenttien avulla:

1. Luo testihakemisto juurihakemistoon:
    ```bash
    mkdir test_docs
    ```

2. Kopioi testihakemistoon käännettävät Markdown-dokumentit ja kuvat. Esimerkiksi:
    ```bash
    cp /path/to/your/docs/*.md test_docs/
    cp /path/to/your/images/*.png test_docs/
    ```

3. Asenna paketti paikallisesti:
    ```bash
    pip install -e .
    ```

4. Suorita Co-op Translator testidokumenteillasi:
    ```bash
    python -m co_op_translator --language-codes ko --root-dir test_docs
    ```

5. Tarkista käännetyt tiedostot kansioissa `test_docs/translations` ja `test_docs/translated_images` varmistaaksesi seuraavat asiat:
   - Käännöksen laatu
   - Metatietokommentit ovat oikein
   - Alkuperäinen Markdown-rakenne säilyy
   - Linkit ja kuvat toimivat oikein

Tämä manuaalinen testaus auttaa varmistamaan, että muutoksesi toimivat hyvin käytännön tilanteissa.

### Ympäristömuuttujat

1. Luo `.env` tiedosto juurihakemistoon kopioimalla mukana toimitettu `.env.template` tiedosto.
1. Täytä ympäristömuuttujat annettujen ohjeiden mukaan.

> [!TIP]
>
> ### Muita kehitysympäristövaihtoehtoja
>
> Sen lisäksi, että suoritat projektia paikallisesti, voit käyttää vaihtoehtoisena kehitysympäristönä myös GitHub Codespacesia tai VS Code Dev Containersia.
>
> #### GitHub Codespaces
>
> Voit suorittaa nämä esimerkit virtuaalisesti GitHub Codespacesin avulla. Lisäasetuksia tai -määrityksiä ei tarvita.
>
> Painike avaa selaimessasi verkkopohjaisen VS Code -instanssin:
>
> 1. Avaa mallipohja (tämä voi kestää useita minuutteja):
>
>     [![Avaa GitHub Codespacesissa](https://github.com/codespaces/badge.svg)](https://codespaces.new/azure/co-op-translator)
>
> #### Suorittaminen paikallisesti VS Code Dev Containersin avulla
>
> ⚠️ Tämä vaihtoehto toimii vain, jos Docker Desktopille on varattu vähintään 16 Gt RAM-muistia. Jos RAM-muistia on alle 16 Gt, voit kokeilla [GitHub Codespaces -vaihtoehtoa](#github-codespaces) tai [määrittää sen paikallisesti](#development-environment-setup).
>
> Toinen vaihtoehto on VS Code Dev Containers, jonka avulla projekti avataan paikallisessa VS Codessa käyttämällä [Dev Containers -laajennusta](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers):
>
> 1. Käynnistä Docker Desktop (asenna se, jos sitä ei ole vielä asennettu)
> 2. Avaa projekti:
>
>    [![Avaa Dev Containersissa](https://img.shields.io/static/v1?style=for-the-badge&label=Dev%20Containers&message=Open&color=blue&logo=visualstudiocode)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/azure/co-op-translator)


### Koodityyli

Käytämme [Blackia](https://github.com/psf/black) Python-koodin muotoilijana, jotta koodityyli pysyy yhtenäisenä koko projektissa. Black on tinkimätön koodinmuotoilija, joka muotoilee Python-koodin automaattisesti Black-koodityylin mukaiseksi.

Esimerkiksi pakettien uudelleenvientimoduuleissa, kuten `__init__.py`, suosi eksplisiittisiä tuonteja ja eksplisiittistä `__all__` luetteloa jokerimerkkituontien sijaan.

#### Määritys

Blackin määritys on määritetty tiedostossamme `pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
```

#### Blackin asentaminen

Blackin voi asentaa joko Poetrylla ((suositeltu)) tai pipillä:

##### Poetrya käytettäessä

Black asennetaan automaattisesti, kun määrität kehitysympäristön:
```bash
poetry install
```

##### pipiä käytettäessä

Jos käytät pipiä, voit asentaa Blackin suoraan:
```bash
pip install black
```

#### Blackin käyttäminen

##### Poetrylla

1. Muotoile projektin kaikki Python-tiedostot:
    ```bash
    poetry run black .
    ```

2. Muotoile tietty tiedosto tai hakemisto:
    ```bash
    poetry run black path/to/file_or_directory
    ```

##### pipillä

1. Muotoile projektin kaikki Python-tiedostot:
    ```bash
    black .
    ```

2. Muotoile tietty tiedosto tai hakemisto:
    ```bash
    black path/to/file_or_directory
    ```

> [!TIP]
> Suosittelemme määrittämään editorin muotoilemaan koodin automaattisesti Blackilla tallennuksen yhteydessä. Useimmat nykyaikaiset editorit tukevat tätä laajennusten tai lisäosien avulla.

## Co-op Translatorin suorittaminen

Suorita Co-op Translator ympäristössäsi Poetryn avulla seuraavasti:

1. Siirry hakemistoon, jossa haluat tehdä käännöstestejä, tai luo testausta varten väliaikainen kansio.

2. Suorita seuraava komento. Korvaa `-l ko` kielellä, jolle haluat kääntää. Valitsin `-d` ilmaisee virheenkorjaustilan.

    ```bash
    poetry run co-op-translator translate -l ko -d
    ```

> [!NOTE]
> Varmista, että Poetry-ympäristösi on aktivoitu (poetry shell) ennen komennon suorittamista.

## Lisää uusi kieli

Otamme mielellämme vastaan kontribuutioita, jotka lisäävät tuen uusille kielille. Suorita seuraavat vaiheet ennen pull requestin avaamista, jotta tarkistus sujuu ongelmitta.

1. Lisää kieli fonttikartoitukseen
   - Muokkaa tiedostoa `src/co_op_translator/fonts/font_language_mappings.yml`
   - Lisää merkintä, joka sisältää seuraavat tiedot:
     - `code`: ISO-tyyppinen kielikoodi (esim. `vi`)
     - `name`: Käyttäjäystävällinen näyttönimi
     - `font`: Fontti, joka sisältyy pakettiin `src/co_op_translator/fonts/` ja tukee kirjoitusjärjestelmää
     - `rtl`: `true` jos kirjoitussuunta on oikealta vasemmalle, muussa tapauksessa `false`

2. Lisää vaaditut fonttitiedostot (tarvittaessa)
   - Jos tarvitaan uusi fontti, varmista, että sen lisenssi soveltuu avoimen lähdekoodin jakeluun
   - Lisää fonttitiedosto kohteeseen `src/co_op_translator/fonts/`

3. Paikallinen tarkistus
   - Suorita käännökset pienelle näytteelle (tarvittaessa Markdown-tiedostoille, kuville ja muistikirjoille)
   - Varmista, että tuloste näkyy oikein, mukaan lukien fontit ja mahdollinen RTL-asettelu

4. Päivitä dokumentaatio
   - Varmista, että kieli näkyy tiedostossa `docs/supported-languages.md`
   - Tiedostoon `docs/readme-languages-template.md` ei tarvitse tehdä muutoksia; se luodaan tuettujen kielten luettelosta

5. Avaa pull request
   - Kuvaile lisätty kieli ja mahdolliset fonttien/lisensointiin liittyvät seikat
   - Liitä mahdollisuuksien mukaan kuvakaappauksia renderöidyistä tulosteista

Esimerkki YAML-merkinnästä:

```yaml
new_lang(code):
  name: "New Language"
  font: "NotoSans-Medium.ttf"
  rtl: false
```

### Testaa uusi kieli

Voit testata uutta kieltä suorittamalla seuraavan komennon:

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

## Ylläpitäjät

### Commit-viesti ja yhdistämisstrategia

Projektin commit-historian johdonmukaisuuden ja selkeyden varmistamiseksi noudatamme tiettyä commit-viestimuotoa **lopullisessa commit-viestissä** käytettäessä **Squash and Merge -strategiaa** .

Kun pull request ((PR)) yhdistetään, yksittäiset commitit yhdistetään yhdeksi commitiksi. Lopullisen commit-viestin tulee noudattaa alla olevaa muotoa, jotta historia pysyy selkeänä ja johdonmukaisena.

#### Commit-viestin muoto (squash and merge -yhdistämistä varten)

Käytämme commit-viesteissä seuraavaa muotoa:

```bash
<type>: <description> (#<PR number>)
```

- **tyyppi**: Määrittää commitin luokan. Käytämme seuraavia tyyppejä:
  - `Docs`: Dokumentaatiopäivitykset.
  - `Build`: Koontijärjestelmään tai riippuvuuksiin liittyvät muutokset, mukaan lukien määritystiedostojen, CI-työnkulkujen tai Dockerfilen päivitykset.
  - `Core`: Projektin ydintoimintojen tai ominaisuuksien muutokset, erityisesti sellaisiin tiedostoihin liittyvät muutokset, jotka sijaitsevat `src/co_op_translator/core` hakemistossa.

- **kuvaus**: Muutoksen ytimekäs yhteenveto.
- **PR-numero**: Commitiin liittyvän pull requestin numero.

**Esimerkkejä**:

- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

> [!NOTE]
> Tällä hetkellä **`Docs`**, **`Core`**, ja **`Build`** etuliitteet lisätään automaattisesti PR-otsikoihin muokattuun lähdekoodiin lisättyjen tunnisteiden perusteella. Kun oikea tunniste on lisätty, PR-otsikkoa ei yleensä tarvitse päivittää käsin. Sinun tarvitsee vain varmistaa, että kaikki on oikein ja etuliite on muodostettu asianmukaisesti.

#### Yhdistämisstrategia

Käytämme **Squash and Merge -strategiaa** pull requestien oletusstrategiana. Näin commit-viestit noudattavat muotoamme, vaikka yksittäiset commitit eivät sitä tekisi.

**Perustelut**:

- Selkeä ja lineaarinen projektihistoria.
- Yhdenmukaiset commit-viestit.
- Vähemmän kohinaa pienistä commit-muutoksista (esim. ”korjaa kirjoitusvirhe”).

Varmista yhdistämisen yhteydessä, että lopullinen commit-viesti noudattaa yllä kuvattua commit-viestimuotoa.

**Esimerkki Squash and Merge -yhdistämisestä**
Jos PR sisältää seuraavat commitit:

- `fix typo`
- `update README`
- `adjust formatting`

Ne tulisi yhdistää seuraavaksi commitiksi:
`Docs: Improve documentation clarity and formatting (#65)`

### Julkaisuprosessi

Tässä osiossa kuvataan ylläpitäjille yksinkertaisin tapa julkaista uusi Co-op Translator -versio.

#### 1. Päivitä versionumero tiedostossa `pyproject.toml`

1. Valitse seuraava versionumero (noudatamme semanttista versiointia: `MAJOR.MINOR.PATCH`).
2. Muokkaa tiedostoa `pyproject.toml` ja päivitä kenttä `version` kohdassa `[tool.poetry]`.
3. Avaa erillinen pull request, jossa muutetaan vain versiota (sekä mahdollisia automaattisesti päivittyviä lukitustiedostoja/, jos niitä on).
4. Tarkistuksen jälkeen käytä strategiaa **Squash and Merge** ja varmista, että lopullinen commit-viesti noudattaa yllä kuvattua muotoa.

#### 2. Luo GitHub-julkaisu

Ennen kuin julkaiset tästä repositoriosta ensimmäisen luotetun julkaisun, määritä projektille PyPI Trusted Publishing, jotta GitHub Actions -työnkulku voi vaihtaa GitHubin OIDC-identiteetin PyPI-lataukseen. Tämä korvaa julkaisutyönkulussa käytettävät repositoriokohtaiset API-tunnisteet.

1. Siirry GitHub-repositorion sivulle ja avaa **Releases** → **Draft a new release**.
2. Luo uusi tunniste (esimerkiksi `v0.13.0`) haarasta `main` .
3. Aseta julkaisun otsikoksi sama versio (esimerkiksi `v0.13.0`).
4. Valitse **Generate release notes** täyttääksesi muutoslokin automaattisesti.
5. Muokkaa tekstiä halutessasi (esimerkiksi korostaaksesi uusia tuettuja kieliä tai tärkeitä muutoksia).
6. Julkaise julkaisu.
7. Varmista, että PyPI-julkaisutyönkulku onnistuu ja uusi paketti näkyy projektin sivulla.
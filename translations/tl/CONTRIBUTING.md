# Pag-aambag sa Co-op Translator

## Ang una mong ambag: hindi kailangan ng pagko-code

Marunong ka ba ng isang wika at may napansin kang problema sa pagsasalin? Makakatulong ka nang hindi nag-i-install ng Python, nagko-configure ng API, o sumusulat ng prompt.

Magbukas ng [ulat ng puna sa pagsasalin](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml) at ibahagi ang sumusunod:

1. Aling wika ang sinusuri mo?
2. Saan mo nakita ang problema? Magsama ng link sa dokumento at seksyon.
3. Ano ang sinasabi ng orihinal na teksto at ng kasalukuyang salin?
4. Ano ang babaguhin mo, at bakit? Kung hindi ka sigurado, ilarawan na lang kung ano ang nakalilito.

Maaari mo ring suriin ang mungkahi ng iba: ipaliwanag kung napapanatili nito ang kahulugan, magbigay ng konteksto, at banggitin ang mga pagkakaiba sa rehiyon o terminolohiya. Sapat na ang isang maliit na halimbawa para makapagsimula. Gumamit ng mga pampublikong sipi at huwag magsama ng mga kredensyal o pribadong dokumento.

Para sa pagwawasto ng pananalitang partikular sa isang kurso, gamitin ang proseso ng pag-aambag ng kursong iyon. Para sa paulit-ulit na gawi sa pagsasalin, sirang estruktura, o panuntunan sa wika na maaaring magamit muli, iulat ito rito at maglagay ng link sa anumang kaugnay na isyu ng kurso sa halip na kopyahin ang buong talakayan. Kung hindi ka sigurado, sabihin ito; makakatulong ang mga tagapangasiwa na tukuyin ang saklaw.

Tingnan ang [Pag-aambag ng mga pagpapahusay sa wika](docs/language-contributions.md) para sa ulat ng komunidad sa Japanese at halimbawa ng umiiral na panuntunan sa wika. Mahahalagang ambag ang pag-uulat at pagsusuri ng mga halimbawa kahit hindi ka magsumite ng pagbabago sa code. Dapat kilalanin ng mga tagapangasiwa ang mga nag-ulat at nagsuri kapag inilalarawan ang mga nagawang pag-aayos.

## Kasunduan sa pull request

Tinatanggap ng proyektong ito ang mga ambag at mungkahi. Karaniwan, kailangan mong sumang-ayon sa isang
Kasunduan sa Lisensya ng Contributor (CLA) na nagsasaad na may karapatan kang ipagkaloob sa amin, at aktuwal mong ipinagkakaloob sa amin, ang
mga karapatang gamitin ang iyong ambag. Para sa mga detalye, bisitahin ang https://cla.opensource.microsoft.com.

Kapag nagsumite ka ng pull request, awtomatikong tutukuyin ng isang CLA bot kung kailangan mong magbigay ng
CLA at mamarkahan nito nang naaangkop ang PR (hal., pagsusuri ng status, komento). Sundin lamang ang mga tagubilin
na ibinigay ng bot. Isang beses mo lang itong kailangang gawin para sa lahat ng repo na gumagamit ng aming CLA.

## Pag-setup ng kapaligiran sa pag-develop

Para i-setup ang kapaligiran sa pag-develop para sa proyektong ito, inirerekomenda naming gamitin ang Poetry sa pamamahala ng mga dependency. Ginagamit namin ang `pyproject.toml` sa pamamahala ng mga dependency ng proyekto, kaya dapat mong gamitin ang Poetry para i-install ang mga dependency.

### Gumawa ng virtual environment

#### Gamit ang pip

```bash
python -m venv .venv
```

#### Gamit ang Poetry

Gumagawa at namamahala ang Poetry ng virtual environment ng proyekto kapag ini-install ang mga dependency:

```bash
poetry install
```

### I-activate ang virtual environment

#### Para sa pip at Poetry

- Windows:

    ```bash
    .venv\Scripts\activate.bat
    ```

- Mac/Linux:

    ```bash
    source .venv/bin/activate
    ```

#### Gamit ang Poetry

```bash
poetry shell
```

### Pag-install ng package at mga kinakailangang package

#### Gamit ang Poetry (mula sa pyproject.toml)

```bash
poetry install
```

### Manu-manong pagsubok

Bago magsumite ng PR, mahalagang subukan ang paggana ng pagsasalin gamit ang totoong dokumentasyon:

1. Gumawa ng direktoryo ng pagsubok sa root directory:
    ```bash
    mkdir test_docs
    ```

2. Kopyahin sa direktoryo ng pagsubok ang ilang markdown na dokumentasyon at larawang gusto mong isalin. Halimbawa:
    ```bash
    cp /path/to/your/docs/*.md test_docs/
    cp /path/to/your/images/*.png test_docs/
    ```

3. I-install nang lokal ang package:
    ```bash
    pip install -e .
    ```

4. Patakbuhin ang Co-op Translator sa iyong mga dokumentong susubukan:
    ```bash
    python -m co_op_translator --language-codes ko --root-dir test_docs
    ```

5. Suriin ang mga isinaling file sa `test_docs/translations` at `test_docs/translated_images` para matiyak ang sumusunod:
   - Ang kalidad ng pagsasalin
   - Tama ang mga komento sa metadata
   - Napapanatili ang orihinal na estruktura ng markdown
   - Gumagana nang maayos ang mga link at larawan

Nakakatulong ang manu-manong pagsubok na ito para matiyak na mahusay gumagana ang iyong mga pagbabago sa mga totoong sitwasyon.

### Mga variable ng kapaligiran

1. Gumawa ng `.env` file sa root directory sa pamamagitan ng pagkopya sa ibinigay na `.env.template` file.
1. Punan ang mga variable ng kapaligiran ayon sa mga tagubilin.

> [!TIP]
>
> ### Mga karagdagang opsyon sa kapaligiran ng pag-develop
>
> Bukod sa lokal na pagpapatakbo ng proyekto, maaari mo ring gamitin ang GitHub Codespaces o VS Code Dev Containers bilang alternatibong pag-setup ng kapaligiran sa pag-develop.
>
> #### GitHub Codespaces
>
> Maaari mong patakbuhin nang virtual ang mga halimbawang ito gamit ang GitHub Codespaces; hindi kailangan ng anumang karagdagang setting o pag-setup.
>
> Magbubukas ang button ng web-based na instance ng VS Code sa iyong browser:
>
> 1. Buksan ang template (maaaring tumagal ito nang ilang minuto):
>
>     [![Buksan sa GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/azure/co-op-translator)
>
> #### Pagpapatakbo nang lokal gamit ang VS Code Dev Containers
>
> ⚠️ Gagana lang ang opsyong ito kung nakalaan ang hindi bababa sa 16 GB ng RAM para sa iyong Docker Desktop. Kung wala kang 16 GB na RAM, maaari mong subukan ang [opsyong GitHub Codespaces](#github-codespaces) o [i-setup ito nang lokal](#development-environment-setup).
>
> Kaugnay na opsyon ang VS Code Dev Containers, na magbubukas ng proyekto sa iyong lokal na VS Code gamit ang [extension na Dev Containers](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers):
>
> 1. Simulan ang Docker Desktop (i-install ito kung hindi pa ito naka-install)
> 2. Buksan ang proyekto:
>
>    [![Buksan sa Dev Containers](https://img.shields.io/static/v1?style=for-the-badge&label=Dev%20Containers&message=Open&color=blue&logo=visualstudiocode)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/azure/co-op-translator)


### Estilo ng code

Ginagamit namin ang [Black](https://github.com/psf/black) bilang formatter ng Python code upang mapanatili ang pare-parehong estilo ng code sa buong proyekto. Mahigpit na formatter ng code ang Black na awtomatikong nag-aayos muli ng Python code upang umayon ito sa estilo ng Black.

Para sa mga module na muling nag-e-export ng package gaya ng `__init__.py`, mas piliin ang tahasang mga import at tahasang `__all__` listahan sa halip na mga wildcard import.

#### Configuration

Tinukoy ang configuration ng Black sa aming `pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
```

#### Pag-install ng Black

Maaari mong i-install ang Black gamit ang Poetry (inirerekomenda) o pip:

##### Gamit ang Poetry

Awtomatikong nai-install ang Black kapag nag-setup ka ng kapaligiran sa pag-develop:
```bash
poetry install
```

##### Gamit ang pip

Kung gumagamit ka ng pip, maaari mong direktang i-install ang Black:
```bash
pip install black
```

#### Paggamit ng Black

##### Gamit ang Poetry

1. I-format ang lahat ng Python file sa proyekto:
    ```bash
    poetry run black .
    ```

2. I-format ang isang partikular na file o direktoryo:
    ```bash
    poetry run black path/to/file_or_directory
    ```

##### Gamit ang pip

1. I-format ang lahat ng Python file sa proyekto:
    ```bash
    black .
    ```

2. I-format ang isang partikular na file o direktoryo:
    ```bash
    black path/to/file_or_directory
    ```

> [!TIP]
> Inirerekomenda naming i-setup ang editor mo para awtomatikong i-format ang code gamit ang Black kapag nagse-save. Sinusuportahan ito ng karamihan sa mga modernong editor sa pamamagitan ng mga extension o plugin.

## Pagpapatakbo ng Co-op Translator

Para patakbuhin ang Co-op Translator gamit ang Poetry sa iyong kapaligiran, sundin ang mga hakbang na ito:

1. Pumunta sa direktoryo kung saan mo gustong magsagawa ng mga pagsubok sa pagsasalin o gumawa ng pansamantalang folder para sa pagsubok.

2. Isagawa ang sumusunod na command. Palitan ang `-l ko` ng code ng wikang gusto mong pagsalinan. Ipinapahiwatig ng flag na `-d` debug mode ito.

    ```bash
    poetry run co-op-translator translate -l ko -d
    ```

> [!NOTE]
> Tiyaking naka-activate ang iyong Poetry environment (poetry shell) bago patakbuhin ang command.

## Mag-ambag ng bagong wika

Tinatanggap namin ang mga ambag na nagdaragdag ng suporta para sa mga bagong wika. Bago magbukas ng PR, kumpletuhin ang mga hakbang sa ibaba para maging maayos ang pagsusuri.

1. Idagdag ang wika sa pagmamapa ng font
   - I-edit ang `src/co_op_translator/fonts/font_language_mappings.yml`
   - Magdagdag ng entry na may:
     - `code`: code ng wikang kahawig ng ISO (hal., `vi`)
     - `name`: pangalang madaling makilala ng tao
     - `font`: font na kasama sa `src/co_op_translator/fonts/` na sumusuporta sa sistema ng pagsulat
     - `rtl`: `true` kung kanan-pakaliwa ang direksyon; kung hindi, `false`

2. Isama ang mga kinakailangang font file (kung kinakailangan)
   - Kung kailangan ng bagong font, tiyaking tugma ang lisensya nito sa pamamahagi bilang open source
   - Idagdag ang font file sa `src/co_op_translator/fonts/`

3. Lokal na beripikasyon
   - Magpatakbo ng mga pagsasalin para sa maliit na halimbawa (Markdown, mga larawan, at notebook kung naaangkop)
   - Tiyaking tama ang pag-render ng output, kasama ang mga font at anumang layout na kanan-pakaliwa kung naaangkop

4. I-update ang dokumentasyon
   - Tiyaking lumilitaw ang wika sa `docs/supported-languages.md`
   - Hindi kailangang baguhin ang `docs/readme-languages-template.md` ; ginagawa ito mula sa listahan ng mga sinusuportahang wika

5. Magbukas ng PR
   - Ilarawan ang idinagdag na wika at anumang usapin tungkol sa paglilisensya ng/font
   - Kung maaari, maglakip ng mga screenshot ng mga na-render na output

Halimbawa ng YAML entry:

```yaml
new_lang(code):
  name: "New Language"
  font: "NotoSans-Medium.ttf"
  rtl: false
```

### Subukan ang bagong wika

Maaari mong subukan ang bagong wika sa pamamagitan ng pagpapatakbo ng sumusunod na command:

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

## Mga tagapangasiwa

### Mensahe ng commit at estratehiya sa pag-merge

Para matiyak ang pagkakapare-pareho at kalinawan sa kasaysayan ng commit ng aming proyekto, sumusunod kami sa isang partikular na format ng mensahe ng commit **para sa panghuling mensahe ng commit** kapag ginagamit ang estratehiyang **Squash and Merge** .

Kapag na-merge ang isang pull request (PR) , pagsasamahin ang mga indibidwal na commit bilang iisang commit. Dapat sundin ng panghuling mensahe ng commit ang format sa ibaba upang mapanatiling malinis at pare-pareho ang kasaysayan.

#### Format ng mensahe ng commit (para sa squash and merge)

Ginagamit namin ang sumusunod na format para sa mga mensahe ng commit:

```bash
<type>: <description> (#<PR number>)
```

- **uri**: Tinutukoy nito ang kategorya ng commit. Ginagamit namin ang mga sumusunod na uri:
  - `Docs`: Para sa mga update sa dokumentasyon.
  - `Build`: Para sa mga pagbabagong may kaugnayan sa build system o mga dependency, kabilang ang mga update sa configuration file, CI workflow, o Dockerfile.
  - `Core`: Para sa mga pagbabago sa pangunahing paggana o mga feature ng proyekto, lalo na sa mga file sa `src/co_op_translator/core` direktoryo.

- **paglalarawan**: Maikling buod ng pagbabago.
- **numero ng PR**: Numero ng pull request na kaugnay ng commit.

**Mga halimbawa**:

- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

> [!NOTE]
> Sa kasalukuyan, awtomatikong idinadagdag ang mga prefix na **`Docs`**, **`Core`**, at **`Build`** sa mga pamagat ng PR batay sa mga label na inilapat sa binagong source code. Hangga't nailapat ang tamang label, karaniwang hindi mo kailangang manu-manong i-update ang pamagat ng PR. Kailangan mo lang tiyaking tama ang lahat at naaangkop ang nabuong prefix.

#### Estratehiya sa pag-merge

Ginagamit namin ang **Squash and Merge** bilang default na estratehiya para sa mga pull request. Tinitiyak ng estratehiyang ito na sinusunod ng mga mensahe ng commit ang aming format, kahit hindi ito sinusunod ng mga indibidwal na commit.

**Mga dahilan**:

- Malinis at sunod-sunod na kasaysayan ng proyekto.
- Pagkakapare-pareho ng mga mensahe ng commit.
- Mas kaunting kalat mula sa maliliit na commit (hal., "ayusin ang typo").

Kapag nagme-merge, tiyaking sinusunod ng panghuling mensahe ng commit ang format ng mensahe ng commit na inilarawan sa itaas.

**Halimbawa ng Squash and Merge**
Kung naglalaman ang isang PR ng mga sumusunod na commit:

- `fix typo`
- `update README`
- `adjust formatting`

Dapat pagsamahin ang mga ito bilang:
`Docs: Improve documentation clarity and formatting (#65)`

### Proseso ng release

Inilalarawan ng seksyong ito ang pinakasimpleng paraan para makapag-publish ang mga tagapangasiwa ng bagong release ng Co-op Translator.

#### 1. Itaas ang bersyon sa `pyproject.toml`

1. Tukuyin ang susunod na numero ng bersyon (sinusunod namin ang semantic versioning: `MAJOR.MINOR.PATCH`).
2. I-edit ang `pyproject.toml` at i-update ang field na `version` nasa ilalim ng `[tool.poetry]`.
3. Magbukas ng hiwalay na pull request na bersyon lang ang binabago (at anumang awtomatikong na-update na lock/metadata file, kung mayroon).
4. Pagkatapos ng pagsusuri, gamitin ang **Squash and Merge** at tiyaking sinusunod ng panghuling mensahe ng commit ang format na inilarawan sa itaas.

#### 2. Gumawa ng GitHub Release

Bago ang unang pinagkakatiwalaang pag-publish mula sa repository na ito, i-configure ang PyPI Trusted Publishing para sa proyekto upang maipagpalit ng GitHub Actions workflow ang pagkakakilanlan ng GitHub OIDC para sa pag-upload sa PyPI. Pinapalitan nito ang mga API token na nakatali sa repository sa publish workflow.

1. Pumunta sa pahina ng GitHub repository at buksan ang **Mga release** → **Gumawa ng draft ng bagong release**.
2. Gumawa ng bagong tag (halimbawa, `v0.13.0`) mula sa branch na `main` .
3. Itakda ang pamagat ng release na kapareho ng bersyon (halimbawa, `v0.13.0`).
4. I-click ang **Bumuo ng mga tala ng release** upang awtomatikong punan ang changelog.
5. Kung nais, i-edit ang teksto (halimbawa, para itampok ang mga bagong sinusuportahang wika o mahahalagang pagbabago).
6. I-publish ang release.
7. Tiyaking matagumpay ang PyPI publish workflow at lumitaw ang bagong package sa pahina ng proyekto.
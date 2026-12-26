# Kuchangia katika Co-op Translator

## Mchango wako wa kwanza: huhitaji kuandika msimbo

Unajua lugha na umeona tatizo la tafsiri? Unaweza kusaidia bila kusakinisha Python, kusanidi API, au kuandika prompt.

Fungua [ripoti ya mrejesho kuhusu tafsiri](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml) na utoe maelezo haya:

1. Unakagua lugha gani?
2. Ulipata tatizo wapi? Jumuisha kiungo cha hati na sehemu husika.
3. Maandishi ya awali na tafsiri ya sasa yanasemaje?
4. Ungebadilisha nini, na kwa nini? Ikiwa huna uhakika, eleza tu ni nini kinachokuchanganya.

Unaweza pia kukagua pendekezo la mtu mwingine: eleza kama limehifadhi maana, toa muktadha, na taja tofauti za kieneo au za istilahi. Mfano mdogo unatosha kuanza. Tumia dondoo za umma na usijumuishe vitambulisho vya kuingia au hati za faragha.

Kwa marekebisho ya maneno yanayohusu kozi mahususi, tumia utaratibu wa uchangiaji wa kozi hiyo. Kwa tabia ya tafsiri inayojirudia, muundo ulioharibika, au kanuni ya lugha inayoweza kutumika tena, ripoti hapa na uunganishe suala lolote linalohusiana la kozi badala ya kunakili mjadala wote. Ikiwa huna uhakika, sema hivyo; wasimamizi wanaweza kusaidia kubaini upeo wa suala.

Tazama [Kuchangia maboresho ya lugha](docs/language-contributions.md) kwa ripoti ya jumuiya ya Kijapani na mfano uliopo wa kanuni ya lugha. Kuripoti na kukagua mifano ni michango yenye thamani hata kama hutawasilisha mabadiliko ya msimbo. Wasimamizi wanapaswa kuwashukuru waripoti na wakaguzi wanapoelezea marekebisho yaliyotokana na mchango huo.

## Makubaliano ya ombi la kuvuta

Mradi huu unakaribisha michango na mapendekezo. Michango mingi inahitaji ukubali
Makubaliano ya Leseni ya Mchangiaji (CLA) ukithibitisha kuwa una haki ya kutupatia, na kwa hakika unatupatia,
haki za kutumia mchango wako. Kwa maelezo zaidi, tembelea https://cla.opensource.microsoft.com.

Unapowasilisha ombi la kuvuta, roboti ya CLA itabaini kiotomatiki kama unahitaji kutoa
CLA na kuweka alama inayofaa kwenye PR (kwa mfano, ukaguzi wa hali, maoni). Fuata tu maagizo
yanayotolewa na roboti. Utahitaji kufanya hivi mara moja tu kwa hazina zote zinazotumia CLA yetu.

## Kusanidi mazingira ya usanidi

Ili kusanidi mazingira ya usanidi wa mradi huu, tunapendekeza utumie Poetry kusimamia vitegemezi. Tunatumia `pyproject.toml` kusimamia vitegemezi vya mradi, kwa hivyo unapaswa kutumia Poetry kusakinisha vitegemezi.

### Kuunda mazingira pepe

#### Kutumia pip

```bash
python -m venv .venv
```

#### Kutumia Poetry

Poetry huunda na kusimamia mazingira pepe ya mradi wakati vitegemezi vinaposakinishwa:

```bash
poetry install
```

### Kuamilisha mazingira pepe

#### Kwa pip na Poetry

- Windows:

    ```bash
    .venv\Scripts\activate.bat
    ```

- Mac/Linux:

    ```bash
    source .venv/bin/activate
    ```

#### Kutumia Poetry

```bash
poetry shell
```

### Kusakinisha kifurushi na vifurushi vinavyohitajika

#### Kutumia Poetry (kutoka kwa pyproject.toml)

```bash
poetry install
```

### Majaribio ya mikono

Kabla ya kuwasilisha PR, ni muhimu kupima utendaji wa tafsiri kwa kutumia nyaraka halisi:

1. Unda saraka ya majaribio katika saraka ya msingi:
    ```bash
    mkdir test_docs
    ```

2. Nakili nyaraka na picha za Markdown unazotaka kutafsiri kwenye saraka ya majaribio. Kwa mfano:
    ```bash
    cp /path/to/your/docs/*.md test_docs/
    cp /path/to/your/images/*.png test_docs/
    ```

3. Sakinisha kifurushi ndani ya mazingira ya sasa:
    ```bash
    pip install -e .
    ```

4. Endesha Co-op Translator kwenye nyaraka zako za majaribio:
    ```bash
    python -m co_op_translator --language-codes ko --root-dir test_docs
    ```

5. Kagua faili zilizotafsiriwa katika `test_docs/translations` na `test_docs/translated_images` ili kuthibitisha:
   - Ubora wa tafsiri
   - Maoni ya metadata ni sahihi
   - Muundo wa awali wa Markdown umehifadhiwa
   - Viungo na picha vinafanya kazi vizuri

Majaribio haya ya mikono husaidia kuhakikisha kuwa mabadiliko yako yanafanya kazi vizuri katika hali halisi.

### Vigeu vya mazingira

1. Unda faili ya `.env` katika saraka ya msingi kwa kunakili faili iliyotolewa ya `.env.template` .
1. Jaza vigeu vya mazingira kwa kufuata maelekezo.

> [!TIP]
>
> ### Chaguo za ziada za mazingira ya usanidi
>
> Mbali na kuendesha mradi kwenye kompyuta yako, unaweza pia kutumia GitHub Codespaces au VS Code Dev Containers kama njia mbadala ya kusanidi mazingira ya usanidi.
>
> #### GitHub Codespaces
>
> Unaweza kuendesha sampuli hizi katika mazingira pepe kwa kutumia GitHub Codespaces; hakuna mipangilio au usanidi wa ziada unaohitajika.
>
> Kitufe kitafungua toleo la VS Code linalotumia wavuti katika kivinjari chako:
>
> 1. Fungua kiolezo (huenda ikachukua dakika kadhaa):
>
>     [![Fungua katika GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/azure/co-op-translator)
>
> #### Kuendesha kwenye kompyuta yako kwa kutumia VS Code Dev Containers
>
> ⚠️ Chaguo hili litafanya kazi tu ikiwa Docker Desktop yako imepangiwa angalau GB 16 za RAM. Ikiwa una RAM chini ya GB 16, unaweza kujaribu chaguo la [GitHub Codespaces](#github-codespaces) au [kulisakinisha kwenye kompyuta yako](#development-environment-setup).
>
> Chaguo jingine linalohusiana ni VS Code Dev Containers, ambayo itafungua mradi katika VS Code ya kompyuta yako kwa kutumia kiendelezi cha [Dev Containers](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers):
>
> 1. Anzisha Docker Desktop (isakinishe ikiwa bado hujaisakinisha)
> 2. Fungua mradi:
>
>    [![Fungua katika Dev Containers](https://img.shields.io/static/v1?style=for-the-badge&label=Dev%20Containers&message=Open&color=blue&logo=visualstudiocode)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/azure/co-op-translator)


### Mtindo wa Msimbo

Tunatumia [Black](https://github.com/psf/black) kama kifomati cha msimbo wa Python ili kudumisha mtindo thabiti wa msimbo katika mradi wote. Black ni kifomati cha msimbo kisicholegeza masharti, ambacho hufomati upya msimbo wa Python kiotomatiki ili ufuate mtindo wa msimbo wa Black.

Kwa moduli za kifurushi zinazohamisha tena majina, kama vile `__init__.py`, pendelea uingizaji dhahiri na orodha dhahiri ya `__all__` badala ya uingizaji wa wildcard.

#### Usanidi

Usanidi wa Black umeainishwa katika `pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
```

#### Kusakinisha Black

Unaweza kusakinisha Black kwa kutumia Poetry (inapendekezwa) au pip:

##### Kutumia Poetry

Black husakinishwa kiotomatiki unaposanidi mazingira ya usanidi:
```bash
poetry install
```

##### Kutumia pip

Ikiwa unatumia pip, unaweza kusakinisha Black moja kwa moja:
```bash
pip install black
```

#### Kutumia Black

##### Kwa Poetry

1. Fomati faili zote za Python katika mradi:
    ```bash
    poetry run black .
    ```

2. Fomati faili au saraka mahususi:
    ```bash
    poetry run black path/to/file_or_directory
    ```

##### Kwa pip

1. Fomati faili zote za Python katika mradi:
    ```bash
    black .
    ```

2. Fomati faili au saraka mahususi:
    ```bash
    black path/to/file_or_directory
    ```

> [!TIP]
> Tunapendekeza usanidi kihariri chako ili kifomati msimbo kiotomatiki kwa kutumia Black unapohifadhi faili. Vihariri vingi vya kisasa vinaunga mkono hili kupitia viendelezi au programu-jalizi.

## Kuendesha Co-op Translator

Ili kuendesha Co-op Translator ukitumia Poetry katika mazingira yako, fuata hatua hizi:

1. Nenda kwenye saraka unayotaka kufanyia majaribio ya tafsiri, au unda folda ya muda kwa ajili ya majaribio.

2. Tekeleza amri ifuatayo. Badilisha `-l ko` kwa msimbo wa lugha unayotaka kutafsiri. Alama ya `-d` huonyesha hali ya utatuzi.

    ```bash
    poetry run co-op-translator translate -l ko -d
    ```

> [!NOTE]
> Hakikisha mazingira yako ya Poetry yameamilishwa (poetry shell) kabla ya kuendesha amri.

## Kuchangia lugha mpya

Tunakaribisha michango inayoongeza usaidizi kwa lugha mpya. Kabla ya kufungua PR, tafadhali kamilisha hatua zifuatazo ili kurahisisha ukaguzi.

1. Ongeza lugha kwenye ramani ya fonti
   - Hariri `src/co_op_translator/fonts/font_language_mappings.yml`
   - Ongeza ingizo lenye:
     - `code`: msimbo wa lugha unaofanana na ISO (k.m., `vi`)
     - `name`: jina linaloeleweka kwa urahisi na watu
     - `font`: fonti iliyojumuishwa kwenye `src/co_op_translator/fonts/` inayounga mkono mfumo huo wa maandishi
     - `rtl`: `true` ikiwa inaandikwa kutoka kulia kwenda kushoto, vinginevyo `false`

2. Jumuisha faili za fonti zinazohitajika (ikihitajika)
   - Ikiwa fonti mpya inahitajika, thibitisha kuwa leseni yake inaruhusu usambazaji wa programu huria
   - Ongeza faili ya fonti kwenye `src/co_op_translator/fonts/`

3. Uthibitishaji wa ndani
   - Endesha tafsiri kwa sampuli ndogo (ya Markdown, picha na daftari, inavyofaa)
   - Thibitisha kuwa matokeo yanaonyeshwa vizuri, ikijumuisha fonti na mpangilio wowote wa RTL ikiwa unahitajika

4. Sasisha nyaraka
   - Hakikisha lugha inaonekana katika `docs/supported-languages.md`
   - Hakuna mabadiliko yanayohitajika kwenye `docs/readme-languages-template.md` ; inazalishwa kutoka kwenye orodha ya lugha zinazotumika

5. Fungua PR
   - Eleza lugha iliyoongezwa na masuala yoyote ya fonti au/leseni
   - Ikiwezekana, ambatisha picha za skrini za matokeo yaliyoonyeshwa

Mfano wa ingizo la YAML:

```yaml
new_lang(code):
  name: "New Language"
  font: "NotoSans-Medium.ttf"
  rtl: false
```

### Jaribu lugha mpya

Unaweza kujaribu lugha mpya kwa kuendesha amri ifuatayo:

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

## Wasimamizi

### Ujumbe wa commit na mkakati wa kuunganisha

Ili kuhakikisha uthabiti na uwazi katika historia ya commit za mradi wetu, tunafuata muundo mahususi wa ujumbe wa commit **kwa ujumbe wa mwisho wa commit** unapotumia mkakati wa **Squash and Merge** .

Ombi la kuvuta (PR) linapounganishwa, commit zake binafsi huunganishwa kuwa commit moja. Ujumbe wa mwisho wa commit unapaswa kufuata muundo ulio hapa chini ili kudumisha historia safi na thabiti.

#### Muundo wa ujumbe wa commit (kwa squash and merge)

Tunatumia muundo ufuatao kwa ujumbe wa commit:

```bash
<type>: <description> (#<PR number>)
```

- **aina**: Hutaja kategoria ya commit. Tunatumia aina zifuatazo:
  - `Docs`: Kwa masasisho ya nyaraka.
  - `Build`: Kwa mabadiliko yanayohusiana na mfumo wa build au vitegemezi, yakiwemo masasisho ya faili za usanidi, mtiririko wa kazi wa CI, au Dockerfile.
  - `Core`: Kwa marekebisho ya utendaji au vipengele vya msingi vya mradi, hasa yale yanayohusu faili katika saraka ya `src/co_op_translator/core` .

- **maelezo**: Muhtasari mfupi wa mabadiliko.
- **nambari ya PR**: Nambari ya ombi la kuvuta linalohusishwa na commit.

**Mifano**:

- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

> [!NOTE]
> Kwa sasa, viambishi awali vya **`Docs`**, **`Core`**, na **`Build`** huongezwa kiotomatiki kwenye vichwa vya PR kulingana na lebo zinazotumika kwa msimbo wa chanzo uliorekebishwa. Mradi lebo sahihi imetumika, kwa kawaida huhitaji kusasisha kichwa cha PR wewe mwenyewe. Unachohitaji ni kuthibitisha kuwa kila kitu kiko sawa na kiambishi awali kimezalishwa ipasavyo.

#### Mkakati wa kuunganisha

Tunatumia **Squash and Merge** kama mkakati wetu chaguomsingi wa maombi ya kuvuta. Mkakati huu huhakikisha kuwa ujumbe wa commit unafuata muundo wetu, hata kama commit binafsi hazifuati.

**Sababu**:

- Historia safi na ya mstari wa mradi.
- Uthabiti katika ujumbe wa commit.
- Kupunguza msongamano unaotokana na commit ndogo (k.m., "rekebisha kosa la tahajia").

Wakati wa kuunganisha, hakikisha ujumbe wa mwisho wa commit unafuata muundo wa ujumbe wa commit ulioelezwa hapo juu.

**Mfano wa Squash and Merge**
Ikiwa PR ina commit zifuatazo:

- `fix typo`
- `update README`
- `adjust formatting`

Zinapaswa kuunganishwa kuwa:
`Docs: Improve documentation clarity and formatting (#65)`

### Mchakato wa kutoa toleo

Sehemu hii inaeleza njia rahisi zaidi kwa wasimamizi kuchapisha toleo jipya la Co-op Translator.

#### 1. Ongeza nambari ya toleo katika `pyproject.toml`

1. Amua nambari ya toleo linalofuata (tunafuata uwekeaji matoleo wa kisemantiki: `MAJOR.MINOR.PATCH`).
2. Hariri `pyproject.toml` na usasishe sehemu ya `version` chini ya `[tool.poetry]`.
3. Fungua ombi maalumu la kuvuta linalobadilisha toleo pekee (na faili zozote za lock zinazosasishwa kiotomatiki pamoja na/faili za metadata, ikiwa zipo).
4. Baada ya kukaguliwa, tumia **Squash and Merge** na uhakikishe ujumbe wa mwisho wa commit unafuata muundo ulioelezwa hapo juu.

#### 2. Unda GitHub Release

Kabla ya kuchapisha kwa mara ya kwanza kwa uaminifu kutoka kwenye hazina hii, sanidi PyPI Trusted Publishing kwa mradi ili mtiririko wa kazi wa GitHub Actions uweze kubadilishana utambulisho wa GitHub OIDC kwa ajili ya kupakia kwenye PyPI. Hii inachukua nafasi ya tokeni za API zilizofungamanishwa na hazina katika mtiririko wa kazi wa uchapishaji.

1. Nenda kwenye ukurasa wa hazina ya GitHub na ufungue **Releases** → **Tayarisha toleo jipya**.
2. Unda tagi mpya (kwa mfano, `v0.13.0`) kutoka kwenye tawi la `main` .
3. Weka kichwa cha toleo kiwe nambari hiyo hiyo ya toleo (kwa mfano, `v0.13.0`).
4. Bofya **Generate release notes** ili kujaza kumbukumbu ya mabadiliko kiotomatiki.
5. Unaweza kuhariri maandishi kwa hiari (kwa mfano, ili kuangazia lugha mpya zinazotumika au mabadiliko muhimu).
6. Chapisha toleo.
7. Thibitisha kuwa mtiririko wa kazi wa uchapishaji wa PyPI umefanikiwa na kifurushi kipya kinaonekana kwenye ukurasa wa mradi.
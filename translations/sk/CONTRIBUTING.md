# Prispievanie do Co-op Translator

## Vaše prvé prispievanie: bez programovania

Ovládate nejaký jazyk a všimli ste si problém v preklade? Môžete pomôcť bez inštalácie Pythonu, konfigurácie API či písania promptu.

Otvorte [hlásenie o chybe v preklade](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml) a uveďte:

1. Ktorý jazyk kontrolujete?
2. Kde ste našli problém? Uveďte odkaz na dokument a príslušnú sekciu.
3. Čo hovorí pôvodný text a aktuálny preklad?
4. Čo by ste zmenili a prečo? Ak si nie ste istí, opíšte, čo je nejasné.

Môžete tiež skontrolovať návrh niekoho iného: vysvetlite, či zachováva význam, poskytnite kontext a uveďte regionálne alebo terminologické rozdiely. Na začiatok stačí malý príklad. Používajte verejné úryvky a neuvádzajte prihlasovacie údaje ani súkromné dokumenty.

Ak ide o opravu formulácie týkajúcu sa konkrétneho kurzu, použite postup prispievania daného kurzu. Opakujúce sa správanie prekladu, narušenú štruktúru alebo opakovane použiteľné jazykové pravidlo nahláste tu a namiesto kopírovania celej diskusie pripojte odkaz na súvisiaci problém v kurze. Ak si nie ste istí, uveďte to; správcovia vám pomôžu určiť rozsah.

Pozrite si [Prispievanie k vylepšeniam jazyka](docs/language-contributions.md) kde nájdete hlásenie japonskej komunity a príklad existujúceho jazykového pravidla. Hlásenie a kontrola príkladov sú hodnotným príspevkom, aj keď neodošlete zmenu kódu. Správcovia by pri opise výsledných opráv mali poďakovať nahlasovateľom a recenzentom.

## Dohoda o príspevkoch

Tento projekt víta príspevky a návrhy. Väčšina príspevkov vyžaduje, aby ste súhlasili s
Licenčnou dohodou prispievateľa (CLA) v ktorej vyhlasujete, že máte právo udeliť nám a skutočne nám udeľujete
práva na použitie vášho príspevku. Podrobnosti nájdete na https://cla.opensource.microsoft.com.

Po odoslaní žiadosti o stiahnutie zmien bot CLA automaticky určí, či je potrebné poskytnúť
CLA, a náležite označí PR (napr. kontrolou stavu alebo komentárom). Jednoducho postupujte podľa pokynov
poskytnutých botom. Tento krok stačí vykonať iba raz pre všetky repozitáre, ktoré používajú našu CLA.

## Nastavenie vývojového prostredia

Na nastavenie vývojového prostredia pre tento projekt odporúčame používať Poetry na správu závislostí. Na správu závislostí projektu používame `pyproject.toml` a preto by ste na inštaláciu závislostí mali použiť Poetry.

### Vytvorenie virtuálneho prostredia

#### Použitie pip

```bash
python -m venv .venv
```

#### Použitie Poetry

Poetry vytvorí a spravuje virtuálne prostredie projektu pri inštalácii závislostí:

```bash
poetry install
```

### Aktivácia virtuálneho prostredia

#### Pre pip aj Poetry

- Windows:

    ```bash
    .venv\Scripts\activate.bat
    ```

- Mac/Linux:

    ```bash
    source .venv/bin/activate
    ```

#### Použitie Poetry

```bash
poetry shell
```

### Inštalácia balíka a požadovaných balíkov

#### Použitie Poetry (zo súboru pyproject.toml)

```bash
poetry install
```

### Manuálne testovanie

Pred odoslaním PR je dôležité otestovať funkčnosť prekladu na skutočnej dokumentácii:

1. Vytvorte testovací adresár v koreňovom adresári:
    ```bash
    mkdir test_docs
    ```

2. Skopírujte do testovacieho adresára markdownovú dokumentáciu a obrázky, ktoré chcete preložiť. Napríklad:
    ```bash
    cp /path/to/your/docs/*.md test_docs/
    cp /path/to/your/images/*.png test_docs/
    ```

3. Nainštalujte balík lokálne:
    ```bash
    pip install -e .
    ```

4. Spustite Co-op Translator nad testovacími dokumentmi:
    ```bash
    python -m co_op_translator --language-codes ko --root-dir test_docs
    ```

5. Skontrolujte preložené súbory v `test_docs/translations` a `test_docs/translated_images` overte, či:
   - je kvalita prekladu dobrá
   - sú komentáre s metadátami správne
   - je zachovaná pôvodná štruktúra Markdownu
   - odkazy a obrázky fungujú správne

Toto manuálne testovanie pomáha zabezpečiť, aby vaše zmeny fungovali dobre v reálnych situáciách.

### Premenné prostredia

1. Vytvorte súbor `.env` v koreňovom adresári skopírovaním poskytnutého súboru `.env.template` .
1. Vyplňte premenné prostredia podľa pokynov.

> [!TIP]
>
> ### Ďalšie možnosti vývojového prostredia
>
> Okrem lokálneho spustenia projektu môžete použiť aj GitHub Codespaces alebo VS Code Dev Containers ako alternatívne vývojové prostredie.
>
> #### GitHub Codespaces
>
> Túto ukážku môžete spustiť virtuálne pomocou GitHub Codespaces; nie sú potrebné žiadne ďalšie nastavenia ani konfigurácia.
>
> Tlačidlo otvorí vo vašom prehliadači webovú inštanciu VS Code:
>
> 1. Otvorte šablónu (môže to trvať niekoľko minút):
>
>     [![Otvoriť v GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/azure/co-op-translator)
>
> #### Lokálne spustenie pomocou VS Code Dev Containers
>
> ⚠️ Táto možnosť bude fungovať iba vtedy, ak má Docker Desktop pridelených aspoň 16 GB RAM. Ak máte menej ako 16 GB RAM, môžete vyskúšať možnosť [GitHub Codespaces](#github-codespaces) alebo [nastaviť prostredie lokálne](#development-environment-setup).
>
> Súvisiacou možnosťou je VS Code Dev Containers, ktorá otvorí projekt vo vašej lokálnej inštancii VS Code pomocou rozšírenia [Dev Containers](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers):
>
> 1. Spustite Docker Desktop (ak ešte nie je nainštalovaný, nainštalujte ho)
> 2. Otvorte projekt:
>
>    [![Otvoriť v Dev Containers](https://img.shields.io/static/v1?style=for-the-badge&label=Dev%20Containers&message=Open&color=blue&logo=visualstudiocode)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/azure/co-op-translator)


### Štýl kódu

Používame [Black](https://github.com/psf/black) ako formátovač kódu Pythonu, aby sme v celom projekte zachovali jednotný štýl kódu. Black je nekompromisný formátovač kódu, ktorý automaticky preformátuje kód Pythonu podľa štýlu Black.

Pri moduloch, ktoré opätovne exportujú balíky, ako je `__init__.py`, uprednostňujte explicitné importy a explicitný zoznam `__all__` namiesto zástupných importov.

#### Konfigurácia

Konfigurácia Black je uvedená v našom súbore `pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
```

#### Inštalácia Black

Black môžete nainštalovať pomocou Poetry ((odporúčame)) alebo pip:

##### Použitie Poetry

Black sa nainštaluje automaticky pri nastavení vývojového prostredia:
```bash
poetry install
```

##### Použitie pip

Ak používate pip, môžete Black nainštalovať priamo:
```bash
pip install black
```

#### Používanie Black

##### S Poetry

1. Naformátujte všetky súbory Pythonu v projekte:
    ```bash
    poetry run black .
    ```

2. Naformátujte konkrétny súbor alebo adresár:
    ```bash
    poetry run black path/to/file_or_directory
    ```

##### S pip

1. Naformátujte všetky súbory Pythonu v projekte:
    ```bash
    black .
    ```

2. Naformátujte konkrétny súbor alebo adresár:
    ```bash
    black path/to/file_or_directory
    ```

> [!TIP]
> Odporúčame nastaviť editor tak, aby pri ukladaní automaticky formátoval kód pomocou Black. Väčšina moderných editorov túto funkciu podporuje prostredníctvom rozšírení alebo doplnkov.

## Spustenie Co-op Translator

Ak chcete vo svojom prostredí spustiť Co-op Translator pomocou Poetry, postupujte takto:

1. Prejdite do adresára, v ktorom chcete vykonať testy prekladu, alebo na testovanie vytvorte dočasný priečinok.

2. Spustite nasledujúci príkaz. Nahraďte `-l ko` kódom jazyka, do ktorého chcete prekladať. Príznak `-d` označuje režim ladenia.

    ```bash
    poetry run co-op-translator translate -l ko -d
    ```

> [!NOTE]
> Uistite sa, že je vaše prostredie Poetry aktivované (poetry shell) pred spustením príkazu.

## Pridanie nového jazyka

Vítame príspevky, ktoré pridávajú podporu nových jazykov. Pred otvorením PR vykonajte nasledujúce kroky, aby kontrola prebehla hladko.

1. Pridajte jazyk do mapovania písiem
   - Upravte `src/co_op_translator/fonts/font_language_mappings.yml`
   - Pridajte položku s týmito údajmi:
     - `code`: jazykový kód podobný ISO (napr. `vi`)
     - `name`: používateľsky čitateľný názov jazyka
     - `font`: písmo dodávané v rámci `src/co_op_translator/fonts/` ktoré podporuje dané písmo
     - `rtl`: `true` ak sa píše sprava doľava, inak `false`

2. Zahrňte požadované súbory písiem (ak sú potrebné)
   - Ak je potrebné nové písmo, overte, či je jeho licencia zlučiteľná s distribúciou open source
   - Pridajte súbor písma do `src/co_op_translator/fonts/`

3. Lokálne overenie
   - Spustite preklady na malej ukážke (podľa potreby vrátane Markdownu, obrázkov a zápisníkov)
   - Overte, či sa výstup vykresľuje správne vrátane písiem a prípadného rozloženia RTL

4. Aktualizácia dokumentácie
   - Uistite sa, že sa jazyk zobrazuje v `docs/supported-languages.md`
   - Nie je potrebné meniť `docs/readme-languages-template.md` ; generuje sa zo zoznamu podporovaných jazykov

5. Otvorte PR
   - Opíšte pridaný jazyk a prípadné písmo/a súvisiace licenčné podmienky
   - Ak je to možné, priložte snímky obrazovky vykresleného výstupu

Príklad položky YAML:

```yaml
new_lang(code):
  name: "New Language"
  font: "NotoSans-Medium.ttf"
  rtl: false
```

### Otestovanie nového jazyka

Nový jazyk môžete otestovať spustením nasledujúceho príkazu:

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

## Správcovia

### Formát správy o odovzdaní a stratégia zlúčenia

Aby sme zaistili jednotnosť a prehľadnosť histórie odovzdaní v projekte, používame konkrétny formát správy o odovzdaní **pre výslednú správu o odovzdaní** pri použití stratégie **Squash and Merge** .

Keď sa žiadosť o stiahnutie zmien ((PR)) zlúči, jednotlivé odovzdania sa spoja do jedného odovzdania. Výsledná správa o odovzdaní by mala mať nasledujúci formát, aby história zostala prehľadná a jednotná.

#### Formát správy o odovzdaní (pre metódu squash and merge)

Pre správy o odovzdaní používame nasledujúci formát:

```bash
<type>: <description> (#<PR number>)
```

- **typ**: Určuje kategóriu odovzdania. Používame tieto typy:
  - `Docs`: aktualizácie dokumentácie.
  - `Build`: zmeny súvisiace so systémom zostavovania alebo závislosťami vrátane aktualizácií konfiguračných súborov, pracovných postupov CI alebo súboru Dockerfile.
  - `Core`: úpravy základných funkcií alebo vlastností projektu, najmä tie, ktoré sa týkajú súborov v adresári `src/co_op_translator/core` .

- **opis**: Stručné zhrnutie zmeny.
- **číslo PR**: Číslo žiadosti o stiahnutie zmien súvisiacej s odovzdaním.

**Príklady**:

- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

> [!NOTE]
> V súčasnosti sa predpony **`Docs`**, **`Core`**, a **`Build`** automaticky pridávajú k názvom PR na základe štítkov priradených k upravenému zdrojovému kódu. Ak je priradený správny štítok, názov PR zvyčajne nemusíte upravovať manuálne. Stačí overiť, či je všetko správne a či bola predpona vytvorená podľa očakávania.

#### Stratégia zlúčenia

Používame stratégiu **Squash and Merge** ako predvolenú stratégiu pre žiadosti o stiahnutie zmien. Táto stratégia zabezpečuje, že správy o odovzdaní budú mať správny formát, aj keď jednotlivé odovzdania tento formát nemajú.

**Dôvody**:

- Prehľadná, lineárna história projektu.
- Jednotnosť správ o odovzdaní.
- Menej šumu spôsobeného drobnými odovzdaniami (napr. „oprava preklepu“).

Pri zlúčení sa uistite, že výsledná správa o odovzdaní zodpovedá vyššie uvedenému formátu.

**Príklad metódy Squash and Merge**
Ak PR obsahuje nasledujúce odovzdania:

- `fix typo`
- `update README`
- `adjust formatting`

Mali by sa zlúčiť do jedného:
`Docs: Improve documentation clarity and formatting (#65)`

### Proces vydania

Táto časť opisuje najjednoduchší spôsob, akým môžu správcovia vydať novú verziu Co-op Translator.

#### 1. Zvýšte číslo verzie v súbore `pyproject.toml`

1. Určte nasledujúce číslo verzie (používame sémantické verzovanie: `MAJOR.MINOR.PATCH`).
2. Upravte `pyproject.toml` a aktualizujte pole `version` v časti `[tool.poetry]`.
3. Otvorte samostatnú žiadosť o stiahnutie zmien, ktorá mení iba verziu (a všetky automaticky aktualizované súbory zámku/metadát, ak existujú).
4. Po kontrole použite metódu **Squash and Merge** a uistite sa, že výsledná správa o odovzdaní zodpovedá vyššie opísanému formátu.

#### 2. Vytvorte vydanie na GitHube

Pred prvým dôveryhodným publikovaním z tohto repozitára nastavte pre projekt dôveryhodné publikovanie na PyPI, aby pracovný postup GitHub Actions mohol vymeniť identitu GitHub OIDC za možnosť nahrať balík na PyPI. Tým sa v pracovnom postupe publikovania nahradia tokeny API viazané na repozitár.

1. Prejdite na stránku repozitára GitHub a otvorte **Vydania** → **Vytvoriť koncept nového vydania**.
2. Vytvorte novú značku (napríklad `v0.13.0`) z vetvy `main` .
3. Nastavte názov vydania na rovnakú hodnotu ako verzia (napríklad `v0.13.0`).
4. Kliknite na **Vygenerovať poznámky k vydaniu** a automaticky vyplniť záznam zmien.
5. Text môžete podľa potreby upraviť (napríklad vyzdvihnúť novopodporované jazyky alebo dôležité zmeny).
6. Publikujte vydanie.
7. Overte, či pracovný postup publikovania na PyPI prebehol úspešne a či sa nový balík zobrazuje na stránke projektu.
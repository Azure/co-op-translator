# Přispívání do Co-op Translator

## Váš první příspěvek: bez programování

Znáte nějaký jazyk a všimli jste si problému v překladu? Můžete pomoci, aniž byste instalovali Python, konfigurovali API nebo psali prompt.

Otevřete [hlášení zpětné vazby k překladu](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml) a uveďte:

1. Který jazyk kontrolujete?
2. Kde jste problém našli? Uveďte odkaz na dokument a oddíl.
3. Co říká původní text a současný překlad?
4. Co byste změnili a proč? Pokud si nejste jisti, popište, co je matoucí.

Můžete také zkontrolovat návrh někoho jiného: vysvětlete, zda zachovává význam, uveďte kontext a zmiňte regionální nebo terminologické rozdíly. Pro začátek stačí malý příklad. Používejte veřejně dostupné ukázky a neuvádějte přihlašovací údaje ani soukromé dokumenty.

Pokud chcete opravit formulaci v konkrétním kurzu, použijte postup pro příspěvky daného kurzu. Opakující se chování překladu, chybnou strukturu nebo opakovaně použitelné jazykové pravidlo nahlaste zde a odkažte na související problém kurzu, místo abyste kopírovali celou diskusi. Pokud si nejste jisti, napište to; správci vám pomohou určit rozsah.

Viz [Přispívání k jazykovým vylepšením](docs/language-contributions.md) pro hlášení od japonské komunity a příklad existujícího jazykového pravidla. Hlášení i kontrola příkladů jsou hodnotnými příspěvky, i když neodešlete změnu kódu. Správci by měli při popisu výsledných oprav poděkovat oznamovatelům i recenzentům.

## Dohoda o příspěvcích

Tento projekt vítá příspěvky a návrhy. U většiny příspěvků je nutné souhlasit s
Licenční smlouvou přispěvatele (CLA) v níž prohlašujete, že máte právo nám udělit a skutečně udělujete
práva k použití vašeho příspěvku. Podrobnosti najdete na adrese https://cla.opensource.microsoft.com.

Když odešlete žádost o začlenění změn, bot CLA automaticky určí, zda je třeba poskytnout
CLA, a příslušně označí žádost o začlenění změn (např. kontrolou stavu nebo komentářem). Stačí postupovat podle pokynů
poskytnutých botem. Tento krok budete muset provést pouze jednou pro všechny repozitáře, které používají naši CLA.

## Nastavení vývojového prostředí

K nastavení vývojového prostředí tohoto projektu doporučujeme používat Poetry ke správě závislostí. Používáme `pyproject.toml` ke správě závislostí projektu, a proto byste k jejich instalaci měli použít Poetry.

### Vytvoření virtuálního prostředí

#### Pomocí pip

```bash
python -m venv .venv
```

#### Pomocí Poetry

Poetry při instalaci závislostí vytvoří a spravuje virtuální prostředí projektu:

```bash
poetry install
```

### Aktivace virtuálního prostředí

#### Pro pip i Poetry

- Windows:

    ```bash
    .venv\Scripts\activate.bat
    ```

- Mac/Linux:

    ```bash
    source .venv/bin/activate
    ```

#### Pomocí Poetry

```bash
poetry shell
```

### Instalace balíčku a požadovaných balíčků

#### Pomocí Poetry (z pyproject.toml)

```bash
poetry install
```

### Ruční testování

Před odesláním žádosti o začlenění změn je důležité otestovat funkčnost překladu na skutečné dokumentaci:

1. V kořenovém adresáři vytvořte testovací adresář:
    ```bash
    mkdir test_docs
    ```

2. Zkopírujte do testovacího adresáře markdownovou dokumentaci a obrázky, které chcete přeložit. Například:
    ```bash
    cp /path/to/your/docs/*.md test_docs/
    cp /path/to/your/images/*.png test_docs/
    ```

3. Nainstalujte balíček lokálně:
    ```bash
    pip install -e .
    ```

4. Spusťte Co-op Translator nad testovacími dokumenty:
    ```bash
    python -m co_op_translator --language-codes ko --root-dir test_docs
    ```

5. Zkontrolujte přeložené soubory v `test_docs/translations` a `test_docs/translated_images` ověřte, že:
   - Kvalita překladu je dobrá
   - Komentáře metadat jsou správné
   - Původní struktura markdownu je zachována
   - Odkazy a obrázky správně fungují

Toto ruční testování pomáhá zajistit, že vaše změny dobře fungují v reálných situacích.

### Proměnné prostředí

1. Vytvořte soubor `.env` v kořenovém adresáři zkopírováním dodaného souboru `.env.template` .
1. Vyplňte proměnné prostředí podle pokynů.

> [!TIP]
>
> ### Další možnosti vývojového prostředí
>
> Kromě místního spuštění projektu můžete jako alternativní nastavení vývojového prostředí použít také GitHub Codespaces nebo VS Code Dev Containers.
>
> #### GitHub Codespaces
>
> Tyto ukázky můžete spustit virtuálně pomocí GitHub Codespaces; není potřeba žádné další nastavení ani konfigurace.
>
> Tlačítko otevře v prohlížeči webovou instanci VS Code:
>
> 1. Otevřete šablonu (může to trvat několik minut):
>
>     [![Otevřít v GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/azure/co-op-translator)
>
> #### Místní spuštění pomocí VS Code Dev Containers
>
> ⚠️ Tato možnost bude fungovat pouze tehdy, pokud má Docker Desktop přiděleno alespoň 16 GB RAM. Pokud máte méně než 16 GB RAM, můžete zkusit možnost [GitHub Codespaces](#github-codespaces) nebo [nastavit prostředí místně](#development-environment-setup).
>
> Související možností je VS Code Dev Containers, který otevře projekt v místním VS Code pomocí rozšíření [Dev Containers](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers):
>
> 1. Spusťte Docker Desktop (pokud jej ještě nemáte, nainstalujte jej)
> 2. Otevřete projekt:
>
>    [![Otevřít v Dev Containers](https://img.shields.io/static/v1?style=for-the-badge&label=Dev%20Containers&message=Open&color=blue&logo=visualstudiocode)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/azure/co-op-translator)


### Styl kódu

Používáme [Black](https://github.com/psf/black) jako formátovač kódu Pythonu, abychom zachovali jednotný styl kódu v celém projektu. Black je nekompromisní formátovač kódu, který automaticky přeformátuje kód Pythonu tak, aby odpovídal stylu Black.

U modulů, které znovu exportují balíčky, například `__init__.py`, dávejte přednost explicitním importům a explicitnímu `__all__` seznamu před importy se zástupným znakem.

#### Konfigurace

Konfigurace Black je uvedena v souboru `pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
```

#### Instalace Black

Black lze nainstalovat pomocí Poetry ((doporučeno)) nebo pip:

##### Pomocí Poetry

Black se nainstaluje automaticky při nastavení vývojového prostředí:
```bash
poetry install
```

##### Pomocí pip

Pokud používáte pip, můžete Black nainstalovat přímo:
```bash
pip install black
```

#### Použití Black

##### Pomocí Poetry

1. Naformátujte všechny soubory Pythonu v projektu:
    ```bash
    poetry run black .
    ```

2. Naformátujte konkrétní soubor nebo adresář:
    ```bash
    poetry run black path/to/file_or_directory
    ```

##### Pomocí pip

1. Naformátujte všechny soubory Pythonu v projektu:
    ```bash
    black .
    ```

2. Naformátujte konkrétní soubor nebo adresář:
    ```bash
    black path/to/file_or_directory
    ```

> [!TIP]
> Doporučujeme nastavit editor tak, aby při ukládání automaticky formátoval kód pomocí Black. Většina moderních editorů tuto možnost podporuje prostřednictvím rozšíření nebo pluginů.

## Spuštění Co-op Translator

Při spuštění Co-op Translator pomocí Poetry ve vašem prostředí postupujte takto:

1. Přejděte do adresáře, ve kterém chcete provádět testy překladu, nebo pro testování vytvořte dočasnou složku.

2. Spusťte následující příkaz. Nahraďte `-l ko` kódem jazyka, do kterého chcete překládat. Příznak `-d` označuje režim ladění.

    ```bash
    poetry run co-op-translator translate -l ko -d
    ```

> [!NOTE]
> Ujistěte se, že je vaše prostředí Poetry aktivní (poetry shell) ještě před spuštěním příkazu.

## Přidání nového jazyka

Vítáme příspěvky, které přidávají podporu nových jazyků. Před otevřením žádosti o začlenění změn proveďte následující kroky, aby kontrola proběhla hladce.

1. Přidejte jazyk do mapování písem
   - Upravte `src/co_op_translator/fonts/font_language_mappings.yml`
   - Přidejte položku s těmito údaji:
     - `code`: jazykový kód podobný kódu ISO (např. `vi`)
     - `name`: uživatelsky přívětivý zobrazovaný název
     - `font`: písmo dodávané v `src/co_op_translator/fonts/` které podporuje dané písmo
     - `rtl`: `true` pokud se píše zprava doleva, jinak `false`

2. Zahrňte potřebné soubory písem (pokud jsou potřeba)
   - Pokud je potřeba nové písmo, ověřte slučitelnost licence s distribucí jako open source
   - Přidejte soubor písma do `src/co_op_translator/fonts/`

3. Místní ověření
   - Spusťte překlady pro malou ukázku (markdownu, obrázků a notebooků podle potřeby)
   - Ověřte, že se výstup správně zobrazuje, včetně písem a případného rozvržení zprava doleva

4. Aktualizujte dokumentaci
   - Zajistěte, aby se jazyk objevil v `docs/supported-languages.md`
   - Není třeba měnit `docs/readme-languages-template.md` ; tento soubor se generuje ze seznamu podporovaných jazyků

5. Otevřete žádost o začlenění změn
   - Popište přidaný jazyk a případné licenční/podmínky pro písmo
   - Pokud možno přiložte snímky obrazovky se zobrazeným výstupem

Příklad položky YAML:

```yaml
new_lang(code):
  name: "New Language"
  font: "NotoSans-Medium.ttf"
  rtl: false
```

### Otestování nového jazyka

Nový jazyk můžete otestovat spuštěním následujícího příkazu:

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

## Správci

### Zpráva o revizi a strategie sloučení

Abychom zajistili jednotnost a přehlednost historie revizí projektu, používáme určitý formát zpráv o revizi **pro závěrečnou zprávu o revizi** při použití strategie **Squash and Merge** .

Když je žádost o začlenění změn (PR) sloučena, jednotlivé revize se sloučí do jediné revize. Závěrečná zpráva o revizi by měla mít následující formát, aby historie zůstala přehledná a jednotná.

#### Formát zprávy o revizi (pro Squash and Merge)

Pro zprávy o revizi používáme následující formát:

```bash
<type>: <description> (#<PR number>)
```

- **typ**: Určuje kategorii revize. Používáme následující typy:
  - `Docs`: Pro aktualizace dokumentace.
  - `Build`: Pro změny týkající se sestavovacího systému nebo závislostí, včetně aktualizací konfiguračních souborů, pracovních postupů CI nebo souboru Dockerfile.
  - `Core`: Pro úpravy základních funkcí nebo vlastností projektu, zejména těch, které se týkají souborů v adresáři `src/co_op_translator/core` .

- **popis**: Stručné shrnutí změny.
- **číslo PR**: Číslo žádosti o začlenění změn související s revizí.

**Příklady**:

- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

> [!NOTE]
> V současnosti se předpony **`Docs`**, **`Core`**, a **`Build`** automaticky přidávají k názvům žádostí o začlenění změn na základě štítků použitých na upravený zdrojový kód. Pokud je použit správný štítek, obvykle není třeba název žádosti ručně aktualizovat. Stačí ověřit, že je vše správně a předpona byla správně vygenerována.

#### Strategie sloučení

Používáme strategii **Squash and Merge** jako výchozí strategii pro žádosti o začlenění změn. Tato strategie zajišťuje, že zprávy o revizích budou odpovídat našemu formátu, i když mu jednotlivé revize neodpovídají.

**Důvody**:

- Přehledná, lineární historie projektu.
- Jednotné zprávy o revizích.
- Méně balastu způsobeného drobnými revizemi (např. „oprava překlepu“).

Při sloučení zajistěte, aby závěrečná zpráva o revizi odpovídala výše uvedenému formátu.

**Příklad strategie Squash and Merge**
Pokud žádost o začlenění změn obsahuje následující revize:

- `fix typo`
- `update README`
- `adjust formatting`

měly by být sloučeny do jedné revize:
`Docs: Improve documentation clarity and formatting (#65)`

### Proces vydávání verzí

Tato část popisuje nejjednodušší způsob, jak mohou správci vydat novou verzi Co-op Translator.

#### 1. Zvyšte číslo verze v souboru `pyproject.toml`

1. Určete číslo další verze (používáme sémantické verzování: `MAJOR.MINOR.PATCH`).
2. Upravte `pyproject.toml` a aktualizujte pole `version` v části `[tool.poetry]`.
3. Otevřete samostatnou žádost o začlenění změn, která mění pouze verzi (a případné automaticky aktualizované soubory zámku/metadat, pokud existují).
4. Po kontrole použijte strategii **Squash and Merge** a zajistěte, aby závěrečná zpráva o revizi odpovídala výše uvedenému formátu.

#### 2. Vytvořte vydání na GitHubu

Před prvním důvěryhodným publikováním z tohoto repozitáře nakonfigurujte pro projekt PyPI Trusted Publishing, aby pracovní postup GitHub Actions mohl vyměnit identitu GitHub OIDC za oprávnění k nahrání balíčku na PyPI. Tím se v pracovním postupu publikování nahradí tokeny API vázané na repozitář.

1. Přejděte na stránku repozitáře GitHubu a otevřete **Vydání** → **Vytvořit nové vydání**.
2. Vytvořte nový tag (například `v0.13.0`) z větve `main` .
3. Nastavte název vydání na stejnou verzi (například `v0.13.0`).
4. Klikněte na **Vygenerovat poznámky k vydání** a automaticky vyplňte seznam změn.
5. Text můžete případně upravit (například zvýraznit nově podporované jazyky nebo důležité změny).
6. Publikujte vydání.
7. Ověřte, že pracovní postup publikování na PyPI proběhl úspěšně a že se nový balíček zobrazuje na stránce projektu.
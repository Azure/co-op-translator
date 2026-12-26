# Bidra till Co-op Translator

## Ditt första bidrag: ingen kodning krävs

Kan du ett språk och har upptäckt ett översättningsproblem? Du kan hjälpa till utan att installera Python, konfigurera ett API eller skriva en prompt.

Skapa en [rapport om översättningsfeedback](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml) och berätta:

1. Vilket språk granskar du?
2. Var hittade du problemet? Ta med en länk till dokumentet och avsnittet.
3. Vad står det i originaltexten och den aktuella översättningen?
4. Vad skulle du ändra och varför? Om du är osäker kan du i stället beskriva vad som är oklart.

Du kan också granska någon annans förslag: förklara om det bevarar betydelsen, ge sammanhang och nämn regionala skillnader eller terminologiska skillnader. Ett litet exempel räcker för att komma igång. Använd offentliga utdrag och ta inte med autentiseringsuppgifter eller privata dokument.

Om du vill korrigera en formulering som är specifik för en kurs använder du kursens bidragsprocess. Rapportera återkommande översättningsbeteenden, trasig struktur eller en återanvändbar språkregel här, och länka till eventuella relaterade kursärenden i stället för att kopiera hela diskussionen. Säg till om du är osäker; underhållarna kan hjälpa till att avgöra omfattningen.

Se [Bidra med språkförbättringar](docs/language-contributions.md) för en japansk rapport från communityn och ett exempel på en befintlig språkregel. Det är värdefulla bidrag att rapportera och granska exempel, även om du inte skickar in en kodändring. Underhållarna bör uppmärksamma rapportörer och granskare när de beskriver de resulterande korrigeringarna.

## Avtal för pull requests

Projektet välkomnar bidrag och förslag. För de flesta bidrag krävs att du godkänner ett
licensavtal för bidragsgivare (CLA) där du förklarar att du har rätt att bevilja oss, och faktiskt beviljar oss,
rättigheterna att använda ditt bidrag. Mer information finns på https://cla.opensource.microsoft.com.

När du skickar in en pull request avgör en CLA-bot automatiskt om du behöver tillhandahålla
ett CLA och markerar PR:en på lämpligt sätt (t.ex. statuskontroll, kommentar). Följ helt enkelt instruktionerna
från boten. Du behöver bara göra detta en gång för alla repositorier som använder vårt CLA.

## Konfigurera utvecklingsmiljön

Vi rekommenderar att du använder Poetry för att hantera beroenden när du konfigurerar utvecklingsmiljön för det här projektet. Vi använder `pyproject.toml` för att hantera projektets beroenden och därför bör du använda Poetry för att installera dem.

### Skapa en virtuell miljö

#### Med pip

```bash
python -m venv .venv
```

#### Med Poetry

Poetry skapar och hanterar projektets virtuella miljö när beroenden installeras:

```bash
poetry install
```

### Aktivera den virtuella miljön

#### För både pip och Poetry

- Windows:

    ```bash
    .venv\Scripts\activate.bat
    ```

- Mac/Linux:

    ```bash
    source .venv/bin/activate
    ```

#### Med Poetry

```bash
poetry shell
```

### Installera paketet och nödvändiga paket

#### Med Poetry (från pyproject.toml)

```bash
poetry install
```

### Manuell testning

Innan du skickar in en PR är det viktigt att testa översättningsfunktionen med verklig dokumentation:

1. Skapa en testkatalog i rotkatalogen:
    ```bash
    mkdir test_docs
    ```

2. Kopiera den Markdown-dokumentation och de bilder som du vill översätta till testkatalogen. Till exempel:
    ```bash
    cp /path/to/your/docs/*.md test_docs/
    cp /path/to/your/images/*.png test_docs/
    ```

3. Installera paketet lokalt:
    ```bash
    pip install -e .
    ```

4. Kör Co-op Translator på testdokumenten:
    ```bash
    python -m co_op_translator --language-codes ko --root-dir test_docs
    ```

5. Kontrollera de översatta filerna i `test_docs/translations` och `test_docs/translated_images` för att verifiera:
   - Översättningens kvalitet
   - Att metadatakommentarerna är korrekta
   - Att den ursprungliga Markdown-strukturen bevaras
   - Att länkar och bilder fungerar som de ska

Den här manuella testningen hjälper till att säkerställa att ändringarna fungerar väl i verkliga situationer.

### Miljövariabler

1. Skapa en `.env` fil i rotkatalogen genom att kopiera den medföljande `.env.template` filen.
1. Fyll i miljövariablerna enligt anvisningarna.

> [!TIP]
>
> ### Fler alternativ för utvecklingsmiljön
>
> Utöver att köra projektet lokalt kan du också använda GitHub Codespaces eller VS Code Dev Containers som ett alternativ för utvecklingsmiljön.
>
> #### GitHub Codespaces
>
> Du kan köra exemplen virtuellt med GitHub Codespaces; inga ytterligare inställningar eller någon särskild konfiguration krävs.
>
> Knappen öppnar en webbaserad VS Code-instans i din webbläsare:
>
> 1. Öppna mallen (det kan ta flera minuter):
>
>     [![Öppna i GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/azure/co-op-translator)
>
> #### Kör lokalt med VS Code Dev Containers
>
> ⚠️ Det här alternativet fungerar bara om Docker Desktop har tilldelats minst 16 GB RAM. Om du har mindre än 16 GB RAM kan du prova [alternativet GitHub Codespaces](#github-codespaces) eller [konfigurera det lokalt](#development-environment-setup).
>
> Ett liknande alternativ är VS Code Dev Containers, som öppnar projektet i din lokala VS Code med hjälp av [tillägget Dev Containers](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers):
>
> 1. Starta Docker Desktop (installera det om det inte redan är installerat)
> 2. Öppna projektet:
>
>    [![Öppna i Dev Containers](https://img.shields.io/static/v1?style=for-the-badge&label=Dev%20Containers&message=Open&color=blue&logo=visualstudiocode)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/azure/co-op-translator)


### Kodstil

Vi använder [Black](https://github.com/psf/black) som formatterare för Python-kod för att upprätthålla en konsekvent kodstil i hela projektet. Black är en strikt kodformatterare som automatiskt formaterar om Python-kod så att den följer kodstilen i Black.

För moduler som återexporterar paket, till exempel `__init__.py`, föredrar du explicita importer och en explicit `__all__` lista framför jokerteckenimporter.

#### Konfiguration

Konfigurationen av Black anges i vår `pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
```

#### Installera Black

Du kan installera Black med antingen Poetry (rekommenderas) eller pip:

##### Med Poetry

Black installeras automatiskt när du konfigurerar utvecklingsmiljön:
```bash
poetry install
```

##### Med pip

Om du använder pip kan du installera Black direkt:
```bash
pip install black
```

#### Använda Black

##### Med Poetry

1. Formatera alla Python-filer i projektet:
    ```bash
    poetry run black .
    ```

2. Formatera en specifik fil eller katalog:
    ```bash
    poetry run black path/to/file_or_directory
    ```

##### Med pip

1. Formatera alla Python-filer i projektet:
    ```bash
    black .
    ```

2. Formatera en specifik fil eller katalog:
    ```bash
    black path/to/file_or_directory
    ```

> [!TIP]
> Vi rekommenderar att du ställer in redigeraren så att den automatiskt formaterar koden med Black när du sparar. De flesta moderna redigerare stöder detta via tillägg eller plugin-program.

## Köra Co-op Translator

Följ de här stegen för att köra Co-op Translator med Poetry i din miljö:

1. Gå till katalogen där du vill utföra översättningstester eller skapa en tillfällig mapp för testning.

2. Kör följande kommando. Ersätt `-l ko` med språkkoden för det språk du vill översätta till. Flaggan `-d` anger felsökningsläge.

    ```bash
    poetry run co-op-translator translate -l ko -d
    ```

> [!NOTE]
> Se till att Poetry-miljön är aktiverad (poetry shell) innan du kör kommandot.

## Bidra med ett nytt språk

Vi välkomnar bidrag som lägger till stöd för nya språk. Slutför stegen nedan innan du öppnar en PR för att underlätta granskningen.

1. Lägg till språket i teckensnittsmappningen
   - Redigera `src/co_op_translator/fonts/font_language_mappings.yml`
   - Lägg till en post med:
     - `code`: ISO-liknande språkkod (t.ex. `vi`)
     - `name`: ett lättbegripligt visningsnamn
     - `font`: ett teckensnitt som ingår i `src/co_op_translator/fonts/` och stöder skriftsystemet
     - `rtl`: `true` om språket skrivs från höger till vänster, annars `false`

2. Ta med nödvändiga teckensnittsfiler (om det behövs)
   - Om ett nytt teckensnitt krävs ska du kontrollera att licensen är förenlig med distribution som öppen källkod
   - Lägg till teckensnittsfilen i `src/co_op_translator/fonts/`

3. Lokal verifiering
   - Kör översättningar för ett litet urval (Markdown, bilder och notebook-filer där så är lämpligt)
   - Kontrollera att resultatet renderas korrekt, inklusive teckensnitt och eventuell RTL-layout

4. Uppdatera dokumentationen
   - Se till att språket visas i `docs/supported-languages.md`
   - Inga ändringar av `docs/readme-languages-template.md` behövs; den genereras från listan över språk som stöds

5. Öppna en PR
   - Beskriv vilket språk som lagts till och eventuella överväganden kring/teckensnittslicenser
   - Bifoga om möjligt skärmbilder av renderade resultat

Exempel på YAML-post:

```yaml
new_lang(code):
  name: "New Language"
  font: "NotoSans-Medium.ttf"
  rtl: false
```

### Testa det nya språket

Du kan testa det nya språket genom att köra följande kommando:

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

## Underhållare

### Commitmeddelande och sammanfogningsstrategi

För att säkerställa enhetlighet och tydlighet i projektets commit-historik följer vi ett särskilt format för commitmeddelanden **för det slutliga commitmeddelandet** när du använder strategin **Squash and Merge** .

När en pull request (PR) sammanfogas slås de enskilda commit-meddelandena ihop till en enda commit. Det slutliga commitmeddelandet ska följa formatet nedan för att hålla historiken ren och enhetlig.

#### Format för commitmeddelanden (för squash and merge)

Vi använder följande format för commitmeddelanden:

```bash
<type>: <description> (#<PR number>)
```

- **typ**: Anger commitens kategori. Vi använder följande typer:
  - `Docs`: För dokumentationsuppdateringar.
  - `Build`: För ändringar som rör byggsystemet eller beroenden, inklusive uppdateringar av konfigurationsfiler, CI-arbetsflöden eller Dockerfile.
  - `Core`: För ändringar av projektets kärnfunktioner eller funktioner, särskilt sådana som berör filer i `src/co_op_translator/core` katalogen.

- **beskrivning**: En kortfattad sammanfattning av ändringen.
- **PR-nummer**: Numret på pull requesten som committen hör till.

**Exempel**:

- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

> [!NOTE]
> För närvarande läggs prefixen **`Docs`**, **`Core`**, och **`Build`** automatiskt till i PR-titlar utifrån etiketterna som tillämpas på den ändrade källkoden. Om rätt etikett används behöver du vanligtvis inte uppdatera PR-titeln manuellt. Du behöver bara kontrollera att allt är korrekt och att prefixet har genererats på rätt sätt.

#### Sammanfogningsstrategi

Vi använder **Squash and Merge** som standardstrategi för pull requests. Strategin säkerställer att commitmeddelandena följer vårt format, även om enskilda commits inte gör det.

**Skäl**:

- En ren, linjär projekthistorik.
- Enhetliga commitmeddelanden.
- Mindre brus från små commits (t.ex. ”rätta stavfel”).

När du sammanfogar ska du se till att det slutliga commitmeddelandet följer formatet som beskrivs ovan.

**Exempel på Squash and Merge**
Om en PR innehåller följande commits:

- `fix typo`
- `update README`
- `adjust formatting`

ska de slås ihop till:
`Docs: Improve documentation clarity and formatting (#65)`

### Versionspubliceringsprocess

I det här avsnittet beskrivs det enklaste sättet för underhållare att publicera en ny version av Co-op Translator.

#### 1. Höj versionen i `pyproject.toml`

1. Bestäm nästa versionsnummer (vi följer semantisk versionshantering: `MAJOR.MINOR.PATCH`).
2. Redigera `pyproject.toml` och uppdatera fältet `version` under `[tool.poetry]`.
3. Öppna en separat pull request som endast ändrar versionen (och eventuella automatiskt uppdaterade lås-/metadatafiler, om sådana finns).
4. Efter granskning använder du **Squash and Merge** och ser till att det slutliga commitmeddelandet följer formatet som beskrivs ovan.

#### 2. Skapa en GitHub-release

Innan du gör den första betrodda publiceringen från det här repositoriet konfigurerar du PyPI Trusted Publishing för projektet, så att GitHub Actions-arbetsflödet kan utbyta GitHubs OIDC-identitet mot behörighet att ladda upp till PyPI. Därmed ersätts API-token som är begränsade till repositoriet i publiceringsarbetsflödet.

1. Gå till GitHub-repositoriets sida och öppna **Releases** → **Skapa en ny release**.
2. Skapa en ny tagg (till exempel `v0.13.0`) från grenen `main` .
3. Ange samma versionsnummer som release-titel (till exempel `v0.13.0`).
4. Klicka på **Generera release notes** för att fylla i ändringsloggen automatiskt.
5. Redigera texten om du vill (till exempel för att lyfta fram nyligen tillagda språk eller viktiga ändringar).
6. Publicera releasen.
7. Kontrollera att PyPI-publiceringsarbetsflödet slutförs utan fel och att det nya paketet visas på projektsidan.
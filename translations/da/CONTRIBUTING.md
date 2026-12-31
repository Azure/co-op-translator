# Bidrag til Co-op Translator

## Dit første bidrag: ingen kodning nødvendig

Kan du et sprog og har opdaget et oversættelsesproblem? Du kan hjælpe uden at installere Python, konfigurere en API eller skrive en prompt.

Opret en [rapport om oversættelsesfeedback](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml) og del følgende:

1. Hvilket sprog gennemgår du?
2. Hvor fandt du problemet? Medtag et link til dokumentet og afsnittet.
3. Hvad står der i originalteksten og den aktuelle oversættelse?
4. Hvad ville du ændre, og hvorfor? Hvis du er usikker, kan du i stedet beskrive, hvad der er forvirrende.

Du kan også gennemgå en andens forslag: forklar, om det bevarer betydningen, giv kontekst, og nævn regionale forskelle eller forskelle i terminologi. Et lille eksempel er nok til at komme i gang. Brug offentligt tilgængelige uddrag, og medtag ikke loginoplysninger eller private dokumenter.

Hvis en formulering skal rettes specifikt for et kursus, skal du følge kursets bidragsproces. Hvis det handler om tilbagevendende oversættelsesadfærd, ødelagt struktur eller en genanvendelig sprogregel, skal du rapportere det her og linke til eventuelle relaterede issues for kurset i stedet for at kopiere hele diskussionen. Hvis du er usikker, så sig det; vedligeholderne kan hjælpe med at afgrænse omfanget.

Se [Sådan bidrager du med sproglige forbedringer](docs/language-contributions.md) for en japansk community-rapport og et eksisterende eksempel på en sprogregel. Det er værdifuldt at rapportere og gennemgå eksempler, også selvom du ikke indsender kodeændringer. Vedligeholderne bør anerkende dem, der rapporterer og gennemgår, når de beskriver de efterfølgende rettelser.

## Aftale for pull requests

Dette projekt byder bidrag og forslag velkommen. De fleste bidrag kræver, at du accepterer en
Contributor License Agreement (CLA) hvori du erklærer, at du har ret til og faktisk giver os
rettighederne til at bruge dit bidrag. Du kan finde flere oplysninger på https://cla.opensource.microsoft.com.

Når du indsender en pull request, afgør en CLA-bot automatisk, om du skal indsende
en CLA, og markerer PR'en korrekt (f.eks. statuskontrol, kommentar). Følg blot instruktionerne
fra botten. Du behøver kun at gøre dette én gang for alle repositorier, der bruger vores CLA.

## Opsætning af udviklingsmiljø

Til opsætning af udviklingsmiljøet for dette projekt anbefaler vi at bruge Poetry til håndtering af afhængigheder. Vi bruger `pyproject.toml` til at håndtere projektets afhængigheder, og derfor skal du bruge Poetry til at installere dem.

### Opret et virtuelt miljø

#### Med pip

```bash
python -m venv .venv
```

#### Med Poetry

Poetry opretter og administrerer projektets virtuelle miljø, når afhængighederne installeres:

```bash
poetry install
```

### Aktivér det virtuelle miljø

#### Både med pip og Poetry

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

### Installation af pakken og påkrævede pakker

#### Med Poetry (fra pyproject.toml)

```bash
poetry install
```

### Manuel test

Før du indsender en PR, er det vigtigt at teste oversættelsesfunktionaliteten med rigtig dokumentation:

1. Opret en testmappe i rodmappen:
    ```bash
    mkdir test_docs
    ```

2. Kopiér den Markdown-dokumentation og de billeder, du vil oversætte, til testmappen. For eksempel:
    ```bash
    cp /path/to/your/docs/*.md test_docs/
    cp /path/to/your/images/*.png test_docs/
    ```

3. Installér pakken lokalt:
    ```bash
    pip install -e .
    ```

4. Kør Co-op Translator på dine testdokumenter:
    ```bash
    python -m co_op_translator --language-codes ko --root-dir test_docs
    ```

5. Kontrollér de oversatte filer i `test_docs/translations` og `test_docs/translated_images` for at bekræfte følgende:
   - Oversættelsens kvalitet
   - At metadata-kommentarerne er korrekte
   - At den oprindelige Markdown-struktur er bevaret
   - At links og billeder fungerer korrekt

Denne manuelle test hjælper med at sikre, at dine ændringer fungerer godt i virkelige scenarier.

### Miljøvariabler

1. Opret en `.env` fil i rodmappen ved at kopiere den medfølgende `.env.template` fil.
1. Udfyld miljøvariablerne som anvist.

> [!TIP]
>
> ### Flere muligheder for udviklingsmiljøet
>
> Ud over at køre projektet lokalt kan du også bruge GitHub Codespaces eller VS Code Dev Containers som alternativ opsætning af udviklingsmiljøet.
>
> #### GitHub Codespaces
>
> Du kan køre disse eksempler virtuelt med GitHub Codespaces; der kræves ingen yderligere indstillinger eller opsætning.
>
> Knappen åbner en webbaseret VS Code-instans i din browser:
>
> 1. Åbn skabelonen (det kan tage flere minutter):
>
>     [![Åbn i GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/azure/co-op-translator)
>
> #### Kør lokalt med VS Code Dev Containers
>
> ⚠️ Denne mulighed fungerer kun, hvis din Docker Desktop har fået tildelt mindst 16 GB RAM. Hvis du har mindre end 16 GB RAM, kan du prøve [muligheden GitHub Codespaces](#github-codespaces) eller [konfigurere det lokalt](#development-environment-setup).
>
> En relateret mulighed er VS Code Dev Containers, som åbner projektet i din lokale VS Code ved hjælp af [Dev Containers-udvidelsen](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers):
>
> 1. Start Docker Desktop (installér det, hvis det ikke allerede er installeret)
> 2. Åbn projektet:
>
>    [![Åbn i Dev Containers](https://img.shields.io/static/v1?style=for-the-badge&label=Dev%20Containers&message=Open&color=blue&logo=visualstudiocode)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/azure/co-op-translator)


### Kodestil

Vi bruger [Black](https://github.com/psf/black) som vores Python-kodeformateringsværktøj for at sikre en ensartet kodestil i hele projektet. Black er et kompromisløst kodeformateringsværktøj, der automatisk omformaterer Python-kode, så den følger kodestilen i Black.

For pakke-reeksportmoduler som `__init__.py`foretrækkes eksplicitte importer og en eksplicit `__all__` liste frem for wildcard-importer.

#### Konfiguration

Black-konfigurationen er angivet i vores `pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
```

#### Installation af Black

Du kan installere Black enten med Poetry (anbefales) eller pip:

##### Med Poetry

Black installeres automatisk, når du opsætter udviklingsmiljøet:
```bash
poetry install
```

##### Med pip

Hvis du bruger pip, kan du installere Black direkte:
```bash
pip install black
```

#### Brug af Black

##### Med Poetry

1. Formatér alle Python-filer i projektet:
    ```bash
    poetry run black .
    ```

2. Formatér en bestemt fil eller mappe:
    ```bash
    poetry run black path/to/file_or_directory
    ```

##### Med pip

1. Formatér alle Python-filer i projektet:
    ```bash
    black .
    ```

2. Formatér en bestemt fil eller mappe:
    ```bash
    black path/to/file_or_directory
    ```

> [!TIP]
> Vi anbefaler, at du konfigurerer din editor til automatisk at formatere kode med Black, når du gemmer. De fleste moderne editorer understøtter dette via udvidelser eller plugins.

## Kørsel af Co-op Translator

Følg disse trin for at køre Co-op Translator med Poetry i dit miljø:

1. Gå til den mappe, hvor du vil udføre oversættelsestest, eller opret en midlertidig mappe til testformål.

2. Kør følgende kommando. Erstat `-l ko` med sprogkoden for det sprog, du vil oversætte til. Flaget `-d` angiver fejlsøgningstilstand.

    ```bash
    poetry run co-op-translator translate -l ko -d
    ```

> [!NOTE]
> Sørg for, at dit Poetry-miljø er aktiveret (poetry shell) før du kører kommandoen.

## Bidrag med et nyt sprog

Vi byder bidrag velkommen, der tilføjer understøttelse af nye sprog. Gennemfør nedenstående trin, før du åbner en PR, så gennemgangen forløber problemfrit.

1. Føj sproget til skrifttypekortlægningen
   - Redigér `src/co_op_translator/fonts/font_language_mappings.yml`
   - Tilføj en post med:
     - `code`: ISO-lignende sprogkode (f.eks. `vi`)
     - `name`: Brugervenligt visningsnavn
     - `font`: En skrifttype, der følger med `src/co_op_translator/fonts/` og understøtter skriftsystemet
     - `rtl`: `true` hvis den skrives fra højre mod venstre; ellers `false`

2. Medtag de nødvendige skrifttypefiler (hvis nødvendigt)
   - Hvis der kræves en ny skrifttype, skal du kontrollere, at licensen er kompatibel med open source-distribution
   - Føj skrifttypefilen til `src/co_op_translator/fonts/`

3. Lokal verifikation
   - Kør oversættelser for et lille eksempel (Markdown, billeder og notesbøger efter behov)
   - Kontrollér, at resultatet gengives korrekt, herunder skrifttyper og eventuelt RTL-layout

4. Opdatér dokumentationen
   - Sørg for, at sproget vises i `docs/supported-languages.md`
   - Der er ikke behov for ændringer i `docs/readme-languages-template.md` den genereres ud fra listen over understøttede sprog

5. Åbn en PR
   - Beskriv det tilføjede sprog og eventuelle overvejelser om skrifttypens/licens
   - Vedhæft om muligt skærmbilleder af de gengivne resultater

Eksempel på en YAML-post:

```yaml
new_lang(code):
  name: "New Language"
  font: "NotoSans-Medium.ttf"
  rtl: false
```

### Test det nye sprog

Du kan teste det nye sprog ved at køre følgende kommando:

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

## Vedligeholdere

### Commitmeddelelse og flette-strategi

For at sikre ensartethed og tydelighed i projektets commit-historik følger vi et bestemt format for commitmeddelelser **til den endelige commitmeddelelse** når du bruger strategien **Squash and Merge** .

Når en pull request (PR) flettes, samles de enkelte commits i én enkelt commit. Den endelige commitmeddelelse skal følge formatet nedenfor for at bevare en ren og ensartet historik.

#### Format for commitmeddelelser (ved squash and merge)

Vi bruger følgende format til commitmeddelelser:

```bash
<type>: <description> (#<PR number>)
```

- **type**: Angiver commit'ens kategori. Vi bruger følgende typer:
  - `Docs`: Til dokumentationsopdateringer.
  - `Build`: Til ændringer relateret til byggesystemet eller afhængigheder, herunder opdateringer af konfigurationsfiler, CI-workflows eller Dockerfile.
  - `Core`: Til ændringer af projektets kernefunktionalitet eller funktioner, især dem, der vedrører filer i `src/co_op_translator/core` mappen.

- **beskrivelse**: En kortfattet opsummering af ændringen.
- **PR-nummer**: Nummeret på den pull request, der er knyttet til commit'en.

**Eksempler**:

- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

> [!NOTE]
> I øjeblikket bliver præfikserne **`Docs`**, **`Core`**, og **`Build`** automatisk føjet til PR-titler på grundlag af de labels, der er anvendt på den ændrede kildekode. Så længe den korrekte label er anvendt, behøver du som regel ikke at opdatere PR-titlen manuelt. Du skal blot kontrollere, at alt er korrekt, og at præfikset er blevet genereret som forventet.

#### Flette-strategi

Vi bruger **Squash and Merge** som standardstrategi for pull requests. Denne strategi sikrer, at commitmeddelelser følger vores format, selvom de enkelte commits ikke gør det.

**Begrundelser**:

- En ren, lineær projekthistorik.
- Ensartede commitmeddelelser.
- Mindre støj fra små commits (f.eks. "ret tastefejl").

Når du fletter, skal du sikre, at den endelige commitmeddelelse følger det commitmeddelelsesformat, der er beskrevet ovenfor.

**Eksempel på Squash and Merge**
Hvis en PR indeholder følgende commits:

- `fix typo`
- `update README`
- `adjust formatting`

skal de samles i én commit:
`Docs: Improve documentation clarity and formatting (#65)`

### Udgivelsesproces

Dette afsnit beskriver den enkleste måde, hvorpå vedligeholderne kan udgive en ny version af Co-op Translator.

#### 1. Opdatér versionsnummeret i `pyproject.toml`

1. Beslut det næste versionsnummer (vi følger semantisk versionering: `MAJOR.MINOR.PATCH`).
2. Redigér `pyproject.toml` og opdatér feltet `version` under `[tool.poetry]`.
3. Åbn en dedikeret pull request, der kun ændrer versionen (og eventuelle automatisk opdaterede lock-/metadatafiler, hvis de findes).
4. Efter gennemgangen skal du bruge **Squash and Merge** og sikre, at den endelige commitmeddelelse følger det format, der er beskrevet ovenfor.

#### 2. Opret en GitHub-udgivelse

Før den første betroede udgivelse fra dette repository skal du konfigurere PyPI Trusted Publishing for projektet, så GitHub Actions-workflowet kan udveksle GitHub OIDC-identiteten med en PyPI-upload. Dette erstatter API-tokens, der er knyttet til repository'et, i udgivelsesworkflowet.

1. Gå til GitHub-repositoriets side, og åbn **Releases** → **Klad en ny udgivelse**.
2. Opret et nyt tag (for eksempel `v0.13.0`) fra grenen `main` .
3. Angiv udgivelsens titel til den samme version (for eksempel `v0.13.0`).
4. Klik på **Generate release notes** for automatisk at udfylde ændringsloggen.
5. Redigér eventuelt teksten (for eksempel for at fremhæve nyligt understøttede sprog eller vigtige ændringer).
6. Udgiv versionen.
7. Bekræft, at PyPI-udgivelsesworkflowet gennemføres, og at den nye pakke vises på projektsiden.
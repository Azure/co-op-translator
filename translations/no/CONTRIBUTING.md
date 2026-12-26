# Bidra til Co-op Translator

## Ditt første bidrag: ingen koding nødvendig

Kan du et språk og har oppdaget et oversettelsesproblem? Du kan hjelpe uten å installere Python, konfigurere et API eller skrive en prompt.

Opprett en [tilbakemeldingsrapport om oversettelsen](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml) og oppgi:

1. Hvilket språk vurderer du?
2. Hvor fant du problemet? Ta med en lenke til dokumentet og en seksjon.
3. Hva står det i originalteksten og den gjeldende oversettelsen?
4. Hva ville du endret, og hvorfor? Hvis du er usikker, kan du heller beskrive hva som er uklart.

Du kan også vurdere andres forslag: forklar om det bevarer meningen, gi kontekst, og nevn regionale forskjeller eller forskjeller i terminologi. Et lite eksempel er nok for å komme i gang. Bruk offentlige utdrag, og ikke ta med påloggingsinformasjon eller private dokumenter.

Hvis det gjelder en ordlydsendring som er spesifikk for et kurs, følger du bidragsprosessen for det kurset. Hvis det gjelder gjentakende oversettelsesatferd, ødelagt struktur eller en gjenbrukbar språkregel, rapporterer du det her og lenker til eventuelle relaterte kursproblemer i stedet for å kopiere hele diskusjonen. Si fra hvis du er usikker; vedlikeholderne kan hjelpe med å avklare omfanget.

Se [Bidra med språklige forbedringer](docs/language-contributions.md) for en japansk rapport fra fellesskapet og et eksempel på en eksisterende språkregel. Det er verdifulle bidrag å rapportere og vurdere eksempler, selv om du ikke sender inn kodeendringer. Vedlikeholderne bør anerkjenne dem som rapporterer og vurderer, når de beskriver de resulterende rettingene.

## Avtale for pull-forespørsler

Dette prosjektet ønsker bidrag og forslag velkommen. De fleste bidrag krever at du godtar en
lisensavtale for bidragsytere (CLA) der du erklærer at du har rett til å gi oss, og faktisk gir oss,
rettighetene til å bruke bidraget ditt. Du finner mer informasjon på https://cla.opensource.microsoft.com.

Når du sender inn en pull-forespørsel, avgjør en CLA-robot automatisk om du må oppgi
en CLA, og merker PR-en deretter (f.eks. statuskontroll, kommentar). Følg ganske enkelt instruksjonene
fra roboten. Du trenger bare å gjøre dette én gang for alle repositorier som bruker CLA-en vår.

## Konfigurere utviklingsmiljøet

For å konfigurere utviklingsmiljøet for dette prosjektet anbefaler vi å bruke Poetry til å håndtere avhengigheter. Vi bruker `pyproject.toml` til å håndtere prosjektavhengigheter, og derfor bør du bruke Poetry til å installere avhengighetene.

### Opprett et virtuelt miljø

#### Bruke pip

```bash
python -m venv .venv
```

#### Bruke Poetry

Poetry oppretter og administrerer prosjektets virtuelle miljø når avhengighetene installeres:

```bash
poetry install
```

### Aktivere det virtuelle miljøet

#### For både pip og Poetry

- Windows:

    ```bash
    .venv\Scripts\activate.bat
    ```

- Mac/Linux:

    ```bash
    source .venv/bin/activate
    ```

#### Bruke Poetry

```bash
poetry shell
```

### Installere pakken og nødvendige pakker

#### Bruke Poetry (fra pyproject.toml)

```bash
poetry install
```

### Manuell testing

Før du sender inn en PR, er det viktig å teste oversettelsesfunksjonen med ekte dokumentasjon:

1. Opprett en testkatalog i rotkatalogen:
    ```bash
    mkdir test_docs
    ```

2. Kopier noe Markdown-dokumentasjon og noen bilder du vil oversette, til testkatalogen. For eksempel:
    ```bash
    cp /path/to/your/docs/*.md test_docs/
    cp /path/to/your/images/*.png test_docs/
    ```

3. Installer pakken lokalt:
    ```bash
    pip install -e .
    ```

4. Kjør Co-op Translator på testdokumentene dine:
    ```bash
    python -m co_op_translator --language-codes ko --root-dir test_docs
    ```

5. Kontroller de oversatte filene i `test_docs/translations` og `test_docs/translated_images` for å kontrollere:
   - Oversettelseskvaliteten
   - At metadatakommentarene er riktige
   - At den opprinnelige Markdown-strukturen er bevart
   - At lenker og bilder fungerer som de skal

Denne manuelle testingen bidrar til å sikre at endringene fungerer godt i virkelige situasjoner.

### Miljøvariabler

1. Opprett en `.env` fil i rotkatalogen ved å kopiere den oppgitte `.env.template` filen.
1. Fyll ut miljøvariablene slik veiledningen beskriver.

> [!TIP]
>
> ### Flere alternativer for utviklingsmiljø
>
> I tillegg til å kjøre prosjektet lokalt kan du også bruke GitHub Codespaces eller VS Code Dev Containers som et alternativt utviklingsmiljø.
>
> #### GitHub Codespaces
>
> Du kan kjøre disse eksemplene virtuelt ved hjelp av GitHub Codespaces; ingen ytterligere innstillinger eller konfigurasjon er nødvendig.
>
> Knappen åpner en nettbasert VS Code-forekomst i nettleseren din:
>
> 1. Åpne malen (dette kan ta flere minutter):
>
>     [![Åpne i GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/azure/co-op-translator)
>
> #### Kjøre lokalt med VS Code Dev Containers
>
> ⚠️ Dette alternativet fungerer bare hvis Docker Desktop er tildelt minst 16 GB RAM. Hvis du har mindre enn 16 GB RAM, kan du prøve [alternativet GitHub Codespaces](#github-codespaces) eller [konfigurere det lokalt](#development-environment-setup).
>
> Et beslektet alternativ er VS Code Dev Containers, som åpner prosjektet i din lokale VS Code ved hjelp av [Dev Containers-utvidelsen](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers):
>
> 1. Start Docker Desktop (installer det hvis det ikke allerede er installert)
> 2. Åpne prosjektet:
>
>    [![Åpne i Dev Containers](https://img.shields.io/static/v1?style=for-the-badge&label=Dev%20Containers&message=Open&color=blue&logo=visualstudiocode)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/azure/co-op-translator)


### Kodestil

Vi bruker [Black](https://github.com/psf/black) som Python-kodeformaterer for å opprettholde en konsekvent kodestil i hele prosjektet. Black er en kompromissløs kodeformaterer som automatisk formaterer Python-kode på nytt slik at den følger kodestilen til Black.

For pakkemoduler som eksporterer elementer på nytt, for eksempel `__init__.py`, bør du foretrekke eksplisitte importer og en eksplisitt `__all__` liste i stedet for jokertegnimporter.

#### Konfigurasjon

Black-konfigurasjonen er angitt i vår `pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
```

#### Installere Black

Du kan installere Black enten med Poetry (anbefalt) eller pip:

##### Med Poetry

Black installeres automatisk når du konfigurerer utviklingsmiljøet:
```bash
poetry install
```

##### Med pip

Hvis du bruker pip, kan du installere Black direkte:
```bash
pip install black
```

#### Bruke Black

##### Med Poetry

1. Formater alle Python-filer i prosjektet:
    ```bash
    poetry run black .
    ```

2. Formater en bestemt fil eller katalog:
    ```bash
    poetry run black path/to/file_or_directory
    ```

##### Med pip

1. Formater alle Python-filer i prosjektet:
    ```bash
    black .
    ```

2. Formater en bestemt fil eller katalog:
    ```bash
    black path/to/file_or_directory
    ```

> [!TIP]
> Vi anbefaler at du konfigurerer redigeringsprogrammet til å formatere kode automatisk med Black når du lagrer. De fleste moderne redigeringsprogrammer støtter dette gjennom utvidelser eller programtillegg.

## Kjøre Co-op Translator

Følg denne fremgangsmåten for å kjøre Co-op Translator med Poetry i miljøet ditt:

1. Gå til katalogen der du vil utføre oversettelsestester, eller opprett en midlertidig mappe til testing.

2. Kjør følgende kommando. Erstatt `-l ko` med språkkoden du vil oversette til. Flagget `-d` angir feilsøkingsmodus.

    ```bash
    poetry run co-op-translator translate -l ko -d
    ```

> [!NOTE]
> Kontroller at Poetry-miljøet er aktivert (poetry shell) før du kjører kommandoen.

## Bidra med et nytt språk

Vi ønsker bidrag som legger til støtte for nye språk, velkommen. Fullfør trinnene nedenfor før du åpner en PR, slik at gjennomgangen går så smidig som mulig.

1. Legg til språket i skrifttilordningen
   - Rediger `src/co_op_translator/fonts/font_language_mappings.yml`
   - Legg til en oppføring med:
     - `code`: ISO-lignende språkkode (f.eks. `vi`)
     - `name`: Brukervennlig visningsnavn
     - `font`: En skrift som følger med `src/co_op_translator/fonts/` og som støtter skriftsystemet
     - `rtl`: `true` hvis det skrives fra høyre mot venstre, ellers `false`

2. Inkluder nødvendige skriftfiler (hvis nødvendig)
   - Hvis en ny skrift er nødvendig, må du kontrollere at lisensen er kompatibel med distribusjon som åpen kildekode
   - Legg skriftfilen til `src/co_op_translator/fonts/`

3. Lokal verifisering
   - Kjør oversettelser for et lite utvalg (Markdown, bilder og notatbøker etter behov)
   - Kontroller at resultatet gjengis riktig, inkludert skrifter og eventuell RTL-layout

4. Oppdater dokumentasjonen
   - Sørg for at språket vises i `docs/supported-languages.md`
   - Ingen endringer i `docs/readme-languages-template.md` er nødvendig; den genereres fra listen over støttede språk

5. Åpne en PR
   - Beskriv språket som er lagt til, og eventuelle hensyn knyttet til skriftens/lisensiering
   - Legg ved skjermbilder av gjengitte resultater hvis mulig

Eksempel på YAML-oppføring:

```yaml
new_lang(code):
  name: "New Language"
  font: "NotoSans-Medium.ttf"
  rtl: false
```

### Test det nye språket

Du kan teste det nye språket ved å kjøre følgende kommando:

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

## Vedlikeholdere

### Commit-melding og flettestrategi

For å sikre konsekvens og tydelighet i prosjektets commit-historikk følger vi et bestemt format for commit-meldinger **for den endelige commit-meldingen** når du bruker strategien **Squash and Merge** .

Når en pull-forespørsel (PR) flettes, slås de enkelte commit-ene sammen til én commit. Den endelige commit-meldingen bør følge formatet nedenfor for å opprettholde en ryddig og konsekvent historikk.

#### Format for commit-meldinger (ved squash og fletting)

Vi bruker følgende format for commit-meldinger:

```bash
<type>: <description> (#<PR number>)
```

- **type**: Angir kategorien for commit-en. Vi bruker følgende typer:
  - `Docs`: For dokumentasjonsoppdateringer.
  - `Build`: For endringer knyttet til byggesystemet eller avhengigheter, inkludert oppdateringer av konfigurasjonsfiler, CI-arbeidsflyter eller Dockerfile.
  - `Core`: For endringer i prosjektets kjernefunksjonalitet eller funksjoner, særlig de som gjelder filer i `src/co_op_translator/core` katalogen.

- **beskrivelse**: En kortfattet oppsummering av endringen.
- **PR-nummer**: Nummeret på pull-forespørselen som er knyttet til commit-en.

**Eksempler**:

- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

> [!NOTE]
> For øyeblikket legges **`Docs`**, **`Core`**, og **`Build`** prefiksene automatisk til PR-titler basert på etikettene som er brukt på den endrede kildekoden. Så lenge riktig etikett er brukt, trenger du vanligvis ikke å oppdatere PR-tittelen manuelt. Du trenger bare å kontrollere at alt er riktig, og at prefikset er generert som det skal.

#### Flettestrategi

Vi bruker **Squash and Merge** som standardstrategi for pull-forespørsler. Denne strategien sørger for at commit-meldingene følger formatet vårt, selv om de enkelte commit-ene ikke gjør det.

**Begrunnelser**:

- En ryddig, lineær prosjekthistorikk.
- Konsekvente commit-meldinger.
- Mindre støy fra mindre commit-er (f.eks. «rett skrivefeil»).

Når du fletter, må du sørge for at den endelige commit-meldingen følger formatet for commit-meldinger som er beskrevet ovenfor.

**Eksempel på Squash and Merge**
Hvis en PR inneholder følgende commit-er:

- `fix typo`
- `update README`
- `adjust formatting`

skal de slås sammen til:
`Docs: Improve documentation clarity and formatting (#65)`

### Utgivelsesprosess

Denne delen beskriver den enkleste måten for vedlikeholdere å publisere en ny utgivelse av Co-op Translator på.

#### 1. Oppdater versjonsnummeret i `pyproject.toml`

1. Bestem det neste versjonsnummeret (vi følger semantisk versjonering: `MAJOR.MINOR.PATCH`).
2. Rediger `pyproject.toml` og oppdater feltet `version` under `[tool.poetry]`.
3. Åpne en egen pull-forespørsel som bare endrer versjonen (og eventuelle automatisk oppdaterte låse-/metadatafiler, hvis de finnes).
4. Etter gjennomgangen bruker du **Squash and Merge** og sørger for at den endelige commit-meldingen følger formatet som er beskrevet ovenfor.

#### 2. Opprett en GitHub-utgivelse

Før den første betrodde publiseringen fra dette repositoriet må du konfigurere PyPI Trusted Publishing for prosjektet, slik at GitHub Actions-arbeidsflyten kan utveksle GitHub OIDC-identiteten mot opplasting til PyPI. Dette erstatter API-tokener med tilgang begrenset til repositoriet i publiseringsarbeidsflyten.

1. Gå til GitHub-repositoriets side og åpne **Utgivelser** → **Utkast til en ny utgivelse**.
2. Opprett en ny tag (for eksempel `v0.13.0`) fra grenen `main` .
3. Angi samme versjon som tittel på utgivelsen (for eksempel `v0.13.0`).
4. Klikk på **Generer utgivelsesnotater** for å fylle ut endringsloggen automatisk.
5. Du kan eventuelt redigere teksten (for eksempel for å fremheve nylig støttede språk eller viktige endringer).
6. Publiser utgivelsen.
7. Bekreft at PyPI-publiseringsarbeidsflyten fullføres uten feil, og at den nye pakken vises på prosjektsiden.
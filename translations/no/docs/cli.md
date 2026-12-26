# CLI-referanse

Co-op Translator installerer disse kommandolinjeinngangene:

- `translate`
- `evaluate`
- `migrate-links`
- `co-op-review`
- `co-op-translator-mcp`

Kommandoene `translate`, `evaluate`, `migrate-links`, og `co-op-review` rutes via `co_op_translator.__main__`, som velger kommandoimplementasjonen basert på navnet på skriptet som ble startet. MCP-serveren bruker `co_op_translator.mcp.server` direkte.

Hvis du vurderer CLI, Python API og MCP, kan du begynne med [Velg arbeidsflyt](workflows.md).

## Konsollutdata

Interaktive terminaler bruker Rich-formatering for kommandooverskriften, fremdriften og sammendragene. CI og ikke-interaktive utdata går automatisk tilbake til ren tekst.

Angi `CO_OP_TRANSLATOR_OUTPUT_STYLE=plain` for å tvinge fram ren tekst, eller `CO_OP_TRANSLATOR_OUTPUT_STYLE=rich` for å tvinge fram Rich-utdata. Angi `CO_OP_TRANSLATOR_NO_PROGRESS=1` for å beholde sammendrag, men skjule aktive fremdriftslinjer.

Bruk `translate --json-events progress.ndjson` når et annet system trenger
maskinlesbar fremdrift. CLI fortsetter å vise utdata beregnet på mennesker, mens
NDJSON-filen mottar versjonerte `co-op.translation.event.v1` hendelser med
stabile felt som `type`, `stage_key`, `completed`, `total`, og
`current_path`.

## Første CLI-kjøring

Begynn her hvis du bruker Co-op Translator fra en terminal:

1. Konfigurer en LLM-leverandør som beskrevet i [Konfigurasjon](configuration.md).
2. Velg innholdstypen du vil oversette.
3. Kjør først en avgrenset kommando, for eksempel oversettelse av bare Markdown.
4. Bruk `--dry-run` før du gjør store endringer i repositoriet.
5. Bruk `co-op-review` etter oversettelsen for å kontrollere strukturen og om oversettelsene er oppdaterte.

| Mål | Kommando å begynne med |
| --- | --- |
| Oversett Markdown-dokumenter | `translate -l "ko" -md` |
| Oversett notatbøker | `translate -l "ko" -nb` |
| Oversett bildetekst | `translate -l "ko" -img` |
| Forhåndsvis arbeidet uten å skrive filer | `translate -l "ko" -md --dry-run` |
| Se gjennom eksisterende oversettelser | `co-op-review -l "ko"` |
| Oppdater lenker i notatbøker og Markdown | `migrate-links -l "ko" --dry-run` |
| Gjør verktøy tilgjengelige for en MCP-klient | Konfigurer [MCP-serveren](mcp.md) i stedet for å kjøre CLI-kommandoer direkte. |

## translate

Oversett Markdown-filer, notatbøker og bildetekst til ett eller flere målspråk.

```bash
translate -l "ko ja fr"
```

### Vanlige eksempler

Oversett bare Markdown:

```bash
translate -l "de" -md
```

Oversett bare notatbøker:

```bash
translate -l "zh-CN" -nb
```

Skriv dokumentasjonsoversettelser til `docs/i18n/<lang>/`:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md
```

`--source` er et alias for `--root-dir`, og `--output` er et alias for
`--translations-dir`. En utdatabane som allerede ligger under kilden, for eksempel
`--source docs --output docs/i18n`, håndteres riktig og blir automatisk
utelatt fra kildeoppdagelsen. Den samme banemodellen brukes ved oversettelse,
gjennomgang og lenkemigrering. Bildeutdata lagres under
`<source>/translated_images/`. Uten `--output`blir tekstutdata som standard lagret i
`<source>/translations/`.

Begrens søket og angi prosjektterminologi fra en UTF-8-kontekstfil:

```bash
translate --source docs --output docs/i18n -l "ko" -md \
  --include "guides/**/*.md" --exclude "archive/**" \
  --context-file translation-context.md --non-interactive
```

Konteksten settes inn etter Co-op Translators obligatoriske regler for Markdown-beskyttelse
, så den kan ikke slå av bevaring av kode eller lenkemål.

Oversett Markdown og bilder:

```bash
translate -l "pt-BR" -md -img
```

Oppdater eksisterende oversettelser ved å slette og opprette dem på nytt:

```bash
translate -l "ko" -u
```

Kjør uten interaktive spørsmål:

```bash
translate -l "ko ja" -md -y
```

Lagre logger:

```bash
translate -l "ko" -s
```

Skriv strukturerte fremdriftshendelser:

```bash
translate -l "ko ja" -md --json-events progress.ndjson
```

Opprett en plan før en stor kjøring:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md \
  --include "**/*.md" --dry-run --plan-json plan.json
```

Under `--dry-run`, `--plan-json` er den eneste forespurte utdatafilen som
skrives. Det kreves ikke legitimasjon for leverandøren.

### Tekstbasert samtidighet

Bruk `--concurrency` for å behandle flere tekstfil- og/språkpar samtidig:

```bash
translate -l "ko ja fr" -md -nb --concurrency 4
```

Standardverdien er `1`, som bevarer sekvensiell kjøring. Verdien må være et positivt
heltall. Grensen gjelder i hvert teksttrinn for nye og utdaterte Markdown- og
notatbokoversettelser, formateringsforsøk på nytt, `--fix`og språk som bare gjelder README-filer.
Deler og notatbokceller i en fil beholder den eksisterende behandlingsrekkefølgen.
Samtidighet for bildeoversettelse er uendret.

Velg en verdi som passer leverandørens grenser for forespørsler og tokener; reduser den hvis
leverandøren begrenser forespørsler. Denne innstillingen begrenser aktive fil- og/språkjobber,
ikke antall forespørsler per minutt. `--dry-run` er fortsatt et lokalt estimat og starter ingen
oversettelsesarbeidere.

### Alternativer

| Alternativ | Påkrevd | Beskrivelse |
| --- | --- | --- |
| `-l`, `--language-codes` | Ja | Språkkoder atskilt med mellomrom, for eksempel `"es fr de"`, eller `"all"`. |
| `-r`, `--root-dir`, `--source` | Nei | Kilderot. Standard er gjeldende katalog. |
| `--translations-dir`, `--output` | Nei | Utdatamappe for Markdown og notatbøker. Relative baner løses under kilden, med mindre de allerede inneholder kildeprefikset; standard er `translations`. |
| `--include` | Nei | Ta med kildebaner som samsvarer med dette glob-mønsteret. Gjenta for flere mønstre. |
| `--exclude` | Nei | Utelat kildebaner som samsvarer med dette glob-mønsteret. Gjenta for flere mønstre. |
| `--context-file` | Nei | Terminologi og stilinstruksjoner i UTF-8, brukt etter de obligatoriske reglene for bevaring av syntaks. |
| `--concurrency` | Nei | Maksimalt antall samtidige oversettelser av tekstfiler og/språk. Positivt heltall; standard er `1`. |
| `-u`, `--update` | Nei | Slett eksisterende oversettelser for valgte språk og opprett dem på nytt. |
| `-img`, `--images` | Nei | Oversett bare bildefiler. |
| `-md`, `--markdown` | Nei | Oversett bare Markdown-filer. |
| `-nb`, `--notebook` | Nei | Oversett bare Jupyter-notatbokfiler. |
| `-d`, `--debug` | Nei | Aktiver feilsøkingslogging i konsollen. |
| `-s`, `--save-logs` | Nei | Lagre logger på DEBUG-nivå under `<root-dir>/logs/`. |
| `--json-events` | Nei | Skriv maskinlesbare fremdriftshendelser for oversettelsen som NDJSON. |
| `--plan-json` | Nei | Skriv en versjonert JSON-oversettelsesplan. Dette er fortsatt aktivert under `--dry-run`. |
| `-x`, `--fix` | Nei | Oversett Markdown-filer med lav konfidens på nytt basert på tidligere evalueringsresultater. |
| `-c`, `--min-confidence` | Nei | Konfidensgrense for `--fix`. Standard er `0.7`. |
| `--add-disclaimer`, `--no-disclaimer` | Nei | Legg til eller undertrykk ansvarsfraskrivelser for maskinoversettelse. Aktivert som standard i CLI. |
| `-f`, `--fast` | Nei | Foreldet, rask bildemodus. |
| `-y`, `--yes`, `--non-interactive` | Nei | Bekreft spørsmål automatisk, nyttig i CI og agentkjøringer. |
| `--repo-url` | Nei | URL til repositoriet som brukes i veiledningen om sparse checkout for språktabellen i README. |
| `--migrate-language-folders` | Nei | Gi nytt navn til mapper med eldre aliaser, for eksempel `cn` eller `tw`, til kanoniske BCP 47-mapper. |
| `--dry-run` | Nei | Forhåndsvis migrering av språkmappen og oversettelsesestimater uten å skrive filer. |

Hvis ingen typeflag er angitt, `translate` behandler Markdown, notatbøker og bilder. Bilder bruker som standard GPT-6.1 Terra på Azure OpenAI. [Konfigurer Terra eller velg separat OCR](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

## evaluate

Evaluer kvaliteten på oversatt Markdown for ett språk.

!!! warning "Eksperimentell"
    `evaluate` er eksperimentell. Den kan bruke regelbaserte kvalitetskontroller og kontroller basert på LLM, skriver evalueringsresultater inn i oversettelsesmetadata, og både vurderingsmodellen og metadataatferden kan endres.

```bash
evaluate -l "ko"
```

### Vanlige eksempler

Bruk en strengere grense for lav konfidens:

```bash
evaluate -l "es" -c 0.8
```

Kjør bare regelbaserte kontroller:

```bash
evaluate -l "fr" -f
```

Kjør bare kontroller basert på LLM:

```bash
evaluate -l "ja" -D
```

### Alternativer

| Alternativ | Påkrevd | Beskrivelse |
| --- | --- | --- |
| `-l`, `--language-code` | Ja | Enkel språkkode som skal evalueres. Aliaskoder normaliseres. |
| `-r`, `--root-dir` | Nei | Prosjektrot. Standard er gjeldende katalog. |
| `-c`, `--min-confidence` | Nei | Grense som brukes ved visning av oversettelser med lav konfidens. Standard er `0.7`. |
| `-d`, `--debug` | Nei | Aktiver feilsøkingslogging. |
| `-s`, `--save-logs` | Nei | Lagre logger på DEBUG-nivå under `<root-dir>/logs/`. |
| `-f`, `--fast` | Nei | Bare regelbasert evaluering. |
| `-D`, `--deep` | Nei | Bare evaluering basert på LLM. |

Som standard bruker `evaluate` både regelbasert evaluering og evaluering basert på LLM. Resultatene skrives inn i oversettelsesmetadata og oppsummeres i konsollen.

## co-op-review

Kjør deterministiske vedlikeholdskontroller for oversettelser uten API-legitimasjon.

!!! note "Beta"
    `co-op-review` er en betaversjon av en deterministisk gjennomgangskommando. Den kaller ikke modelltilbydere eller skriver filer, men kontrollene og skjemaet for problemutdata kan endres.

```bash
co-op-review -l "ko"
```

### Vanlige eksempler

Se gjennom koreanske og japanske oversettelser fra gjeldende katalog:

```bash
co-op-review -l "ko ja"
```

Se gjennom en bestemt prosjektrot:

```bash
co-op-review -l "fr" -r ./my-course
```

Se bare gjennom README etter en oversettelse som bare omfatter README:

```bash
translate -l "ko" --readme-only -y
co-op-review -l "ko" --readme-only --format github
```

`--readme-only` ignorerer andre dokumenter og README-filer i undermapper. Kommandoen feiler hvis rotens
`README.md` mangler. Kombinert med `--changed-from`ser den bare gjennom README-filen
når kildefilen er endret. En oversettelse som bare omfatter README, lar kilde-README-filen
være uendret, inkludert eventuelle markører for delte seksjoner.

Se bare gjennom kildefiler som er endret sammenlignet med en basisreferanse:

```bash
co-op-review -l "ko" --changed-from origin/main
```

Skriv ut GitHub-smaksatt Markdown for CI-sammendrag:

```bash
co-op-review -l "ko ja" --changed-from origin/main --format github
```

Send ut en versjonert verifikasjonsrapport som JSON:

```bash
co-op-review --source docs --output docs/i18n -l "ko" --format json
```

### Alternativer

| Alternativ | Påkrevd | Beskrivelse |
| --- | --- | --- |
| `-l`, `--language-code` | Nei | Språkkode som skal gjennomgås. Kan angis flere ganger eller som en verdi atskilt med mellomrom. Standard er alle oppdagede oversettelsesspråk. |
| `-r`, `--root-dir`, `--source` | Nei | Kilderot. Standard er gjeldende katalog. |
| `--translations-dir`, `--output` | Nei | Utdatamappe for oversettelser. Standard er `translations` under kilden. |
| `--include` | Nei | Ta med kildebaner som samsvarer med dette glob-mønsteret. Gjenta for flere mønstre. |
| `--exclude` | Nei | Utelat kildebaner som samsvarer med dette glob-mønsteret. Gjenta for flere mønstre. |
| `--changed-from` | Nei | Git-referanse som brukes til å begrense gjennomgangen til endrede kildefiler. |
| `--readme-only` | Nei | Se bare gjennom rotens `README.md` oversettelse. |
| `--format` | Nei | Utdataformat: `text`, `github`, eller `json`. Standard er `text`. |

`co-op-review` kontrollerer om oversettelser mangler eller er utdaterte, samt Markdown- og notatbokstruktur, beskyttede kodeverdier, lokale lenker, manglende eller dupliserte tekstblokker
og mistenkelig uendret engelsk tekst. Kontroller av fullstendighet og uoversatt
tekst er deterministiske heuristikker; de peker ut mistenkelige utdata, men
beviser ikke språklig kvalitet. Manglende lenker og mistenkelig tekst er advarsler
som standard; problemer med struktur, oppdaterthet, manglende blokker og
beskyttede kodeverdier fører til at kommandoen feiler.
fail kommandoen.

## co-op-translator-mcp

Kjør Co-op Translator MCP-serveren for agenter, redigeringsprogrammer og MCP-kompatible klienter.

```bash
co-op-translator-mcp
```

Standardtransporten er `stdio`. Se veiledningen for [MCP-serveren](mcp.md) for klientkonfigurasjon, verktøy, ressurser og sikkerhetsmerknader.

### Alternativer

| Alternativ | Påkrevd | Beskrivelse |
| --- | --- | --- |
| `--transport` | Nei | MCP-transport: `stdio`, `streamable-http`, eller `sse`. Standardverdien er `stdio`. |

## migrate-links

Behandle oversatte Markdown-filer på nytt, og oppdater notatblokklenker slik at de peker til oversatte notatblokker når de er tilgjengelige.

```bash
migrate-links -l "ko ja"
```

### Vanlige eksempler

Forhåndsvis lenkeoppdateringer:

```bash
migrate-links -l "ko" --dry-run
```

Behandle alle støttede språk uten bekreftelse:

```bash
migrate-links -l "all" -y
```

Skriv bare om lenker når oversatte notatblokker finnes:

```bash
migrate-links -l "ko" --no-fallback-to-original
```

### Alternativer

| Alternativ | Påkrevd | Beskrivelse |
| --- | --- | --- |
| `-l`, `--language-codes` | Ja | Språkkoder atskilt med mellomrom, eller `"all"`. |
| `-r`, `--root-dir`, `--source` | Nei | Kilderot. Standardverdien er gjeldende mappe. |
| `--translations-dir`, `--output` | Nei | Utdatamappe for oversettelser. Standardverdien er `translations` under kilden. |
| `--include` | Nei | Ta med kildebaner som samsvarer med dette glob-mønsteret. Gjenta for flere mønstre. |
| `--exclude` | Nei | Utelat kildebaner som samsvarer med dette glob-mønsteret. Gjenta for flere mønstre. |
| `--image-dir` | Nei | Mappe for oversatte bilder, relativ til roten. Standardverdien er `translated_images`. |
| `--dry-run` | Nei | Vis filer som ville blitt endret, uten å skrive oppdateringer. |
| `--fallback-to-original`, `--no-fallback-to-original` | Nei | Bruk de opprinnelige notatblokklenkene når oversatte notatblokker mangler. Aktivert som standard. |
| `-d`, `--debug` | Nei | Aktiver feilsøkingslogging. |
| `-s`, `--save-logs` | Nei | Lagre logger på DEBUG-nivå under `<root-dir>/logs/`. |
| `-y`, `--yes`, `--non-interactive` | Nei | Bekreft spørsmål automatisk når alle språk behandles. |

## Maskinlesbare skjemaer

Alle skjemanavn er versjonerte. Nye felt kan legges til innenfor en
versjon; klienter bør ignorere felt de ikke kjenner igjen.

- `co-op.translation.plan.v1` inneholder `source`, `output`, `include`,
  `exclude`, `languages`, `new_files`, `outdated_files`, `current_files`,
  `estimated_words`, `estimated_tokens`, og `api_required`. Hvert filelement
  har `file` og `language`. API-planer for flere røtter pakker individuelle planer inn i
  `plans`.
- `co-op.translation.event.v1` er ett JSON-objekt per NDJSON-linje. Hver hendelse
  har `schema`, `type`, `run_id`, og `timestamp`. Avhengig av `type`, kan den
  inneholde `file`, `language`, `block`, `attempt`, fremdrift for trinn, token-
  og ordestimater, eller endelige `translated` og `failed` antall. Hendelser
  inneholder aldri legitimasjon, leverandørhemmeligheter, ledetekster eller oversatt dokument
  innhold.
- `co-op.translation.verification.v1` inneholder den løste roten, kildefiler,
  språk, status, antall problemer, bekreftelsesboolske verdier og problemoppføringer.
  Bekreftelsesboolske verdier dekker om kilden er oppdatert, Markdown-struktur,
  heuristikker for fullstendighet, beskyttede bokstavelige strenger og lenker.

## Avslutningskoder

Kommandoer beregnet på automatisering bruker disse avslutningskodene for prosessen:

| Kode | Betydning |
| ---: | --- |
| `0` | Vellykket. |
| `1` | Valideringsfunn, inkludert en rapport om mislykket verifisering. |
| `2` | Delvis oversettelsesfeil etter at andre filer er fullført. |
| `3` | Ugyldig konfigurasjon eller ugyldige baner, eller manglende nødvendig oppsett av leverandør. |
| `4` | Alvorlig feil under kjøring. |

Vellykkede filer uten endringer hoppes over ved hjelp av kildehashene, slik at en
avbrutt kjøring kan fortsette på filnivå. Mislykkede filer prøves på nytt ved
neste kjøring. Lagret gjenopptakstilstand på blokknivå er foreløpig ikke tilgjengelig.

Markdown-oversettelse beskytter kode i gjerdede blokker, innrykkede blokker og innebygd kode før
modellkall. Den beskytter også HTTP(S) URL-er, fragmentmål i GitHub og mål for Markdown-
lenker og bilder, samt `href`/`src` HTML-attributter. Menneskelesbare
etiketter og prosatekst er fortsatt tilgjengelige for oversettelse. Behold miljøvariabel
navn, kommandoer, baner, produktnavn og programmeringsidentifikatorer i kodeavsnitt,
eller legg til eksplisitte bevaringsregler med `--context-file`.

## Miljø

Når en kommando krever leverandørlegitimasjon, konfigurer ett av disse leverandørsettene. `translate --dry-run` og `co-op-review` krever ikke leverandørlegitimasjon:

```bash
# Azure OpenAI
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# Or OpenAI
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"

# Or Anthropic
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

Bilder bruker som standard [GPT-6.1 Terra på Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Hvis du vil bruke separat OCR i stedet, konfigurerer du Document Intelligence Read slik.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

## Utdataplassering

Tekstoversettelser skrives til:

```text
translations/<language-code>/<original-path>
```

Oversatte bilder skrives til:

```text
translated_images/<language-code>/<original-path>
```

Hvis du for eksempel oversetter `README.md` og `docs/setup.md` til koreansk, får du:

```text
translations/ko/README.md
translations/ko/docs/setup.md
```

## Eksempler på CLI-kommandoer du kan kopiere og lime inn

Oversett Markdown til tre språk:

```bash
translate -l "ko ja fr" -md
```

Oversett bare notatblokker:

```bash
translate -l "zh-CN" -nb
```

Oversett bare bilder:

```bash
translate -l "pt-BR" -img
```

Forhåndsvis Markdown-oversettelse uten å skrive filer:

```bash
translate -l "de es" -md --dry-run
```

Reparer Markdown-oversettelser med lav konfidens:

```bash
evaluate -l "ko" -c 0.8
translate -l "ko" --fix -c 0.8 -md
```

Kjør Markdown-oversettelse tilpasset CI:

```bash
translate -l "ko ja" -md -y -s
```

Se gjennom oversatt utdata:

```bash
co-op-review -l "ko ja"
```

Forhåndsvis migrering av lenker:

```bash
migrate-links -l "ko" --dry-run
```
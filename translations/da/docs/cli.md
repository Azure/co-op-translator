# CLI-reference

Co-op Translator installerer disse kommandolinjeindgange:

- `translate`
- `evaluate`
- `migrate-links`
- `co-op-review`
- `co-op-translator-mcp`

Kommandoerne `translate`, `evaluate`, `migrate-links`, og `co-op-review` kommandoerne videresendes via `co_op_translator.__main__`, som vælger kommandoimplementeringen baseret på navnet på det kaldte script. MCP-serveren bruger `co_op_translator.mcp.server` direkte.

Hvis du skal vælge mellem CLI, Python API og MCP, kan du begynde med [Vælg din arbejdsgang](workflows.md).

## Konsoloutput

Interaktive terminaler bruger Rich-formatering til kommandooverskriften, status og opsummeringer. CI og ikke-interaktivt output falder automatisk tilbage til ren tekst.

Angiv `CO_OP_TRANSLATOR_OUTPUT_STYLE=plain` for at gennemtvinge ren tekst, eller `CO_OP_TRANSLATOR_OUTPUT_STYLE=rich` for at gennemtvinge Rich-output. Angiv `CO_OP_TRANSLATOR_NO_PROGRESS=1` for at bevare opsummeringer og skjule statusbjælkerne.

Brug `translate --json-events progress.ndjson` når et andet system har brug for
maskinlæsbar status. CLI'en fortsætter med at vise output til mennesker, mens
NDJSON-filen modtager versionsinddelte `co-op.translation.event.v1` hændelser med
stabile felter som `type`, `stage_key`, `completed`, `total`, og
`current_path`.

## Første CLI-forløb

Begynd her, hvis du bruger Co-op Translator fra en terminal:

1. Konfigurer en LLM-udbyder som beskrevet i [Konfiguration](configuration.md).
2. Vælg den indholdstype, du vil oversætte.
3. Kør først en afgrænset kommando, f.eks. oversættelse af kun Markdown.
4. Brug `--dry-run` før større ændringer i et repository.
5. Brug `co-op-review` efter oversættelsen for at kontrollere struktur og aktualitet.

| Formål | Kommando at begynde med |
| --- | --- |
| Oversæt Markdown-dokumenter | `translate -l "ko" -md` |
| Oversæt notesbøger | `translate -l "ko" -nb` |
| Oversæt tekst i billeder | `translate -l "ko" -img` |
| Se en forhåndsvisning uden at skrive filer | `translate -l "ko" -md --dry-run` |
| Gennemse eksisterende oversættelser | `co-op-review -l "ko"` |
| Opdater links i notesbøger og Markdown | `migrate-links -l "ko" --dry-run` |
| Gør værktøjer tilgængelige for en MCP-klient | Konfigurer [MCP-serveren](mcp.md) i stedet for at køre CLI-kommandoer direkte. |

## translate

Oversæt Markdown-filer, notesbøger og tekst i billeder til et eller flere målsprog.

```bash
translate -l "ko ja fr"
```

### Almindelige eksempler

Oversæt kun Markdown:

```bash
translate -l "de" -md
```

Oversæt kun notesbøger:

```bash
translate -l "zh-CN" -nb
```

Skriv dokumentationsoversættelser til `docs/i18n/<lang>/`:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md
```

`--source` er et alias for `--root-dir`, og `--output` er et alias for
`--translations-dir`. En outputsti, der allerede ligger under kilden, f.eks.
`--source docs --output docs/i18n`, håndteres korrekt og
udelades automatisk fra kildefilernes søgning. Den samme sti-model bruges til oversættelse,
gennemgang og linkmigrering. Billedoutput gemmes under
`<source>/translated_images/`. Uden `--output`er standardplaceringen for tekstoutput
`<source>/translations/`.

Begræns søgningen, og angiv projektterminologi fra en UTF-8-kontekstfil:

```bash
translate --source docs --output docs/i18n -l "ko" -md \
  --include "guides/**/*.md" --exclude "archive/**" \
  --context-file translation-context.md --non-interactive
```

Konteksten indsættes efter Co-op Translators obligatoriske Markdown-beskyttelses
regler, så den ikke kan deaktivere bevarelsen af kode eller linkdestinationer.

Oversæt Markdown og billeder:

```bash
translate -l "pt-BR" -md -img
```

Opdater eksisterende oversættelser ved at slette og genskabe dem:

```bash
translate -l "ko" -u
```

Kør uden interaktive prompter:

```bash
translate -l "ko ja" -md -y
```

Gem logfiler:

```bash
translate -l "ko" -s
```

Skriv strukturerede statusbegivenheder:

```bash
translate -l "ko ja" -md --json-events progress.ndjson
```

Opret en plan før en omfattende kørsel:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md \
  --include "**/*.md" --dry-run --plan-json plan.json
```

Under `--dry-run`, `--plan-json` er den eneste anmodede outputfil, der
skrives. Der kræves ikke legitimationsoplysninger til udbyderen.

### Tekstparallelitet

Brug `--concurrency` til at behandle flere kombinationer af tekstfiler og/sprog på én gang:

```bash
translate -l "ko ja fr" -md -nb --concurrency 4
```

Standardværdien er `1`, hvilket bevarer sekventiel kørsel. Værdien skal være et positivt
heltal. Grænsen gælder inden for hvert teksttrin for nye og forældede Markdown-
og notesbogsoversættelser, formateringsforsøg igen, `--fix`samt sprog, der kun er angivet i README.
Opdeling i bidder og celler i en notesbog bevarer deres eksisterende behandlingsrækkefølge.
Paralleliteten for billedoversættelse er uændret.

Vælg en værdi, der passer til din udbyders grænser for anmodninger og tokens; sænk den, hvis
udbyderen begrænser anmodninger. Denne indstilling begrænser antallet af aktive job for/filer og sprog,
ikke antallet af anmodninger pr. minut. `--dry-run` er fortsat et lokalt skøn og starter ingen
oversættelsesarbejdere.

### Indstillinger

| Indstilling | Påkrævet | Beskrivelse |
| --- | --- | --- |
| `-l`, `--language-codes` | Ja | Sprogkoder adskilt af mellemrum, f.eks. `"es fr de"`, eller `"all"`. |
| `-r`, `--root-dir`, `--source` | Nej | Kilderod. Standardværdien er den aktuelle mappe. |
| `--translations-dir`, `--output` | Nej | Outputmappe til Markdown og notesbøger. Relative stier løses i forhold til kilden, medmindre de allerede indeholder kildepræfikset; standardværdien er `translations`. |
| `--include` | Nej | Medtag kildestier, der matcher dette glob-mønster. Gentag for flere mønstre. |
| `--exclude` | Nej | Udelad kildestier, der matcher dette glob-mønster. Gentag for flere mønstre. |
| `--context-file` | Nej | UTF-8-instruktioner om terminologi og stil, der anvendes efter de obligatoriske regler for bevarelse af syntaks. |
| `--concurrency` | Nej | Maksimalt antal samtidige oversættelser af tekstfiler og/sprog. Positivt heltal; standardværdien er `1`. |
| `-u`, `--update` | Nej | Slet eksisterende oversættelser for de valgte sprog, og opret dem igen. |
| `-img`, `--images` | Nej | Oversæt kun billedfiler. |
| `-md`, `--markdown` | Nej | Oversæt kun Markdown-filer. |
| `-nb`, `--notebook` | Nej | Oversæt kun Jupyter-notesbogsfiler. |
| `-d`, `--debug` | Nej | Aktivér fejlfindingslogning i konsollen. |
| `-s`, `--save-logs` | Nej | Gem logfiler på DEBUG-niveau under `<root-dir>/logs/`. |
| `--json-events` | Nej | Skriv maskinlæsbare begivenheder om oversættelsesstatus som NDJSON. |
| `--plan-json` | Nej | Skriv en JSON-oversættelsesplan med versionsnummer. Denne indstilling forbliver aktiveret under `--dry-run`. |
| `-x`, `--fix` | Nej | Oversæt Markdown-filer med lav konfidens igen baseret på tidligere evalueringsresultater. |
| `-c`, `--min-confidence` | Nej | Konfidensgrænse for `--fix`. Standardværdien er `0.7`. |
| `--add-disclaimer`, `--no-disclaimer` | Nej | Tilføj eller undertryk ansvarsfraskrivelser for maskinoversættelse. Aktiveret som standard i CLI'en. |
| `-f`, `--fast` | Nej | Forældet hurtig billedtilstand. |
| `-y`, `--yes`, `--non-interactive` | Nej | Bekræft prompter automatisk; nyttigt i CI og agentkørsler. |
| `--repo-url` | Nej | Repository-URL, der bruges i vejledningen om sparsom checkout i README-tabellen over sprog. |
| `--migrate-language-folders` | Nej | Omdøb mapper med ældre aliaser, f.eks. `cn` eller `tw`, til kanoniske BCP 47-mapper. |
| `--dry-run` | Nej | Få en forhåndsvisning af sprogmappemigrering og oversættelsesestimater uden at skrive filer. |

Hvis der ikke angives et flag for type, `translate` behandler Markdown, notesbøger og billeder. Billeder bruger som standard GPT-6.1 Terra på Azure OpenAI. [Konfigurer Terra, eller vælg separat OCR](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

## evaluate

Evaluer kvaliteten af oversat Markdown for ét sprog.

!!! advarsel "Eksperimentel"
    `evaluate` er eksperimentel. Den kan bruge regelbaserede kvalitetskontroller og LLM-baserede kvalitetskontroller, skriver evalueringsresultater i oversættelsesmetadata, og dens scoringsmodel og metadataadfærd kan ændre sig.

```bash
evaluate -l "ko"
```

### Almindelige eksempler

Brug en strengere grænse for lav konfidens:

```bash
evaluate -l "es" -c 0.8
```

Kør kun regelbaserede kontroller:

```bash
evaluate -l "fr" -f
```

Kør kun LLM-baserede kontroller:

```bash
evaluate -l "ja" -D
```

### Indstillinger

| Indstilling | Påkrævet | Beskrivelse |
| --- | --- | --- |
| `-l`, `--language-code` | Ja | Enkelt sprogkode, der skal evalueres. Alias-koder normaliseres. |
| `-r`, `--root-dir` | Nej | Projektrod. Standardværdien er den aktuelle mappe. |
| `-c`, `--min-confidence` | Nej | Grænse, der bruges ved visning af oversættelser med lav konfidens. Standardværdien er `0.7`. |
| `-d`, `--debug` | Nej | Aktivér fejlfindingslogning. |
| `-s`, `--save-logs` | Nej | Gem logfiler på DEBUG-niveau under `<root-dir>/logs/`. |
| `-f`, `--fast` | Nej | Kun regelbaseret evaluering. |
| `-D`, `--deep` | Nej | Kun LLM-baseret evaluering. |

Som standard `evaluate` bruger både regelbaseret og LLM-baseret evaluering. Resultaterne skrives i oversættelsesmetadata og opsummeres i konsollen.

## co-op-review

Kør deterministiske kontroller af oversættelsesvedligeholdelse uden API-legitimationsoplysninger.

!!! note "Beta"
    `co-op-review` er en deterministisk beta-kommando til gennemgang. Den kalder ikke modeludbydere eller skriver filer, men dens kontroller og skemaet for problemoutput kan udvikle sig.

```bash
co-op-review -l "ko"
```

### Almindelige eksempler

Gennemgå koreanske og japanske oversættelser fra den aktuelle mappe:

```bash
co-op-review -l "ko ja"
```

Gennemgå en bestemt projektrod:

```bash
co-op-review -l "fr" -r ./my-course
```

Gennemgå kun README efter en oversættelse, der kun omfattede README:

```bash
translate -l "ko" --readme-only -y
co-op-review -l "ko" --readme-only --format github
```

`--readme-only` ignorerer andre dokumenter og indlejrede README-filer. Den fejler, hvis rodens
`README.md` mangler. Kombineret med `--changed-from`gennemgår den kun README
når kildefilen er ændret. En oversættelse, der kun omfatter README, lader kilde-README-filen
forblive uændret, herunder eventuelle markører for delte afsnit.

Gennemgå kun kildefiler, der er ændret i forhold til en basisreference:

```bash
co-op-review -l "ko" --changed-from origin/main
```

Udskriv GitHub Flavored Markdown-output til CI-opsummeringer:

```bash
co-op-review -l "ko ja" --changed-from origin/main --format github
```

Udsend en versionsinddelt verifikationsrapport som JSON:

```bash
co-op-review --source docs --output docs/i18n -l "ko" --format json
```

### Indstillinger

| Indstilling | Påkrævet | Beskrivelse |
| --- | --- | --- |
| `-l`, `--language-code` | Nej | Sprogkode, der skal gennemgås. Kan angives flere gange eller som en værdi med flere sprog adskilt af mellemrum. Standardværdien er alle fundne oversættelsessprog. |
| `-r`, `--root-dir`, `--source` | Nej | Kilderod. Standardværdien er den aktuelle mappe. |
| `--translations-dir`, `--output` | Nej | Outputmappe til oversættelser. Standardværdien er `translations` under kilden. |
| `--include` | Nej | Medtag kildestier, der matcher dette glob-mønster. Gentag for flere mønstre. |
| `--exclude` | Nej | Udelad kildestier, der matcher dette glob-mønster. Gentag for flere mønstre. |
| `--changed-from` | Nej | Git-reference, der bruges til at begrænse gennemgangen til ændrede kildefiler. |
| `--readme-only` | Nej | Gennemgå kun rodens `README.md` oversættelse. |
| `--format` | Nej | Outputformat: `text`, `github`, eller `json`. Standardværdien er `text`. |

`co-op-review` kontrollerer for manglende eller forældede oversættelser, Markdown- og notesbogs
struktur, beskyttede kodeliteraler, lokale links, manglende eller dublerede tekst
blokke og mistænkeligt uændret engelsk tekst. Kontroller af fuldstændighed og uoversat
tekst er deterministiske heuristikker; de udpeger mistænkeligt output, men
beviser ikke sproglig kvalitet. Manglende links og mistænkelig tekst er som standard
advarsler; problemer med struktur, aktualitet, manglende blokke og beskyttede literaler
får kommandoen til at fejle.

## co-op-translator-mcp

Kør Co-op Translator MCP-serveren for agenter, editorer og MCP-kompatible klienter.

```bash
co-op-translator-mcp
```

Standardtransporten er `stdio`. Se vejledningen til [MCP-serveren](mcp.md) for konfiguration af klienter, værktøjer, ressourcer og sikkerhedsoplysninger.

### Indstillinger

| Indstilling | Påkrævet | Beskrivelse |
| --- | --- | --- |
| `--transport` | Nej | MCP-transport: `stdio`, `streamable-http`, eller `sse`. Standardværdien er `stdio`. |

## migrate-links

Behandl oversatte Markdown-filer igen, og opdater notesbogslinks, så de peger på oversatte notesbøger, når de findes.

```bash
migrate-links -l "ko ja"
```

### Almindelige eksempler

Forhåndsvis linkopdateringer:

```bash
migrate-links -l "ko" --dry-run
```

Behandl alle understøttede sprog uden bekræftelse:

```bash
migrate-links -l "all" -y
```

Omskriv kun links, når der findes oversatte notesbøger:

```bash
migrate-links -l "ko" --no-fallback-to-original
```

### Indstillinger

| Indstilling | Påkrævet | Beskrivelse |
| --- | --- | --- |
| `-l`, `--language-codes` | Ja | Sprogkoder adskilt af mellemrum, eller `"all"`. |
| `-r`, `--root-dir`, `--source` | Nej | Kilderod. Standardværdien er den aktuelle mappe. |
| `--translations-dir`, `--output` | Nej | Oversættelsens outputmappe. Standardværdien er `translations` under kilden. |
| `--include` | Nej | Medtag kildebaner, der matcher dette glob-mønster. Gentag for flere mønstre. |
| `--exclude` | Nej | Udelad kildebaner, der matcher dette glob-mønster. Gentag for flere mønstre. |
| `--image-dir` | Nej | Oversat billedmappe i forhold til roden. Standardværdien er `translated_images`. |
| `--dry-run` | Nej | Vis filer, der ville blive ændret, uden at skrive opdateringer. |
| `--fallback-to-original`, `--no-fallback-to-original` | Nej | Brug de oprindelige notesbogslinks, når oversatte notesbøger mangler. Aktiveret som standard. |
| `-d`, `--debug` | Nej | Aktivér fejlsøgningslogning. |
| `-s`, `--save-logs` | Nej | Gem logfiler på DEBUG-niveau under `<root-dir>/logs/`. |
| `-y`, `--yes`, `--non-interactive` | Nej | Bekræft automatisk prompter, når alle sprog behandles. |

## Maskinlæsbare skemaer

Alle skemanavne er versionsstyrede. Der kan tilføjes felter inden for en
version; forbrugere bør ignorere felter, de ikke genkender.

- `co-op.translation.plan.v1` indeholder `source`, `output`, `include`,
  `exclude`, `languages`, `new_files`, `outdated_files`, `current_files`,
  `estimated_words`, `estimated_tokens`, og `api_required`. Hvert filelement
  har `file` og `language`. API-planer med flere rødder indlejrer individuelle planer i
  `plans`.
- `co-op.translation.event.v1` er ét JSON-objekt pr. NDJSON-linje. Hver hændelse
  har `schema`, `type`, `run_id`, og `timestamp`. Afhængigt af `type`, kan det
  omfatte `file`, `language`, `block`, `attempt`, status for faser, token-
  og ordestimater eller endelige `translated` og `failed` tællinger. Hændelser indeholder aldrig
  legitimationsoplysninger, hemmeligheder fra udbydere, prompter eller oversatte dokumenters
  indhold.
- `co-op.translation.verification.v1` indeholder den løste rod, kildefiler,
  sprog, status, antal problemer, verifikationsbooleske værdier og problemregistreringer.
  Verifikationsbooleske værdier dækker kildens aktualitet, Markdown-struktur,
  heuristikker for fuldstændighed, beskyttede bogstavelige strenge og links.

## Afslutningskoder

Kommandoer beregnet til automatisering bruger disse procesafslutningskoder:

| Kode | Betydning |
| ---: | --- |
| `0` | Gennemført. |
| `1` | Valideringsresultater, herunder en mislykket verifikationsrapport. |
| `2` | Delvis oversættelsesfejl, efter at andre filer er blevet færdigbehandlet. |
| `3` | Ugyldig konfiguration, ugyldige stier eller manglende påkrævet opsætning af udbyder. |
| `4` | Alvorlig kørselsfejl. |

Uændrede filer, der er behandlet uden fejl, springes over ved hjælp af deres kildehashværdier, så en
afbrudt kørsel genoptages på filniveau. Filer med fejl forsøges igen ved
næste kørsel. Gemte tilstande for genoptagelse på blokniveau er ikke tilgængelige i øjeblikket.

Markdown-oversættelse beskytter kode i afgrænsede blokke, indrykket kode og inline-kode før model
S(S) URL'er, GitHub-fragmentdestinationer, Markdown-
link- og billeddestinationer samt `href`/`src` HTML-attributter. Menneskeligt læsbare
etiketter og prosa kan stadig oversættes. Behold miljøvariabelnavne,
kommandoer, stier, produktnavne og programmeringsidentifikatorer i kodeafsnit,
eller tilføj eksplicitte regler for bevaring med `--context-file`.

## Miljø

Når en kommando kræver legitimationsoplysninger til en udbyder, skal du konfigurere et af disse udbydersæt. `translate --dry-run` og `co-op-review` kræver ikke legitimationsoplysninger til en udbyder:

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

Billeder bruger som standard [GPT-6.1 Terra on Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Hvis du i stedet vil bruge separat OCR, skal du konfigurere Document Intelligence Read som følger.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

## Outputlayout

Tekstoversættelser skrives under:

```text
translations/<language-code>/<original-path>
```

Oversatte billeder skrives under:

```text
translated_images/<language-code>/<original-path>
```

Hvis du f.eks. oversætter `README.md` og `docs/setup.md` til koreansk, bliver resultatet:

```text
translations/ko/README.md
translations/ko/docs/setup.md
```

## Eksempler på CLI-kommandoer, der kan kopieres

Oversæt Markdown til tre sprog:

```bash
translate -l "ko ja fr" -md
```

Oversæt kun notesbøger:

```bash
translate -l "zh-CN" -nb
```

Oversæt kun billeder:

```bash
translate -l "pt-BR" -img
```

Forhåndsvis Markdown-oversættelse uden at skrive filer:

```bash
translate -l "de es" -md --dry-run
```

Reparer Markdown-oversættelser med lav konfidens:

```bash
evaluate -l "ko" -c 0.8
translate -l "ko" --fix -c 0.8 -md
```

Kør Markdown-oversættelse, der er velegnet til CI:

```bash
translate -l "ko ja" -md -y -s
```

Gennemse oversat output:

```bash
co-op-review -l "ko ja"
```

Forhåndsvis migrering af links:

```bash
migrate-links -l "ko" --dry-run
```
# CLI-referens

Co-op Translator installerar följande kommandoradsverktyg:

- `translate`
- `evaluate`
- `migrate-links`
- `co-op-review`
- `co-op-translator-mcp`

Kommandona `translate`, `evaluate`, `migrate-links`och `co-op-review` skickar vidare anrop via `co_op_translator.__main__`som väljer kommandots implementation utifrån namnet på det anropade skriptet. MCP-servern använder `co_op_translator.mcp.server` direkt.

Om du väljer mellan CLI, Python API och MCP kan du börja med [Välj arbetsflöde](workflows.md).

## Konsolutdata

Interaktiva terminaler använder Rich-formatering för kommandorubriker, förlopp och sammanfattningar. CI-utdata och utdata som inte är interaktiva växlar automatiskt till oformaterad text.

Ange `CO_OP_TRANSLATOR_OUTPUT_STYLE=plain` för att tvinga fram oformaterad utdata, eller `CO_OP_TRANSLATOR_OUTPUT_STYLE=rich` för att tvinga fram Rich-utdata. Ange `CO_OP_TRANSLATOR_NO_PROGRESS=1` för att behålla sammanfattningar men dölja förloppsindikatorer i realtid.

Använd `translate --json-events progress.ndjson` när ett annat system behöver
maskinläsbart förlopp. CLI fortsätter att visa utdata för människor, medan
NDJSON-filen får versionshanterade `co-op.translation.event.v1` händelser med
stabila fält som `type`, `stage_key`, `completed`, `total`och
`current_path`.

## Kommandoflöde första gången

Börja här om du använder Co-op Translator från en terminal:

1. Konfigurera en LLM-leverantör enligt beskrivningen i [Konfiguration](configuration.md).
2. Välj vilken innehållstyp du vill översätta.
3. Kör först ett avgränsat kommando, till exempel översättning av enbart Markdown.
4. Använd `--dry-run` innan du gör större ändringar i kodförrådet.
5. Använd `co-op-review` efter översättningen för att kontrollera struktur och aktualitet.

| Mål | Kommando att börja med |
| --- | --- |
| Översätt Markdown-dokument | `translate -l "ko" -md` |
| Översätt anteckningsböcker | `translate -l "ko" -nb` |
| Översätt text i bilder | `translate -l "ko" -img` |
| Förhandsgranska arbetet utan att skriva filer | `translate -l "ko" -md --dry-run` |
| Granska befintliga översättningar | `co-op-review -l "ko"` |
| Uppdatera länkar i anteckningsböcker och Markdown | `migrate-links -l "ko" --dry-run` |
| Gör verktyg tillgängliga för en MCP-klient | Konfigurera [MCP-servern](mcp.md) i stället för att köra CLI-kommandon direkt. |

## translate

Översätt Markdown-filer, anteckningsböcker och text i bilder till ett eller flera målspråk.

```bash
translate -l "ko ja fr"
```

### Vanliga exempel

Översätt endast Markdown:

```bash
translate -l "de" -md
```

Översätt endast anteckningsböcker:

```bash
translate -l "zh-CN" -nb
```

Skriv dokumentationsöversättningar till `docs/i18n/<lang>/`:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md
```

`--source` är ett alias för `--root-dir`och `--output` är ett alias för
`--translations-dir`. En utdatasökväg som redan finns under källan, till exempel
`--source docs --output docs/i18n`, hanteras korrekt och
utesluts automatiskt från källdetekteringen. Samma sökvägsmodell används för översättning,
granskning och länkmigrering. Bildutdata sparas under
`<source>/translated_images/`. Utan `--output`är standardplatsen för textutdata
`<source>/translations/`.

Begränsa sökningen och ange projektterminologi från en UTF-8-kontextfil:

```bash
translate --source docs --output docs/i18n -l "ko" -md \
  --include "guides/**/*.md" --exclude "archive/**" \
  --context-file translation-context.md --non-interactive
```

Kontexten läggs till efter Co-op Translators obligatoriska Markdown-skyddsregler,
så den kan inte stänga av bevarandet av kod eller länkmål.

Översätt Markdown och bilder:

```bash
translate -l "pt-BR" -md -img
```

Uppdatera befintliga översättningar genom att ta bort dem och skapa dem på nytt:

```bash
translate -l "ko" -u
```

Kör utan interaktiva frågor:

```bash
translate -l "ko ja" -md -y
```

Spara loggar:

```bash
translate -l "ko" -s
```

Skriv strukturerade förloppshändelser:

```bash
translate -l "ko ja" -md --json-events progress.ndjson
```

Skapa en plan före en omfattande körning:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md \
  --include "**/*.md" --dry-run --plan-json plan.json
```

Under `--dry-run`, `--plan-json` är den enda begärda utdatafilen som
skrivs. Inloggningsuppgifter till leverantören krävs inte.

### Textens samtidighet

Använd `--concurrency` för att bearbeta flera textfils-/språkpar samtidigt:

```bash
translate -l "ko ja fr" -md -nb --concurrency 4
```

Standardvärdet är `1`, vilket innebär sekventiell körning. Värdet måste vara ett positivt
heltal. Gränsen gäller inom varje textsteg för nya och inaktuella Markdown-
och anteckningsboksöversättningar, formateringsförsök igen `--fix`och språk med endast README.
Textstycken och celler i anteckningsböcker behåller sin befintliga bearbetningsordning.
Samtidigheten för bildöversättning påverkas inte.

Välj ett värde som passar leverantörens gränser för förfrågningar och token. Minska det om
leverantören begränsar förfrågningarna. Den här inställningen begränsar antalet aktiva fil-/språkjobb,
inte antalet förfrågningar per minut. `--dry-run` är fortfarande en lokal uppskattning och startar inga
översättningsarbetare.

### Alternativ

| Alternativ | Obligatoriskt | Beskrivning |
| --- | --- | --- |
| `-l`, `--language-codes` | Ja | Språkkoder separerade med blanksteg, till exempel `"es fr de"`eller `"all"`. |
| `-r`, `--root-dir`, `--source` | Nej | Källrot. Standard är den aktuella katalogen. |
| `--translations-dir`, `--output` | Nej | Utdatakatalog för Markdown och anteckningsböcker. Relativa sökvägar löses under källan, såvida de inte redan innehåller källprefixet. Standard är `translations`. |
| `--include` | Nej | Inkludera källsökvägar som matchar detta globmönster. Upprepa för flera mönster. |
| `--exclude` | Nej | Uteslut källsökvägar som matchar detta globmönster. Upprepa för flera mönster. |
| `--context-file` | Nej | Terminologi och stilinstruktioner i UTF-8 som tillämpas efter de obligatoriska reglerna för syntaxbevarande. |
| `--concurrency` | Nej | Maximalt antal samtidiga textfils-/språköversättningar. Positivt heltal; standardvärdet är `1`. |
| `-u`, `--update` | Nej | Ta bort befintliga översättningar för valda språk och skapa dem på nytt. |
| `-img`, `--images` | Nej | Översätt endast bildfiler. |
| `-md`, `--markdown` | Nej | Översätt endast Markdown-filer. |
| `-nb`, `--notebook` | Nej | Översätt endast Jupyter-anteckningsböcker. |
| `-d`, `--debug` | Nej | Aktivera felsökningsloggning i konsolen. |
| `-s`, `--save-logs` | Nej | Spara loggar på DEBUG-nivå under `<root-dir>/logs/`. |
| `--json-events` | Nej | Skriv maskinläsbara förloppshändelser för översättningen i NDJSON-format. |
| `--plan-json` | Nej | Skriv en versionshanterad JSON-översättningsplan. Detta är fortsatt aktiverat under `--dry-run`. |
| `-x`, `--fix` | Nej | Översätt Markdown-filer med låg konfidens på nytt, baserat på tidigare utvärderingsresultat. |
| `-c`, `--min-confidence` | Nej | Konfidensgräns för `--fix`. Standardvärdet är `0.7`. |
| `--add-disclaimer`, `--no-disclaimer` | Nej | Lägg till eller undertryck ansvarsfriskrivningar om maskinöversättning. Aktiverat som standard i CLI. |
| `-f`, `--fast` | Nej | Föråldrat snabbt bildläge. |
| `-y`, `--yes`, `--non-interactive` | Nej | Bekräfta frågor automatiskt, användbart i CI och agentkörningar. |
| `--repo-url` | Nej | URL till kodförrådet som används i informationen om sparse checkout för README-tabellen över språk. |
| `--migrate-language-folders` | Nej | Byt namn på mappar med äldre alias, till exempel `cn` eller `tw`, till kanoniska BCP 47-mappar. |
| `--dry-run` | Nej | Förhandsgranska migrering av språkmappen och översättningsuppskattningar utan att skriva filer. |

Om ingen typflagga anges `translate` bearbetar Markdown, anteckningsböcker och bilder. Bilder använder som standard GPT-6.1 Terra på Azure OpenAI. [Konfigurera Terra eller välj separat OCR](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

## evaluate

Utvärdera kvaliteten på översatt Markdown för ett språk.

!!! warning "Experimentell"
    `evaluate` är experimentellt. Det kan använda regelbaserade kvalitetskontroller och kvalitetskontroller baserade på LLM, skriver utvärderingsresultat i översättningsmetadata och dess poängmodell och metadatabeteende kan ändras.

```bash
evaluate -l "ko"
```

### Vanliga exempel

Använd en striktare gräns för låg konfidens:

```bash
evaluate -l "es" -c 0.8
```

Kör endast regelbaserade kontroller:

```bash
evaluate -l "fr" -f
```

Kör endast LLM-baserade kontroller:

```bash
evaluate -l "ja" -D
```

### Alternativ

| Alternativ | Obligatoriskt | Beskrivning |
| --- | --- | --- |
| `-l`, `--language-code` | Ja | En enda språkkod att utvärdera. Alias-koder normaliseras. |
| `-r`, `--root-dir` | Nej | Projektrot. Standard är den aktuella katalogen. |
| `-c`, `--min-confidence` | Nej | Gräns som används när översättningar med låg konfidens listas. Standardvärdet är `0.7`. |
| `-d`, `--debug` | Nej | Aktivera felsökningsloggning. |
| `-s`, `--save-logs` | Nej | Spara loggar på DEBUG-nivå under `<root-dir>/logs/`. |
| `-f`, `--fast` | Nej | Endast regelbaserad utvärdering. |
| `-D`, `--deep` | Nej | Endast LLM-baserad utvärdering. |

Som standard `evaluate` använder både regelbaserad och LLM-baserad utvärdering. Resultaten skrivs till översättningsmetadata och sammanfattas i konsolen.

## co-op-review

Kör deterministiska kontroller för översättningsunderhåll utan API-inloggningsuppgifter.

!!! note "Beta"
    `co-op-review` är ett deterministiskt granskningskommando i betaversion. Det anropar inte modellleverantörer eller skriver filer, men kontrollerna och schemat för ärendeutdata kan komma att ändras.

```bash
co-op-review -l "ko"
```

### Vanliga exempel

Granska koreanska och japanska översättningar från den aktuella katalogen:

```bash
co-op-review -l "ko ja"
```

Granska en specifik projektrot:

```bash
co-op-review -l "fr" -r ./my-course
```

Granska endast README efter en översättning av enbart README:

```bash
translate -l "ko" --readme-only -y
co-op-review -l "ko" --readme-only --format github
```

`--readme-only` ignorerar andra dokument och nästlade README-filer. Kommandot misslyckas om roten
`README.md` saknas. Tillsammans med `--changed-from`granskas endast README
när källfilen har ändrats. Översättning av enbart README lämnar källans README
oförändrad, inklusive eventuella markörer för delade avsnitt.

Granska endast källfiler som ändrats jämfört med en basreferens:

```bash
co-op-review -l "ko" --changed-from origin/main
```

Skriv ut GitHub Flavored Markdown för CI-sammanfattningar:

```bash
co-op-review -l "ko ja" --changed-from origin/main --format github
```

Skapa en versionshanterad verifieringsrapport i JSON-format:

```bash
co-op-review --source docs --output docs/i18n -l "ko" --format json
```

### Alternativ

| Alternativ | Obligatoriskt | Beskrivning |
| --- | --- | --- |
| `-l`, `--language-code` | Nej | Språkkod att granska. Kan anges flera gånger eller som ett värde med språkkoder separerade av blanksteg. Standard är alla upptäckta översättningsspråk. |
| `-r`, `--root-dir`, `--source` | Nej | Källrot. Standard är den aktuella katalogen. |
| `--translations-dir`, `--output` | Nej | Utdatakatalog för översättning. Standard är `translations` under källan. |
| `--include` | Nej | Inkludera källsökvägar som matchar detta globmönster. Upprepa för flera mönster. |
| `--exclude` | Nej | Uteslut källsökvägar som matchar detta globmönster. Upprepa för flera mönster. |
| `--changed-from` | Nej | Git-referens som används för att begränsa granskningen till ändrade källfiler. |
| `--readme-only` | Nej | Granska endast rotens `README.md` översättning. |
| `--format` | Nej | Utdataformat: `text`, `github`, eller `json`. Standard är `text`. |

`co-op-review` kontrollerar om översättningar saknas eller är inaktuella, samt Markdown- och anteckningsboks
struktur, skyddade kodliteraler, lokala länkar, saknade eller duplicerade prosablock
och misstänkt oförändrad engelsk prosa. Kontrollerna av fullständighet och oöversatt
prosa är deterministiska heuristiker. De identifierar misstänkt utdata men
bevisar inte språklig kvalitet. Saknade länkar och misstänkt prosa ger som standard varningar; problem med struktur, aktualitet, saknade block och skyddade literaler
leder till att kommandot misslyckas.
leder till att kommandot misslyckas.

## co-op-translator-mcp

Kör Co-op Translator MCP-servern för agenter, redigerare och MCP-kompatibla klienter.

```bash
co-op-translator-mcp
```

Standardtransporten är `stdio`. Se [MCP-server](mcp.md) guiden för klientkonfiguration, verktyg, resurser och säkerhetsinformation.

### Alternativ

| Alternativ | Obligatoriskt | Beskrivning |
| --- | --- | --- |
| `--transport` | Nej | MCP-transport: `stdio`, `streamable-http`, eller `sse`. Standardvärdet är `stdio`. |

## migrate-links

Bearbeta översatta Markdown-filer på nytt och uppdatera anteckningsbokslänkar så att de pekar på översatta anteckningsböcker när sådana finns.

```bash
migrate-links -l "ko ja"
```

### Vanliga exempel

Förhandsgranska länkändringar:

```bash
migrate-links -l "ko" --dry-run
```

Bearbeta alla språk som stöds utan bekräftelse:

```bash
migrate-links -l "all" -y
```

Skriv bara om länkar när det finns översatta anteckningsböcker:

```bash
migrate-links -l "ko" --no-fallback-to-original
```

### Alternativ

| Alternativ | Obligatoriskt | Beskrivning |
| --- | --- | --- |
| `-l`, `--language-codes` | Ja | Språkkoder separerade med blanksteg, eller `"all"`. |
| `-r`, `--root-dir`, `--source` | Nej | Källrot. Standardvärdet är den aktuella katalogen. |
| `--translations-dir`, `--output` | Nej | Katalog för översättningsutdata. Standardvärdet är `translations` under källan. |
| `--include` | Nej | Inkludera källsökvägar som matchar detta glob-mönster. Upprepa för flera mönster. |
| `--exclude` | Nej | Uteslut källsökvägar som matchar detta glob-mönster. Upprepa för flera mönster. |
| `--image-dir` | Nej | Katalog för översatta bilder, relativ till roten. Standardvärdet är `translated_images`. |
| `--dry-run` | Nej | Visa filer som skulle ändras utan att skriva några uppdateringar. |
| `--fallback-to-original`, `--no-fallback-to-original` | Nej | Använd de ursprungliga anteckningsbokslänkarna när översatta anteckningsböcker saknas. Aktiverat som standard. |
| `-d`, `--debug` | Nej | Aktivera felsökningsloggning. |
| `-s`, `--save-logs` | Nej | Spara loggar på DEBUG-nivå under `<root-dir>/logs/`. |
| `-y`, `--yes`, `--non-interactive` | Nej | Bekräfta frågor automatiskt när alla språk bearbetas. |

## Maskinläsbara scheman

Alla schemanamn är versionshanterade. Ytterligare fält kan införas inom en
version; konsumenter bör ignorera fält som de inte känner igen.

- `co-op.translation.plan.v1` innehåller `source`, `output`, `include`,
  `exclude`, `languages`, `new_files`, `outdated_files`, `current_files`,
  `estimated_words`, `estimated_tokens`, och `api_required`. Varje filelement
  har `file` och `language`. API-planer med flera rötter omsluter enskilda planer i
  `plans`.
- `co-op.translation.event.v1` är ett JSON-objekt per NDJSON-rad. Varje händelse
  har `schema`, `type`, `run_id`, och `timestamp`. Beroende på `type`, kan den
  innehålla `file`, `language`, `block`, `attempt`, förlopp för steg, token
  och ordberäkningar eller slutliga `translated` och `failed` antal. Händelser innehåller aldrig
  autentiseringsuppgifter, leverantörshemligheter, prompter eller översatt dokument
  innehåll.
- `co-op.translation.verification.v1` innehåller den upplösta roten, källfiler,
  språk, status, antal problem, verifieringsvärden av typen boolesk och problemuppgifter.
  Verifieringsvärdena omfattar källans aktualitet, Markdown-struktur,
  heuristik för fullständighet, skyddade litteraler och länkar.

## Avslutningskoder

Kommandon som används för automatisering har följande avslutningskoder:

| Kod | Betydelse |
| ---: | --- |
| `0` | Lyckades. |
| `1` | Valideringsresultat, inklusive en misslyckad verifieringsrapport. |
| `2` | Delvis översättningsfel efter att andra filer har slutförts. |
| `3` | Ogiltig konfiguration eller sökväg, eller saknad konfiguration av en obligatorisk leverantör. |
| `4` | Allvarligt körningsfel. |

Filer som har bearbetats utan ändringar hoppas över med hjälp av sina källhashar, så en
avbruten körning återupptas fil för fil. Misslyckade filer görs om vid nästa
körning. Det går för närvarande inte att återuppta sparat tillstånd på blocknivå.

Vid Markdown-översättning skyddas kodblock, indenterad kod och infogad kod före modell-
anrop. Även HTTP(S) URL:er, GitHub-fragmentmål och Markdown-
länk- och bildmål samt `href`/`src` HTML-attribut. Mänskligt läsbara
etiketter och löptext kan fortfarande översättas. Behåll namn på miljövariabler,
kommandon, sökvägar, produktnamn och programmeringsidentifierare i kodspann
eller lägg till uttryckliga bevaranderegler med `--context-file`.

## Miljö

När ett kommando kräver autentiseringsuppgifter för en leverantör konfigurerar du en av dessa leverantörsuppsättningar. `translate --dry-run` och `co-op-review` kräver inte autentiseringsuppgifter för leverantörer:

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

Bilder använder som standard [GPT-6.1 Terra på Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Om du i stället vill använda separat OCR konfigurerar du Document Intelligence Read så här.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

## Utdataformat

Textöversättningar skrivs till:

```text
translations/<language-code>/<original-path>
```

Utdata för översatta bilder skrivs till:

```text
translated_images/<language-code>/<original-path>
```

Om du till exempel översätter `README.md` och `docs/setup.md` till koreanska får du:

```text
translations/ko/README.md
translations/ko/docs/setup.md
```

## Exempel på CLI-kommandon att kopiera och klistra in

Översätt Markdown till tre språk:

```bash
translate -l "ko ja fr" -md
```

Översätt endast anteckningsböcker:

```bash
translate -l "zh-CN" -nb
```

Översätt endast bilder:

```bash
translate -l "pt-BR" -img
```

Förhandsgranska Markdown-översättningen utan att skriva filer:

```bash
translate -l "de es" -md --dry-run
```

Reparera Markdown-översättningar med låg konfidens:

```bash
evaluate -l "ko" -c 0.8
translate -l "ko" --fix -c 0.8 -md
```

Kör Markdown-översättning som lämpar sig för CI:

```bash
translate -l "ko ja" -md -y -s
```

Granska översatt utdata:

```bash
co-op-review -l "ko ja"
```

Förhandsgranska länkmigreringen:

```bash
migrate-links -l "ko" --dry-run
```
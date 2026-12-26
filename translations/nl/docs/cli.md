# CLI-referentie

Co-op Translator installeert de volgende opdrachtregelprogramma's:

- `translate`
- `evaluate`
- `migrate-links`
- `co-op-review`
- `co-op-translator-mcp`

De `translate`, `evaluate`, `migrate-links`, en `co-op-review` opdrachten worden doorgestuurd via `co_op_translator.__main__`, dat de implementatie van de opdracht selecteert op basis van de naam van het aangeroepen script. De MCP-server gebruikt `co_op_translator.mcp.server` rechtstreeks.

Als je twijfelt tussen CLI, de Python-API en MCP, begin dan met [Kies je workflow](workflows.md).

## Console-uitvoer

Interactieve terminals gebruiken Rich-opmaak voor de opdrachtkop, voortgang en samenvattingen. CI en niet-interactieve uitvoer schakelen automatisch over op platte tekst.

Stel `CO_OP_TRANSLATOR_OUTPUT_STYLE=plain` in om platte uitvoer af te dwingen, of `CO_OP_TRANSLATOR_OUTPUT_STYLE=rich` om Rich-uitvoer af te dwingen. Stel `CO_OP_TRANSLATOR_NO_PROGRESS=1` in om samenvattingen te behouden en live voortgangsbalken te verbergen.

Gebruik `translate --json-events progress.ndjson` wanneer een ander systeem
voortgang in een machineleesbaar formaat nodig heeft. De CLI blijft uitvoer voor mensen weergeven, terwijl
het NDJSON-bestand versiebeheerste `co-op.translation.event.v1` gebeurtenissen met
stabiele velden zoals `type`, `stage_key`, `completed`, `total`en
`current_path`.

## Eerste CLI-gebruik

Begin hier als je Co-op Translator vanuit een terminal gebruikt:

1. Configureer een LLM-provider zoals beschreven in [Configuratie](configuration.md).
2. Kies het inhoudstype dat je wilt vertalen.
3. Voer eerst een gerichte opdracht uit, bijvoorbeeld alleen voor Markdown-vertaling.
4. Gebruik `--dry-run` vóór grote wijzigingen in de repository.
5. Gebruik `co-op-review` na de vertaling om de structuur en actualiteit te controleren.

| Doel | Beginnen met deze opdracht |
| --- | --- |
| Markdown-documenten vertalen | `translate -l "ko" -md` |
| Notebooks vertalen | `translate -l "ko" -nb` |
| Tekst in afbeeldingen vertalen | `translate -l "ko" -img` |
| Werk bekijken zonder bestanden te schrijven | `translate -l "ko" -md --dry-run` |
| Bestaande vertalingen controleren | `co-op-review -l "ko"` |
| Notebook- en Markdown-links bijwerken | `migrate-links -l "ko" --dry-run` |
| Tools beschikbaar maken voor een MCP-client | Configureer de [MCP-server](mcp.md) in plaats van CLI-opdrachten rechtstreeks uit te voeren. |

## translate

Vertaal Markdown-bestanden, notebooks en tekst in afbeeldingen naar een of meer doeltalen.

```bash
translate -l "ko ja fr"
```

### Veelgebruikte voorbeelden

Alleen Markdown vertalen:

```bash
translate -l "de" -md
```

Alleen notebooks vertalen:

```bash
translate -l "zh-CN" -nb
```

Documentatievertalingen schrijven naar `docs/i18n/<lang>/`:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md
```

`--source` is een alias voor `--root-dir`, en `--output` is een alias voor
`--translations-dir`. Een uitvoerpad dat al onder de bronmap ligt, zoals
`--source docs --output docs/i18n`, wordt correct opgelost en automatisch
uitgesloten van het zoeken naar bronnen. Hetzelfde padmodel wordt gebruikt voor vertaling,
controle en linkmigratie. Afbeeldingsuitvoer blijft onder
`<source>/translated_images/`. Zonder `--output`wordt tekstuitvoer standaard opgeslagen in
`<source>/translations/`.

Beperk het zoeken en geef projectterminologie op via een UTF-8-contextbestand:

```bash
translate --source docs --output docs/i18n -l "ko" -md \
  --include "guides/**/*.md" --exclude "archive/**" \
  --context-file translation-context.md --non-interactive
```

De context wordt ingevoegd na de verplichte Markdown-beschermingsregels van Co-op Translator
en kan dus het behoud van code of linkbestemmingen niet uitschakelen.

Vertaal Markdown en afbeeldingen:

```bash
translate -l "pt-BR" -md -img
```

Bestaande vertalingen bijwerken door ze te verwijderen en opnieuw aan te maken:

```bash
translate -l "ko" -u
```

Uitvoeren zonder interactieve prompts:

```bash
translate -l "ko ja" -md -y
```

Logboeken opslaan:

```bash
translate -l "ko" -s
```

Gestructureerde voortgangsgebeurtenissen schrijven:

```bash
translate -l "ko ja" -md --json-events progress.ndjson
```

Een plan maken vóór een grote uitvoering:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md \
  --include "**/*.md" --dry-run --plan-json plan.json
```

Tijdens `--dry-run`, `--plan-json` is alleen het aangevraagde uitvoerbestand dat
wordt geschreven. Providerreferenties zijn niet vereist.

### Tekstconcurrency

Gebruik `--concurrency` om meerdere tekstbestands-/taalparen tegelijk te verwerken:

```bash
translate -l "ko ja fr" -md -nb --concurrency 4
```

De standaardwaarde is `1`, waarmee sequentiële uitvoering behouden blijft. De waarde moet een positief
geheel getal zijn. De limiet geldt binnen elke tekstfase voor nieuwe en verouderde Markdown-
en notebookvertalingen, opmaakpogingen, `--fix`en talen waarvoor alleen de README wordt vertaald.
Chunks en notebookcellen binnen een bestand behouden hun bestaande verwerkingsvolgorde.
De concurrency voor afbeeldingsvertalingen blijft ongewijzigd.

Kies een waarde die past bij de aanvraag- en tokenquota van je provider; verlaag deze als
de provider aanvragen afknijpt. Deze instelling beperkt het aantal actieve/bestands-taalopdrachten,
niet het aantal aanvragen per minuut. `--dry-run` blijft een lokale schatting en start geen
vertaalworkers.

### Opties

| Optie | Vereist | Beschrijving |
| --- | --- | --- |
| `-l`, `--language-codes` | Ja | Door spaties gescheiden taalcodes, zoals `"es fr de"`, of `"all"`. |
| `-r`, `--root-dir`, `--source` | Nee | Bronmap. Standaard de huidige map. |
| `--translations-dir`, `--output` | Nee | Uitvoermap voor Markdown en notebooks. Relatieve paden worden opgelost onder de bronmap, tenzij ze al het bronvoorvoegsel bevatten; standaard is `translations`. |
| `--include` | Nee | Bronpaden opnemen die overeenkomen met dit glob-patroon. Herhaal voor meerdere patronen. |
| `--exclude` | Nee | Bronpaden uitsluiten die overeenkomen met dit glob-patroon. Herhaal voor meerdere patronen. |
| `--context-file` | Nee | UTF-8-instructies voor terminologie en stijl, toegepast na de verplichte regels voor syntaxbehoud. |
| `--concurrency` | Nee | Maximum aantal gelijktijdige vertalingen van tekstbestands-/taalcombinaties. Positief geheel getal; standaard is `1`. |
| `-u`, `--update` | Nee | Bestaande vertalingen voor geselecteerde talen verwijderen en opnieuw aanmaken. |
| `-img`, `--images` | Nee | Alleen afbeeldingsbestanden vertalen. |
| `-md`, `--markdown` | Nee | Alleen Markdown-bestanden vertalen. |
| `-nb`, `--notebook` | Nee | Alleen Jupyter-notebookbestanden vertalen. |
| `-d`, `--debug` | Nee | Foutopsporingslogboeken inschakelen in de console. |
| `-s`, `--save-logs` | Nee | DEBUG-logboeken opslaan onder `<root-dir>/logs/`. |
| `--json-events` | Nee | Machineleesbare voortgangsgebeurtenissen van vertalingen schrijven als NDJSON. |
| `--plan-json` | Nee | Een versiebeheerd JSON-vertaalplan schrijven. Dit blijft ingeschakeld tijdens `--dry-run`. |
| `-x`, `--fix` | Nee | Markdown-bestanden met een lage betrouwbaarheidswaarde opnieuw vertalen op basis van eerdere evaluatieresultaten. |
| `-c`, `--min-confidence` | Nee | Betrouwbaarheidsdrempel voor `--fix`. Standaard is `0.7`. |
| `--add-disclaimer`, `--no-disclaimer` | Nee | Disclaimers over machinevertaling toevoegen of onderdrukken. Standaard ingeschakeld in de CLI. |
| `-f`, `--fast` | Nee | Verouderde snelle afbeeldingsmodus. |
| `-y`, `--yes`, `--non-interactive` | Nee | Prompts automatisch bevestigen; handig in CI- en agentuitvoeringen. |
| `--repo-url` | Nee | Repository-URL die wordt gebruikt in het advies over sparse checkout voor de taaltabel in de README. |
| `--migrate-language-folders` | Nee | Verouderde aliasmappen hernoemen, zoals `cn` of `tw`, naar canonieke BCP 47-mappen. |
| `--dry-run` | Nee | Migratie van taalmappen en vertaalschattingen bekijken zonder bestanden te schrijven. |

Als er geen typevlag is opgegeven, `translate` verwerkt Markdown, notebooks en afbeeldingen. Voor afbeeldingen wordt standaard GPT-6.1 Terra op Azure OpenAI gebruikt. [Configureer Terra of selecteer afzonderlijke OCR](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

## evaluate

Evalueer de kwaliteit van vertaalde Markdown voor één taal.

!!! waarschuwing "Experimenteel"
    `evaluate` is experimenteel. Het kan op regels en LLM's gebaseerde kwaliteitscontroles gebruiken, schrijft evaluatieresultaten naar de vertaalmetadata en het scoringsmodel en het gedrag van de metadata kunnen veranderen.

```bash
evaluate -l "ko"
```

### Veelgebruikte voorbeelden

Een strengere drempel voor lage betrouwbaarheid gebruiken:

```bash
evaluate -l "es" -c 0.8
```

Alleen controles op basis van regels uitvoeren:

```bash
evaluate -l "fr" -f
```

Alleen controles op basis van LLM's uitvoeren:

```bash
evaluate -l "ja" -D
```

### Opties

| Optie | Vereist | Beschrijving |
| --- | --- | --- |
| `-l`, `--language-code` | Ja | Enkele taalcode om te evalueren. Aliascodes worden genormaliseerd. |
| `-r`, `--root-dir` | Nee | Projectmap. Standaard de huidige map. |
| `-c`, `--min-confidence` | Nee | Drempel die wordt gebruikt bij het weergeven van vertalingen met een lage betrouwbaarheid. Standaard is `0.7`. |
| `-d`, `--debug` | Nee | Foutopsporingslogboeken inschakelen. |
| `-s`, `--save-logs` | Nee | DEBUG-logboeken opslaan onder `<root-dir>/logs/`. |
| `-f`, `--fast` | Nee | Alleen evaluatie op basis van regels. |
| `-D`, `--deep` | Nee | Alleen evaluatie op basis van LLM's. |

Standaard gebruikt `evaluate` zowel evaluatie op basis van regels als op basis van LLM's. Resultaten worden opgeslagen in de vertaalmetadata en samengevat in de console.

## co-op-review

Voer deterministische controles voor vertaalonderhoud uit zonder API-referenties.

!!! opmerking "Bèta"
    `co-op-review` is een deterministisch controlecommando in bèta. Het roept geen modelproviders aan en schrijft geen bestanden, maar de controles en het schema voor uitvoer van problemen kunnen veranderen.

```bash
co-op-review -l "ko"
```

### Veelgebruikte voorbeelden

Controleer Koreaanse en Japanse vertalingen vanuit de huidige map:

```bash
co-op-review -l "ko ja"
```

Een specifieke projectmap controleren:

```bash
co-op-review -l "fr" -r ./my-course
```

Alleen de README controleren na een vertaling waarbij alleen de README is vertaald:

```bash
translate -l "ko" --readme-only -y
co-op-review -l "ko" --readme-only --format github
```

`--readme-only` negeert andere documenten en geneste README's. De opdracht mislukt als de hoofdmap
`README.md` ontbreekt. In combinatie met `--changed-from`wordt alleen de README gecontroleerd
als dat bronbestand is gewijzigd. Bij een vertaling waarbij alleen de README wordt vertaald, blijft de bron-README
ongewijzigd, inclusief eventuele markeringen voor gedeelde secties.

Alleen bronbestanden controleren die zijn gewijzigd ten opzichte van een basisreferentie:

```bash
co-op-review -l "ko" --changed-from origin/main
```

GitHub-flavored Markdown-uitvoer afdrukken voor CI-samenvattingen:

```bash
co-op-review -l "ko ja" --changed-from origin/main --format github
```

Een versiebeheerd verificatierapport als JSON genereren:

```bash
co-op-review --source docs --output docs/i18n -l "ko" --format json
```

### Opties

| Optie | Vereist | Beschrijving |
| --- | --- | --- |
| `-l`, `--language-code` | Nee | Taalcode om te controleren. Kan meerdere keren of als een door spaties gescheiden waarde worden opgegeven. Standaard worden alle gevonden vertalingstalen gebruikt. |
| `-r`, `--root-dir`, `--source` | Nee | Bronmap. Standaard de huidige map. |
| `--translations-dir`, `--output` | Nee | Uitvoermap voor vertalingen. Standaard is `translations` onder de bronmap. |
| `--include` | Nee | Bronpaden opnemen die overeenkomen met dit glob-patroon. Herhaal voor meerdere patronen. |
| `--exclude` | Nee | Bronpaden uitsluiten die overeenkomen met dit glob-patroon. Herhaal voor meerdere patronen. |
| `--changed-from` | Nee | Git-referentie die wordt gebruikt om de controle te beperken tot gewijzigde bronbestanden. |
| `--readme-only` | Nee | Alleen de hoofdmap controleren `README.md` vertaling. |
| `--format` | Nee | Uitvoerformaat: `text`, `github`, of `json`. Standaard is `text`. |

`co-op-review` controleert op ontbrekende of verouderde vertalingen, de structuur van Markdown en notebooks,
beschermde letterlijke code, lokale links, ontbrekende of dubbele tekstblokken
en verdacht onveranderde Engelse tekst. Controles op volledigheid en onvertaalde
tekst gebruiken deterministische heuristieken; ze signaleren verdachte uitvoer, maar
bewijzen niet de taalkundige kwaliteit. Ontbrekende links en verdachte tekst geven
standaard waarschuwingen; problemen met structuur, actualiteit, ontbrekende blokken en beschermde letterlijke waarden
laten de opdracht mislukken.

## co-op-translator-mcp

Start de Co-op Translator MCP-server voor agents, editors en MCP-compatibele clients.

```bash
co-op-translator-mcp
```

Het standaardtransport is `stdio`. Raadpleeg de [MCP-server](mcp.md) handleiding voor clientconfiguratie, tools, resources en veiligheidsinformatie.

### Opties

| Optie | Vereist | Beschrijving |
| --- | --- | --- |
| `--transport` | Nee | MCP-transport: `stdio`, `streamable-http`, of `sse`. Standaard ingesteld op `stdio`. |

## migrate-links

Verwerk vertaalde Markdown-bestanden opnieuw en werk notebooklinks bij, zodat ze verwijzen naar vertaalde notebooks wanneer die beschikbaar zijn.

```bash
migrate-links -l "ko ja"
```

### Veelvoorkomende voorbeelden

Voorbeeld van linkupdates:

```bash
migrate-links -l "ko" --dry-run
```

Verwerk alle ondersteunde talen zonder bevestiging:

```bash
migrate-links -l "all" -y
```

Herschrijf links alleen wanneer vertaalde notebooks bestaan:

```bash
migrate-links -l "ko" --no-fallback-to-original
```

### Opties

| Optie | Vereist | Beschrijving |
| --- | --- | --- |
| `-l`, `--language-codes` | Ja | Door spaties gescheiden taalcodes, of `"all"`. |
| `-r`, `--root-dir`, `--source` | Nee | Bronmap. Standaard ingesteld op de huidige map. |
| `--translations-dir`, `--output` | Nee | Uitvoermap voor vertalingen. Standaard ingesteld op `translations` onder de bronmap. |
| `--include` | Nee | Neem bronpaden op die overeenkomen met deze glob. Herhaal dit voor meerdere patronen. |
| `--exclude` | Nee | Sluit bronpaden uit die overeenkomen met deze glob. Herhaal dit voor meerdere patronen. |
| `--image-dir` | Nee | Vertaalde afbeeldingsmap relatief aan de hoofdmap. Standaard ingesteld op `translated_images`. |
| `--dry-run` | Nee | Toon bestanden die zouden worden gewijzigd, zonder updates weg te schrijven. |
| `--fallback-to-original`, `--no-fallback-to-original` | Nee | Gebruik oorspronkelijke notebooklinks wanneer vertaalde notebooks ontbreken. Standaard ingeschakeld. |
| `-d`, `--debug` | Nee | Schakel foutopsporingslogboekregistratie in. |
| `-s`, `--save-logs` | Nee | Sla logboeken van DEBUG-niveau op onder `<root-dir>/logs/`. |
| `-y`, `--yes`, `--non-interactive` | Nee | Bevestig prompts automatisch wanneer alle talen worden verwerkt. |

## Machineleesbare schema's

Alle schemanamen zijn voorzien van een versienummer. Binnen een
versie kunnen aanvullende velden worden geïntroduceerd; afnemers moeten velden die ze niet herkennen negeren.

- `co-op.translation.plan.v1` bevat `source`, `output`, `include`,
  `exclude`, `languages`, `new_files`, `outdated_files`, `current_files`,
  `estimated_words`, `estimated_tokens`, en `api_required`. Elk bestandsitem
  heeft `file` en `language`. API-plannen met meerdere roots verpakken afzonderlijke plannen in
  `plans`.
- `co-op.translation.event.v1` is één JSON-object per NDJSON-regel. Elk event
  heeft `schema`, `type`, `run_id`, en `timestamp`. Afhankelijk van `type`, kan het
  bevatten `file`, `language`, `block`, `attempt`, voortgang per fase, token-
  en woordschattingen of definitieve `translated` en `failed` aantallen. Events bevatten nooit
  referenties, geheimen van providers, prompts of de inhoud van vertaalde documenten
  .
- `co-op.translation.verification.v1` bevat de opgeloste hoofdmap, bronbestanden,
  talen, status, aantallen problemen, verificatiebooleans en probleemrecords.
  De verificatiebooleans betreffen de actualiteit van de bron, de Markdown-structuur,
  heuristieken voor volledigheid, beschermde letterlijke tekst en links.

## Afsluitcodes

Op automatisering gerichte opdrachten gebruiken de volgende procesafsluitcodes:

| Code | Betekenis |
| ---: | --- |
| `0` | Geslaagd. |
| `1` | Validatiebevindingen, waaronder een mislukt verificatierapport. |
| `2` | Gedeeltelijke vertaalfout nadat andere bestanden zijn voltooid. |
| `3` | Ongeldige configuratie of paden, of ontbrekende vereiste providerinstellingen. |
| `4` | Fatale uitvoeringsfout. |

Geslaagde, ongewijzigde bestanden worden overgeslagen aan de hand van hun bronhashes, zodat een
onderbroken uitvoering op bestandsniveau kan worden hervat. Mislukte bestanden worden bij de
volgende uitvoering opnieuw geprobeerd. Hervatten met opgeslagen status op blokniveau is momenteel niet beschikbaar.

Bij de vertaling van Markdown worden omheinde, ingesprongen en inline code beschermd voordat modelaanroepen
HTTP(S) URL's, bestemmingen van GitHub-fragmenten, Markdown-
link- en afbeeldingsbestemmingen en `href`/`src` HTML-attributen. Voor mensen leesbare
labels en proza kunnen vertaald worden. Houd namen van omgevingsvariabelen
en programmeeridentificaties in codefragmenten, of
voeg expliciete behoudsregels toe met `--context-file`.

## Omgeving

Wanneer een opdracht inloggegevens voor een provider vereist, configureer dan een van deze providersets. `translate --dry-run` en `co-op-review` vereisen geen inloggegevens voor providers:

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

Afbeeldingen zijn standaard ingesteld op [GPT-6.1 Terra op Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Configureer Document Intelligence Read als volgt als je in plaats daarvan afzonderlijke OCR wilt gebruiken.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

## Uitvoerindeling

Tekstvertalingen worden geschreven naar:

```text
translations/<language-code>/<original-path>
```

Vertaalde afbeeldingen worden geschreven naar:

```text
translated_images/<language-code>/<original-path>
```

Als bijvoorbeeld `README.md` en `docs/setup.md` naar het Koreaans worden vertaald, levert dat het volgende op:

```text
translations/ko/README.md
translations/ko/docs/setup.md
```

## CLI-voorbeelden om te kopiëren en plakken

Vertaal Markdown naar drie talen:

```bash
translate -l "ko ja fr" -md
```

Vertaal alleen notebooks:

```bash
translate -l "zh-CN" -nb
```

Vertaal alleen afbeeldingen:

```bash
translate -l "pt-BR" -img
```

Bekijk een voorbeeld van de Markdown-vertaling zonder bestanden weg te schrijven:

```bash
translate -l "de es" -md --dry-run
```

Herstel Markdown-vertalingen met een lage betrouwbaarheid:

```bash
evaluate -l "ko" -c 0.8
translate -l "ko" --fix -c 0.8 -md
```

Voer Markdown-vertaling uit, geschikt voor CI:

```bash
translate -l "ko ja" -md -y -s
```

Controleer de vertaalde uitvoer:

```bash
co-op-review -l "ko ja"
```

Bekijk een voorbeeld van de linkmigratie:

```bash
migrate-links -l "ko" --dry-run
```
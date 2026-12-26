# Referenca za CLI

Co-op Translator instalira sljedeće ulazne točke naredbenog retka:

- `translate`
- `evaluate`
- `migrate-links`
- `co-op-review`
- `co-op-translator-mcp`

Naredbe `translate`, `evaluate`, `migrate-links`, a `co-op-review` izvršavaju se putem `co_op_translator.__main__`, koji odabire implementaciju naredbe na temelju naziva pozvane skripte. MCP poslužitelj upotrebljava `co_op_translator.mcp.server` izravno.

Ako se odlučujete između CLI-ja, Python API-ja i MCP-a, počnite s odabirom [Odaberite način rada](workflows.md).

## Izlaz konzole

Interaktivni terminali koriste Rich formatiranje za zaglavlje naredbe, napredak i sažetke. CI i neinteraktivni izlaz automatski se prebacuju na običan tekst.

Postavite `CO_OP_TRANSLATOR_OUTPUT_STYLE=plain` da biste prisilno koristili običan izlaz ili `CO_OP_TRANSLATOR_OUTPUT_STYLE=rich` da biste prisilno koristili Rich izlaz. Postavite `CO_OP_TRANSLATOR_NO_PROGRESS=1` kako biste zadržali sažetke, a pritom sakrili trake napretka uživo.

Upotrijebite `translate --json-events progress.ndjson` kada je drugom sustavu potreban
napredak čitljiv stroju. CLI i dalje prikazuje izlaz namijenjen ljudima, dok se u NDJSON datoteku zapisuju
događaji s verzioniranim `co-op.translation.event.v1` poljima kao što su
stabilna polja, poput `type`, `stage_key`, `completed`, `total`i
`current_path`.

## Prvi koraci u CLI-ju

Započnite ovdje ako upotrebljavate Co-op Translator iz terminala:

1. Konfigurirajte pružatelja LLM-a kako je opisano u odjeljku [Konfiguracija](configuration.md).
2. Odaberite vrstu sadržaja koju želite prevesti.
3. Najprije pokrenite ciljanu naredbu, primjerice prijevod samo Markdown datoteka.
4. Upotrijebite `--dry-run` prije opsežnih promjena u repozitoriju.
5. Upotrijebite `co-op-review` nakon prevođenja da biste provjerili strukturu i ažurnost.

| Cilj | Početna naredba |
| --- | --- |
| Prevesti Markdown dokumente | `translate -l "ko" -md` |
| Prevesti bilježnice | `translate -l "ko" -nb` |
| Prevesti tekst na slikama | `translate -l "ko" -img` |
| Pregledati promjene bez zapisivanja datoteka | `translate -l "ko" -md --dry-run` |
| Pregledati postojeće prijevode | `co-op-review -l "ko"` |
| Ažurirati veze u bilježnicama i Markdownu | `migrate-links -l "ko" --dry-run` |
| Izložiti alate MCP klijentu | Konfigurirajte [MCP poslužitelj](mcp.md) umjesto izravnog pokretanja CLI naredbi. |

## prevedi

Prevedite Markdown datoteke, bilježnice i tekst na slikama na jedan ili više ciljnih jezika.

```bash
translate -l "ko ja fr"
```

### Uobičajeni primjeri

Prevesti samo Markdown:

```bash
translate -l "de" -md
```

Prevesti samo bilježnice:

```bash
translate -l "zh-CN" -nb
```

Zapisuju se prijevodi dokumentacije u `docs/i18n/<lang>/`:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md
```

`--source` je alias za `--root-dir`, a `--output` je alias za
`--translations-dir`. Izlazna putanja koja se već nalazi unutar izvora, primjerice
`--source docs --output docs/i18n`, ispravno se razrješava i automatski
isključuje iz pretraživanja izvora. Isti se model putanja upotrebljava za prevođenje,
pregled i migraciju veza. Izlaz slika ostaje unutar
`<source>/translated_images/`. Bez opcije `--output`tekstualni se izlaz prema zadanim postavkama zapisuje u
`<source>/translations/`.

Ograničite pretraživanje i navedite projektne terminološke smjernice iz kontekstne datoteke UTF-8:

```bash
translate --source docs --output docs/i18n -l "ko" -md \
  --include "guides/**/*.md" --exclude "archive/**" \
  --context-file translation-context.md --non-interactive
```

Kontekst se umeće nakon obveznih pravila Co-op Translatora za zaštitu Markdowna
pa ne može onemogućiti očuvanje koda ni odredišta veza.

Prevesti Markdown i slike:

```bash
translate -l "pt-BR" -md -img
```

Ažurirati postojeće prijevode brisanjem i ponovnim stvaranjem:

```bash
translate -l "ko" -u
```

Pokrenuti bez interaktivnih upita:

```bash
translate -l "ko ja" -md -y
```

Spremiti zapisnike:

```bash
translate -l "ko" -s
```

Zapisati strukturirane događaje napretka:

```bash
translate -l "ko ja" -md --json-events progress.ndjson
```

Izraditi plan prije opsežnog pokretanja:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md \
  --include "**/*.md" --dry-run --plan-json plan.json
```

Tijekom izvođenja `--dry-run`, `--plan-json` jedina je zatražena izlazna datoteka koja se
zapisuje. Vjerodajnice pružatelja nisu potrebne.

### Istodobnost tekstualnih prijevoda

Upotrijebite `--concurrency` za istodobnu obradu više parova tekstnih datoteka i/jezika:

```bash
translate -l "ko ja fr" -md -nb --concurrency 4
```

Zadana je vrijednost `1`, čime se zadržava sekvencijalno izvođenje. Vrijednost mora biti pozitivan
cijeli broj. Ograničenje se primjenjuje u svakoj tekstnoj fazi na nove i zastarjele Markdown prijevode
i prijevode bilježnica, ponovne pokušaje formatiranja, `--fix`i jezike samo za README.
Dijelovi i ćelije bilježnice unutar datoteke zadržavaju postojeći redoslijed obrade.
Istodobnost prevođenja slika ostaje nepromijenjena.

Odaberite vrijednost koja odgovara ograničenjima zahtjeva i tokena vašeg pružatelja; smanjite je ako
pružatelj ograničava zahtjeve. Ova postavka ograničava broj aktivnih poslova za/datoteke i jezike,
a ne broj zahtjeva u minuti. `--dry-run` ostaje lokalna procjena i ne pokreće
radnike za prevođenje.

### Opcije

| Opcija | Obavezno | Opis |
| --- | --- | --- |
| `-l`, `--language-codes` | Da | Kodovi jezika odvojeni razmacima, primjerice `"es fr de"`, ili `"all"`. |
| `-r`, `--root-dir`, `--source` | Ne | Korijenski direktorij izvora. Zadano je trenutačni direktorij. |
| `--translations-dir`, `--output` | Ne | Izlazni direktorij za Markdown i bilježnice. Relativne se putanje razrješavaju unutar izvora, osim ako već sadrže prefiks izvora; zadana je vrijednost `translations`. |
| `--include` | Ne | Uključi izvorne putanje koje odgovaraju ovom glob uzorku. Ponovite za više uzoraka. |
| `--exclude` | Ne | Isključi izvorne putanje koje odgovaraju ovom glob uzorku. Ponovite za više uzoraka. |
| `--context-file` | Ne | Terminološke smjernice i upute za stil u UTF-8 formatu koje se primjenjuju nakon obveznih pravila za očuvanje sintakse. |
| `--concurrency` | Ne | Najveći broj istodobnih prijevoda tekstnih datoteka i/jezika. Pozitivan cijeli broj; zadana je vrijednost `1`. |
| `-u`, `--update` | Ne | Izbriši postojeće prijevode za odabrane jezike i ponovno ih izradi. |
| `-img`, `--images` | Ne | Prevedi samo slikovne datoteke. |
| `-md`, `--markdown` | Ne | Prevedi samo Markdown datoteke. |
| `-nb`, `--notebook` | Ne | Prevedi samo datoteke bilježnica Jupyter. |
| `-d`, `--debug` | Ne | Omogući zapisivanje otklanjanja pogrešaka u konzolu. |
| `-s`, `--save-logs` | Ne | Spremi zapisnike razine DEBUG u `<root-dir>/logs/`. |
| `--json-events` | Ne | Zapisuj strojno čitljive događaje napretka prevođenja u formatu NDJSON. |
| `--plan-json` | Ne | Zapiši plan prevođenja u verzioniranom JSON formatu. Ta je opcija i dalje omogućena tijekom `--dry-run`. |
| `-x`, `--fix` | Ne | Ponovno prevedi Markdown datoteke s niskom razinom pouzdanosti na temelju prethodnih rezultata evaluacije. |
| `-c`, `--min-confidence` | Ne | Prag pouzdanosti za `--fix`. Zadana je vrijednost `0.7`. |
| `--add-disclaimer`, `--no-disclaimer` | Ne | Dodaj ili izostavi izjave o strojnom prevođenju. U CLI-ju su prema zadanim postavkama omogućene. |
| `-f`, `--fast` | Ne | Zastarjeli brzi način rada za slike. |
| `-y`, `--yes`, `--non-interactive` | Ne | Automatski potvrdi upite; korisno u CI-ju i pokretanjima agenata. |
| `--repo-url` | Ne | URL repozitorija koji se upotrebljava u obavijesti o rijetkoj provjeri odjave u tablici jezika README datoteke. |
| `--migrate-language-folders` | Ne | Preimenuj mape naslijeđenih aliasa, primjerice `cn` ili `tw`, u kanonske mape BCP 47. |
| `--dry-run` | Ne | Pregledaj migraciju jezičnih mapa i procjene prijevoda bez zapisivanja datoteka. |

Ako nije navedena nijedna zastavica vrste, `translate` obrađuje Markdown, bilježnice i slike. Za slike je zadani model GPT-6.1 Terra na Azure OpenAI. [Konfigurirajte Terru ili odaberite zaseban OCR](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

## evaluate

Procijenite kvalitetu prevedenog Markdowna za jedan jezik.

!!! upozorenje "Eksperimentalno"
    `evaluate` eksperimentalna je značajka. Može upotrebljavati provjere kvalitete temeljene na pravilima i LLM-u, rezultate evaluacije zapisuje u metapodatke prijevoda, a model bodovanja i način rada s metapodacima mogu se promijeniti.

```bash
evaluate -l "ko"
```

### Uobičajeni primjeri

Upotrijebite stroži prag za nisku razinu pouzdanosti:

```bash
evaluate -l "es" -c 0.8
```

Pokrenite samo provjere temeljene na pravilima:

```bash
evaluate -l "fr" -f
```

Pokrenite samo provjere temeljene na LLM-u:

```bash
evaluate -l "ja" -D
```

### Opcije

| Opcija | Obavezno | Opis |
| --- | --- | --- |
| `-l`, `--language-code` | Da | Kod jednog jezika za evaluaciju. Kodovi aliasa normaliziraju se. |
| `-r`, `--root-dir` | Ne | Korijenski direktorij projekta. Zadano je trenutačni direktorij. |
| `-c`, `--min-confidence` | Ne | Prag koji se upotrebljava pri popisu prijevoda s niskom razinom pouzdanosti. Zadana je vrijednost `0.7`. |
| `-d`, `--debug` | Ne | Omogući zapisivanje otklanjanja pogrešaka. |
| `-s`, `--save-logs` | Ne | Spremi zapisnike razine DEBUG u `<root-dir>/logs/`. |
| `-f`, `--fast` | Ne | Samo evaluacija temeljena na pravilima. |
| `-D`, `--deep` | Ne | Samo evaluacija temeljena na LLM-u. |

Prema zadanim postavkama, `evaluate` upotrebljava evaluaciju temeljenu na pravilima i LLM-u. Rezultati se zapisuju u metapodatke prijevoda i sažimaju u konzoli.

## co-op-review

Pokrenite determinističke provjere održavanja prijevoda bez API vjerodajnica.

!!! napomena "Beta"
    `co-op-review` beta je naredba za deterministički pregled. Ne poziva pružatelje modela niti zapisuje datoteke, no njezine se provjere i shema izlaza problema mogu mijenjati.

```bash
co-op-review -l "ko"
```

### Uobičajeni primjeri

Pregledajte korejske i japanske prijevode iz trenutačnog direktorija:

```bash
co-op-review -l "ko ja"
```

Pregledajte određeni korijenski direktorij projekta:

```bash
co-op-review -l "fr" -r ./my-course
```

Pregledajte samo README nakon prevođenja samo README datoteke:

```bash
translate -l "ko" --readme-only -y
co-op-review -l "ko" --readme-only --format github
```

`--readme-only` zanemaruje druge dokumente i ugniježđene README datoteke. Ne uspijeva ako u korijenskom direktoriju nedostaje
`README.md` . U kombinaciji s opcijom `--changed-from`, pregledava samo README
ako se ta izvorna datoteka promijenila. Prevođenje samo README datoteke ne mijenja izvorni README
, uključujući sve oznake zajedničkih odjeljaka.

Pregledajte samo izvorne datoteke promijenjene u odnosu na osnovnu referencu:

```bash
co-op-review -l "ko" --changed-from origin/main
```

Ispišite izlaz u formatu Markdown s GitHub proširenjima za sažetke CI-ja:

```bash
co-op-review -l "ko ja" --changed-from origin/main --format github
```

Ispišite izvješće o provjeri u verzioniranom JSON formatu:

```bash
co-op-review --source docs --output docs/i18n -l "ko" --format json
```

### Opcije

| Opcija | Obavezno | Opis |
| --- | --- | --- |
| `-l`, `--language-code` | Ne | Kod jezika za pregled. Može se navesti više puta ili kao vrijednost odvojena razmacima. Zadano se pregledavaju svi otkriveni jezici prijevoda. |
| `-r`, `--root-dir`, `--source` | Ne | Korijenski direktorij izvora. Zadano je trenutačni direktorij. |
| `--translations-dir`, `--output` | Ne | Izlazni direktorij prijevoda. Zadano je `translations` unutar izvora. |
| `--include` | Ne | Uključi izvorne putanje koje odgovaraju ovom glob uzorku. Ponovite za više uzoraka. |
| `--exclude` | Ne | Isključi izvorne putanje koje odgovaraju ovom glob uzorku. Ponovite za više uzoraka. |
| `--changed-from` | Ne | Git referenca koja ograničava pregled na promijenjene izvorne datoteke. |
| `--readme-only` | Ne | Pregledaj samo prijevod korijenskog `README.md` . |
| `--format` | Ne | Izlazni format: `text`, `github`, ili `json`. Zadano je `text`. |

`co-op-review` provjerava nedostajuće prijevode i zastarjele prijevode, strukturu Markdowna i bilježnica,
zaštićene doslovne vrijednosti koda, lokalne veze, nedostajuće ili duplicirane blokove proze
i sumnjivu nepromijenjenu prozu na engleskom. Provjere cjelovitosti i neprevedene
proze determinističke su heuristike; prepoznaju sumnjiv izlaz, ali
ne dokazuju jezičnu kvalitetu. Nedostajuće veze i sumnjiva proza prema zadanim postavkama
izazivaju upozorenja; strukturni problemi, zastarjelost, nedostajući blokovi i zaštićene doslovne vrijednosti
uzrokuju neuspjeh naredbe.

## co-op-translator-mcp

Pokrenite MCP poslužitelj Co-op Translatora za agente, uređivače i klijente kompatibilne s MCP-om.

```bash
co-op-translator-mcp
```

Zadani je transport `stdio`. Pogledajte vodič za [MCP poslužitelj](mcp.md) za konfiguraciju klijenata, alate, resurse i sigurnosne napomene.

### Opcije

| Opcija | Obavezno | Opis |
| --- | --- | --- |
| `--transport` | Ne | MCP transport: `stdio`, `streamable-http`, ili `sse`. Zadana je vrijednost `stdio`. |

## migrate-links

Ponovno obradi prevedene Markdown datoteke i ažuriraj poveznice u bilježnicama tako da upućuju na prevedene bilježnice kada su dostupne.

```bash
migrate-links -l "ko ja"
```

### Uobičajeni primjeri

Pregledaj ažuriranja poveznica:

```bash
migrate-links -l "ko" --dry-run
```

Obradi sve podržane jezike bez potvrde:

```bash
migrate-links -l "all" -y
```

Prepiši poveznice samo kada postoje prevedene bilježnice:

```bash
migrate-links -l "ko" --no-fallback-to-original
```

### Mogućnosti

| Mogućnost | Obavezno | Opis |
| --- | --- | --- |
| `-l`, `--language-codes` | Da | Kodovi jezika odvojeni razmacima ili `"all"`. |
| `-r`, `--root-dir`, `--source` | Ne | Korijenska mapa izvora. Zadana je vrijednost trenutačni direktorij. |
| `--translations-dir`, `--output` | Ne | Direktorij s izlaznim prijevodima. Zadana je vrijednost `translations` unutar izvornog direktorija. |
| `--include` | Ne | Uključi izvorne putanje koje odgovaraju ovom glob uzorku. Ponovi za više uzoraka. |
| `--exclude` | Ne | Isključi izvorne putanje koje odgovaraju ovom glob uzorku. Ponovi za više uzoraka. |
| `--image-dir` | Ne | Direktorij prevedenih slika relativno prema korijenskom direktoriju. Zadana je vrijednost `translated_images`. |
| `--dry-run` | Ne | Prikaži datoteke koje bi se promijenile, bez zapisivanja ažuriranja. |
| `--fallback-to-original`, `--no-fallback-to-original` | Ne | Koristi poveznice na izvorne bilježnice ako prevedene bilježnice nedostaju. Zadano je omogućeno. |
| `-d`, `--debug` | Ne | Omogući zapisivanje zapisnika za otklanjanje pogrešaka. |
| `-s`, `--save-logs` | Ne | Spremi zapisnike razine DEBUG u `<root-dir>/logs/`. |
| `-y`, `--yes`, `--non-interactive` | Ne | Automatski potvrdi upite pri obradi svih jezika. |

## Strojno čitljive sheme

Sva imena shema imaju oznaku verzije. Unutar
verzije mogu se dodavati polja; potrošači trebaju zanemariti polja koja ne prepoznaju.

- `co-op.translation.plan.v1` sadrži `source`, `output`, `include`,
  `exclude`, `languages`, `new_files`, `outdated_files`, `current_files`,
  `estimated_words`, `estimated_tokens`, i `api_required`. Svaka stavka datoteke
  sadrži `file` i `language`. API planovi s više korijenskih direktorija obuhvaćaju pojedinačne planove u
  `plans`.
- `co-op.translation.event.v1` jedan JSON objekt po retku NDJSON-a. Svaki događaj
  sadrži `schema`, `type`, `run_id`, i `timestamp`. Ovisno o `type`, može
  uključivati `file`, `language`, `block`, `attempt`, napredak faze, broj tokena
  i procjene broja riječi ili konačne `translated` i brojčane podatke. Događaji nikad ne `failed` uključuju vjerodajnice, tajne davatelja usluga, upite ni prevedeni sadržaj
  dokumenta
  .
- `co-op.translation.verification.v1` sadrži razriješeni korijenski direktorij, izvorne datoteke,
  jezike, status, broj problema, logičke vrijednosti provjere i zapise o problemima.
  Logičke vrijednosti provjere obuhvaćaju ažurnost izvora, strukturu Markdowna,
  heuristike potpunosti, zaštićene doslovne nizove i poveznice.

## Izlazni kodovi

Naredbe namijenjene automatizaciji koriste sljedeće izlazne kodove procesa:

| Kod | Značenje |
| ---: | --- |
| `0` | Uspjeh. |
| `1` | Rezultati provjere valjanosti, uključujući neuspjelo izvješće o provjeri. |
| `2` | Djelomični neuspjeh prijevoda nakon što su druge datoteke obrađene. |
| `3` | Nevaljana konfiguracija ili putanje, odnosno nedostajuće obavezne postavke davatelja usluga. |
| `4` | Kobni neuspjeh izvršavanja. |

Uspješno obrađene neizmijenjene datoteke preskaču se na temelju sažetaka svojih izvora, pa se
prekinuto pokretanje nastavlja na razini datoteke. Neuspjele datoteke ponovno se pokušavaju obraditi pri
sljedećem pokretanju. Trenutačno nije dostupno trajno stanje za nastavak na razini blokova.

Prije poziva modela pri prevođenju Markdowna štite se ograđeni, uvučeni i ugrađeni blokovi koda.
Štite se i HTTP(S) URL-ovi, odredišta fragmenata na GitHubu, odredišta poveznica u Markdownu
i odredišta slika te `href`/`src` HTML atributi. Čitljive
oznake i prozni tekst ostaju dostupni za prijevod. Nazive varijabli okruženja
, naredbe, putanje, nazive proizvoda i programske identifikatore stavite u raspon koda
ili dodajte izričita pravila za očuvanje pomoću `--context-file`.

## Okruženje

Kada je za naredbu potrebna vjerodajnica davatelja usluga, konfigurirajte jedan od ovih skupova davatelja usluga. `translate --dry-run` i `co-op-review` ne zahtijevaju vjerodajnice davatelja usluga:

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

Zadani sustav za slike je [GPT-6.1 Terra na Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Umjesto toga, za zasebni OCR konfigurirajte Document Intelligence Read na sljedeći način.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

## Izlazni raspored

Prijevodi teksta zapisuju se u:

```text
translations/<language-code>/<original-path>
```

Izlaz prevedenih slika zapisuje se u:

```text
translated_images/<language-code>/<original-path>
```

Primjerice, prevođenjem `README.md` i `docs/setup.md` na korejski dobiva se:

```text
translations/ko/README.md
translations/ko/docs/setup.md
```

## Primjeri naredbi CLI-ja za kopiranje i lijepljenje

Prevedi Markdown na tri jezika:

```bash
translate -l "ko ja fr" -md
```

Prevedi samo bilježnice:

```bash
translate -l "zh-CN" -nb
```

Prevedi samo slike:

```bash
translate -l "pt-BR" -img
```

Pregledaj prijevod Markdowna bez zapisivanja datoteka:

```bash
translate -l "de es" -md --dry-run
```

Popravi prijevode Markdowna s niskom razinom pouzdanosti:

```bash
evaluate -l "ko" -c 0.8
translate -l "ko" --fix -c 0.8 -md
```

Pokreni prijevod Markdowna prikladan za CI:

```bash
translate -l "ko ja" -md -y -s
```

Pregledaj prevedeni izlaz:

```bash
co-op-review -l "ko ja"
```

Pregledaj migraciju poveznica:

```bash
migrate-links -l "ko" --dry-run
```
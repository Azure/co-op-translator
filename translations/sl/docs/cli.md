# Referenca CLI-ja

Co-op Translator namesti te vstopne točke ukazne vrstice:

- `translate`
- `evaluate`
- `migrate-links`
- `co-op-review`
- `co-op-translator-mcp`

Ukazi `translate`, `evaluate`, `migrate-links`in `co-op-review` se izvajajo prek `co_op_translator.__main__`, ki glede na ime klicanega skripta izbere izvedbo ukaza. Strežnik MCP uporablja `co_op_translator.mcp.server` neposredno.

Če se odločate med CLI-jem, API-jem Python in MCP-jem, začnite z [Izbira poteka dela](workflows.md).

## Izhod konzole

Interaktivni terminali za glavo ukaza, napredek in povzetke uporabljajo oblikovanje Rich. V CI-ju in pri neinteraktivnem izhodu se samodejno uporabi navadno besedilo.

Nastavite `CO_OP_TRANSLATOR_OUTPUT_STYLE=plain` za vsilitev navadnega izhoda ali `CO_OP_TRANSLATOR_OUTPUT_STYLE=rich` za vsilitev izhoda Rich. Nastavite `CO_OP_TRANSLATOR_NO_PROGRESS=1` za ohranitev povzetkov ob onemogočenih sprotnih kazalnikih napredka.

Uporabite `translate --json-events progress.ndjson` ko drug sistem potrebuje
strojno berljiv napredek. CLI še naprej prikazuje izhod, namenjen uporabnikom, medtem ko
datoteka NDJSON prejema različično označene `co-op.translation.event.v1` dogodke s
stabilnimi polji, kot so `type`, `stage_key`, `completed`, `total`in
`current_path`.

## Prvi koraki s CLI-jem

Začnite tukaj, če uporabljate Co-op Translator v terminalu:

1. Konfigurirajte ponudnika LLM, kot je opisano v razdelku [Konfiguracija](configuration.md).
2. Izberite vrsto vsebine, ki jo želite prevesti.
3. Najprej zaženite ciljno usmerjen ukaz, na primer prevajanje samo datotek Markdown.
4. Uporabite `--dry-run` pred obsežnimi spremembami v skladišču.
5. Uporabite `co-op-review` po prevajanju, da preverite strukturo in aktualnost.

| Cilj | Začetni ukaz |
| --- | --- |
| Prevedite dokumente Markdown | `translate -l "ko" -md` |
| Prevedite zvezke | `translate -l "ko" -nb` |
| Prevedite besedilo na slikah | `translate -l "ko" -img` |
| Predogled sprememb brez zapisovanja datotek | `translate -l "ko" -md --dry-run` |
| Preglejte obstoječe prevode | `co-op-review -l "ko"` |
| Posodobite povezave v zvezkih in datotekah Markdown | `migrate-links -l "ko" --dry-run` |
| Odkrijte orodja odjemalcu MCP | Konfigurirajte [strežnik MCP](mcp.md) namesto neposrednega zaganjanja ukazov CLI. |

## translate

Prevedite datoteke Markdown, zvezke in besedilo na slikah v enega ali več ciljnih jezikov.

```bash
translate -l "ko ja fr"
```

### Pogosti primeri

Prevedite samo datoteke Markdown:

```bash
translate -l "de" -md
```

Prevedite samo zvezke:

```bash
translate -l "zh-CN" -nb
```

Prevode dokumentacije zapišite v `docs/i18n/<lang>/`:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md
```

`--source` je vzdevek za `--root-dir`, `--output` je vzdevek za
`--translations-dir`. Izhodna pot, ki je že znotraj izvorne poti, na primer
`--source docs --output docs/i18n`, je pravilno razrešena in samodejno
izključena iz iskanja izvornih datotek. Isti model poti se uporablja za prevajanje,
pregled in selitev povezav. Izhod slik ostane pod
`<source>/translated_images/`. Brez možnosti `--output`je privzeta lokacija besedilnega izhoda
`<source>/translations/`.

Omejite iskanje in podajte projektno terminologijo iz kontekstne datoteke UTF-8:

```bash
translate --source docs --output docs/i18n -l "ko" -md \
  --include "guides/**/*.md" --exclude "archive/**" \
  --context-file translation-context.md --non-interactive
```

Kontekst se vstavi za obveznimi pravili Co-op Translatorja za zaščito Markdowna,
zato ne more onemogočiti ohranjanja kode ali ciljev povezav.

Prevedite Markdown in slike:

```bash
translate -l "pt-BR" -md -img
```

Posodobite obstoječe prevode tako, da jih izbrišete in znova ustvarite:

```bash
translate -l "ko" -u
```

Zaženite brez interaktivnih pozivov:

```bash
translate -l "ko ja" -md -y
```

Shranite dnevnike:

```bash
translate -l "ko" -s
```

Zapišite strukturirane dogodke napredka:

```bash
translate -l "ko ja" -md --json-events progress.ndjson
```

Pred obsežnim zagonom ustvarite načrt:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md \
  --include "**/*.md" --dry-run --plan-json plan.json
```

Med ukazom `--dry-run`, `--plan-json` je edina zahtevana izhodna datoteka, ki se
zapiše. Poverilnice ponudnika niso potrebne.

### Sočasnost besedilnih opravil

Uporabite `--concurrency` za vzporedno obdelavo več parov besedilnih datotek in/jezikov:

```bash
translate -l "ko ja fr" -md -nb --concurrency 4
```

Privzeta vrednost je `1`, kar ohrani zaporedno izvajanje. Vrednost mora biti pozitivno
celo število. Omejitev velja znotraj posamezne besedilne stopnje za nove in zastarele prevode datotek Markdown
in zvezkov, ponovne poskuse oblikovanja, `--fix`ter jezike, ki vključujejo samo README.
Deli in celice zvezka znotraj datoteke se še naprej obdelujejo v obstoječem vrstnem redu.
Sočasnost prevajanja slik se ne spremeni.

Izberite vrednost, ki ustreza omejitvam ponudnika glede zahtev in žetonov; zmanjšajte jo, če
ponudnik omejuje zahteve. Ta nastavitev omejuje število aktivnih opravil za datoteke in/jezike,
ne pa števila zahtev na minuto. `--dry-run` ostane lokalna ocena in ne zažene nobenih
prevajalskih delavcev.

### Možnosti

| Možnost | Obvezno | Opis |
| --- | --- | --- |
| `-l`, `--language-codes` | Da | Kode jezikov, ločene s presledki, na primer `"es fr de"`, ali `"all"`. |
| `-r`, `--root-dir`, `--source` | Ne | Korenska izvorna mapa. Privzeto je trenutna mapa. |
| `--translations-dir`, `--output` | Ne | Izhodna mapa za Markdown in zvezke. Relativne poti se razrešijo znotraj izvorne mape, razen če že vsebujejo predpono izvorne mape; privzeto je `translations`. |
| `--include` | Ne | Vključi izvorne poti, ki ustrezajo temu vzorcu glob. Za več vzorcev ponovite možnost. |
| `--exclude` | Ne | Izključi izvorne poti, ki ustrezajo temu vzorcu glob. Za več vzorcev ponovite možnost. |
| `--context-file` | Ne | Terminologija in slogovna navodila UTF-8, uporabljena po obveznih pravilih za ohranjanje sintakse. |
| `--concurrency` | Ne | Največje število sočasnih prevodov besedilnih datotek in/jezikov. Pozitivno celo število; privzeto je `1`. |
| `-u`, `--update` | Ne | Izbriši obstoječe prevode za izbrane jezike in jih znova ustvari. |
| `-img`, `--images` | Ne | Prevedi samo slikovne datoteke. |
| `-md`, `--markdown` | Ne | Prevedi samo datoteke Markdown. |
| `-nb`, `--notebook` | Ne | Prevedi samo datoteke zvezkov Jupyter. |
| `-d`, `--debug` | Ne | V konzoli omogoči razhroščevalno beleženje. |
| `-s`, `--save-logs` | Ne | Shrani dnevnike ravni DEBUG v `<root-dir>/logs/`. |
| `--json-events` | Ne | Zapiši strojno berljive dogodke napredka prevajanja v obliki NDJSON. |
| `--plan-json` | Ne | Zapiši različično označen načrt prevajanja JSON. Ta možnost ostane omogočena med ukazom `--dry-run`. |
| `-x`, `--fix` | Ne | Znova prevedi datoteke Markdown z nizko stopnjo zaupanja na podlagi prejšnjih rezultatov ocenjevanja. |
| `-c`, `--min-confidence` | Ne | Prag zaupanja za `--fix`. Privzeto je `0.7`. |
| `--add-disclaimer`, `--no-disclaimer` | Ne | Dodaj ali onemogoči izjave o strojnem prevajanju. V CLI-ju so privzeto omogočene. |
| `-f`, `--fast` | Ne | Zastareli hitri način za slike. |
| `-y`, `--yes`, `--non-interactive` | Ne | Samodejno potrdi pozive; uporabno v CI-ju in pri zagonih posrednikov. |
| `--repo-url` | Ne | URL skladišča, uporabljen v priporočilu za sparse-checkout v tabeli jezikov README. |
| `--migrate-language-folders` | Ne | Preimenuj mape zastarelih vzdevkov, kot sta `cn` ali `tw`, v kanonične mape BCP 47. |
| `--dry-run` | Ne | Predogled selitve jezikovnih map in ocen prevodov brez zapisovanja datotek. |

Če ni podana nobena zastavica za vrsto vsebine, ukaz `translate` obdela Markdown, zvezke in slike. Za slike je privzeti model GPT-6.1 Terra v Azure OpenAI. [Konfigurirajte Terra ali izberite ločen OCR](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

## evaluate

Ocenite kakovost prevedenih datotek Markdown za en jezik.

!!! opozorilo "Eksperimentalno"
    `evaluate` je eksperimentalna funkcija. Uporablja lahko preverjanja kakovosti na podlagi pravil in LLM-jev, rezultate ocenjevanja zapiše v metapodatke prevodov, njen model točkovanja in delovanje z metapodatki pa se lahko spremenita.

```bash
evaluate -l "ko"
```

### Pogosti primeri

Uporabite strožji prag za nizko stopnjo zaupanja:

```bash
evaluate -l "es" -c 0.8
```

Zaženite samo preverjanja na podlagi pravil:

```bash
evaluate -l "fr" -f
```

Zaženite samo preverjanja na podlagi LLM-jev:

```bash
evaluate -l "ja" -D
```

### Možnosti

| Možnost | Obvezno | Opis |
| --- | --- | --- |
| `-l`, `--language-code` | Da | Koda enega jezika za ocenjevanje. Kode vzdevkov se normalizirajo. |
| `-r`, `--root-dir` | Ne | Korenska mapa projekta. Privzeto je trenutna mapa. |
| `-c`, `--min-confidence` | Ne | Prag za izpis prevodov z nizko stopnjo zaupanja. Privzeto je `0.7`. |
| `-d`, `--debug` | Ne | Omogoči razhroščevalno beleženje. |
| `-s`, `--save-logs` | Ne | Shrani dnevnike ravni DEBUG v `<root-dir>/logs/`. |
| `-f`, `--fast` | Ne | Samo ocenjevanje na podlagi pravil. |
| `-D`, `--deep` | Ne | Samo ocenjevanje na podlagi LLM-jev. |

Privzeto ukaz `evaluate` uporablja ocenjevanje na podlagi pravil in LLM-jev. Rezultati se zapišejo v metapodatke prevodov in povzamejo v konzoli.

## co-op-review

Zaženite deterministična preverjanja vzdrževanja prevodov brez poverilnic API.

!!! opomba "Beta"
    `co-op-review` je ukaz za deterministični pregled v različici beta. Ne kliče ponudnikov modelov in ne zapisuje datotek, vendar se lahko njegova preverjanja in shema izhoda težav spremenijo.

```bash
co-op-review -l "ko"
```

### Pogosti primeri

Preglejte korejske in japonske prevode iz trenutne mape:

```bash
co-op-review -l "ko ja"
```

Preglejte določeno korensko mapo projekta:

```bash
co-op-review -l "fr" -r ./my-course
```

Po prevodu samo README preglejte samo README:

```bash
translate -l "ko" --readme-only -y
co-op-review -l "ko" --readme-only --format github
```

`--readme-only` prezre druge dokumente in ugnezdene datoteke README. Ukaz ne uspe, če manjka korenski
`README.md` . V kombinaciji z možnostjo `--changed-from`pregleda samo README
kadar se je izvorna datoteka spremenila. Pri prevajanju samo README izvorna datoteka README
ostane nespremenjena, vključno z vsemi oznakami skupnih razdelkov.

Preglejte samo izvorne datoteke, spremenjene glede na osnovno referenco:

```bash
co-op-review -l "ko" --changed-from origin/main
```

Za povzetke CI izpišite Markdown v slogu GitHub Flavored Markdown:

```bash
co-op-review -l "ko ja" --changed-from origin/main --format github
```

Ustvarite različično označeno poročilo o preverjanju v obliki JSON:

```bash
co-op-review --source docs --output docs/i18n -l "ko" --format json
```

### Možnosti

| Možnost | Obvezno | Opis |
| --- | --- | --- |
| `-l`, `--language-code` | Ne | Koda jezika za pregled. Podate jo lahko večkrat ali kot vrednost, ločeno s presledki. Privzeto se pregledajo vsi zaznani jeziki prevodov. |
| `-r`, `--root-dir`, `--source` | Ne | Korenska izvorna mapa. Privzeto je trenutna mapa. |
| `--translations-dir`, `--output` | Ne | Izhodna mapa za prevode. Privzeto je `translations` znotraj izvorne mape. |
| `--include` | Ne | Vključi izvorne poti, ki ustrezajo temu vzorcu glob. Za več vzorcev ponovite možnost. |
| `--exclude` | Ne | Izključi izvorne poti, ki ustrezajo temu vzorcu glob. Za več vzorcev ponovite možnost. |
| `--changed-from` | Ne | Referenca Git, uporabljena za omejitev pregleda na spremenjene izvorne datoteke. |
| `--readme-only` | Ne | Preglej samo prevod korenskega `README.md` . |
| `--format` | Ne | Oblika izhoda: `text`, `github`, ali `json`. Privzeto je `text`. |

`co-op-review` preverja manjkajoče ali zastarele prevode, strukturo Markdowna in zvezkov, zaščitene besedilne nize kode, lokalne povezave, manjkajoče ali podvojene besedilne
bloke ter sumljivo nespremenjeno angleško besedilo. Preverjanja popolnosti in neprevedenega
besedila temeljijo na determinističnih hevristikah; zaznajo sumljiv izhod, vendar
ne dokazujejo jezikovne kakovosti. Manjkajoče povezave in sumljivo besedilo so privzeto opozorila; strukturne težave, zastarelost, manjkajoči bloki in
težave z zaščitenimi besedilnimi nizi povzročijo neuspeh ukaza.
Vrednosti teh preverjanj
so privzeto nastavljene tako, da opozarjajo oziroma povzročijo neuspeh ukaza.

## co-op-translator-mcp

Zaženite strežnik MCP Co-op Translator za posrednike, urejevalnike in odjemalce, združljive z MCP.

```bash
co-op-translator-mcp
```

Privzeti transport je `stdio`. Glejte vodnik [Strežnik MCP](mcp.md) za konfiguracijo odjemalca, orodja, vire in varnostna priporočila.

### Možnosti

| Možnost | Obvezno | Opis |
| --- | --- | --- |
| `--transport` | Ne | MCP-transport: `stdio`, `streamable-http`, ali `sse`. Privzeto je `stdio`. |

## migrate-links

Znova obdelajte prevedene datoteke Markdown in posodobite povezave v zvezkih, da kažejo na prevedene zvezke, kadar so na voljo.

```bash
migrate-links -l "ko ja"
```

### Pogosti primeri

Predogled posodobitev povezav:

```bash
migrate-links -l "ko" --dry-run
```

Obdelava vseh podprtih jezikov brez potrditve:

```bash
migrate-links -l "all" -y
```

Prepisovanje povezav samo, če obstajajo prevedeni zvezki:

```bash
migrate-links -l "ko" --no-fallback-to-original
```

### Možnosti

| Možnost | Obvezno | Opis |
| --- | --- | --- |
| `-l`, `--language-codes` | Da | Jezikovne kode, ločene s presledki, ali `"all"`. |
| `-r`, `--root-dir`, `--source` | Ne | Korenska mapa vira. Privzeto je trenutna mapa. |
| `--translations-dir`, `--output` | Ne | Izhodna mapa prevodov. Privzeto je `translations` pod izvorno mapo. |
| `--include` | Ne | Vključi izvorne poti, ki ustrezajo temu globu. Za več vzorcev možnost ponovite. |
| `--exclude` | Ne | Izključi izvorne poti, ki ustrezajo temu globu. Za več vzorcev možnost ponovite. |
| `--image-dir` | Ne | Mapa prevedenih slik glede na korensko mapo. Privzeto je `translated_images`. |
| `--dry-run` | Ne | Prikaži datoteke, ki bi se spremenile, ne da bi zapisali posodobitve. |
| `--fallback-to-original`, `--no-fallback-to-original` | Ne | Če prevedeni zvezki manjkajo, uporabi povezave do izvirnih zvezkov. Privzeto je omogočeno. |
| `-d`, `--debug` | Ne | Omogoči beleženje za odpravljanje napak. |
| `-s`, `--save-logs` | Ne | Shrani dnevnike ravni DEBUG v `<root-dir>/logs/`. |
| `-y`, `--yes`, `--non-interactive` | Ne | Samodejno potrdi pozive pri obdelavi vseh jezikov. |

## Strojno berljive sheme

Vsa imena shem so različicena. V okviru posamezne
različice so lahko dodana nova polja; porabniki naj prezrejo polja, ki jih ne prepoznajo.

- `co-op.translation.plan.v1` vsebuje `source`, `output`, `include`,
  `exclude`, `languages`, `new_files`, `outdated_files`, `current_files`,
  `estimated_words`, `estimated_tokens`, in `api_required`. Vsak element datoteke
  vsebuje `file` in `language`. Načrti API-ja za več korenskih map združijo posamezne načrte v
  `plans`.
- `co-op.translation.event.v1` je en objekt JSON na vsako vrstico NDJSON. Vsak dogodek
  vsebuje `schema`, `type`, `run_id`, in `timestamp`. Glede na `type`, lahko
  vključuje `file`, `language`, `block`, `attempt`, napredek faze, število žetonov
  in ocene števila besed ali končna `translated` in `failed` štetja. Dogodki nikoli ne
  vključujejo poverilnic, skrivnosti ponudnikov, pozivov ali prevedene vsebine
  dokumentov.
- `co-op.translation.verification.v1` vsebuje razrešeno korensko mapo, izvorne datoteke,
  jezike, stanje, število težav, logične vrednosti preverjanja in zapise o težavah.
  Logične vrednosti preverjanja zajemajo ažurnost vira, strukturo Markdowna,
  hevristike popolnosti, zaščitene nize in povezave.

## Izhodne kode

Ukazi, namenjeni avtomatizaciji, uporabljajo te izhodne kode procesa:

| Koda | Pomen |
| ---: | --- |
| `0` | Uspešno. |
| `1` | Ugotovitve preverjanja, vključno z neuspešnim poročilom o preverjanju. |
| `2` | Delni neuspeh prevajanja, potem ko so bile druge datoteke obdelane. |
| `3` | Neveljavna konfiguracija ali poti oziroma manjkajoča zahtevana nastavitev ponudnika. |
| `4` | Usodna napaka pri izvajanju. |

Uspešne nespremenjene datoteke se preskočijo na podlagi zgoščenih vrednosti vira, zato se
prekinjeno izvajanje nadaljuje na ravni datoteke. Neuspešne datoteke se znova poskusijo ob
naslednjem zagonu. Shranjeno nadaljevanje na ravni blokov trenutno ni na voljo.

Prevajanje Markdowna pred klici modela zaščiti ograjene, zamaknjene in vrstične odseke kode.
Zaščiti tudi HTTP(S) URL-je, cilje fragmentov GitHub in cilje povezav v Markdownu
ter cilje slik `href`/`src` in atribute HTML. Berljive
oznake in besedilo ostanejo na voljo za prevajanje. Imena okoljskih spremenljivk
ukaze, poti, imena izdelkov in programske identifikatorje ohranite v odsekih kode
ali dodajte izrecna pravila za ohranjanje z `--context-file`.

## Okolje

Če ukaz zahteva poverilnice ponudnika, konfigurirajte enega od teh naborov ponudnikov. `translate --dry-run` in `co-op-review` ne zahtevajo poverilnic ponudnika:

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

Slike privzeto uporablja [GPT-6.1 Terra v Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Če želite namesto tega uporabiti ločen OCR, konfigurirajte Document Intelligence Read, kot sledi.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

## Postavitev izhoda

Besedilni prevodi se zapišejo v:

```text
translations/<language-code>/<original-path>
```

Izhod prevedenih slik se zapiše v:

```text
translated_images/<language-code>/<original-path>
```

Na primer, prevajanje `README.md` in `docs/setup.md` v korejščino ustvari:

```text
translations/ko/README.md
translations/ko/docs/setup.md
```

## Primeri ukazne vrstice za kopiranje in lepljenje

Prevedite Markdown v tri jezike:

```bash
translate -l "ko ja fr" -md
```

Prevedite samo zvezke:

```bash
translate -l "zh-CN" -nb
```

Prevedite samo slike:

```bash
translate -l "pt-BR" -img
```

Predoglejte si prevod Markdowna, ne da bi zapisali datoteke:

```bash
translate -l "de es" -md --dry-run
```

Popravite prevode Markdowna z nizko stopnjo zaupanja:

```bash
evaluate -l "ko" -c 0.8
translate -l "ko" --fix -c 0.8 -md
```

Zaženite prevajanje Markdowna, primerno za CI:

```bash
translate -l "ko ja" -md -y -s
```

Preglejte prevedeni izhod:

```bash
co-op-review -l "ko ja"
```

Predoglejte si selitev povezav:

```bash
migrate-links -l "ko" --dry-run
```
# Referencia CLI

Co-op Translator nainštaluje tieto vstupné body príkazového riadka:

- `translate`
- `evaluate`
- `migrate-links`
- `co-op-review`
- `co-op-translator-mcp`

Príkazy `translate`, `evaluate`, `migrate-links`, a `co-op-review` sa vykonávajú cez `co_op_translator.__main__`, ktorý vyberá implementáciu príkazu na základe názvu spusteného skriptu. Server MCP používa `co_op_translator.mcp.server` priamo.

Ak sa rozhodujete medzi CLI, rozhraním Python API a MCP, začnite výberom [pracovného postupu](workflows.md).

## Výstup konzoly

Interaktívne terminály používajú formátovanie Rich pre hlavičku príkazu, priebeh a súhrny. CI a neinteraktívny výstup sa automaticky prepne na obyčajný text.

Nastavte `CO_OP_TRANSLATOR_OUTPUT_STYLE=plain` na vynútenie obyčajného výstupu alebo `CO_OP_TRANSLATOR_OUTPUT_STYLE=rich` na vynútenie výstupu Rich. Nastavte `CO_OP_TRANSLATOR_NO_PROGRESS=1` na zachovanie súhrnov pri potlačení živých indikátorov priebehu.

Použite `translate --json-events progress.ndjson` keď iný systém potrebuje
strojovo čitateľný priebeh. CLI naďalej zobrazuje výstup pre ľudí, zatiaľ čo
súbor NDJSON dostáva verzované `co-op.translation.event.v1` udalosti s
stabilnými poľami, ako sú `type`, `stage_key`, `completed`, `total`a
`current_path`.

## Prvé spustenie CLI

Začnite tu, ak používate Co-op Translator z terminálu:

1. Nakonfigurujte poskytovateľa LLM podľa pokynov v časti [Konfigurácia](configuration.md).
2. Vyberte typ obsahu, ktorý chcete preložiť.
3. Najprv spustite cielený príkaz, napríklad preklad iba súborov Markdown.
4. Použite `--dry-run` pred rozsiahlymi zmenami v úložisku.
5. Použite `co-op-review` po preklade na kontrolu štruktúry a aktuálnosti.

| Cieľ | Príkaz, ktorým začať |
| --- | --- |
| Preklad dokumentov Markdown | `translate -l "ko" -md` |
| Preklad poznámkových blokov | `translate -l "ko" -nb` |
| Preklad textu v obrázkoch | `translate -l "ko" -img` |
| Náhľad zmien bez zápisu súborov | `translate -l "ko" -md --dry-run` |
| Kontrola existujúcich prekladov | `co-op-review -l "ko"` |
| Aktualizácia odkazov v poznámkových blokoch a Markdown | `migrate-links -l "ko" --dry-run` |
| Sprístupnenie nástrojov klientovi MCP | Nakonfigurujte [Server MCP](mcp.md) namiesto priameho spúšťania príkazov CLI. |

## preklad

Prekladajte súbory Markdown, poznámkové bloky a text v obrázkoch do jedného alebo viacerých cieľových jazykov.

```bash
translate -l "ko ja fr"
```

### Bežné príklady

Preklad iba súborov Markdown:

```bash
translate -l "de" -md
```

Preklad iba poznámkových blokov:

```bash
translate -l "zh-CN" -nb
```

Zapíšte preklady dokumentácie do `docs/i18n/<lang>/`:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md
```

`--source` je aliasom pre `--root-dir`, a `--output` je aliasom pre
`--translations-dir`. Výstupná cesta, ktorá sa už nachádza v zdrojovom adresári, napríklad
`--source docs --output docs/i18n`, sa rozpozná správne a automaticky
vylúči z vyhľadávania zdrojov. Rovnaký model ciest sa používa pri preklade,
kontrole a migrácii odkazov. Výstup obrázkov zostáva v
`<source>/translated_images/`. Bez `--output`sa textový výstup predvolene zapisuje do
`<source>/translations/`.

Obmedzte vyhľadávanie a zadajte projektovú terminológiu zo súboru UTF-8 s kontextom:

```bash
translate --source docs --output docs/i18n -l "ko" -md \
  --include "guides/**/*.md" --exclude "archive/**" \
  --context-file translation-context.md --non-interactive
```

Kontext sa vkladá po povinných pravidlách ochrany Markdown v Co-op Translator,
takže nemôže vypnúť zachovanie kódu ani cieľov odkazov.

Preklad súborov Markdown a obrázkov:

```bash
translate -l "pt-BR" -md -img
```

Aktualizácia existujúcich prekladov ich odstránením a opätovným vytvorením:

```bash
translate -l "ko" -u
```

Spustenie bez interaktívnych výziev:

```bash
translate -l "ko ja" -md -y
```

Uloženie protokolov:

```bash
translate -l "ko" -s
```

Zápis štruktúrovaných udalostí priebehu:

```bash
translate -l "ko ja" -md --json-events progress.ndjson
```

Vytvorenie plánu pred rozsiahlym spustením:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md \
  --include "**/*.md" --dry-run --plan-json plan.json
```

Počas `--dry-run`, `--plan-json` je jediným požadovaným výstupným súborom, ktorý sa
zapisuje. Prihlasovacie údaje poskytovateľa nie sú potrebné.

### Súbežnosť textového prekladu

Použite `--concurrency` na súbežné spracovanie viacerých dvojíc jazykov pre textové súbory/:

```bash
translate -l "ko ja fr" -md -nb --concurrency 4
```

Predvolená hodnota je `1`, ktorá zachováva postupné vykonávanie. Hodnota musí byť kladné celé
číslo. Limit sa uplatňuje v rámci každej textovej fázy na nové a zastarané preklady súborov Markdown
a poznámkových blokov, opakované pokusy o formátovanie, `--fix`a jazyky určené iba pre README.
Časti a bunky poznámkových blokov v súbore si zachovávajú existujúce poradie spracovania.
Súbežnosť prekladu obrázkov sa nemení.

Vyberte hodnotu, ktorá zodpovedá limitom požiadaviek a tokenov vášho poskytovateľa; znížte ju, ak
poskytovateľ obmedzuje požiadavky. Toto nastavenie obmedzuje počet aktívnych úloh/prekladu súborov a jazykov,
nie počet požiadaviek za minútu. `--dry-run` zostáva lokálnym odhadom a nespúšťa žiadne
pracovníky prekladu.

### Možnosti

| Možnosť | Povinné | Opis |
| --- | --- | --- |
| `-l`, `--language-codes` | Áno | Jazykové kódy oddelené medzerami, napríklad `"es fr de"`, alebo `"all"`. |
| `-r`, `--root-dir`, `--source` | Nie | Koreňový zdrojový adresár. Predvolene aktuálny adresár. |
| `--translations-dir`, `--output` | Nie | Výstupný adresár pre Markdown a poznámkové bloky. Relatívne cesty sa vyhodnocujú vzhľadom na zdrojový adresár, pokiaľ už neobsahujú jeho prefix; predvolene `translations`. |
| `--include` | Nie | Zahrnúť zdrojové cesty zodpovedajúce tomuto vzoru glob. Zadajte opakovane pre viacero vzorov. |
| `--exclude` | Nie | Vylúčiť zdrojové cesty zodpovedajúce tomuto vzoru glob. Zadajte opakovane pre viacero vzorov. |
| `--context-file` | Nie | Pokyny k terminológii a štýlu v UTF-8, ktoré sa použijú po povinných pravidlách zachovania syntaxe. |
| `--concurrency` | Nie | Maximálny počet súbežných prekladov textových súborov/a jazykov. Kladné celé číslo; predvolená hodnota je `1`. |
| `-u`, `--update` | Nie | Odstrániť existujúce preklady vybratých jazykov a znova ich vytvoriť. |
| `-img`, `--images` | Nie | Prekladať iba obrazové súbory. |
| `-md`, `--markdown` | Nie | Prekladať iba súbory Markdown. |
| `-nb`, `--notebook` | Nie | Prekladať iba súbory poznámkových blokov Jupyter. |
| `-d`, `--debug` | Nie | Zapnúť ladenie v konzole. |
| `-s`, `--save-logs` | Nie | Uložiť protokoly úrovne DEBUG do `<root-dir>/logs/`. |
| `--json-events` | Nie | Zapisovať strojovo čitateľné udalosti priebehu prekladu vo formáte NDJSON. |
| `--plan-json` | Nie | Zapísať verzovaný plán prekladu vo formáte JSON. Táto možnosť zostáva zapnutá počas `--dry-run`. |
| `-x`, `--fix` | Nie | Znova preložiť súbory Markdown s nízkou mierou istoty na základe predchádzajúcich výsledkov hodnotenia. |
| `-c`, `--min-confidence` | Nie | Prah miery istoty pre `--fix`. Predvolená hodnota je `0.7`. |
| `--add-disclaimer`, `--no-disclaimer` | Nie | Pridať alebo potlačiť upozornenia o strojovom preklade. V CLI sú predvolene zapnuté. |
| `-f`, `--fast` | Nie | Zastaraný rýchly režim prekladu obrázkov. |
| `-y`, `--yes`, `--non-interactive` | Nie | Automaticky potvrdiť výzvy; užitočné v CI a pri spúšťaní agentmi. |
| `--repo-url` | Nie | Adresa URL úložiska použitá v upozornení na čiastočné prevzatie v tabuľke jazykov README. |
| `--migrate-language-folders` | Nie | Premenovať priečinky so staršími aliasmi, napríklad `cn` alebo `tw`, na priečinky s kanonickými kódmi BCP 47. |
| `--dry-run` | Nie | Zobraziť náhľad migrácie jazykových priečinkov a odhadov prekladu bez zápisu súborov. |

Ak nie je zadaný príznak typu, `translate` spracuje súbory Markdown, poznámkové bloky a obrázky. Predvoleným nástrojom na preklad obrázkov je GPT-6.1 Terra v Azure OpenAI. [Nakonfigurujte Terra alebo vyberte samostatný OCR](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

## vyhodnotenie

Vyhodnotiť kvalitu preloženého Markdownu pre jeden jazyk.

!!! upozornenie „Experimentálne“
    `evaluate` je experimentálna funkcia. Môže používať kontroly kvality založené na pravidlách aj na LLM, zapisuje výsledky hodnotenia do metadát prekladu a jej model skórovania a správanie metadát sa môžu zmeniť.

```bash
evaluate -l "ko"
```

### Bežné príklady

Použitie prísnejšieho prahu nízkej miery istoty:

```bash
evaluate -l "es" -c 0.8
```

Spustenie iba kontrol založených na pravidlách:

```bash
evaluate -l "fr" -f
```

Spustenie iba kontrol založených na LLM:

```bash
evaluate -l "ja" -D
```

### Možnosti

| Možnosť | Povinné | Opis |
| --- | --- | --- |
| `-l`, `--language-code` | Áno | Jediný jazykový kód na vyhodnotenie. Kódy aliasov sa normalizujú. |
| `-r`, `--root-dir` | Nie | Koreňový adresár projektu. Predvolene aktuálny adresár. |
| `-c`, `--min-confidence` | Nie | Prah používaný pri uvádzaní prekladov s nízkou mierou istoty. Predvolená hodnota je `0.7`. |
| `-d`, `--debug` | Nie | Zapnúť ladenie. |
| `-s`, `--save-logs` | Nie | Uložiť protokoly úrovne DEBUG do `<root-dir>/logs/`. |
| `-f`, `--fast` | Nie | Iba vyhodnocovanie založené na pravidlách. |
| `-D`, `--deep` | Nie | Iba vyhodnocovanie založené na LLM. |

Predvolene `evaluate` používa vyhodnocovanie založené na pravidlách aj na LLM. Výsledky sa zapisujú do metadát prekladu a sumarizujú v konzole.

## co-op-review

Spustiť deterministické kontroly údržby prekladov bez prihlasovacích údajov API.

!!! poznámka „Beta“
    `co-op-review` je beta príkazom na deterministickú kontrolu. Nevolá poskytovateľov modelov ani nezapisuje súbory, no jeho kontroly a schéma výstupu problémov sa môžu vyvíjať.

```bash
co-op-review -l "ko"
```

### Bežné príklady

Skontrolovať kórejské a japonské preklady z aktuálneho adresára:

```bash
co-op-review -l "ko ja"
```

Skontrolovať konkrétny koreňový adresár projektu:

```bash
co-op-review -l "fr" -r ./my-course
```

Skontrolovať iba súbor README po preklade samotného súboru README:

```bash
translate -l "ko" --readme-only -y
co-op-review -l "ko" --readme-only --format github
```

`--readme-only` ignoruje ostatné dokumenty a vnorené súbory README. Zlyhá, ak v koreňovom adresári chýba
`README.md` . V kombinácii s `--changed-from`skontroluje iba súbor README
vtedy, keď sa zmenil tento zdrojový súbor. Preklad iba súboru README ponechá zdrojový súbor README
nezmenený vrátane všetkých značiek zdieľaných častí.

Skontrolovať iba zdrojové súbory zmenené oproti základnej referencii:

```bash
co-op-review -l "ko" --changed-from origin/main
```

Vypísať výstup vo formáte Markdown kompatibilnom s GitHubom pre súhrny CI:

```bash
co-op-review -l "ko ja" --changed-from origin/main --format github
```

Vygenerovať verzovanú správu o overení vo formáte JSON:

```bash
co-op-review --source docs --output docs/i18n -l "ko" --format json
```

### Možnosti

| Možnosť | Povinné | Opis |
| --- | --- | --- |
| `-l`, `--language-code` | Nie | Jazykový kód na kontrolu. Možno ho zadať viackrát alebo ako hodnotu oddelenú medzerami. Predvolene sa použijú všetky nájdené jazyky prekladov. |
| `-r`, `--root-dir`, `--source` | Nie | Koreňový zdrojový adresár. Predvolene aktuálny adresár. |
| `--translations-dir`, `--output` | Nie | Výstupný adresár pre preklady. Predvolene `translations` v zdrojovom adresári. |
| `--include` | Nie | Zahrnúť zdrojové cesty zodpovedajúce tomuto vzoru glob. Zadajte opakovane pre viacero vzorov. |
| `--exclude` | Nie | Vylúčiť zdrojové cesty zodpovedajúce tomuto vzoru glob. Zadajte opakovane pre viacero vzorov. |
| `--changed-from` | Nie | Referencia Git použitá na obmedzenie kontroly na zmenené zdrojové súbory. |
| `--readme-only` | Nie | Skontrolovať iba koreňový `README.md` preklad. |
| `--format` | Nie | Výstupný formát: `text`, `github`, alebo `json`. Predvolená hodnota je `text`. |

`co-op-review` kontroluje chýbajúce alebo zastarané preklady, štruktúru Markdownu a poznámkových blokov,
chránené literály kódu, lokálne odkazy, chýbajúce alebo duplicitné textové
bloky a podozrivé nezmenené anglické pasáže. Kontroly úplnosti a nepreložených
textov sú deterministické heuristiky; identifikujú podozrivý výstup, ale
nedokazujú jazykovú kvalitu. Chýbajúce odkazy a podozrivé pasáže sú predvolene upozornenia; štrukturálne problémy, zastaraný obsah, chýbajúce bloky
a problémy s chránenými literálmi spôsobia zlyhanie príkazu.
príkaz zlyhá.

## co-op-translator-mcp

Spustiť server MCP Co-op Translator pre agentov, editory a klientov kompatibilných s MCP.

```bash
co-op-translator-mcp
```

Predvolený prenos je `stdio`. Pozrite si príručku [Server MCP](mcp.md) s informáciami o konfigurácii klienta, nástrojoch, zdrojoch a bezpečnostných upozorneniach.

### Možnosti

| Možnosť | Povinné | Opis |
| --- | --- | --- |
| `--transport` | Nie | Prenos MCP: `stdio`, `streamable-http`, alebo `sse`. Predvolené nastavenie je `stdio`. |

## migrate-links

Opätovne spracuje preložené súbory Markdown a aktualizuje odkazy v notebookoch tak, aby v prípade dostupnosti odkazovali na preložené notebooky.

```bash
migrate-links -l "ko ja"
```

### Bežné príklady

Zobraziť ukážku aktualizácií odkazov:

```bash
migrate-links -l "ko" --dry-run
```

Spracovať všetky podporované jazyky bez potvrdenia:

```bash
migrate-links -l "all" -y
```

Prepísať odkazy iba v prípade, že existujú preložené notebooky:

```bash
migrate-links -l "ko" --no-fallback-to-original
```

### Možnosti

| Možnosť | Povinné | Popis |
| --- | --- | --- |
| `-l`, `--language-codes` | Áno | Jazykové kódy oddelené medzerami alebo `"all"`. |
| `-r`, `--root-dir`, `--source` | Nie | Koreňový adresár zdroja. Predvolene je to aktuálny adresár. |
| `--translations-dir`, `--output` | Nie | Výstupný adresár prekladov. Predvolene je to `translations` v zdrojovom adresári. |
| `--include` | Nie | Zahrnúť zdrojové cesty zodpovedajúce tomuto glob vzoru. Pre viacero vzorov zadajte možnosť opakovane. |
| `--exclude` | Nie | Vylúčiť zdrojové cesty zodpovedajúce tomuto glob vzoru. Pre viacero vzorov zadajte možnosť opakovane. |
| `--image-dir` | Nie | Adresár preložených obrázkov relatívny ku koreňovému adresáru. Predvolene je to `translated_images`. |
| `--dry-run` | Nie | Zobraziť súbory, ktoré by sa zmenili, bez zapisovania aktualizácií. |
| `--fallback-to-original`, `--no-fallback-to-original` | Nie | Ak preložené notebooky chýbajú, použiť odkazy na pôvodné notebooky. Predvolene zapnuté. |
| `-d`, `--debug` | Nie | Zapnúť zaznamenávanie ladenia. |
| `-s`, `--save-logs` | Nie | Ukladať záznamy úrovne DEBUG do `<root-dir>/logs/`. |
| `-y`, `--yes`, `--non-interactive` | Nie | Automaticky potvrdzovať výzvy pri spracovaní všetkých jazykov. |

## Strojovo čitateľné schémy

Všetky názvy schém sú verzované. V rámci jednej
verzie možno pridávať polia; konzumenti by mali ignorovať polia, ktoré nepoznajú.

- `co-op.translation.plan.v1` obsahuje `source`, `output`, `include`,
  `exclude`, `languages`, `new_files`, `outdated_files`, `current_files`,
  `estimated_words`, `estimated_tokens`, a `api_required`. Každá položka súboru
  obsahuje `file` a `language`. Plány API s viacerými koreňovými adresármi obaľujú jednotlivé plány do
  `plans`.
- `co-op.translation.event.v1` obsahuje jeden objekt JSON na každý riadok NDJSON. Každá udalosť
  obsahuje `schema`, `type`, `run_id`, a `timestamp`. V závislosti od `type`, môže
  zahŕňať `file`, `language`, `block`, `attempt`, priebeh jednotlivých fáz, počet tokenov
  a odhady počtu slov alebo konečné `translated` a `failed` počty. Udalosti nikdy
  neobsahujú prihlasovacie údaje, tajné údaje poskytovateľa, výzvy ani obsah preložených
  dokumentov.
- `co-op.translation.verification.v1` obsahuje vyriešený koreňový adresár, zdrojové súbory,
  jazyky, stav, počty problémov, logické hodnoty overenia a záznamy o problémoch.
  Logické hodnoty overenia sa týkajú aktuálnosti zdroja, štruktúry Markdown,
  heuristík úplnosti, chránených doslovných reťazcov a odkazov.

## Ukončovacie kódy

Príkazy určené na automatizáciu používajú tieto ukončovacie kódy procesu:

| Kód | Význam |
| ---: | --- |
| `0` | Úspech. |
| `1` | Zistenia validácie vrátane neúspešného overenia. |
| `2` | Čiastočné zlyhanie prekladu po dokončení ostatných súborov. |
| `3` | Neplatná konfigurácia alebo cesty, prípadne chýbajúce povinné nastavenie poskytovateľa. |
| `4` | Fatálne zlyhanie vykonávania. |

Úspešné nezmenené súbory sa preskakujú na základe hashov zdroja, takže
prerušené spustenie možno obnoviť na úrovni súborov. Neúspešné súbory sa pri
ďalšom spustení spracujú znova. Ukladanie stavu na obnovenie na úrovni blokov momentálne nie je dostupné.

Preklad Markdown chráni ohraničený, odsadený a vložený kód pred volaniami
modelu. Chráni tiež adresy(HTTPS) URL, ciele fragmentov GitHubu, ciele odkazov Markdown
a obrázkových odkazov, ako aj `href`/`src` atribúty HTML. Textové
označenia a próza zostávajú dostupné na preklad. Názvy premenných prostredia
a programovacie identifikátory ponechajte v úsekoch kódu
alebo pridajte výslovné pravidlá na zachovanie pomocou `--context-file`.

## Prostredie

Ak príkaz vyžaduje prihlasovacie údaje poskytovateľa, nakonfigurujte jednu z týchto skupín nastavení poskytovateľa. `translate --dry-run` a `co-op-review` nevyžadujú prihlasovacie údaje poskytovateľa:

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

Predvolene sa obrázky spracúvajú pomocou [GPT-6.1 Terra v Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Ak chcete namiesto toho použiť samostatné OCR, nakonfigurujte službu Document Intelligence Read takto.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

## Rozloženie výstupu

Textové preklady sa zapisujú do:

```text
translations/<language-code>/<original-path>
```

Výstup preložených obrázkov sa zapisuje do:

```text
translated_images/<language-code>/<original-path>
```

Napríklad preklad `README.md` a `docs/setup.md` do kórejčiny vytvorí:

```text
translations/ko/README.md
translations/ko/docs/setup.md
```

## Príklady príkazov CLI na kopírovanie a vkladanie

Preložiť Markdown do troch jazykov:

```bash
translate -l "ko ja fr" -md
```

Preložiť iba notebooky:

```bash
translate -l "zh-CN" -nb
```

Preložiť iba obrázky:

```bash
translate -l "pt-BR" -img
```

Zobraziť ukážku prekladu Markdown bez zapisovania súborov:

```bash
translate -l "de es" -md --dry-run
```

Opraviť preklady Markdown s nízkou mierou istoty:

```bash
evaluate -l "ko" -c 0.8
translate -l "ko" --fix -c 0.8 -md
```

Spustiť preklad Markdown vhodný pre CI:

```bash
translate -l "ko ja" -md -y -s
```

Skontrolovať preložený výstup:

```bash
co-op-review -l "ko ja"
```

Zobraziť ukážku migrácie odkazov:

```bash
migrate-links -l "ko" --dry-run
```
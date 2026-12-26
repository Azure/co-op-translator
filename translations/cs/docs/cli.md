# Referenční příručka CLI

Co-op Translator instaluje tyto vstupní body příkazového řádku:

- `translate`
- `evaluate`
- `migrate-links`
- `co-op-review`
- `co-op-translator-mcp`

Příkazy `translate`, `evaluate`, `migrate-links`a `co-op-review` jsou spouštěny prostřednictvím `co_op_translator.__main__`, který vybírá implementaci příkazu podle názvu vyvolaného skriptu. Server MCP používá `co_op_translator.mcp.server` přímo.

Pokud se rozhodujete mezi CLI, Python API a MCP, začněte částí [Výběr pracovního postupu](workflows.md).

## Výstup konzole

Interaktivní terminály používají formátování Rich pro záhlaví příkazu, průběh a souhrny. V CI a při neinteraktivním výstupu se automaticky přejde na prostý text.

Nastavte `CO_OP_TRANSLATOR_OUTPUT_STYLE=plain` pro vynucení prostého výstupu, nebo `CO_OP_TRANSLATOR_OUTPUT_STYLE=rich` pro vynucení výstupu Rich. Nastavte `CO_OP_TRANSLATOR_NO_PROGRESS=1` pro zachování souhrnů při potlačení průběžných indikátorů průběhu.

Použijte `translate --json-events progress.ndjson` pokud jiný systém potřebuje
strojově čitelný průběh. CLI nadále vykresluje výstup určený lidem, zatímco
soubor NDJSON přijímá verzované `co-op.translation.event.v1` události s
stabilními poli, jako jsou `type`, `stage_key`, `completed`, `total`a
`current_path`.

## První spuštění CLI

Začněte zde, pokud používáte Co-op Translator z terminálu:

1. Nakonfigurujte poskytovatele LLM podle pokynů v části [Konfigurace](configuration.md).
2. Vyberte typ obsahu, který chcete přeložit.
3. Nejprve spusťte cílený příkaz, například překlad pouze Markdownu.
4. Použijte `--dry-run` před rozsáhlými změnami v úložišti.
5. Použijte `co-op-review` po překladu ke kontrole struktury a aktuálnosti.

| Cíl | Příkaz, kterým začít |
| --- | --- |
| Přeložit dokumenty Markdown | `translate -l "ko" -md` |
| Přeložit notebooky | `translate -l "ko" -nb` |
| Přeložit text v obrázcích | `translate -l "ko" -img` |
| Zobrazit náhled změn bez zápisu souborů | `translate -l "ko" -md --dry-run` |
| Zkontrolovat existující překlady | `co-op-review -l "ko"` |
| Aktualizovat odkazy v noteboocích a Markdownu | `migrate-links -l "ko" --dry-run` |
| Zpřístupnit nástroje klientovi MCP | Nakonfigurujte [Server MCP](mcp.md) místo přímého spouštění příkazů CLI. |

## translate

Přeložte soubory Markdown, notebooky a text v obrázcích do jednoho nebo více cílových jazyků.

```bash
translate -l "ko ja fr"
```

### Běžné příklady

Přeložit pouze Markdown:

```bash
translate -l "de" -md
```

Přeložit pouze notebooky:

```bash
translate -l "zh-CN" -nb
```

Zapsat překlady dokumentace do `docs/i18n/<lang>/`:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md
```

`--source` je alias pro `--root-dir`a `--output` je alias pro
`--translations-dir`. Výstupní cesta, která se již nachází pod zdrojovou cestou, například
`--source docs --output docs/i18n`, se správně vyhodnotí a automaticky
vyloučí z vyhledávání zdrojů. Stejný model cest se používá při překladu,
kontrole a migraci odkazů. Výstup obrázků zůstává pod
`<source>/translated_images/`. Bez `--output`se textový výstup ve výchozím nastavení zapisuje do
`<source>/translations/`.

Omezte vyhledávání a zadejte projektovou terminologii ze souboru kontextu UTF-8:

```bash
translate --source docs --output docs/i18n -l "ko" -md \
  --include "guides/**/*.md" --exclude "archive/**" \
  --context-file translation-context.md --non-interactive
```

Kontext se vkládá po povinných pravidlech Co-op Translatoru pro ochranu Markdownu,
takže nemůže vypnout zachování kódu ani cílů odkazů.

Přeložit Markdown a obrázky:

```bash
translate -l "pt-BR" -md -img
```

Aktualizovat existující překlady jejich odstraněním a opětovným vytvořením:

```bash
translate -l "ko" -u
```

Spustit bez interaktivních výzev:

```bash
translate -l "ko ja" -md -y
```

Ukládat protokoly:

```bash
translate -l "ko" -s
```

Zapisovat strukturované události průběhu:

```bash
translate -l "ko ja" -md --json-events progress.ndjson
```

Před rozsáhlým spuštěním vytvořit plán:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md \
  --include "**/*.md" --dry-run --plan-json plan.json
```

Během `--dry-run`, `--plan-json` je jediným požadovaným výstupním souborem, který se
zapíše. Přihlašovací údaje poskytovatele nejsou potřeba.

### Souběžnost textového překladu

Použijte `--concurrency` ke zpracování více dvojic textových souborů a/jazyků současně:

```bash
translate -l "ko ja fr" -md -nb --concurrency 4
```

Výchozí hodnota je `1`, což zachovává sekvenční provádění. Hodnota musí být kladné
celé číslo. Limit se vztahuje na nové a zastaralé překlady Markdownu
a notebooků, opakované pokusy o formátování `--fix`a jazyky zpracovávané pouze v README v každé textové fázi.
Bloky a buňky notebooku v rámci souboru zachovávají stávající pořadí zpracování.
Souběžnost překladu obrázků se nemění.

Zvolte hodnotu odpovídající limitům požadavků a tokenů vašeho poskytovatele; snižte ji, pokud
poskytovatel omezuje požadavky. Toto nastavení omezuje počet aktivních úloh/soubor–jazyk,
nikoli počet požadavků za minutu. `--dry-run` zůstává místním odhadem a nespouští žádné
pracovní procesy překladu.

### Možnosti

| Možnost | Povinné | Popis |
| --- | --- | --- |
| `-l`, `--language-codes` | Ano | Kódy jazyků oddělené mezerami, například `"es fr de"`, nebo `"all"`. |
| `-r`, `--root-dir`, `--source` | Ne | Kořenový adresář zdrojů. Výchozí hodnota je aktuální adresář. |
| `--translations-dir`, `--output` | Ne | Výstupní adresář Markdownu a notebooků. Relativní cesty se vyhodnocují pod zdrojovým adresářem, pokud již neobsahují jeho prefix; výchozí hodnota je `translations`. |
| `--include` | Ne | Zahrnout zdrojové cesty odpovídající tomuto globu. Pro více vzorů zadejte možnost opakovaně. |
| `--exclude` | Ne | Vyloučit zdrojové cesty odpovídající tomuto globu. Pro více vzorů zadejte možnost opakovaně. |
| `--context-file` | Ne | Terminologie a stylistické pokyny v UTF-8, použité po povinných pravidlech zachování syntaxe. |
| `--concurrency` | Ne | Maximální počet současně zpracovávaných textových souborů/překladů jazyků. Kladné celé číslo; výchozí hodnota je `1`. |
| `-u`, `--update` | Ne | Odstranit existující překlady vybraných jazyků a znovu je vytvořit. |
| `-img`, `--images` | Ne | Překládat pouze obrazové soubory. |
| `-md`, `--markdown` | Ne | Překládat pouze soubory Markdown. |
| `-nb`, `--notebook` | Ne | Překládat pouze soubory notebooků Jupyter. |
| `-d`, `--debug` | Ne | Zapnout ladicí protokolování v konzoli. |
| `-s`, `--save-logs` | Ne | Ukládat protokoly úrovně DEBUG do `<root-dir>/logs/`. |
| `--json-events` | Ne | Zapisovat strojově čitelné události průběhu překladu ve formátu NDJSON. |
| `--plan-json` | Ne | Zapsat verzovaný plán překladu ve formátu JSON. Tato možnost zůstává zapnutá během `--dry-run`. |
| `-x`, `--fix` | Ne | Znovu překládat soubory Markdown s nízkou mírou jistoty na základě předchozích výsledků vyhodnocení. |
| `-c`, `--min-confidence` | Ne | Práh jistoty pro `--fix`. Výchozí hodnota je `0.7`. |
| `--add-disclaimer`, `--no-disclaimer` | Ne | Přidat nebo potlačit upozornění na strojový překlad. V CLI je ve výchozím nastavení zapnuté. |
| `-f`, `--fast` | Ne | Zastaralý rychlý režim zpracování obrázků. |
| `-y`, `--yes`, `--non-interactive` | Ne | Automaticky potvrzovat výzvy; užitečné v CI a při spouštění agenty. |
| `--repo-url` | Ne | Adresa URL úložiště použitá v upozornění na řídký checkout tabulky jazyků README. |
| `--migrate-language-folders` | Ne | Přejmenovat starší aliasy složek, například `cn` nebo `tw`, na složky s kanonickými kódy BCP 47. |
| `--dry-run` | Ne | Zobrazit náhled migrace jazykových složek a odhadů překladu bez zápisu souborů. |

Pokud není zadán příznak typu, `translate` zpracuje Markdown, notebooky a obrázky. Pro obrázky se ve výchozím nastavení používá GPT-6.1 Terra v Azure OpenAI. [Nakonfigurujte Terra nebo vyberte samostatné OCR](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

## evaluate

Vyhodnotit kvalitu přeloženého Markdownu pro jeden jazyk.

!!! varování "Experimentální"
    `evaluate` je experimentální. Může používat kontroly kvality založené na pravidlech i na LLM, zapisuje výsledky vyhodnocení do metadat překladu a jeho model hodnocení i chování metadat se mohou změnit.

```bash
evaluate -l "ko"
```

### Běžné příklady

Použít přísnější práh nízké míry jistoty:

```bash
evaluate -l "es" -c 0.8
```

Spustit pouze kontroly založené na pravidlech:

```bash
evaluate -l "fr" -f
```

Spustit pouze kontroly založené na LLM:

```bash
evaluate -l "ja" -D
```

### Možnosti

| Možnost | Povinné | Popis |
| --- | --- | --- |
| `-l`, `--language-code` | Ano | Jednotlivý kód jazyka k vyhodnocení. Kódy aliasů se normalizují. |
| `-r`, `--root-dir` | Ne | Kořenový adresář projektu. Výchozí hodnota je aktuální adresář. |
| `-c`, `--min-confidence` | Ne | Práh používaný při výpisu překladů s nízkou mírou jistoty. Výchozí hodnota je `0.7`. |
| `-d`, `--debug` | Ne | Zapnout ladicí protokolování. |
| `-s`, `--save-logs` | Ne | Ukládat protokoly úrovně DEBUG do `<root-dir>/logs/`. |
| `-f`, `--fast` | Ne | Pouze vyhodnocení založené na pravidlech. |
| `-D`, `--deep` | Ne | Pouze vyhodnocení založené na LLM. |

Ve výchozím nastavení `evaluate` používá vyhodnocení založené na pravidlech i na LLM. Výsledky se zapisují do metadat překladu a jejich souhrn se zobrazí v konzoli.

## co-op-review

Spustit deterministické kontroly údržby překladu bez přihlašovacích údajů API.

!!! poznámka "Beta"
    `co-op-review` je beta příkaz pro deterministickou kontrolu. Nevolá poskytovatele modelů ani nezapisuje soubory, jeho kontroly a schéma výstupu problémů se však mohou vyvíjet.

```bash
co-op-review -l "ko"
```

### Běžné příklady

Zkontrolovat korejské a japonské překlady v aktuálním adresáři:

```bash
co-op-review -l "ko ja"
```

Zkontrolovat konkrétní kořenový adresář projektu:

```bash
co-op-review -l "fr" -r ./my-course
```

Zkontrolovat pouze README po překladu pouze souboru README:

```bash
translate -l "ko" --readme-only -y
co-op-review -l "ko" --readme-only --format github
```

`--readme-only` ignoruje ostatní dokumenty i vnořené soubory README. Příkaz selže, pokud v kořenovém adresáři chybí
`README.md` . V kombinaci s `--changed-from`zkontroluje pouze README
v případě, že se změnil zdrojový soubor. Překlad pouze README ponechává zdrojový soubor README
beze změny, včetně případných značek sdílených oddílů.

Zkontrolovat pouze zdrojové soubory změněné oproti základní revizi:

```bash
co-op-review -l "ko" --changed-from origin/main
```

Vypsat výstup ve formátu Markdown s podporou GitHubu pro souhrny CI:

```bash
co-op-review -l "ko ja" --changed-from origin/main --format github
```

Vygenerovat verzovanou zprávu o ověření ve formátu JSON:

```bash
co-op-review --source docs --output docs/i18n -l "ko" --format json
```

### Možnosti

| Možnost | Povinné | Popis |
| --- | --- | --- |
| `-l`, `--language-code` | Ne | Kód jazyka ke kontrole. Lze jej zadat vícekrát nebo jako hodnotu oddělenou mezerami. Ve výchozím nastavení se kontrolují všechny nalezené jazyky překladu. |
| `-r`, `--root-dir`, `--source` | Ne | Kořenový adresář zdrojů. Výchozí hodnota je aktuální adresář. |
| `--translations-dir`, `--output` | Ne | Výstupní adresář překladu. Výchozí hodnota je `translations` pod zdrojovým adresářem. |
| `--include` | Ne | Zahrnout zdrojové cesty odpovídající tomuto globu. Pro více vzorů zadejte možnost opakovaně. |
| `--exclude` | Ne | Vyloučit zdrojové cesty odpovídající tomuto globu. Pro více vzorů zadejte možnost opakovaně. |
| `--changed-from` | Ne | Odkaz Git použitý k omezení kontroly na změněné zdrojové soubory. |
| `--readme-only` | Ne | Kontrolovat pouze kořenový `README.md` překlad. |
| `--format` | Ne | Formát výstupu: `text`, `github`, nebo `json`. Výchozí hodnota je `text`. |

`co-op-review` kontroluje chybějící nebo zastaralé překlady, strukturu Markdownu a notebooků,
chráněné literály kódu, místní odkazy, chybějící či duplicitní textové
bloky a podezřelý nezměněný anglický text. Kontroly úplnosti a nepřeloženého
textu jsou deterministické heuristiky; označují podezřelý výstup, ale
neprokazují jeho jazykovou kvalitu. Chybějící odkazy a podezřelý text jsou ve výchozím nastavení upozornění; strukturální problémy, neaktuálnost, chybějící bloky a problémy s chráněnými literály
jsou ve výchozím nastavení upozornění; strukturální problémy, neaktuálnost, chybějící bloky a problémy s chráněnými literály
způsobí selhání příkazu.

## co-op-translator-mcp

Spustit server Co-op Translator MCP pro agenty, editory a klienty kompatibilní s MCP.

```bash
co-op-translator-mcp
```

Výchozí přenosový protokol je `stdio`. Viz příručka [Server MCP](mcp.md) s pokyny ke konfiguraci klienta, nástrojům, prostředkům a bezpečnostními poznámkami.

### Možnosti

| Možnost | Povinné | Popis |
| --- | --- | --- |
| `--transport` | Ne | Přenos MCP: `stdio`, `streamable-http`, nebo `sse`. Výchozí hodnota je `stdio`. |

## migrate-links

Znovu zpracuje přeložené soubory Markdown a aktualizuje odkazy v noteboocích tak, aby odkazovaly na přeložené notebooky, pokud jsou k dispozici.

```bash
migrate-links -l "ko ja"
```

### Běžné příklady

Náhled aktualizací odkazů:

```bash
migrate-links -l "ko" --dry-run
```

Zpracování všech podporovaných jazyků bez potvrzení:

```bash
migrate-links -l "all" -y
```

Přepsat odkazy pouze v případě, že existují přeložené notebooky:

```bash
migrate-links -l "ko" --no-fallback-to-original
```

### Možnosti

| Možnost | Povinné | Popis |
| --- | --- | --- |
| `-l`, `--language-codes` | Ano | Kódy jazyků oddělené mezerami, nebo `"all"`. |
| `-r`, `--root-dir`, `--source` | Ne | Kořenový adresář zdroje. Výchozí je aktuální adresář. |
| `--translations-dir`, `--output` | Ne | Výstupní adresář překladů. Výchozí je `translations` pod zdrojovým adresářem. |
| `--include` | Ne | Zahrnout cesty ke zdrojům odpovídající tomuto globu. Pro více vzorů použijte tento parametr opakovaně. |
| `--exclude` | Ne | Vyloučit cesty ke zdrojům odpovídající tomuto globu. Pro více vzorů použijte tento parametr opakovaně. |
| `--image-dir` | Ne | Adresář přeložených obrázků relativní ke kořenovému adresáři. Výchozí je `translated_images`. |
| `--dry-run` | Ne | Zobrazit soubory, které by se změnily, aniž by se změny zapsaly. |
| `--fallback-to-original`, `--no-fallback-to-original` | Ne | Pokud přeložené notebooky chybí, použít původní odkazy na notebooky. Ve výchozím nastavení zapnuto. |
| `-d`, `--debug` | Ne | Zapnout protokolování ladicích informací. |
| `-s`, `--save-logs` | Ne | Ukládat protokoly úrovně DEBUG do `<root-dir>/logs/`. |
| `-y`, `--yes`, `--non-interactive` | Ne | Při zpracování všech jazyků automaticky potvrzovat výzvy. |

## Strojově čitelná schémata

Všechny názvy schémat jsou verzované. V rámci
verze mohou být přidána nová pole; příjemci by měli ignorovat pole, která neznají.

- `co-op.translation.plan.v1` obsahuje `source`, `output`, `include`,
  `exclude`, `languages`, `new_files`, `outdated_files`, `current_files`,
  `estimated_words`, `estimated_tokens`, a `api_required`. Každá položka souboru
  obsahuje `file` a `language`. Plány API pro více kořenových adresářů obsahují jednotlivé plány zabalené do
  `plans`.
- `co-op.translation.event.v1` je jeden objekt JSON na každém řádku NDJSON. Každá událost
  obsahuje `schema`, `type`, `run_id`, a `timestamp`. V závislosti na `type`, může
  zahrnovat `file`, `language`, `block`, `attempt`, průběh fáze, počet tokenů
  a odhady počtu slov nebo konečné `translated` a `failed` počty. Události nikdy
  neobsahují přihlašovací údaje, tajné údaje poskytovatele, výzvy ani obsah přeložených dokumentů
  .
- `co-op.translation.verification.v1` obsahuje určený kořenový adresář, zdrojové soubory,
  jazyky, stav, počty problémů, příznaky ověření a záznamy o problémech.
  Příznaky ověření se týkají aktuálnosti zdroje, struktury Markdownu,
  heuristik úplnosti, chráněných doslovných řetězců a odkazů.

## Návratové kódy

Příkazy určené pro automatizaci používají tyto návratové kódy procesu:

| Kód | Význam |
| ---: | --- |
| `0` | Úspěch. |
| `1` | Zjištěné problémy při validaci, včetně neúspěšného ověření. |
| `2` | Částečné selhání překladu poté, co byly dokončeny jiné soubory. |
| `3` | Neplatná konfigurace nebo cesty, případně chybějící požadované nastavení poskytovatele. |
| `4` | Fatální chyba při provádění. |

Úspěšné nezměněné soubory se přeskočí na základě hashů zdroje, takže
lze po přerušení pokračovat od jednotlivých souborů. Neúspěšné soubory se při
dalším spuštění zpracují znovu. Uložený stav umožňující pokračovat na úrovni bloků momentálně není k dispozici.

Překlad Markdownu chrání uzavřené bloky kódu, odsazený kód a vložený kód před
HTTP(S) adresy URL, cíle fragmentů GitHubu,
cíle odkazů a obrázků v Markdownu a `href`/`src` atributy HTML. Čitelná označení
a próza zůstávají k dispozici k překladu. Názvy proměnných prostředí
příkazy, cesty, názvy produktů a programovací identifikátory ponechte v úsecích kódu
nebo přidejte výslovná pravidla pro zachování pomocí `--context-file`.

## Prostředí

Pokud příkaz vyžaduje přihlašovací údaje poskytovatele, nastavte jednu z těchto sad údajů. `translate --dry-run` a `co-op-review` nevyžadují přihlašovací údaje poskytovatele:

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

Obrázky se ve výchozím nastavení zpracovávají pomocí [GPT-6.1 Terra v Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Chcete-li místo toho použít samostatné OCR, nastavte Document Intelligence Read takto.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

## Rozložení výstupu

Textové překlady se zapisují do:

```text
translations/<language-code>/<original-path>
```

Výstup přeložených obrázků se zapisuje do:

```text
translated_images/<language-code>/<original-path>
```

Například překladem `README.md` a `docs/setup.md` do korejštiny vznikne:

```text
translations/ko/README.md
translations/ko/docs/setup.md
```

## Příklady příkazů CLI ke zkopírování

Přeložit Markdown do tří jazyků:

```bash
translate -l "ko ja fr" -md
```

Přeložit pouze notebooky:

```bash
translate -l "zh-CN" -nb
```

Přeložit pouze obrázky:

```bash
translate -l "pt-BR" -img
```

Zobrazit náhled překladu Markdownu bez zápisu souborů:

```bash
translate -l "de es" -md --dry-run
```

Opravit překlady Markdownu s nízkou mírou jistoty:

```bash
evaluate -l "ko" -c 0.8
translate -l "ko" --fix -c 0.8 -md
```

Spustit překlad Markdownu vhodný pro CI:

```bash
translate -l "ko ja" -md -y -s
```

Zkontrolovat přeložený výstup:

```bash
co-op-review -l "ko ja"
```

Zobrazit náhled migrace odkazů:

```bash
migrate-links -l "ko" --dry-run
```
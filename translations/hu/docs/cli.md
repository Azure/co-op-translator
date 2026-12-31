# CLI-referencia

A Co-op Translator a következő parancssori belépési pontokat telepíti:

- `translate`
- `evaluate`
- `migrate-links`
- `co-op-review`
- `co-op-translator-mcp`

A `translate`, `evaluate`, `migrate-links`, valamint a `co-op-review` parancsok a meghívott parancsfájl neve alapján választják ki a parancs megvalósítását. Az MCP-kiszolgáló közvetlenül a `co_op_translator.__main__`modulon keresztül működik, amely a meghívott parancsfájl neve alapján választja ki a parancs megvalósítását. Az MCP-kiszolgáló a `co_op_translator.mcp.server` modult használja közvetlenül.

Ha azt mérlegeled, hogy a CLI-t, a Python API-t vagy az MCP-t használd-e, kezdd ezzel: [Válaszd ki a munkafolyamatot](workflows.md).

## Konzolkimenet

Az interaktív terminálok Rich-formázást használnak a parancs fejlécéhez, a folyamatjelzéshez és az összegzésekhez. A CI és a nem interaktív kimenet automatikusan egyszerű szövegre vált.

Állítsd be a `CO_OP_TRANSLATOR_OUTPUT_STYLE=plain` értékét az egyszerű szöveges kimenet kényszerítéséhez, vagy a `CO_OP_TRANSLATOR_OUTPUT_STYLE=rich` értékét a Rich-kimenet kényszerítéséhez. Állítsd be a `CO_OP_TRANSLATOR_NO_PROGRESS=1` értékét az összegzések megtartásához, miközben elrejted az élő folyamatjelző sávokat.

Használd a `translate --json-events progress.ndjson` beállítást, ha egy másik rendszernek géppel feldolgozható folyamatjelzésre van szüksége. A CLI továbbra is emberi olvasásra szánt kimenetet jelenít meg, míg a
fájl a géppel feldolgozható folyamatjelzést tartalmazza. A CLI továbbra is emberi olvasásra szánt kimenetet jelenít meg, míg a
NDJSON-fájl verziózott `co-op.translation.event.v1` eseményeket kap, amelyek
olyan stabil mezőket tartalmaznak, mint a `type`, `stage_key`, `completed`, `total`, valamint a
`current_path`.

## A CLI első használata

Innen indulj, ha terminálból használod a Co-op Translator programot:

1. Állíts be egy LLM-szolgáltatót a következő leírás szerint: [Konfiguráció](configuration.md).
2. Válaszd ki a fordítani kívánt tartalomtípust.
3. Először futtass egy célzott parancsot, például csak Markdown-fordítást.
4. Használd a `--dry-run` parancsot nagyobb tárhelymódosítások előtt.
5. Használd a `co-op-review` parancsot a fordítás után a szerkezet és az aktualitás ellenőrzéséhez.

| Cél | Kezdésként futtatandó parancs |
| --- | --- |
| Markdown-dokumentumok fordítása | `translate -l "ko" -md` |
| Jegyzetfüzetek fordítása | `translate -l "ko" -nb` |
| Képszövegek fordítása | `translate -l "ko" -img` |
| Módosítások előnézete fájlírás nélkül | `translate -l "ko" -md --dry-run` |
| Meglévő fordítások ellenőrzése | `co-op-review -l "ko"` |
| Jegyzetfüzetek és Markdown-fájlok hivatkozásainak frissítése | `migrate-links -l "ko" --dry-run` |
| Eszközök elérhetővé tétele egy MCP-ügyfél számára | Konfiguráld az [MCP-kiszolgálót](mcp.md) ahelyett, hogy közvetlenül CLI-parancsokat futtatnál. |

## translate

Markdown-fájlok, jegyzetfüzetek és képszövegek fordítása egy vagy több célnyelvre.

```bash
translate -l "ko ja fr"
```

### Gyakori példák

Csak Markdown fordítása:

```bash
translate -l "de" -md
```

Csak jegyzetfüzetek fordítása:

```bash
translate -l "zh-CN" -nb
```

A dokumentáció fordításainak írása ide: `docs/i18n/<lang>/`:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md
```

`--source` a `--root-dir`parancs aliasa, a `--output` pedig a
`--translations-dir`parancs aliasa. A forráskönyvtáron belüli kimeneti útvonal, például a
`--source docs --output docs/i18n`útvonal helyesen lesz feloldva, és automatikusan ki lesz zárva
a források felderítéséből. Ugyanezt az útvonalmodellt használja a fordítás, az
ellenőrzés és a hivatkozások áttelepítése. A képek kimenete a következő alatt marad:
`<source>/translated_images/`. A `--output`nélkül a szöveges kimenet alapértelmezett helye a
`<source>/translations/`.

A felderítés korlátozása és projektterminológia megadása UTF-8-as kontextusfájllal:

```bash
translate --source docs --output docs/i18n -l "ko" -md \
  --include "guides/**/*.md" --exclude "archive/**" \
  --context-file translation-context.md --non-interactive
```

A kontextus a Co-op Translator kötelező Markdown-védelmi
szabályai után kerül beillesztésre, ezért nem tilthatja le a kód vagy a hivatkozási célok megőrzését.

Markdown és képek fordítása:

```bash
translate -l "pt-BR" -md -img
```

Meglévő fordítások frissítése törléssel és újbóli létrehozással:

```bash
translate -l "ko" -u
```

Futtatás interaktív kérdések nélkül:

```bash
translate -l "ko ja" -md -y
```

Naplók mentése:

```bash
translate -l "ko" -s
```

Strukturált folyamatjelzési események írása:

```bash
translate -l "ko ja" -md --json-events progress.ndjson
```

Terv készítése egy nagyobb futtatás előtt:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md \
  --include "**/*.md" --dry-run --plan-json plan.json
```

A `--dry-run`, `--plan-json` parancs által kért egyetlen kimeneti fájl, amely
írásra kerül. A szolgáltatói hitelesítő adatokra nincs szükség.

### Szöveges feldolgozás párhuzamossága

Használd a `--concurrency` beállítást több szöveges fájl/nyelvpárhuzamos feldolgozásához:

```bash
translate -l "ko ja fr" -md -nb --concurrency 4
```

Az alapértelmezett érték `1`, amely megőrzi a szekvenciális végrehajtást. Az értéknek pozitív egész számnak kell lennie. A korlátozás minden szövegfeldolgozási szakaszban az új és az elavult Markdown-
és jegyzetfüzet-fordításokra, valamint a formázási újrapróbálkozásokra
és a csak README-t érintő nyelvekre vonatkozik. `--fix`és a csak README-t érintő nyelvekre.
A fájlon belüli szövegrészek és jegyzetfüzetcellák feldolgozási sorrendje változatlan marad.
A képek fordításának párhuzamossága nem változik.

Válassz a szolgáltató kérés- és tokenkvótáinak megfelelő értéket; csökkentsd, ha
a szolgáltató korlátozza a kéréseket. Ez a beállítás az aktív fájl-/nyelvi feladatok számát korlátozza,
nem a percenkénti kérések számát. `--dry-run` helyi becslés marad, és nem indít
fordítási munkavégzőket.

### Beállítások

| Beállítás | Kötelező | Leírás |
| --- | --- | --- |
| `-l`, `--language-codes` | Igen | Szóközzel elválasztott nyelvkódok, például `"es fr de"`, illetve `"all"`. |
| `-r`, `--root-dir`, `--source` | Nem | Forrásgyökér. Alapértelmezés szerint az aktuális könyvtár. |
| `--translations-dir`, `--output` | Nem | A Markdown- és jegyzetfüzet-fájlok kimeneti könyvtára. A relatív útvonalak a forráskönyvtár alatt oldódnak fel, kivéve, ha már tartalmazzák a forrás előtagját; alapértelmezés szerint a `translations`. |
| `--include` | Nem | A megadott globmintának megfelelő forrásútvonalak bevonása. Több minta esetén ismételd meg. |
| `--exclude` | Nem | A megadott globmintának megfelelő forrásútvonalak kizárása. Több minta esetén ismételd meg. |
| `--context-file` | Nem | UTF-8-as terminológiai és stílusutasítások, amelyeket a kötelező szintaxismegőrzési szabályok után alkalmaz a rendszer. |
| `--concurrency` | Nem | Egyidejűleg feldolgozható szöveges fájlok maximális száma/nyelvenkénti fordítások. Pozitív egész szám; alapértelmezés szerint `1`. |
| `-u`, `--update` | Nem | A kijelölt nyelvek meglévő fordításainak törlése és újbóli létrehozása. |
| `-img`, `--images` | Nem | Csak képfájlok fordítása. |
| `-md`, `--markdown` | Nem | Csak Markdown-fájlok fordítása. |
| `-nb`, `--notebook` | Nem | Csak Jupyter-jegyzetfüzetek fordítása. |
| `-d`, `--debug` | Nem | Hibakeresési naplózás engedélyezése a konzolon. |
| `-s`, `--save-logs` | Nem | DEBUG-szintű naplók mentése ide: `<root-dir>/logs/`. |
| `--json-events` | Nem | A fordítási folyamat géppel feldolgozható eseményeinek írása NDJSON-formátumban. |
| `--plan-json` | Nem | Verziózott JSON-fordítási terv írása. Ez a beállítás a `--dry-run`. |
| `-x`, `--fix` | alatt is engedélyezve marad | Az alacsony konfidenciájú Markdown-fájlok újbóli fordítása a korábbi értékelési eredmények alapján. |
| `-c`, `--min-confidence` | Nem | A `--fix`konfidenciaküszöbe. Alapértelmezett értéke `0.7`. |
| `--add-disclaimer`, `--no-disclaimer` | Nem | Gépi fordításra vonatkozó nyilatkozat hozzáadása vagy elnyomása. Alapértelmezés szerint engedélyezve van a CLI-ben. |
| `-f`, `--fast` | Nem | Elavult gyors képfeldolgozási mód. |
| `-y`, `--yes`, `--non-interactive` | Nem | Kérdések automatikus jóváhagyása; CI- és ügynökfuttatásoknál hasznos. |
| `--repo-url` | Nem | A README nyelvi táblázatának ritka klónozásra vonatkozó tanácsában használt tárhely-URL. |
| `--migrate-language-folders` | Nem | Régi aliasmappák átnevezése, például `cn` vagy `tw`mappáké, a kanonikus BCP 47-mappanévre. |
| `--dry-run` | Nem | A nyelvi mappák áttelepítésének és a fordítási becsléseknek az előnézete fájlírás nélkül. |

Ha nincs megadva típusjelző, a `translate` Markdown-fájlokat, jegyzetfüzeteket és képeket dolgoz fel. A képek alapértelmezett fordítója az Azure OpenAI GPT-6.1 Terra. [Állítsd be a Terrát, vagy válassz külön OCR-megoldást a](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

## evaluate

A lefordított Markdown minőségének értékelése egy nyelven.

!!! figyelmeztetés "Kísérleti"
    `evaluate` kísérleti. Szabályalapú és LLM-alapú minőségellenőrzéseket is használhat, az értékelési eredményeket a fordítási metaadatokba írja, a pontozási modell és a metaadatok kezelése pedig változhat.

```bash
evaluate -l "ko"
```

### Gyakori példák

Szigorúbb alacsony konfidenciájú küszöb használata:

```bash
evaluate -l "es" -c 0.8
```

Csak szabályalapú ellenőrzések futtatása:

```bash
evaluate -l "fr" -f
```

Csak LLM-alapú ellenőrzések futtatása:

```bash
evaluate -l "ja" -D
```

### Beállítások

| Beállítás | Kötelező | Leírás |
| --- | --- | --- |
| `-l`, `--language-code` | Igen | Az értékelendő nyelv egyetlen kódja. Az alias kódok egységesített formára alakulnak. |
| `-r`, `--root-dir` | Nem | Projektgyökér. Alapértelmezés szerint az aktuális könyvtár. |
| `-c`, `--min-confidence` | Nem | Az alacsony konfidenciájú fordítások listázásához használt küszöb. Alapértelmezett értéke `0.7`. |
| `-d`, `--debug` | Nem | Hibakeresési naplózás engedélyezése. |
| `-s`, `--save-logs` | Nem | DEBUG-szintű naplók mentése ide: `<root-dir>/logs/`. |
| `-f`, `--fast` | Nem | Csak szabályalapú értékelés. |
| `-D`, `--deep` | Nem | Csak LLM-alapú értékelés. |

Alapértelmezés szerint a `evaluate` szabályalapú és LLM-alapú értékelést is használ. Az eredmények a fordítási metaadatokba kerülnek, és a konzolon összegzés jelenik meg.

## co-op-review

Determinista fordításkarbantartási ellenőrzések futtatása API-hitelesítő adatok nélkül.

!!! megjegyzés "Béta"
    `co-op-review` béta állapotú, determinisztikus ellenőrző parancs. Nem hív meg modellszolgáltatókat és nem ír fájlokat, de az ellenőrzések és a problémakimenet sémája változhat.

```bash
co-op-review -l "ko"
```

### Gyakori példák

Koreai és japán fordítások ellenőrzése az aktuális könyvtárból:

```bash
co-op-review -l "ko ja"
```

Egy adott projektgyökér ellenőrzése:

```bash
co-op-review -l "fr" -r ./my-course
```

Csak a README ellenőrzése egy kizárólag README-t érintő fordítás után:

```bash
translate -l "ko" --readme-only -y
co-op-review -l "ko" --readme-only --format github
```

`--readme-only` figyelmen kívül hagyja a többi dokumentumot és a beágyazott README-fájlokat. Hibát jelez, ha a gyökérszintű
`README.md` hiányzik. A `--changed-from`beállítással együtt csak akkor ellenőrzi a README-t,
ha a forrásfájl megváltozott. A csak README-t érintő fordítás változatlanul hagyja a forrás-README-t,
beleértve a megosztott szakaszok jelölőit is.

Csak az alaprefhez képest módosult forrásfájlok ellenőrzése:

```bash
co-op-review -l "ko" --changed-from origin/main
```

GitHub Flavored Markdown-kimenet megjelenítése CI-összefoglalókhoz:

```bash
co-op-review -l "ko ja" --changed-from origin/main --format github
```

Verziózott ellenőrzési jelentés kibocsátása JSON-formátumban:

```bash
co-op-review --source docs --output docs/i18n -l "ko" --format json
```

### Beállítások

| Beállítás | Kötelező | Leírás |
| --- | --- | --- |
| `-l`, `--language-code` | Nem | Az ellenőrizendő nyelv kódja. Többször is megadható, vagy szóközzel elválasztott értékként. Alapértelmezés szerint az összes felderített fordítási nyelv. |
| `-r`, `--root-dir`, `--source` | Nem | Forrásgyökér. Alapértelmezés szerint az aktuális könyvtár. |
| `--translations-dir`, `--output` | Nem | A fordítások kimeneti könyvtára. Alapértelmezés szerint a forráskönyvtár alatti `translations` könyvtár. |
| `--include` | Nem | A megadott globmintának megfelelő forrásútvonalak bevonása. Több minta esetén ismételd meg. |
| `--exclude` | Nem | A megadott globmintának megfelelő forrásútvonalak kizárása. Több minta esetén ismételd meg. |
| `--changed-from` | Nem | Az a Git-ref, amellyel az ellenőrzés a módosult forrásfájlokra korlátozható. |
| `--readme-only` | Nem | Csak a gyökérszintű `README.md` fordítás ellenőrzése. |
| `--format` | Nem | Kimeneti formátum: `text`, `github`, illetve `json`. Alapértelmezés szerint `text`. |

`co-op-review` ellenőrzi a hiányzó vagy elavult fordításokat, a Markdown- és jegyzetfüzetek szerkezetét, a védett kódliterálokat, a helyi hivatkozásokat, a hiányzó vagy ismétlődő prózablokkokat, valamint a gyanúsan változatlan angol szövegeket.
szerkezetét, a védett kódliterálokat, a helyi hivatkozásokat, a hiányzó vagy ismétlődő prózablokkokat, valamint a gyanúsan változatlan angol szövegeket.
A teljesség és a le nem fordított próza ellenőrzése determinisztikus heurisztikákon alapul; ezek gyanús kimeneteket azonosítanak,
de nem bizonyítják a nyelvi minőséget. A hiányzó hivatkozások és a gyanús próza alapértelmezés szerint figyelmeztetést adnak; a szerkezeti, aktualitási, hiányzó blokkra vonatkozó és védett literálokkal kapcsolatos problémák
alapértelmezés szerint figyelmeztetések; a szerkezeti, aktualitási, hiányzó blokkra vonatkozó és védett literálokkal kapcsolatos problémák
alapértelmezés szerint figyelmeztetések; a szerkezeti, aktualitási, hiányzó blokkra vonatkozó és védett literálokkal kapcsolatos problémák
sikertelenné teszik a parancsot.

## co-op-translator-mcp

A Co-op Translator MCP-kiszolgálójának futtatása ügynökök, szerkesztők és MCP-kompatibilis kliensek számára.

```bash
co-op-translator-mcp
```

Az alapértelmezett átviteli mód `stdio`. Lásd az [MCP-kiszolgáló](mcp.md) útmutatót az ügyfél konfigurálásával, az eszközökkel, az erőforrásokkal és a biztonsági tudnivalókkal kapcsolatban.

### Beállítások

| Beállítás | Kötelező | Leírás |
| --- | --- | --- |
| `--transport` | Nem | MCP-átvitel: `stdio`, `streamable-http`, vagy `sse`. Alapértelmezés szerint `stdio`. |

## hivatkozások migrálása

A lefordított Markdown-fájlok újbóli feldolgozása és a jegyzetfüzetekre mutató hivatkozások frissítése úgy, hogy lehetőség szerint a lefordított jegyzetfüzetekre mutassanak.

```bash
migrate-links -l "ko ja"
```

### Gyakori példák

A hivatkozásfrissítések előnézete:

```bash
migrate-links -l "ko" --dry-run
```

Az összes támogatott nyelv feldolgozása megerősítés nélkül:

```bash
migrate-links -l "all" -y
```

A hivatkozások átírása csak akkor, ha létezik lefordított jegyzetfüzet:

```bash
migrate-links -l "ko" --no-fallback-to-original
```

### Beállítások

| Beállítás | Kötelező | Leírás |
| --- | --- | --- |
| `-l`, `--language-codes` | Igen | Szóközökkel elválasztott nyelvi kódok, vagy `"all"`. |
| `-r`, `--root-dir`, `--source` | Nem | Forrásgyökér. Alapértelmezés szerint az aktuális könyvtár. |
| `--translations-dir`, `--output` | Nem | A fordítás kimeneti könyvtára. Alapértelmezés szerint `translations` a forráskönyvtár alatt. |
| `--include` | Nem | A glob mintának megfelelő forrásútvonalak bevonása. Több minta esetén ismételje meg. |
| `--exclude` | Nem | A glob mintának megfelelő forrásútvonalak kizárása. Több minta esetén ismételje meg. |
| `--image-dir` | Nem | A lefordított képek könyvtára a gyökérkönyvtárhoz képest. Alapértelmezés szerint `translated_images`. |
| `--dry-run` | Nem | Azokat a fájlokat mutatja, amelyek módosulnának, de nem írja ki a frissítéseket. |
| `--fallback-to-original`, `--no-fallback-to-original` | Nem | Az eredeti jegyzetfüzet-hivatkozások használata, ha hiányzik a lefordított jegyzetfüzet. Alapértelmezés szerint engedélyezve. |
| `-d`, `--debug` | Nem | Hibakeresési naplózás engedélyezése. |
| `-s`, `--save-logs` | Nem | A DEBUG szintű naplók mentése ide: `<root-dir>/logs/`. |
| `-y`, `--yes`, `--non-interactive` | Nem | A megerősítési kérdések automatikus jóváhagyása az összes nyelv feldolgozásakor. |

## Géppel olvasható sémák

Minden sémanév verziózott. A
verzión belül új, kiegészítő mezők jelenhetnek meg; a feldolgozóknak figyelmen kívül kell hagyniuk az általuk nem ismert mezőket.

- `co-op.translation.plan.v1` tartalmazza `source`, `output`, `include`,
  `exclude`, `languages`, `new_files`, `outdated_files`, `current_files`,
  `estimated_words`, `estimated_tokens`, valamint `api_required`. Minden fájlelem
  tartalmazza `file` és `language`. A többgyökerű API-tervek az egyes terveket ezekbe csomagolják:
  `plans`.
- `co-op.translation.event.v1` soronként egy JSON-objektumot tartalmaz NDJSON formátumban. Minden esemény
  tartalmazza `schema`, `type`, `run_id`, valamint `timestamp`. A `type`függvényében, ez
  tartalmazhat `file`, `language`, `block`, `attempt`, szakasz-előrehaladást, token-
  és szóbecsléseket, illetve végső `translated` és `failed` számokat. Az események soha nem
  tartalmaznak hitelesítő adatokat, szolgáltatói titkokat, promptokat vagy lefordított dokumentum-
  tartalmakat.
- `co-op.translation.verification.v1` tartalmazza a feloldott gyökérkönyvtárat, a forrásfájlokat,
  a nyelveket, az állapotot, a problémák számát, az ellenőrzési logikai értékeket és a problémarekordokat.
  Az ellenőrzési logikai értékek a forrás aktualitását, a Markdown szerkezetét,
  a teljességi heurisztikákat, a védett literálokat és a hivatkozásokat fedik le.

## Kilépési kódok

Az automatizálásra szánt parancsok a következő folyamatkilépési kódokat használják:

| Kód | Jelentés |
| ---: | --- |
| `0` | Siker. |
| `1` | Érvényesítési megállapítások, beleértve a sikertelen ellenőrzési jelentést is. |
| `2` | Részleges fordítási hiba, miután más fájlok feldolgozása befejeződött. |
| `3` | Érvénytelen konfiguráció vagy útvonalak, illetve a szükséges szolgáltatói beállítás hiánya. |
| `4` | Végzetes végrehajtási hiba. |

A sikeres, változatlan fájlok a forrásuk hashértékei alapján kimaradnak, így egy
megszakított futtatás fájlszinten folytatható. A sikertelen fájlokat a
következő futtatás újrapróbálja. A mentett blokkszintű folytatási állapot jelenleg nem érhető el.

A Markdown-fordítás a modellhívások előtt védi a bekeretezett, behúzott és soron belüli kódot. Emellett védi a HTTP
HTTP(S) URL-eket, a GitHub-töredékek célpontjait és a Markdown
hivatkozásainak és képeinek célpontjait, valamint `href`/`src` a HTML-attribútumokat. Az ember számára olvasható
címkék és prózai szövegek továbbra is fordíthatók. A környezeti változók
neveit, parancsokat, útvonalakat, termékneveket és programozási azonosítókat kódspanekben
tartsd meg, vagy adj meg kifejezett megőrzési szabályokat a `--context-file`.

## Környezet

Ha egy parancshoz szolgáltatói hitelesítő adatok szükségesek, állítsd be az alábbi szolgáltatói konfigurációk egyikét. `translate --dry-run` és `co-op-review` nem igényelnek szolgáltatói hitelesítő adatokat:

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

A képek alapértelmezett szolgáltatója: [GPT-6.1 Terra az Azure OpenAI szolgáltatáson](azure-ai-setup.md#translate-images-with-azure-openai). Ha inkább külön OCR-t szeretnél használni, az alábbiak szerint állítsd be a Document Intelligence Read szolgáltatást.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

## Kimeneti struktúra

A szövegfordítások ide kerülnek:

```text
translations/<language-code>/<original-path>
```

A lefordított képek kimenete ide kerül:

```text
translated_images/<language-code>/<original-path>
```

Például a `README.md` és a `docs/setup.md` koreaira fordítása ezt eredményezi:

```text
translations/ko/README.md
translations/ko/docs/setup.md
```

## Másolható CLI-példák

Markdown fordítása három nyelvre:

```bash
translate -l "ko ja fr" -md
```

Csak a jegyzetfüzetek fordítása:

```bash
translate -l "zh-CN" -nb
```

Csak a képek fordítása:

```bash
translate -l "pt-BR" -img
```

A Markdown-fordítás előnézete fájlok kiírása nélkül:

```bash
translate -l "de es" -md --dry-run
```

Az alacsony megbízhatóságú Markdown-fordítások javítása:

```bash
evaluate -l "ko" -c 0.8
translate -l "ko" --fix -c 0.8 -md
```

CI-kompatibilis Markdown-fordítás futtatása:

```bash
translate -l "ko ja" -md -y -s
```

A lefordított kimenet áttekintése:

```bash
co-op-review -l "ko ja"
```

A hivatkozások migrálásának előnézete:

```bash
migrate-links -l "ko" --dry-run
```
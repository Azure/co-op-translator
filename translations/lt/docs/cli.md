# CLI nuoroda

„Co-op Translator“ įdiegia šiuos komandų eilutės įėjimo taškus:

- `translate`
- `evaluate`
- `migrate-links`
- `co-op-review`
- `co-op-translator-mcp`

Komandos `translate`, `evaluate`, `migrate-links`ir `co-op-review` nukreipiamos per `co_op_translator.__main__`, kuri pasirenka komandos įgyvendinimą pagal iškviesto scenarijaus pavadinimą. MCP serveris naudoja `co_op_translator.mcp.server` tiesiogiai.

Jei renkatės tarp CLI, Python API ir MCP, pradėkite nuo skyriaus [Pasirinkite darbo eigą](workflows.md).

## Išvestis konsolėje

Interaktyviuose terminaluose komandų antraštėms, eigos informacijai ir suvestinėms formatuoti naudojama „Rich“. CI aplinkoje ir neinteraktyvioje išvestyje automatiškai grįžtama prie paprasto teksto.

Nustatykite `CO_OP_TRANSLATOR_OUTPUT_STYLE=plain` , kad būtų naudojama paprasta išvestis, arba `CO_OP_TRANSLATOR_OUTPUT_STYLE=rich` , kad būtų naudojama „Rich“ išvestis. Nustatykite `CO_OP_TRANSLATOR_NO_PROGRESS=1` , kad suvestinės būtų rodomos, o tiesioginės eigos juostos – paslėptos.

Naudokite `translate --json-events progress.ndjson` , kai kitai sistemai reikia
mašininiu būdu nuskaitomos eigos informacijos. CLI toliau pateikia žmogui skirtą išvestį, o
NDJSON faile įrašomi versijuoti `co-op.translation.event.v1` įvykiai su
stabiliais laukais, pavyzdžiui, `type`, `stage_key`, `completed`, `total`ir
`current_path`.

## Pirmasis CLI paleidimas

Pradėkite čia, jei naudojate „Co-op Translator“ terminale:

1. Sukonfigūruokite LLM teikėją, kaip aprašyta skiltyje [Konfigūracija](configuration.md).
2. Pasirinkite verčiamo turinio tipą.
3. Pirmiausia paleiskite konkrečios apimties komandą, pavyzdžiui, verskite tik Markdown failus.
4. Naudokite `--dry-run` prieš atlikdami didelius saugyklos pakeitimus.
5. Naudokite `co-op-review` po vertimo, kad patikrintumėte struktūrą ir naujumą.

| Tikslas | Komanda, nuo kurios pradėti |
| --- | --- |
| Versti Markdown dokumentus | `translate -l "ko" -md` |
| Versti bloknotus | `translate -l "ko" -nb` |
| Versti tekstą vaizduose | `translate -l "ko" -img` |
| Peržiūrėti pakeitimus neįrašant failų | `translate -l "ko" -md --dry-run` |
| Peržiūrėti esamus vertimus | `co-op-review -l "ko"` |
| Atnaujinti bloknotų ir Markdown nuorodas | `migrate-links -l "ko" --dry-run` |
| Pateikti įrankius MCP klientui | Sukonfigūruokite [MCP serverį](mcp.md) užuot tiesiogiai paleidę CLI komandas. |

## translate

Versti Markdown failus, bloknotus ir tekstą vaizduose į vieną ar kelias tikslines kalbas.

```bash
translate -l "ko ja fr"
```

### Dažniausi pavyzdžiai

Versti tik Markdown failus:

```bash
translate -l "de" -md
```

Versti tik bloknotus:

```bash
translate -l "zh-CN" -nb
```

Įrašyti dokumentacijos vertimus į `docs/i18n/<lang>/`:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md
```

`--source` yra slapyvardis, skirtas `--root-dir`, o `--output` yra slapyvardis, skirtas
`--translations-dir`. Išvesties kelias, esantis šaltinio kataloge, pavyzdžiui,
`--source docs --output docs/i18n`, tinkamai nustatomas ir automatiškai
neįtraukiamas į šaltinių paiešką. Tas pats kelių modelis naudojamas verčiant,
peržiūrint ir perkeliant nuorodas. Vaizdų išvestis lieka kataloge
`<source>/translated_images/`. Jei nenurodyta `--output`, teksto išvestis pagal numatytuosius nustatymus įrašoma į
`<source>/translations/`.

Apribokite paiešką ir pateikite projekto terminiją UTF-8 konteksto faile:

```bash
translate --source docs --output docs/i18n -l "ko" -md \
  --include "guides/**/*.md" --exclude "archive/**" \
  --context-file translation-context.md --non-interactive
```

Kontekstas įterpiamas po privalomų „Co-op Translator“ Markdown apsaugos
taisyklių, todėl jis negali išjungti kodo ar nuorodų paskirties vietų išsaugojimo.

Versti Markdown failus ir vaizdus:

```bash
translate -l "pt-BR" -md -img
```

Atnaujinti esamus vertimus juos ištrinant ir sukuriant iš naujo:

```bash
translate -l "ko" -u
```

Paleisti be interaktyvių užklausų:

```bash
translate -l "ko ja" -md -y
```

Įrašyti žurnalus:

```bash
translate -l "ko" -s
```

Rašyti struktūrizuotus eigos įvykius:

```bash
translate -l "ko ja" -md --json-events progress.ndjson
```

Prieš didelės apimties vykdymą sudaryti planą:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md \
  --include "**/*.md" --dry-run --plan-json plan.json
```

Vykdant `--dry-run`, `--plan-json` yra vienintelis prašomas išvesties failas, kuris
įrašomas. Teikėjo kredencialų nereikia.

### Teksto apdorojimo lygiagretumas

Naudokite `--concurrency` kelioms teksto failų ir kalbų/poroms apdoroti vienu metu:

```bash
translate -l "ko ja fr" -md -nb --concurrency 4
```

Numatytoji reikšmė yra `1`, todėl vykdymas vyksta nuosekliai. Reikšmė turi būti teigiamas
sveikasis skaičius. Riba taikoma kiekviename teksto etape naujiems ir pasenusiems Markdown
bei bloknotų vertimams, formatavimo bandymams iš naujo, `--fix`ir tik README skirtoms kalboms.
Failo dalys ir bloknoto langeliai apdorojami esama tvarka.
Vaizdų vertimo lygiagretumas nesikeičia.

Pasirinkite reikšmę, atitinkančią jūsų teikėjo užklausų ir žetonų kvotas; sumažinkite ją, jei
teikėjas riboja užklausas. Šis nustatymas riboja vienu metu vykdomų failų ir/kalbų užduočių skaičių,
o ne užklausų per minutę skaičių. `--dry-run` lieka vietiniu įverčiu ir nepaleidžia jokių
vertimo procesų.

### Parinktys

| Parinktis | Privaloma | Aprašas |
| --- | --- | --- |
| `-l`, `--language-codes` | Taip | Tarpais atskirti kalbų kodai, pavyzdžiui, `"es fr de"`arba `"all"`. |
| `-r`, `--root-dir`, `--source` | Ne | Šaltinio šakninis katalogas. Pagal numatytuosius nustatymus – dabartinis katalogas. |
| `--translations-dir`, `--output` | Ne | Markdown ir bloknotų išvesties katalogas. Santykiniai keliai nustatomi šaltinio kataloge, nebent juose jau nurodytas šaltinio prefiksas; numatytoji reikšmė yra `translations`. |
| `--include` | Ne | Įtraukti šaltinio kelius, atitinkančius šį glob šabloną. Pakartokite keliems šablonams. |
| `--exclude` | Ne | Neįtraukti šaltinio kelių, atitinkančių šį glob šabloną. Pakartokite keliems šablonams. |
| `--context-file` | Ne | UTF-8 terminijos ir stiliaus instrukcijos, taikomos po privalomų sintaksės išsaugojimo taisyklių. |
| `--concurrency` | Ne | Didžiausias vienu metu verčiamų tekstinių failų ir/kalbų vertimų skaičius. Teigiamas sveikasis skaičius; numatytoji reikšmė yra `1`. |
| `-u`, `--update` | Ne | Ištrinti esamus pasirinktų kalbų vertimus ir sukurti juos iš naujo. |
| `-img`, `--images` | Ne | Versti tik vaizdų failus. |
| `-md`, `--markdown` | Ne | Versti tik Markdown failus. |
| `-nb`, `--notebook` | Ne | Versti tik Jupyter bloknotų failus. |
| `-d`, `--debug` | Ne | Įjungti derinimo žurnalų rašymą konsolėje. |
| `-s`, `--save-logs` | Ne | Įrašyti DEBUG lygio žurnalus į `<root-dir>/logs/`. |
| `--json-events` | Ne | Rašyti mašininiu būdu nuskaitomus vertimo eigos įvykius NDJSON formatu. |
| `--plan-json` | Ne | Rašyti versijuotą JSON vertimo planą. Ši parinktis lieka įjungta vykdant `--dry-run`. |
| `-x`, `--fix` | Ne | Iš naujo versti mažo patikimumo Markdown failus pagal ankstesnio vertinimo rezultatus. |
| `-c`, `--min-confidence` | Ne | Patikimumo slenkstis, taikomas `--fix`. Numatytoji reikšmė yra `0.7`. |
| `--add-disclaimer`, `--no-disclaimer` | Ne | Pridėti arba nerodyti mašininio vertimo atsakomybės atsisakymo pranešimų. CLI aplinkoje pagal numatytuosius nustatymus jie rodomi. |
| `-f`, `--fast` | Ne | Nebenaudojamas spartusis vaizdų režimas. |
| `-y`, `--yes`, `--non-interactive` | Ne | Automatiškai patvirtinti užklausas; naudinga CI ir agentų vykdymo aplinkose. |
| `--repo-url` | Ne | Saugyklos URL, naudojamas README kalbų lentelės dalinio patikros išėmimo įspėjime. |
| `--migrate-language-folders` | Ne | Pervadinti senųjų slapyvardžių aplankus, pavyzdžiui, `cn` arba `tw`, į kanoninius BCP 47 aplankus. |
| `--dry-run` | Ne | Peržiūrėti kalbų aplankų perkėlimą ir vertimų įverčius neįrašant failų. |

Jei nenurodoma tipo vėliavėlė, `translate` apdoroja Markdown failus, bloknotus ir vaizdus. Pagal numatytuosius nustatymus vaizdai verčiami naudojant GPT-6.1 Terra per „Azure OpenAI“. [Sukonfigūruokite „Terra“ arba pasirinkite atskirą OCR](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

## evaluate

Įvertinti vienos kalbos Markdown vertimų kokybę.

!!! įspėjimas „Eksperimentinė“
    `evaluate` yra eksperimentinė. Ji gali naudoti taisyklėmis ir LLM pagrįstas kokybės patikras, įrašo vertinimo rezultatus į vertimo metaduomenis, o vertinimo modelis ir metaduomenų veikimas gali keistis.

```bash
evaluate -l "ko"
```

### Dažniausi pavyzdžiai

Naudoti griežtesnį mažo patikimumo slenkstį:

```bash
evaluate -l "es" -c 0.8
```

Vykdyti tik taisyklėmis pagrįstas patikras:

```bash
evaluate -l "fr" -f
```

Vykdyti tik LLM pagrįstas patikras:

```bash
evaluate -l "ja" -D
```

### Parinktys

| Parinktis | Privaloma | Aprašas |
| --- | --- | --- |
| `-l`, `--language-code` | Taip | Vertinamos kalbos kodas. Slapyvardžių kodai normalizuojami. |
| `-r`, `--root-dir` | Ne | Projekto šakninis katalogas. Pagal numatytuosius nustatymus – dabartinis katalogas. |
| `-c`, `--min-confidence` | Ne | Slenkstis, naudojamas išvardijant mažo patikimumo vertimus. Numatytoji reikšmė yra `0.7`. |
| `-d`, `--debug` | Ne | Įjungti derinimo žurnalų rašymą. |
| `-s`, `--save-logs` | Ne | Įrašyti DEBUG lygio žurnalus į `<root-dir>/logs/`. |
| `-f`, `--fast` | Ne | Tik taisyklėmis pagrįstas vertinimas. |
| `-D`, `--deep` | Ne | Tik LLM pagrįstas vertinimas. |

Pagal numatytuosius nustatymus `evaluate` naudoja ir taisyklėmis, ir LLM pagrįstą vertinimą. Rezultatai įrašomi į vertimo metaduomenis ir apibendrinami konsolėje.

## co-op-review

Vykdyti deterministines vertimo priežiūros patikras be API kredencialų.

!!! pastaba „Beta“
    `co-op-review` yra beta versijos deterministinė peržiūros komanda. Ji nekviečia modelių teikėjų ir neįrašo failų, tačiau jos patikros ir problemų išvesties schema gali keistis.

```bash
co-op-review -l "ko"
```

### Dažniausi pavyzdžiai

Peržiūrėti vertimus į korėjiečių ir japonų kalbas iš dabartinio katalogo:

```bash
co-op-review -l "ko ja"
```

Peržiūrėti nurodytą projekto šakninį katalogą:

```bash
co-op-review -l "fr" -r ./my-course
```

Peržiūrėti tik README po tik README vertimo:

```bash
translate -l "ko" --readme-only -y
co-op-review -l "ko" --readme-only --format github
```

`--readme-only` neįtraukia kitų dokumentų ir įdėtinių README failų. Komanda pateikia klaidą, jei šakniniame kataloge
`README.md` nėra. Kartu su `--changed-from`ji peržiūri tik README
tik tada, kai pasikeitė šaltinio failas. Verčiant tik README, šaltinio README
lieka nepakeistas, įskaitant bendrinamų sekcijų žymeklius.

Peržiūrėti tik šaltinio failus, pakeistus nuo bazinės nuorodos:

```bash
co-op-review -l "ko" --changed-from origin/main
```

CI suvestinėms pateikti „GitHub“ Markdown formatą:

```bash
co-op-review -l "ko ja" --changed-from origin/main --format github
```

JSON formatu pateikti versijuotą tikrinimo ataskaitą:

```bash
co-op-review --source docs --output docs/i18n -l "ko" --format json
```

### Parinktys

| Parinktis | Privaloma | Aprašas |
| --- | --- | --- |
| `-l`, `--language-code` | Ne | Peržiūros kalbos kodas. Galima nurodyti kelis kodus arba vieną tarpais atskirtą reikšmę. Pagal numatytuosius nustatymus – visos aptiktos vertimo kalbos. |
| `-r`, `--root-dir`, `--source` | Ne | Šaltinio šakninis katalogas. Pagal numatytuosius nustatymus – dabartinis katalogas. |
| `--translations-dir`, `--output` | Ne | Vertimų išvesties katalogas. Pagal numatytuosius nustatymus – `translations` šaltinio kataloge. |
| `--include` | Ne | Įtraukti šaltinio kelius, atitinkančius šį glob šabloną. Pakartokite keliems šablonams. |
| `--exclude` | Ne | Neįtraukti šaltinio kelių, atitinkančių šį glob šabloną. Pakartokite keliems šablonams. |
| `--changed-from` | Ne | Git nuoroda, naudojama peržiūrai apriboti iki pakeistų šaltinio failų. |
| `--readme-only` | Ne | Peržiūrėti tik šakninį `README.md` vertimą. |
| `--format` | Ne | Išvesties formatas: `text`, `github`, arba `json`. Numatytoji reikšmė yra `text`. |

`co-op-review` tikrina, ar netrūksta vertimų ir ar jie nėra pasenę, Markdown ir bloknotų
struktūrą, apsaugotus kodo elementus, vietines nuorodas, trūkstamus ar pasikartojančius tekstinius
blokus ir įtartinai nepakeistą anglišką tekstą. Išsamumo ir neišversto
teksto patikros yra deterministinės euristikos: jos aptinka įtartiną išvestį, bet
neįrodo kalbinės kokybės. Pagal numatytuosius nustatymus trūkstamos nuorodos ir įtartinas tekstas yra įspėjimai; struktūros, naujumo, trūkstamų blokų ir
apsaugotų kodo elementų problemos
lemia komandos nesėkmę.

## co-op-translator-mcp

Paleisti „Co-op Translator“ MCP serverį agentams, redaktoriams ir su MCP suderinamiems klientams.

```bash
co-op-translator-mcp
```

Numatytasis transportas yra `stdio`. Žr. [MCP serverio](mcp.md) vadovą, kuriame pateikiama informacija apie klientų konfigūravimą, įrankius, išteklius ir saugą.

### Parinktys

| Parinktis | Privaloma | Aprašas |
| --- | --- | --- |
| `--transport` | Ne | MCP transportas: `stdio`, `streamable-http`, arba `sse`. Numatytoji reikšmė `stdio`. |

## migrate-links

Iš naujo apdorokite išverstus Markdown failus ir atnaujinkite bloknoto nuorodas, kad jos, jei yra, vestų į išverstus bloknotus.

```bash
migrate-links -l "ko ja"
```

### Dažni pavyzdžiai

Peržiūrėti nuorodų atnaujinimus:

```bash
migrate-links -l "ko" --dry-run
```

Apdoroti visas palaikomas kalbas neprašant patvirtinimo:

```bash
migrate-links -l "all" -y
```

Perrašyti nuorodas tik tada, kai yra išverstų bloknotų:

```bash
migrate-links -l "ko" --no-fallback-to-original
```

### Parinktys

| Parinktis | Privaloma | Aprašas |
| --- | --- | --- |
| `-l`, `--language-codes` | Taip | Tarpais atskirti kalbų kodai arba `"all"`. |
| `-r`, `--root-dir`, `--source` | Ne | Šaltinio šakninis katalogas. Numatytoji reikšmė – dabartinis katalogas. |
| `--translations-dir`, `--output` | Ne | Vertimo išvesties katalogas. Numatytoji reikšmė – `translations` šaltinio kataloge. |
| `--include` | Ne | Įtraukti šaltinio kelius, atitinkančius šį glob šabloną. Jei reikia, nurodykite kelis šablonus. |
| `--exclude` | Ne | Neįtraukti šaltinio kelių, atitinkančių šį glob šabloną. Jei reikia, nurodykite kelis šablonus. |
| `--image-dir` | Ne | Išverstų vaizdų katalogas, nurodomas šakninio katalogo atžvilgiu. Numatytoji reikšmė – `translated_images`. |
| `--dry-run` | Ne | Parodyti failus, kurie būtų pakeisti, bet neatlikti pakeitimų. |
| `--fallback-to-original`, `--no-fallback-to-original` | Ne | Naudoti pradines bloknotų nuorodas, jei nėra išverstų bloknotų. Įjungta pagal numatytuosius nustatymus. |
| `-d`, `--debug` | Ne | Įjungti derinimo žurnalų rašymą. |
| `-s`, `--save-logs` | Ne | Įrašyti DEBUG lygio žurnalus į `<root-dir>/logs/`. |
| `-y`, `--yes`, `--non-interactive` | Ne | Automatiškai patvirtinti raginimus apdorojant visas kalbas. |

## Kompiuterio skaitomos schemos

Visų schemų pavadinimai yra versijuojami. Toje pačioje
versijoje gali būti pridėta naujų laukų; vartotojai turėtų ignoruoti jiems neatpažįstamus laukus.

- `co-op.translation.plan.v1` apima `source`, `output`, `include`,
  `exclude`, `languages`, `new_files`, `outdated_files`, `current_files`,
  `estimated_words`, `estimated_tokens`, ir `api_required`Kiekvienas failo elementas
  turi `file` ir `language`. Kelių šakninių katalogų API planuose atskiri planai apjungiami į
  `plans`.
- `co-op.translation.event.v1` yra vienas JSON objektas kiekvienoje NDJSON eilutėje. Kiekvienas įvykis
  turi `schema`, `type`, `run_id`ir `timestamp`Atsižvelgiant į `type`jis
  gali apimti `file`, `language`, `block`, `attempt`etapo eigą, žetonų
  ir žodžių įverčius arba galutinius `translated` ir `failed` skaičius. Įvykiuose niekada nėra
  prisijungimo duomenų, teikėjų paslapčių, raginimų ar išversto dokumento
  turinio.
- `co-op.translation.verification.v1` apima nustatytą šakninį katalogą, šaltinio failus,
  kalbas, būseną, problemų skaičių, patikros reikšmes ir problemų įrašus.
  Patikros reikšmės apima šaltinio aktualumą ir Markdown struktūrą,
  išsamumo euristikas, apsaugotus pažodinius tekstus ir nuorodas.

## Išėjimo kodai

Automatizavimui skirtos komandos naudoja šiuos proceso išėjimo kodus:

| Kodas | Reikšmė |
| ---: | --- |
| `0` | Sėkmė. |
| `1` | Patikros išvados, įskaitant nesėkmingą patikros ataskaitą. |
| `2` | Dalinis vertimo gedimas, kai kiti failai buvo apdoroti. |
| `3` | Netinkama konfigūracija, keliai arba trūksta reikiamos teikėjo sąrankos. |
| `4` | Kritinė vykdymo klaida. |

Sėkmingai apdoroti nepakeisti failai praleidžiami pagal jų šaltinio maišas, todėl
nutrauktas vykdymas tęsiamas nuo atskirų failų. Nepavykusių failų apdorojimas pakartojamas
kitą kartą paleidus komandą. Išsaugoma blokų lygmens vykdymo tęsimo būsena šiuo metu nepalaikoma.

Prieš kreipiantis į modelį, verčiant Markdown apsaugomas aptvertas, įtrauktas ir įterptinis kodas.
Taip pat apsaugomi HTTP(S) URL adresai, „GitHub“ fragmentų paskirties vietos ir Markdown
nuorodų bei vaizdų paskirties vietos, taip pat `href`/`src` HTML atributai. Žmonėms skaitomos
žymos ir proza lieka verčiamos. Aplinkos kintamųjų
pavadinimus, komandas, kelius, produktų pavadinimus ir programavimo identifikatorius laikykite kodo atkarpose
arba pridėkite aiškias išsaugojimo taisykles naudodami `--context-file`.

## Aplinka

Kai komandai reikia teikėjo prisijungimo duomenų, sukonfigūruokite vieną iš šių teikėjų rinkinių. `translate --dry-run` ir `co-op-review` teikėjo prisijungimo duomenų nereikia:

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

Pagal numatytuosius nustatymus vaizdams naudojamas [GPT-6.1 Terra on Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Jei norite naudoti atskirą OCR, sukonfigūruokite Document Intelligence Read taip:

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

## Išvesties struktūra

Teksto vertimai įrašomi į:

```text
translations/<language-code>/<original-path>
```

Išversti vaizdai įrašomi į:

```text
translated_images/<language-code>/<original-path>
```

Pavyzdžiui, verčiant `README.md` ir `docs/setup.md` į korėjiečių kalbą gaunama:

```text
translations/ko/README.md
translations/ko/docs/setup.md
```

## CLI pavyzdžiai kopijavimui ir įklijavimui

Išversti Markdown į tris kalbas:

```bash
translate -l "ko ja fr" -md
```

Versti tik bloknotus:

```bash
translate -l "zh-CN" -nb
```

Versti tik vaizdus:

```bash
translate -l "pt-BR" -img
```

Peržiūrėti Markdown vertimą neįrašant failų:

```bash
translate -l "de es" -md --dry-run
```

Taisyti mažo patikimumo Markdown vertimus:

```bash
evaluate -l "ko" -c 0.8
translate -l "ko" --fix -c 0.8 -md
```

Vykdyti CI tinkamą Markdown vertimą:

```bash
translate -l "ko ja" -md -y -s
```

Peržiūrėti išverstą išvestį:

```bash
co-op-review -l "ko ja"
```

Peržiūrėti nuorodų perkėlimą:

```bash
migrate-links -l "ko" --dry-run
```
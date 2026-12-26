# CLI viide

Co-op Translator installib järgmised käsurea sisenemispunktid:

- `translate`
- `evaluate`
- `migrate-links`
- `co-op-review`
- `co-op-translator-mcp`

Käsud `translate`, `evaluate`, `migrate-links`, ja `co-op-review` suunatakse `co_op_translator.__main__`kaudu, mis valib käsu teostuse käivitatud skripti nime põhjal. MCP-server kasutab otse `co_op_translator.mcp.server` t.

Kui kaalud CLI, Pythoni API ja MCP vahel valimist, alusta juhendist [Töövoo valimine](workflows.md).

## Konsooliväljund

Interaktiivsetes terminalides kasutatakse käsu päise, edenemise ja kokkuvõtete vormindamiseks Richi. CI-s ja mitteinteraktiivses väljundis kasutatakse automaatselt lihtteksti.

Määra `CO_OP_TRANSLATOR_OUTPUT_STYLE=plain` lihtteksti sundimiseks või `CO_OP_TRANSLATOR_OUTPUT_STYLE=rich` Richi sundimiseks. Määra `CO_OP_TRANSLATOR_NO_PROGRESS=1` kokkuvõtete säilitamiseks ja reaalajas edenemisribade peitmiseks.

Kasuta `translate --json-events progress.ndjson` kui mõni teine süsteem vajab
masinloetavat edenemisteavet. CLI kuvab endiselt kasutajale mõeldud väljundi, samal ajal kui
NDJSON-faili salvestatakse versioonitud `co-op.translation.event.v1` sündmused, millel on
stabiilsed väljad, näiteks `type`, `stage_key`, `completed`, `total`ja
`current_path`.

## CLI esmakordne kasutamine

Alusta siit, kui kasutad Co-op Translatorit terminalist:

1. Seadista LLM-i pakkuja, nagu kirjeldatud jaotises [Seadistamine](configuration.md).
2. Vali tõlgitava sisu tüüp.
3. Käivita esmalt konkreetse sisuga käsk, näiteks ainult Markdowni tõlkimine.
4. Kasuta `--dry-run` enne suurte muudatuste tegemist hoidlas.
5. Kasuta `co-op-review` pärast tõlkimist struktuuri ja ajakohasuse kontrollimiseks.

| Eesmärk | Alustamiseks sobiv käsk |
| --- | --- |
| Markdown-dokumentide tõlkimine | `translate -l "ko" -md` |
| Märkmike tõlkimine | `translate -l "ko" -nb` |
| Piltidel oleva teksti tõlkimine | `translate -l "ko" -img` |
| Töö eelvaade faile kirjutamata | `translate -l "ko" -md --dry-run` |
| Olemasolevate tõlgete ülevaatamine | `co-op-review -l "ko"` |
| Märkmike ja Markdowni linkide uuendamine | `migrate-links -l "ko" --dry-run` |
| Tööriistade pakkumine MCP-kliendile | Seadista [MCP-server](mcp.md) CLI-käskude otse käivitamise asemel. |

## translate

Tõlgi Markdown-faile, märkmikke ja piltidel olevat teksti ühte või mitmesse sihtkeelde.

```bash
translate -l "ko ja fr"
```

### Levinud näited

Tõlgi ainult Markdowni:

```bash
translate -l "de" -md
```

Tõlgi ainult märkmikke:

```bash
translate -l "zh-CN" -nb
```

Kirjuta dokumentatsiooni tõlked asukohta `docs/i18n/<lang>/`:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md
```

`--source` on alias käsule `--root-dir`ja `--output` on alias käsule
`--translations-dir`. Juba allika all asuv väljunditee, näiteks
`--source docs --output docs/i18n`, lahendatakse õigesti ja jäetakse automaatselt
allika otsingust välja. Sama teekäsitlust kasutatakse tõlkimisel,
ülevaatamisel ja linkide migreerimisel. Piltide väljund jääb asukohta
`<source>/translated_images/`. Kui `--output`pole määratud, salvestatakse teksti väljund vaikimisi asukohta
`<source>/translations/`.

Piira otsingut ja anna projekti terminoloogia UTF-8 kodeeringus kontekstifailina:

```bash
translate --source docs --output docs/i18n -l "ko" -md \
  --include "guides/**/*.md" --exclude "archive/**" \
  --context-file translation-context.md --non-interactive
```

Kontekst lisatakse pärast Co-op Translatori kohustuslikke Markdowni kaitse
reegleid, mistõttu see ei saa keelata koodi ega linkide sihtkohtade säilitamist.

Tõlgi Markdown ja pildid:

```bash
translate -l "pt-BR" -md -img
```

Uuenda olemasolevaid tõlkeid, kustutades ja luues need uuesti:

```bash
translate -l "ko" -u
```

Käivita ilma interaktiivsete viipadeta:

```bash
translate -l "ko ja" -md -y
```

Salvesta logid:

```bash
translate -l "ko" -s
```

Kirjuta struktureeritud edenemissündmused:

```bash
translate -l "ko ja" -md --json-events progress.ndjson
```

Koosta enne suurt käivitust plaan:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md \
  --include "**/*.md" --dry-run --plan-json plan.json
```

Käsu `--dry-run`, `--plan-json` ainus taotletud väljundfail on
kirjutatakse. Pakkuja mandaate pole vaja.

### Teksti samaaegsus

Kasuta `--concurrency` korraga mitme tekstifaili/keelepaari töötlemiseks:

```bash
translate -l "ko ja fr" -md -nb --concurrency 4
```

Vaikeväärtus on `1`, mis säilitab järjestikuse käivitamise. Väärtus peab olema positiivne
täisarv. Piirang kehtib igas tekstietapis uutele ja aegunud Markdowni-
ning märkmikutõlgetele, vorminduse korduskatsetele, `--fix`ja ainult README-faili hõlmavatele keeltele.
Failis olevate osade ja märkmiku lahtrite senine töötlemisjärjekord säilib.
Piltide tõlkimise samaaegsus ei muutu.

Vali väärtus, mis sobib sinu pakkuja päringu- ja tokenikvootidega; vähenda seda, kui
pakkuja piirab päringuid. See säte piirab aktiivsete faili/keele tööde arvu,
mitte päringuid minutis. `--dry-run` jääb kohalikuks hinnanguks ega käivita ühtegi
tõlketöötlejat.

### Suvandid

| Suvand | Kohustuslik | Kirjeldus |
| --- | --- | --- |
| `-l`, `--language-codes` | Jah | Tühikutega eraldatud keelekoodid, näiteks `"es fr de"`või `"all"`. |
| `-r`, `--root-dir`, `--source` | Ei | Lähtejuur. Vaikimisi praegune kataloog. |
| `--translations-dir`, `--output` | Ei | Markdowni ja märkmike väljundkataloog. Suhtelised teed lahendatakse lähtekataloogi suhtes, välja arvatud juhul, kui need sisaldavad juba lähtekataloogi eesliidet; vaikimisi `translations`. |
| `--include` | Ei | Kaasa selle glob-mustriga kattuvad lähtefailide teed. Mitme mustri jaoks korda. |
| `--exclude` | Ei | Jäta selle glob-mustriga kattuvad lähtefailide teed välja. Mitme mustri jaoks korda. |
| `--context-file` | Ei | UTF-8 kodeeringus terminoloogia ja stiilijuhised, mida rakendatakse pärast kohustuslikke süntaksi säilitamise reegleid. |
| `--concurrency` | Ei | Maksimaalne samaaegsete tekstifailide arv/keele tõlkeid. Positiivne täisarv; vaikeväärtus on `1`. |
| `-u`, `--update` | Ei | Kustuta valitud keelte olemasolevad tõlked ja loo need uuesti. |
| `-img`, `--images` | Ei | Tõlgi ainult pildifaile. |
| `-md`, `--markdown` | Ei | Tõlgi ainult Markdown-faile. |
| `-nb`, `--notebook` | Ei | Tõlgi ainult Jupyteri märkmikufaile. |
| `-d`, `--debug` | Ei | Luba konsoolis silumislogimine. |
| `-s`, `--save-logs` | Ei | Salvesta taseme DEBUG logid asukohta `<root-dir>/logs/`. |
| `--json-events` | Ei | Kirjuta masinloetavad tõlke edenemissündmused NDJSON-vormingus. |
| `--plan-json` | Ei | Kirjuta versioonitud JSON-tõlkeplaan. See jääb lubatuks ka käsu `--dry-run`. |
| `-x`, `--fix` | Ei | Tõlgi varasemate hindamistulemuste põhjal väikese usaldusväärsusega Markdown-failid uuesti. |
| `-c`, `--min-confidence` | Ei | Käsu `--fix`usalduslävi. Vaikimisi `0.7`. |
| `--add-disclaimer`, `--no-disclaimer` | Ei | Lisa või peida masintõlke lahtiütlused. CLI-s on see vaikimisi lubatud. |
| `-f`, `--fast` | Ei | Aegunud kiire pildirežiim. |
| `-y`, `--yes`, `--non-interactive` | Ei | Kinnita viibad automaatselt; kasulik CI-s ja agentide käivitamisel. |
| `--repo-url` | Ei | Hoidla URL, mida kasutatakse README keelte tabeli hõredalt väljavõtmise soovituses. |
| `--migrate-language-folders` | Ei | Nimeta ümber pärandaliaste kaustad, näiteks `cn` või `tw`, kanoonilisteks BCP 47 kaustadeks. |
| `--dry-run` | Ei | Kuva keelekaustade migreerimise eelvaade ja tõlkehinnangud faile kirjutamata. |

Kui tüübilippu pole antud, `translate` töötleb Markdowni, märkmikke ja pilte. Piltide jaoks kasutatakse vaikimisi Azure OpenAI GPT-6.1 Terrat. [Seadista Terra või vali eraldi OCR](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

## evaluate

Hinda ühe keele tõlgitud Markdowni kvaliteeti.

!!! hoiatus "Eksperimentaalne"
    `evaluate` on eksperimentaalne. See võib kasutada reeglipõhiseid ja LLM-põhiseid kvaliteedikontrolle, kirjutab hindamistulemused tõlkemetaandmetesse ning selle hindamismudel ja metaandmete käitumine võivad muutuda.

```bash
evaluate -l "ko"
```

### Levinud näited

Kasuta rangemat väikese usaldusväärsuse lävendit:

```bash
evaluate -l "es" -c 0.8
```

Käivita ainult reeglipõhised kontrollid:

```bash
evaluate -l "fr" -f
```

Käivita ainult LLM-põhised kontrollid:

```bash
evaluate -l "ja" -D
```

### Suvandid

| Suvand | Kohustuslik | Kirjeldus |
| --- | --- | --- |
| `-l`, `--language-code` | Jah | Hinnatava keelekood. Aliaskoodid normaliseeritakse. |
| `-r`, `--root-dir` | Ei | Projekti juurkataloog. Vaikimisi praegune kataloog. |
| `-c`, `--min-confidence` | Ei | Väikese usaldusväärsusega tõlgete loetlemisel kasutatav lävend. Vaikimisi `0.7`. |
| `-d`, `--debug` | Ei | Luba silumislogimine. |
| `-s`, `--save-logs` | Ei | Salvesta taseme DEBUG logid asukohta `<root-dir>/logs/`. |
| `-f`, `--fast` | Ei | Ainult reeglipõhine hindamine. |
| `-D`, `--deep` | Ei | Ainult LLM-põhine hindamine. |

Vaikimisi `evaluate` kasutab nii reeglipõhist kui ka LLM-põhist hindamist. Tulemused kirjutatakse tõlkemetaandmetesse ja neist tehakse konsoolis kokkuvõte.

## co-op-review

Käivita deterministlikud tõlkehoolduse kontrollid ilma API mandaatideta.

!!! märkus "Beeta"
    `co-op-review` on beetaversioonis deterministliku ülevaatuse käsk. See ei kutsu mudelipakkujaid ega kirjuta faile, kuid selle kontrollid ja probleemide väljundskeem võivad muutuda.

```bash
co-op-review -l "ko"
```

### Levinud näited

Vaata praegusest kataloogist üle korea- ja jaapanikeelsed tõlked:

```bash
co-op-review -l "ko ja"
```

Vaata üle konkreetne projekti juurkataloog:

```bash
co-op-review -l "fr" -r ./my-course
```

Vaata pärast ainult README tõlkimist üle ainult README:

```bash
translate -l "ko" --readme-only -y
co-op-review -l "ko" --readme-only --format github
```

`--readme-only` eirab teisi dokumente ja pesastatud README-faile. Käsk nurjub, kui juurkataloogis
`README.md` puudub. Koos käsuga `--changed-from`vaadatakse üle ainult README
siis, kui lähtefail on muutunud. Ainult README tõlkimisel jääb lähte-README
muutumatuks, sealhulgas kõik jagatud jaotiste markerid.

Vaata üle ainult lähtefailid, mis on baasviitega võrreldes muutunud:

```bash
co-op-review -l "ko" --changed-from origin/main
```

Prindi CI kokkuvõtete jaoks GitHubi maitset järgivas Markdown-vormingus:

```bash
co-op-review -l "ko ja" --changed-from origin/main --format github
```

Väljasta versioonitud JSON-kinnitusaruanne:

```bash
co-op-review --source docs --output docs/i18n -l "ko" --format json
```

### Suvandid

| Suvand | Kohustuslik | Kirjeldus |
| --- | --- | --- |
| `-l`, `--language-code` | Ei | Ülevaatatava keelekood. Võib anda mitu korda või tühikutega eraldatud väärtusena. Vaikimisi kõik leitud tõlkekeeled. |
| `-r`, `--root-dir`, `--source` | Ei | Lähtejuur. Vaikimisi praegune kataloog. |
| `--translations-dir`, `--output` | Ei | Tõlke väljundkataloog. Vaikimisi `translations` lähtekataloogi all. |
| `--include` | Ei | Kaasa selle glob-mustriga kattuvad lähtefailide teed. Mitme mustri jaoks korda. |
| `--exclude` | Ei | Jäta selle glob-mustriga kattuvad lähtefailide teed välja. Mitme mustri jaoks korda. |
| `--changed-from` | Ei | Git-viide, millega piiratakse ülevaatus muudetud lähtefailidega. |
| `--readme-only` | Ei | Vaata üle ainult juurkaustas asuv `README.md` tõlge. |
| `--format` | Ei | Väljundvorming: `text`, `github`, või `json`. Vaikimisi `text`. |

`co-op-review` kontrollib puuduvaid või aegunud tõlkeid, Markdowni ja märkmike
struktuuri, kaitstud koodliteraale, kohalikke linke, puuduvaid või dubleeritud proosaplokkide
ning kahtlaselt muutumatuna püsinud ingliskeelset proosat. Täielikkuse ja tõlkimata
proosa kontrollid on deterministlikud heuristikad; need tuvastavad kahtlase väljundi, kuid
ei tõesta keelelist kvaliteeti. Puuduvad lingid ja kahtlane proosa on vaikimisi hoiatused; struktuuri-, ajakohasuse, puuduvate plokkide ja kaitstud literaalidega seotud probleemid
põhjustavad käsu nurjumise.
nurjuvad käsu.

## co-op-translator-mcp

Käivita Co-op Translatori MCP-server agentide, redaktorite ja MCP-ga ühilduvate klientide jaoks.

```bash
co-op-translator-mcp
```

Vaiketransport on `stdio`. Vaata [MCP-serveri](mcp.md) juhendist kliendi seadistamise, tööriistade, ressursside ja ohutusega seotud märkuste kohta.

### Suvandid

| Suvand | Kohustuslik | Kirjeldus |
| --- | --- | --- |
| `--transport` | Ei | MCP-transport: `stdio`, `streamable-http`, või `sse`. Vaikimisi on `stdio`. |

## migrate-links

Töötle tõlgitud Markdown-failid uuesti ja uuenda märkmike linke, et need viitaksid võimaluse korral tõlgitud märkmikele.

```bash
migrate-links -l "ko ja"
```

### Levinud näited

Vaata linkide uuendused eelvaates:

```bash
migrate-links -l "ko" --dry-run
```

Töötle kõiki toetatud keeli kinnitust küsimata:

```bash
migrate-links -l "all" -y
```

Kirjuta lingid ümber ainult siis, kui tõlgitud märkmikud on olemas:

```bash
migrate-links -l "ko" --no-fallback-to-original
```

### Suvandid

| Suvand | Nõutav | Kirjeldus |
| --- | --- | --- |
| `-l`, `--language-codes` | Jah | Tühikutega eraldatud keelekoodid või `"all"`. |
| `-r`, `--root-dir`, `--source` | Ei | Lähtejuurkaust. Vaikimisi kasutatakse praegust kataloogi. |
| `--translations-dir`, `--output` | Ei | Tõlgete väljundkataloog. Vaikimisi on `translations` lähtekausta all. |
| `--include` | Ei | Kaasa lähtefailide teed, mis vastavad sellele glob-mustrile. Mitme mustri jaoks korda. |
| `--exclude` | Ei | Jäta välja lähtefailide teed, mis vastavad sellele glob-mustrile. Mitme mustri jaoks korda. |
| `--image-dir` | Ei | Tõlgitud piltide kataloog juurkausta suhtes. Vaikimisi on `translated_images`. |
| `--dry-run` | Ei | Kuva failid, mida muudetaks, ilma uuendusi kirjutamata. |
| `--fallback-to-original`, `--no-fallback-to-original` | Ei | Kasuta algseid märkmikulinke, kui tõlgitud märkmikud puuduvad. Vaikimisi lubatud. |
| `-d`, `--debug` | Ei | Luba silumislogimine. |
| `-s`, `--save-logs` | Ei | Salvesta DEBUG-taseme logid asukohta `<root-dir>/logs/`. |
| `-y`, `--yes`, `--non-interactive` | Ei | Kinnita kõigi keelte töötlemisel viibad automaatselt. |

## Masinloetavad skeemid

Kõikide skeemide nimed on versioonitud. Versioonile võib lisada välju;
tarbijad peaksid eirama välju, mida nad ei tunne.

- `co-op.translation.plan.v1` sisaldab `source`, `output`, `include`,
  `exclude`, `languages`, `new_files`, `outdated_files`, `current_files`,
  `estimated_words`, `estimated_tokens`, ja `api_required`. Iga failiüksus
  sisaldab `file` ja `language`. Mitme juurkaustaga API-plaanid mähivad üksikud plaanid objekti
  `plans`.
- `co-op.translation.event.v1` on igal NDJSON-i real üks JSON-objekt. Iga sündmus
  sisaldab `schema`, `type`, `run_id`, ja `timestamp`. Olenevalt `type`võib see
  sisaldada `file`, `language`, `block`, `attempt`, etapi edenemist, tokenite
  ja sõnade hinnanguid või lõplikke `translated` ja `failed` loendusi. Sündmused ei sisalda kunagi
  mandaate, teenusepakkuja saladusi, viipasid ega tõlgitud dokumendi
  sisu.
- `co-op.translation.verification.v1` sisaldab lahendatud juurkausta, lähtefaile,
  keeli, olekut, probleemide arvu, kontrollimise tõeväärtusi ja probleemikirjeid.
  Kontrollimise tõeväärtused hõlmavad lähtefailide ajakohasust, Markdowni struktuuri,
  täielikkuse heuristikuid, kaitstud literaale ja linke.

## Väljumiskoodid

Automatiseerimiseks mõeldud käsud kasutavad järgmisi protsessi väljumiskoode:

| Kood | Tähendus |
| ---: | --- |
| `0` | Õnnestus. |
| `1` | Valideerimise leiud, sealhulgas ebaõnnestunud kontrolliaruanne. |
| `2` | Osaline tõlkimistõrge pärast teiste failide töötlemist. |
| `3` | Kehtetu konfiguratsioon või teed või nõutav teenusepakkuja seadistus puudub. |
| `4` | Saatuslik täitmistõrge. |

Allikräside põhjal jäetakse edukad muutmata failid vahele, seega
jätkub katkestatud käivitus failide kaupa. Ebaõnnestunud faile proovitakse uuesti
järgmisel käivitusel. Ploki tasemel püsivat jätkamisolekut praegu ei toetata.

Markdowni tõlkimisel kaitstakse enne mudelipäringuid piiritletud, taandega ja tekstisisest koodi
väljakutsete eest. Samuti kaitstakse HTTP(S) URL-e, GitHubi fragmendisihtkohti ja Markdowni
linkide ja piltide sihtkohti ning `href`/`src` HTML-i atribuute. Inimloetavad
sildid ja proosatekstid jäävad tõlgitavaks. Hoia keskkonnamuutujate
nimed, käsud, teed, toodete nimed ja programmeerimisidentifikaatorid koodivahemikes
või lisa selgesõnalised säilitamisreeglid käsuga `--context-file`.

## Keskkond

Kui käsk vajab teenusepakkuja mandaate, seadista üks järgmistest teenusepakkujate komplektidest. `translate --dry-run` ja `co-op-review` ei vaja teenusepakkuja mandaate:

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

Piltide puhul kasutatakse vaikimisi [GPT-6.1 Terra on Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Eraldi OCR-i kasutamiseks seadista selle asemel Document Intelligence Read järgmiselt.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

## Väljundi paigutus

Tekstitõlked kirjutatakse asukohta:

```text
translations/<language-code>/<original-path>
```

Tõlgitud pildid kirjutatakse asukohta:

```text
translated_images/<language-code>/<original-path>
```

Näiteks tõlkides `README.md` ja `docs/setup.md` korea keelde, luuakse:

```text
translations/ko/README.md
translations/ko/docs/setup.md
```

## CLI näidiskäsud kopeerimiseks

Tõlgi Markdown kolmes keeles:

```bash
translate -l "ko ja fr" -md
```

Tõlgi ainult märkmikke:

```bash
translate -l "zh-CN" -nb
```

Tõlgi ainult pilte:

```bash
translate -l "pt-BR" -img
```

Vaata Markdowni tõlke eelvaadet faile kirjutamata:

```bash
translate -l "de es" -md --dry-run
```

Paranda madala usaldusväärsusega Markdowni tõlkeid:

```bash
evaluate -l "ko" -c 0.8
translate -l "ko" --fix -c 0.8 -md
```

Käivita CI-sõbralik Markdowni tõlge:

```bash
translate -l "ko ja" -md -y -s
```

Vaata tõlgitud väljundit:

```bash
co-op-review -l "ko ja"
```

Vaata linkide migratsiooni eelvaadet:

```bash
migrate-links -l "ko" --dry-run
```
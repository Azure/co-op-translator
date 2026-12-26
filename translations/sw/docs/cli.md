# Marejeo ya CLI

Co-op Translator husakinisha sehemu hizi za kuingilia za mstari wa amri:

- `translate`
- `evaluate`
- `migrate-links`
- `co-op-review`
- `co-op-translator-mcp`

Amri ya `translate`, `evaluate`, `migrate-links`, na `co-op-review` amri hupitishwa kupitia `co_op_translator.__main__`, ambayo huchagua utekelezaji wa amri kulingana na jina la hati iliyoendeshwa. Seva ya MCP hutumia `co_op_translator.mcp.server` moja kwa moja.

Ikiwa unaamua kati ya CLI, API ya Python na MCP, anza na [Chagua Mtiririko Wako wa Kazi](workflows.md).

## Matokeo ya Konsoli

Vituo shirikishi hutumia uumbizaji wa Rich kwa kichwa cha amri, maendeleo na muhtasari. CI na matokeo yasiyo shirikishi hubadilika kiotomatiki na kutumia maandishi ya kawaida.

Weka `CO_OP_TRANSLATOR_OUTPUT_STYLE=plain` ili kulazimisha matokeo ya maandishi ya kawaida, au `CO_OP_TRANSLATOR_OUTPUT_STYLE=rich` ili kulazimisha matokeo ya Rich. Weka `CO_OP_TRANSLATOR_NO_PROGRESS=1` ili kuhifadhi muhtasari huku ukizuia pau za maendeleo zinazoonyeshwa moja kwa moja.

Tumia `translate --json-events progress.ndjson` wakati mfumo mwingine unahitaji maendeleo yanayosomeka na mashine. CLI inaendelea kutoa matokeo yanayoeleweka kwa binadamu, ilhali
faili ya NDJSON hupokea matukio yenye matoleo
yenye sehemu thabiti kama vile `co-op.translation.event.v1` na
ya sehemu thabiti kama vile `type`, `stage_key`, `completed`, `total`, na
`current_path`.

## Mtiririko wa CLI wa Mara ya Kwanza

Anzia hapa ikiwa unatumia Co-op Translator kutoka kwenye terminal:

1. Sanidi mtoa huduma wa LLM kama ilivyoelezwa katika [Usanidi](configuration.md).
2. Chagua aina ya maudhui unayotaka kutafsiri.
3. Anza kwa kutumia amri maalum, kama vile kutafsiri Markdown pekee.
4. Tumia `--dry-run` kabla ya kufanya mabadiliko makubwa kwenye hazina.
5. Tumia `co-op-review` baada ya tafsiri ili kukagua muundo na upya wa maudhui.

| Lengo | Amri ya kuanzia |
| --- | --- |
| Tafsiri hati za Markdown | `translate -l "ko" -md` |
| Tafsiri daftari | `translate -l "ko" -nb` |
| Tafsiri maandishi kwenye picha | `translate -l "ko" -img` |
| Hakiki kazi bila kuandika faili | `translate -l "ko" -md --dry-run` |
| Kagua tafsiri zilizopo | `co-op-review -l "ko"` |
| Sasisha viungo vya daftari na Markdown | `migrate-links -l "ko" --dry-run` |
| Fichua zana kwa mteja wa MCP | Sanidi [Seva ya MCP](mcp.md) badala ya kuendesha amri za CLI moja kwa moja. |

## translate

Tafsiri faili za Markdown, daftari na maandishi kwenye picha hadi lugha moja au zaidi lengwa.

```bash
translate -l "ko ja fr"
```

### Mifano ya kawaida

Tafsiri Markdown pekee:

```bash
translate -l "de" -md
```

Tafsiri daftari pekee:

```bash
translate -l "zh-CN" -nb
```

Andika tafsiri za nyaraka katika `docs/i18n/<lang>/`:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md
```

`--source` ni jina jingine la `--root-dir`, na `--output` ni jina jingine la
`--translations-dir`. Njia ya matokeo iliyo tayari ndani ya chanzo, kama vile
`--source docs --output docs/i18n`, hushughulikiwa ipasavyo na kuondolewa kiotomatiki
kwenye ugunduzi wa chanzo. Muundo huo wa njia hutumika pia katika tafsiri,
ukaguzi na uhamishaji wa viungo. Matokeo ya picha hubaki ndani ya
`<source>/translated_images/`. Bila `--output`, matokeo ya maandishi kwa chaguomsingi huandikwa katika
`<source>/translations/`.

Punguza ugunduzi na toa istilahi za mradi kutoka kwenye faili ya muktadha ya UTF-8:

```bash
translate --source docs --output docs/i18n -l "ko" -md \
  --include "guides/**/*.md" --exclude "archive/**" \
  --context-file translation-context.md --non-interactive
```

Muktadha huongezwa baada ya kanuni za lazima za Co-op Translator za kulinda Markdown
, kwa hiyo hauwezi kuzima uhifadhi wa msimbo au mahali pa viungo.

Tafsiri Markdown na picha:

```bash
translate -l "pt-BR" -md -img
```

Sasisha tafsiri zilizopo kwa kuzifuta na kuzitengeneza upya:

```bash
translate -l "ko" -u
```

Endesha bila vidokezo shirikishi:

```bash
translate -l "ko ja" -md -y
```

Hifadhi kumbukumbu:

```bash
translate -l "ko" -s
```

Andika matukio yenye muundo ya maendeleo:

```bash
translate -l "ko ja" -md --json-events progress.ndjson
```

Tengeneza mpango kabla ya uendeshaji mkubwa:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md \
  --include "**/*.md" --dry-run --plan-json plan.json
```

Wakati wa `--dry-run`, `--plan-json` ndilo faili pekee la matokeo lililoombwa ambalo
huandikwa. Sifa za uthibitishaji wa mtoa huduma hazihitajiki.

### Ushindani wa uchakataji wa maandishi

Tumia `--concurrency` kuchakata faili nyingi za maandishi na jozi nyingi za lugha/kwa wakati mmoja:

```bash
translate -l "ko ja fr" -md -nb --concurrency 4
```

Chaguo-msingi ni `1`, na hivyo kuhifadhi utekelezaji wa mfululizo. Thamani lazima iwe namba kamili
chanya. Kikomo hiki hutumika ndani ya kila hatua ya maandishi kwa tafsiri mpya na zilizopitwa na wakati za Markdown
na daftari, majaribio mapya ya uumbizaji, `--fix`, na lugha za README pekee.
Sehemu na visanduku vya daftari ndani ya faili huhifadhi mpangilio wake wa uchakataji uliopo.
Ushindani wa tafsiri ya picha haujabadilika.

Chagua thamani inayolingana na viwango vya maombi na tokeni vya mtoa huduma wako; ipunguze ikiwa
mtoa huduma anadhibiti kasi ya maombi. Mpangilio huu hupunguza idadi ya kazi amilifu za faili/na lugha,
si maombi kwa dakika. `--dry-run` hubaki kuwa makadirio ya ndani na haiwashi wafanyakazi wa
tafsiri.

### Chaguo

| Chaguo | Inahitajika | Maelezo |
| --- | --- | --- |
| `-l`, `--language-codes` | Ndiyo | Misimbo ya lugha iliyotenganishwa kwa nafasi, kama vile `"es fr de"`, au `"all"`. |
| `-r`, `--root-dir`, `--source` | Hapana | Mzizi wa chanzo. Chaguo-msingi ni saraka ya sasa. |
| `--translations-dir`, `--output` | Hapana | Saraka ya matokeo ya Markdown na daftari. Njia zinazohusiana hutatuliwa ndani ya chanzo isipokuwa tayari ziwe na kiambishi awali cha chanzo; chaguo-msingi ni `translations`. |
| `--include` | Hapana | Jumuisha njia za chanzo zinazolingana na glob hii. Rudia kwa mifumo mingi. |
| `--exclude` | Hapana | Ondoa njia za chanzo zinazolingana na glob hii. Rudia kwa mifumo mingi. |
| `--context-file` | Hapana | Maelekezo ya istilahi na mtindo ya UTF-8 yanayotumika baada ya kanuni za lazima za kuhifadhi sintaksia. |
| `--concurrency` | Hapana | Idadi ya juu ya tafsiri za faili za maandishi na lugha zinazoweza kufanyika kwa wakati mmoja. Namba kamili chanya; chaguo-msingi ni/za tafsiri za lugha. Namba kamili chanya; chaguo-msingi ni `1`. |
| `-u`, `--update` | Hapana | Futa tafsiri zilizopo za lugha zilizochaguliwa na uzitengeneze upya. |
| `-img`, `--images` | Hapana | Tafsiri faili za picha pekee. |
| `-md`, `--markdown` | Hapana | Tafsiri faili za Markdown pekee. |
| `-nb`, `--notebook` | Hapana | Tafsiri faili za daftari za Jupyter pekee. |
| `-d`, `--debug` | Hapana | Washa uandikaji wa kumbukumbu za utatuzi wa hitilafu kwenye konsoli. |
| `-s`, `--save-logs` | Hapana | Hifadhi kumbukumbu za kiwango cha DEBUG ndani ya `<root-dir>/logs/`. |
| `--json-events` | Hapana | Andika matukio ya maendeleo ya tafsiri yanayosomeka na mashine katika NDJSON. |
| `--plan-json` | Hapana | Andika mpango wa tafsiri wa JSON wenye matoleo. Huu hubaki umewashwa wakati wa `--dry-run`. |
| `-x`, `--fix` | Hapana | Tafsiri upya faili za Markdown zenye kiwango kidogo cha uhakika kulingana na matokeo ya tathmini ya awali. |
| `-c`, `--min-confidence` | Hapana | Kizingiti cha uhakika cha `--fix`. Chaguo-msingi ni `0.7`. |
| `--add-disclaimer`, `--no-disclaimer` | Hapana | Ongeza au zuia kanusho za tafsiri ya mashine. Kwa chaguo-msingi, zimewashwa kwenye CLI. |
| `-f`, `--fast` | Hapana | Hali ya zamani ya haraka ya picha. |
| `-y`, `--yes`, `--non-interactive` | Hapana | Thibitisha vidokezo kiotomatiki; ni muhimu katika CI na uendeshaji wa mawakala. |
| `--repo-url` | Hapana | URL ya hazina inayotumiwa kwenye ushauri wa sparse-checkout katika jedwali la lugha za README. |
| `--migrate-language-folders` | Hapana | Badilisha jina la folda za majina ya zamani, kama vile `cn` au `tw`, ziwe folda sanifu za BCP 47. |
| `--dry-run` | Hapana | Hakiki uhamishaji wa folda za lugha na makadirio ya tafsiri bila kuandika faili. |

Ikiwa hakuna alama ya aina iliyotolewa, `translate` huchakata Markdown, daftari na picha. Kwa chaguo-msingi, picha hutumia GPT-6.1 Terra kwenye Azure OpenAI. [Sanidi Terra au chagua OCR tofauti](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

## evaluate

Tathmini ubora wa Markdown iliyotafsiriwa kwa lugha moja.

!!! onyo "Ya majaribio"
    `evaluate` ni ya majaribio. Inaweza kutumia ukaguzi wa ubora unaotegemea kanuni na LLM, huandika matokeo ya tathmini kwenye metadata ya tafsiri, na muundo wake wa upimaji pamoja na tabia ya metadata vinaweza kubadilika.

```bash
evaluate -l "ko"
```

### Mifano ya kawaida

Tumia kizingiti kikali zaidi cha kiwango kidogo cha uhakika:

```bash
evaluate -l "es" -c 0.8
```

Endesha ukaguzi unaotegemea kanuni pekee:

```bash
evaluate -l "fr" -f
```

Endesha ukaguzi unaotegemea LLM pekee:

```bash
evaluate -l "ja" -D
```

### Chaguo

| Chaguo | Inahitajika | Maelezo |
| --- | --- | --- |
| `-l`, `--language-code` | Ndiyo | Msimbo mmoja wa lugha wa kutathmini. Misimbo ya lakabu hubadilishwa kuwa sanifu. |
| `-r`, `--root-dir` | Hapana | Mzizi wa mradi. Chaguo-msingi ni saraka ya sasa. |
| `-c`, `--min-confidence` | Hapana | Kizingiti kinachotumika wakati wa kuorodhesha tafsiri zenye kiwango kidogo cha uhakika. Chaguo-msingi ni `0.7`. |
| `-d`, `--debug` | Hapana | Washa uandikaji wa kumbukumbu za utatuzi wa hitilafu. |
| `-s`, `--save-logs` | Hapana | Hifadhi kumbukumbu za kiwango cha DEBUG ndani ya `<root-dir>/logs/`. |
| `-f`, `--fast` | Hapana | Tathmini inayotegemea kanuni pekee. |
| `-D`, `--deep` | Hapana | Tathmini inayotegemea LLM pekee. |

Kwa chaguo-msingi, `evaluate` hutumia tathmini inayotegemea kanuni na LLM. Matokeo huandikwa kwenye metadata ya tafsiri na kufupishwa kwenye konsoli.

## co-op-review

Tekeleza ukaguzi thabiti wa matengenezo ya tafsiri bila vitambulisho vya API.

!!! dokezo "Beta"
    `co-op-review` ni amri ya ukaguzi thabiti iliyo katika beta. Haiiti watoa huduma wa modeli wala kuandika faili, lakini ukaguzi wake na muundo wa matokeo ya masuala unaweza kubadilika.

```bash
co-op-review -l "ko"
```

### Mifano ya kawaida

Kagua tafsiri za Kikorea na Kijapani kutoka saraka ya sasa:

```bash
co-op-review -l "ko ja"
```

Kagua mzizi maalum wa mradi:

```bash
co-op-review -l "fr" -r ./my-course
```

Kagua README pekee baada ya tafsiri ya README pekee:

```bash
translate -l "ko" --readme-only -y
co-op-review -l "ko" --readme-only --format github
```

`--readme-only` hupuuza hati nyingine na README zilizo ndani ya folda ndogo. Hushindwa ikiwa mzizi
`README.md` haupo. Ikiunganishwa na `--changed-from`, hukagua README pekee
ikiwa faili hiyo ya chanzo imebadilika. Tafsiri ya README pekee huacha README ya chanzo
bila kubadilika, ikijumuisha alama zozote za sehemu zinazoshirikiwa.

Kagua faili za chanzo zilizobadilika dhidi ya rejeleo msingi pekee:

```bash
co-op-review -l "ko" --changed-from origin/main
```

Chapisha matokeo ya Markdown yenye mtindo wa GitHub kwa muhtasari wa CI:

```bash
co-op-review -l "ko ja" --changed-from origin/main --format github
```

Toa ripoti ya uthibitishaji yenye matoleo katika muundo wa JSON:

```bash
co-op-review --source docs --output docs/i18n -l "ko" --format json
```

### Chaguo

| Chaguo | Inahitajika | Maelezo |
| --- | --- | --- |
| `-l`, `--language-code` | Hapana | Msimbo wa lugha ya kukagua. Unaweza kutolewa mara nyingi au kama thamani iliyotenganishwa kwa nafasi. Chaguo-msingi ni lugha zote za tafsiri zilizogunduliwa. |
| `-r`, `--root-dir`, `--source` | Hapana | Mzizi wa chanzo. Chaguo-msingi ni saraka ya sasa. |
| `--translations-dir`, `--output` | Hapana | Saraka ya matokeo ya tafsiri. Chaguo-msingi ni `translations` ndani ya chanzo. |
| `--include` | Hapana | Jumuisha njia za chanzo zinazolingana na glob hii. Rudia kwa mifumo mingi. |
| `--exclude` | Hapana | Ondoa njia za chanzo zinazolingana na glob hii. Rudia kwa mifumo mingi. |
| `--changed-from` | Hapana | Rejeleo la Git linalotumika kuweka ukaguzi kwenye faili za chanzo zilizobadilika pekee. |
| `--readme-only` | Hapana | Kagua tafsiri ya mzizi `README.md` pekee. |
| `--format` | Hapana | Muundo wa matokeo: `text`, `github`, au `json`. Chaguo-msingi ni `text`. |

`co-op-review` hukagua tafsiri zinazokosekana au zilizopitwa na wakati, muundo wa Markdown na daftari,
vipande vya msimbo vinavyolindwa, viungo vya ndani, vizuizi vya maandishi vinavyokosekana au kurudiwa,
na maandishi ya Kiingereza yanayotiliwa shaka ambayo hayajabadilika. Ukaguzi wa ukamilifu na wa maandishi yasiyotafsiriwa
ni mbinu za kutathmini za kiheuristiki zilizo thabiti; hubainisha matokeo yenye kutia shaka lakini
hazithibitishi ubora wa lugha. Viungo vinavyokosekana na maandishi yenye kutia shaka ni maonyo
kwa chaguo-msingi; matatizo ya muundo, upya, vizuizi vinavyokosekana na vipande vilivyolindwa
husababisha amri kushindwa.

## co-op-translator-mcp

Endesha seva ya MCP ya Co-op Translator kwa mawakala, vihariri na wateja wanaooana na MCP.

```bash
co-op-translator-mcp
```

Usafirishaji wa chaguo-msingi ni `stdio`. Tazama mwongozo wa [Seva ya MCP](mcp.md) kwa usanidi wa mteja, zana, rasilimali na madokezo ya usalama.

### Chaguo

| Chaguo | Inahitajika | Maelezo |
| --- | --- | --- |
| `--transport` | Hapana | usafirishaji wa MCP: `stdio`, `streamable-http`, au `sse`. Chaguomsingi ni `stdio`. |

## migrate-links

Chakata upya faili za Markdown zilizotafsiriwa na usasishe viungo vya daftari ili vielekeze kwenye daftari zilizotafsiriwa zinapopatikana.

```bash
migrate-links -l "ko ja"
```

### Mifano ya kawaida

Hakiki masasisho ya viungo:

```bash
migrate-links -l "ko" --dry-run
```

Chakata lugha zote zinazotumika bila uthibitisho:

```bash
migrate-links -l "all" -y
```

Andika upya viungo tu ikiwa daftari zilizotafsiriwa zinapatikana:

```bash
migrate-links -l "ko" --no-fallback-to-original
```

### Chaguo

| Chaguo | Lazima | Maelezo |
| --- | --- | --- |
| `-l`, `--language-codes` | Ndiyo | Misimbo ya lugha iliyotenganishwa kwa nafasi, au `"all"`. |
| `-r`, `--root-dir`, `--source` | Hapana | Mzizi wa chanzo. Chaguomsingi ni saraka ya sasa. |
| `--translations-dir`, `--output` | Hapana | Saraka ya matokeo ya tafsiri. Chaguomsingi ni `translations` ndani ya chanzo. |
| `--include` | Hapana | Jumuisha njia za chanzo zinazolingana na globu hii. Rudia kwa ruwaza nyingi. |
| `--exclude` | Hapana | Ondoa njia za chanzo zinazolingana na globu hii. Rudia kwa ruwaza nyingi. |
| `--image-dir` | Hapana | Saraka ya picha zilizotafsiriwa, inayohusiana na mzizi. Chaguomsingi ni `translated_images`. |
| `--dry-run` | Hapana | Onyesha faili ambazo zingebadilika bila kuandika masasisho. |
| `--fallback-to-original`, `--no-fallback-to-original` | Hapana | Tumia viungo vya daftari asili ikiwa daftari zilizotafsiriwa hazipo. Huwashwa kwa chaguomsingi. |
| `-d`, `--debug` | Hapana | Washa uandishi wa kumbukumbu za utatuzi. |
| `-s`, `--save-logs` | Hapana | Hifadhi kumbukumbu za kiwango cha DEBUG katika `<root-dir>/logs/`. |
| `-y`, `--yes`, `--non-interactive` | Hapana | Thibitisha vidokezo kiotomatiki unapochakata lugha zote. |

## Miundo inayosomeka na mashine

Majina yote ya miundo yana matoleo. Sehemu za ziada zinaweza kuongezwa ndani ya
toleo; watumiaji wanapaswa kupuuza sehemu wasizozitambua.

- `co-op.translation.plan.v1` ina `source`, `output`, `include`,
  `exclude`, `languages`, `new_files`, `outdated_files`, `current_files`,
  `estimated_words`, `estimated_tokens`, na `api_required`. Kila kipengee cha faili
  kina `file` na `language`. Mipango ya API ya mizizi mingi huweka mipango mahususi ndani ya
  `plans`.
- `co-op.translation.event.v1` ni kitu kimoja cha JSON kwa kila mstari wa NDJSON. Kila tukio
  lina `schema`, `type`, `run_id`, na `timestamp`. Kulingana na `type`, lina
  huenda likajumuisha `file`, `language`, `block`, `attempt`, maendeleo ya hatua, makadirio ya tokeni
  na maneno, au ya mwisho `translated` na `failed` idadi. Matukio hayajumuishi kamwe
  vitambulisho, siri za watoa huduma, vidokezo, au maudhui ya hati
  zilizotafsiriwa.
- `co-op.translation.verification.v1` ina mzizi uliotatuliwa, faili chanzo,
  lugha, hali, idadi ya masuala, thamani za boolean za uthibitishaji na rekodi za masuala.
  Thamani za boolean za uthibitishaji zinahusu usasa wa chanzo, muundo wa Markdown,
  heuristiki za ukamilifu, maandishi halisi yaliyolindwa na viungo.

## Misimbo ya kutoka

Amri zinazotumiwa na mifumo ya otomatiki hutumia misimbo hii ya kutoka ya mchakato:

| Msimbo | Maana |
| ---: | --- |
| `0` | Imefaulu. |
| `1` | Matokeo ya uthibitishaji, ikiwemo ripoti ya uthibitishaji iliyoshindwa. |
| `2` | Tafsiri ya baadhi ya faili imeshindwa baada ya faili nyingine kukamilika. |
| `3` | Usanidi au njia si sahihi, au usanidi unaohitajika wa mtoa huduma haupo. |
| `4` | Hitilafu kubwa ya utekelezaji. |

Faili zilizofanikiwa na ambazo hazijabadilika hurukwa kwa kutumia heshi za chanzo chake, kwa hivyo
utekelezaji uliokatizwa huendelea tena kwa kila faili. Faili zilizoshindwa hujaribiwa tena katika
utekelezaji unaofuata. Hali ya kuendelea ya kiwango cha blok si verfügbar kwa sasa.

Tafsiri ya Markdown hulinda vizuizi vya msimbo vilivyowekewa mipaka, vilivyopangwa kwa ujongezaji na vilivyo ndani ya mstari kabla ya
simu za modeli. Pia hulinda URL za HTTP(S) , sehemu lengwa za vipande vya GitHub,
sehemu lengwa za viungo na picha katika Markdown, na `href`/`src` sifa za HTML. Maandishi yanayoeleweka na binadamu
na maandishi ya kawaida hubaki tayari kutafsiriwa. Weka majina ya vigeu vya mazingira
, amri, njia, majina ya bidhaa na vitambulishi vya programu ndani ya sehemu za msimbo
au ongeza sheria za wazi za kuhifadhi kwa kutumia `--context-file`.

## Mazingira

Amri inapohitaji vitambulisho vya mtoa huduma, sanidi mojawapo ya seti hizi za watoa huduma. `translate --dry-run` na `co-op-review` hazihitaji vitambulisho vya mtoa huduma:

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

Picha hutumia [GPT-6.1 Terra kwenye Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai)kwa chaguomsingi. Ili kutumia OCR tofauti badala yake, sanidi Document Intelligence Read kama ifuatavyo.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

## Muundo wa matokeo

Tafsiri za maandishi huhifadhiwa katika:

```text
translations/<language-code>/<original-path>
```

Matokeo ya picha zilizotafsiriwa huhifadhiwa katika:

```text
translated_images/<language-code>/<original-path>
```

Kwa mfano, kutafsiri `README.md` na `docs/setup.md` kwa Kikorea kunazalisha:

```text
translations/ko/README.md
translations/ko/docs/setup.md
```

## Mifano ya CLI ya Kunakili na Kubandika

Tafsiri Markdown katika lugha tatu:

```bash
translate -l "ko ja fr" -md
```

Tafsiri madaftari pekee:

```bash
translate -l "zh-CN" -nb
```

Tafsiri picha pekee:

```bash
translate -l "pt-BR" -img
```

Hakiki tafsiri ya Markdown bila kuandika faili:

```bash
translate -l "de es" -md --dry-run
```

Rekebisha tafsiri za Markdown zenye uhakika mdogo:

```bash
evaluate -l "ko" -c 0.8
translate -l "ko" --fix -c 0.8 -md
```

Tekeleza tafsiri ya Markdown inayofaa kwa CI:

```bash
translate -l "ko ja" -md -y -s
```

Kagua matokeo yaliyotafsiriwa:

```bash
co-op-review -l "ko ja"
```

Hakiki uhamishaji wa viungo:

```bash
migrate-links -l "ko" --dry-run
```
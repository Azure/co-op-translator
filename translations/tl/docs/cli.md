# Sanggunian sa CLI

Ini-install ng Co-op Translator ang mga sumusunod na command-line entry point:

- `translate`
- `evaluate`
- `migrate-links`
- `co-op-review`
- `co-op-translator-mcp`

Ang `translate`, `evaluate`, `migrate-links`, at `co-op-review` ay nagdidispat sa pamamagitan ng `co_op_translator.__main__`, na pumipili ng implementasyon ng command batay sa pangalan ng ini-invoke na script. Direktang ginagamit ng MCP server ang `co_op_translator.mcp.server` .

Kung pinag-iisipan mo kung CLI, Python API, o MCP ang gagamitin, magsimula sa [Piliin ang Iyong Workflow](workflows.md).

## Output sa Console

Gumagamit ang mga interactive na terminal ng pag-format ng Rich para sa header ng command, progreso, at mga buod. Awtomatikong lumilipat sa plain text ang CI at hindi interactive na output.

Itakda ang `CO_OP_TRANSLATOR_OUTPUT_STYLE=plain` upang pilitin ang plain na output, o ang `CO_OP_TRANSLATOR_OUTPUT_STYLE=rich` upang pilitin ang output na Rich. Itakda ang `CO_OP_TRANSLATOR_NO_PROGRESS=1` upang panatilihin ang mga buod habang pinipigil ang mga live na progress bar.

Gamitin ang `translate --json-events progress.ndjson` kapag kailangan ng ibang system ang
progresong nababasa ng makina. Patuloy na naglalabas ang CLI ng output para sa tao, habang
tumatanggap ang NDJSON file ng mga naka-bersyong `co-op.translation.event.v1` event na may
mga stable na field gaya ng `type`, `stage_key`, `completed`, `total`, at
`current_path`.

## Unang Daloy sa CLI

Magsimula rito kung gagamit ka ng Co-op Translator mula sa terminal:

1. Mag-configure ng LLM provider gaya ng inilalarawan sa [Configuration](configuration.md).
2. Piliin ang uri ng content na gusto mong isalin.
3. Magpatakbo muna ng command para sa tiyak na gawain, gaya ng Markdown-only na pagsasalin.
4. Gamitin ang `--dry-run` bago gumawa ng malalaking pagbabago sa repository.
5. Gamitin ang `co-op-review` pagkatapos ng pagsasalin upang suriin ang estruktura at pagiging napapanahon.

| Layunin | Command na dapat unahin |
| --- | --- |
| Magsalin ng mga Markdown na dokumento | `translate -l "ko" -md` |
| Magsalin ng mga notebook | `translate -l "ko" -nb` |
| Magsalin ng teksto sa mga larawan | `translate -l "ko" -img` |
| Silipin ang gawain nang hindi nagsusulat ng mga file | `translate -l "ko" -md --dry-run` |
| Suriin ang mga kasalukuyang salin | `co-op-review -l "ko"` |
| I-update ang mga link sa notebook at Markdown | `migrate-links -l "ko" --dry-run` |
| Ipakita ang mga tool sa MCP client | I-configure ang [MCP Server](mcp.md) sa halip na direktang magpatakbo ng mga CLI command. |

## translate

Magsalin ng mga Markdown file, notebook, at teksto sa mga larawan sa isa o higit pang target na wika.

```bash
translate -l "ko ja fr"
```

### Mga karaniwang halimbawa

Markdown lamang ang isalin:

```bash
translate -l "de" -md
```

Mga notebook lamang ang isalin:

```bash
translate -l "zh-CN" -nb
```

Isulat ang mga pagsasalin ng dokumentasyon sa `docs/i18n/<lang>/`:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md
```

`--source` ay alyas para sa `--root-dir`, at `--output` ay alyas para sa
`--translations-dir`. Tamang hinahawakan ang path ng output na nasa loob na ng source, gaya ng
`--source docs --output docs/i18n`, at awtomatiko itong
hindi isinasama sa paghahanap ng source. Ginagamit din ang parehong modelo ng path sa pagsasalin,
pagsusuri, at paglilipat ng link. Nananatili ang output ng larawan sa loob ng
`<source>/translated_images/`. Kung wala ang `--output`, ang default na lokasyon ng output ng teksto ay
`<source>/translations/`.

Limitahan ang paghahanap at magbigay ng terminolohiya ng proyekto mula sa UTF-8 context file:

```bash
translate --source docs --output docs/i18n -l "ko" -md \
  --include "guides/**/*.md" --exclude "archive/**" \
  --context-file translation-context.md --non-interactive
```

Ipinapasok ang context pagkatapos ng mga kinakailangang panuntunan ng Co-op Translator para sa proteksiyon ng Markdown
, kaya hindi nito madi-disable ang pagpapanatili ng code o mga destinasyon ng link.

Magsalin ng Markdown at mga larawan:

```bash
translate -l "pt-BR" -md -img
```

I-update ang mga kasalukuyang salin sa pamamagitan ng pagbura at muling paggawa sa mga ito:

```bash
translate -l "ko" -u
```

Tumakbo nang walang mga interactive na prompt:

```bash
translate -l "ko ja" -md -y
```

Mag-save ng mga log:

```bash
translate -l "ko" -s
```

Magsulat ng mga nakaayos na event ng progreso:

```bash
translate -l "ko ja" -md --json-events progress.ndjson
```

Gumawa ng plano bago magsagawa ng malaking run:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md \
  --include "**/*.md" --dry-run --plan-json plan.json
```

Sa panahon ng `--dry-run`, `--plan-json` ang tanging hiniling na output file na
isusulat. Hindi kailangan ang mga kredensyal ng provider.

### Concurrency ng teksto

Gamitin ang `--concurrency` upang magproseso ng maraming pares ng file ng teksto at/wika nang sabay-sabay:

```bash
translate -l "ko ja fr" -md -nb --concurrency 4
```

Ang default ay `1`, na nagpapanatili ng sunod-sunod na pagpapatupad. Dapat positibong integer ang value. Nalalapat ang limitasyon sa bawat yugto ng teksto para sa mga bago at luma nang Markdown
at pagsasalin ng notebook, mga muling pagsubok sa pag-format,
, at mga wikang README lamang. `--fix`Nananatili ang kasalukuyang pagkakasunod-sunod ng pagproseso ng mga chunk at cell ng notebook sa loob ng bawat file.
Hindi nagbabago ang concurrency ng pagsasalin ng larawan.
Pumili ng value na pasok sa mga quota ng request at token ng iyong provider; babaan ito kung

nililimitahan ng provider ang mga request. Nililimitahan ng setting na ito ang mga aktibong trabaho para sa file at
wika,/hindi ang mga request kada minuto.
nananatiling lokal na pagtatantiya at hindi nagsisimula ng mga `--dry-run` worker ng pagsasalin.
Mga Opsyon

### Opsyon

| Kinakailangan | Paglalarawan | Oo |
| --- | --- | --- |
| `-l`, `--language-codes` | Mga code ng wika na pinaghihiwalay ng espasyo, gaya ng | , o `"es fr de"`Hindi `"all"`. |
| `-r`, `--root-dir`, `--source` | Root ng source. Default ang kasalukuyang direktoryo. | Hindi |
| `--translations-dir`, `--output` | Direktoryo ng output para sa Markdown at notebook. Nireresolba ang mga relatibong path sa loob ng source maliban kung may prefix na ng source ang mga ito; ang default ay | Hindi `translations`. |
| `--include` | Isama ang mga path ng source na tumutugma sa glob na ito. Ulitin para sa maraming pattern. | Hindi |
| `--exclude` | Ibukod ang mga path ng source na tumutugma sa glob na ito. Ulitin para sa maraming pattern. | Hindi |
| `--context-file` | Mga tagubilin sa terminolohiya at estilo na UTF-8, inilalapat pagkatapos ng mga kinakailangang panuntunan sa pagpapanatili ng syntax. | Hindi |
| `--concurrency` | Pinakamaraming sabay-sabay na pagsasalin ng text file at | wika. Positibong integer; ang default ay/Hindi `1`. |
| `-u`, `--update` | Burahin ang mga kasalukuyang salin para sa mga piniling wika at muling likhain ang mga ito. | Hindi |
| `-img`, `--images` | Mga image file lamang ang isalin. | Hindi |
| `-md`, `--markdown` | Mga Markdown file lamang ang isalin. | Hindi |
| `-nb`, `--notebook` | Mga Jupyter notebook file lamang ang isalin. | Hindi |
| `-d`, `--debug` | I-enable ang pag-log ng debug sa console. | Hindi |
| `-s`, `--save-logs` | I-save ang mga log na nasa antas na DEBUG sa loob ng | Hindi `<root-dir>/logs/`. |
| `--json-events` | Isulat ang mga event ng progreso ng pagsasalin na nababasa ng makina bilang NDJSON. | Hindi |
| `--plan-json` | Sumulat ng naka-bersyong JSON na plano sa pagsasalin. Nananatili itong naka-enable habang | Hindi `--dry-run`. |
| `-x`, `--fix` | Muling isalin ang mga Markdown file na mababa ang kumpiyansa batay sa mga resulta ng nakaraang pagsusuri. | Hindi |
| `-c`, `--min-confidence` | Hangganan ng kumpiyansa para sa | . Ang default ay `--fix`Hindi `0.7`. |
| `--add-disclaimer`, `--no-disclaimer` | Magdagdag o mag-suppress ng mga disclaimer sa machine translation. Naka-enable ito bilang default sa CLI. | Hindi |
| `-f`, `--fast` | Hindi na ginagamit na mabilis na mode ng larawan. | Hindi |
| `-y`, `--yes`, `--non-interactive` | Awtomatikong kumpirmahin ang mga prompt; kapaki-pakinabang sa CI at mga agent run. | Hindi |
| `--repo-url` | URL ng repository na ginagamit sa paalala tungkol sa sparse-checkout sa talahanayan ng mga wika ng README. | Hindi |
| `--migrate-language-folders` | Palitan ang pangalan ng mga lumang alias folder, gaya ng | o `cn` , upang maging mga canonical na folder ng BCP 47. `tw`Hindi |
| `--dry-run` | Silipin ang paglilipat ng folder ng wika at mga pagtatantiya sa pagsasalin nang hindi nagsusulat ng mga file. | Kung walang ibinigay na flag ng uri, |

pinoproseso ang Markdown, mga notebook, at mga larawan. GPT-6.1 Terra sa Azure OpenAI ang default para sa mga larawan. `translate` I-configure ang Terra o pumili ng hiwalay na OCR [evaluate](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

## Suriin ang kalidad ng isinaling Markdown para sa isang wika.

babala "Eksperimental"

!!! ay eksperimental. Maaari itong gumamit ng mga pagsusuri sa kalidad na nakabatay sa panuntunan at LLM, nagsusulat ito ng mga resulta ng pagsusuri sa metadata ng pagsasalin, at maaaring magbago ang modelo ng pagmamarka at gawi sa metadata nito.
    `evaluate` Mga karaniwang halimbawa

```bash
evaluate -l "ko"
```

### Gumamit ng mas mahigpit na hangganan para sa mababang kumpiyansa:

Patakbuhin lamang ang mga pagsusuring nakabatay sa panuntunan:

```bash
evaluate -l "es" -c 0.8
```

Patakbuhin lamang ang mga pagsusuring nakabatay sa LLM:

```bash
evaluate -l "fr" -f
```

Mga Opsyon

```bash
evaluate -l "ja" -D
```

### Opsyon

| Kinakailangan | Paglalarawan | Oo |
| --- | --- | --- |
| `-l`, `--language-code` | Isang code ng wika na susuriin. Ginagawang normal ang mga alias code. | Hindi |
| `-r`, `--root-dir` | Root ng proyekto. Default ang kasalukuyang direktoryo. | Hindi |
| `-c`, `--min-confidence` | Hangganang ginagamit kapag inililista ang mga salin na mababa ang kumpiyansa. Ang default ay | Hindi `0.7`. |
| `-d`, `--debug` | I-enable ang pag-log ng debug. | Hindi |
| `-s`, `--save-logs` | I-save ang mga log na nasa antas na DEBUG sa loob ng | Hindi `<root-dir>/logs/`. |
| `-f`, `--fast` | Pagsusuring nakabatay lamang sa panuntunan. | Hindi |
| `-D`, `--deep` | Pagsusuring nakabatay lamang sa LLM. | Bilang default, |

gumagamit ng pagsusuring nakabatay sa panuntunan at LLM. Isinusulat ang mga resulta sa metadata ng pagsasalin at ibinubuod sa console. `evaluate` co-op-review

## Magpatakbo ng mga deterministikong pagsusuri sa pagpapanatili ng pagsasalin nang walang mga kredensyal ng API.

tala "Beta"

!!! ay isang beta na deterministikong command para sa pagsusuri. Hindi ito tumatawag sa mga model provider o nagsusulat ng mga file, ngunit maaaring magbago ang mga pagsusuri nito at ang schema ng output ng isyu.
    `co-op-review` Mga karaniwang halimbawa

```bash
co-op-review -l "ko"
```

### Suriin ang mga salin sa Korean at Japanese mula sa kasalukuyang direktoryo:

Suriin ang isang partikular na root ng proyekto:

```bash
co-op-review -l "ko ja"
```

Suriin lamang ang README pagkatapos magsalin ng README lamang:

```bash
co-op-review -l "fr" -r ./my-course
```

hindi nito pinapansin ang ibang dokumento at mga nested na README. Mabibigo ito kung nawawala ang root

```bash
translate -l "ko" --readme-only -y
co-op-review -l "ko" --readme-only --format github
```

`--readme-only` . Kapag pinagsama sa
`README.md` , README lamang ang susuriin nito `--changed-from`kapag nagbago ang source file na iyon. Hindi binabago ng pagsasalin ng README lamang ang source README
, kasama ang anumang marker ng pinagsasaluhang seksiyon.
Suriin lamang ang mga source file na nagbago kumpara sa isang base ref:

Mag-print ng output na Markdown na sumusunod sa GitHub para sa mga buod ng CI:

```bash
co-op-review -l "ko" --changed-from origin/main
```

Maglabas ng naka-bersyong ulat ng beripikasyon bilang JSON:

```bash
co-op-review -l "ko ja" --changed-from origin/main --format github
```

Mga Opsyon

```bash
co-op-review --source docs --output docs/i18n -l "ko" --format json
```

### Opsyon

| Kinakailangan | Paglalarawan | Hindi |
| --- | --- | --- |
| `-l`, `--language-code` | Code ng wikang susuriin. Maaaring ibigay nang maraming beses o bilang value na pinaghihiwalay ng espasyo. Bilang default, susuriin ang lahat ng natukoy na wika ng pagsasalin. | Hindi |
| `-r`, `--root-dir`, `--source` | Root ng source. Default ang kasalukuyang direktoryo. | Hindi |
| `--translations-dir`, `--output` | Direktoryo ng output ng pagsasalin. Ang default ay | sa loob ng source. `translations` Hindi |
| `--include` | Isama ang mga path ng source na tumutugma sa glob na ito. Ulitin para sa maraming pattern. | Hindi |
| `--exclude` | Ibukod ang mga path ng source na tumutugma sa glob na ito. Ulitin para sa maraming pattern. | Hindi |
| `--changed-from` | Git ref na ginagamit upang limitahan ang pagsusuri sa mga binagong source file. | Hindi |
| `--readme-only` | Suriin lamang ang root na | salin. `README.md` Hindi |
| `--format` | Format ng output: | , o `text`, `github`. Ang default ay `json`Sinusuri nito ang mga nawawala o lipas na salin, estruktura ng Markdown at notebook, mga protektadong literal na code, mga lokal na link, mga nawawala o nauulit na bloke ng prosa, at kahina-hinalang prosa sa Ingles na hindi nabago. `text`. |

`co-op-review` Mga deterministikong heuristic ang mga pagsusuri sa pagkakumpleto at hindi naisaling prosa; tinutukoy ng mga ito ang kahina-hinalang output ngunit
hindi pinatutunayan ang kalidad ng wika. Mga babala ang mga nawawalang link at kahina-hinalang prosa
bilang default; nagiging sanhi ng pagkabigo ng command ang mga problema sa estruktura, pagiging napapanahon, nawawalang bloke, at protektadong literal.
co-op-translator-mcp
Patakbuhin ang MCP server ng Co-op Translator para sa mga agent, editor, at client na katugma ng MCP.
Ang default na transport ay
. Tingnan ang gabay na

## MCP Server

para sa configuration ng client, mga tool, resource, at tala tungkol sa kaligtasan.

```bash
co-op-translator-mcp
```

Mga Opsyon `stdio`Opsyon [Kinakailangan](mcp.md) Paglalarawan

### Opsyon

| Kinakailangan | Paglalarawan | Paglalarawan |
| --- | --- | --- |
| `--transport` | Hindi | transport ng MCP: `stdio`, `streamable-http`, o `sse`. Default ay `stdio`. |

## migrate-links

Muling iproseso ang mga isinaling Markdown file at i-update ang mga link ng notebook upang tumuro ang mga ito sa mga isinaling notebook kapag mayroon.

```bash
migrate-links -l "ko ja"
```

### Mga karaniwang halimbawa

Silipin ang mga update sa link:

```bash
migrate-links -l "ko" --dry-run
```

Iproseso ang lahat ng sinusuportahang wika nang walang kumpirmasyon:

```bash
migrate-links -l "all" -y
```

Isulat muli lang ang mga link kapag may mga isinaling notebook:

```bash
migrate-links -l "ko" --no-fallback-to-original
```

### Mga opsyon

| Opsyon | Kinakailangan | Paglalarawan |
| --- | --- | --- |
| `-l`, `--language-codes` | Oo | Mga code ng wika na pinaghihiwalay ng mga puwang, o `"all"`. |
| `-r`, `--root-dir`, `--source` | Hindi | Root ng pinagmulan. Default ay ang kasalukuyang direktoryo. |
| `--translations-dir`, `--output` | Hindi | Direktoryo ng output ng pagsasalin. Default ay `translations` sa ilalim ng pinagmulan. |
| `--include` | Hindi | Isama ang mga path ng pinagmulan na tumutugma sa glob na ito. Ulitin para sa maraming pattern. |
| `--exclude` | Hindi | Ibukod ang mga path ng pinagmulan na tumutugma sa glob na ito. Ulitin para sa maraming pattern. |
| `--image-dir` | Hindi | Direktoryo ng mga isinaling larawan na kaugnay sa root. Default ay `translated_images`. |
| `--dry-run` | Hindi | Ipakita ang mga file na mababago sana nang hindi nagsusulat ng mga update. |
| `--fallback-to-original`, `--no-fallback-to-original` | Hindi | Gamitin ang mga link ng orihinal na notebook kapag nawawala ang mga isinaling notebook. Pinagana bilang default. |
| `-d`, `--debug` | Hindi | Paganahin ang pag-log ng debug. |
| `-s`, `--save-logs` | Hindi | I-save ang mga log na antas DEBUG sa ilalim ng `<root-dir>/logs/`. |
| `-y`, `--yes`, `--non-interactive` | Hindi | Awtomatikong kumpirmahin ang mga prompt kapag pinoproseso ang lahat ng wika. |

## Mga schema na nababasa ng makina

May bersyon ang lahat ng pangalan ng schema. Maaaring magdagdag ng mga field sa loob ng isang
bersyon; dapat balewalain ng mga consumer ang mga field na hindi nila kinikilala.

- `co-op.translation.plan.v1` naglalaman ng `source`, `output`, `include`,
  `exclude`, `languages`, `new_files`, `outdated_files`, `current_files`,
  `estimated_words`, `estimated_tokens`, at `api_required`. Bawat item ng file
  ay may `file` at `language`. Binabalot ng mga API plan na may maraming root ang mga indibidwal na plan sa
  `plans`.
- `co-op.translation.event.v1` ay isang JSON object sa bawat linya ng NDJSON. Bawat event
  ay may `schema`, `type`, `run_id`, at `timestamp`. Depende sa `type`, maaari itong
  maglaman ng `file`, `language`, `block`, `attempt`, progreso ng yugto, mga token
  at mga pagtatantya ng salita, o panghuling `translated` at `failed` bilang. Hindi kailanman naglalaman ang mga event ng
  mga kredensyal, sikreto ng provider, prompt, o isinaling nilalaman ng dokumento
  .
- `co-op.translation.verification.v1` naglalaman ng nalutas na root, mga source file,
  mga wika, status, bilang ng isyu, mga Boolean ng beripikasyon, at mga tala ng isyu.
  Saklaw ng mga Boolean ng beripikasyon ang pagiging napapanahon ng pinagmulan, istruktura ng Markdown,
  heuristiko ng pagkakumpleto, mga literal na dapat protektahan, at mga link.

## Mga exit code

Ginagamit ng mga command para sa automation ang mga process exit code na ito:

| Code | Kahulugan |
| ---: | --- |
| `0` | Tagumpay. |
| `1` | Mga natuklasan sa beripikasyon, kabilang ang nabigong ulat ng beripikasyon. |
| `2` | Bahagyang pagkabigo sa pagsasalin matapos makumpleto ang ibang mga file. |
| `3` | Di-wastong configuration o mga path, o walang kinakailangang setup ng provider. |
| `4` | Nakamamatay na pagkabigo sa pagpapatupad. |

Nilalaktawan ang matagumpay na mga file na walang pagbabago batay sa mga hash ng pinagmulan ng mga ito, kaya ang
naputol na pagpapatakbo ay nagpapatuloy sa antas ng file. Susubukang muli ang mga nabigong file sa
susunod na pagpapatakbo. Kasalukuyang hindi magagamit ang naka-save na estado ng pagpapatuloy sa antas ng block.

Pinoprotektahan ng pagsasalin ng Markdown ang naka-fence, naka-indent, at inline na code bago tumawag sa modelo.
Pinoprotektahan din nito ang mga HTTP(S) URL, mga destinasyon ng fragment sa GitHub, mga destinasyon ng link sa Markdown
at larawan, at mga `href`/`src` attribute ng HTML. Nananatiling maisasalin ang mga label na nababasa ng tao
at teksto. Panatilihin ang mga pangalan ng environment variable
mga command, path, pangalan ng produkto, at identifier ng programming sa mga span ng code
o magdagdag ng mga tahasang panuntunan sa pagpapanatili gamit ang `--context-file`.

## Kapaligiran

Kapag nangangailangan ng mga kredensyal ng provider ang isang command, i-configure ang isa sa mga set ng provider na ito. `translate --dry-run` at `co-op-review` ay hindi nangangailangan ng mga kredensyal ng provider:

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

Ang default para sa mga larawan ay [GPT-6.1 Terra sa Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Para gumamit na lang ng hiwalay na OCR, i-configure ang Document Intelligence Read gaya ng sumusunod.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

## Layout ng output

Isinusulat ang mga pagsasalin ng teksto sa ilalim ng:

```text
translations/<language-code>/<original-path>
```

Isinusulat ang output ng mga isinaling larawan sa ilalim ng:

```text
translated_images/<language-code>/<original-path>
```

Halimbawa, ang pagsasalin ng `README.md` at `docs/setup.md` sa Korean ay magbubunga ng:

```text
translations/ko/README.md
translations/ko/docs/setup.md
```

## Mga Halimbawa ng CLI na Kopyahin at I-paste

Isalin ang Markdown sa tatlong wika:

```bash
translate -l "ko ja fr" -md
```

Isalin ang mga notebook lamang:

```bash
translate -l "zh-CN" -nb
```

Isalin ang mga larawan lamang:

```bash
translate -l "pt-BR" -img
```

Silipin ang pagsasalin ng Markdown nang hindi nagsusulat ng mga file:

```bash
translate -l "de es" -md --dry-run
```

Ayusin ang mga pagsasalin ng Markdown na mababa ang kumpiyansa:

```bash
evaluate -l "ko" -c 0.8
translate -l "ko" --fix -c 0.8 -md
```

Patakbuhin ang pagsasalin ng Markdown na angkop para sa CI:

```bash
translate -l "ko ja" -md -y -s
```

Suriin ang isinaling output:

```bash
co-op-review -l "ko ja"
```

Silipin ang paglilipat ng link:

```bash
migrate-links -l "ko" --dry-run
```
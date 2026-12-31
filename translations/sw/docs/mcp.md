# Seva ya MCP

Co-op Translator inajumuisha seva ya Model Context Protocol kwa ajili ya mawakala, wahariri na wateja wanaooana na MCP.

Kwa usanidi wa kawaida wa ndani, watumiaji hawahitaji kuendesha seva tofauti wenyewe. Wan sanidi mteja wao wa MCP, na mteja huanzisha `co-op-translator-mcp` kiotomatiki kupitia `stdio` inapohitaji zana za Co-op Translator.

Ikiwa unachagua kati ya CLI, Python API na MCP, anza na [Chagua Mtiririko Wako wa Kazi](workflows.md).

Tumia MCP wakati wakala au kihariri kinapaswa kuita Co-op Translator moja kwa moja:

| Lengo la mtumiaji | Zana za MCP |
| --- | --- |
| Tafsiri hati moja ya Markdown, daftari au picha | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| Tafsiri maudhui ya Markdown au daftari kwa kutumia modeli ya wakala mwenyeji | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Andika upya viungo vya Markdown au daftari lililotafsiriwa baada ya kuchagua njia ya matokeo | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Tafsiri hazina nzima kama CLI | `run_translation`, `translate_project` |
| Kagua matokeo yaliyotafsiriwa bila kitambulisho cha LLM | `run_review` |
| Kagua uwezo na hali ya mazingira | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

Seva ya MCP hufunika Python API ileile ya umma iliyoandikwa katika [Python API](api.md). Zana zinazotumia watoa huduma hutumia watoa huduma wale wale waliowekwa kama CLI na Python API. Zana zinazosaidiwa na wakala huandaa vipande ili wakala mwenyeji wa MCP avitafsiri, kisha hutumia Co-op Translator kuunda upya Markdown au daftari la mwisho.

## Hatua ya 1: Sakinisha na Usanidi Co-op Translator

Sakinisha Co-op Translator katika mazingira ya Python ambayo mteja wako wa MCP atatumia:

```bash
pip install co-op-translator
```

Kwa uendelezaji wa ndani kutoka kwenye hazina hii, sakinisha kifurushi katika hali ya editable:

```bash
pip install -e .
```

Chagua hali ya tafsiri ambayo mteja wako wa MCP atatumia:

| Hali | Tumia hii kwa | Vitambulisho |
| --- | --- | --- |
| Inayotumia watoa huduma | Co-op Translator huita `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, au `run_translation`. | Tafsiri inahitaji Azure OpenAI, OpenAI au Anthropic. Tafsiri ya picha pia inahitaji mtoa huduma wa picha. |
| Inayosaidiwa na wakala | Wakala mwenyeji wa MCP hutafsiri vipande vilivyorejeshwa na `start_markdown_agent_translation` au `start_notebook_agent_translation`. | Hakuna vitambulisho vya mtoa huduma wa LLM wa Co-op Translator vinavyohitajika kwa vipande vya Markdown au daftari. Tafsiri ya picha bado haijajumuishwa katika hali inayosaidiwa na wakala. |

Ikiwa unaanza na tafsiri ya Markdown au daftari ndani ya wakala kama Codex au Claude Code, anza na hali inayosaidiwa na wakala. Tumia hali inayotumia watoa huduma unapotaka Co-op Translator yenyewe iwaite watoa huduma uliosanidi, unapotafsiri picha, au unapoendesha tafsiri ya kiwango cha hazina kama CLI.

Sanidi mtoa huduma mmoja kwa mitiririko ya kazi inayotumia watoa huduma:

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

Picha hutumia chaguomsingi ya [GPT-6.1 Terra kwenye Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Ili badala yake utumie OCR tofauti, sanidi Document Intelligence Read kama ifuatavyo.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! dokezo
    Hali inayosaidiwa na wakala kwa sasa inajumuisha Markdown na visanduku vya Markdown vya daftari. Tafsiri ya picha bado hutumia mchakato wa picha unaotumia watoa huduma pamoja na mtoa huduma wa picha aliyechaguliwa.

## Hatua ya 2: Sanidi Mteja Wako wa MCP

Kwa usanidi wa kawaida wa ndani wa `stdio` , ongeza Co-op Translator kwenye usanidi wa mteja wako wa MCP. Mteja ataanzisha na kusimamisha mchakato kiotomatiki.

Usanidi wa kifurushi kilichosakinishwa:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "co-op-translator-mcp",
      "args": []
    }
  }
}
```

Usanidi wa nakala ya msimbo wa chanzo kwenye Windows:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "C:\\Users\\you\\dev\\co-op-translator\\.venv\\Scripts\\python.exe",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "C:\\Users\\you\\dev\\co-op-translator"
    }
  }
}
```

Usanidi wa nakala ya msimbo wa chanzo kwenye macOS au Linux:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "/Users/you/dev/co-op-translator/.venv/bin/python",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "/Users/you/dev/co-op-translator"
    }
  }
}
```

Baada ya kubadilisha usanidi wa mteja wa MCP, anzisha upya au pakia upya mteja ili aweze kutambua seva mpya.

## Hatua ya 3: Thibitisha Seva Katika Mteja

Mwambie mteja wa MCP aorodheshe zana zinazopatikana, au kwanza uite mojawapo ya visaidizi vya kusoma pekee:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

Ukaguzi muhimu wa kwanza:

| Zana | Cha kukagua |
| --- | --- |
| `get_api_overview` | Huthibitisha kuwa seva inafikika na huonyesha mitiririko ya kazi inayopatikana. |
| `list_supported_languages` | Huthibitisha kuwa data ya lugha iliyofungashwa inaweza kupakiwa. |
| `get_configuration_status` | Huthibitisha upatikanaji wa watoa huduma wa LLM na Vision bila kufichua thamani za siri. |

## Hatua ya 4: Chagua Mtiririko wa Kazi

### Tafsiri Faili au Hati Binafsi

Tumia zana za maudhui zinazotumia watoa huduma wakati mteja wa MCP tayari una maudhui ya hati au njia ya picha na Co-op Translator inapaswa kuwaita watoa huduma wa tafsiri uliosanidi.

Kwa Markdown:

1. Ite `translate_markdown_content` ukiwa na `document`, `language_code`, na kwa hiari `source_path`.
2. Ikiwa matokeo yaliyotafsiriwa yataandikwa kwenye mpangilio wa matokeo ya Co-op Translator, ite `rewrite_markdown_paths`.
3. Mruhusu mteja aandike au arejeshe ya mwisho `content`.

Kwa daftari:

1. Ite `translate_notebook_content` ukiwa na JSON ya daftari na `language_code`.
2. Ite `rewrite_notebook_paths` ikiwa viungo vya daftari lililotafsiriwa vinahitaji kurekebishwa kwa njia lengwa.
3. Andika au urejeshe JSON ya daftari ya mwisho.

Kwa picha:

1. Ite `translate_image_content` ukiwa na `image_path`, `language_code`, na kwa hiari `root_dir` au `fast_mode`.
2. Soma iliyorejeshwa `data_base64` na `mime_type`.
3. Ikiwa `output_path` imetolewa, picha iliyotafsiriwa pia huhifadhiwa kwenye njia hiyo.

Zana za maudhui hazifanyi ugunduzi wa mradi, masasisho ya metadata, kanusho, wala uandishi upya wa njia kiotomatiki. Ikiwa unataka wakala mwenyeji atafsiri vipande vya Markdown au daftari bila vitambulisho vya mtoa huduma wa LLM wa Co-op Translator, tumia mtiririko wa kazi unaosaidiwa na wakala hapa chini.

### Tafsiri kwa Kutumia Modeli ya Wakala Mwenyeji

Tumia zana zinazosaidiwa na wakala unapotaka wakala mwenyeji wa MCP, kama vile msaidizi wa uandishi wa msimbo, atoe maandishi yaliyotafsiriwa badala ya kusanidi mtoa huduma wa LLM kwa Co-op Translator.

Katika mteja wa MCP unaotumia gumzo, kwa kawaida huhitaji kuandika mwenyewe JSON ya zana. Mwombe wakala atumie mtiririko wa kazi unaosaidiwa na wakala:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

Kwa daftari, tumia muundo uleule:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

Ikiwa mteja wako wa MCP anaunga mkono vidokezo vya seva, tumia `agent_assisted_markdown_translation_prompt` ili mteja apakie maagizo yale yale ya mtiririko wa kazi.

Kwa Markdown:

1. Ite `start_markdown_agent_translation` ukiwa na `document`, `language_code`, na kwa hiari `source_path`.
2. Tafsiri kila kipande kilichorejeshwa ndani ya wakala mwenyeji kwa kufuata kipande `prompt`.
3. Ite `finish_markdown_agent_translation` ukiwa na ya awali `job` na vipande vilivyotafsiriwa kwa kutumia `chunk_id` na `translated_text`.
4. Ikiwa maudhui yataandikwa kwenye njia lengwa iliyotafsiriwa, ite `rewrite_markdown_paths`.

Kwa daftari:

1. Ite `start_notebook_agent_translation` ukiwa na JSON ya daftari na `language_code`.
2. Tafsiri kila kipande kilichorejeshwa ndani ya wakala mwenyeji.
3. Ite `finish_notebook_agent_translation` ukiwa na ya awali `job` na vipande vilivyotafsiriwa.
4. Ite `rewrite_notebook_paths` ikiwa viungo vya daftari lililotafsiriwa vinahitaji kurekebishwa kulingana na njia lengwa.

Zana zinazosaidiwa na wakala haziiti mtoa huduma wa LLM aliyesanidiwa kutoka ndani ya Co-op Translator. Wakala mwenyeji ndiye anayehusika na kutafsiri vipande vilivyorejeshwa. Co-op Translator hushughulikia ugawaji wa Markdown katika vipande, uhifadhi wa vishikilia nafasi, uundaji upya wa frontmatter, ubadilishaji wa visanduku vya daftari, na urekebishaji wa kawaida baada ya tafsiri.

### Tafsiri Hazina Nzima

Tumia `run_translation` wakati mtumiaji anapotaka Co-op Translator ifanye kazi kama `translate` CLI.

Tafsiri ya hazina hutumia chaguomsingi ya `dry_run=true` ili wakala aweze kukagua wigo kabla ya kubadilisha faili:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

Matokeo ya `run_translation` yanajumuisha safu ya `events` yenye matukio ya maendeleo yaliyo na matoleo. Wateja wa MCP wanapaswa kutumia sehemu kama
`co-op.translation.event.v1` na
kama `type`, `stage_key`, `completed`, `total`, na `current_path` badala ya
kuchanganua maandishi ya dashibodi yaliyonaswa. Pitisha `json_events_path` ili pia kuandika matukio hayo
kwenye faili ya NDJSON.

Ili kuruhusu uandishi, mpigaji lazima aweke vyote viwili `dry_run=false` na `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` hutolewa kama jina lingine la uoanifu la `run_translation`.

### Kagua Matokeo Yaliyotafsiriwa

Tumia `run_review` kwa ukaguzi thabiti usiohitaji vitambulisho vya LLM au Vision:

!!! dokezo "Beta"
    MCP hutoa API ya beta ya `run_review` . Ni salama kwa mitiririko ya kazi ya ukaguzi wa kusoma pekee, lakini ukaguzi na miundo ya hitilafu inaweza kubadilika.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

Matokeo yanajumuisha maandishi yaliyorekodiwa na muhtasari wa ukaguzi ulioundwa, inapopatikana.

## Uendeshaji wa Seva kwa Mkono

Uendeshaji wa mkono ni hasa kwa utatuzi wa hitilafu au kwa usafirishaji unaofanya kazi kama seva zinazoendelea kwa muda mrefu.

Tatua hitilafu kwenye seva chaguomsingi ya stdio:

```bash
co-op-translator-mcp
```

Endesha kutoka kwenye nakala ya msimbo wa chanzo:

```bash
python -m co_op_translator.mcp.server
```

Endesha seva ya HTTP au SSE inayotumika kwa muda mrefu:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

Kwa miunganisho ya ndani ya wahariri na mawakala, pendelea usanidi wa `stdio` unaosimamiwa na mteja katika Hatua ya 2.

## Zana

| Zana | Madhumuni | Huandika faili |
| --- | --- | --- |
| `translate_markdown_content` | Tafsiri mfuatano wa Markdown. | Hapana |
| `translate_notebook_content` | Tafsiri visanduku vya Markdown katika JSON ya daftari. | Hapana |
| `translate_image_content` | Tafsiri maandishi katika picha moja na urudishe data ya picha ya base64. | Si lazima, hutumika tu ikiwa `output_path` imetolewa |
| `start_markdown_agent_translation` | Andaa vipande vya Markdown ili wakala mwenyeji avitafsiri bila vitambulisho vya LLM vya Co-op Translator. | Hapana |
| `finish_markdown_agent_translation` | Unda upya Markdown kutoka kwa vipande vilivyotafsiriwa na wakala mwenyeji. | Hapana |
| `start_notebook_agent_translation` | Andaa vipande vya visanduku vya Markdown vya daftari ili wakala mwenyeji avitafsiri. | Hapana |
| `finish_notebook_agent_translation` | Unda upya JSON ya daftari kutoka kwa vipande vilivyotafsiriwa na wakala mwenyeji. | Hapana |
| `rewrite_markdown_paths` | Andika upya njia za mwili wa Markdown na frontmatter kwa ajili ya lengwa lililotafsiriwa. | Hapana |
| `rewrite_notebook_paths` | Andika upya njia zilizo ndani ya visanduku vya Markdown vya daftari. | Hapana |
| `run_translation` | Endesha tafsiri ya kiwango cha mradi kama CLI. | Ndiyo, wakati `dry_run=false` na `confirm_write=true` |
| `translate_project` | Jina lingine la uoanifu la `run_translation`. | Ndiyo, wakati `dry_run=false` na `confirm_write=true` |
| `run_review` | Endesha ukaguzi thabiti. | Hapana |
| `get_configuration_status` | Ripoti watoa huduma wa LLM na Vision waliosanidi bila kufichua siri. | Hapana |
| `list_supported_languages` | Orodhesha misimbo ya lugha lengwa inayotumika. | Hapana |
| `get_api_overview` | Eleza mitiririko ya kazi na zana za MCP zinazopatikana. | Hapana |

## Rasilimali

| URI ya rasilimali | Madhumuni |
| --- | --- |
| `co-op://api` | Muhtasari wa JSON wa mitiririko ya kazi na zana. |
| `co-op://supported-languages` | Orodha ya JSON ya misimbo ya lugha inayotumika. |
| `co-op://configuration` | Muhtasari wa JSON wa upatikanaji wa watoa huduma bila siri. |

## Vidokezo

| Kidokezo | Madhumuni |
| --- | --- |
| `translate_markdown_document_prompt` | Elekeza mteja wa MCP katika kutafsiri maudhui pamoja na uandishi upya wa hiari wa njia. |
| `agent_assisted_markdown_translation_prompt` | Elekeza mteja wa MCP katika kutafsiri Markdown kwa kutumia wakala mwenyeji bila vitambulisho vya mtoa huduma wa LLM vya Co-op Translator. |
| `translate_repository_prompt` | Elekeza mteja wa MCP katika tafsiri ya hazina inayoanza na uendeshaji wa majaribio. |

## Mifano ya Kunakili na Kubandika

Tafsiri maudhui ya Markdown:

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Hello\n\nWelcome to the course.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

Andika upya viungo vya Markdown vilivyotafsiriwa:

```json
{
  "tool": "rewrite_markdown_paths",
  "arguments": {
    "content": "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
    "source_path": "docs/guide.md",
    "target_path": "translations/ko/docs/guide.md",
    "policy": {
      "language_code": "ko",
      "root_dir": ".",
      "translations_dir": "translations",
      "translated_images_dir": "translated_images",
      "translation_types": ["markdown", "images"]
    }
  }
}
```

Tafsiri Markdown kwa kutumia modeli ya wakala mwenyeji:

```json
{
  "tool": "start_markdown_agent_translation",
  "arguments": {
    "document": "# Hello\n\nUse `pip install` to get started.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

Baada ya wakala mwenyeji kutafsiri kila kipande kilichorejeshwa, kamilisha kazi kwa kutumia `job` kitu kamili kilichorejeshwa na `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

Hakiki tafsiri ya hazina:

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": "ko",
    "root_dir": ".",
    "markdown": true,
    "dry_run": true
  }
}
```

## Utatuzi wa Hitilafu

| Tatizo | Cha kujaribu |
| --- | --- |
| Mteja wa MCP hawezi kupata `co-op-translator-mcp`. | Tumia njia kamili ya kitekelezo cha Python na `["-m", "co_op_translator.mcp.server"]` usanidi wa nakala ya msimbo wa chanzo. |
| Seva imeorodheshwa lakini tafsiri inashindwa. | Ite `get_configuration_status` na uthibitishe kuwa mtoa huduma wa LLM anapatikana. |
| Unataka kutafsiri Markdown au daftari bila vitambulisho vya mtoa huduma. | Tumia `start_markdown_agent_translation` / `finish_markdown_agent_translation` au zinazolingana za daftari ili wakala mwenyeji atafsiri vipande. |
| Tafsiri ya picha inashindwa. | Angalia vitambulisho vya mtoa huduma wa picha aliyechaguliwa na uite `get_configuration_status`. |
| Tafsiri ya hazina haiandiki faili. | Weka `dry_run=false` na `confirm_write=true` tu baada ya idhini ya wazi ya mtumiaji. |
| Mabadiliko kwenye usanidi wa mteja hayaonekani. | Anzisha upya au pakia upya mteja wa MCP. |

## Maelezo ya Usalama

- Miito ya zana za MCP inadhibitiwa na modeli ya programu mwenyeji, kwa hivyo tafsiri ya hazina hutumia uendeshaji wa majaribio kwa chaguomsingi.
- Tafsiri ya hazina nzima inaweza kuunda, kusasisha au kuondoa faili nyingi. Hitaji idhini ya wazi ya mtumiaji kabla ya kuweka `confirm_write=true`.
- Zana ya hali ya usanidi hairudishi kamwe funguo za API, vituo vya mwisho au thamani nyingine zozote za siri.
- Tafsiri ya picha hurejesha data ya picha ya base64. Picha kubwa zinaweza kutoa majibu makubwa ya zana.
- Zana zinazosaidiwa na wakala hurudisha vipande vya msimbo chanzo na maagizo kwa seva pangishi ya MCP. Zitumie tu kwa maudhui ambayo mtumiaji yuko tayari kuyatuma kwa modeli ya wakala ya seva pangishi hiyo.
# Amri za mtiririko wa kazi

Endesha amri kwa kutumia mazingira ya Python ya mradi na kutoka kwenye mzizi wa chanzo,
isipokuwa mzizi umebainishwa wazi. Badilisha lugha za mfano kwa
chaguo la mtumiaji.

## Tafsiri na ulandanishi wa hazina

Kwa Markdown na daftari za Jupyter katika `translations/<lang>/` mpangilio:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

Tumia `-md` tu wakati daftari hazijajumuishwa kwenye upeo. Bila bendera ya aina ya maudhui,
tafsiri inajumuisha picha na inahitaji usanidi wa Vision.
CLI ya ukaguzi hukagua Markdown na daftari kwa pamoja; tumia `run_review` pamoja na
aina zilizobainishwa wazi wakati ukaguzi finyu zaidi unahitajika. Ukaguzi huripoti hali ya kutoka isiyo sifuri
au huibua `RuntimeError` kupitia Python, inapopata hitilafu. Kagua
matatizo yaliyoripotiwa kabla ya kuyachukulia kama hitilafu ya utekelezaji.

Amri ya pili hufanya miito kwa mtoa huduma na kuandika faili. Uratibu wa kawaida
unaweza pia kusasisha majedwali ya lugha ya README, kuhamisha folda za zamani za lugha, na
kusafisha tafsiri zisizo na chanzo. Kagua tofauti ya mwisho. `-y` huondoa
vidokezo shirikishi; haipanui idhini ya mtumiaji.

Maendeleo yaliyopangwa hutumia `co-op.translation.event.v1`. Soma `type`, `stage_key`,
`language`, `current_path`, `completed`, na `total` zinapokuwepo. Hesabu ni
mahususi kwa hatua. Kagua makosa na ukaguzi wa mwisho, si tukio la mwisho pekee.
`--dry-run` haiandiki faili ya matukio.

Kwa mipangilio maalum, tumia API ya umma. Hii hufanya kazi bila kutegemea bendera mpya zaidi
za CLI za saraka ya matokeo:

```python
from co_op_translator.api import run_review, run_translation

settings = dict(
    language_codes="ko ja",
    root_dir="./docs",
    translations_dir="i18n",
    markdown=True,
)
run_translation(**settings, dry_run=True)
# After checking the preview, run these in the same environment:
run_translation(**settings, json_events_path="translation-events.ndjson")
run_translation(**settings, dry_run=True)
run_review(**settings)
```

Kagua mipangilio maalum kwa uangalifu: ikiwa uchunguzi unachukulia tafsiri zilizozalishwa
kama faili za chanzo, kagua ugunduzi na vizuizi kabla ya kutafsiri hesabu.
Usifute tafsiri wala kuzima aina nzima ya maonyo ili kufanya ukaguzi upite.

Kwa MCP iliyopo, ita `run_translation` kwa mipangilio ileile na
`dry_run=true`. Ili kutekeleza kazi ambazo tayari zimeidhinishwa, weka `dry_run=false` na
`confirm_write=true`. Kagua `ok`, `error`, na `events`. Tumia `run_review`
baadaye. Majina ya zana yanaweza kuwa na nafasi ya majina inayotegemea seva pangishi.

## Markdown inayosaidiwa na wakala

API ya umma ya Python na MCP hutumia mkataba uleule wa prepare/finish. Kwa Python,
hifadhi kazi na vipande vilivyotafsiriwa kama JSON ya UTF-8 nje ya uchanganuzi wa chanzo ikiwa
amri tofauti zinahitaji kushiriki hali. Usihifadhi hali ya kazi kwenye kumbukumbu pekee
kati ya michakato ya shell.

```python
from co_op_translator.api import (
    start_markdown_agent_translation,
    finish_markdown_agent_translation,
)

job = start_markdown_agent_translation(
    document=source_text,
    language_code="ko",
    source_path="docs/guide.md",
)
# Read job["chunks"]. Translate each chunk["source"] using chunk["prompt"].
# Keep every placeholder exactly as returned. Use chunk["id"] as chunk_id.
translated_chunks = [
    {"chunk_id": chunk_id, "translated_text": translated_text}
    for chunk_id, translated_text in completed_translations
]
result = finish_markdown_agent_translation(job, translated_chunks)
# Inspect result["warnings"], then use result["content"].
```

`source_text` na `completed_translations` hapo juu ni chanzo na tafsiri halisi
zilizotolewa na wakala wa seva pangishi. Sio mzunguko otomatiki wa mtoa huduma
. Ikiwa lengwa litabadilisha njia zinazohusiana, ita `rewrite_markdown_paths`
kabla ya kuhifadhi na kagua mifano ya msimbo iliyoandikwa upya:

```python
from co_op_translator.api import rewrite_markdown_paths

content = rewrite_markdown_paths(
    result["content"],
    source_path="docs/guide.md",
    target_path="translations/ko/docs/guide.md",
    policy={
        "language_code": "ko",
        "root_dir": ".",
        "translations_dir": "translations",
        "translation_types": ["markdown"],
    },
)
```

Kwa MCP, tuma maandishi kamili ya asili `job` na vipande vilivyotafsiriwa kwa
`finish_markdown_agent_translation`, kisha andika kilichorejeshwa `content`.

## Daftari zinazosaidiwa na wakala

Tumia `start_notebook_agent_translation(notebook, language_code, source_path)` na
`finish_notebook_agent_translation(job, translated_chunks)` badala yake. Tafsiri
vipande vya seli za Markdown vilivyorejeshwa. Hifadhi vitambulisho vya seli, msimbo, matokeo, idadi ya utekelezaji, na metadata ya daftari. Tumia
kwa njia zilizobadilishwa. `rewrite_notebook_paths` kwa njia zilizobadilishwa.
Matokeo ya finish huhifadhi mfuatano wa JSON ndani ya `result["notebook"]`; Markdown
hutumia `result["content"]`. Kagua `result["warnings"]`, changanua JSON ya daftari
na ulinganishe seli zisizo za Markdown na chanzo.

## Usanidi na marejeleo ya sasa

Tumia usanidi uliopo. Kazi za kundi za hazina zinahitaji vitambulisho vya Azure OpenAI, OpenAI au
Anthropic; maandishi ya picha pia yanahitaji Azure AI Vision. Hali ya wakala mwenyeji
iliyo hapo juu haitumii vitambulisho hivyo vya watoa huduma.

- [Usanidi wa mtoa huduma](https://azure.github.io/co-op-translator/configuration/)
- [API ya Python](https://azure.github.io/co-op-translator/api/)
- [Usanidi na zana za MCP](https://azure.github.io/co-op-translator/mcp/)
- [Marejeleo ya CLI](https://azure.github.io/co-op-translator/cli/)

Tazama usaidizi wa toleo lililosakinishwa na marejeleo haya ikiwa tabia itatofautiana.
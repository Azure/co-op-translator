# వర్క్‌ఫ్లో ఆదేశాలు

ప్రాజెక్ట్ Python వాతావరణాన్ని ఉపయోగించి, సోర్స్ రూట్‌ నుంచి ఆదేశాలను అమలు చేయండి,
స్పష్టమైన రూట్‌ను అందించినప్పుడు తప్ప. ఉదాహరణ భాషలను
వినియోగదారు ఎంపికతో భర్తీ చేయండి.

## రిపాజిటరీ అనువాదం మరియు సమకాలీకరణ

డిఫాల్ట్ `translations/<lang>/` లేఅవుట్‌లోని Markdown మరియు నోట్‌బుక్‌ల కోసం:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

మాత్రమే ఉపయోగించండి `-md` నోట్‌బుక్‌లు పరిధిలో లేనప్పుడు. కంటెంట్-టైప్ ఫ్లాగ్ లేకుండా,
అనువాదంలో చిత్రాలు కూడా ఉంటాయి, అలాగే Vision కాన్ఫిగరేషన్ అవసరం.
రివ్యూ CLI Markdown మరియు నోట్‌బుక్‌లను కలిపి తనిఖీ చేస్తుంది; ఉపయోగించండి `run_review` తో
మరింత పరిమితమైన సమీక్ష అవసరమైనప్పుడు స్పష్టమైన రకాలతో. లోపాలు కనుగొన్నప్పుడు రివ్యూ సున్నా కాని ఎగ్జిట్
స్థితిని ఇస్తుంది లేదా `RuntimeError` Python ద్వారా మినహాయింపును లేవనెత్తుతుంది. పరిశీలించండి
దీన్ని అమలు వైఫల్యంగా పరిగణించే ముందు నివేదించిన సమస్యలను.

రెండవ ఆదేశం ప్రొవైడర్ కాల్స్ చేస్తుంది, ఫైళ్లను రాస్తుంది. సాధారణ ఆర్కెస్ట్రేషన్
README భాషా పట్టికలను కూడా నవీకరించవచ్చు, పాత భాషా ఫోల్డర్‌లను మార్చవచ్చు, మరియు
అనాథ అనువాదాలను తొలగించవచ్చు. చివరి diff‌ను పరిశీలించండి. `-y` పరస్పర చర్య కోసం అడిగే
ప్రాంప్ట్‌లను తొలగిస్తుంది; ఇది వినియోగదారు అనుమతిని విస్తరించదు.

నిర్మిత పురోగతి `co-op.translation.event.v1`కోసం ఉపయోగిస్తుంది. చదవండి `type`, `stage_key`,
`language`, `current_path`, `completed`, మరియు `total` అందుబాటులో ఉన్నప్పుడు. లెక్కలు
దశకు ప్రత్యేకమైనవి. చివరి ఈవెంట్‌ను మాత్రమే కాకుండా, లోపాలు మరియు చివరి సమీక్షను పరిశీలించండి.
`--dry-run` ఈవెంట్ ఫైల్‌ను రాయదు.

అనుకూల లేఅవుట్‌ల కోసం పబ్లిక్ APIని ఉపయోగించండి. కొత్త CLI అవుట్‌పుట్-డైరెక్టరీ ఫ్లాగ్‌లపై
ఆధారపడకుండా ఇది పనిచేస్తుంది:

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

అనుకూల లేఅవుట్‌లను జాగ్రత్తగా సమీక్షించండి: ఒక డయాగ్నస్టిక్ రూపొందించిన అనువాదాలను
సోర్స్ ఫైళ్లుగా పరిగణిస్తే, ఆ లెక్కను అర్థం చేసుకునే ముందు గుర్తింపు, మినహాయింపులను పరిశీలించండి.
సమీక్ష విజయవంతం కావడానికి అనువాదాలను తొలగించవద్దు లేదా మొత్తం హెచ్చరిక తరగతిని అణచివేయవద్దు.

ఇప్పటికే ఉన్న MCP కోసం, కాల్ చేయండి `run_translation` అదే సెట్టింగ్‌లతో మరియు
`dry_run=true`ఇప్పటికే అధికారం పొందిన పనిని అమలు చేయడానికి, సెట్ చేయండి `dry_run=false` మరియు
`confirm_write=true`పరిశీలించండి `ok`, `error`మరియు `events`ఉపయోగించండి `run_review`
ఆ తర్వాత. టూల్ పేర్లకు హోస్ట్-నిర్దిష్ట నేమ్‌స్పేస్ ఉండవచ్చు.

## ఏజెంట్-సహాయక Markdown

పబ్లిక్ Python API మరియు MCP ఒకే prepare/finish ఒప్పందాన్ని ఉపయోగిస్తాయి. Python‌తో,
వేర్వేరు ఆదేశాలు స్థితిని పంచుకోవాలంటే, జాబ్‌ను మరియు అనువదించిన భాగాలను సోర్స్ స్కాన్‌ వెలుపల UTF-8 JSONగా
సేవ్ చేయండి. జాబ్ స్థితిని షెల్ ప్రక్రియల మధ్య కేవలం మెమరీలోనే ఉంచవద్దు
షెల్ ప్రక్రియల మధ్య.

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

`source_text` మరియు `completed_translations` పైనివి సోర్స్ మరియు వాస్తవ
హోస్ట్ ఏజెంట్ అందించిన అనువాదాలు. ఇవి స్వయంచాలక ప్రొవైడర్ లూప్ కావు.
గమ్యస్థానం సాపేక్ష పాత్‌లను మార్చితే, సేవ్ చేయడానికి ముందు కాల్ చేయండి `rewrite_markdown_paths`
మరియు తిరిగి రాసిన కోడ్ ఉదాహరణలను పరిశీలించండి:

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

MCPతో, పూర్తి అసలైన `job` మరియు అనువదించిన భాగాలను పంపండి
`finish_markdown_agent_translation`ఆపై తిరిగి వచ్చిన `content`.

## ఏజెంట్-సహాయక నోట్‌బుక్‌లు

ఉపయోగించండి `start_notebook_agent_translation(notebook, language_code, source_path)` మరియు
`finish_notebook_agent_translation(job, translated_chunks)` బదులుగా. అనువదించండి
తిరిగి వచ్చిన Markdown-సెల్ భాగాలను. సెల్ IDలు, కోడ్, అవుట్‌పుట్‌లు, అమలు లెక్కలు, నోట్‌బుక్ మెటాడేటాను అలాగే ఉంచండి. ఉపయోగించండి
మారిన పాత్‌ల కోసం. `rewrite_notebook_paths` మారిన పాత్‌ల కోసం.
finish ఫలితం JSON స్ట్రింగ్‌ను ఇందులో నిల్వ చేస్తుంది `result["notebook"]`; Markdown
ఉపయోగిస్తుంది `result["content"]`పరిశీలించండి `result["warnings"]`, నోట్‌బుక్‌ను పార్స్ చేసి
JSONను, Markdown కాని సెల్‌లను సోర్స్‌తో పోల్చండి.

## కాన్ఫిగరేషన్ మరియు ప్రస్తుత సూచన

ఇప్పటికే ఉన్న కాన్ఫిగరేషన్‌ను ఉపయోగించండి. రిపాజిటరీ బ్యాచ్‌లకు Azure OpenAI, OpenAI లేదా
Anthropic ఆధారాలు అవసరం; చిత్రాల్లోని టెక్స్ట్‌కు అదనంగా Azure AI Vision అవసరం. హోస్ట్
పై ఏజెంట్ మోడ్ ఆ ప్రొవైడర్ ఆధారాలను ఉపయోగించదు.

- [ప్రొవైడర్ కాన్ఫిగరేషన్](https://azure.github.io/co-op-translator/configuration/)
- [Python API](https://azure.github.io/co-op-translator/api/)
- [MCP సెటప్ మరియు టూల్స్](https://azure.github.io/co-op-translator/mcp/)
- [CLI సూచన](https://azure.github.io/co-op-translator/cli/)

ప్రవర్తన భిన్నంగా ఉన్నప్పుడు, ఇన్‌స్టాల్ చేసిన వెర్షన్ సహాయ సమాచారాన్ని మరియు ఈ సూచనలను చూడండి.
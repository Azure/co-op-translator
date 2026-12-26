# பணிச்செயல்முறை கட்டளைகள்

திட்டத்தின் Python சூழலையும் மூலக் கோப்பகத்திலிருந்தும் கட்டளைகளை இயக்கவும்,
வெளிப்படையாக வேறு மூலக் கோப்பகம் வழங்கப்படாவிட்டால். எடுத்துக்காட்டு மொழிகளுக்குப் பதிலாக
பயனர் தேர்ந்தெடுத்த மொழிகளைப் பயன்படுத்தவும்.

## களஞ்சிய மொழிபெயர்ப்பும் ஒத்திசைவும்

இயல்புநிலை அமைப்பில் உள்ள Markdown மற்றும் நோட்புக்குகளுக்கு `translations/<lang>/` அமைப்பு:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

இவற்றை மட்டும் பயன்படுத்தவும் `-md` நோட்புக்குகள் வரம்புக்கு வெளியே இருக்கும்போது. உள்ளடக்க வகைக் கொடி இல்லையெனில்,
மொழிபெயர்ப்பில் படங்களும் அடங்கும்; இதற்கு Vision கட்டமைப்பு தேவை.
மதிப்பாய்வு CLI Markdown மற்றும் நோட்புக்குகளை ஒன்றாகச் சரிபார்க்கிறது; குறுகிய வரம்பில் `run_review` மதிப்பாய்வு தேவைப்பட்டால், குறிப்பிட்ட வகைகளைப் பயன்படுத்தவும். பிழைகளைக் கண்டறிந்தால் மதிப்பாய்வு பூஜ்ஜியமற்ற வெளியேற்ற
நிலையை வழங்கும், அல்லது பிழைகளை Python வழியாக இயக்கும்போது
எழுப்பும். அறிக்கையிடப்பட்ட சிக்கல்களைப் பார்வையிடவும்; `RuntimeError` அவற்றை இயக்கத் தோல்வியாகக் கருதுவதற்கு முன்.
அறிக்கையிடப்பட்ட சிக்கல்களைப் பார்வையிடவும்; அவற்றை இயக்கத் தோல்வியாகக் கருதுவதற்கு முன்.

இரண்டாவது கட்டளை வழங்குநர் அழைப்புகளைச் செய்து கோப்புகளை எழுதுகிறது. வழக்கமான ஒருங்கிணைப்பு
README மொழி அட்டவணைகளையும் புதுப்பிக்கலாம், பழைய மொழிக் கோப்புறைகளை மாற்றலாம், மேலும்
இணையற்ற மொழிபெயர்ப்புகளை நீக்கலாம். இறுதி வேறுபாட்டைப் பார்வையிடவும். `-y` ஊடாடும்
கேள்விகளை நீக்குகிறது; அது பயனரின் அனுமதியை விரிவாக்காது.

கட்டமைக்கப்பட்ட முன்னேற்றம் பயன்படுத்துவது `co-op.translation.event.v1`. படிக்கவும் `type`, `stage_key`,
`language`, `current_path`, `completed`, மற்றும் `total` இருந்தால். எண்ணிக்கைகள்
கட்டத்துக்கு ஏற்ப மாறும். கடைசி நிகழ்வை மட்டும் நம்பாமல், பிழைகளையும் இறுதி மதிப்பாய்வையும் பார்வையிடவும்.
`--dry-run` நிகழ்வுக் கோப்பை எழுதாது.

தனிப்பயன் அமைப்புகளுக்கு, பொதுப் API-ஐப் பயன்படுத்தவும். இது CLI-யின் புதிய
வெளியீட்டுக் கோப்புறை கொடிகளைச் சார்ந்திருக்காமல் செயல்படும்:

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

தனிப்பயன் அமைப்புகளை கவனமாக மதிப்பாய்வு செய்யவும்: உருவாக்கப்பட்ட மொழிபெயர்ப்புகளை ஒரு கண்டறிதல்
மூலக் கோப்புகளாகக் கருதினால், எண்ணிக்கையைப் புரிந்துகொள்வதற்கு முன் கோப்பு கண்டறிதலையும் விலக்குகளையும் பார்வையிடவும்.
மதிப்பாய்வை வெற்றியடையச் செய்வதற்காக மொழிபெயர்ப்புகளை நீக்கவோ, எச்சரிக்கை வகை முழுவதையும் அடக்கவோ வேண்டாம்.

ஏற்கனவே உள்ள MCP-க்கு, இதை அழைக்கவும் `run_translation` அதே அமைப்புகளுடன், மேலும்
`dry_run=true`. ஏற்கனவே அங்கீகரிக்கப்பட்ட பணியை இயக்க, இதை அமைக்கவும் `dry_run=false` மற்றும்
`confirm_write=true`பார்வையிடவும் `ok`, `error`, மேலும் `events`. இதைப் பயன்படுத்தவும் `run_review`
பின்னர். கருவிப் பெயர்களில் ஹோஸ்ட் சார்ந்த பெயர்வெளி இருக்கலாம்.

## முகவர் உதவியுடன் Markdown

பொதுப் Python API மற்றும் MCP ஆகியவை ஒரே தயாரிப்பு/நிறைவு ஒப்பந்தத்தைப் பயன்படுத்துகின்றன. Python-இல்,
வேறுபட்ட கட்டளைகள் நிலையைப் பகிர வேண்டுமானால், வேலை மற்றும் மொழிபெயர்க்கப்பட்ட துண்டுகளை மூலக் கோப்பு தேடலுக்கு வெளியே UTF-8 JSON கோப்பாகச்
சேமிக்கவும். ஷெல் செயல்முறைகளுக்கு இடையே வேலை நிலையை நினைவகத்தில் மட்டும்
வைத்திருக்க வேண்டாம்.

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

`source_text` மற்றும் `completed_translations` மேலே உள்ளவை, ஹோஸ்ட் முகவர் வழங்கிய மூலமும் உண்மையான
மொழிபெயர்ப்புகளும் ஆகும். இவை தானியங்கி வழங்குநர்
சுழற்சி அல்ல. இலக்கு தொடர்புடைய பாதைகளை மாற்றினால், சேமிப்பதற்கு முன் `rewrite_markdown_paths`
அழைத்து, மாற்றியமைக்கப்பட்ட குறியீட்டு எடுத்துக்காட்டுகளைப் பார்வையிடவும்:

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

MCP-யுடன், முழுமையான அசல் உரையையும் `job` மொழிபெயர்க்கப்பட்ட துண்டுகளையும் அனுப்பவும்
`finish_markdown_agent_translation`, பின்னர் திரும்பப் பெறப்பட்டதை எழுதவும் `content`.

## முகவர் உதவியுடன் நோட்புக்குகள்

பயன்படுத்தவும் `start_notebook_agent_translation(notebook, language_code, source_path)` மற்றும்
`finish_notebook_agent_translation(job, translated_chunks)` அதற்குப் பதிலாக. திரும்பப் பெறப்பட்ட Markdown கலத் துண்டுகளை மொழிபெயர்க்கவும்.
கல அடையாளங்கள், குறியீடு, வெளியீடுகள், இயக்க எண்ணிக்கைகள், மற்றும் நோட்புக் மெட்டாடேட்டாவைப் பாதுகாக்கவும். மாற்றப்பட்ட பாதைகளுக்கு
பயன்படுத்தவும். `rewrite_notebook_paths` மாற்றப்பட்ட பாதைகளுக்கு இதைப் பயன்படுத்தவும்.
நிறைவு முடிவு JSON சரத்தை இதில் சேமிக்கிறது `result["notebook"]`; Markdown
பயன்படுத்துவது `result["content"]`. பார்வையிடவும் `result["warnings"]`, நோட்புக் JSON-ஐப் பாகுபடுத்தவும்
மேலும் Markdown அல்லாத கலங்களை மூலத்துடன் ஒப்பிடவும்.

## கட்டமைப்பும் தற்போதைய குறிப்புகளும்

ஏற்கனவே உள்ள கட்டமைப்பைப் பயன்படுத்தவும். களஞ்சியத் தொகுப்புகளுக்கு Azure OpenAI, OpenAI அல்லது
Anthropic நற்சான்றுகள் தேவை; பட உரைக்கு Azure AI Vision-உம் தேவை. மேலே உள்ள ஹோஸ்ட்
முகவர் முறை, அந்த வழங்குநர் நற்சான்றுகளைப் பயன்படுத்தாது.

- [வழங்குநர் கட்டமைப்பு](https://azure.github.io/co-op-translator/configuration/)
- [Python API](https://azure.github.io/co-op-translator/api/)
- [MCP அமைப்பும் கருவிகளும்](https://azure.github.io/co-op-translator/mcp/)
- [CLI குறிப்பு](https://azure.github.io/co-op-translator/cli/)

நடத்தை மாறுபட்டால், நிறுவப்பட்ட பதிப்பின் உதவியையும் இந்தக் குறிப்புகளையும் பார்க்கவும்.
# വർക്ക്‌ഫ്ലോ കമാൻഡുകൾ

പ്രോജക്റ്റിന്റെ Python പരിസരം ഉപയോഗിച്ചും സോഴ്‌സ് റൂട്ടിൽ നിന്നുമാണ് കമാൻഡുകൾ പ്രവർത്തിപ്പിക്കേണ്ടത്,
വ്യക്തമായി വേറൊരു റൂട്ട് നൽകിയിട്ടില്ലെങ്കിൽ. ഉദാഹരണത്തിലെ ഭാഷകൾ
ഉപയോക്താവ് തിരഞ്ഞെടുത്ത ഭാഷകൾകൊണ്ട് മാറ്റിസ്ഥാപിക്കുക.

## റിപ്പോസിറ്ററി വിവർത്തനവും സമന്വയവും

സ്ഥിരസ്ഥിതിയായ `translations/<lang>/` ലേഔട്ടിൽ:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

ഉപയോഗിക്കുക `-md` നോട്ട്ബുക്കുകൾ പരിധിയിൽപ്പെടാത്തപ്പോൾ മാത്രം. content-type ഫ്ലാഗ് നൽകിയില്ലെങ്കിൽ,
വിവർത്തനത്തിൽ ചിത്രങ്ങളും ഉൾപ്പെടും; Vision കോൺഫിഗറേഷൻ ആവശ്യമാണ്.
അവലോകന CLI Markdown-ഉം നോട്ട്ബുക്കുകളും ഒരുമിച്ച് പരിശോധിക്കുന്നു; ഉപയോഗിക്കുക `run_review` കൂടെ
കൂടുതൽ പരിമിതമായ അവലോകനം ആവശ്യമുള്ളപ്പോൾ വ്യക്തമായ തരങ്ങൾ. പിശകുകൾ കണ്ടെത്തിയാൽ അവലോകനം nonzero exit
സ്റ്റാറ്റസ് റിപ്പോർട്ട് ചെയ്യുകയോ, Python വഴി വിളിക്കുമ്പോൾ `RuntimeError` ഉയർത്തുകയോ ചെയ്യും. റിപ്പോർട്ട് ചെയ്ത പ്രശ്നങ്ങൾ പരിശോധിക്കുക;
ഇതിനെ ഒരു നിർവഹണ പരാജയമായി കണക്കാക്കുന്നതിന് മുമ്പ്.

രണ്ടാമത്തെ കമാൻഡ് പ്രൊവൈഡറിലേക്ക് അഭ്യർത്ഥനകൾ അയയ്ക്കുകയും ഫയലുകൾ എഴുതുകയും ചെയ്യുന്നു. സാധാരണ ഓർക്കസ്ട്രേഷൻ
README-യിലെ ഭാഷാ പട്ടികകൾ പുതുക്കുകയും, പഴയ ഭാഷാ ഫോൾഡറുകൾ മൈഗ്രേറ്റ് ചെയ്യുകയും,
അനാഥമായ വിവർത്തനങ്ങൾ നീക്കംചെയ്യുകയും ചെയ്യാം. അന്തിമ diff പരിശോധിക്കുക. `-y` ഇന്ററാക്ടീവ്
പ്രോംപ്റ്റുകൾ നീക്കംചെയ്യുന്നു; ഇത് ഉപയോക്താവിന്റെ അനുമതിയുടെ പരിധി വിപുലീകരിക്കുന്നില്ല.

ഘടനാപരമായ പുരോഗതി `co-op.translation.event.v1`ഉപയോഗിക്കുന്നു. വായിക്കുക `type`, `stage_key`,
`language`, `current_path`, `completed`, കൂടാതെ `total` ലഭ്യമാണെങ്കിൽ. എണ്ണങ്ങൾ
ഘട്ടത്തെ ആശ്രയിച്ചിരിക്കും. അവസാനത്തെ ഇവന്റ് മാത്രം നോക്കാതെ പിശകുകളും അന്തിമ അവലോകനവും പരിശോധിക്കുക.
`--dry-run` ഒരു ഇവന്റ് ഫയൽ എഴുതുന്നില്ല.

ഇഷ്ടാനുസൃത ലേഔട്ടുകൾക്കായി, പൊതുവായി ലഭ്യമായ API ഉപയോഗിക്കുക. പുതിയ
CLI ഔട്ട്പുട്ട്-ഡയറക്ടറി ഫ്ലാഗുകളെ ആശ്രയിക്കാതെ ഇത് പ്രവർത്തിക്കും:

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

ഇഷ്ടാനുസൃത ലേഔട്ടുകൾ സൂക്ഷ്മമായി അവലോകനം ചെയ്യുക: സൃഷ്ടിച്ച വിവർത്തനങ്ങളെ
ഡയഗ്നോസ്റ്റിക് സോഴ്‌സ് ഫയലുകളായി കണക്കാക്കുന്നുവെങ്കിൽ, എണ്ണത്തെ വ്യാഖ്യാനിക്കുന്നതിന് മുമ്പ് ഫയൽ കണ്ടെത്തലും ഒഴിവാക്കൽ ക്രമീകരണങ്ങളും പരിശോധിക്കുക.
അവലോകനം വിജയിപ്പിക്കുന്നതിനായി വിവർത്തനങ്ങൾ ഇല്ലാതാക്കുകയോ മുന്നറിയിപ്പുകളുടെ ഒരു വിഭാഗത്തെ മുഴുവനായി അടിച്ചമർത്തുകയോ ചെയ്യരുത്.

നിലവിലുള്ള MCP-ക്കായി, വിളിക്കുക `run_translation` അതേ ക്രമീകരണങ്ങളോടെ
`dry_run=true`ഇതിനകം അനുമതി നൽകിയ ജോലി നിർവഹിക്കാൻ, സജ്ജമാക്കുക `dry_run=false` കൂടാതെ
`confirm_write=true`പരിശോധിക്കുക `ok`, `error`, കൂടാതെ `events`. തുടർന്ന് ഉപയോഗിക്കുക `run_review`
ടൂൾ പേരുകൾക്ക് ഹോസ്റ്റ് അനുസരിച്ച് വ്യത്യസ്ത നെയിംസ്‌പേസ് ഉണ്ടായേക്കാം.

## ഏജന്റ് സഹായത്തോടെയുള്ള Markdown

പൊതുവായി ലഭ്യമായ Python API-യും MCP-യും ഒരേ prepare/finish കരാർ ഉപയോഗിക്കുന്നു. Python ഉപയോഗിക്കുമ്പോൾ,
ജോലിയും വിവർത്തനം ചെയ്ത ഭാഗങ്ങളും UTF-8 JSON ആയി, സോഴ്‌സ് സ്കാനിന് പുറത്തുള്ളിടത്ത്
സേവ് ചെയ്യുക, വേർതിരിച്ച കമാൻഡുകൾക്ക് അവസ്ഥ പങ്കിടേണ്ടതുണ്ടെങ്കിൽ. ഷെൽ
പ്രോസസ്സുകൾക്കിടയിൽ ജോലി നില മെമ്മറിയിൽ മാത്രം സൂക്ഷിക്കരുത്.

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

`source_text` യും `completed_translations` മുകളിലുള്ളവ ഹോസ്റ്റ് ഏജന്റ് നൽകിയ സോഴ്‌സും യഥാർത്ഥ
വിവർത്തനങ്ങളുമാണ്. ഇവ സ്വയമേവ പ്രവർത്തിക്കുന്ന പ്രൊവൈഡർ
ലൂപ്പല്ല. ലക്ഷ്യസ്ഥാനത്തിന്റെ മാറ്റം ആപേക്ഷിക പാതകളെ ബാധിക്കുന്നുവെങ്കിൽ, സേവ് ചെയ്യുന്നതിന് മുമ്പ് വിളിക്കുക `rewrite_markdown_paths`
ശേഷം, പുതുക്കിയ കോഡ് ഉദാഹരണങ്ങൾ പരിശോധിക്കുക:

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

MCP ഉപയോഗിക്കുമ്പോൾ, പൂർണ്ണമായ യഥാർത്ഥ `job` യും വിവർത്തനം ചെയ്ത ഭാഗങ്ങളും അയയ്ക്കുക
`finish_markdown_agent_translation`തുടർന്ന് ലഭിച്ചവ എഴുതുക `content`.

## ഏജന്റ് സഹായത്തോടെയുള്ള നോട്ട്ബുക്കുകൾ

ഉപയോഗിക്കുക `start_notebook_agent_translation(notebook, language_code, source_path)` യും
`finish_notebook_agent_translation(job, translated_chunks)` പകരം. വിവർത്തനം ചെയ്യുക
തിരികെ ലഭിച്ച Markdown സെൽ ഭാഗങ്ങൾ. സെൽ ID-കൾ, കോഡ്, ഔട്ട്പുട്ടുകൾ, നിർവഹണ
എണ്ണങ്ങൾ, നോട്ട്ബുക്ക് മെറ്റാഡാറ്റ എന്നിവ അതേപടി നിലനിർത്തുക. മാറ്റം വന്ന പാതകൾക്കായി ഉപയോഗിക്കുക `rewrite_notebook_paths` .
ഫിനിഷ് ഫലം JSON സ്ട്രിംഗ് ഇവിടെ സൂക്ഷിക്കുന്നു `result["notebook"]`; Markdown
ഉപയോഗിക്കുന്നത് `result["content"]`. പരിശോധിക്കുക `result["warnings"]`, നോട്ട്ബുക്ക്
JSON പാഴ്സ് ചെയ്യുക, Markdown അല്ലാത്ത സെല്ലുകൾ സോഴ്‌സുമായി താരതമ്യം ചെയ്യുക.

## കോൺഫിഗറേഷനും നിലവിലെ റഫറൻസും

നിലവിലുള്ള കോൺഫിഗറേഷൻ ഉപയോഗിക്കുക. റിപ്പോസിറ്ററി ബാച്ചുകൾക്ക് Azure OpenAI, OpenAI, അല്ലെങ്കിൽ
Anthropic ക്രെഡൻഷ്യലുകൾ ആവശ്യമാണ്; ചിത്രങ്ങളിലെ ടെക്സ്റ്റിന് Azure AI Vision-ഉം ആവശ്യമാണ്. മുകളിലെ ഹോസ്റ്റ്
ഏജന്റ് മോഡ് ആ പ്രൊവൈഡർ ക്രെഡൻഷ്യലുകൾ ഉപയോഗിക്കുന്നില്ല.

- [പ്രൊവൈഡർ കോൺഫിഗറേഷൻ](https://azure.github.io/co-op-translator/configuration/)
- [Python API](https://azure.github.io/co-op-translator/api/)
- [MCP സജ്ജീകരണവും ടൂളുകളും](https://azure.github.io/co-op-translator/mcp/)
- [CLI റഫറൻസ്](https://azure.github.io/co-op-translator/cli/)

പ്രവർത്തനരീതിയിൽ വ്യത്യാസമുണ്ടെങ്കിൽ, ഇൻസ്റ്റാൾ ചെയ്ത പതിപ്പിന്റെ help-ഉം ഈ റഫറൻസുകളും പരിശോധിക്കുക.
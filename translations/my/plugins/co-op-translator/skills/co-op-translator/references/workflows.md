# လုပ်ငန်းစဉ် command များ

ပရောဂျက်၏ Python ပတ်ဝန်းကျင်ကို အသုံးပြုပြီး source root မှ command များကို လုပ်ဆောင်ပါ၊
သတ်မှတ်ထားသော root ကို သီးခြားပေးထားခြင်းမရှိပါက။ ဥပမာထဲရှိ ဘာသာစကားများကို
အသုံးပြုသူ ရွေးချယ်ထားသည့် ဘာသာစကားများဖြင့် အစားထိုးပါ။

## Repository ဘာသာပြန်ခြင်းနှင့် ထပ်တူပြုခြင်း

ပုံမှန် `translations/<lang>/` layout ရှိ Markdown နှင့် notebooks များအတွက်-

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

notebooks များကို `-md` scope ပြင်ပတွင်ထားသည့်အခါမှသာ အသုံးပြုပါ။ content-type flag မပါလျှင်၊
ဘာသာပြန်မှုတွင် ပုံများပါဝင်ပြီး Vision configuration လိုအပ်သည်။
review CLI သည် Markdown နှင့် notebooks များကို အတူစစ်ဆေးသည်။ ပိုမိုကျဉ်းမြောင်းသော စစ်ဆေးမှုလိုအပ်ပါက `run_review` ကို
သတ်မှတ်ထားသော types များနှင့် အသုံးပြုပါ။ အမှားများတွေ့ပါက review သည် nonzero exit
status ကို ပြန်ပေးမည်၊ သို့မဟုတ် Python မှတစ်ဆင့် ခေါ်ယူပါက `RuntimeError` exception ကို ဖြစ်စေမည်။
၎င်းကို လုပ်ဆောင်မှုမအောင်မြင်ခြင်းဟု မယူဆမီ ဖော်ပြထားသော ပြဿနာများကို စစ်ဆေးပါ။

ဒုတိယ command သည် provider ခေါ်ဆိုမှုများ ပြုလုပ်ပြီး ဖိုင်များကို ရေးသားသည်။ ပုံမှန် orchestration
သည် README ရှိ ဘာသာစကားဇယားများကိုလည်း အပ်ဒိတ်လုပ်နိုင်ပြီး၊ ယခင်ပုံစံ language folders များကို ပြောင်းရွှေ့နိုင်ကာ
သီးကျန်နေသော ဘာသာပြန်များကို ရှင်းလင်းနိုင်သည်။ နောက်ဆုံး diff ကို စစ်ဆေးပါ။ `-y` သည် အပြန်အလှန်
မေးမြန်းမှုများကို ဖယ်ရှားပေးသည်။ သို့သော် အသုံးပြုသူ၏ ခွင့်ပြုချက်အတိုင်းအတာကို မတိုးချဲ့ပေးပါ။

ဖွဲ့စည်းပုံကျသော တိုးတက်မှုအချက်အလက်တွင် `co-op.translation.event.v1`ကို အသုံးပြုသည်။ `type`, `stage_key`,
`language`, `current_path`, `completed`ကို ဖတ်ပါ၊ `total` ရှိပါက ကိုလည်း ဖတ်ပါ။ အရေအတွက်များသည်
အဆင့်အလိုက် ကွဲပြားသည်။ နောက်ဆုံးဖြစ်ရပ်တစ်ခုတည်းကိုသာ မကြည့်ဘဲ အမှားများနှင့် နောက်ဆုံး review ကို စစ်ဆေးပါ။
`--dry-run` သည် event file ကို မရေးသားပါ။

စိတ်ကြိုက် layout များအတွက် အများသုံး API ကို အသုံးပြုပါ။ ပိုမိုသစ်လွင်သော
CLI output-directory flags များအပေါ် မှီခိုစရာမလိုဘဲ ဤနည်းလမ်းကို အသုံးပြုနိုင်သည်-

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

စိတ်ကြိုက် layout များ၏ review ကို ဂရုတစိုက်လုပ်ပါ။ diagnostic တစ်ခုက ထုတ်လုပ်ပြီးသား ဘာသာပြန်များကို
source files များဟု သတ်မှတ်ပါက၊ အရေအတွက်ကို အဓိပ္ပာယ်ဖော်မီ ရှာဖွေမှုနှင့် ချန်လှပ်မှုများကို စစ်ဆေးပါ။
review အောင်မြင်စေရန် ဘာသာပြန်များကို မဖျက်ပါနှင့်၊ သတိပေးချက်အမျိုးအစားတစ်ခုလုံးကိုလည်း မပိတ်ပါနှင့်။

ရှိပြီးသား MCP အတွက် `run_translation` ကို တူညီသော settings များဖြင့် ခေါ်ဆိုပြီး
`dry_run=true`ကို သတ်မှတ်ပါ။ ခွင့်ပြုချက်ရရှိပြီးသား လုပ်ဆောင်မှုကို လုပ်ဆောင်ရန် `dry_run=false` နှင့်
`confirm_write=true`ကို စစ်ဆေးပါ၊ ထို့နောက် `ok`, `error`နှင့် `events`ကို စစ်ဆေးပါ။ `run_review`
ပြီးနောက်တွင် အသုံးပြုပါ။ Tool အမည်များတွင် host သတ်မှတ်သည့် namespace ပါဝင်နိုင်သည်။

## Agent အကူအညီဖြင့် Markdown

အများသုံး Python API နှင့် MCP တို့သည် တူညီသော prepare//finish စာချုပ်ကို အသုံးပြုသည်။ Python ဖြင့် လုပ်ဆောင်ပါက၊
သီးခြား command များအကြား အခြေအနေကို မျှဝေရန်လိုအပ်လျှင် job နှင့် ဘာသာပြန်ထားသော chunks များကို source scan ပြင်ပရှိ UTF-8 JSON အဖြစ်
သိမ်းဆည်းပါ။ shell process များအကြား job အခြေအနေကို memory ထဲတွင်သာ
မသိမ်းဆည်းထားပါနှင့်။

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

`source_text` နှင့် `completed_translations` အထက်ပါအရာများသည် host agent က ပေးပို့သော source နှင့် အမှန်တကယ်
ဘာသာပြန်များဖြစ်သည်။ ၎င်းတို့သည် provider ကို အလိုအလျောက် ခေါ်ဆိုသည့် loop မဟုတ်ပါ။ destination က relative paths များကို ပြောင်းလဲစေပါက၊
ပြန်လည်ရေးသားထားသော code ဥပမာများကို စစ်ဆေးပြီးမှ သိမ်းဆည်းရန် `rewrite_markdown_paths`
ကို ခေါ်ပါ-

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

MCP ဖြင့် လုပ်ဆောင်ပါက မူရင်း `job` နှင့် ဘာသာပြန်ထားသော chunks အားလုံးကို
`finish_markdown_agent_translation`သို့ ပို့ပြီး၊ ထို့နောက် ပြန်ရလာသော `content`.

## Agent အကူအညီဖြင့် notebooks

အစား `start_notebook_agent_translation(notebook, language_code, source_path)` နှင့်
`finish_notebook_agent_translation(job, translated_chunks)` ကို အသုံးပြုပါ။ ပြန်ရလာသော Markdown-cell chunks များကို
ဘာသာပြန်ပါ။ cell IDs၊ code၊ outputs၊ execution အရေအတွက်များနှင့် notebook metadata များကို မပြောင်းလဲဘဲ ထိန်းသိမ်းပါ။ ပြောင်းထားသော paths များအတွက်
ကို အသုံးပြုပါ။ `rewrite_notebook_paths` သည်။
finish ရလဒ်တွင် JSON string ကို `result["notebook"]`တွင် သိမ်းဆည်းသည်။ Markdown
တွင် `result["content"]`ကို အသုံးပြုသည်။ `result["warnings"]`ကို စစ်ဆေးပြီး notebook
JSON ကို parse လုပ်ပါ၊ ထို့နောက် Markdown မဟုတ်သော cells များကို source နှင့် နှိုင်းယှဉ်ပါ။

## Configuration နှင့် လက်ရှိရည်ညွှန်းချက်များ

ရှိပြီးသား configuration ကို အသုံးပြုပါ။ Repository batch များအတွက် Azure OpenAI၊ OpenAI သို့မဟုတ်
Anthropic အထောက်အထားများ လိုအပ်သည်။ ပုံထဲရှိစာသားအတွက် Azure AI Vision လည်း လိုအပ်သည်။ အထက်ပါ host
agent mode သည် ထို provider အထောက်အထားများကို အသုံးမပြုပါ။

- [Provider configuration](https://azure.github.io/co-op-translator/configuration/)
- [Python API](https://azure.github.io/co-op-translator/api/)
- [MCP တပ်ဆင်ခြင်းနှင့် tools များ](https://azure.github.io/co-op-translator/mcp/)
- [CLI ရည်ညွှန်းချက်](https://azure.github.io/co-op-translator/cli/)

လုပ်ဆောင်ပုံကွဲပြားနေပါက ထည့်သွင်းထားသော version ၏ help နှင့် ဤရည်ညွှန်းချက်များကို ကြည့်ရှုပါ။
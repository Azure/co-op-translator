# MCP ဆာဗာ

Co-op Translator တွင် agent များ၊ editor များနှင့် MCP ကိုက်ညီသော client များအတွက် Model Context Protocol ဆာဗာ ပါဝင်သည်။

ပုံမှန် local စနစ်ထည့်သွင်းမှုတွင် အသုံးပြုသူများသည် သီးခြားဆာဗာတစ်ခုကို ကိုယ်တိုင်အမြဲဖွင့်ထားရန် မလိုပါ။ ၎င်းတို့သည် MCP client ကို ပြင်ဆင်သတ်မှတ်ပြီး၊ client က လိုအပ်သည့်အခါ `co-op-translator-mcp` အလိုအလျောက် `stdio` Co-op Translator ကိရိယာများကို အသုံးပြုရန် ၎င်းကို စတင်ပေးသည်။

CLI၊ Python API နှင့် MCP တို့အနက် ရွေးချယ်နေပါက [သင့်လုပ်ငန်းစဉ်ကို ရွေးချယ်ရန်](workflows.md).

agent သို့မဟုတ် editor က Co-op Translator ကို တိုက်ရိုက်ခေါ်သုံးစေလိုပါက MCP ကို အသုံးပြုပါ။

| အသုံးပြုသူ၏ ရည်ရွယ်ချက် | MCP ကိရိယာများ |
| --- | --- |
| Markdown စာရွက်စာတမ်း၊ notebook သို့မဟုတ် ပုံတစ်ပုံကို ဘာသာပြန်ရန် | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| host agent မော်ဒယ်ဖြင့် Markdown သို့မဟုတ် notebook အကြောင်းအရာကို ဘာသာပြန်ရန် | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| ထွက်ပေါက်လမ်းကြောင်းကို ရွေးချယ်ပြီးနောက် ဘာသာပြန်ထားသော Markdown သို့မဟုတ် notebook လင့်ခ်များကို ပြန်လည်ရေးရန် | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| CLI ကဲ့သို့ repository တစ်ခုလုံးကို ဘာသာပြန်ရန် | `run_translation`, `translate_project` |
| LLM အထောက်အထားများမပါဘဲ ဘာသာပြန်ထားသော ရလဒ်ကို စစ်ဆေးရန် | `run_review` |
| လုပ်ဆောင်နိုင်စွမ်းများနှင့် ပတ်ဝန်းကျင်အခြေအနေကို စစ်ဆေးရန် | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

MCP ဆာဗာသည် အောက်ပါနေရာတွင် မှတ်တမ်းတင်ထားသော တူညီသည့် အများပြည်သူသုံး Python API ကို ထုပ်ပိုးအသုံးပြုထားသည်။ [Python API](api.md). ပံ့ပိုးသူကို အသုံးပြုသော ကိရိယာများသည် CLI နှင့် Python API ကဲ့သို့ ပြင်ဆင်သတ်မှတ်ထားသော ပံ့ပိုးသူများကိုပင် အသုံးပြုသည်။ agent အကူအညီဖြင့် လုပ်ဆောင်သော ကိရိယာများသည် MCP host agent ဘာသာပြန်ရန် အပိုင်းများကို ပြင်ဆင်ပေးပြီး၊ ထို့နောက် Co-op Translator ကို အသုံးပြု၍ နောက်ဆုံး Markdown သို့မဟုတ် notebook ကို ပြန်လည်တည်ဆောက်သည်။

## အဆင့် ၁៖ Co-op Translator ကို ထည့်သွင်းပြီး ပြင်ဆင်သတ်မှတ်ရန်

သင့် MCP client အသုံးပြုမည့် Python ပတ်ဝန်းကျင်တွင် Co-op Translator ကို ထည့်သွင်းပါ။

```bash
pip install co-op-translator
```

ဤ repository မှ local ဖွံ့ဖြိုးရေးအတွက် package ကို editable mode ဖြင့် ထည့်သွင်းပါ။

```bash
pip install -e .
```

သင့် MCP client အသုံးပြုမည့် ဘာသာပြန်မုဒ်ကို ရွေးချယ်ပါ။

| မုဒ် | အသုံးပြုရန် အခြေအနေ | အထောက်အထားများ |
| --- | --- | --- |
| ပံ့ပိုးသူအခြေပြု | Co-op Translator က ခေါ်သုံးသည် `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`သို့မဟုတ် `run_translation`. | ဘာသာပြန်ရန် Azure OpenAI၊ OpenAI သို့မဟုတ် Anthropic လိုအပ်သည်။ ပုံဘာသာပြန်ရာတွင်လည်း ပုံပံ့ပိုးသူတစ်ဦး လိုအပ်သည်။ |
| agent အကူအညီဖြင့် | MCP host agent သည် အောက်ပါတို့မှ ပြန်ပေးသော အပိုင်းများကို ဘာသာပြန်သည်။ `start_markdown_agent_translation` သို့မဟုတ် `start_notebook_agent_translation`. | Markdown သို့မဟုတ် notebook အပိုင်းများအတွက် Co-op Translator LLM ပံ့ပိုးသူ၏ အထောက်အထားများ မလိုအပ်ပါ။ ပုံဘာသာပြန်ခြင်းကို agent အကူအညီဖြင့် လုပ်ဆောင်သောမုဒ်တွင် လောလောဆယ် မပံ့ပိုးသေးပါ။ |

Codex သို့မဟုတ် Claude Code ကဲ့သို့ agent အတွင်း Markdown သို့မဟုတ် notebook ဘာသာပြန်ခြင်းကို စတင်လုပ်ဆောင်မည်ဆိုပါက agent အကူအညီဖြင့် လုပ်ဆောင်သောမုဒ်ဖြင့် စတင်ပါ။ Co-op Translator ကိုယ်တိုင်က သင်ပြင်ဆင်သတ်မှတ်ထားသော ပံ့ပိုးသူများကို ခေါ်သုံးစေလိုသည့်အခါ၊ ပုံများကို ဘာသာပြန်သည့်အခါ သို့မဟုတ် CLI ကဲ့သို့ repository အဆင့် ဘာသာပြန်မှုကို လုပ်ဆောင်သည့်အခါ ပံ့ပိုးသူအခြေပြုမုဒ်ကို အသုံးပြုပါ။

ပံ့ပိုးသူအခြေပြု လုပ်ငန်းစဉ်များအတွက် ပံ့ပိုးသူတစ်ဦးကို ပြင်ဆင်သတ်မှတ်ပါ။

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

ပုံများအတွက် မူလသတ်မှတ်ချက်မှာ [Azure OpenAI ပေါ်ရှိ GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai). သီးခြား OCR ကို အသုံးပြုလိုပါက Document Intelligence Read ကို အောက်ပါအတိုင်း ပြင်ဆင်သတ်မှတ်ပါ။

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! မှတ်ချက်
    agent အကူအညီဖြင့် လုပ်ဆောင်သောမုဒ်သည် လောလောဆယ် Markdown နှင့် notebook ရှိ Markdown ဆဲလ်များကိုသာ ပံ့ပိုးသည်။ ပုံဘာသာပြန်ခြင်းသည် ရွေးချယ်ထားသော ပုံပံ့ပိုးသူနှင့် ပံ့ပိုးသူအခြေပြု ပုံလုပ်ဆောင်မှုအစီအစဉ်ကို ဆက်လက်အသုံးပြုသည်။

## အဆင့် ၂៖ သင့် MCP client ကို ပြင်ဆင်သတ်မှတ်ရန်

ပုံမှန် local `stdio` စနစ်ထည့်သွင်းမှုအတွက် Co-op Translator ကို သင့် MCP client ၏ စနစ်ထည့်သွင်းမှုတွင် ထည့်ပါ။ client က လုပ်ငန်းစဉ်ကို အလိုအလျောက် စတင်ပြီး ရပ်တန့်ပေးမည်။

ထည့်သွင်းပြီးသော package အတွက် စနစ်ထည့်သွင်းမှု။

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

Windows တွင် source checkout အတွက် စနစ်ထည့်သွင်းမှု။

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

macOS သို့မဟုတ် Linux တွင် source checkout အတွက် စနစ်ထည့်သွင်းမှု။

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

MCP client ၏ စနစ်ထည့်သွင်းမှုကို ပြောင်းလဲပြီးနောက် ဆာဗာအသစ်ကို ရှာဖွေသိရှိနိုင်စေရန် client ကို ပြန်လည်စတင်ပါ သို့မဟုတ် ပြန်လည်ဖွင့်ပါ။

## အဆင့် ၃៖ Client ထဲရှိ ဆာဗာကို အတည်ပြုရန်

ရရှိနိုင်သော ကိရိယာများကို စာရင်းပြုစုရန် MCP client ကို တောင်းဆိုပါ၊ သို့မဟုတ် ပထမဦးစွာ ဖတ်ရှုရန်သာ အသုံးပြုနိုင်သော အကူအညီကိရိယာများထဲမှ တစ်ခုကို ခေါ်ပါ။

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

အစပိုင်းတွင် စစ်ဆေးရန် အသုံးဝင်သောအရာများ။

| ကိရိယာ | စစ်ဆေးရန်အရာ |
| --- | --- |
| `get_api_overview` | ဆာဗာသို့ ဆက်သွယ်နိုင်ကြောင်း အတည်ပြုပြီး ရရှိနိုင်သော လုပ်ငန်းစဉ်များကို ပြသသည်။ |
| `list_supported_languages` | ထည့်သွင်းထားသော ဘာသာစကားဒေတာကို ဖွင့်နိုင်ကြောင်း အတည်ပြုသည်။ |
| `get_configuration_status` | လျှို့ဝှက်တန်ဖိုးများကို မဖော်ပြဘဲ LLM နှင့် Vision ပံ့ပိုးသူများ ရရှိနိုင်မှုကို အတည်ပြုသည်။ |

## အဆင့် ၄៖ လုပ်ငန်းစဉ်တစ်ခုကို ရွေးချယ်ရန်

### ဖိုင်တစ်ခုချင်း သို့မဟုတ် စာရွက်စာတမ်းများကို ဘာသာပြန်ရန်

MCP client တွင် စာရွက်စာတမ်းအကြောင်းအရာ သို့မဟုတ် ပုံလမ်းကြောင်း ရှိပြီး၊ Co-op Translator က ပြင်ဆင်သတ်မှတ်ထားသော ဘာသာပြန်ပံ့ပိုးသူများကို ခေါ်သုံးစေလိုပါက ပံ့ပိုးသူအခြေပြု အကြောင်းအရာကိရိယာများကို အသုံးပြုပါ။

Markdown အတွက်။

1. ခေါ်ပါ `translate_markdown_content` နှင့်အတူ `document`, `language_code`, ထို့အပြင် ရွေးချယ်နိုင်သည် `source_path`.
2. ဘာသာပြန်ထားသော ရလဒ်ကို Co-op Translator ၏ ထွက်ပေါက်အပြင်အဆင်တွင် ရေးသားမည်ဆိုပါက ခေါ်ပါ `rewrite_markdown_paths`.
3. နောက်ဆုံး `content`.

notebook အတွက်။

1. ခေါ်ပါ `translate_notebook_content` notebook JSON နှင့်အတူ `language_code`.
2. ခေါ်ပါ `rewrite_notebook_paths` ဘာသာပြန်ထားသော notebook လင့်ခ်များကို ပစ်မှတ်လမ်းကြောင်းနှင့် ကိုက်ညီအောင် ပြင်ဆင်ရန် လိုအပ်ပါက။
3. နောက်ဆုံး notebook JSON ကို ရေးသားပါ သို့မဟုတ် ပြန်ပေးပါ။

ပုံများအတွက်။

1. ခေါ်ပါ `translate_image_content` နှင့်အတူ `image_path`, `language_code`, ရွေးချယ်နိုင်သည် `root_dir` သို့မဟုတ် `fast_mode`.
2. ပြန်ပေးထားသော `data_base64` ကို ဖတ်ပါ `mime_type`.
3. ကို `output_path` ပေးထားပါက ဘာသာပြန်ထားသောပုံကို ထိုလမ်းကြောင်းတွင်လည်း သိမ်းဆည်းသည်။

အကြောင်းအရာကိရိယာများသည် ပရောဂျက်ရှာဖွေခြင်း၊ မက်တာဒေတာ အပ်ဒိတ်လုပ်ခြင်း၊ ရှင်းလင်းချက်များ ထည့်သွင်းခြင်း သို့မဟုတ် လမ်းကြောင်းကို အလိုအလျောက် ပြန်ရေးခြင်းတို့ကို မလုပ်ဆောင်ပါ။ Co-op Translator LLM ပံ့ပိုးသူ၏ အထောက်အထားများမပါဘဲ host agent ကို Markdown သို့မဟုတ် notebook အပိုင်းများ ဘာသာပြန်စေလိုပါက အောက်ပါ agent အကူအညီဖြင့် လုပ်ဆောင်သော နည်းလမ်းကို အသုံးပြုပါ။

### Host Agent မော်ဒယ်ဖြင့် ဘာသာပြန်ရန်

Co-op Translator အတွက် LLM ပံ့ပိုးသူကို ပြင်ဆင်သတ်မှတ်မည့်အစား coding assistant ကဲ့သို့ MCP host agent က ဘာသာပြန်စာသားကို ထုတ်ပေးစေလိုပါက agent အကူအညီဖြင့် လုပ်ဆောင်သော ကိရိယာများကို အသုံးပြုပါ။

စကားပြောအခြေပြု MCP client တွင် ပုံမှန်အားဖြင့် tool JSON ကို ကိုယ်တိုင်ရေးရန် မလိုပါ။ agent အား agent အကူအညီဖြင့် လုပ်ဆောင်သော လုပ်ငန်းစဉ်ကို အသုံးပြုရန် တောင်းဆိုပါ။

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

notebook များအတွက်လည်း တူညီသောပုံစံကို အသုံးပြုပါ။

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

သင့် MCP client က server prompt များကို ပံ့ပိုးပါက `agent_assisted_markdown_translation_prompt` ကို အသုံးပြု၍ တူညီသော လုပ်ငန်းစဉ်ညွှန်ကြားချက်များကို client ထံ ဖွင့်ပေးပါ။

Markdown အတွက်။

1. ခေါ်ပါ `start_markdown_agent_translation` နှင့်အတူ `document`, `language_code`, ထို့အပြင် ရွေးချယ်နိုင်သည် `source_path`.
2. ပြန်ပေးထားသော အပိုင်းတစ်ခုစီကို host agent တွင် အပိုင်း၏ ညွှန်ကြားချက်များအတိုင်း ဘာသာပြန်ပါ `prompt`.
3. ခေါ်ပါ `finish_markdown_agent_translation` မူရင်း `job` နှင့် ဘာသာပြန်ထားသော အပိုင်းများကို အသုံးပြု၍ `chunk_id` နှင့် `translated_text`.
4. အကြောင်းအရာကို ဘာသာပြန်ထားသော ပစ်မှတ်လမ်းကြောင်းသို့ ရေးသားမည်ဆိုပါက ခေါ်ပါ `rewrite_markdown_paths`.

notebook အတွက်။

1. ခေါ်ပါ `start_notebook_agent_translation` notebook JSON နှင့်အတူ `language_code`.
2. ပြန်ပေးထားသော အပိုင်းတစ်ခုစီကို host agent တွင် ဘာသာပြန်ပါ။
3. ခေါ်ပါ `finish_notebook_agent_translation` မူရင်း `job` နှင့် ဘာသာပြန်ထားသော အပိုင်းများနှင့်အတူ။
4. ခေါ်ပါ `rewrite_notebook_paths` ဘာသာပြန်ထားသော notebook လင့်ခ်များကို ပစ်မှတ်လမ်းကြောင်းနှင့် ကိုက်ညီအောင် ပြင်ဆင်ရန် လိုအပ်ပါက။

agent အကူအညီဖြင့် လုပ်ဆောင်သော ကိရိယာများသည် Co-op Translator မှတစ်ဆင့် ပြင်ဆင်သတ်မှတ်ထားသော LLM ပံ့ပိုးသူကို မခေါ်သုံးပါ။ ပြန်ပေးထားသော အပိုင်းများကို ဘာသာပြန်ရန် host agent တွင် တာဝန်ရှိသည်။ Co-op Translator သည် Markdown အပိုင်းခွဲခြင်း၊ placeholder များ ထိန်းသိမ်းခြင်း၊ frontmatter ပြန်လည်တည်ဆောက်ခြင်း၊ notebook ဆဲလ်များ အစားထိုးခြင်းနှင့် ဘာသာပြန်ပြီးနောက် ပုံမှန်ပြင်ဆင်ခြင်းတို့ကို ကိုင်တွယ်သည်။

### Repository တစ်ခုလုံးကို ဘာသာပြန်ရန်

ကို အသုံးပြုပါ `run_translation` အသုံးပြုသူက Co-op Translator ကို အောက်ပါကဲ့သို့ လုပ်ဆောင်စေလိုသည့်အခါ `translate` CLI။

Repository ဘာသာပြန်ခြင်း၏ မူလသတ်မှတ်ချက်မှာ `dry_run=true` ဖြစ်ပြီး၊ ထို့ကြောင့် ဖိုင်များကို မပြောင်းလဲမီ agent က လုပ်ဆောင်မည့်အတိုင်းအတာကို စစ်ဆေးနိုင်သည်။

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

ရလဒ်တွင် `run_translation` ပါဝင်ပြီး `events` အခင်းအကျင်းတွင် ဗားရှင်းသတ်မှတ်ထားသော
`co-op.translation.event.v1` တိုးတက်မှုဖြစ်စဉ်များ ပါဝ ပါဝင်သည်။ MCP client များသည်
ကဲ့သို့သော `type`, `stage_key`, `completed`, `total`နှင့် `current_path` တို့ကို အသုံးပြုပြီး
သိမ်းယူထားသော console စာသားကို စိစစ်ဖတ်ရှုခြင်းအစား အသုံးပြုသင့်သည်။ ထိုဖြစ်စဉ်များကို `json_events_path` ထဲသို့လည်း ရေးသားရန်
ကို NDJSON ဖိုင်အဖြစ် သတ်မှတ်ပေးပါ။

ရေးသားခွင့်ပြုရန် ခေါ်ဆိုသူသည် နှစ်ခုစလုံးကို သတ်မှတ်ရမည်။ `dry_run=false` နှင့် `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` ကို `run_translation`.

### အတွက် ကိုက်ညီမှုထိန်းသိမ်းသည့် အမည်လွှဲအဖြစ် ဖော်ပြထားသည်

ကို အသုံးပြုပါ `run_review` LLM သို့မဟုတ် Vision အထောက်အထားများ မလိုအပ်သော တိကျသေချာသည့် စစ်ဆေးမှုများအတွက်။

!!! မှတ်ချက် "Beta"
    MCP သည် beta `run_review` API ကို ဖော်ပြပေးသည်။ ဖတ်ရှုရန်သာ အသုံးပြုသော စစ်ဆေးမှုလုပ်ငန်းစဉ်များအတွက် အသုံးပြုရန် ဘေးကင်းသော်လည်း စစ်ဆေးမှုများနှင့် ပြဿနာ schema များ ပြောင်းလဲလာနိုင်သည်။

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

ရလဒ်တွင် သိမ်းယူထားသော စာသားထွက်ပေါက်နှင့် ရရှိနိုင်ပါက ဖွဲ့စည်းပုံကျသော စစ်ဆေးမှုအနှစ်ချုပ် ပါဝင်သည်။

## ဆာဗာကို ကိုယ်တိုင် လုပ်ဆောင်ခြင်း

ကိုယ်တိုင်လုပ်ဆောင်ခြင်းများကို အဓိကအားဖြင့် အမှားရှာဖွေရန် သို့မဟုတ် အချိန်ကြာမြင့်စွာ လည်ပတ်သော ဆာဗာများကဲ့သို့ အလုပ်လုပ်သည့် သယ်ယူပို့ဆောင်ရေးနည်းလမ်းများအတွက် အသုံးပြုသည်။

မူလ stdio ဆာဗာကို အမှားရှာဖွေရန်။

```bash
co-op-translator-mcp
```

source checkout မှ လုပ်ဆောင်ပါ။

```bash
python -m co_op_translator.mcp.server
```

အချိန်ကြာမြင့်စွာ လည်ပတ်သော HTTP သို့မဟုတ် SSE ဆာဗာကို လုပ်ဆောင်ပါ။

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

local editor နှင့် agent ပေါင်းစည်းမှုများအတွက် အဆင့် ၂ ရှိ client က စီမံခန့်ခွဲသော `stdio` စနစ်ထည့်သွင်းမှုကို ဦးစားပေးအသုံးပြုပါ။

## ကိရိယာများ

| ကိရိယာ | ရည်ရွယ်ချက် | ဖိုင်များကို ရေးသားသည် |
| --- | --- | --- |
| `translate_markdown_content` | Markdown စာသားတစ်ခုကို ဘာသာပြန်သည်။ | မလုပ်ပါ |
| `translate_notebook_content` | notebook JSON ရှိ Markdown ဆဲလ်များကို ဘာသာပြန်သည်။ | မလုပ်ပါ |
| `translate_image_content` | ပုံတစ်ပုံရှိ စာသားကို ဘာသာပြန်ပြီး base64 ပုံဒေတာကို ပြန်ပေးသည်။ | ရွေးချယ်နိုင်သည်၊ `output_path` ကို ပေးထားမှသာ |
| `start_markdown_agent_translation` | Co-op Translator LLM အထောက်အထားများမပါဘဲ host agent က ဘာသာပြန်ရန် Markdown အပိုင်းများကို ပြင်ဆင်ပေးသည်။ | မလုပ်ပါ |
| `finish_markdown_agent_translation` | host agent ဘာသာပြန်ထားသော အပိုင်းများမှ Markdown ကို ပြန်လည်တည်ဆောက်သည်။ | မလုပ်ပါ |
| `start_notebook_agent_translation` | host agent က ဘာသာပြန်ရန် notebook ရှိ Markdown ဆဲလ်အပိုင်းများကို ပြင်ဆင်ပေးသည်။ | မလုပ်ပါ |
| `finish_notebook_agent_translation` | host agent ဘာသာပြန်ထားသော အပိုင်းများမှ notebook JSON ကို ပြန်လည်တည်ဆောက်သည်။ | မလုပ်ပါ |
| `rewrite_markdown_paths` | ဘာသာပြန်ထားသော ပစ်မှတ်အတွက် Markdown body နှင့် frontmatter လမ်းကြောင်းများကို ပြန်ရေးသည်။ | မလုပ်ပါ |
| `rewrite_notebook_paths` | notebook ရှိ Markdown ဆဲလ်များအတွင်း လမ်းကြောင်းများကို ပြန်ရေးသည်။ | မလုပ်ပါ |
| `run_translation` | CLI ကဲ့သို့ ပရောဂျက်အဆင့် ဘာသာပြန်မှုကို လုပ်ဆောင်သည်။ | အောက်ပါတို့အတွက် ဟုတ်သည် `dry_run=false` နှင့် `confirm_write=true` |
| `translate_project` | အောက်ပါတို့အတွက် ကိုက်ညီမှုထိန်းသိမ်းသည့် အမည်လွှဲ `run_translation`. | အောက်ပါတို့အတွက် ဟုတ်သည် `dry_run=false` နှင့် `confirm_write=true` |
| `run_review` | တိကျသေချာသည့် စစ်ဆေးမှုများကို လုပ်ဆောင်သည်။ | မလုပ်ပါ |
| `get_configuration_status` | လျှို့ဝှက်အချက်အလက်များကို မဖော်ပြဘဲ ပြင်ဆင်သတ်မှတ်ထားသော LLM နှင့် Vision ပံ့ပိုးသူများကို အစီရင်ခံသည်။ | မလုပ်ပါ |
| `list_supported_languages` | ပံ့ပိုးထားသော ပစ်မှတ်ဘာသာစကားကုဒ်များကို စာရင်းပြုစုသည်။ | မလုပ်ပါ |
| `get_api_overview` | ရရှိနိုင်သော MCP လုပ်ငန်းစဉ်များနှင့် ကိရိယာများကို ဖော်ပြသည်။ | မလုပ်ပါ |

## ရင်းမြစ်များ

| ရင်းမြစ် URI | ရည်ရွယ်ချက် |
| --- | --- |
| `co-op://api` | လုပ်ငန်းစဉ်များနှင့် ကိရိယာများ၏ JSON အနှစ်ချုပ်။ |
| `co-op://supported-languages` | ပံ့ပိုးထားသော ဘာသာစကားကုဒ်များ၏ JSON စာရင်း။ |
| `co-op://configuration` | လျှို့ဝှက်အချက်အလက်များမပါဘဲ ပံ့ပိုးသူရရှိနိုင်မှု၏ JSON အနှစ်ချုပ်။ |

## Prompt များ

| Prompt | ရည်ရွယ်ချက် |
| --- | --- |
| `translate_markdown_document_prompt` | အကြောင်းအရာဘာသာပြန်ခြင်းနှင့် ရွေးချယ်နိုင်သော လမ်းကြောင်းပြန်ရေးခြင်းတို့ကို MCP client က လုပ်ဆောင်နိုင်ရန် လမ်းညွှန်သည်။ |
| `agent_assisted_markdown_translation_prompt` | Co-op Translator LLM ပံ့ပိုးသူအထောက်အထားများမပါဘဲ host agent ဖြင့် Markdown ဘာသာပြန်ခြင်းကို MCP client က လုပ်ဆောင်နိုင်ရန် လမ်းညွှန်သည်။ |
| `translate_repository_prompt` | ကြိုတင်စမ်းသပ်လုပ်ဆောင်မှုကို ဦးစားပေးသော repository ဘာသာပြန်ခြင်းကို MCP client က လုပ်ဆောင်နိုင်ရန် လမ်းညွှန်သည်။ |

## ကူးယူကာ အသုံးပြုနိုင်သော ဥပမာများ

Markdown အကြောင်းအရာကို ဘာသာပြန်ရန်။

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

ဘာသာပြန်ထားသော Markdown လင့်ခ်များကို ပြန်ရေးရန်။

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

host agent မော်ဒယ်ဖြင့် Markdown ကို ဘာသာပြန်ရန်။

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

host agent က ပြန်ပေးထားသော အပိုင်းတစ်ခုစီကို ဘာသာပြန်ပြီးနောက် အပြည့်အစုံဖြင့် လုပ်ငန်းစဉ်ကို အပြီးသတ်ပါ `job` အရာဝတ္ထုကို `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

ပြန်ပေးထားသည့်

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

## ပြဿနာဖြေရှင်းခြင်း

| ပြဿနာ | စမ်းကြည့်ရန် |
| --- | --- |
| MCP client က အောက်ပါတို့ကို ရှာမတွေ့ပါ `co-op-translator-mcp`. | Python executable ၏ absolute path ကို အသုံးပြုပြီး `["-m", "co_op_translator.mcp.server"]` source checkout စနစ်ထည့်သွင်းမှုကို အသုံးပြုပါ။ |
| ဆာဗာကို စာရင်းထဲတွင် တွေ့ရသော်လည်း ဘာသာပြန်မှု မအောင်မြင်ပါ။ | ခေါ်ပါ `get_configuration_status` LLM ပံ့ပိုးသူတစ်ဦး ရရှိနိုင်ကြောင်း အတည်ပြုပါ။ |
| ပံ့ပိုးသူအထောက်အထားများမပါဘဲ Markdown သို့မဟုတ် notebook ကို ဘာသာပြန်လိုသည်။ | ကို အသုံးပြုပါ `start_markdown_agent_translation` / `finish_markdown_agent_translation` သို့မဟုတ် notebook အတွက် သက်ဆိုင်ရာနည်းလမ်းများကို အသုံးပြု၍ host agent က အပိုင်းများကို ဘာသာပြန်စေပါ။ |
| ပုံဘာသာပြန်မှု မအောင်မြင်ပါ။ | ရွေးချယ်ထားသော ပုံပံ့ပိုးသူ၏ အထောက်အထားများကို စစ်ဆေးပြီး ခေါ်ပါ `get_configuration_status`. |
| Repository ဘာသာပြန်မှုက ဖိုင်များကို မရေးသားပါ။ | သတ်မှတ်ပါ `dry_run=false` နှင့် `confirm_write=true` အသုံးပြုသူက အတိအလင်း အတည်ပြုပြီးမှသာ။ |
| Client စနစ်ထည့်သွင်းမှု ပြောင်းလဲချက်များ မပေါ်လာပါ။ | MCP client ကို ပြန်လည်စတင်ပါ သို့မဟုတ် ပြန်လည်ဖွင့်ပါ။ |

## ဘေးကင်းရေးဆိုင်ရာ မှတ်ချက်များ

- MCP ကိရိယာခေါ်ဆိုမှုများကို host အက်ပ်က ထိန်းချုပ်သော မော်ဒယ်က ဆောင်ရွက်သဖြင့် repository ဘာသာပြန်ခြင်းကို မူလအနေဖြင့် dry-run အဖြစ် သတ်မှတ်ထားသည်။
- repository တစ်ခုလုံးကို ဘာသာပြန်ခြင်းသည် ဖိုင်များစွာကို ဖန်တီးခြင်း၊ အပ်ဒိတ်လုပ်ခြင်း သို့မဟုတ် ဖယ်ရှားခြင်းများ ဖြစ်စေနိုင်သည်။ သတ်မှတ်ခြင်းမပြုမီ အသုံးပြုသူ၏ အတိအလင်း ခွင့်ပြုချက်ကို မဖြစ်မနေ ရယူပါ `confirm_write=true`.
- configuration status tool သည် API keys၊ endpoints သို့မဟုတ် အခြားလျှို့ဝှက်တန်ဖိုးများကို မည်သည့်အခါမျှ ပြန်ပေးမည်မဟုတ်ပါ။
- ပုံဘာသာပြန်ခြင်းသည် base64 ပုံဒေတာကို ပြန်ပေးသည်။ ပုံအရွယ်အစားကြီးလျှင် tool တုံ့ပြန်ချက်များလည်း ကြီးမားနိုင်သည်။
- Agent အကူအညီဖြင့် လုပ်ဆောင်သော tools များသည် source အပိုင်းများနှင့် prompts များကို MCP host သို့ ပြန်ပေးသည်။ အသုံးပြုသူက ထို host agent model ထံ ပေးပို့ရန် အဆင်ပြေသော အကြောင်းအရာများနှင့်သာ ၎င်းတို့ကို အသုံးပြုပါ။
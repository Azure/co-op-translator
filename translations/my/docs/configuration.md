# ဖွဲ့စည်းမှု

Co-op Translator အတွက် language model provider တစ်ခု လိုအပ်သည်။ ပုံဘာသာပြန်ခြင်းအတွက်လည်း [ပုံ provider တစ်ခု](#azure-ai-vision).

ဖွဲ့စည်းမှုကို environment variable များမှ ဖတ်ယူသည်။ local project များအတွက် ၎င်းတို့ကို `.env` project root ရှိ ဖိုင်တစ်ခုတွင် ထည့်ပါ။

Azure resource ပြင်ဆင်သတ်မှတ်ပုံအတွက် [Azure AI တပ်ဆင်မှု](azure-ai-setup.md).

## Local runtime ပြင်ဆင်သတ်မှတ်ခြင်း

CLI ကို local တွင် မသုံးမီ virtual environment ကို အသုံးပြုပါ။ Co-op Translator သည် Python 3.11 မှ 3.14 အထိ ပံ့ပိုးပေးသည်။

ပုံမှန် CLI အသုံးပြုမှုအတွက် ထုတ်ဝေထားသော package ကို virtual environment အတွင်း ထည့်သွင်းပါ။

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install co-op-translator
translate --help
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install co-op-translator
translate --help
```

### Repository ဖွံ့ဖြိုးတိုးတက်ရေး

Repository ဖွံ့ဖြိုးတိုးတက်ရေးအတွက် ၎င်းအစား project root မှ dependencies များကို ထည့်သွင်းပါ။

```bash
poetry install
poetry run translate --help
```

CLI ကို အသုံးပြုနိုင်ပြီးနောက်၊ language model provider တစ်ခုကို `.env`.

## Provider ရွေးချယ်ခြင်း

ကိရိယာသည် provider များကို အောက်ပါအစဉ်အတိုင်း အလိုအလျောက် ရှာဖွေသည်။

1. Azure OpenAI
2. OpenAI
3. Anthropic

ဘာသာပြန်ရန် provider အထောက်အထားများ လိုအပ်သည်။ သို့သော် `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`ကဲ့သို့သော preview များနှင့် `run_review` တို့သည် သတ်မှတ်ထားသည့်အတိုင်း လုပ်ဆောင်သော maintenance လုပ်ဆောင်ချက်များဖြစ်ပြီး provider အထောက်အထားများ မလိုအပ်ပါ။

## Model client backend

Co-op Translator 0.22.0 မှစ၍ Azure OpenAI၊ OpenAI နှင့် Anthropic တို့သည် Microsoft Agent Framework ကို မူလသတ်မှတ်ချက်အဖြစ် အသုံးပြုသည်။ ပုံမှန်အသုံးပြုရန် backend ဆက်တင် မလိုအပ်ပါ။

ကိုက်ညီမှုအတွက် Semantic Kernel ကို ယာယီဆက်လက်အသုံးပြုနိုင်သည်။ ၎င်းကို အတိအလင်းရွေးချယ်ရန် အောက်ပါအတိုင်း သတ်မှတ်ပါ။

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Semantic Kernel ကို အသုံးပြုပါက မကြာမီ ရပ်ဆိုင်းမည့် သတိပေးချက်တစ်ခု ထုတ်ပေးသည်။ ကိုက်ညီမှုရလဒ်များနှင့် အသုံးပြုသူတုံ့ပြန်ချက်များအပေါ် မူတည်၍ 0.23.0 တွင် Semantic Kernel ကို optional dependency အဖြစ် ပြောင်းရွှေ့ရန်နှင့် 0.24.0 တွင် ပေါင်းစည်းမှုကို ဖယ်ရှားရန် စီစဉ်ထားသည်။ Anthropic အတွက် `agent-framework`လိုအပ်သည်။ Anthropic နှင့်အတူ `semantic-kernel` ကို အတိအလင်းရွေးချယ်ပါက configuration error ဖြစ်ပေါ်သည်။ မမှန်ကန်သောတန်ဖိုးများသည် တိတ်တဆိတ် အစားထိုးအသုံးပြုမည့်အစား provider ကိုအသုံးပြုသည့် translator စတင်ပြင်ဆင်ချိန်တွင် အမှားဖြစ်ပေါ်စေသည်။ အဆင့်လိုက်ဖြန့်ချိမှုကို စောင့်ကြည့်ပြီး အဟန့်အတားများကို [GitHub issue တွင် #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

သင့် model ကို Azure AI Foundry သို့မဟုတ် Azure OpenAI Service တွင် ဖြန့်ချိထားပါက Azure OpenAI ကို အသုံးပြုပါ။

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

ဘာသာပြန်ခြင်း မစတင်မီ ချိတ်ဆက်မှုစစ်ဆေးမှုသည် endpoint၊ API key၊ API version နှင့် deployment name တို့ကို အသုံးပြုသည်။

## OpenAI

OpenAI API ကို တိုက်ရိုက်ခေါ်ဆိုသည့်အခါ OpenAI ကို အသုံးပြုပါ။

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` API ခေါ်ဆိုမှုများအတွက် translator တွင် သတ်မှတ်ထားသော chat model တစ်ခု လိုအပ်သောကြောင့် မဖြစ်မနေ လိုအပ်သည်။

ချန်လှပ်ထားပါ `OPENAI_ORG_ID` နှင့် `OPENAI_BASE_URL` တို့ကို မူလပြင်ဆင်မှုအတိုင်း ချန်ထားပါ။ သင့်အကောင့်တွင် လိုအပ်မှသာ organization ID ထည့်ပါ၊ သို့မဟုတ် custom endpoint အသုံးပြုမှသာ base URL ထည့်ပါ။ optional ဆက်တင်များအတွက် နေရာယူထားသော တန်ဖိုးများကို ကူးမထည့်ပါနှင့်။

## Anthropic Claude

Claude API ကို တိုက်ရိုက်ခေါ်ဆိုသည့်အခါ Anthropic ကို အသုံးပြုပါ။ [Anthropic API key တစ်ခု](https://platform.claude.com/docs/en/get-started) နှင့် ပံ့ပိုးပေးထားသော [Claude model ID တစ်ခုကို ရွေးချယ်ပါ။](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` နှင့် `ANTHROPIC_MODEL` တို့ကို မဖြစ်မနေ သတ်မှတ်ရမည်။ `CO_OP_TRANSLATOR_MODEL_CLIENT`ကို သတ်မှတ်ရန် မလိုပါ။ Agent Framework သည် မူလ backend ဖြစ်သည်။

ချန်လှပ်ထားပါ `ANTHROPIC_BASE_URL` Anthropic API အတွက် မသတ်မှတ်ဘဲ ချန်ထားပါ။ custom endpoint အသုံးပြုသည့်အခါမှသာ သတ်မှတ်ပါ။

`ANTHROPIC_MAX_TOKENS` မူလတန်ဖိုးမှာ `8192`ဖြစ်ပြီး Meitei Mayek ကဲ့သို့ token များစွာလိုအပ်သော စာသားများအတွက် နေရာချန်ပေးသည်။ သင့် model သို့မဟုတ် Anthropic နှင့် ကိုက်ညီသော endpoint က ထိုထက်နည်းသော output ကို ကန့်သတ်ထားပါက ၎င်းကို လျှော့ပါ။

## Azure AI Vision

ပုံဘာသာပြန်ခြင်း၏ မူလသတ်မှတ်ချက်မှာ [Azure OpenAI ပေါ်ရှိ GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)ဖြစ်သည်။ ၎င်းသည် Terra chat deployment ကို အသုံးပြုသည်။ သို့မဟုတ် အခြား text model တစ်ခုအတွက် `gpt-6.1-terra`ဟု အမည်ပေးထားသော deployment ကို အသုံးပြုသည်။ `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` custom deployment အတွက် သတ်မှတ်ပါ။ သီးခြား OCR key များသည် မူလသတ်မှတ်ချက်ကို မပြောင်းလဲစေပါ။

သီးခြား OCR အတွက် ရှိပြီးသား text provider နှင့်အတူ Document Intelligence Read ကို ပြင်ဆင်သတ်မှတ်ပါ။ (Azure OpenAI၊ OpenAI သို့မဟုတ် Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

မူလ provider အတွက် `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`လိုအပ်သည်။ Microsoft သည် Image Analysis 4.0 ကို **2028 ခုနှစ် စက်တင်ဘာလ 25 ရက်နေ့တွင်**. [ပြောင်းရွှေ့အသုံးပြုရန် အဆင့်များကို ကြည့်ပါ။](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

ပုံဘာသာပြန်ခြင်းကို ရွေးချယ်ထားပါက `-img`, `images=True`သို့မဟုတ် content-type filter မသတ်မှတ်ထားပါက ဘာသာပြန်ခြင်းမစတင်မီ ကိရိယာသည် Vision ပြင်ဆင်သတ်မှတ်မှုကို စစ်ဆေးသည်။

## အထောက်အထားအစုံ အများအပြား

ဖွဲ့စည်းမှုအလွှာသည် variable များ၏နောက်တွင် တူညီသော index ကို နောက်ဆက်တွဲထည့်ခြင်းဖြင့် အထောက်အထားအစုံ အများအပြားကို ပံ့ပိုးသည်။

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"

AZURE_OPENAI_API_KEY_2="..."
AZURE_OPENAI_ENDPOINT_2="https://<resource-2>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_2="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_2="<deployment-2>"
AZURE_OPENAI_API_VERSION_2="2024-12-01-preview"
```

အစုံတိုင်းသည် ပြည့်စုံရမည်။ ဘာသာပြန်ခြင်းမစတင်မီ ကျန်းမာရေးစစ်ဆေးမှုက အလုပ်လုပ်သည့်အစုံကို ရွေးချယ်သည်။

OpenAI နှင့် Anthropic တို့သည် တူညီသော suffix သတ်မှတ်ပုံကို ပံ့ပိုးသည်။ optional တန်ဖိုးများဖြစ်သည့် `OPENAI_BASE_URL_1` သို့မဟုတ် `ANTHROPIC_BASE_URL_1`.

## တို့အပါအဝင် အထောက်အထားအစုံတစ်ခုရှိ variable အားလုံးတွင် suffix တူညီစွာထားပါ။

| Command သို့မဟုတ် API | LLM လိုအပ်သည် | Vision လိုအပ်သည် | မှတ်ချက်များ |
| --- | --- | --- | --- |
| `translate -md` | ဟုတ်သည် | မလိုပါ | Markdown သာ ဘာသာပြန်သည်။ |
| `translate -nb` | ဟုတ်သည် | မလိုပါ | Notebook များသာ ဘာသာပြန်သည်။ |
| `translate -img` | ဟုတ်သည် | ဟုတ်သည် | ပုံများသာ ဘာသာပြန်သည်။ |
| `translate` type flag များမပါဘဲ | ဟုတ်သည် | ဟုတ်သည် | မူလမုဒ်တွင် Markdown၊ notebook နှင့် ပုံများ ပါဝင်သည်။ |
| `evaluate` | ဟုတ်သည် | မလိုပါ | ကို ရွေးချယ်ထားခြင်းမရှိပါက LLM အကဲဖြတ်မှုကို အသုံးပြုသည်။ `--fast` ကို ရွေးချယ်ထားသည်။ |
| `migrate-links` | မလိုပါ | မလိုပါ | provider ခေါ်ဆိုမှုများမပြုဘဲ local link များကို ပြောင်းရွှေ့လုပ်ဆောင်သည်။ |
| `co-op-review` | မလိုပါ | မလိုပါ | တိကျသတ်မှတ်ထားသော ဘာသာပြန်ဖွဲ့စည်းပုံ၊ freshness၊ Markdown၊ notebook နှင့် local link စစ်ဆေးမှုများကို လုပ်ဆောင်သည်။ |
| `run_translation(markdown=True)` | ဟုတ်သည် | မလိုပါ | ပရိုဂရမ်မှတစ်ဆင့် Markdown ဘာသာပြန်ခြင်း။ |
| `run_translation(images=True)` | ဟုတ်သည် | ဟုတ်သည် | ပရိုဂရမ်မှတစ်ဆင့် ပုံဘာသာပြန်ခြင်း။ |
| `run_review(...)` | မလိုပါ | မလိုပါ | ပရိုဂရမ်မှတစ်ဆင့် တိကျသတ်မှတ်ထားသော ပြန်လည်သုံးသပ်မှု။ |

## အထွက်လမ်းညွှန်များ

မူလစာသားဘာသာပြန်အထွက်-

```text
translations/<language-code>/<source-relative-path>
```

မူလဘာသာပြန်ထားသော ပုံအထွက်-

```text
translated_images/<language-code>/<source-relative-path>
```

Python API မှ ဤလမ်းညွှန်များကို အစားထိုးသတ်မှတ်နိုင်သည်။ `translations_dir` နှင့် `image_dir`.
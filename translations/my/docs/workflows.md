# သင့်လုပ်ဆောင်ပုံကို ရွေးချယ်ပါ

Co-op Translator ကို နည်းလမ်းသုံးမျိုးဖြင့် အသုံးပြုနိုင်သည်- CLI၊ Python API နှင့် MCP server။ ၎င်းတို့အားလုံးတွင် တူညီသော ဘာသာပြန်စွမ်းရည်များရှိသော်လည်း တစ်ခုစီသည် မတူညီသော လုပ်ဆောင်ပုံနှင့် ကိုက်ညီသည်။

ဘယ်နေရာက စတင်ရမည်ကို ဆုံးဖြတ်နေပါက ဤစာမျက်နှာကို အသုံးပြုပါ။

**ဘာသာပြန်ချက်များကို ကိုယ်တိုင်ပြင်ဆင်ပါက:** မူရင်း CLI နှင့် Actions လုပ်ဆောင်ပုံများသည် ပြောင်းလဲထားသော source ဖိုင်များကို အပြည့်အဝ ပြန်လည်ဘာသာပြန်သောကြောင့် ထိုဖိုင်များတွင် သင်ရေးသားထားသော စာသားများကို အစားထိုးသွားနိုင်သည်။ အပ်ဒိတ်တစ်ခုကို လက်ခံမီ diff ကို ပြန်လည်စစ်ဆေးပါ။ လက်ခံထားသော ပြင်ဆင်ချက်များကို Markdown block အဆင့်တွင် ထိန်းသိမ်းလိုပါက ရွေးချယ်အသုံးပြုနိုင်သော [Python API ဘာသာပြန်အခြေအနေ ပံ့ပိုးပေးသူ](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## အမြန်ဆုံးဖြတ်ရန်

| သင်လုပ်ဆောင်လိုသည်မှာ... | အသုံးပြုရန် | ဤနေရာမှ စတင်ပါ |
| --- | --- | --- |
| terminal မှ repository တစ်ခုကို ဘာသာပြန်ရန် သို့မဟုတ် ပြန်လည်စစ်ဆေးရန် | CLI | [CLI အကိုးအကား](cli.md) |
| Python script၊ service၊ notebook သို့မဟုတ် CI job တွင် ဘာသာပြန်ခြင်းကို ထည့်သွင်းရန် | Python API | [Python API](api.md) |
| AI agent တစ်ခုကို repository စာရွက်စာတမ်းများ ဘာသာပြန်ရန် သို့မဟုတ် ထပ်တူပြုရန် ခိုင်းစေရန် | Agent skill | [AI agent လုပ်ဆောင်ပုံ](agents.md) |
| editor သို့မဟုတ် MCP ကိုက်ညီသော client တစ်ခုက ဘာသာပြန်ကိရိယာများကို ခေါ်သုံးစေရန် | MCP Server | [MCP Server](mcp.md) |
| သင့် app က ဖွင့်ထားပြီးသား Markdown စာရွက်စာတမ်း၊ notebook သို့မဟုတ် ပုံတစ်ပုံကို ဘာသာပြန်ရန် | Python API သို့မဟုတ် MCP Server | [Python API](api.md) သို့မဟုတ် [MCP Server](mcp.md) |
| ပုံမှန် output ဖိုင်တွဲများနှင့် metadata များဖြင့် repository တစ်ခုလုံးကို ဘာသာပြန်ရန် | CLI သို့မဟုတ် `run_translation` | [CLI အကိုးအကား](cli.md) သို့မဟုတ် [Python API](api.md) |

## CLI ကို အသုံးပြုသင့်သည့်အခါ

လူတစ်ဦး သို့မဟုတ် CI job တစ်ခုက shell မှ repository ဘာသာပြန်ခြင်းကို လုပ်ဆောင်နေပါက CLI ကို ရွေးချယ်ပါ။

Co-op Translator ကို အသုံးပြုပြီး ပရောဂျက်ဖိုင်များကို ရှာဖွေစေလိုခြင်း၊ ဘာသာပြန်ထားသော output များ ဖန်တီးစေလိုခြင်း၊ ပရောဂျက်ဖွဲ့စည်းပုံကို ထိန်းသိမ်းစေလိုခြင်း၊ metadata များကို အပ်ဒိတ်လုပ်စေလိုခြင်းနှင့် ပြန်လည်စစ်ဆေးသည့် command များကို လုပ်ဆောင်စေလိုခြင်းတို့အတွက် CLI သည် တိုက်ရိုက်အကျဆုံးနည်းလမ်းဖြစ်သည်။

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

ဤဥပမာသည် Markdown နှင့် notebook များကို ဘာသာပြန်သည်။ ထည့်ပါ `-img` ပြင်ဆင်သတ်မှတ်ပြီးမှသာ [ပုံ provider တစ်ခု](configuration.md#azure-ai-vision)။ Markdown သာ ဘာသာပြန်သည့် ပထမဆုံးအကြိမ်အတွက် လိုက်နာပါ [သင်၏ ပထမဆုံးဘာသာပြန်ခြင်း](first-translation.md).

သင့်တော်သော အသုံးပြုမှုများ-

- သင်သည် terminal မှ repository တစ်ခုကို ဘာသာပြန်နေသည်။
- CI သို့မဟုတ် release လုပ်ငန်းစဉ်များအတွက် ထပ်ခါတလဲလဲ အသုံးပြုနိုင်သော command တစ်ခုကို လိုချင်သည်။
- ပရောဂျက်ကို ရှာဖွေခြင်း၊ output လမ်းကြောင်းများ၊ metadata၊ ရှင်းလင်းခြင်းနှင့် ပြန်လည်စစ်ဆေးခြင်းတို့ကို တစ်ပါတည်း လိုချင်သည်။
- Python code ရေးသားခြင်းထက် command interface ကို ပိုနှစ်သက်သည်။

## Python API ကို အသုံးပြုသင့်သည့်အခါ

သင့်ကိုယ်ပိုင် code က လုပ်ဆောင်ပုံကို ထိန်းချုပ်သင့်ပါက Python API ကို ရွေးချယ်ပါ။

API သည် application များ၊ automation script များ၊ notebook များ၊ service များနှင့် စိတ်ကြိုက် pipeline များအတွက် အသုံးဝင်သည်။ ဖိုင်တစ်ခုချင်းစီ၏ အကြောင်းအရာကို ဘာသာပြန်ရန် low-level content translation API များကို ခေါ်သုံးနိုင်သကဲ့သို့ CLI အသုံးပြုသည့် repository အဆင့် orchestration ကိုလည်း လုပ်ဆောင်နိုင်သည်။

Markdown စာရွက်စာတမ်းတစ်ခုကို ဘာသာပြန်ပြီး မည်သည့်နေရာတွင် သိမ်းမည်ကို ဆုံးဖြတ်ပါ-

```python
import asyncio
from pathlib import Path

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


async def main() -> None:
    source_path = Path("docs/guide.md")
    target_path = Path("translations/ko/docs/guide.md")

    translated = await translate_markdown_content(
        source_path.read_text(encoding="utf-8"),
        "ko",
        {"source_path": source_path},
    )

    rewritten = rewrite_markdown_paths(
        translated,
        source_path=source_path,
        target_path=target_path,
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

Python မှ repository ဘာသာပြန်ခြင်းကို လုပ်ဆောင်ပါ-

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    notebook=True,
    images=False,
    dry_run=True,
)
```

သင့်တော်သော အသုံးပြုမှုများ-

- သင့် application က ဖိုင်များ၊ buffer များ၊ notebook များ သို့မဟုတ် ပုံ bytes များကို ဖတ်ပြီးသားဖြစ်သည်။
- စိတ်ကြိုက် validation၊ သိမ်းဆည်းခြင်း၊ logging၊ ထပ်မံကြိုးစားခြင်း သို့မဟုတ် အတည်ပြုခြင်းလုပ်ငန်းစဉ်များ လိုအပ်သည်။
- repository တစ်ခုလုံးကို မလုပ်ဆောင်ဘဲ စာရွက်စာတမ်း၊ notebook သို့မဟုတ် ပုံတစ်ခုကို ဘာသာပြန်လိုသည်။
- repository ဘာသာပြန်ခြင်းကို လိုချင်သော်လည်း shell command အစား Python automation မှ လုပ်ဆောင်လိုသည်။

## MCP Server ကို အသုံးပြုသင့်သည့်အခါ

agent၊ editor သို့မဟုတ် MCP ကိုက်ညီသော client တစ်ခုက Co-op Translator ကိရိယာများကို ခေါ်သုံးသင့်ပါက MCP server ကို ရွေးချယ်ပါ။

ပုံမှန် local စနစ်ထည့်သွင်းမှုတွင် အသုံးပြုသူက server ကို ကိုယ်တိုင် အမြဲဖွင့်ထားရန် မလိုပါ။ MCP client သည် လိုအပ်သည့်အခါ `co-op-translator-mcp` မှတစ်ဆင့် `stdio` ကိရိယာများကို စတင်အသုံးပြုသည်။

agent က ကိုင်တွယ်ပေးနိုင်သည့် အသုံးပြုသူတောင်းဆိုချက် ဥပမာများ-

- "ဤ Markdown ဖိုင်ကို ကိုရီးယားဘာသာသို့ ဘာသာပြန်ပြီး link များကို မှန်ကန်အောင် ထိန်းသိမ်းပါ။"
- "ဘာသာပြန်ထားသော အပိုင်းများအတွက် သင့်ကိုယ်ပိုင် model ကို အသုံးပြုပြီး agent ကူညီသည့် MCP လုပ်ဆောင်ပုံဖြင့် ဤ Markdown ဖိုင်ကို ကိုရီးယားဘာသာသို့ ဘာသာပြန်ပါ။"
- "ဤ notebook ကို ကိုရီးယားဘာသာသို့ ဘာသာပြန်ပါ၊ code cell များကို ထိန်းသိမ်းပြီး notebook ကို ပြန်လည်တည်ဆောက်ရန် Co-op Translator MCP ကို အသုံးပြုပါ။"
- "ဤပုံရှိ စာသားကို ဂျပန်ဘာသာသို့ ဘာသာပြန်ပြီး ရလဒ်ကို သိမ်းဆည်းပါ။"
- "repository ဘာသာပြန်ခြင်းကို Spanish သို့ dry-run လုပ်ပြီး ဘာတွေပြောင်းလဲမည်ကို ပြောပြပါ။"
- "ကိုရီးယားဘာသာပြန် output သည် နောက်ဆုံးအခြေအနေဖြစ်မဖြစ် စစ်ဆေးပါ။"

Markdown နှင့် notebook များအတွက် MCP ကို နည်းလမ်းနှစ်မျိုးဖြင့် အသုံးပြုနိုင်သည်-

| မုဒ် | အသုံးပြုရန်အခြေအနေ | အဓိကကိရိယာများ |
| --- | --- | --- |
| Agent ကူညီပေးသည့်ပုံစံ | Co-op Translator LLM provider အထောက်အထားများ မလိုဘဲ MCP host agent သည် ၎င်း၏ကိုယ်ပိုင် model ဖြင့် အပိုင်းများကို ဘာသာပြန်သင့်သည့်အခါ။ | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Provider ကို အသုံးပြုသည့်ပုံစံ | Co-op Translator က Azure OpenAI၊ OpenAI သို့မဟုတ် Anthropic ကို တိုက်ရိုက်ခေါ်သုံးသင့်သည့်အခါ။ | `translate_markdown_content`, `translate_notebook_content` |

MCP provider အသုံးပြုသော Markdown ကိရိယာ ခေါ်ဆိုမှုပုံစံ-

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Setup\n\nInstall Co-op Translator first.",
    "language_code": "ko",
    "options": {
      "source_path": "docs/setup.md"
    }
  }
}
```

MCP ပုံကိရိယာ ခေါ်ဆိုမှုပုံစံ-

```json
{
  "tool": "translate_image_content",
  "arguments": {
    "image_path": "assets/architecture.png",
    "language_code": "ko",
    "output_path": "translated_images/ko/assets/architecture.png"
  }
}
```

MCP မှတစ်ဆင့် repository ဘာသာပြန်ခြင်းသည် မူလအားဖြင့် dry-run ဖြစ်သည်-

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": ["ko"],
    "translate_markdown": true,
    "translate_notebooks": true,
    "translate_images": false,
    "dry_run": true
  }
}
```

သင့်တော်သော အသုံးပြုမှုများ-

- agent သို့မဟုတ် editor အတွင်း သဘာဝဘာသာစကားဖြင့် ဘာသာပြန်သည့် လုပ်ဆောင်ပုံကို လိုချင်သည်။
- ပြင်ဆင်ထားသော အပိုင်းများကို host agent model က ဘာသာပြန်ပေးသည့် Markdown သို့မဟုတ် notebook ဘာသာပြန်ခြင်းကို လိုချင်သည်။
- repository တစ်ခုလုံးအစား ရွေးချယ်ထားသော အကြောင်းအရာကို agent က ဘာသာပြန်စေလိုသည်။
- repository တစ်ခုလုံးသို့ ရေးသားမှုမလုပ်မီ အတည်ပြုသည့်အဆင့်တစ်ခု လိုချင်သည်။
- Markdown၊ notebook၊ ပုံ၊ ပြန်လည်စစ်ဆေးခြင်းနှင့် လမ်းကြောင်းပြန်ရေးခြင်းကိရိယာများကို ပေးနိုင်သည့် interface တစ်ခုတည်းကို လိုချင်သည်။

## ၎င်းတို့ အတူတကွ အလုပ်လုပ်ပုံ

repository များကို ဘာသာပြန်သည့် လူများအတွက် CLI သည် မူလရွေးချယ်စရာအဖြစ် အကောင်းဆုံးဖြစ်သည်။ သင့် code က လုပ်ဆောင်ပုံကို ထိန်းချုပ်သည့်အခါ Python API သည် အကောင်းဆုံးဖြစ်သည်။ agent သို့မဟုတ် editor က လုပ်ဆောင်ပုံကို ထိန်းချုပ်သည့်အခါ MCP server သည် အကောင်းဆုံးဖြစ်သည်။

နည်းလမ်းသုံးမျိုးစလုံးသည် တူညီသော အများသုံး Co-op Translator API ကို အသုံးပြုသောကြောင့် CLI ဖြင့် စတင်နိုင်ပြီး နောက်ပိုင်းတွင် Python ဖြင့် အလိုအလျောက်လုပ်ဆောင်နိုင်သကဲ့သို့ agent က ဦးဆောင်သည့် လုပ်ဆောင်ပုံများ လိုအပ်လာသည့်အခါ MCP client များအတွက်လည်း တူညီသော စွမ်းရည်များကို အသုံးပြုနိုင်သည်။
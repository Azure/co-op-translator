# Python API

တည်ငြိမ်သော အများသုံး Python API ကို `co_op_translator.api`မှ export လုပ်ထားသည်။ ပေါင်းစည်းအသုံးပြုမှုအများစုတွင် အောက်ပါလုပ်ဆောင်ပုံများထဲမှ တစ်ခုကို အသုံးပြုသည်။

| အခြေအနေ | ဤအခါ အသုံးပြုရန် | အဓိက API များ |
| --- | --- | --- |
| ဖိုင် သို့မဟုတ် စာရွက်စာတမ်းတစ်ခုချင်းစီကို ဘာသာပြန်ရန် | သင့်အက်ပ်က မူရင်းအကြောင်းအရာကို ဖတ်ပြီး ဘာသာပြန်ရန် Co-op Translator ကို ခေါ်ကာ ရလဒ်ကို သိမ်းဆည်းမည့်နေရာကို ဆုံးဖြတ်သည်။ | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| လက်ခံသည့် agent ဖြင့် ဘာသာပြန်ရန် အကြောင်းအရာကို ပြင်ဆင်ရန် | သင့် MCP host သို့မဟုတ် အက်ပ်မော်ဒယ်က အပိုင်းများကို ဘာသာပြန်မည်ဖြစ်ပြီး Co-op Translator က အပိုင်းခွဲခြင်းနှင့် ပြန်လည်ပေါင်းစည်းခြင်းကို ကိုင်တွယ်မည်။ | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| repository တစ်ခုလုံးကို ဘာသာပြန်ရန် | Python API ကို CLI ကဲ့သို့ အလုပ်လုပ်စေပြီး ဖိုင်ရှာဖွေခြင်း၊ အထွက်လမ်းကြောင်းများ၊ မက်တာဒေတာ၊ ရှင်းလင်းခြင်းနှင့် ဖိုင်ရေးသားခြင်းတို့ကို ကိုင်တွယ်စေလိုသည်။ | `run_translation` |

အဆင့်နိမ့် `core`, `config`, `review`နှင့် `utils` တို့အောက်ရှိ module အများစုသည် ဤ API ဝင်ပေါက်များက အသုံးပြုသော အကောင်အထည်ဖော်မှုဆိုင်ရာ အသေးစိတ်များဖြစ်သည်။

MCP client များသည် [MCP Server](mcp.md)မှတစ်ဆင့် အများသုံး API တူညီမှုကို အသုံးပြုသည်။ Python ကို တိုက်ရိုက်ခေါ်သည့်အခါ ဤစာမျက်နှာကို အသုံးပြုပြီး Co-op Translator ကို agent သို့မဟုတ် editor တစ်ခုထံ ဖော်ထုတ်အသုံးပြုသည့်အခါ MCP လမ်းညွှန်ကို အသုံးပြုပါ။ CLI၊ Python API နှင့် MCP တို့အနက် ရွေးချယ်နေပါက [လုပ်ဆောင်ပုံကို ရွေးချယ်ပါ](workflows.md).

## API ကို ပထမဆုံးအသုံးပြုသည့် လုပ်ဆောင်စဉ်

Python ကုဒ်မှ Co-op Translator ကို ခေါ်သုံးမည်ဆိုလျှင် ဤနေရာမှ စတင်ပါ။

1. တွင် ဖော်ပြထားသည့်အတိုင်း LLM ပံ့ပိုးပေးသူကို ပြင်ဆင်သတ်မှတ်ပါ။ [ပြင်ဆင်သတ်မှတ်ခြင်း](configuration.md)host-agent ဘာသာပြန်မှုအတွက် Markdown သို့မဟုတ် notebook အပိုင်းများကိုသာ ပြင်ဆင်နေခြင်းမဟုတ်ပါက၊
2. သင့်အက်ပ်က ဖိုင် I/O ကို ပိုင်ဆိုင်စီမံမည်၊ မည်သည့်အရာက စီမံမည်ကို ဆုံးဖြတ်ပါ။
3. သင့်အက်ပ်က ဖိုင်တစ်ခုချင်းစီကို ဖတ်ပြီး ရေးသားသည့်အခါ content API များကို အသုံးပြုပါ။
4. အသုံးပြုပါ `run_translation` Co-op Translator က CLI ကဲ့သို့ repository တစ်ခုကို လုပ်ဆောင်စေလိုသည့်အခါ။
5. အသုံးပြုပါ `run_review` အလိုအလျောက်စနစ်တွင် ဆုံးဖြတ်ချက်ပြတ်သားသော စစ်ဆေးမှုများ လိုအပ်ပါက ဘာသာပြန်ပြီးနောက်။

| ရည်မှန်းချက် | စတင်အသုံးပြုမည့် API |
| --- | --- |
| Markdown string သို့မဟုတ် ဖိုင်တစ်ခုကို ဘာသာပြန်ရန် | `translate_markdown_content` |
| notebook payload တစ်ခုကို ဘာသာပြန်ရန် | `translate_notebook_content` |
| ပုံတစ်ပုံကို ဘာသာပြန်ရန် | `translate_image_content` |
| host agent ကို Markdown သို့မဟုတ် notebook အပိုင်းများ ဘာသာပြန်ခိုင်းရန် | `start_markdown_agent_translation` သို့မဟုတ် `start_notebook_agent_translation` |
| အထွက်လမ်းကြောင်းကို ရွေးပြီးနောက် ဘာသာပြန်ထားသော လင့်ခ်များကို ပြန်ရေးရန် | `rewrite_markdown_paths` သို့မဟုတ် `rewrite_notebook_paths` |
| repository တစ်ခုလုံးကို ဘာသာပြန်ရန် | `run_translation` |
| ဘာသာပြန်ထားသော အထွက်ကို စစ်ဆေးရန် | `run_review` |

## အခြေအနေ ၁- ဖိုင် သို့မဟုတ် စာရွက်စာတမ်းတစ်ခုချင်းစီကို ဘာသာပြန်ခြင်း

ဖိုင်၊ editor buffer၊ notebook payload၊ MCP တောင်းဆိုချက် သို့မဟုတ် စိတ်ကြိုက် pipeline ထည့်သွင်းချက်တစ်ခု ရှိပြီးသားဖြစ်သည့်အခါ ဤလုပ်ဆောင်ပုံကို အသုံးပြုပါ။ သင့်ကုဒ်က ဖိုင် I/O ကို စီမံသည်။

1. မူရင်းအကြောင်းအရာကို ဖတ်ပါ။
2. content ဘာသာပြန် API ကို ခေါ်ပါ။
3. ဘာသာပြန်ထားသော အကြောင်းအရာကို project ဘာသာပြန်ဖိုလ်ဒါတွင် ရေးသားမည်ဆိုပါက လမ်းကြောင်းပြန်ရေး API ကို ရွေးချယ်ခေါ်နိုင်သည်။
4. ရလဒ်ကို သင့်အက်ပ်မှ သိမ်းဆည်းပါ သို့မဟုတ် ပြန်ပေးပါ။

content ဘာသာပြန် API များသည် project ကို ရှာဖွေစစ်ဆေးခြင်း၊ မက်တာဒေတာရေးသားခြင်း၊ ရှင်းလင်းချက်များ ထပ်ဖြည့်ခြင်း သို့မဟုတ် လင့်ခ်များကို အလိုအလျောက်ပြန်ရေးခြင်း မလုပ်ပါ။

### Markdown ဖိုင်

```python
import asyncio
from pathlib import Path

from co_op_translator.api import (
    rewrite_markdown_paths,
    translate_markdown_content,
)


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
        policy={
            "language_code": "ko",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["markdown", "images"],
        },
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

ဘာသာပြန်ထားသော Markdown ကို Co-op Translator project ပုံစံအတွင်း သိမ်းဆည်းမည်မဟုတ်ပါက `rewrite_markdown_paths` ကို ကျော်ပြီး ဘာသာပြန်ထားသော string ကို တိုက်ရိုက်သိမ်းဆည်းပါ။

### Notebook ဖိုင်

```python
import asyncio
from pathlib import Path

from co_op_translator.api import (
    rewrite_notebook_paths,
    translate_notebook_content,
)


async def main() -> None:
    source_path = Path("docs/tutorial.ipynb")
    target_path = Path("translations/ja/docs/tutorial.ipynb")

    translated_json = await translate_notebook_content(
        source_path.read_text(encoding="utf-8"),
        "ja",
        {"source_path": source_path},
    )

    rewritten_json = rewrite_notebook_paths(
        translated_json,
        source_path=source_path,
        target_path=target_path,
        policy={
            "language_code": "ja",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["notebook", "images"],
        },
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten_json, encoding="utf-8")


asyncio.run(main())
```

`translate_notebook_content` သည် Markdown cell များကို ဘာသာပြန်ပြီး Markdown မဟုတ်သော cell များကို မပြောင်းလဲဘဲ ထိန်းသိမ်းသည်။ လမ်းကြောင်းပြန်ရေးခြင်းကို Markdown cell များတွင်သာ အသုံးပြုသည်။

### ပုံဖိုင်

```python
from pathlib import Path

from co_op_translator.api import translate_image_content

source_path = Path("docs/images/hero.png")
target_path = Path("translated_images/fr/hero.png")

translated_image = translate_image_content(
    source_path,
    "fr",
    {
        "root_dir": ".",
        "fast_mode": False,
    },
)

target_path.parent.mkdir(parents=True, exist_ok=True)
translated_image.save(target_path)
```

`translate_image_content` သည် မူရင်းပုံကို ဖတ်ရှုပြီး ဖော်ပြထားသော `PIL.Image.Image`ကို ပြန်ပေးသည်။ ဘာသာပြန်ထားသော ပုံမက်တာဒေတာကို ရေးသားခြင်းမပြုပါ။

## အခြေအနေ ၂- repository တစ်ခုလုံးကို ဘာသာပြန်ခြင်း

Python API ကို `translate` CLI ကဲ့သို့ အလုပ်လုပ်စေလိုသည့်အခါ ဤလုပ်ဆောင်ပုံကို အသုံးပြုပါ။ `run_translation` သည် ပံ့ပိုးထားသောဖိုင်များကို ရှာဖွေပြီး ရွေးချယ်ထားသော အကြောင်းအရာအမျိုးအစားများကို ဘာသာပြန်ခြင်း၊ လမ်းကြောင်းများပြန်ရေးခြင်း၊ အထွက်ဖိုင်များရေးသားခြင်း၊ မက်တာဒေတာအသစ်ပြင်ဆင်ခြင်းနှင့် ရှင်းလင်းခြင်းကဲ့သို့ ဘာသာပြန်ထိန်းသိမ်းရေးလုပ်ငန်းများကို လုပ်ဆောင်သည်။

`run_translation` သည် project တစ်ခုလုံးကို စီမံညှိနှိုင်းရန် အကြံပြုထားသော ဝင်ပေါက်ဖြစ်သည်။ `translate_project` ကို လုပ်ဆောင်ပုံတူညီသည့် လိုက်ဖက်ညီမှု alias အဖြစ် export လုပ်ထားသည်။

လက်ရှိ repository ရှိ Markdown ဖိုင်များကို ကိုရီးယားနှင့် ဂျပန်ဘာသာသို့ ဘာသာပြန်ပါ။

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

သတ်မှတ်ထားသော project root မှ notebook များကိုသာ ဘာသာပြန်ပါ။

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

ဖိုင်များမရေးဘဲ ဘာသာပြန်မည့်ပမာဏကို ကြိုတင်ကြည့်ရှုပါ။

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

agent လုပ်ဆောင်မှုအတွက် ရင်းမြစ်၊ အထွက်၊ ရှာဖွေမှုနှင့် context ဆက်တင်များကို တိတိကျကျ သတ်မှတ်ပါ။

```python
run_translation(
    language_codes="ko ja",
    source="docs",
    output="docs/i18n",
    include=["guides/**/*.md"],
    exclude=["archive/**"],
    markdown=True,
    context_file="translation-context.md",
    dry_run=True,
    plan_json_path="artifacts/translation-plan.json",
)
```

`source` နှင့် `output` တို့သည် `root_dir` နှင့် `translations_dir`.
တို့အတွက် alias များဖြစ်သည်။
မျှဝေသုံးသော လမ်းကြောင်းဖြေရှင်းကိရိယာသည် source အတွင်း ထည့်ထားသော အထွက်လမ်းကြောင်းကို အလိုအလျောက် ဖယ်ထုတ်သည်။ context string သို့မဟုတ် UTF-8 context ဖိုင်ကို
မဖြစ်မနေလိုက်နာရမည့် syntax ထိန်းသိမ်းရေးစည်းမျဉ်းများပြီးနောက်၊ မူရင်းအကြောင်းအရာမတိုင်မီ ထည့်သွင်းသည်။

ဘာသာပြန်အဆင့်တစ်ခုစီအတွင်း text ဖိုင်များကို တစ်ပြိုင်နက် ဘာသာပြန်ပါ။

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` သည် အပေါင်းကိန်းပြည့်ဖြစ်ရမည်ဖြစ်ပြီး မူလတန်ဖိုးမှာ `1`ဖြစ်သည်။ ၎င်းသည် လက်ရှိလုပ်ဆောင်နေသော
ဖိုင်/နှင့် ဘာသာစကားအလုပ်များကို ကန့်သတ်ပြီး၊ ခေတ်မမီတော့သော ဘာသာပြန်များနှင့် README သာရှိသော ဘာသာစကားများလည်း ပါဝင်သည်။
ပုံများတွင် ရှိပြီးသား တစ်ပြိုင်နက်လုပ်ဆောင်မှုကို ဆက်လက်အသုံးပြုပြီး root များနှင့် အုပ်စုများကို အစဉ်လိုက် လုပ်ဆောင်ဆဲဖြစ်သည်။
သင့် provider ၏ quota နှင့် ကိုက်ညီမည့် ကန့်သတ်ချက်ကို ရွေးပါ။ ၎င်းသည်
တစ်မိနစ်လျှင် တောင်းဆိုမှုအရေအတွက်ကို ကန့်သတ်သော စနစ်မဟုတ်ပါ။ အလုပ်များ
ဖိုင်/နှင့် ဘာသာစကားအတွဲတို့နှင့် ဆက်စပ်နေသည့် ရလဒ်များသည် အစီအစဉ်မတူညီဘဲ ပြီးဆုံးသည့်အခါတွင်လည်း မပျောက်ပါ။

ပေါင်းစည်းအသုံးပြုမှုအတွက် ဖွဲ့စည်းပုံကျသော တိုးတက်မှုဖြစ်ရပ်များကို မှတ်တမ်းတင်ပါ။

```python
from co_op_translator.api import TranslationEvent, run_translation


def on_event(event: TranslationEvent) -> None:
    payload = event.to_dict()
    # Store payload in your job-event table or stream it to your UI.


run_translation(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    progress_callback=on_event,
)
```

ဖြစ်ရပ်များသည် ဗားရှင်းသတ်မှတ်ထားသော schema `co-op.translation.event.v1`ကို အသုံးပြုသည်။ ပေါင်းစည်းအသုံးပြုမှုများသည်
နှင့် `type` ကဲ့သို့ တည်ငြိမ်သော အကွက်များကိုသာ အားကိုးသင့်ပြီး `stage_key`လူဖတ်ရှုရန် ရည်ရွယ်သော
ကွန်ဆိုးလ်စာသား သို့မဟုတ် `stage_label`ကို မမှီခိုသင့်ပါ။ ဖြစ်ရပ်တိုင်းတွင် `schema`, `type`,
`run_id`နှင့် `timestamp`ပါဝင်ပြီး၊ အမျိုးအစားအလိုက် အကွက်များတွင် ဖိုင်နှင့် ဘာသာစကား၊
ပြန်လည်ကြိုးစားသည့် အပိုင်းနှင့် အကြိမ်၊ အဆင့်တိုးတက်မှု၊ ခန့်မှန်းချက်များနှင့် နောက်ဆုံးဘာသာပြန်ပြီး/မအောင်မြင်သည့် အရေအတွက်တို့ ပါဝင်သည်။ ဖြစ်ရပ်များတွင် provider အထောက်အထားများ၊ prompt များ သို့မဟုတ်
ဘာသာပြန်ထားသော စာရွက်စာတမ်းအကြောင်းအရာများ မပါဝင်ပါ။
ဖြစ်သည်။

ကို သတ်မှတ်ထားပါက `plan_json_path` သည်
`co-op.translation.plan.v1`ကို အသုံးပြုသည်။ ၎င်းသည် ဖြေရှင်းပြီးသော လမ်းကြောင်းများ၊ ထည့်သွင်း/ဖယ်ထုတ်မှုပုံစံများ၊ ဘာသာစကားများ၊ အသစ်၊
ခေတ်မမီတော့သော/လက်ရှိ ဖိုင်နှင့် ဘာသာစကားအတွဲများ၊ ခန့်မှန်းချက်များနှင့်/provider ဝင်ရောက်ခွင့် လိုအပ်ခြင်း ရှိ၊ မရှိတို့ကို မှတ်တမ်းတင်သည်။ root များစွာပါဝင်သော plan တွင် root တစ်ခုစီအတွက် မှတ်တမ်းများပါသည့်
array `plans`
တစ်ခု ပါဝင်သည်။

content root အများအပြားကို ခေါ်ဆိုမှုတစ်ခုတည်းဖြင့် ဘာသာပြန်ပါ။

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

ဘာသာပြန်ချက်များကို သတ်မှတ်ထားသော အထွက်အုပ်စုများထဲသို့ ရေးပါ။

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ja",
    markdown=True,
    groups=[
        ("./course-a", "./localized/course-a"),
        ("./course-b", "./localized/course-b"),
    ],
)
```

ဘာသာစကားတစ်ခုစီတွင် nested subdirectory ပါဝင်စေရန် ဘာသာစကားအလိုက် placeholder တစ်ခုကို အသုံးပြုပါ။

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    groups=[
        ("./course", "./translations/<lang>/course"),
    ],
)
```

အောက်ပါတို့အနက် တစ်ခုမျှ `markdown`, `notebook`သို့မဟုတ် `images` ကို သတ်မှတ်မထားပါက API သည် ပံ့ပိုးထားသော အမျိုးအစားအားလုံးဖြစ်သည့် Markdown၊ notebook နှင့် ပုံများကို ဘာသာပြန်သည်။

<a id="configure-markdown-recovery-models"></a>

**Markdown ပြန်လည်ရယူရေး မော်ဒယ်များကို ပြင်ဆင်သတ်မှတ်ပါ**

Python ဘာသာပြန်လုပ်ဆောင်မှုအတွက် အဓိကမော်ဒယ်နှင့် ပြန်လည်အသုံးပြုမည့် မော်ဒယ်ကို ရွေးချယ်ရန် ပထမဆုံး ပြင်ဆင်သတ်မှတ်ထားသော Azure OpenAI ရင်းမြစ်မှ deployment အမည်များကို ပေးပါ။
။

```python
from co_op_translator.api import MarkdownModelOptions, run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    markdown_models=MarkdownModelOptions(
        primary_deployment="markdown-primary",
        recovery_deployment="markdown-recovery",
        max_recovery_calls=20,
    ),
)
```

အဓိက deployment သည် အပိုင်း၏ အထွက်စစ်ဆေးမှုကို နှစ်ကြိမ် မအောင်မြင်ပါက Co-op
Translator သည် ထိုအပိုင်းအတွက် ပြန်လည်အသုံးပြုမည့် deployment ကို တစ်ကြိမ် အသုံးပြုသည်။ ဘာသာပြန်သူက
အပိုင်း၏ အစကို အတည်ပြုပြီးပါက ကျန်နေသော အပိုင်းကိုသာ ပေးပို့သည်။ ခေါ်ဆိုမှုကန့်သတ်ချက်
သည် ဤလုပ်ဆောင်မှုရှိ ဖိုင်နှင့် အုပ်စုအားလုံးအပေါ် သက်ရောက်သည်။ ဘာသာစကား
အများအပြား တောင်းဆိုပါက ကန့်သတ်ချက်ကို ညီတူညီမျှ ခွဲဝေပြီး ပိုနေသောခေါ်ဆိုမှုများကို
တောင်းဆိုမှုအစီအစဉ်အလိုက် ခွဲဝေသည်။ ဘာသာစကားအရေအတွက်က ကန့်သတ်ချက်ထက်
ကျော်လွန်ပါက လုပ်ဆောင်မှုတွင် ခေါ်ဆိုမှုလက်ကျန်ရှိသရွေ့ ဘာသာစကားတစ်ခုစီက ခေါ်ဆိုမှုတစ်ကြိမ်စီ အသုံးပြုနိုင်သည်။

လင့်ခ် သို့မဟုတ် ကုဒ်နေရာချထားမှု အတည်ပြုစစ်ဆေးခြင်း မအောင်မြင်ပါက ပြန်လည်ကြိုးစားရာတွင် တည်းဖြတ်နိုင်သော
စာသားအပိုင်းများကို ဘာသာပြန်ပြီး မူရင်း Markdown အတွင်း ပြန်လည်ပေါင်းစည်းကာ ရလဒ်ကို စစ်ဆေးသည်။
Markdown မော်ဒယ်ကို တိတိကျကျ သတ်မှတ်ထားသည့်အခါ အတည်ပြုစစ်ဆေးမှုတွင် စာကြောင်းတစ်ကြောင်းစီရှိ ကာကွယ်ထားသော လင့်к болон
код marker များ၏ မူရင်းအစီအစဉ်ကို ထိန်းသိမ်းပြီး ထို marker များအပြင်ဘက်တွင် အသစ်ထည့်ထားသော
Markdown ကုဒ်ကို ပယ်ချသည်။

### လက်ခံထားသော လူသားတည်းဖြတ်မှုများကို ဘာသာပြန်အခြေအနေ provider ဖြင့် ထိန်းသိမ်းပါ

မူလသတ်မှတ်ချက်အရ Co-op Translator သည် ဖိုင်အဆင့်အလိုက် ဆက်လက်လုပ်ဆောင်သည်။ မူရင်း hash ကိုက်ညီသော
ပြီးစီးပြီးသားဖိုင်များကို ကျော်သွားပြီး မအောင်မြင်သောဖိုင်များကို နောက်တစ်ကြိမ်တွင် ထပ်ကြိုးစားသည်။
Markdown မူရင်းဖိုင်သည် ခေတ်မမီတော့ပါက ဘာသာပြန်ဖိုင်တစ်ခုလုံးကို ပြန်ထုတ်ပေးသည်။
အပိုင်းအဆင့် ဆက်လက်လုပ်ဆောင်မှုအခြေအနေကို သိမ်းဆည်းခြင်းကို လက်ရှိတွင် မရရှိနိုင်သေးပါ။ Hosted
ပေါင်းစည်းအသုံးပြုမှုများသည် ရွေးချယ်စရာအဖြစ် `TranslationStateProvider` ကို ပေး၍ မပြောင်းလဲသေးသော မူရင်း
အပိုင်းများရှိ လူသားတည်းဖြတ်မှုများကို ထိန်းသိမ်းနိုင်သည်။

provider သည် နောက်ဆုံးလက်ခံထားသော မူရင်း/နှင့် ဘာသာပြန်အတွဲကို ပေးပြီး ဘာသာပြန်
ကိုယ်စားလှယ်လောင်းအသစ်တစ်ခုစီကို မှတ်တမ်းတင်သည်။ လက်ခံမလက်ခံ ဆုံးဖြတ်ခြင်းသည် ပေါင်းစည်းအသုံးပြုသူ၏ တာဝန်ဖြစ်သည်—ဥပမာ၊
ဘာသာပြန်ချက် pull request ကို merge လုပ်ပြီးနောက်။

```python
from pathlib import Path

from co_op_translator.api import (
    TranslationBaseline,
    TranslationUpdate,
    run_translation,
)


class DatabaseTranslationState:
    def load_baseline(
        self,
        *,
        source_path: Path,
        translation_path: Path,
        language_code: str,
    ) -> TranslationBaseline | None:
        row = load_accepted_translation(
            source_path=source_path,
            translation_path=translation_path,
            language_code=language_code,
        )
        if row is None:
            return None
        return TranslationBaseline(
            source_text=row.source_text,
            target_text=row.target_text,
            revision=row.accepted_revision,
        )

    def record_candidate(
        self,
        *,
        source_path: Path,
        translation_path: Path,
        language_code: str,
        source_text: str,
        target_text: str,
        update: TranslationUpdate,
    ) -> None:
        save_translation_candidate(
            source_path=source_path,
            translation_path=translation_path,
            language_code=language_code,
            source_text=source_text,
            target_text=target_text,
            mode=update.mode,
            fallback_reason=update.fallback_reason,
        )


run_translation(
    language_codes="ko",
    root_dir="./course",
    markdown=True,
    translation_state_provider=DatabaseTranslationState(),
)
```

လက်ခံထားသော အခြေခံဗားရှင်း မှန်ကန်စွာရှိသည့် Markdown ဖိုင်များအတွက် Co-op Translator သည်
ထိပ်ဆုံးအဆင့် Markdown အပိုင်းများကို ကိုက်ညှိသည်။ မပြောင်းလဲသော မူရင်းအပိုင်းများတွင် လက်ရှိဘာသာပြန်ထားသော
အပိုင်းများကို ပြန်လည်အသုံးပြုပြီး လူများပြုလုပ်ထားသော တည်းဖြတ်မှုများကိုပါ ထိန်းသိမ်းသည်။ ပြောင်းလဲထားသော သို့မဟုတ် အသစ်ထည့်ထားသော မူရင်းအပိုင်းများကို
ဘာသာပြန်ရန် ပေးပို့ပြီး ဖျက်ထားသော မူရင်းအပိုင်းများကို ဖယ်ရှားသည်။ ကိုက်ညှိမှု မရှင်းလင်းပါက၊
ပစ်မှတ်ဖွဲ့စည်းပုံ ပြောင်းလဲပါက၊ အပိုင်းဘာသာပြန်ချက် မမှန်ကန်ပါက သို့မဟုတ် အခြေခံဗားရှင်း
မရှိပါက Co-op Translator သည် လုံခြုံစွာ ရှိပြီးသား ဖိုင်တစ်ခုလုံး
ဘာသာပြန်သည့် လုပ်ဆောင်ပုံသို့ ပြန်သွားသည်။

ဤ API သည် စာရွက်စာတမ်းဘာသာပြန်မှုအခြေအနေကို သိမ်းဆည်းခြင်းဖြစ်ပြီး၊ စာရွက်စာတမ်းအနှံ့ အသုံးပြုနိုင်သော စကားစု သို့မဟုတ်
အပိုင်းဘာသာပြန်မှု မှတ်ဉာဏ်ကို သိမ်းဆည်းခြင်းမဟုတ်ပါ။ လက်ရှိတွင် Markdown project
ဘာသာပြန်မှုအတွက်သာ သက်ဆိုင်သည်။ Notebook နှင့် ပုံတို့၏ လုပ်ဆောင်ပုံ မပြောင်းလဲပါ။ `update=True`
ကို ပေးခြင်းသည် ဖိုင်တစ်ခုလုံးကို ပြန်ထုတ်ရန် တောင်းဆိုခြင်းဖြစ်သည်။

ဖိုင်တစ်ခု သို့မဟုတ် တစ်ခုထက်ပို၍ ဘာသာပြန်၍မရပါက `run_translation` သည် project လုပ်ငန်းစဉ်ပြီးဆုံးပြီးနောက်
`PartialTranslationError` အစား
ကို ဖြစ်ပေါ်စေသည်။ ၎င်း၏ `translated`, `failed`,
နှင့် `errors` အကွက်များက တစ်စိတ်တစ်ပိုင်းရလဒ်ကို ဖော်ပြသည်။ ပေါင်းစည်းအသုံးပြုသူများသည် ဘာသာပြန်၍မရသောဖိုင်များအတွက် ယခင်လက်ခံထားသော
ဘာသာပြန်အခြေအနေကို ဆက်လက်ထိန်းသိမ်းထားသင့်သည်။

## ဘာသာပြန်ထားသော အထွက်ကို စစ်ဆေးရန်

`run_review` သည် LLM သို့မဟုတ် Vision အထောက်အထားမလိုဘဲ ဆုံးဖြတ်ချက်ပြတ်သားသော ဘာသာပြန်စစ်ဆေးမှုများကို လုပ်ဆောင်သည်။

!!! မှတ်ချက် "Beta"
    `run_review` သည် beta အဆင့်ရှိ ဆုံးဖြတ်ချက်ပြတ်သားသော စစ်ဆေးရေး API ဖြစ်သည်။ ၎င်းသည် မော်ဒယ် provider များကို ခေါ်ခြင်း သို့မဟုတ် ဖိုင်များရေးသားခြင်း မပြုသော်လည်း စစ်ဆေးမှုများနှင့် ပြဿနာ schema များ ပြောင်းလဲလာနိုင်သည်။

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

README သာ ဘာသာပြန်ပြီးနောက် စစ်ဆေးရာတွင် တူညီသော scope ကို အသုံးပြုပါ။

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` သည် `README.md` ကိုသာ စစ်ဆေးပြီး၊ ပြင်ဆင်သတ်မှတ်ထားသော source root တစ်ခုစီအောက်ရှိ
စိတ်ကြိုက် `groups` နှင့် အထွက်ဖိုလ်ဒါများလည်း ပါဝင်သည်။ အခြားစာရွက်စာတမ်းများနှင့် အတွင်းပိုင်း
README များကို ဖယ်ထုတ်ထားသည်။ မူရင်း README မရှိပါက `ValueError`ကို ဖြစ်ပေါ်စေပြီး၊ မအောင်မြင်သော
ဘာသာပြန်စစ်ဆေးမှုများက `RuntimeError`.

အခြေခံ ref နှင့် နှိုင်းယှဉ်၍ ပြောင်းလဲထားသောဖိုင်များကိုသာ စစ်ဆေးပြီး GitHub-flavored အထွက်ကို ပြပါ။

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    changed_from="origin/main",
    output_format="github",
)
```

## ကူးယူအသုံးပြုနိုင်သော API ဥပမာများ

ဖိုင်များမရေးဘဲ Markdown အကြောင်းအရာကို ဘာသာပြန်ပါ။

```python
import asyncio

from co_op_translator.api import translate_markdown_content


async def main() -> None:
    translated = await translate_markdown_content(
        "# Hello\n\nWelcome to the course.",
        "ko",
    )
    print(translated)


asyncio.run(main())
```

Markdown ဘာသာပြန်စဉ်တွင် fenced၊ indented နှင့် inline code၊ HTTP(S) URL များ၊
GitHub fragment destination များ၊ Markdown လင့်ခ်နှင့် ပုံ destination များ၊ မော်ဒယ်ထံ စာသားပေးပို့မီ
`href`/`src` HTML attribute များကို ကာကွယ်ထားသည်။ မြင်ရသော လင့်ခ်
စာသားများ၊ HTML စာသားနှင့် ပတ်ဝန်းကျင်ရှိ စာသားများကို ဘာသာပြန်နိုင်သည်။ ပတ်ဝန်းကျင်
ကိန်းရှင်အမည်များ၊ shell command များ၊ ဖိုင်လမ်းကြောင်းများနှင့် ပရိုဂရမ်းမင်း identifier များကို code span
များအတွင်း ထည့်ပါ၊ သို့မဟုတ် `context` သို့မဟုတ်
`context_file`.

မှတစ်ဆင့် ထိန်းသိမ်းရန် လမ်းညွှန်ချက်ကို တိတိကျကျပေးပါ။

```python
import asyncio

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


async def main() -> None:
    translated = await translate_markdown_content(
        "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
        "ko",
        {"source_path": "docs/guide.md"},
    )
    rewritten = rewrite_markdown_paths(
        translated,
        source_path="docs/guide.md",
        target_path="translations/ko/docs/guide.md",
        policy={
            "language_code": "ko",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["markdown", "images"],
        },
    )
    print(rewritten)


asyncio.run(main())
```

Markdown လင့်ခ်များကို ဘာသာပြန်ပြီး ပြန်ရေးပါ။

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

Python မှ repository တစ်ခုကို ဘာသာပြန်ပါ။

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=[
        "./docs",
        "./labs",
    ],
)
```

root အများအပြားကို ဘာသာပြန်ပါ။

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    markdown=True,
    glossaries=[
        "Co-op Translator",
        "Azure AI Foundry",
        "GitHub Actions",
    ],
)
```

## အများသုံး ဝင်ပေါက်များ

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    finish_markdown_agent_translation,
    finish_notebook_agent_translation,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    start_markdown_agent_translation,
    start_notebook_agent_translation,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

::: co_op_translator.api.translate_markdown_content

::: co_op_translator.api.translate_notebook_content

::: co_op_translator.api.translate_image_content

::: co_op_translator.api.start_markdown_agent_translation

::: co_op_translator.api.finish_markdown_agent_translation

::: co_op_translator.api.start_notebook_agent_translation

::: co_op_translator.api.finish_notebook_agent_translation

::: co_op_translator.api.rewrite_markdown_paths

::: co_op_translator.api.rewrite_notebook_paths

::: co_op_translator.api.MarkdownTranslationOptions

::: co_op_translator.api.NotebookTranslationOptions

::: co_op_translator.api.ImageTranslationOptions

::: co_op_translator.api.TranslationBaseline

::: co_op_translator.api.TranslationStateProvider

::: co_op_translator.api.TranslationUpdate

::: co_op_translator.api.run_translation

::: co_op_translator.api.translate_project

::: co_op_translator.api.run_review

## Content ဘာသာပြန် API များ

content ဘာသာပြန် API များသည် editor extension၊ MCP tool၊ notebook processor သို့မဟုတ် စိတ်ကြိုက် pipeline ကဲ့သို့ မှတ်ဉာဏ်ထဲတွင် အကြောင်းအရာရှိပြီးသားဖြစ်သော ပေါင်းစည်းအသုံးပြုမှုများအတွက် ရည်ရွယ်ထားသည်။

| လုပ်ဆောင်ချက် | ထည့်သွင်းချက် | အထွက် | ဖိုင် I/O | မှတ်ချက်များ |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | မရှိ | အချိန်မကိုက်ညီသော လုပ်ဆောင်မှု။ Markdown အကြောင်းအရာကိုသာ ဘာသာပြန်သည်။ လင့်ခ်များကို ပြန်ရေးခြင်း၊ မက်တာဒေတာရေးသားခြင်း သို့မဟုတ် ရှင်းလင်းချက်များ ထပ်ဖြည့်ခြင်း မပြုပါ။ |
| `translate_notebook_content` | Notebook JSON `str` သို့မဟုတ် `dict` | Notebook JSON `str` | မရှိ | အချိန်မကိုက်ညီသော လုပ်ဆောင်မှု။ Markdown cell များကို ဘာသာပြန်ပြီး Markdown မဟုတ်သော cell များကို ထိန်းသိမ်းသည်။ လင့်ခ်များကို ပြန်ရေးခြင်း၊ မက်တာဒေတာရေးသားခြင်း သို့မဟုတ် ရှင်းလင်းချက်များ ထပ်ဖြည့်ခြင်း မပြုပါ။ |
| `translate_image_content` | ပုံဖိုင်လမ်းကြောင်း | `PIL.Image.Image` | မူရင်းပုံကိုသာ ဖတ်သည် | တစ်ပြိုင်တည်းလုပ်ဆောင်သည်။ ပုံထဲရှိ စာသားကို ထုတ်ယူပြီး ဘာသာပြန်ကာ ပုံဖော်ပြီးသားပုံကို ပြန်ပေးသည်။ ဘာသာပြန်ထားသော ပုံ metadata ကို မသိမ်းဆည်းပါ။ |

`translate_markdown_content` နှင့် `translate_notebook_content` ၎င်းတို့၏ ရွေးချယ်စရာများမှတစ်ဆင့် `source_path` ရွေးချယ်နိုင်သော ရွေးချယ်စရာများကို လက်ခံသည်။ လမ်းကြောင်းကို ဘာသာပြန်သူထံ context အဖြစ် ပေးပို့သည်။ ဘာသာပြန်ပြီးနောက် ပရောဂျက်အလိုက် လမ်းကြောင်းပြန်လည်ရေးသားခြင်းအတွက် ခေါ်ဆိုသူများတွင် တာဝန်ရှိသည်။

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

တူညီသော ရွေးချယ်စရာများကို dictionary များအဖြစ်လည်း ပေးပို့နိုင်သည်။

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## Agent အကူအညီဖြင့် ဘာသာပြန်သည့် API များ

Agent အကူအညီဖြင့် ဘာသာပြန်သည့် API များသည် Co-op Translator မှတစ်ဆင့် ပြင်ဆင်သတ်မှတ်ထားသော LLM provider ကို မခေါ်ဆိုပါ။ ၎င်းတို့သည် host agent က ဘာသာပြန်ရန် Markdown သို့မဟုတ် notebook အပိုင်းများကို ပြင်ဆင်ပေးပြီး၊ ဘာသာပြန်ထားသော အပိုင်းများမှ နောက်ဆုံးအကြောင်းအရာကို ပြန်လည်တည်ဆောက်ပေးသည်။

| လုပ်ဆောင်ချက် | ရည်ရွယ်ချက် |
| --- | --- |
| `start_markdown_agent_translation` | အပိုင်းများ၊ prompt များနှင့် ပြန်လည်တည်ဆောက်ရန်အခြေအနေတို့ပါဝင်သော ကိုယ်တိုင်ပြည့်စုံသည့် Markdown အလုပ်တစ်ခုကို ပြန်ပေးသည်။ |
| `finish_markdown_agent_translation` | အလုပ်တစ်ခုနှင့် host agent က ဘာသာပြန်ထားသော အပိုင်းများမှ Markdown ကို ပြန်လည်တည်ဆောက်သည်။ |
| `start_notebook_agent_translation` | host agent ဘာသာပြန်ရန် Markdown-cell အပိုင်းများပါဝင်သော notebook အလုပ်တစ်ခုကို ပြန်ပေးသည်။ |
| `finish_notebook_agent_translation` | code cell များ၊ output များနှင့် metadata များကို ထိန်းသိမ်းထားရင်း notebook JSON ကို ပြန်လည်တည်ဆောက်သည်။ |

ဤလုပ်ငန်းစဉ်သည် အဓိကအားဖြင့် MCP host များအတွက် ရည်ရွယ်ထားသည်။ provider ခေါ်ဆိုမှုများကို Co-op Translator က စီမံပေးသည့် production repository ဘာသာပြန်မှု လိုအပ်ပါက၊ `translate_markdown_content`, `translate_notebook_content`ကို အသုံးပြုပါ၊ သို့မဟုတ် `run_translation`.

## လမ်းကြောင်းပြန်ရေးသားသည့် API များ

လမ်းကြောင်းပြန်ရေးသားသည့် API များသည် ဘာသာပြန်ခြင်းမလုပ်ပါ။ မူရင်းလမ်းကြောင်း၊ ဘာသာပြန်ထားသော ပစ်မှတ်လမ်းကြောင်းနှင့် ပရောဂျက်ဖွဲ့စည်းပုံကို ခေါ်ဆိုသူများ သိရှိပြီးနောက် လင့်ခ်များနှင့် frontmatter လမ်းကြောင်းများကို အပ်ဒိတ်လုပ်ပေးသည်။

| လုပ်ဆောင်ချက် | အကျုံးဝင်မှု | မှတ်စုများ |
| --- | --- | --- |
| `rewrite_markdown_paths` | Markdown စာကိုယ်နှင့် frontmatter | ဘာသာပြန်ထားသော ပစ်မှတ်အတွက် Markdown လင့်ခ်များနှင့် ပံ့ပိုးထားသော frontmatter လမ်းကြောင်းအကွက်များကို ပြန်ရေးသည်။ |
| `rewrite_notebook_paths` | notebook JSON ရှိ Markdown cell များ | Markdown cell တစ်ခုစီတွင် Markdown လမ်းကြောင်းပြန်ရေးသားခြင်းကို လုပ်ဆောင်ပြီး Markdown မဟုတ်သော cell များကို မပြောင်းလဲဘဲ ထားသည်။ |

အဆိုပါ `policy` argument သည် အောက်ပါအကွက်များပါဝင်သော dictionary ဖြစ်နိုင်သည်။

| အကွက် | မဖြစ်မနေလိုအပ်သည် | ရည်ရွယ်ချက် |
| --- | --- | --- |
| `language_code` | ဟုတ်သည် | ကဲ့သို့သော ပစ်မှတ်ဘာသာစကားကုဒ် `"ko"` သို့မဟုတ် `"pt-BR"`. |
| `root_dir` | မလိုအပ်ပါ | မူရင်းပရောဂျက်၏ root လမ်းကြောင်း။ မူလတန်ဖိုးမှာ `"."`. |
| `translations_dir` | မလိုအပ်ပါ | စာသားဘာသာပြန်ထုတ်ပေးမည့် လမ်းညွှန်။ မူလတန်ဖိုးမှာ `translations` အောက်ရှိ `root_dir`. |
| `translated_images_dir` | မလိုအပ်ပါ | ဘာသာပြန်ထားသောပုံများ ထုတ်ပေးမည့် လမ်းညွှန်။ မူလတန်ဖိုးမှာ `translated_images` အောက်ရှိ `root_dir`. |
| `translation_types` | မလိုအပ်ပါ | ဖွင့်ထားသော ဘာသာပြန်အမျိုးအစားများ။ မူလတန်ဖိုးများမှာ Markdown၊ notebook နှင့် ပုံများဖြစ်သည်။ |
| `lang_subdir` | မလိုအပ်ပါ | ဘာသာစကားဖိုင်တွဲတစ်ခုစီအောက်ရှိ ရွေးချယ်နိုင်သော ဖိုင်တွဲခွဲ။ |

## ပရောဂျက်ဘာသာပြန်မှု ပါရာမီတာများ

| ပါရာမီတာ | အမျိုးအစား | မူလတန်ဖိုး | ရည်ရွယ်ချက် |
| --- | --- | --- | --- |
| `language_codes` | `str` | မဖြစ်မနေလိုအပ်သည် | ကဲ့သို့သော နေရာလွတ်ဖြင့် ခွဲထားသည့် ပစ်မှတ်ဘာသာစကားကုဒ်များ `"ko ja fr"`သို့မဟုတ် `"all"`။ အမည်လွဲကုဒ်များကို စံ BCP 47 တန်ဖိုးများအဖြစ် ပုံမှန်ပြောင်းလဲပေးသည်။ |
| `root_dir` | `str` | `"."` | ဘာသာပြန်ပစ်မှတ်တစ်ခုအတွက် ပရောဂျက် root။ `root_dirs` သို့မဟုတ် `groups` ကို ပေးထားပါက လျစ်လျူရှုသည်။ |
| `source` | `str \| Path \| None` | `None` | အောက်ပါတို့အတွက် အမည်လွဲ `root_dir` ဘာသာပြန်ပစ်မှတ်တစ်ခုအတွက်။ |
| `update` | `bool` | `False` | ရွေးချယ်ထားသော ဘာသာစကားများအတွက် ရှိပြီးသား ဘာသာပြန်ဖိုင်များကို ဖျက်ပြီး ပြန်လည်ဖန်တီးသည်။ |
| `images` | `bool` | `False` | ပုံဘာသာပြန်ခြင်းကို ထည့်သွင်းသည်။ အသုံးပြုမည့် [ပြင်ဆင်သတ်မှတ်ထားသော provider](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Markdown ဘာသာပြန်ခြင်းကို ထည့်သွင်းသည်။ |
| `notebook` | `bool` | `False` | Jupyter notebook ဘာသာပြန်ခြင်းကို ထည့်သွင်းသည်။ |
| `debug` | `bool` | `False` | debug logging ကို ဖွင့်သည်။ |
| `save_logs` | `bool` | `False` | DEBUG အဆင့် log ဖိုင်များကို root `logs/` လမ်းညွှန်အောက်တွင် သိမ်းဆည်းသည်။ |
| `yes` | `bool` | `True` | ပရိုဂရမ်နှင့် CI အသုံးပြုမှုအတွက် အတည်ပြုရန်မေးခွန်းများကို အလိုအလျောက် အတည်ပြုသည်။ |
| `add_disclaimer` | `bool` | `False` | ဘာသာပြန်ထားသော Markdown နှင့် notebook များတွင် စက်ဘာသာပြန်မှုဆိုင်ရာ သတိပေးချက်များ ထည့်သွင်းသည်။ |
| `translations_dir` | `str \| None` | `None` | စိတ်ကြိုက်စာသားဘာသာပြန်ထုတ်ပေးမည့် လမ်းညွှန်။ relative path များကို root တစ်ခုစီနှင့် ဆက်စပ်၍ ဖြေရှင်းသည်။ |
| `output` | `str \| Path \| None` | `None` | အောက်ပါတို့အတွက် အမည်လွဲ `translations_dir`. |
| `image_dir` | `str \| None` | `None` | စိတ်ကြိုက် ဘာသာပြန်ထားသော ပုံများထုတ်ပေးမည့် လမ်းညွှန်။ relative path များကို root တစ်ခုစီနှင့် ဆက်စပ်၍ ဖြေရှင်းသည်။ |
| `root_dirs` | `Iterable[str] \| None` | `None` | တူညီသော ထုတ်ပေးမှုဆက်တင်များကို မျှဝေသည့် root အများအပြား။ |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | အတိအကျသတ်မှတ်ထားသော `(root_dir, translations_dir)` အတွဲများ။ ဦးစားပေးအဖြစ် အသုံးပြုသည်။ `root_dirs`. |
| `repo_url` | `str \| None` | `None` | README ဘာသာစကားဇယား လမ်းညွှန်ချက်များကို ပုံဖော်ရာတွင် အသုံးပြုသည့် repository URL။ |
| `glossaries` | `Iterable[str] \| None` | `None` | ဘာသာပြန်စဉ် မပြောင်းလဲဘဲ ထိန်းသိမ်းရမည့် ဝေါဟာရစာရင်း။ ထပ်နေသောနှင့် ဗလာဝေါဟာရများကို ပုံမှန်ပြုလုပ်ပေးသည်။ |
| `dry_run` | `bool` | `False` | ဖိုင်များကို မရေးသားဘဲ ဘာသာပြန်မှုပမာဏကို ခန့်မှန်းပြီး ပြောင်းရွှေ့မှုလုပ်ဆောင်ပုံကို ကြိုတင်ကြည့်ရှုသည်။ |
| `concurrency` | `int` | `1` | တစ်ပြိုင်နက် လုပ်ဆောင်နိုင်သည့် အများဆုံး စာသားဖိုင်/အဆင့်တစ်ခုစီအတွင်း ဘာသာစကားဘာသာပြန်မှုများ။ အပေါင်းကိန်းပြည့်ဖြစ်ရမည်။ ပုံဘာသာပြန်မှု၏ တစ်ပြိုင်နက်လုပ်ဆောင်နိုင်မှုကို မပြောင်းလဲပါ။ |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | ရွေးချယ်နိုင်သော Azure deployment အမည်များနှင့် Markdown အပိုင်းပြန်လည်ရယူမှုအတွက် အလုပ်တစ်ခုလုံးဆိုင်ရာ ဘတ်ဂျက်။ |
| `include` | `Iterable[str] \| None` | `None` | ပေးထားသော glob တစ်ခုခုနှင့် ကိုက်ညီသည့် မူရင်းလမ်းကြောင်းများကို ထည့်သွင်းသည်။ |
| `exclude` | `Iterable[str] \| None` | `None` | ပေးထားသော glob တစ်ခုခုနှင့် ကိုက်ညီသည့် မူရင်းလမ်းကြောင်းများကို ဖယ်ထုတ်သည်။ ဖြေရှင်းပြီးသော output tree သည် source အောက်တွင် ရှိနေပါက အမြဲဖယ်ထုတ်သည်။ |
| `context` | `str \| None` | `None` | မဖြစ်မနေလိုက်နာရမည့် syntax စည်းမျဉ်းများပြီးနောက် အသုံးချသည့် ဝေါဟာရနှင့် စတိုင်လမ်းညွှန်ချက်များ။ |
| `context_file` | `str \| Path \| None` | `None` | ဘာသာပြန်မှုအတွက် context ပါဝင်သော UTF-8 ဖိုင်။ `context` ကိုလည်း သတ်မှတ်ထားပါက ဖိုင်အကြောင်းအရာကို ၎င်းနောက်တွင် ထည့်ပေါင်းသည်။ |
| `progress_callback` | `Callable \| None` | `None` | လက်ခံရရှိသည် `co-op.translation.event.v1` object များ။ |
| `json_events_path` | `str \| Path \| None` | `None` | တိုးတက်မှုဖြစ်စဉ်များကို NDJSON အဖြစ် ရေးသားသည်။ dry run အတွင်း ပိတ်ထားသည်။ |
| `plan_json_path` | `str \| Path \| None` | `None` | တစ်ခုကို ရေးသားသည် `co-op.translation.plan.v1` dry run အတွင်းအပါအဝင် plan။ |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | တိုးမြှင့်လုပ်ဆောင်သော Markdown အပ်ဒိတ်များအတွက် လက်ခံထားသော baseline နှင့် candidate များကို သိမ်းဆည်းနိုင်သည့် ရွေးချယ်နိုင်သော adapter။ ချန်လှပ်ထားပါက လက်ရှိ full-file လုပ်ဆောင်ပုံကို ဆက်လက်အသုံးပြုသည်။ |

## ပြန်လည်သုံးသပ်မှု ပါရာမီတာများ

`run_review` ရည်ရွယ်ချက်ရှိရှိ အလားတူထားရှိသည် `run_translation` လက်မှတ်ပုံစံကို ဖြစ်နိုင်သမျှ တူညီအောင်ထားသဖြင့် အလိုအလျောက်စနစ်များသည် ဘာသာပြန်ခြင်းနှင့် ပြန်လည်သုံးသပ်ခြင်း လုပ်ငန်းစဉ်များအကြား အနည်းငယ်သာ branching လုပ်ပြီး ပြောင်းလဲနိုင်သည်။

| ပါရာမီတာ | အမျိုးအစား | မူလတန်ဖိုး | ရည်ရွယ်ချက် |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | ပြန်လည်သုံးသပ်ရန် ပစ်မှတ်ဘာသာစကားဖိုင်တွဲများ။ နေရာလွတ်ဖြင့် ခွဲထားသော string များနှင့် iterable များကို လက်ခံသည်။ `"all"` ရှာဖွေတွေ့ရှိသော ဘာသာပြန်ဘာသာစကားအားလုံးကို ပြန်လည်သုံးသပ်သည်။ |
| `root_dir` | `str` | `"."` | ပြန်လည်သုံးသပ်မှု ပစ်မှတ်တစ်ခုအတွက် ပရောဂျက် root။ `root_dirs` သို့မဟုတ် `groups` ကို ပေးထားပါက လျစ်လျူရှုသည်။ |
| `markdown` | `bool` | `False` | Markdown နှင့် MDX မူရင်းဖိုင်များကို ထည့်သွင်းသည်။ |
| `notebook` | `bool` | `False` | Jupyter notebook မူရင်းဖိုင်များကို ထည့်သွင်းသည်။ |
| `images` | `bool` | `False` | ဘာသာပြန်ရွေးချယ်စရာများနှင့် ကိုက်ညီမှုရှိစေရန် သီးသန့်ထားသည်။ Markdown မှ ပုံများသို့ လင့်ခ်ရည်ညွှန်းချက်များကို စစ်ဆေးသည်။ |
| `translations_dir` | `str \| None` | `None` | စိတ်ကြိုက်စာသားဘာသာပြန်ထုတ်ပေးမည့် လမ်းညွှန်။ relative path များကို root တစ်ခုစီနှင့် ဆက်စပ်၍ ဖြေရှင်းသည်။ |
| `include` | `Iterable[str] \| None` | `None` | ပေးထားသော glob တစ်ခုခုနှင့် ကိုက်ညီသည့် မူရင်းလမ်းကြောင်းများကို ထည့်သွင်းသည်။ |
| `exclude` | `Iterable[str] \| None` | `None` | ပေးထားသော glob တစ်ခုခုနှင့် ကိုက်ညီသည့် မူရင်းလမ်းကြောင်းများကို ဖယ်ထုတ်သည်။ အတွင်းတွင်ရှိသော output tree ကို အလိုအလျောက် ဖယ်ထုတ်သည်။ |
| `root_dirs` | `Iterable[str] \| None` | `None` | တူညီသော ထုတ်ပေးမှုဆက်တင်များကို မျှဝေသည့် root အများအပြား။ |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | အတိအကျသတ်မှတ်ထားသော `(root_dir, translations_dir)` အတွဲများ။ ဦးစားပေးအဖြစ် အသုံးပြုသည်။ `root_dirs`. |
| `changed_from` | `str \| None` | `None` | ပြောင်းလဲထားသော မူရင်းဖိုင်များကိုသာ ပြန်လည်သုံးသပ်ရန် အသုံးပြုသည့် Git ref။ |
| `readme_only` | `bool` | `False` | အောက်ပါအရာများကိုသာ ပြန်လည်သုံးသပ်သည် `README.md` မူရင်း root တစ်ခုစီအောက်တွင်။ မူရင်း README မရှိပါက `ValueError`. |
| `output_format` | `str` | `"text"` | ပြန်လည်သုံးသပ်မှု output ပုံစံ။ ပံ့ပိုးထားသော တန်ဖိုးများမှာ `"text"`, `"github"`နှင့် `"json"`. |
| `fail_on_warnings` | `bool` | `False` | အမှားများအပြင် သတိပေးချက်များကိုလည်း မအောင်မြင်မှုအဖြစ် သတ်မှတ်သည်။ |
| `debug` | `bool` | `False` | debug logging ကို ဖွင့်သည်။ |
| `save_logs` | `bool` | `False` | DEBUG အဆင့် log ဖိုင်များကို root `logs/` လမ်းညွှန်အောက်တွင် သိမ်းဆည်းသည်။ |

အောက်ပါတို့အနက် မည်သည့်အရာမျှ မသတ်မှတ်ထားပါက `markdown`, `notebook`သို့မဟုတ် `images` API သည် Markdown၊ notebook နှင့် သက်ဆိုင်ရာအခါ ပုံလင့်ခ်ရည်ညွှန်းချက်များကို ပြန်လည်သုံးသပ်သည်။ ပြန်လည်သုံးသပ်မှုသည် LLM provider ကို မခေါ်ဆိုသလို API key များလည်း မလိုအပ်ပါ။

JSON ပြန်လည်သုံးသပ်မှု output သည် `co-op.translation.verification.v1`ကို အသုံးပြုသည်။ ၎င်းသည် အောက်ပါတို့ကို အစီရင်ခံသည်-
ဖြေရှင်းသတ်မှတ်ထားသော မူရင်းဖိုင်များနှင့် ဘာသာစကားများ၊ အခြေအနေနှင့် ပြဿနာအရေအတွက်များ၊
မူရင်းဖိုင်အသစ်ဖြစ်မှု၊ Markdown ဖွဲ့စည်းပုံ၊ ပြည့်စုံမှုရှိပုံ၊ ကာကွယ်ထားသော
စာသားတန်ဖိုးများနှင့် လင့်ခ်များအတွက် boolean တန်ဖိုးများ၊ ထို့နောက် ဖွဲ့စည်းပုံကျသော ပြဿနာမှတ်တမ်းများ။ ပျောက်နေသော block၊
ထပ်နေသော block နှင့် ဘာသာပြန်မထားသည့်ပုံပေါ်သော စာသားများကို ရှာဖွေခြင်းသည် သတ်မှတ်ထားသော
heuristic များကို အသုံးပြုသည်။ ဤစစ်ဆေးမှုများသည် ဖြစ်နိုင်ခြေရှိသော ပျက်စီးမှု သို့မဟုတ် ချန်လှပ်မှုများကို ဖော်ထုတ်သော်လည်း
ဘာသာစကားမှန်ကန်မှု သို့မဟုတ် စတိုင်အရည်အသွေးကို တိုင်းတာခြင်းမဟုတ်ပါ။

## ဖွဲ့စည်းပုံသတ်မှတ်ရန် လိုအပ်ချက်များ

provider ကို အသုံးပြုသည့် ဘာသာပြန် API များသည် ဘာသာမပြန်မီ provider ဆက်တင်များကို ပြင်ဆင်သတ်မှတ်ထားရန် လိုအပ်သည်။

- Markdown နှင့် notebook ဘာသာပြန်မှုအတွက် LLM provider လိုအပ်သည်။ Azure OpenAI၊ OpenAI သို့မဟုတ် Anthropic ကို ပြင်ဆင်သတ်မှတ်ပါ။
- ပုံဘာသာပြန်ခြင်းသည် [ပြင်ဆင်သတ်မှတ်ထားသော ပုံ provider ကို အသုံးပြုသည်။](configuration.md#azure-ai-vision).
- `run_translation` ပရောဂျက်ဘာသာပြန်မှု မစတင်မီ အခြေခံချိတ်ဆက်မှု စစ်ဆေးမှုများကို လုပ်ဆောင်သည်။
- Agent အကူအညီဖြင့် ဘာသာပြန်သည့် `start_*_agent_translation` နှင့် `finish_*_agent_translation` API များသည် Co-op Translator ၏ LLM provider များကို မခေါ်ဆိုပါ။ Host application သို့မဟုတ် MCP agent က ပြင်ဆင်ထားသော အပိုင်းများကို ဘာသာပြန်သည်။
- `rewrite_markdown_paths`, `rewrite_notebook_paths`နှင့် `run_review` တို့သည် သတ်မှတ်ထားသောရလဒ်ကိုပေးပြီး provider အထောက်အထားများ မလိုအပ်ပါ။

လိုအပ်သော Azure OpenAI variable များ-

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

လိုအပ်သော OpenAI variable များ-

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

လိုအပ်သော Anthropic variable များ-

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` နှင့် `ANTHROPIC_MAX_TOKENS` တို့သည် ရွေးချယ်နိုင်သည်။ Co-op Translator 0.22.0 မှစ၍ Microsoft Agent Framework သည် provider အားလုံးအတွက် မူလ model client ဖြစ်သည်။ Semantic Kernel ကို ယာယီရွေးချယ်နိုင်သေးသော်လည်း `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`ကို အသုံးပြုပါက မကြာမီဖယ်ရှားမည်ဟူသော သတိပေးချက် ထုတ်ပေးသည်။ အဆင့်လိုက် ဖယ်ရှားမည့်အစီအစဉ်ကို [ဖွဲ့စည်းပုံသတ်မှတ်မှု](configuration.md#model-client-backend) တွင် ကြည့်ပါ။

ပုံများအတွက် မူလတန်ဖိုးမှာ [Azure OpenAI ပေါ်ရှိ GPT-6.1 Terra ဖြစ်သည်။](azure-ai-setup.md#translate-images-with-azure-openai)သီးခြား OCR ကို အသုံးပြုရန် Document Intelligence Read ကို အောက်ပါအတိုင်း ပြင်ဆင်သတ်မှတ်ပါ။

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` အဆုံးအဖြတ်တိကျပြီး LLM သို့မဟုတ် Azure AI Vision configuration မလိုအပ်ပါ။

## အပြုအမူဆိုင်ရာ မှတ်စုများ

- အကြောင်းအရာ ဘာသာပြန် API များသည် ဘာသာပြန်ခြင်းကို project path ပြန်လည်ရေးသားခြင်းနှင့် သီးခြားထားသည်။ `rewrite_markdown_paths` သို့မဟုတ် `rewrite_notebook_paths` ဘာသာပြန်ထားသော အကြောင်းအရာရှိ project-relative link များကို သတ်မှတ်ထားသော တည်နေရာအတွက် ချိန်ညှိရန်လိုပါက အတိအလင်းခေါ်ပါ။
- Project orchestration API များသည် ဖိုင်ရှာဖွေခြင်း၊ ဖိုင်ရေးသားခြင်း၊ path ပြန်လည်ရေးသားခြင်း၊ metadata၊ ရှင်းလင်းခြင်းနှင့် ရွေးချယ်နိုင်သော ရှင်းလင်းချက်စာသားများအပါအဝင် အကြောင်းအရာ ဘာသာပြန်ခြင်းအပေါ် project ဆိုင်ရာ လုပ်ဆောင်ချက်များကို ထည့်သွင်းပေးသည်။
- `run_translation` CLI တွင် အသုံးပြုသည့် Rich အခြေပြု reporter တစ်ခုတည်းမှတစ်ဆင့် လုပ်ဆောင်မှုတိုးတက်မှုနှင့် ခန့်မှန်းချက်အကျဉ်းချုပ်များကို ပြသသည်။ အပြန်အလှန်လုပ်ဆောင်မှုမရှိသော output သည် ရိုးရိုးစာသားသို့ ပြောင်းလဲအသုံးပြုသည်။
- `dry_run=True` virtual README အပ်ဒိတ်များကို အသုံးပြု၍ ခန့်မှန်းချက်များကို တွက်ချက်သော်လည်း README သို့မဟုတ် ဘာသာပြန်ဖိုင်များကို မရေးသားပါ။
- `groups` အစဉ်လိုက် လုပ်ဆောင်သည်။ လုပ်ငန်းမစမီ စုစုပေါင်းခန့်မှန်းချက်တစ်ခုကို ပြသသည်။
- ပုံဘာသာပြန်ခြင်းကို ရွေးချယ်ထားပါက ဘာသာပြန်ခြင်းမစမီ Vision configuration မရှိကြောင်းကို error အဖြစ် ပြသသည်။
- ရှိပြီးသား alias အခြေပြု ဘာသာစကားဖိုင်တွဲများကို ရှာဖွေတွေ့ရှိပြီး လုပ်ဆောင်မှု၏ တစ်စိတ်တစ်ပိုင်းအဖြစ် စံသတ်မှတ်ထားသော ဘာသာစကားဖိုင်တွဲအမည်များသို့ ပြောင်းရွှေ့နိုင်သည်။
- `run_review` ဘာသာပြန်ထားသောဖိုင်များ မရှိခြင်း၊ ဘာသာပြန် metadata မရှိခြင်း သို့မဟုတ် ခေတ်မမီခြင်း၊ ပုံစံမမှန်သော Markdown frontmatter/code fence များနှင့် ဘာသာပြန်ထားသော notebook JSON မမှန်ကန်ခြင်းတို့ရှိပါက လုပ်ဆောင်မှု မအောင်မြင်ပါ။
- `run_review` ပုံမှန်အားဖြင့် ဒေသတွင်း Markdown နှင့် ပုံ link များ၏ ပစ်မှတ်များ မရှိပါက သတိပေးချက်များအဖြစ် အစီရင်ခံသည်။

## အတွင်းပိုင်း ခေါ်ယူမှုလမ်းကြောင်း

API သည် CLI အသုံးပြုသည့် အဓိက implementation တစ်ခုတည်းကို လွှဲအပ်အသုံးပြုသည်။

ဘာသာပြန်ခြင်း-

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`၊ သို့မဟုတ် `translate_image_content` မှတ်ဉာဏ်အတွင်းရှိ အကြောင်းအရာကို ဘာသာပြန်ရန်။
2. `co_op_translator.api.translation.rewrite_markdown_paths` သို့မဟုတ် `rewrite_notebook_paths` သတ်မှတ်ထားသော path ကို နောက်ဆက်တွဲ လုပ်ဆောင်ရန်။
3. `co_op_translator.api.translation.run_translation` project တစ်ခုလုံးကို စီမံဆောင်ရွက်ရန်။
4. `co_op_translator.config.Config`, `LLMConfig`နှင့် `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Markdown၊ notebook နှင့် image များအတွက် သီးသန့် project ဘာသာပြန် mixin များ။
8. Markdown၊ notebook၊ text နှင့် image ဘာသာပြန်ကိရိယာများ၏ `co_op_translator.core`.

ပြန်လည်သုံးသပ်ခြင်း-

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. အဆုံးအဖြတ်တိကျသော စစ်ဆေးမှုများ `co_op_translator.review.checks`

အောက်ပါ class များသည် ထိန်းသိမ်းပြုပြင်သူများအတွက် အသုံးဝင်သော်လည်း package-level တည်ငြိမ်သော API အဖြစ် export မလုပ်ထားပါ။

| Class | Module | တာဝန် |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | project အဆင့် ဘာသာပြန်ခြင်း၊ directory စီမံခန့်ခွဲခြင်း၊ ဘာသာစကားတစ်ခုချင်းစီအလိုက် metadata ပုံမှန်ဖြစ်အောင်ပြုလုပ်ခြင်းနှင့် Markdown၊ notebook၊ image ဘာသာပြန်ကိရိယာများထံ လွှဲအပ်ခြင်းတို့ကို ညှိနှိုင်းဆောင်ရွက်သည်။ |
| `TranslationManager` | `co_op_translator.core.project.translation` | Markdown၊ notebook၊ image ဖိုင်များကို async ဖြင့် လုပ်ဆောင်ခြင်း၊ ခေတ်မမီမှုကို ရှာဖွေခြင်းနှင့် ဘာသာပြန် metadata ကို အပ်ဒိတ်လုပ်ခြင်းတို့ကို ဆောင်ရွက်သည်။ |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Markdown ဖိုင်များကို ဖတ်ခြင်း၊ အကြောင်းအရာဘာသာပြန်ခြင်း၊ path ပြန်လည်ရေးသားခြင်း၊ metadata၊ ရှင်းလင်းချက်စာသားများနှင့် ဖိုင်ရေးသားခြင်းတို့ကို ညှိနှိုင်းဆောင်ရွက်သည်။ |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | notebook ဖိုင်များကို ဖတ်ခြင်း၊ Markdown cell များကို ဘာသာပြန်ခြင်း၊ path ပြန်လည်ရေးသားခြင်း၊ metadata၊ ရှင်းလင်းချက်စာသားများနှင့် ဖိုင်ရေးသားခြင်းတို့ကို ညှိနှိုင်းဆောင်ရွက်သည်။ |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | မူရင်းပုံများကို ရှာဖွေခြင်း၊ ပုံဘာသာပြန်ခြင်း၊ output path များ၊ metadata နှင့် ဖိုင်ရေးသားခြင်းတို့ကို ညှိနှိုင်းဆောင်ရွက်သည်။ |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | ဘာသာပြန်ထားသော Markdown အတွဲများကို ရှာဖွေပြီး ဘာသာပြန်အရည်အသွေးကို အကဲဖြတ်ကာ ယုံကြည်မှုနည်းသော ပြုပြင်မှုလုပ်ငန်းစဉ်များအတွက် ယုံကြည်မှု metadata ကို ဖတ်ရှုသည်။ |
| `ReviewRunner` | `co_op_translator.review.runner` | မူရင်းဖိုင်များ၊ ပစ်မှတ်ဘာသာစကားများနှင့် သတ်မှတ်ထားသော ဘာသာပြန် root များအနှံ့ အဆုံးအဖြတ်တိကျသော ပြန်လည်သုံးသပ်စစ်ဆေးမှုများကို ညှိနှိုင်းဆောင်ရွက်သည်။ |
| `ReviewTarget` | `co_op_translator.review.targets` | မူရင်း root တစ်ခုနှင့် ထို root အတွက် ပြန်လည်သုံးသပ်သော ဘာသာပြန် output directory ကို ဖော်ပြသည်။ |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | ယခင် alias ဘာသာစကားဖိုင်တွဲများကို ရှာဖွေတွေ့ရှိပြီး စံသတ်မှတ်ထားသော BCP 47 ဖိုင်တွဲသို့ ပြောင်းရွှေ့ရန် အစီအစဉ်များကို ပြင်ဆင်သည်။ |
| `Config` | `co_op_translator.config.base_config` | ကို ဖွင့်ပြီး `.env` ဖိုင်များအပြင် လိုအပ်သော LLM နှင့် ရွေးချယ်နိုင်သော Vision provider များကို ပြင်ဆင်သတ်မှတ်ထားခြင်း ရှိမရှိ စစ်ဆေးသည်။ |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Azure OpenAI၊ OpenAI သို့မဟုတ် Anthropic ကို အလိုအလျောက်ရှာဖွေသတ်မှတ်ပြီး လိုအပ်သော environment variable များကို အတည်ပြုကာ provider ချိတ်ဆက်မှု စစ်ဆေးမှုများကို လုပ်ဆောင်သည်။ |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | ရွေးချယ်ထားသော image provider ကို ရှာဖွေသတ်မှတ်ပြီး ပုံဘာသာပြန်ခြင်းအတွက် ချိတ်ဆက်မှု စစ်ဆေးမှုများကို လုပ်ဆောင်သည်။ |
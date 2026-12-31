# Co-op Translator

သင့်ရင်းမြစ် ပြောင်းလဲလာသည်နှင့်အမျှ ဘာသာစကားမျိုးစုံဖြင့် ရေးသားထားသော GitHub စာရွက်စာတမ်းများကို အမြဲနောက်ဆုံးအခြေအနေဖြစ်အောင် ထိန်းသိမ်းပါ။

Co-op Translator သည် ရင်းမြစ်အကြောင်းအရာ ပြောင်းလဲမှုများကို ရှာဖွေကာ ခေတ်မမီတော့သော ဘာသာပြန်များကို အပ်ဒိတ်လုပ်ပြီး Markdown၊ Jupyter notebook နှင့် ပုံများ၏ လင့်ခ်များနှင့် ဖွဲ့စည်းပုံကို ထိန်းသိမ်းပေးသည်။

**AI agent အသုံးပြုခြင်း?** ထည့်သွင်းပါ [Co-op Translator skill](./docs/agents.md) ကို အသုံးပြုပြီး repository စာရွက်စာတမ်းများကို ဘာသာပြန်ကာ၊ ပြောင်းလဲထားသောဖိုင်များကို ထပ်တူပြုပြီး ရလဒ်များကို ပြန်လည်စစ်ဆေးပါ။ ဘာသာစကားများစွာ၊ လင့်ခ်ချိတ်ထားသောစာရွက်စာတမ်းများ သို့မဟုတ် ထပ်ခါတလဲလဲ အပ်ဒိတ်များအတွက် ထပ်မံအသုံးပြုနိုင်သော လုပ်ငန်းစဉ်လိုအပ်သည့်အခါ ၎င်းကို အသုံးပြုပါ။

Markdown နှင့် notebook များကို ဘာသာပြန်ရန် **Azure OpenAI၊ OpenAI သို့မဟုတ် Anthropic**. ပုံဘာသာပြန်မှုအတွက် မူလသတ်မှတ်ထားသည်မှာ **Azure OpenAI ပေါ်ရှိ GPT-6.1 Terra**. ၎င်းသည် တောင်းဆိုမှုတစ်ခုတည်းဖြင့် စာသားကို ဖတ်ရှုဘာသာပြန်ပြီးနောက် ရှိပြီးသား renderer က မူရင်းပုံပေါ်တွင် ထည့်သွင်းပေးသည်။ [Terra ကို ပြင်ဆင်သတ်မှတ်ပါ သို့မဟုတ် Document Intelligence Read ကို ရွေးချယ်ပါ](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Document Intelligence အထောက်အထားအချက်အလက်များကို ပြင်ဆင်သတ်မှတ်ထားပါက Azure OpenAI ၏ ပုံတုံ့ပြန်မှု မမှန်ကန်သောအခါ ထိုပုံနှင့် ဘာသာစကားအတွက် OCR နှင့် စာသားဘာသာပြန်ခြင်းကို သီးခြားလုပ်ဆောင်ပြီး ထပ်မံကြိုးစားသည်။

> [!WARNING]
> **0.24.x မှ အဆင့်မြှင့်တင်ခြင်း** — ပုံပံ့ပိုးပေးသူကို မရွေးထားပါက ယခုအခါ ပုံလုပ်ဆောင်မှုများသည် ပုံအပြည့်အစုံကို Azure OpenAI သို့ ပေးပို့သည်။ အဆင့်မြှင့်တင်မီ သင်၏ Terra deployment ကို ပြင်ဆင်သတ်မှတ်ပါ၊ သို့မဟုတ် သီးခြား OCR အတွက် `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` ကို သတ်မှတ်ပါ။ ယခင်ပံ့ပိုးပေးသူကို ယာယီဆက်လက်အသုံးပြုရန် `azure_computer_vision` ကို အတိအလင်း သတ်မှတ်ပါ။ Microsoft သည် [Image Analysis 4.0 ကို ၂၀၂၈ ခုနှစ်၊ စက်တင်ဘာ ၂၅ ရက်တွင် ရပ်ဆိုင်းမည်](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options)ဖြစ်သည်။ စာသားသီးသန့်လုပ်ဆောင်မှုများကို ထိခိုက်မည်မဟုတ်ပါ။

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Python ပက်ကေ့ချ်](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![ကွန်တိန်နာ- GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![လိုင်စင်- MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![လစဉ်ဒေါင်းလုဒ်များ](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[စတင်ရန်](#get-started)** · **[လက်တွေ့အသုံးပြုထားသော repository များကို ကြည့်ရန်](#see-co-op-translator-in-real-repositories)** · **[စာရွက်စာတမ်းများကို ဖတ်ရန်](https://azure.github.io/co-op-translator/)**

## ရလဒ်ကိုကြည့်ပြီး စမ်းသုံးကြည့်ပါ

Co-op Translator ကို အသုံးပြုထားပုံကို **AI Agents for Beginners**: တွင် အင်္ဂလိပ်နှင့် ကိုရီးယားဘာသာဖြင့် တူညီသော README အပိုင်းကို ကြည့်ပါ။

| အင်္ဂလိပ် | ကိုရီးယား |
| --- | --- |
| [![အင်္ဂလိပ် README- စတင်ရန်](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![ကိုရီးယား README- စတင်ရန်](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[အင်္ဂလိပ်ရင်းမြစ်](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [ကိုရီးယားဘာသာပြန်](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[အသေးစားဘာသာပြန်မှု ဥပမာကို စမ်းကြည့်ပါ](./docs/first-translation.md)**: အထောက်အထားအချက်အလက်များမပါဘဲ Markdown ဖိုင်နှစ်ခုကို အစမ်းကြည့်ရှုပြီး ဘာသာပြန်ပါ၊ ရင်းမြစ်ကို တည်းဖြတ်ပါ၊ ထို့နောက် ဘာသာပြန်ကွာခြားချက်များနှင့် ပြန်လည်စစ်ဆေးမှုရလဒ်များကို ကြည့်ပါ။

CLI သည် ပြောင်းလဲထားသောဖိုင်များကို အပ်ဒိတ်လုပ်ပြီး မပြောင်းလဲသော ဘာသာပြန်များကို ကျော်သွားသည်။

**ဘာသာပြန်များကို ကိုယ်တိုင်တည်းဖြတ်ခြင်း?** ရင်းမြစ်ပြောင်းလဲသည့်အခါ ပုံမှန် CLI နှင့် Actions လုပ်ငန်းစဉ်များသည် သက်ဆိုင်ရာဖိုင်တစ်ခုလုံးကို ပြန်လည်ဘာသာပြန်ပြီး သင်ရေးသားထားသည့် စာသားကို အစားထိုးနိုင်သည်။ ပေါင်းစည်းမီ အပ်ဒိတ်တစ်ခုစီကို ပြန်လည်စစ်ဆေးပါ။ Markdown ဘလောက်အဆင့်တွင် လက်ခံထားသော လူသားတည်းဖြတ်မှုများကို ထိန်းသိမ်းရန် ရွေးချယ်နိုင်သော [Python API ဘာသာပြန်အခြေအနေ ပံ့ပိုးပေးသူ](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Python ပေါင်းစပ်မှုများတွင် သီးခြား [Markdown ပြန်လည်ရယူရန် Azure deployment](./docs/api.md#configure-markdown-recovery-models).

## Co-op Translator ကို ဘာကြောင့် အသုံးပြုသင့်သလဲ။

မော်ဒယ်က စာသားပြန်ပေးလိုက်သည်နှင့် ဘာသာပြန်မှု မပြီးဆုံးသေးပါ။ Repository အဆင့်ရှိ စာရွက်စာတမ်းများသည် ရင်းမြစ်ပြောင်းလဲမှုတိုင်းပြီးနောက် ပြည့်စုံမှု၊ သွားလာအသုံးပြုရလွယ်ကူမှုနှင့် တစ်ပြိုင်တည်းဖြစ်နေမှုတို့ကို ဆက်လက်ထိန်းသိမ်းထားရန် လိုအပ်သည်။

| ပြဿနာ | Co-op Translator က ကူညီပုံ |
| --- | --- |
| ရင်းမြစ်အကြောင်းအရာများ အမြဲပြောင်းလဲနေသည် | ရင်းမြစ် hash များနှင့် ဘာသာစကားအလိုက် သတ်မှတ်ထားသော metadata များက ခေတ်မမီတော့သောဖိုင်များကို ရှာဖွေပြီး မပြောင်းလဲသော ဘာသာပြန်များကို ကျော်သွားသည်။ |
| ရှည်လျားသောစာရွက်စာတမ်းများကို ယုံကြည်စိတ်ချရသည့် မော်ဒယ်တုံ့ပြန်မှုတစ်ခုတည်းအတွင်း ထည့်သွင်း၍မရပါ | Markdown ကို စီမံနိုင်သော အပိုင်းငယ်များအဖြစ် ခွဲပြီး မအောင်မြင်သောအပိုင်းများအတွက် ထပ်မံကြိုးစားခြင်းနှင့် ပြန်လည်ခွဲဝေခြင်းတို့ ပြုလုပ်သည်။ |
| မော်ဒယ်များသည် Markdown ဖွဲ့စည်းပုံ သို့မဟုတ် လင့်ခ်ပစ်မှတ်များကို ပြောင်းလဲနိုင်သည် | ဖွဲ့စည်းပုံစစ်ဆေးခြင်းနှင့် parser အခြေပြုကာကွယ်မှုတို့က Markdown URL များ၊ ကုဒ်နှင့် Markdown ဖွဲ့စည်းပုံကို ထိန်းသိမ်းပေးသည်။ |
| လင့်ခ်များသည် ဘာသာပြန်ထားသော repository သစ်ပင်ဖွဲ့စည်းပုံအတိုင်း လိုက်နာရမည် | Markdown၊ notebook၊ ပုံနှင့် README ဖိုင်များအတွက် ဆက်စပ်လင့်ခ်များကို ပြန်လည်ရေးသားပေးသည် `translations/<lang>/...`. |
| Repository တစ်ခုတွင် စကားပြေစာသားထက် ပိုမိုပါဝင်သည် | လုပ်ငန်းစဉ်တစ်ခုတည်းဖြင့် Markdown၊ Jupyter notebook၊ ပုံထဲရှိစာသားနှင့် repository အဆင့် ပြန်လည်စစ်ဆေးမှုများကို ကိုင်တွယ်နိုင်သည်။ |

## လက်တွေ့အသုံးပြုထားသော repository များတွင် Co-op Translator ကို ကြည့်ပါ

Co-op Translator ကို သင်ခန်းစာများ၊ ကုဒ်နမူနာများ၊ လင့်ခ်များ၊ notebook များနှင့် အထောက်အကူပြုပစ္စည်းများ ပါဝင်သော Microsoft open-source သင်ယူရေး repository များတွင် အသုံးပြုထားသည်။

| Repository | ဘာသာပြန်များ |
| --- | --- |
| [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | [ဘာသာပြန်များကို ကြည့်ရန်](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | [ဘာသာပြန်များကို ကြည့်ရန်](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) | [ဘာသာပြန်များကို ကြည့်ရန်](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>ဘာသာစကားမျိုးစုံဖြင့် ရရှိနိုင်သော Microsoft သင်ယူရေး repository များကို ထပ်မံလေ့လာပါ</summary>

- [LangChain4j for Beginners](https://github.com/microsoft/LangChain4j-for-Beginners)
- [AZD for Beginners](https://github.com/microsoft/AZD-for-beginners)
- [Edge AI for Beginners](https://github.com/microsoft/edgeai-for-beginners)
- [AI Agent များကို အစမှ ထုတ်လုပ်မှုအဆင့်အထိ တည်ဆောက်ခြင်း](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [MCP Server နှင့် PostgreSQL နမူနာ- လက်လီရောင်းအား ဆန်းစစ်ခြင်း](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [.NET အသုံးပြုသူများအတွက် Generative AI for Beginners](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [Java အသုံးပြုသူများအတွက် Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners-java)
- [ML for Beginners](https://aka.ms/ml-beginners)
- [Data Science for Beginners](https://aka.ms/datascience-beginners)
- [AI for Beginners](https://aka.ms/ai-beginners)
- [Cybersecurity for Beginners](https://github.com/microsoft/Security-101)
- [Web Dev for Beginners](https://aka.ms/webdev-beginners)
- [IoT for Beginners](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## စတင်ရန်

Co-op Translator ကို ထည့်သွင်းပြီး ပံ့ပိုးပေးသူအထောက်အထားများကို မပြင်ဆင်ဘဲ လုပ်ဆောင်မှုကို အစမ်းကြည့်ရှုပါ-

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

ပြင်ဆင်သတ်မှတ်ပါ [Azure OpenAI၊ OpenAI သို့မဟုတ် Anthropic အထောက်အထားအချက်အလက်များ](./docs/configuration.md)ထို့နောက် ဘာသာပြန်မှုနှင့် သတ်မှတ်ထားသော ပြန်လည်စစ်ဆေးမှုကို လုပ်ဆောင်ပါ-

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

ပထမဆုံးအကြိမ် လုပ်ဆောင်ရာတွင် [သင့်လုပ်ငန်းစဉ်ကို ရွေးချယ်ပါ](./docs/workflows.md)ဖြင့် စတင်ပါ။ ၎င်းသည် စက်တွင်းဘာသာပြန်မှု၊ Python အလိုအလျောက်လုပ်ဆောင်မှု၊ GitHub Actions၊ ကွန်တိန်နာများနှင့် agent သို့မဟုတ် တည်းဖြတ်သူနှင့် ပေါင်းစပ်အသုံးပြုမှုတို့ကို နှိုင်းယှဉ်ပြသည်။

စိတ်ကြိုက်ဘာသာပြန်ဖိုင်တွဲပါသော စာရွက်စာတမ်းဆိုက်များအတွက်
`translate -r docs --translations-dir i18n -l "ko" -md` တွင် ရေးသားရန် အသုံးပြုပါ
`docs/i18n/ko/`။ လမ်းကြောင်းစည်းမျဉ်းများအတွက် [CLI ရည်ညွှန်းလမ်းညွှန်](./docs/cli.md#common-examples) ကို ကြည့်ပါ။

စာသားအစုကြီးများအတွက် `translate -l "ko ja" -md --concurrency 4` ဖိုင်ဘာသာပြန်မှု လေးခုအထိကို တစ်ပြိုင်နက် လုပ်ဆောင်ရန် အသုံးပြုပါ/။ မူလတန်ဖိုးမှာ တစ်ခုဖြစ်သည်။ [စာသားလုပ်ဆောင်မှု တစ်ပြိုင်နက်အရေအတွက်](./docs/cli.md#text-concurrency) ၏ အတိုင်းအတာနှင့် အသုံးပြုပုံကို ကြည့်ပါ။

ဘာသာပြန်ထားသော pull request ကို အရင်လိုချင်ပါသလား။ လိုက်နာပါ [သင်၏ ပထမဆုံး README ဘာသာပြန် PR](./docs/github-actions.md#your-first-readme-translation-pr)- ဘာသာစကားတစ်ခုကို ရွေးချယ်ပါ၊ လုပ်ဆောင်မှုကို အစမ်းကြည့်ပါ၊ ထို့နောက် README ဘာသာပြန်တစ်ခုကို မပေါင်းစည်းမီ ထုတ်လုပ်ပြီး ပြန်လည်စစ်ဆေးပါ။ ပုံဝန်ဆောင်မှုကို ပြင်ဆင်ရန် မလိုအပ်ပါ။

## လုပ်ဆောင်ပုံ

1. **အစီအစဉ်ချပါ:** repository ကို စကင်ဖတ်ကာ ဘာသာစကားကုဒ်များကို ပုံမှန်ပုံစံပြောင်းပြီး အသစ်ဖြစ်သော သို့မဟုတ် ခေတ်မမီတော့သော ရင်းမြစ်အကြောင်းအရာများကို ရှာဖွေပါ။
2. **ဘာသာပြန်ပါ:** ပြင်ဆင်သတ်မှတ်ထားသော ပံ့ပိုးသူများကို အသုံးပြုပြီး Markdown၊ notebook ဆဲလ်များနှင့် ပုံထဲရှိစာသားများကို လုပ်ဆောင်ပါ။ MCP host agent များသည် Markdown နှင့် notebook အပိုင်းများကို ဘာသာပြန်နိုင်သည်။
3. **ဖွဲ့စည်းပုံကို ထိန်းသိမ်းပါ:** ကုဒ်နှင့် URL ပစ်မှတ်များကို ကာကွယ်ပြီး ဘာသာပြန်ထားသော repository သစ်ပင်ဖွဲ့စည်းပုံအတွက် ဆက်စပ်လမ်းကြောင်းများကို ပြန်လည်ရေးသားပါ။
4. **ခြေရာခံပြီး ပြန်လည်စစ်ဆေးပါ:** ဘာသာစကားအလိုက် သတ်မှတ်ထားသော metadata များကို သိမ်းဆည်းထားပြီး နောက်ပိုင်းလုပ်ဆောင်မှုများတွင် မပြောင်းလဲသောဖိုင်များကို ကျော်သွားနိုင်ကာ ပျောက်နေသော၊ ခေတ်မမီတော့သော သို့မဟုတ် ဖွဲ့စည်းပုံမပြည့်စုံသော ဘာသာပြန်များကို အစီရင်ခံနိုင်စေသည်။

ဘာသာပြန်ထားသောအကြောင်းအရာသည် repository ထဲတွင် ဆက်လက်ရှိနေသဖြင့် ပြန်လည်စစ်ဆေးခြင်း၊ ဗားရှင်းထိန်းချုပ်ခြင်းနှင့် ရင်းမြစ်နှင့်အတူ အပ်ဒိတ်လုပ်ခြင်းတို့ ပြုလုပ်နိုင်သည်။

ရင်းမြစ်ဖိုင်များနှင့် notebook ဆဲလ်များတွင် ယခုအခါ SHA-256 ကို အသုံးပြုသည်။ အဆင့်မြှင့်တင်ပြီးနောက် MD5 metadata အဟောင်းများကြောင့် ဘာသာပြန်များကို တစ်ကြိမ် ခေတ်မမီတော့ဟု သတ်မှတ်မည်။ ထိခိုက်မည့်ဖိုင်များကို လုပ်ဆောင်မီ `translate -l "ko" -md --dry-run` ဖြင့် အစမ်းကြည့်ရှုပါ။

ဘာသာစကားအလိုက် သတ်မှတ်ထားသော metadata များက ဘာသာပြန်မှု၏ နောက်ဆုံးအခြေအနေကို ခြေရာခံပေးသည်။ [ဘာသာပြန်များကို ဗားရှင်းထိန်းချုပ်ထားသော ဆော့ဖ်ဝဲပစ္စည်းများအဖြစ် စီမံခန့်ခွဲခြင်း](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## သင့်အသုံးပြုမည့် မျက်နှာပြင်ကို ရွေးချယ်ပါ

| မျက်နှာပြင် | အကောင်းဆုံးအသုံးပြုရန် | လမ်းညွှန် |
| --- | --- | --- |
| CLI | စက်တွင်း repository လုပ်ဆောင်မှုများနှင့် script များ | [CLI ရည်ညွှန်းလမ်းညွှန်](./docs/cli.md) |
| Python API | အက်ပ်များနှင့် စိတ်ကြိုက်အလိုအလျောက်လုပ်ဆောင်မှု | [Python API](./docs/api.md) |
| MCP server | Markdown နှင့် notebook အပိုင်းများကို host agent ဖြင့် ဘာသာပြန်ခြင်းအပါအဝင် Agent နှင့် တည်းဖြတ်သူ လုပ်ငန်းစဉ်များ | [MCP server](./docs/mcp.md) |
| GitHub Actions | CI တွင် repository ဘာသာပြန်ခြင်း | [GitHub Actions](./docs/github-actions.md) |
| ကွန်တိန်နာ | သီးခြားခွဲထားသော သို့မဟုတ် ထပ်မံလုပ်ဆောင်နိုင်သော CLI လုပ်ဆောင်မှုများ | [အမြန်လုပ်ဆောင်ရန်](#container) |

### ကွန်တိန်နာ

Bash သို့မဟုတ် Zsh ဖြင့် ကွန်တိန်နာကို အမြန်လုပ်ဆောင်ခြင်း-

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

PowerShell ဖြင့် ကွန်တိန်နာကို အမြန်လုပ်ဆောင်ခြင်း-

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Microsoft က ဖော်ပြထားသည်

- **Microsoft ၏ The Future of AI အစီအစဉ်:** [Co-op Translator ဖြင့် ကမ္ဘာလုံးဆိုင်ရာ ပူးပေါင်းဆောင်ရွက်မှုကို မြှင့်တင်ပါ- Azure AI Foundry ကို အသုံးပြု၍ Markdown နှင့် ပုံများကို အလိုအလျောက်ဘာသာပြန်ခြင်း](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Microsoft တွင် ဖတ်ရန်:** [Co-op Translator ဖြင့် ဘာသာစကားမျိုးစုံ အသုံးပြုနိုင်မှုကို မြှင့်တင်ခြင်း- Phi-3 Cookbook အကြောင်း ဖြစ်ရပ်လေ့လာချက်](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [ဘာသာစကားမျိုးစုံ ကျွမ်းကျင်မှုကို မြှင့်တင်ခြင်း- Azure နှင့်အတူ Co-op Translator ကို လေ့လာပါ](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Microsoft တွင် ဖတ်ရန်- Co-op Translator နှင့် Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## ဖြစ်ရပ်လေ့လာချက်များနှင့် အင်ဂျင်နီယာပိုင်း အသေးစိတ်လေ့လာမှုများ

### ဖြစ်ရပ်လေ့လာချက်များ

- [Co-op Translator ဖြင့် Markdown နှင့် ပုံများကို အလိုအလျောက်ဘာသာပြန်ခြင်း- Phi-3 Cookbook ဖြစ်ရပ်လေ့လာချက်](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [AI နှင့် ML for Beginners သင်ရိုးညွှန်းတမ်းများကို တစ်ရက်မပြည့်မီ ဘာသာပြန်ခြင်း](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### အင်ဂျင်နီယာပိုင်း အသေးစိတ်လေ့လာမှုများ

- [စာရွက်စာတမ်းဘာသာပြန်ခြင်းကို ပြန်လည်စဉ်းစားခြင်း- ဘာသာပြန်များကို ဗားရှင်းထိန်းချုပ်ထားသော ဆော့ဖ်ဝဲပစ္စည်းများအဖြစ် သတ်မှတ်ခြင်း](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [AI ဘာသာပြန်မှုတွင် ပျက်နေသော Markdown ကို ပြုပြင်ခြင်း- ထုတ်လုပ်မှုလုပ်ငန်းစဉ်တစ်ခုကို ပိုမိုခိုင်မာအောင် ပြုလုပ်ခြင်း](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## စာရွက်စာတမ်းများ

- [စာရွက်စာတမ်းဆိုက်](https://azure.github.io/co-op-translator/)
- [သင့်လုပ်ငန်းစဉ်ကို ရွေးချယ်ပါ](./docs/workflows.md)
- [ပြင်ဆင်သတ်မှတ်ခြင်း](./docs/configuration.md)
- [Azure AI စတင်ပြင်ဆင်ခြင်း](./docs/azure-ai-setup.md)
- [CLI ရည်ညွှန်းလမ်းညွှန်](./docs/cli.md)
- [Python API](./docs/api.md)
- [MCP server](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [README ဘာသာစကားများ နမူနာပုံစံ](./docs/readme-languages-template.md)
- [ပံ့ပိုးထားသော ဘာသာစကားများ](./docs/supported-languages.md)
- [ပြဿနာဖြေရှင်းခြင်း](./docs/troubleshooting.md)

### Microsoft အတွက် သီးသန့်လမ်းညွှန်

> [!NOTE]
> Microsoft “For Beginners” repository များကို ထိန်းသိမ်းသူများအတွက်သာ။

- [“အခြားသင်တန်းများ” စာရင်းကို အပ်ဒိတ်လုပ်ခြင်း](./docs/microsoft-beginners.md)

## ပံ့ပိုးထားသော ဘာသာစကားများနှင့် clone လုပ်ခြင်း

Co-op Translator သည် ဘာသာစကားနှင့် ဒေသသတ်မှတ်ကုဒ် ၅၀ ကျော်ကို ပံ့ပိုးပေးသည်။ ဘာသာပြန်ထားသော README ဖိုင်များကို ကြည့်ရှုရန်နှင့် ဘာသာပြန်ပစ္စည်းများမပါဘဲ repository ကို clone လုပ်နည်းကို သိရှိရန် ဤအပိုင်းကို ချဲ့ဖွင့်ပါ။

<details>
<summary>ပံ့ပိုးထားသော ဘာသာစကားများနှင့် sparse-checkout လမ်းညွှန်ချက်များကို ကြည့်ရန်</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[အာရဗီ](../ar/README.md) | [ဘင်္ဂါလီ](../bn/README.md) | [ဘူဂေးရီးယား](../bg/README.md) | [မြန်မာ (မြန်မာ)](./README.md) | [တရုတ် (ရိုးရှင်းမူ)](../zh-CN/README.md) | [တရုတ် (ရိုးရာမူ၊ ဟောင်ကောင်)](../zh-HK/README.md) | [တရုတ် (ရိုးရာမူ၊ မကာအို)](../zh-MO/README.md) | [တရုတ် (ရိုးရာမူ၊ ထိုင်ဝမ်)](../zh-TW/README.md) | [ခရိုအေးရှား](../hr/README.md) | [ချက်](../cs/README.md) | [ဒိန်းမတ်](../da/README.md) | [ဒတ်ချ်](../nl/README.md) | [အက်စ်တိုနီးယား](../et/README.md) | [ဖင်လန်](../fi/README.md) | [ပြင်သစ်](../fr/README.md) | [ဂျာမန်](../de/README.md) | [ဂရိ](../el/README.md) | [ဟီဘရူး](../he/README.md) | [ဟိန္ဒီ](../hi/README.md) | [ဟန်ဂေရီ](../hu/README.md) | [အင်ဒိုနီးရှား](../id/README.md) | [အီတလီ](../it/README.md) | [ဂျပန်](../ja/README.md) | [ကန်နာဒါ](../kn/README.md) | [ခမာ](../km/README.md) | [ကိုရီးယား](../ko/README.md) | [လစ်သူယေးနီးယား](../lt/README.md) | [မလေး](../ms/README.md) | [မလေးယာလမ်](../ml/README.md) | [မာရသီ](../mr/README.md) | [နီပေါ](../ne/README.md) | [နိုင်ဂျီးရီးယား ပစ်ဂျင်](../pcm/README.md) | [နော်ဝေ](../no/README.md) | [ပါရှန် (ဖာစီ)](../fa/README.md) | [ပိုလန်](../pl/README.md) | [ပေါ်တူဂီ (ဘရာဇီး)](../pt-BR/README.md) | [ပေါ်တူဂီ (ပေါ်တူဂီ)](../pt-PT/README.md) | [ပန်ဂျာဘီ (ဂုရ်မုခီ)](../pa/README.md) | [ရိုမေးနီးယား](../ro/README.md) | [ရုရှား](../ru/README.md) | [ဆားဘီးယား (စီးရစ်လစ်)](../sr/README.md) | [စလိုဗက်](../sk/README.md) | [စလိုဗေးနီးယား](../sl/README.md) | [စပိန်](../es/README.md) | [ဆွာဟီလီ](../sw/README.md) | [ဆွီဒင်](../sv/README.md) | [တဂါလော့ (ဖိလစ်ပိုင်)](../tl/README.md) | [တမီးလ်](../ta/README.md) | [တယ်လူဂူ](../te/README.md) | [ထိုင်း](../th/README.md) | [တူရကီ](../tr/README.md) | [ယူကရိန်း](../uk/README.md) | [အူရဒူ](../ur/README.md) | [ဗီယက်နမ်](../vi/README.md)

> **စက်တွင်းသို့ ကလိုနလုပ်လိုပါသလား?**
>
> ဤ repository တွင် ဘာသာစကား ၅၀ ကျော်၏ ဘာသာပြန်များ ပါဝင်သောကြောင့် ဒေါင်းလုဒ်အရွယ်အစား သိသိသာသာ ကြီးမားပါသည်။ ဘာသာပြန်များမပါဘဲ ကလိုနလုပ်ရန် sparse checkout ကို အသုံးပြုပါ။
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> ဤနည်းဖြင့် ဒေါင်းလုဒ်ကို ပိုမိုမြန်ဆန်စေပြီး သင်တန်းပြီးမြောက်ရန် လိုအပ်သမျှကို ရရှိမည်ဖြစ်သည်။
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## ပံ့ပိုးကူညီခြင်း

ဘာသာစကားတစ်ခုကို တတ်ကျွမ်းပြီး ဘာသာပြန်ရာတွင် ပြဿနာတစ်ခုကို တွေ့ရှိပါသလား။ [ကုဒ်ရေးစရာမလိုဘဲ သင်၏ ပထမဆုံး ပံ့ပိုးမှုကို ပြုလုပ်ပါ](./CONTRIBUTING.md#your-first-contribution-no-coding-required) ဥပမာတစ်ခု မျှဝေခြင်း သို့မဟုတ် အကြံပြုထားသော ပြင်ဆင်ချက်တစ်ခုကို ပြန်လည်သုံးသပ်ခြင်းဖြင့်။

ဖွံ့ဖြိုးတိုးတက်မှုအတွက် စနစ်တပ်ဆင်ခြင်း၊ ကုဒ်ရေးသားမှု စည်းမျဉ်းများနှင့် pull request လမ်းညွှန်ချက်များကို [CONTRIBUTING.md](./CONTRIBUTING.md) တွင် ကြည့်ပါ။

[![co-op-translator ကို ပံ့ပိုးကူညီသူများ](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## ကျင့်ဝတ်စည်းမျဉ်း

ဤပရောဂျက်သည် [Microsoft Open Source ကျင့်ဝတ်စည်းမျဉ်း](https://opensource.microsoft.com/codeofconduct/).
အကြောင်း ပိုမိုသိရှိရန် [ကျင့်ဝတ်စည်းမျဉ်းဆိုင်ရာ အမေးအဖြေများ](https://opensource.microsoft.com/codeofconduct/faq/) သို့မဟုတ် [opencode@microsoft.com](mailto:opencode@microsoft.com) သို့ ဆက်သွယ်ပြီး ထပ်မံမေးမြန်းလိုသည်များ သို့မဟုတ် မှတ်ချက်များကို ပေးပို့ပါ။

## တာဝန်ယူမှုရှိသော AI

Microsoft သည် သုံးစွဲသူများအား ၎င်း၏ AI ထုတ်ကုန်များကို တာဝန်ယူမှုရှိစွာ အသုံးပြုနိုင်ရန် ကူညီပေးခြင်း၊ သင်ယူရရှိချက်များကို မျှဝေခြင်းနှင့် Transparency Notes နှင့် Impact Assessments ကဲ့သို့သော ကိရိယာများမှတစ်ဆင့် ယုံကြည်မှုအခြေပြု မိတ်ဖက်ဆက်ဆံရေးများ တည်ဆောက်ခြင်းတို့ကို ကတိပြုထားသည်။ ဤရင်းမြစ်များစွာကို [https://aka.ms/RAI](https://aka.ms/RAI).
Microsoft ၏ တာဝန်ယူမှုရှိသော AI ဆိုင်ရာ ချဉ်းကပ်ပုံသည် တရားမျှတမှု၊ ယုံကြည်စိတ်ချရမှုနှင့် ဘေးကင်းလုံခြုံမှု၊ ကိုယ်ရေးအချက်အလက်နှင့် လုံခြုံရေး၊ အားလုံးပါဝင်နိုင်မှု၊ ပွင့်လင်းမြင်သာမှုနှင့် တာဝန်ခံမှုဟူသော AI အခြေခံမူများပေါ်တွင် အခြေခံထားသည်။

ဤနမူနာတွင် အသုံးပြုထားသည့်အမျိုးအစားများကဲ့သို့ အကြီးစား သဘာဝဘာသာစကား၊ ရုပ်ပုံနှင့် စကားပြော မော်ဒယ်များသည် မမျှတခြင်း၊ ယုံကြည်စိတ်ချရမှုမရှိခြင်း သို့မဟုတ် စော်ကားမှုဖြစ်စေခြင်းတို့ကို ဖြစ်ပေါ်စေနိုင်ပြီး ထိုမှတစ်ဆင့် ထိခိုက်နစ်နာမှုများ ဖြစ်စေနိုင်သည်။ အန္တရာယ်များနှင့် ကန့်သတ်ချက်များကို သိရှိနိုင်ရန် [Azure OpenAI ဝန်ဆောင်မှု၏ ပွင့်လင်းမြင်သာမှုဆိုင်ရာ မှတ်စု](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) ကို ဖတ်ရှုပါ။

ဤအန္တရာယ်များကို လျှော့ချရန် အကြံပြုထားသော နည်းလမ်းမှာ ထိခိုက်စေနိုင်သော အပြုအမူများကို ရှာဖွေတားဆီးနိုင်သည့် ဘေးကင်းရေးစနစ်ကို သင်၏ ဗိသုကာပုံစံတွင် ထည့်သွင်းခြင်းဖြစ်သည်။ [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) သည် အက်ပ်လီကေးရှင်းများနှင့် ဝန်ဆောင်မှုများတွင် အသုံးပြုသူဖန်တီးသောနှင့် AI ဖန်တီးသော ထိခိုက်စေနိုင်သည့် အကြောင်းအရာများကို ရှာဖွေဖော်ထုတ်နိုင်သော သီးခြားကာကွယ်ရေးအလွှာတစ်ခုကို ပံ့ပိုးပေးသည်။ Azure AI Content Safety တွင် ထိခိုက်စေနိုင်သော အကြောင်းအရာများကို ရှာဖွေနိုင်သည့် စာသားနှင့် ရုပ်ပုံ API များ ပါဝင်သည်။ ထို့အပြင် မတူညီသော မီဒီယာအမျိုးအစားများတွင် ထိခိုက်စေနိုင်သော အကြောင်းအရာများကို ရှာဖွေရန် နမူနာကုဒ်များကို ကြည့်ရှု၊ စူးစမ်း၊ စမ်းသပ်နိုင်သည့် အပြန်အလှန်အသုံးပြုနိုင်သော Content Safety Studio လည်း ရှိသည်။ အောက်ပါ [အမြန်စတင်လမ်းညွှန်စာရွက်စာတမ်း](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) တွင် ဝန်ဆောင်မှုထံ တောင်းဆိုမှုများ ပြုလုပ်ပုံကို လမ်းညွှန်ပေးထားသည်။

ထည့်သွင်းစဉ်းစားရမည့် နောက်ထပ်အချက်တစ်ခုမှာ အက်ပ်လီကေးရှင်း၏ စုစုပေါင်းစွမ်းဆောင်ရည်ဖြစ်သည်။ မီဒီယာအမျိုးအစားစုံနှင့် မော်ဒယ်များစွာပါဝင်သော အက်ပ်လီကေးရှင်းများတွင် စနစ်သည် သင်နှင့် သင့်အသုံးပြုသူများ မျှော်လင့်ထားသည့်အတိုင်း လုပ်ဆောင်ခြင်းကို စွမ်းဆောင်ရည်ဟု သတ်မှတ်သည်။ ထိခိုက်စေနိုင်သော ရလဒ်များ မထုတ်ပေးခြင်းလည်း ပါဝင်သည်။ သင်၏ အက်ပ်လီကေးရှင်းတစ်ခုလုံး၏ စွမ်းဆောင်ရည်ကို အောက်ပါတို့ကို အသုံးပြု၍ အကဲဖြတ်ရန် အရေးကြီးသည်။ [ထုတ်လုပ်မှုအရည်အသွေး၊ အန္တရာယ်နှင့် ဘေးကင်းရေး တိုင်းတာချက်များ](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

သင်သည် ဖွံ့ဖြိုးတိုးတက်ရေးပတ်ဝန်းကျင်တွင် သင်၏ AI အက်ပ်လီကေးရှင်းကို အောက်ပါတို့ကို အသုံးပြု၍ အကဲဖြတ်နိုင်သည်။ [prompt flow SDK](https://microsoft.github.io/promptflow/index.html)။ စမ်းသပ်ဒေတာအစုတစ်ခု သို့မဟုတ် ရည်မှန်းချက်တစ်ခုကို အသုံးပြု၍ သင်၏ generative AI အက်ပ်လီကေးရှင်းမှ ထုတ်လုပ်သည့်ရလဒ်များကို ပါဝင်ပြီးသား အကဲဖြတ်ကိရိယာများ သို့မဟုတ် သင်နှစ်သက်ရာ စိတ်ကြိုက်အကဲဖြတ်ကိရိယာများဖြင့် အရေအတွက်အားဖြင့် တိုင်းတာနိုင်သည်။ သင့်စနစ်ကို အကဲဖြတ်ရန် prompt flow SDK ကို စတင်အသုံးပြုရန် အောက်ပါ [အမြန်စတင်လမ်းညွှန်](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk)ကို လိုက်နာနိုင်သည်။ အကဲဖြတ်မှုတစ်ခုကို လုပ်ဆောင်ပြီးနောက် သင်သည် [ရလဒ်များကို Azure AI Studio တွင် မြင်ယောင်ကြည့်ရှုနိုင်သည်။](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## ကုန်အမှတ်တံဆိပ်များ

ဤပရောဂျက်တွင် ပရောဂျက်များ၊ ထုတ်ကုန်များ သို့မဟုတ် ဝန်ဆောင်မှုများအတွက် ကုန်အမှတ်တံဆိပ်များ သို့မဟုတ် လိုဂိုများ ပါဝင်နိုင်သည်။ Microsoft ၏ ကုန်အမှတ်တံဆိပ်များ သို့မဟုတ် လိုဂိုများကို ခွင့်ပြုချက်ဖြင့် အသုံးပြုရာတွင်
လိုက်နာရမည့်အချက်မှာ
[Microsoft ၏ ကုန်အမှတ်တံဆိပ်နှင့် အမှတ်တံဆိပ်လက္ခဏာ အသုံးပြုမှုလမ်းညွှန်ချက်များ](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
ဖြစ်သည်။ ဤပရောဂျက်၏ ပြုပြင်ထားသော ဗားရှင်းများတွင် Microsoft ကုန်အမှတ်တံဆိပ်များ သို့မဟုတ် လိုဂိုများကို အသုံးပြုခြင်းသည် ရှုပ်ထွေးမှုဖြစ်စေခြင်း သို့မဟုတ် Microsoft က ပံ့ပိုးကူညီထားသည်ဟု ထင်မှတ်စေခြင်း မရှိရပါ။
တတိယပါတီများ၏ ကုန်အမှတ်တံဆိပ်များ သို့မဟုတ် လိုဂိုများကို အသုံးပြုခြင်းသည် သက်ဆိုင်ရာ တတိယပါတီ၏ မူဝါဒများနှင့် ကိုက်ညီရမည်။

## အကူအညီရယူခြင်း

ပရောဂျက်ဆိုင်ရာ ပြဿနာများအတွက် [GitHub ပြဿနာတင်ရန်](https://github.com/Azure/co-op-translator/issues)တစ်ခုဖွင့်ပါ။ AI အက်ပ်လီကေးရှင်းများ တည်ဆောက်ခြင်းနှင့်ပတ်သက်သော မေးခွန်းများအတွက် Microsoft Foundry အသိုင်းအဝိုင်း ချန်နယ်များကို အသုံးပြုပါ။

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Microsoft Foundry Developer Forum](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)
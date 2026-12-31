# Azure AI စနစ်ထည့်သွင်းခြင်း

စာသားနှင့် ပုံများကို ဘာသာပြန်ရန် Azure OpenAI ကို စီစဉ်သတ်မှတ်ခြင်း သို့မဟုတ် သီးခြား OCR ဝန်ဆောင်မှုတစ်ခု ထည့်သွင်းခြင်းအတွက် ဤလမ်းညွှန်ကို အသုံးပြုပါ။

## Azure Vision Image Analysis မှ ပြောင်းရွှေ့ခြင်း

!!! warning "Azure Vision Image Analysis 4.0 ကို 2028 ခုနှစ် စက်တင်ဘာလ 25 ရက်နေ့တွင် ရပ်ဆိုင်းမည်"
    Microsoft က [Image Analysis 4.0 ကို အသုံးမပြုရန် ကြေညာထားသည်](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis)။ ရပ်ဆိုင်းပြီးနောက် တောင်းဆိုချက်များ မအောင်မြင်တော့ပါ။ ဤ provider ကို ယာယီဆက်လက်အသုံးပြုရန် `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` ကို အတိအလင်း သတ်မှတ်ပြီး Azure AI Service အထောက်အထားများကို ဆက်လက်ထားပါ။

0.25.0 မှစ၍ provider ကို မသတ်မှတ်ထားပါက သို့မဟုတ် ဗလာဖြစ်ပါက **Azure OpenAI ပေါ်ရှိ GPT-6.1 Terra**. ကို ရွေးချယ်သည်။ သီးခြား OCR သော့များ ရှိနေသည့်တိုင် ပုံတစ်ခုလုံးကို သင်သတ်မှတ်ထားသော Azure OpenAI ရင်းမြစ်သို့ ပေးပို့သည်။ အဆင့်မြှင့်တင်ခြင်းမပြုမီ သင့်ဒေတာကို ကိုင်တွယ်သည့် သတ်မှတ်ချက်များနှင့် deployment ကို စစ်ဆေးပါ။ ၎င်းသည် `translate -img`၊ content-type flag များမပါဘဲ လုပ်ဆောင်သော run များနှင့် ပုံများကို ဘာသာပြန်သည့် API workflow များအပေါ် သက်ရောက်သည်။ စာသားသက်သက် run များကို မထိခိုက်ပါ။

သင့်ပရောဂျက်၏ `.env` ဖိုင်တွင်ဖြစ်စေ၊ ဘာသာပြန်အဆင့်၏ `env` GitHub Actions ရှိ

| Provider | သတ်မှတ်ချက် `CO_OP_TRANSLATOR_VISION_PROVIDER` အဖြစ် | စစ်ဆေးရမည့်အချက်များ |
| --- | --- | --- |
| [Azure OpenAI ပေါ်ရှိ GPT-6.1 Terra](#translate-images-with-azure-openai) | `azure_openai` (မူလသတ်မှတ်ချက်) | သင်၏ Terra deployment ကို စီစဉ်သတ်မှတ်ပါ။ သီးခြား OCR သော့ သို့မဟုတ် endpoint မလိုအပ်ပါ။ |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | သင်၏ စာသားမော်ဒယ်ကို ဆက်လက်အသုံးပြုပါ။ `AZURE_AI_SERVICE_ENDPOINT` နောက်ကွယ်ရှိ ရင်းမြစ်သည် Read ကို ပံ့ပိုးကြောင်းနှင့် သော့သည် ထိုရင်းမြစ်ပိုင်ဖြစ်ကြောင်း စစ်ဆေးပါ။ |


Microsoft ၏ [OCR ပြောင်းရွှေ့ရေးလမ်းညွှန်](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) တွင် Document Intelligence ကို အစားထိုးရွေးချယ်စရာအဖြစ် ဖော်ပြထားသည်။ Workflow တစ်ခုလုံးကို မပြောင်းမီ ပုံအသစ်တစ်ပုံဖြင့် provider အသစ်ကို စမ်းသပ်ပါ။ ရှိပြီးသား ဘာသာပြန်ချက်များကို cache မှ ပြန်သုံးနိုင်သည်။

## ကြိုတင်လိုအပ်ချက်များ

- Azure စာရင်းသွင်းမှုတစ်ခု။
- Azure AI ရင်းမြစ်များနှင့် မော်ဒယ် deployment များကို ဖန်တီးရန် သို့မဟုတ် အသုံးပြုရန် ခွင့်ပြုချက်။
- သင်ရွေးချယ်ထားသော provider အတွက် လိုအပ်သည့် Azure ရင်းမြစ်များကို အသုံးပြုခွင့်။

## Azure AI Project တစ်ခု ဖန်တီးခြင်း

1. ဖွင့်ပါ [Azure AI Foundry](https://ai.azure.com).
2. ပရောဂျက်တစ်ခု ဖန်တီးပါ သို့မဟုတ် ရွေးချယ်ပါ။
3. ပရောဂျက်အတွက် AI hub တစ်ခု ဖန်တီးပါ သို့မဟုတ် ရွေးချယ်ပါ။
4. ဖန်တီးပြီးနောက် ပရောဂျက်၏ အကျဉ်းချုပ်စာမျက်နှာကို ဖွင့်ပါ။

## Azure OpenAI မော်ဒယ်တစ်ခုကို Deployment လုပ်ခြင်း

1. ပရောဂျက်အတွင်း **Models + endpoints**.
2. ကို ရွေးချယ်ပါ **Deploy model**.
3. ကို ရွေးချယ်ပါ `gpt-6.1-terra` မူလပုံလုပ်ငန်းစဉ်အတွက်၊ သို့မဟုတ် စာသားအတွက် သင်နှစ်သက်ရာမော်ဒယ်ကို ရွေးချယ်ပါ။
4. မော်ဒယ်ကို Deployment လုပ်ပါ။
5. endpoint၊ deployment အမည်၊ မော်ဒယ်အမည်၊ API သော့နှင့် API ဗားရှင်းတို့ကို မှတ်သားထားပါ။

!!! note
    Azure OpenAI API ဗားရှင်းသည် Azure AI Foundry တွင် ပြသထားသော မော်ဒယ်ဗားရှင်းနှင့် သီးခြားဖြစ်သည်။ သင်၏ deployment အတွက် ပံ့ပိုးထားသော API ဗားရှင်းတစ်ခုကို ရွေးချယ်ပါ။

## Azure OpenAI ဖြင့် ပုံများကို ဘာသာပြန်ခြင်း

သတ်မှတ်ထားသည့်အခါ `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`ပုံများသည် သင်၏ chat deployment ကို အသုံးပြုသည်။ အခြားစာသားမော်ဒယ်ဖြစ်ပါက ပုံများအတွက် တူညီသော Azure ရင်းမြစ်ပေါ်ရှိ `gpt-6.1-terra` အမည်ရှိ deployment ကို မူလအဖြစ် အသုံးပြုသည်။ နှစ်ခုအနက် မည်သည့်အမည်ကိုမဆို အစားထိုးသတ်မှတ်ရန် `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` ကို သတ်မှတ်ပါ။ နံပါတ်ပါသော အထောက်အထားအစုများအတွက် `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`ကဲ့သို့ ကိုက်ညီသော suffix ကို အသုံးပြုပါ။ ဤသတ်မှတ်ချက်သည် စာသားဘာသာပြန်ခြင်းကို မည်သည့်အခါမျှ မပြောင်းလဲစေပါ။ Co-op Translator သည် deployment များကို စီစဉ်ပေးခြင်း သို့မဟုတ် provider များကို အလိုအလျောက် ပြောင်းလဲခြင်း မပြုပါ။

Azure OpenAI v1 Chat Completions endpoint တွင် ပုံထည့်သွင်းမှု၊ JSON object တုံ့ပြန်မှုများနှင့် reasoning effort နည်းပါးမှုတို့ကို ပံ့ပိုးသော deployment ကို အသုံးပြုပါ။ အောက်ပါဥပမာတွင် GPT-6.1 Terra ကို အသုံးပြုထားသည်။ deployment အမည်ကို Foundry တွင် သင်ရွေးချယ်ထားသောအမည်ဖြင့် အစားထိုးပါ။

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

အသစ်သောပုံများပါသည့် ဖိုင်တွဲငယ်တစ်ခုတွင် `translate -l ko -img --root-dir ./sample-images --concurrency 1` ကို လုပ်ဆောင်ပါ။ ရှိပြီးသား ဘာသာပြန်ချက်များကို မူရင်းအရင်းအမြစ်အလိုက် cache လုပ်ထားသောကြောင့် provider ကိုသာ ပြောင်းခြင်းဖြင့် ၎င်းတို့ကို ပြန်လည်ရယူမည်မဟုတ်ပါ။

- ဤမုဒ်သည် ပထမဆုံး frame တစ်ခုလုံးကို သင်သတ်မှတ်ထားသော Azure OpenAI deployment သို့ ပေးပို့သည်။ သီးခြား OCR စနစ်ထည့်သွင်းမှုကို ကျော်နိုင်ပြီး `AZURE_AI_SERVICE_*`ကို ချန်လှပ်နိုင်သည်။ ပုံမှန် Azure OpenAI စီစဉ်သတ်မှတ်မှုနှင့် ကျန်းမာရေးစစ်ဆေးမှုအတွက် API ဗားရှင်းကို ဆက်လက်ထားပါ။
- ပုံငယ်တစ်ပုံဖြင့် စမ်းသပ်ခြင်းအပါအဝင် စတင်မှုစစ်ဆေးမှုများပြီးနောက် ပုံတစ်ပုံနှင့် ပစ်မှတ်ဘာသာစကားတစ်ခုစီအတွက် တောင်းဆိုချက်တစ်ခုက မူရင်းစာသား၊ ဘာသာပြန်ချက်နှင့် စတုဂံကိုဩဒိနိတ်များကို ပြန်ပေးသည်။ နံပါတ်ပါသော အထောက်အထားအစုသို့ fallback လုပ်ပါက တောင်းဆိုချက်များ ထပ်တိုးနိုင်သည်။ Deployment တစ်ခုစီသည် တူညီသော စွမ်းဆောင်ရည်များကို ပံ့ပိုးရမည်။
- Renderer သည် မပြောင်းလဲသောစာသားကို မူလအတိုင်း ထားရှိသည်။ စတုဂံကိုဩဒိနိတ်များ ပျောက်ဆုံးခြင်း၊ မမှန်ကန်ခြင်း သို့မဟုတ် တစ်ခုတည်းအဖြစ် ပေါင်းစည်းသွားခြင်း၊ တုံ့ပြန်မှုမပြည့်စုံခြင်းတို့ ဖြစ်ပါက မသိမ်းဆည်းမီ ပုံကို မအောင်မြင်ဟု သတ်မှတ်သည်။ အတိအလင်း ဗလာစာရင်းတစ်ခု ပေးထားလျှင် မူရင်းကို ဆက်လက်ထားရှိသည်။
- မထုတ်ဝေမီ ရလဒ်များကို စစ်ဆေးပါ။ စကားလုံးများ မှန်နေသော်လည်း သေးငယ်သောစာတန်းများ၊ လှည့်ထားသောစာသား၊ လိုင်းခွဲထားသောဝါကျများနှင့် အနီးရှိ အိုင်ကွန်များကို မှားယွင်းသည့်နေရာတွင် ထားမိနိုင်သည်။

## သီးခြားပုံ OCR ကို စီစဉ်သတ်မှတ်ခြင်း

ပုံဘာသာပြန်ခြင်းသည် စာသားနှင့် pixel polygon များကို ထုတ်ယူပြီး၊ စာသားကို ဘာသာပြန်ကာ ဘာသာပြန်ထားသော စာကြောင်းများကို မူရင်းပုံထဲသို့ ပြန်လည်ရေးဆွဲသည်။ ပုံတစ်ခုလုံးကို ပြန်လည်ဖန်တီးခြင်း မဟုတ်ပါ။

ရွေးချယ်နိုင်သော သီးခြား OCR အတွက် **Document Intelligence Read** ကို API ဗားရှင်း `2024-11-30`ဖြင့် အသုံးပြုပါ။ Document Intelligence ရင်းမြစ် သို့မဟုတ် Foundry/ဤ API ကို ပံ့ပိုးသော Azure AI Services ရင်းမြစ်ကို အသုံးပြုပါ။ ၎င်းကို `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`ဖြင့် ရွေးချယ်ပါ။ OCR အထောက်အထားများသည် တူညီသော `AZURE_AI_SERVICE_*` အောက်ပါ ကိန်းရှင်များကို အသုံးပြုသည်။ နံပါတ်ပါသော fallback အစုများလည်း ပါဝင်သည်။

မူရင်း PNG၊ JPEG နှင့် WebP ပုံများကို renderer ၏ pixel grid ကို မပြောင်းလဲဘဲ OCR အတွက် PNG အဖြစ် ပြောင်းလဲပေးသည်။ လက်ရှိ renderer အတိုင်းပင် သက်ဝင်လှုပ်ရှားပုံ၏ ပထမဆုံး frame ကိုသာ ဘာသာပြန်သည်။

Document Intelligence ကို ရွေးချယ်ပါက Read သို့ တိုက်ရိုက် ချိတ်ဆက်နိုင်မှုကို စစ်ဆေးသည်။

သင်၏ Azure AI ပရောဂျက်တွင် Azure AI Services သော့နှင့် endpoint ကို ရှာပါ။

![Azure AI ဝန်ဆောင်မှုဆိုင်ရာ အချက်အလက်များကို ရှာပါ](../../../docs/assets/find-azure-ai-info.png)

မှတ်သားထားရန်-

- Azure AI Service endpoint
- Azure AI Service API သော့

## ပတ်ဝန်းကျင် ကိန်းရှင်များ

အထောက်အထားများကို သင်၏ `.env` ဖိုင် သို့မဟုတ် CI secrets ထဲသို့ ထည့်ပါ။

```bash
# Separate OCR with Document Intelligence Read
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"

# Example text provider for translating extracted lines
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

စာသားမော်ဒယ်ကို ဆက်လက်ပြင်ဆင်သတ်မှတ်နိုင်သည်။ Terra သည် ဥပမာတစ်ခုသာဖြစ်ပြီး သတ်မှတ်ထားသည့် မဖြစ်မနေလိုအပ်ချက် မဟုတ်ပါ။ Luna ကို အသုံးပြုရန် မော်ဒယ်နှင့် deployment ကိန်းရှင်များကို သင်အသုံးပြုနိုင်သော Luna deployment အဖြစ် သတ်မှတ်ပါ။ ရွေးချယ်ထားသော deployment သည် ဖွဲ့စည်းပုံကျသော ဘာသာပြန်ရလဒ်ကို ပံ့ပိုးပြီး OCR လိုင်းတစ်လိုင်းစီအတွက် ရလဒ်တစ်ခုစီ ထိန်းသိမ်းပေးရမည်။

သင်သည် `azure_openai` ကို ဆက်လက်ရွေးချယ်ထားပြီး တူညီသော `AZURE_AI_SERVICE_*` အထောက်အထားများကို fallback အဖြစ်လည်း သတ်မှတ်နိုင်သည်။ Azure OpenAI မှ မမှန်ကန်သော သို့မဟုတ် ဖြတ်တောက်ထားသော ပုံတုံ့ပြန်မှု ပြန်ပေးပါက Co-op Translator သည် ထိုပုံနှင့် ဘာသာစကားအတွက်သာ ပြန်လည်ကြိုးစားပြီး Document Intelligence Read ကို အသုံးပြုကာ ထုတ်ယူထားသော လိုင်းများကို အုပ်စုငယ်များဖြင့် ဘာသာပြန်သည်။ OCR အထောက်အထားများမရှိပါက မူရင်းတုံ့ပြန်မှုအမှားကို ဖော်ပြသည်။

ပုံသက်သက် ဘာသာပြန်မှုငယ်တစ်ခုကို ဦးစွာလုပ်ဆောင်ပါ-

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

မအောင်မြင်သောပုံများကို မအောင်မြင်မှုအဖြစ် ဖော်ပြပြီး partial-failure CLI ထွက်ကုဒ်ကို သုညမဟုတ်သောတန်ဖိုးဖြင့် ပြန်ပေးသည်။ မူရင်းပုံ၏ အောင်မြင်သကဲ့သို့မြင်ရသော မိတ္တူများဖြင့် အစားထိုးမည်မဟုတ်ဘဲ နောက်တစ်ကြိမ်လုပ်ဆောင်ချိန်တွင် ပြန်လည်ကြိုးစားမည်။ အသိအမှတ်ပြုထားသောစာသား မရှိသော အောင်မြင်သည့်ပုံများတွင် မူရင်းကို ဆက်လက်ထားရှိနိုင်သည်။ အောင်မြင်မှုအခြေအနေကို အတိအလင်း မှတ်တမ်းတင်ခြင်းမပြုမီ ဖန်တီးထားသော ပုံ metadata များကို တစ်ကြိမ် ပြန်လည်လုပ်ဆောင်မည်၊ အကြောင်းမှာ metadata အဟောင်းများသည် မအောင်မြင်ခဲ့သော မူရင်းပုံသို့ fallback လုပ်ခြင်းကို ဖော်ပြနေနိုင်သောကြောင့်ဖြစ်သည်။

Co-op Translator သည် ရွေးချယ်နိုင်သော fallback အထောက်အထားအစုများကိုလည်း ပံ့ပိုးသည်။ ပြည့်စုံသော provider အစုကို `_1` သို့မဟုတ် `_2`ကဲ့သို့ suffix များဖြင့် မိတ္တူပွားပါ။ fallback အစုတစ်ခုအတွင်းရှိ ကိန်းရှင်အားလုံးတွင် တူညီသော suffix ကို အသုံးပြုရမည်။

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## နောက်တစ်ဆင့်များ

- သို့ ပြန်သွားပါ [စီစဉ်သတ်မှတ်မှု](configuration.md) သို့သွားပြီး စက်တွင်း သို့မဟုတ် CI ပတ်ဝန်းကျင် ကိန်းရှင်များကို စနစ်ထည့်သွင်းပါ။
- ကို အသုံးပြုပြီး [CLI ကိုးကားလမ်းညွှန်](cli.md) တွင် ဘာသာပြန်အမိန့်များကို ကြည့်ပါ။
- ကို အသုံးပြုပြီး [GitHub Actions](github-actions.md) ဖြင့် ဘာသာပြန် pull request များကို အလိုအလျောက်လုပ်ဆောင်ပါ။
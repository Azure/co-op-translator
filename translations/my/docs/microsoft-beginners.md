# Microsoft Beginners ရီပိုဇစ်တိုရီများ

ဤစာမျက်နှာသည် မျှဝေထားသော "Other Courses" README အပိုင်းကို အသုံးပြုသည့် Microsoft "For Beginners" ရီပိုဇစ်တိုရီများ၏ ထိန်းသိမ်းသူများအတွက် ဖြစ်သည်။

Co-op Translator အသုံးပြုသူအများစုသည် ဤစာမျက်နှာကို မလိုအပ်ပါ။

## Other Courses အပိုင်းကို အလိုအလျောက် ထပ်တူပြုခြင်း

သင်၏ README ရှိ "Other Courses" အပိုင်းကို ဤအမှတ်အသားများဖြင့် ဝန်းရံပါ-

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

CLI သို့မဟုတ် GitHub Actions မှတစ်ဆင့် Co-op Translator ကို လုပ်ဆောင်သည့်အခါတိုင်း၊ အမှတ်အသားများကြားရှိ အကြောင်းအရာကို ထည့်သွင်းပါရှိသော template ဖြင့် အစားထိုးသည်။

## မျှဝေထားသော Template ကို အပ်ဒိတ်လုပ်ခြင်း

Template ရင်းမြစ်သည် ဤနေရာတွင် ရှိသည်-

```text
src/co_op_translator/templates/other_courses.md
```

မျှဝေထားသော အကြောင်းအရာကို အပ်ဒိတ်လုပ်ရန်-

1. Template ကို တည်းဖြတ်ပါ။
2. Co-op Translator သို့ pull request တစ်ခု ဖွင့်ပါ။
3. ပြောင်းလဲမှုကို ထုတ်ပြန်ပြီးနောက်၊ ပစ်မှတ်ရီပိုဇစ်တိုရီတွင် Co-op Translator ကို လုပ်ဆောင်ပါ။

## Sparse Checkout ဆိုင်ရာ သတိပေးချက်

ဘာသာပြန်ထားသော output အများအပြား ပါဝင်သည့်အခါ သင်တန်းရီပိုဇစ်တိုရီ အကြီးစားများကို clone လုပ်ရန် ကုန်ကျစရိတ်များလာနိုင်သည်။ ထုတ်လုပ်ထားသော ဘာသာစကားအပိုင်းများတွင် ဤသတိပေးချက်ကို ထည့်သွင်းနိုင်သည်။

```markdown
> **Prefer to Clone Locally?**
>
> This repository includes many language translations, which can significantly increase download size. To clone without translations, use sparse checkout:
>
> ```bash
> git clone --filter=blob:none --sparse https://github.com/org/repo.git
> cd repo
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
```
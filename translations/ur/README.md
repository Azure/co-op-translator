# Co-op Translator

آپ کے ماخذ میں تبدیلیوں کے ساتھ GitHub کی کثیر لسانی دستاویزات کو تازہ رکھیں۔

Co-op Translator ماخذ کے مواد میں تبدیلیوں کا پتا لگاتا ہے، پرانے تراجم کو اپ ڈیٹ کرتا ہے، اور Markdown، Jupyter نوٹ بکس اور تصاویر کے لنکس اور ساخت کو برقرار رکھتا ہے۔

**AI ایجنٹ استعمال کرنا?** انسٹال کریں [Co-op Translator اسکل](./docs/agents.md) ریپوزٹری کی دستاویزات کا ترجمہ کرنے، تبدیل شدہ فائلوں کو ہم آہنگ کرنے اور نتائج کا جائزہ لینے کے لیے۔ اسے اس وقت استعمال کریں جب متعدد زبانوں، لنک شدہ دستاویزات یا بار بار ہونے والی اپ ڈیٹس کے لیے دہرائے جا سکنے والے ورک فلو کی ضرورت ہو۔

Markdown اور نوٹ بکس کا ترجمہ کریں، ان کے ساتھ **Azure OpenAI، OpenAI یا Anthropic**. تصویری ترجمے کے لیے طے شدہ ماڈل ہے **Azure OpenAI پر GPT-6.1 Terra**. یہ ایک ہی درخواست میں متن پڑھتا اور ترجمہ کرتا ہے، پھر موجودہ رینڈرر اسے اصل تصویر پر رکھتا ہے۔ [Terra کی ترتیب کریں یا Document Intelligence Read منتخب کریں](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Document Intelligence کی اسناد ترتیب دی گئی ہوں تو، Azure OpenAI سے تصویر کا غیر معتبر جواب ملنے پر اسی تصویر اور زبان کے لیے الگ OCR اور متنی ترجمے کے ذریعے دوبارہ کوشش کی جاتی ہے۔

> [!WARNING]
> **0.24.x سے اپ گریڈ کرنا** — اگر کوئی تصویری فراہم کنندہ منتخب نہ ہو تو، تصویری ترجمے اب پوری تصویر Azure OpenAI کو بھیجتے ہیں۔ اپ گریڈ کرنے سے پہلے اپنی Terra ڈپلائمنٹ ترتیب دیں، یا الگ OCR کے لیے `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` سیٹ کریں۔ پچھلے فراہم کنندہ کو عارضی طور پر برقرار رکھنے کے لیے، `azure_computer_vision` واضح طور پر سیٹ کریں۔ Microsoft [25 ستمبر 2028 کو Image Analysis 4.0 کو بند کر دے گا](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options)صرف متن والے ترجمے متاثر نہیں ہوں گے۔

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Python پیکیج](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![کنٹینر: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![لائسنس: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![ماہانہ ڈاؤن لوڈز](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[آغاز کریں](#get-started)** · **[حقیقی ریپوزٹریز دیکھیں](#see-co-op-translator-in-real-repositories)** · **[دستاویزات پڑھیں](https://azure.github.io/co-op-translator/)**

## نتیجہ دیکھیں، پھر خود آزمائیں

دیکھیں کہ Co-op Translator کہاں استعمال ہو رہا ہے: **ابتدائی افراد کے لیے AI ایجنٹس**: اسی README حصے کا انگریزی اور کوریائی زبان میں ترجمہ۔

| انگریزی | کوریائی |
| --- | --- |
| [![انگریزی README: آغاز](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![کوریائی README: آغاز](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[انگریزی ماخذ](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [کوریائی ترجمہ](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[ترجمے کی مختصر مثال آزمائیں](./docs/first-translation.md)**: بغیر اسناد کے دو Markdown فائلوں کا پیش منظر دیکھیں، ان کا ترجمہ کریں، ماخذ میں ترمیم کریں، اور ترجمے کا فرق اور جائزے کے نتائج دیکھیں۔

CLI تبدیل شدہ فائلوں کو اپ ڈیٹ کرتا ہے اور غیر تبدیل شدہ تراجم چھوڑ دیتا ہے۔

**تراجم میں خود ترمیم کرنا?** ماخذ میں تبدیلی ہونے پر، طے شدہ CLI اور Actions ورک فلو پوری متاثرہ فائل کا دوبارہ ترجمہ کرتے ہیں اور آپ کے الفاظ بدل سکتے ہیں۔ ہر اپ ڈیٹ کو ضم کرنے سے پہلے اس کا جائزہ لیں۔ Markdown بلاک کی سطح پر منظور شدہ انسانی ترامیم برقرار رکھنے کے لیے اختیاری [Python API ترجمہ اسٹیٹ فراہم کنندہ](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Python انٹیگریشنز الگ فراہم کنندہ منتخب کر سکتے ہیں [Markdown کی بحالی کے لیے Azure ڈپلائمنٹ](./docs/api.md#configure-markdown-recovery-models).

## Co-op Translator کیوں؟

ماڈل کے متن واپس کرنے پر ترجمہ مکمل نہیں ہوتا۔ ریپوزٹری کی سطح کی دستاویزات کو ہر ماخذ تبدیلی کے بعد مکمل، قابلِ رہبری اور ہم آہنگ رہنا چاہیے۔

| مسئلہ | Co-op Translator کس طرح مدد کرتا ہے |
| --- | --- |
| ماخذ کا مواد مسلسل تبدیل ہوتا رہتا ہے | ماخذ کے ہیش اور زبان کے لحاظ سے مخصوص میٹا ڈیٹا پرانی فائلوں کی شناخت کرتے ہیں اور غیر تبدیل شدہ تراجم چھوڑ دیتے ہیں۔ |
| طویل دستاویزات ایک قابلِ اعتماد ماڈل جواب میں نہیں سما سکتیں | Markdown کو قابلِ انتظام حصوں میں تقسیم کیا جاتا ہے، اور ناکام حصوں کے لیے دوبارہ کوشش اور ازسرِنو تقسیم کی جاتی ہے۔ |
| ماڈلز Markdown کی ساخت یا منزل کے پتے بدل سکتے ہیں | ساخت کی جانچ اور پارسر پر مبنی تحفظ Markdown کے URL، کوڈ اور ساخت کو برقرار رکھتے ہیں۔ |
| لنکس کو ترجمہ شدہ ریپوزٹری کے درخت کے مطابق ہونا چاہیے | Markdown، نوٹ بکس، تصاویر اور README فائلوں کے نسبتی لنکس دوبارہ لکھے جاتے ہیں تاکہ `translations/<lang>/...`. |
| ریپوزٹری میں صرف نثری متن ہی نہیں ہوتا | ایک ہی ورک فلو Markdown، Jupyter نوٹ بکس، تصویری متن اور ریپوزٹری کی سطح کے جائزے کو سنبھال سکتا ہے۔ |

## حقیقی ریپوزٹریز میں Co-op Translator دیکھیں

Co-op Translator کو Microsoft کی اوپن سورس تعلیمی ریپوزٹریز میں استعمال کیا گیا ہے جن میں اسباق، کوڈ کی مثالیں، لنکس، نوٹ بکس اور معاون اثاثے شامل ہیں۔

| ریپوزٹری | تراجم |
| --- | --- |
| [ابتدائی افراد کے لیے AI ایجنٹس](https://github.com/microsoft/ai-agents-for-beginners) | [تراجم دیکھیں](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [ابتدائی افراد کے لیے جنریٹو AI](https://github.com/microsoft/generative-ai-for-beginners) | [تراجم دیکھیں](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [ابتدائی افراد کے لیے MCP](https://github.com/microsoft/mcp-for-beginners) | [تراجم دیکھیں](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Microsoft کی مزید کثیر لسانی تعلیمی ریپوزٹریز دیکھیں</summary>

- [ابتدائی افراد کے لیے LangChain4j](https://github.com/microsoft/LangChain4j-for-Beginners)
- [ابتدائی افراد کے لیے AZD](https://github.com/microsoft/AZD-for-beginners)
- [ابتدائی افراد کے لیے Edge AI](https://github.com/microsoft/edgeai-for-beginners)
- [صفر سے پروڈکشن تک AI ایجنٹس بنانا](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [MCP سرور اور PostgreSQL نمونہ - خوردہ فروخت کا تجزیہ](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [.NET کے ساتھ ابتدائی افراد کے لیے جنریٹو AI](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [Java کے ساتھ ابتدائی افراد کے لیے جنریٹو AI](https://github.com/microsoft/generative-ai-for-beginners-java)
- [ابتدائی افراد کے لیے مشین لرننگ](https://aka.ms/ml-beginners)
- [ابتدائی افراد کے لیے ڈیٹا سائنس](https://aka.ms/datascience-beginners)
- [ابتدائی افراد کے لیے AI](https://aka.ms/ai-beginners)
- [ابتدائی افراد کے لیے سائبر سکیورٹی](https://github.com/microsoft/Security-101)
- [ابتدائی افراد کے لیے ویب ڈیولپمنٹ](https://aka.ms/webdev-beginners)
- [ابتدائی افراد کے لیے IoT](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## آغاز کریں

Co-op Translator انسٹال کریں اور فراہم کنندہ کی اسناد ترتیب دیے بغیر کام کا پیش منظر دیکھیں:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

ترتیب دیں [Azure OpenAI، OpenAI یا Anthropic کی اسناد](./docs/configuration.md)، پھر ترجمہ اور متعین جائزہ چلائیں:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

پہلی بار چلانے کے لیے، شروع کریں [اپنا ورک فلو منتخب کریں](./docs/workflows.md)۔ یہ مقامی ترجمے، Python آٹومیشن، GitHub Actions، کنٹینرز اور ایجنٹ یا ایڈیٹر کے انٹیگریشن کا موازنہ کرتا ہے۔

حسبِ ضرورت ترجمہ فولڈر والی دستاویزی سائٹس کے لیے، استعمال کریں
`translate -r docs --translations-dir i18n -l "ko" -md` میں لکھنے کے لیے
`docs/i18n/ko/`۔ دیکھیں [CLI حوالہ](./docs/cli.md#common-examples) راستوں کے قواعد کے لیے۔

متن کے بڑے بیچز کے لیے، استعمال کریں `translate -l "ko ja" -md --concurrency 4` فائل/زبان کے تراجم ایک ساتھ پراسیس کرنے کے لیے، زیادہ سے زیادہ چار۔ طے شدہ تعداد ایک ہے۔ دیکھیں [متن کی ہم وقتی پراسیسنگ](./docs/cli.md#text-concurrency) دائرۂ کار اور استعمال کے لیے۔

کیا آپ پہلے ترجمے کی پل ریکویسٹ چاہتے ہیں؟ اس پر عمل کریں [آپ کی پہلی README ترجمے کی PR](./docs/github-actions.md#your-first-readme-translation-pr): ایک زبان منتخب کریں، کام کا پیش منظر دیکھیں، پھر ضم کرنے سے پہلے README کا ترجمہ بنائیں اور اس کا جائزہ لیں۔ تصویری سروس ترتیب دینے کی ضرورت نہیں۔

## یہ کیسے کام کرتا ہے

1. **منصوبہ بندی:** ریپوزٹری اسکین کرتا ہے، زبان کے کوڈ معیاری بناتا ہے، اور نئے یا پرانے ماخذ مواد کی شناخت کرتا ہے۔
2. **ترجمہ:** ترتیب دیے گئے فراہم کنندگان کے ذریعے Markdown، نوٹ بک کے سیلز اور تصویری متن پر کارروائی کرتا ہے۔ MCP ہوسٹ ایجنٹس Markdown اور نوٹ بک کے حصوں کا ترجمہ کر سکتے ہیں۔
3. **ساخت برقرار رکھنا:** کوڈ اور URL کی منزلوں کو محفوظ کرتا ہے، پھر ترجمہ شدہ ریپوزٹری کے درخت کے مطابق نسبتی راستے دوبارہ لکھتا ہے۔
4. **ریکارڈ رکھنا اور جائزہ لینا:** زبان کے لحاظ سے مخصوص میٹا ڈیٹا محفوظ کرتا ہے تاکہ بعد کی باریاں غیر تبدیل شدہ فائلیں چھوڑ سکیں اور گم شدہ، پرانی یا ساخت کے لحاظ سے نامکمل تراجم کی اطلاع دے سکیں۔

ترجمہ شدہ مواد ریپوزٹری میں رہتا ہے، جہاں اس کا جائزہ لیا، ورژن بنایا اور ماخذ کے ساتھ اپ ڈیٹ کیا جا سکتا ہے۔

ماخذ فائلیں اور نوٹ بک کے سیلز اب SHA-256 استعمال کرتے ہیں۔ اپ گریڈ کے وقت، پرانا MD5 میٹا ڈیٹا ایک بار کے لیے تراجم کو پرانا قرار دیتا ہے۔ بامعاوضہ ترجمے کا بیچ چلانے سے پہلے متاثرہ فائلوں کا پیش منظر دیکھیں `translate -l "ko" -md --dry-run` ۔

زبان کے لحاظ سے مخصوص میٹا ڈیٹا ترجمے کی تازگی کا ریکارڈ رکھتا ہے؛ مزید پڑھیں [تراجم کو ورژن شدہ سافٹ ویئر اثاثوں کے طور پر منظم کرنے کے بارے میں](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## اپنا انٹرفیس منتخب کریں

| انٹرفیس | بہترین استعمال | رہنما |
| --- | --- | --- |
| CLI | مقامی ریپوزٹری کا کام اور اسکرپٹس | [CLI حوالہ](./docs/cli.md) |
| Python API | ایپلیکیشنز اور حسبِ ضرورت آٹومیشن | [Python API](./docs/api.md) |
| MCP سرور | ایجنٹ اور ایڈیٹر کے ورک فلو، بشمول ہوسٹ ایجنٹ کے ذریعے Markdown اور نوٹ بک کے حصوں کا ترجمہ | [MCP سرور](./docs/mcp.md) |
| GitHub Actions | CI میں ریپوزٹری کا ترجمہ | [GitHub Actions](./docs/github-actions.md) |
| کنٹینر | الگ تھلگ یا دہرائے جا سکنے والے CLI رنز | [فوری اجرا](#container) |

### کنٹینر

Bash یا Zsh کے ساتھ کنٹینر کا فوری اجرا:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

PowerShell کے ساتھ کنٹینر کا فوری اجرا:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Microsoft کی جانب سے نمایاں

- **Microsoft کی The Future of AI سیریز:** [Co-op Translator کے ذریعے عالمی اشتراک کی راہ ہموار کریں: Azure AI Foundry سے Markdown اور تصاویر کے تراجم خودکار بنائیں](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Microsoft پر کھولیں:** [Co-op Translator کے ذریعے کثیر لسانی رسائی: Phi-3 Cookbook کا کیس اسٹڈی](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [کثیر لسانی مہارت حاصل کریں: Azure کے ساتھ Co-op Translator کو دریافت کریں](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Microsoft پر کھولیں: Co-op Translator اور Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## کیس اسٹڈیز اور انجینئرنگ کی گہری تفصیلات

### کیس اسٹڈیز

- [Co-op Translator سے Markdown اور تصاویر کے تراجم خودکار بنائیں: Phi-3 Cookbook کیس اسٹڈی](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [ایک دن سے بھی کم وقت میں ابتدائی افراد کے لیے AI اور ML کے نصاب کا ترجمہ](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### انجینئرنگ کی گہری تفصیلات

- [دستاویزات کے ترجمے پر ازسرِنو غور: تراجم کو ورژن شدہ سافٹ ویئر اثاثوں کے طور پر دیکھنا](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [AI ترجمے میں ٹوٹی ہوئی Markdown کو درست کرنا: پروڈکشن پائپ لائن کو مضبوط بنانا](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## دستاویزات

- [دستاویزات کی سائٹ](https://azure.github.io/co-op-translator/)
- [اپنا ورک فلو منتخب کریں](./docs/workflows.md)
- [ترتیب](./docs/configuration.md)
- [Azure AI کی ترتیب](./docs/azure-ai-setup.md)
- [CLI حوالہ](./docs/cli.md)
- [Python API](./docs/api.md)
- [MCP سرور](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [README زبانوں کا سانچہ](./docs/readme-languages-template.md)
- [معاون زبانیں](./docs/supported-languages.md)
- [مسائل کا ازالہ](./docs/troubleshooting.md)

### Microsoft کے لیے مخصوص رہنما

> [!NOTE]
> صرف Microsoft کی “For Beginners” ریپوزٹریز کے نگہبانوں کے لیے۔

- [“دیگر کورسز” کی فہرست کو اپ ڈیٹ کرنا](./docs/microsoft-beginners.md)

## معاون زبانیں اور کلوننگ

Co-op Translator زبان اور مقام کے 50 سے زیادہ کوڈز کی معاونت کرتا ہے۔ ترجمہ شدہ README فائلیں دیکھنے اور یہ جاننے کے لیے کہ ترجمے کے اثاثوں کے بغیر ریپوزٹری کو کیسے کلون کیا جائے، یہ حصہ کھولیں۔

<details>
<summary>معاون زبانیں اور sparse-checkout کی ہدایات دیکھیں</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[عربی](../ar/README.md) | [بنگالی](../bn/README.md) | [بلغاریائی](../bg/README.md) | [برمی (میانمار)](../my/README.md) | [چینی (آسان)](../zh-CN/README.md) | [چینی (روایتی، ہانگ کانگ)](../zh-HK/README.md) | [چینی (روایتی، مکاؤ)](../zh-MO/README.md) | [چینی (روایتی، تائیوان)](../zh-TW/README.md) | [کروشین](../hr/README.md) | [چیک](../cs/README.md) | [ڈینش](../da/README.md) | [ڈچ](../nl/README.md) | [اسٹونین](../et/README.md) | [فنش](../fi/README.md) | [فرانسیسی](../fr/README.md) | [جرمن](../de/README.md) | [یونانی](../el/README.md) | [عبرانی](../he/README.md) | [ہندی](../hi/README.md) | [ہنگیرین](../hu/README.md) | [انڈونیشیائی](../id/README.md) | [اطالوی](../it/README.md) | [جاپانی](../ja/README.md) | [کنڑ](../kn/README.md) | [خمیر](../km/README.md) | [کوریائی](../ko/README.md) | [لتھوانیائی](../lt/README.md) | [ملائی](../ms/README.md) | [ملیالم](../ml/README.md) | [مراٹھی](../mr/README.md) | [نیپالی](../ne/README.md) | [نائیجیرین پِڈجن](../pcm/README.md) | [نارویجین](../no/README.md) | [فارسی (فارسی)](../fa/README.md) | [پولش](../pl/README.md) | [پرتگالی (برازیل)](../pt-BR/README.md) | [پرتگالی (پرتگال)](../pt-PT/README.md) | [پنجابی (گرمکھی)](../pa/README.md) | [رومانیائی](../ro/README.md) | [روسی](../ru/README.md) | [سربیائی (سیریلک)](../sr/README.md) | [سلوواک](../sk/README.md) | [سلووینیائی](../sl/README.md) | [ہسپانوی](../es/README.md) | [سواحلی](../sw/README.md) | [سویڈش](../sv/README.md) | [تاگالوگ (فلپائنی)](../tl/README.md) | [تمل](../ta/README.md) | [تیلگو](../te/README.md) | [تھائی](../th/README.md) | [ترکی](../tr/README.md) | [یوکرینی](../uk/README.md) | [اردو](./README.md) | [ویتنامی](../vi/README.md)

> **مقامی طور پر کلون کرنا ترجیح دیں?**
>
> اس ریپوزٹری میں 50 سے زیادہ زبانوں کے تراجم شامل ہیں، جس سے ڈاؤن لوڈ کا حجم نمایاں طور پر بڑھ جاتا ہے۔ تراجم کے بغیر کلون کرنے کے لیے sparse checkout استعمال کریں:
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
> اس طرح آپ کو کورس مکمل کرنے کے لیے درکار ہر چیز بہت تیز ڈاؤن لوڈ کے ساتھ مل جائے گی۔
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## تعاون کرنا

کیا آپ کسی زبان سے واقف ہیں اور آپ نے ترجمے میں کوئی مسئلہ دیکھا ہے؟ [کوڈنگ کے بغیر اپنا پہلا تعاون کریں](./CONTRIBUTING.md#your-first-contribution-no-coding-required) مثال شیئر کرکے یا تجویز کردہ تصحیح کا جائزہ لے کر۔

ملاحظہ کریں [CONTRIBUTING.md](./CONTRIBUTING.md) ترقیاتی ماحول کی ترتیب، کوڈنگ کے اصول، اور پل ریکوئسٹ سے متعلق رہنمائی کے لیے۔

[![co-op-translator کے معاونین](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## ضابطۂ اخلاق

اس منصوبے نے [Microsoft کے اوپن سورس ضابطۂ اخلاق](https://opensource.microsoft.com/codeofconduct/).
اختیار کیا ہے۔ مزید معلومات کے لیے، ملاحظہ کریں [ضابطۂ اخلاق سے متعلق اکثر پوچھے گئے سوالات](https://opensource.microsoft.com/codeofconduct/faq/) یا رابطہ کریں [opencode@microsoft.com](mailto:opencode@microsoft.com) مزید سوالات یا تبصروں کے لیے۔

## ذمہ دارانہ AI

Microsoft ہمارے صارفین کو اپنی AI مصنوعات ذمہ داری کے ساتھ استعمال کرنے میں مدد دینے، اپنے تجربات کا اشتراک کرنے، اور Transparency Notes اور Impact Assessments جیسے ٹولز کے ذریعے اعتماد پر مبنی شراکتیں قائم کرنے کے لیے پُرعزم ہے۔ ان میں سے بہت سے وسائل یہاں دستیاب ہیں: [https://aka.ms/RAI](https://aka.ms/RAI).
ذمہ دارانہ AI کے لیے Microsoft کا طریقۂ کار ہمارے AI اصولوں پر مبنی ہے: انصاف پسندی، قابلِ اعتماد ہونا اور حفاظت، رازداری اور سکیورٹی، شمولیت، شفافیت، اور جواب دہی۔

بڑے پیمانے کے قدرتی زبان، تصویر اور تقریر کے ماڈل—جیسے اس نمونے میں استعمال ہونے والے ماڈل—ممکنہ طور پر غیر منصفانہ، ناقابلِ اعتماد یا توہین آمیز انداز میں کام کر سکتے ہیں، جس سے نقصان پہنچ سکتا ہے۔ براہِ کرم ملاحظہ کریں [Azure OpenAI سروس کا شفافیت سے متعلق نوٹ](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) تاکہ آپ خطرات اور حدود سے آگاہ رہیں۔

ان خطرات کو کم کرنے کا تجویز کردہ طریقہ یہ ہے کہ اپنے آرکیٹیکچر میں ایک حفاظتی نظام شامل کریں جو نقصان دہ رویے کا پتا لگا سکے اور اسے روک سکے۔ [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) ایپلی کیشنز اور سروسز میں صارفین کے تیار کردہ اور AI کے تیار کردہ نقصان دہ مواد کا پتا لگانے کے لیے تحفظ کی ایک آزاد تہہ فراہم کرتا ہے۔ Azure AI Content Safety میں متن اور تصاویر کے APIs شامل ہیں جن کی مدد سے نقصان دہ مواد کا پتا لگایا جا سکتا ہے۔ ہمارے پاس ایک انٹرایکٹو Content Safety Studio بھی ہے، جہاں آپ مختلف طریقوں میں نقصان دہ مواد کی شناخت کے لیے نمونہ کوڈ دیکھ، دریافت اور آزما سکتے ہیں۔ درج ذیل [فوری شروعات کی دستاویزات](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) آپ کو سروس پر درخواستیں بھیجنے کے مراحل سے رہنمائی فراہم کرتی ہیں۔

ایک اور پہلو جسے مدِنظر رکھنا چاہیے وہ ایپلی کیشن کی مجموعی کارکردگی ہے۔ کثیر الوسائطی اور متعدد ماڈلز والی ایپلی کیشنز میں، کارکردگی سے ہماری مراد یہ ہے کہ نظام آپ کی اور آپ کے صارفین کی توقعات کے مطابق کام کرے، اور اس میں نقصان دہ نتائج پیدا نہ کرنا بھی شامل ہے۔ اپنی مجموعی ایپلی کیشن کی کارکردگی کا جائزہ لینے کے لیے یہ اہم ہے کہ آپ استعمال کریں [نتائج کے معیار، خطرے اور حفاظت کے پیمانے](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

آپ اپنے ترقیاتی ماحول میں اپنی AI ایپلی کیشن کا جائزہ لے سکتے ہیں، اس کے لیے استعمال کریں [prompt flow SDK](https://microsoft.github.io/promptflow/index.html)۔ ٹیسٹ ڈیٹاسیٹ یا ہدف کی بنیاد پر، آپ کی جنریٹو AI ایپلی کیشن کے نتائج کو پہلے سے موجود یا آپ کے منتخب کردہ کسٹم ایویلیویٹرز کے ذریعے مقداری طور پر ناپا جاتا ہے۔ اپنے نظام کا جائزہ لینے کے لیے prompt flow SDK استعمال کرنا شروع کرنے کی خاطر، آپ اس پر عمل کر سکتے ہیں: [فوری شروعات کی گائیڈ](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk)۔ جائزے کا عمل مکمل ہونے کے بعد، آپ [Azure AI Studio میں نتائج کو بصری شکل میں دیکھ سکتے ہیں](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## ٹریڈ مارکس

اس منصوبے میں دیگر منصوبوں، مصنوعات یا خدمات کے ٹریڈ مارکس یا لوگو شامل ہو سکتے ہیں۔ Microsoft کے ٹریڈ مارکس یا لوگو کا مجاز استعمال
کے تابع ہے اور اس پر عمل کرنا ضروری ہے
[Microsoft کے ٹریڈ مارک اور برانڈ کے رہنما اصول](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
اس منصوبے کے تبدیل شدہ ورژنز میں Microsoft کے ٹریڈ مارکس یا لوگوز کا استعمال ایسی الجھن پیدا نہیں کرنا چاہیے اور نہ ہی یہ تاثر دینا چاہیے کہ Microsoft اس منصوبے کی سرپرستی کرتا ہے۔
فریقِ ثالث کے ٹریڈ مارکس یا لوگوز کا ہر استعمال متعلقہ فریقِ ثالث کی پالیسیوں کے تابع ہے۔

## مدد حاصل کرنا

منصوبے سے متعلق مسائل کے لیے، ایک [GitHub مسئلہ](https://github.com/Azure/co-op-translator/issues)کھولیں۔ AI ایپلی کیشنز بنانے کے بارے میں سوالات کے لیے، Microsoft Foundry کے کمیونٹی چینلز استعمال کریں:

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Microsoft Foundry Developer Forum](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)
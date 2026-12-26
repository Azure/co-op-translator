# Co-op Translator

مستندات چندزبانهٔ GitHub را همگام با تغییرات منبع خود به‌روز نگه دارید.

Co-op Translator تغییرات محتوای منبع را شناسایی می‌کند، ترجمه‌های قدیمی را به‌روز می‌کند و پیوندها و ساختار Markdown، نوت‌بوک‌های Jupyter و تصاویر را حفظ می‌کند.

**استفاده از یک عامل هوش مصنوعی?** مهارت [Co-op Translator](./docs/agents.md) را نصب کنید تا مستندات مخزن را ترجمه کنید، فایل‌های تغییرکرده را همگام‌سازی کنید و نتایج را بازبینی کنید. وقتی چندین زبان، اسناد پیوندشده یا به‌روزرسانی‌های مکرر به گردش‌کاری تکرارپذیر نیاز دارند، از آن استفاده کنید.

ترجمهٔ Markdown و نوت‌بوک‌ها با **Azure OpenAI، OpenAI یا Anthropic**. ترجمهٔ تصویر به‌طور پیش‌فرض از **GPT-6.1 Terra در Azure OpenAI**. استفاده می‌کند. متن را در یک درخواست می‌خواند و ترجمه می‌کند، سپس رندرکنندهٔ موجود آن را روی تصویر اصلی قرار می‌دهد. [Terra را پیکربندی کنید یا Document Intelligence Read را انتخاب کنید](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

اگر اعتبارنامه‌های Document Intelligence پیکربندی شده باشند، پاسخ نامعتبر تصویر از Azure OpenAI برای همان تصویر و زبان، با استفاده از OCR و ترجمهٔ متن جداگانه، دوباره تلاش می‌شود.

> [!WARNING]
> **ارتقا از نسخهٔ 0.24.x** — وقتی هیچ ارائه‌دهندهٔ تصویری انتخاب نشده باشد، اجرای ترجمهٔ تصویر اکنون کل تصویر را به Azure OpenAI می‌فرستد. پیش از ارتقا، استقرار Terra خود را پیکربندی کنید یا تنظیم کنید `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` برای OCR جداگانه. `azure_computer_vision` برای حفظ موقت ارائه‌دهندهٔ قبلی، آن را صریحاً تنظیم کنید. مایکروسافت [Image Analysis 4.0 را در ۲۵ سپتامبر ۲۰۲۸ بازنشسته می‌کند](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). اجرای متن‌محور تحت‌تأثیر قرار نمی‌گیرد.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![بستهٔ Python](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![کانتینر: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![مجوز: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![دانلودهای ماهانه](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[شروع کنید](#get-started)** · **[مخازن واقعی را ببینید](#see-co-op-translator-in-real-repositories)** · **[مستندات را بخوانید](https://azure.github.io/co-op-translator/)**

## نتیجه را ببینید، سپس آن را امتحان کنید

Co-op Translator را در حال استفاده در **عامل‌های هوش مصنوعی برای مبتدیان**: بخش یکسانی از README را به انگلیسی و کره‌ای ببینید.

| انگلیسی | کره‌ای |
| --- | --- |
| [![README انگلیسی: شروع به کار](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![README کره‌ای: شروع به کار](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[منبع انگلیسی](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [ترجمهٔ کره‌ای](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[نمونهٔ ترجمهٔ کوچک را امتحان کنید](./docs/first-translation.md)**: دو فایل Markdown را بدون اعتبارنامه پیش‌نمایش کنید، آن‌ها را ترجمه کنید، منبع را ویرایش کنید و تفاوت‌های ترجمه و نتایج بازبینی را بررسی کنید.

رابط خط فرمان فایل‌های تغییرکرده را به‌روزرسانی می‌کند و از ترجمهٔ فایل‌های تغییرنکرده صرف‌نظر می‌کند.

**ویرایش دستی ترجمه‌ها?** وقتی منبع تغییر می‌کند، رابط خط فرمان و گردش‌کارهای Actions به‌طور پیش‌فرض کل فایلِ متأثر را دوباره ترجمه می‌کنند و ممکن است عبارت‌بندی شما را بازنویسی کنند. هر به‌روزرسانی را پیش از ادغام بازبینی کنید. حفظ ویرایش‌های انسانیِ تأییدشده در سطح بلوک Markdown به یک ارائه‌دهندهٔ اختیاریِ [وضعیت ترجمه برای Python API](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

نیاز دارد. یکپارچه‌سازی‌های Python می‌توانند یک [استقرار Azure جداگانه برای بازیابی Markdown](./docs/api.md#configure-markdown-recovery-models).

## چرا Co-op Translator؟

ترجمه با بازگرداندن متن از سوی یک مدل به پایان نمی‌رسد. مستندات در مقیاس مخزن باید پس از هر تغییر منبع، کامل، پیمایش‌پذیر و همگام باقی بمانند.

| مشکل | روش کمک Co-op Translator |
| --- | --- |
| محتوای منبع پیوسته تغییر می‌کند | هش‌های منبع و فرادادهٔ مختص هر زبان، فایل‌های قدیمی را شناسایی می‌کنند و از ترجمهٔ دوبارهٔ فایل‌های تغییرنکرده جلوگیری می‌کنند. |
| اسناد طولانی در یک پاسخ قابل‌اتکای مدل جا نمی‌شوند | Markdown به بخش‌های قابل‌مدیریت تقسیم می‌شود و برای بخش‌های ناموفق، تلاش مجدد و تقسیم دوباره انجام می‌شود. |
| مدل‌ها ممکن است ساختار Markdown یا مقصدهای پیوند را تغییر دهند | بررسی ساختار و محافظت مبتنی بر تجزیه‌گر، نشانی‌های اینترنتی، کد و ساختار Markdown را حفظ می‌کنند. |
| پیوندها باید با درخت مخزن ترجمه‌شده هماهنگ باشند | پیوندهای نسبی Markdown، نوت‌بوک‌ها، تصاویر و فایل‌های README متناسب با `translations/<lang>/...`. |
| یک مخزن فقط شامل متن نیست | یک گردش‌کار می‌تواند Markdown، نوت‌بوک‌های Jupyter، متن تصاویر و بازبینی در سطح مخزن را مدیریت کند. |

## Co-op Translator را در مخازن واقعی ببینید

از Co-op Translator در مخازن آموزشی متن‌باز مایکروسافت استفاده شده است؛ این مخازن درس‌ها، نمونه‌کدها، پیوندها، نوت‌بوک‌ها و دارایی‌های پشتیبان را در بر می‌گیرند.

| مخزن | ترجمه‌ها |
| --- | --- |
| [عامل‌های هوش مصنوعی برای مبتدیان](https://github.com/microsoft/ai-agents-for-beginners) | [مرور ترجمه‌ها](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [هوش مصنوعی مولد برای مبتدیان](https://github.com/microsoft/generative-ai-for-beginners) | [مرور ترجمه‌ها](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP برای مبتدیان](https://github.com/microsoft/mcp-for-beginners) | [مرور ترجمه‌ها](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>مخازن آموزشی چندزبانهٔ بیشتر مایکروسافت را کاوش کنید</summary>

- [LangChain4j برای مبتدیان](https://github.com/microsoft/LangChain4j-for-Beginners)
- [AZD برای مبتدیان](https://github.com/microsoft/AZD-for-beginners)
- [هوش مصنوعی لبه‌ای برای مبتدیان](https://github.com/microsoft/edgeai-for-beginners)
- [ساخت عامل‌های هوش مصنوعی از صفر تا محیط عملیاتی](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [نمونهٔ سرور MCP و PostgreSQL - تحلیل فروش خرده‌فروشی](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [هوش مصنوعی مولد برای مبتدیان با .NET](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [هوش مصنوعی مولد برای مبتدیان با Java](https://github.com/microsoft/generative-ai-for-beginners-java)
- [یادگیری ماشین برای مبتدیان](https://aka.ms/ml-beginners)
- [علم داده برای مبتدیان](https://aka.ms/datascience-beginners)
- [هوش مصنوعی برای مبتدیان](https://aka.ms/ai-beginners)
- [امنیت سایبری برای مبتدیان](https://github.com/microsoft/Security-101)
- [توسعهٔ وب برای مبتدیان](https://aka.ms/webdev-beginners)
- [اینترنت اشیا برای مبتدیان](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## شروع کنید

Co-op Translator را نصب کنید و بدون پیکربندی اعتبارنامه‌های ارائه‌دهنده، پیش‌نمایش کار را ببینید:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

اعتبارنامه‌های [Azure OpenAI، OpenAI یا Anthropic](./docs/configuration.md)را پیکربندی کنید، سپس ترجمه و بازبینی قطعی را اجرا کنید:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

برای اولین اجرا، ابتدا [گردش‌کار خود را انتخاب کنید](./docs/workflows.md). این گزینه ترجمهٔ محلی، خودکارسازی Python، GitHub Actions، کانتینرها و یکپارچه‌سازی عامل یا ویرایشگر را با هم مقایسه می‌کند.

برای وب‌سایت‌های مستنداتی که پوشهٔ ترجمهٔ سفارشی دارند، از
`translate -r docs --translations-dir i18n -l "ko" -md` برای نوشتن در
`docs/i18n/ko/`استفاده کنید. برای آشنایی با قواعد مسیر، به [مرجع رابط خط فرمان](./docs/cli.md#common-examples) مراجعه کنید.

برای دسته‌های بزرگ‌تر متن، از `translate -l "ko ja" -md --concurrency 4` برای پردازش هم‌زمان حداکثر چهار ترجمهٔ فایل/به زبان استفاده کنید. مقدار پیش‌فرض یک است. برای آشنایی با [هم‌زمانی متن](./docs/cli.md#text-concurrency) و نحوهٔ استفاده، مراجعه کنید.

می‌خواهید ابتدا یک درخواست ادغام ترجمه دریافت کنید؟ راهنمای [اولین درخواست ادغام ترجمهٔ README شما](./docs/github-actions.md#your-first-readme-translation-pr)را دنبال کنید: یک زبان را انتخاب کنید، پیش‌نمایش را ببینید، سپس پیش از ادغام، ترجمهٔ README را ایجاد و بازبینی کنید. نیازی به راه‌اندازی سرویس تصویر نیست.

## نحوهٔ کار

1. **برنامه‌ریزی:** مخزن را اسکن کنید، کدهای زبان را یکدست کنید و محتوای منبع جدید یا قدیمی را شناسایی کنید.
2. **ترجمه:** Markdown، سلول‌های نوت‌بوک و متن تصاویر را با ارائه‌دهندگان پیکربندی‌شده پردازش کنید. عامل‌های میزبان MCP می‌توانند Markdown و بخش‌های نوت‌بوک را ترجمه کنند.
3. **حفظ ساختار:** از کد و مقصدهای نشانی‌های اینترنتی محافظت کنید، سپس مسیرهای نسبی را با درخت مخزن ترجمه‌شده هماهنگ کنید.
4. **پیگیری و بازبینی:** فرادادهٔ مختص زبان را ذخیره کنید تا اجراهای بعدی بتوانند از فایل‌های تغییرنکرده صرف‌نظر کنند و ترجمه‌های گمشده، قدیمی یا از نظر ساختاری ناقص را گزارش دهند.

محتوای ترجمه‌شده در مخزن باقی می‌ماند و می‌توان آن را بازبینی، نسخه‌بندی و همراه با منبع به‌روزرسانی کرد.

فایل‌های منبع و سلول‌های نوت‌بوک اکنون از SHA-256 استفاده می‌کنند. هنگام ارتقا، فرادادهٔ قدیمی MD5 یک‌بار ترجمه‌ها را قدیمی علامت‌گذاری می‌کند. پیش از اجرای دسته‌ایِ پولیِ ترجمه، فایل‌های متأثر را با `translate -l "ko" -md --dry-run` پیش‌نمایش کنید.

فرادادهٔ مختص زبان، تازگی ترجمه را پیگیری می‌کند؛ دربارهٔ [مدیریت ترجمه‌ها به‌عنوان اقلام نرم‌افزاری نسخه‌بندی‌شده](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## بیشتر بخوانید.

| رابط خود را انتخاب کنید | رابط | مناسب برای |
| --- | --- | --- |
| راهنما | رابط خط فرمان | [کار با مخزن محلی و اسکریپت‌ها](./docs/cli.md) |
| مرجع رابط خط فرمان | Python API | [برنامه‌ها و خودکارسازی سفارشی](./docs/api.md) |
| Python API | سرور MCP | [گردش‌کارهای عامل و ویرایشگر، از جمله ترجمهٔ Markdown و بخش‌های نوت‌بوک توسط عامل میزبان](./docs/mcp.md) |
| سرور MCP | GitHub Actions | [ترجمهٔ مخزن در CI](./docs/github-actions.md) |
| GitHub Actions | کانتینر | [اجرای رابط خط فرمانِ ایزوله یا تکرارپذیر](#container) |

### اجرای سریع

کانتینر

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

اجرای سریع کانتینر با Bash یا Zsh:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## اجرای سریع کانتینر با PowerShell:

- **معرفی‌شده از سوی مایکروسافت:** [مجموعهٔ «آیندهٔ هوش مصنوعی» مایکروسافت](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **همکاری جهانی را با Co-op Translator ممکن کنید: ترجمهٔ Markdown و تصاویر را با Azure AI Foundry خودکار کنید:** [در مایکروسافت ببینید](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **دسترس‌پذیری چندزبانه را با Co-op Translator گسترش دهید: مطالعهٔ موردی Phi-3 Cookbook:** [Microsoft Reactor](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![گشودن افق تسلط چندزبانه: آشنایی با Co-op Translator و Azure](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## در مایکروسافت ببینید: Co-op Translator و Phi-3 Cookbook

### مطالعات موردی و بررسی‌های عمیق مهندسی

- [مطالعات موردی](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [خودکارسازی ترجمهٔ Markdown و تصاویر با Co-op Translator: مطالعهٔ موردی Phi-3 Cookbook](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### ترجمهٔ برنامه‌های درسی هوش مصنوعی و یادگیری ماشین برای مبتدیان در کمتر از یک روز

- [بررسی‌های عمیق مهندسی](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [بازاندیشی در ترجمهٔ مستندات: در نظر گرفتن ترجمه‌ها به‌عنوان دارایی‌های نرم‌افزاری نسخه‌بندی‌شده](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## رفع Markdown خراب در ترجمهٔ هوش مصنوعی: مقاوم‌سازی یک خط لولهٔ عملیاتی

- [مستندات](https://azure.github.io/co-op-translator/)
- [وب‌سایت مستندات](./docs/workflows.md)
- [گردش‌کار خود را انتخاب کنید](./docs/configuration.md)
- [پیکربندی](./docs/azure-ai-setup.md)
- [راه‌اندازی Azure AI](./docs/cli.md)
- [مرجع رابط خط فرمان](./docs/api.md)
- [Python API](./docs/mcp.md)
- [سرور MCP](./docs/github-actions.md)
- [GitHub Actions](./docs/readme-languages-template.md)
- [الگوی زبان‌های README](./docs/supported-languages.md)
- [زبان‌های پشتیبانی‌شده](./docs/troubleshooting.md)

### عیب‌یابی

> [!NOTE]
> راهنمای ویژهٔ مایکروسافت

- [فقط برای نگه‌دارندگان مخازن «For Beginners» مایکروسافت.](./docs/microsoft-beginners.md)

## به‌روزرسانی فهرست «دوره‌های دیگر»

زبان‌های پشتیبانی‌شده و کلون‌کردن

<details>
<summary>Co-op Translator از بیش از ۵۰ کد زبان و منطقه پشتیبانی می‌کند. این بخش را باز کنید تا فایل‌های README ترجمه‌شده را مرور کنید و ببینید چگونه مخزن را بدون دارایی‌های ترجمه کلون کنید.</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[عربی](../ar/README.md) | [بنگالی](../bn/README.md) | [بلغاری](../bg/README.md) | [برمه‌ای (میانمار)](../my/README.md) | [چینی (ساده‌شده)](../zh-CN/README.md) | [چینی (سنتی، هنگ‌کنگ)](../zh-HK/README.md) | [چینی (سنتی، ماکائو)](../zh-MO/README.md) | [چینی (سنتی، تایوان)](../zh-TW/README.md) | [کرواتی](../hr/README.md) | [چکی](../cs/README.md) | [دانمارکی](../da/README.md) | [هلندی](../nl/README.md) | [استونیایی](../et/README.md) | [فنلاندی](../fi/README.md) | [فرانسوی](../fr/README.md) | [آلمانی](../de/README.md) | [یونانی](../el/README.md) | [عبری](../he/README.md) | [هندی](../hi/README.md) | [مجاری](../hu/README.md) | [اندونزیایی](../id/README.md) | [ایتالیایی](../it/README.md) | [ژاپنی](../ja/README.md) | [کانادا](../kn/README.md) | [خمری](../km/README.md) | [کره‌ای](../ko/README.md) | [لیتوانیایی](../lt/README.md) | [مالایی](../ms/README.md) | [مالایالم](../ml/README.md) | [مراتی](../mr/README.md) | [نپالی](../ne/README.md) | [پیجین نیجریه‌ای](../pcm/README.md) | [نروژی](../no/README.md) | [فارسی (فارسی)](./README.md) | [لهستانی](../pl/README.md) | [پرتغالی (برزیل)](../pt-BR/README.md) | [پرتغالی (پرتغال)](../pt-PT/README.md) | [پنجابی (گورموخی)](../pa/README.md) | [رومانیایی](../ro/README.md) | [روسی](../ru/README.md) | [صربی (سیریلیک)](../sr/README.md) | [اسلواکی](../sk/README.md) | [اسلوونیایی](../sl/README.md) | [اسپانیایی](../es/README.md) | [سواحیلی](../sw/README.md) | [سوئدی](../sv/README.md) | [تاگالوگ (فیلیپینی)](../tl/README.md) | [تامیلی](../ta/README.md) | [تلوگو](../te/README.md) | [تایلندی](../th/README.md) | [ترکی](../tr/README.md) | [اوکراینی](../uk/README.md) | [اردو](../ur/README.md) | [ویتنامی](../vi/README.md)

> **ترجیح می‌دهید مخزن را به‌صورت محلی کلون کنید؟?**
>
> این مخزن شامل ترجمه‌هایی به بیش از ۵۰ زبان است که حجم دانلود را به‌طور چشمگیری افزایش می‌دهد. برای کلون‌کردن مخزن بدون ترجمه‌ها، از دریافت گزینشی استفاده کنید:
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
> با این کار، همه‌چیزی را که برای گذراندن دوره نیاز دارید، با دانلودی بسیار سریع‌تر دریافت می‌کنید.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## مشارکت

به زبانی آشنایید و متوجه مشکلی در ترجمه شده‌اید؟ [اولین مشارکت خود را بدون کدنویسی انجام دهید](./CONTRIBUTING.md#your-first-contribution-no-coding-required) و با به‌اشتراک‌گذاشتن یک نمونه یا بررسی اصلاح پیشنهادی کمک کنید.

برای [CONTRIBUTING.md](./CONTRIBUTING.md) به راهنمای راه‌اندازی محیط توسعه، شیوه‌نامه کدنویسی و دستورالعمل‌های درخواست ادغام مراجعه کنید.

[![مشارکت‌کنندگان co-op-translator](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## آیین‌نامه رفتار

این پروژه از [آیین‌نامه رفتار منبع‌باز مایکروسافت](https://opensource.microsoft.com/codeofconduct/).
پیروی می‌کند. برای اطلاعات بیشتر، [پرسش‌های متداول آیین‌نامه رفتار](https://opensource.microsoft.com/codeofconduct/faq/) را ببینید یا با نشانی [opencode@microsoft.com](mailto:opencode@microsoft.com) برای طرح پرسش‌ها یا دیدگاه‌های بیشتر تماس بگیرید.

## هوش مصنوعی مسئولانه

مایکروسافت متعهد است به مشتریان کمک کند از محصولات هوش مصنوعی ما به‌شکلی مسئولانه استفاده کنند، آموخته‌های خود را به اشتراک بگذارد و از طریق ابزارهایی مانند یادداشت‌های شفافیت و ارزیابی‌های اثرگذاری، مشارکت‌هایی مبتنی بر اعتماد ایجاد کند. بسیاری از این منابع را می‌توان در [https://aka.ms/RAI](https://aka.ms/RAI).
رویکرد مایکروسافت به هوش مصنوعی مسئولانه بر اصول هوش مصنوعی ما استوار است: انصاف، قابلیت اطمینان و ایمنی، حریم خصوصی و امنیت، فراگیری، شفافیت و پاسخ‌گویی.

مدل‌های بزرگ‌مقیاس زبان طبیعی، تصویر و گفتار—مانند مدل‌هایی که در این نمونه استفاده شده‌اند—ممکن است به شیوه‌هایی ناعادلانه، غیرقابل‌اعتماد یا توهین‌آمیز عمل کنند و در نتیجه آسیب‌هایی به بار آورند. لطفاً [یادداشت شفافیت سرویس Azure OpenAI](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) را مطالعه کنید تا از خطرها و محدودیت‌ها آگاه شوید.

روش پیشنهادی برای کاهش این خطرها، گنجاندن یک سامانه ایمنی در معماری شماست که بتواند رفتار زیان‌بار را شناسایی و از آن جلوگیری کند. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) لایه‌ای مستقل از محافظت فراهم می‌کند که می‌تواند محتوای زیان‌بارِ تولیدشده توسط کاربران و هوش مصنوعی را در برنامه‌ها و سرویس‌ها شناسایی کند. Azure AI Content Safety شامل APIهای متنی و تصویری است که امکان شناسایی محتوای زیان‌بار را فراهم می‌کنند. همچنین یک استودیوی تعاملی Content Safety داریم که به شما امکان می‌دهد کد نمونه‌ای را برای شناسایی محتوای زیان‌بار در حالت‌های مختلف مشاهده، بررسی و آزمایش کنید. مستندات زیر [راهنمای شروع سریع](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) نحوه ارسال درخواست به این سرویس را به شما آموزش می‌دهد.

جنبه دیگری که باید در نظر گرفت، عملکرد کلی برنامه است. در برنامه‌های چندوجهی و چندمدلی، عملکرد را به این معنا می‌گیریم که سیستم مطابق انتظار شما و کاربرانتان کار کند؛ از جمله اینکه خروجی‌های زیان‌بار تولید نکند. ارزیابی عملکرد کلی برنامه با استفاده از [معیارهای کیفیت تولید و خطر و ایمنی](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

می‌توانید برنامه هوش مصنوعی خود را در محیط توسعه‌تان با استفاده از [SDK مربوط به prompt flow](https://microsoft.github.io/promptflow/index.html)ارزیابی کنید. با استفاده از یک مجموعه‌داده آزمایشی یا یک هدف، خروجی‌های برنامه هوش مصنوعی مولد شما به‌صورت کمّی و با ارزیاب‌های داخلی یا ارزیاب‌های سفارشی دلخواهتان سنجیده می‌شوند. برای شروع ارزیابی سیستم با SDK مربوط به prompt flow، می‌توانید از [راهنمای شروع سریع](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk)پیروی کنید. پس از اجرای ارزیابی، می‌توانید [نتایج را در Azure AI Studio بصری‌سازی کنید](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## علائم تجاری

این پروژه ممکن است شامل علائم تجاری یا نشان‌های مربوط به پروژه‌ها، محصولات یا خدمات باشد. استفاده مجاز از علائم تجاری یا نشان‌های مایکروسافت
مشمول
[دستورالعمل‌های علائم تجاری و برند مایکروسافت](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
است و باید از آن‌ها پیروی کند. استفاده از علائم تجاری یا نشان‌های مایکروسافت در نسخه‌های تغییریافته این پروژه نباید موجب سردرگمی شود یا چنین القا کند که مایکروسافت حامی آن است.
هرگونه استفاده از علائم تجاری یا نشان‌های اشخاص ثالث تابع سیاست‌های همان اشخاص ثالث است.

## دریافت راهنمایی

برای طرح مشکلات مربوط به پروژه، یک [مسئله در GitHub](https://github.com/Azure/co-op-translator/issues)باز کنید. برای پرسش درباره ساخت برنامه‌های هوش مصنوعی، از کانال‌های انجمن Microsoft Foundry استفاده کنید:

[![Discord مربوط به Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![انجمن توسعه‌دهندگان Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)
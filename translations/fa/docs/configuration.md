# پیکربندی

Co-op Translator به یک ارائه‌دهندهٔ مدل زبانی نیاز دارد. ترجمهٔ تصویر همچنین به یک [ارائه‌دهندهٔ تصویر](#azure-ai-vision).

پیکربندی از متغیرهای محیطی خوانده می‌شود. برای پروژه‌های محلی، آن‌ها را در یک `.env` فایل در ریشهٔ پروژه قرار دهید.

برای راه‌اندازی منبع Azure، به [راه‌اندازی Azure AI](azure-ai-setup.md).

## راه‌اندازی محیط محلی

پیش از اجرای محلی CLI، از یک محیط مجازی استفاده کنید. Co-op Translator از Python نسخه‌های 3.11 تا 3.14 پشتیبانی می‌کند.

برای استفادهٔ معمول از CLI، بستهٔ منتشرشده را در یک محیط مجازی نصب کنید:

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

### توسعهٔ مخزن

برای توسعهٔ مخزن، به‌جای آن وابستگی‌ها را از ریشهٔ پروژه نصب کنید:

```bash
poetry install
poetry run translate --help
```

پس از در دسترس قرار گرفتن CLI، یک ارائه‌دهندهٔ مدل زبانی را در `.env`.

## انتخاب ارائه‌دهنده

این ابزار به‌طور خودکار ارائه‌دهندگان را به ترتیب زیر شناسایی می‌کند:

1. Azure OpenAI
2. OpenAI
3. Anthropic

ترجمه به اطلاعات اعتبارنامهٔ ارائه‌دهنده نیاز دارد، به‌جز برای پیش‌نمایش‌هایی مانند `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`، و `run_review` عملیات نگه‌داری قطعی هستند و به اطلاعات اعتبارنامهٔ ارائه‌دهنده نیاز ندارند.

## بک‌اند کلاینت مدل

از Co-op Translator نسخهٔ 0.22.0 به بعد، Azure OpenAI، OpenAI و Anthropic به‌طور پیش‌فرض از Microsoft Agent Framework استفاده می‌کنند. برای استفادهٔ معمول نیازی به تنظیم بک‌اند نیست.

Semantic Kernel همچنان به‌طور موقت برای سازگاری در دسترس است. برای انتخاب صریح آن، این مقدار را تنظیم کنید:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

استفاده از Semantic Kernel هشدار منسوخ‌شدن صادر می‌کند. طبق برنامه، Semantic Kernel در نسخهٔ 0.23.0 به یک وابستگی اختیاری تبدیل می‌شود و در نسخهٔ 0.24.0 یکپارچه‌سازی آن حذف می‌شود؛ البته این برنامه به نتایج سازگاری و بازخورد کاربران بستگی دارد. Anthropic به `agent-framework`نیاز دارد؛ انتخاب صریح `semantic-kernel` به‌همراه Anthropic با خطای پیکربندی مواجه می‌شود. مقادیر نامعتبر هنگام مقداردهی اولیهٔ مترجمِ متکی به ارائه‌دهنده خطا می‌دهند و بی‌سروصدا به گزینهٔ دیگری برنمی‌گردند. روند انتشار را دنبال کنید و موانع را در [مشکل GitHub #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

وقتی مدل شما در Azure AI Foundry یا Azure OpenAI Service مستقر است، از Azure OpenAI استفاده کنید.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

پیش از آغاز ترجمه، بررسی اتصال از نقطهٔ پایانی، کلید API، نسخهٔ API و نام استقرار استفاده می‌کند.

## OpenAI

وقتی مستقیماً با API اوپن‌ای‌آی تماس می‌گیرید، از OpenAI استفاده کنید.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` لازم است، زیرا مترجم برای فراخوانی‌های API به یک مدل چت صریح نیاز دارد.

بدون مقدار بگذارید `OPENAI_ORG_ID` و `OPENAI_BASE_URL` را برای پیکربندی پیش‌فرض تنظیم نکنید. فقط در صورتی شناسهٔ سازمان را اضافه کنید که حساب شما به آن نیاز داشته باشد؛ نشانی پایه را نیز فقط هنگام استفاده از یک نقطهٔ پایانی سفارشی اضافه کنید. مقادیر جای‌نگهدار را برای تنظیمات اختیاری کپی نکنید.

## Anthropic Claude

وقتی مستقیماً با API کلود تماس می‌گیرید، از Anthropic استفاده کنید. یک [کلید API مربوط به Anthropic](https://platform.claude.com/docs/en/get-started) ایجاد کنید و یک [شناسهٔ مدل Claude](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` و `ANTHROPIC_MODEL` لازم هستند. نیازی نیست `CO_OP_TRANSLATOR_MODEL_CLIENT`را تنظیم کنید؛ Agent Framework بک‌اند پیش‌فرض است.

بدون مقدار بگذارید `ANTHROPIC_BASE_URL` را برای API آنتروپیک تنظیم نکنید. فقط هنگام استفاده از یک نقطهٔ پایانی سفارشی آن را تنظیم کنید.

`ANTHROPIC_MAX_TOKENS` به‌طور پیش‌فرض روی `8192`تنظیم می‌شود و برای اسکریپت‌های فشرده از نظر توکن، مانند Meitei Mayek، فضای کافی باقی می‌گذارد. اگر سقف خروجی مدل یا نقطهٔ پایانی سازگار با Anthropic کمتر از این مقدار است، آن را کاهش دهید.

## Azure AI Vision

ترجمهٔ تصویر به‌طور پیش‌فرض از [GPT-6.1 Terra در Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai)استفاده می‌کند. این قابلیت از استقرار چت Terra استفاده می‌کند؛ یا اگر مدل متنی دیگری دارید، از استقراری با نام `gpt-6.1-terra`استفاده می‌کند. برای استقرار سفارشی، `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` را تنظیم کنید. کلیدهای جداگانهٔ OCR پیش‌فرض را تغییر نمی‌دهند.

برای OCR جداگانه، Document Intelligence Read را در کنار ارائه‌دهندهٔ متنی موجود خود پیکربندی کنید (Azure OpenAI، OpenAI یا Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

ارائه‌دهندهٔ قدیمی به `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`نیاز دارد. مایکروسافت Image Analysis 4.0 را در تاریخ **25 سپتامبر 2028**. [مراحل مهاجرت را بررسی کنید](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

اگر ترجمهٔ تصویر با `-img`, `images=True`یا بدون فیلتر نوع محتوا انتخاب شود، ابزار پیش از آغاز ترجمه پیکربندی Vision را اعتبارسنجی می‌کند.

## چند مجموعهٔ اطلاعات اعتبارنامه

لایهٔ پیکربندی با افزودن پسوندِ یکسان به متغیرها و استفاده از یک شاخص، از چند مجموعهٔ اطلاعات اعتبارنامه پشتیبانی می‌کند:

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

هر مجموعه باید کامل باشد. بررسی سلامت، پیش از ادامهٔ ترجمه یک مجموعهٔ فعال را انتخاب می‌کند.

OpenAI و Anthropic نیز از قرارداد پسوند یکسانی پشتیبانی می‌کنند. پسوند همهٔ متغیرهای یک مجموعهٔ اطلاعات اعتبارنامه، از جمله مقادیر اختیاری مانند `OPENAI_BASE_URL_1` یا `ANTHROPIC_BASE_URL_1`.

## الزامات فرمان‌ها

| فرمان یا API | نیازمند LLM | نیازمند Vision | یادداشت‌ها |
| --- | --- | --- | --- |
| `translate -md` | بله | خیر | فقط Markdown را ترجمه می‌کند. |
| `translate -nb` | بله | خیر | فقط دفترچه‌های یادداشت را ترجمه می‌کند. |
| `translate -img` | بله | بله | فقط تصاویر را ترجمه می‌کند. |
| `translate` بدون پرچم‌های نوع | بله | بله | حالت پیش‌فرض شامل Markdown، دفترچه‌های یادداشت و تصاویر است. |
| `evaluate` | بله | خیر | از ارزیابی LLM استفاده می‌کند، مگر آنکه `--fast` انتخاب شده باشد. |
| `migrate-links` | خیر | خیر | مهاجرت پیوندهای محلی را بدون فراخوانی ارائه‌دهنده انجام می‌دهد. |
| `co-op-review` | خیر | خیر | بررسی‌های قطعیِ ساختار ترجمه، تازگی، Markdown، دفترچه‌های یادداشت و پیوندهای محلی را اجرا می‌کند. |
| `run_translation(markdown=True)` | بله | خیر | ترجمهٔ برنامه‌نویسی‌شدهٔ Markdown. |
| `run_translation(images=True)` | بله | بله | ترجمهٔ برنامه‌نویسی‌شدهٔ تصویر. |
| `run_review(...)` | خیر | خیر | بازبینی قطعیِ برنامه‌نویسی‌شده. |

## شاخه‌های خروجی

خروجی پیش‌فرض ترجمهٔ متنی:

```text
translations/<language-code>/<source-relative-path>
```

خروجی پیش‌فرض تصویر ترجمه‌شده:

```text
translated_images/<language-code>/<source-relative-path>
```

API پایتون می‌تواند این شاخه‌ها را با `translations_dir` و `image_dir`.
# دستورهای گردش‌کار

دستورها را با محیط Python پروژه و از ریشهٔ منبع اجرا کنید،
مگر آنکه ریشه‌ای مشخص شده باشد. زبان‌های نمونه را با زبان‌های
انتخاب‌شدهٔ کاربر جایگزین کنید.

## ترجمه و همگام‌سازی مخزن

برای Markdown و نوت‌بوک‌ها در چیدمان پیش‌فرض `translations/<lang>/` چیدمان:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

فقط از `-md` استفاده کنید، اگر نوت‌بوک‌ها خارج از محدوده هستند. بدون پرچم نوع محتوا،
ترجمه شامل تصاویر می‌شود و به پیکربندی Vision نیاز دارد.
رابط خط فرمان بازبینی، Markdown و نوت‌بوک‌ها را با هم بررسی می‌کند؛ اگر `run_review` به
همراه با نوع‌های مشخص نیاز دارید، از آن استفاده کنید. بازبینی در صورت یافتن خطاها، وضعیت خروج غیرصفر
گزارش می‌کند یا هنگام استفاده از طریق Python، `RuntimeError` ایجاد می‌کند. پیش از آنکه
مشکلات گزارش‌شده را بررسی کنید و آن را شکست در اجرا تلقی کنید.

دستور دوم با ارائه‌دهنده تماس می‌گیرد و فایل می‌نویسد. هماهنگ‌سازی معمول
همچنین می‌تواند جدول‌های زبان README را به‌روزرسانی کند، پوشه‌های زبان قدیمی را منتقل کند و
ترجمه‌های بدون منبع را پاک‌سازی کند. تفاوت‌های نهایی را بررسی کنید. `-y` درخواست‌های تعاملی را حذف می‌کند؛
این کار مجوز کاربر را گسترش نمی‌دهد.

پیشرفت ساختاریافته از `co-op.translation.event.v1`استفاده می‌کند. اگر موجود هستند، `type`, `stage_key`,
`language`, `current_path`, `completed`و `total` را بخوانید. شمارش‌ها وابسته به مرحله هستند.
خطاها و بازبینی نهایی را بررسی کنید، نه فقط آخرین رویداد را.
`--dry-run` فایل رویداد ایجاد نمی‌کند.

برای چیدمان‌های سفارشی، از API عمومی استفاده کنید. این روش بدون وابستگی به پرچم‌های
جدیدترِ پوشهٔ خروجی CLI کار می‌کند:

```python
from co_op_translator.api import run_review, run_translation

settings = dict(
    language_codes="ko ja",
    root_dir="./docs",
    translations_dir="i18n",
    markdown=True,
)
run_translation(**settings, dry_run=True)
# After checking the preview, run these in the same environment:
run_translation(**settings, json_events_path="translation-events.ndjson")
run_translation(**settings, dry_run=True)
run_review(**settings)
```

چیدمان‌های سفارشی را با دقت بازبینی کنید: اگر یک تشخیص، ترجمه‌های تولیدشده را
فایل منبع در نظر می‌گیرد، پیش از تفسیر شمارش، کشف فایل‌ها و استثناها را بررسی کنید.
برای موفق‌شدن بازبینی، ترجمه‌ها را حذف نکنید و یک دستهٔ کامل از هشدارها را سرکوب نکنید.

برای MCP موجود، `run_translation` را با همان تنظیمات فراخوانی کنید و
`dry_run=true`را تنظیم کنید. برای اجرای کاری که از قبل مجاز شده است، `dry_run=false` و
`confirm_write=true`را بررسی کنید، و `ok`, `error`و `events`را نیز. پس از آن از `run_review`
استفاده کنید. نام ابزارها ممکن است در هر میزبان فضای نام خاص خود را داشته باشند.

## Markdown با کمک عامل

API عمومی Python و MCP از قرارداد یکسانِ آماده‌سازی/و پایان‌دادن استفاده می‌کنند. در Python،
کار و بخش‌های ترجمه‌شده را به‌صورت JSON با رمزگذاری UTF-8، خارج از محدودهٔ پیمایش منابع، ذخیره کنید، اگر
دستورهای جداگانه باید وضعیت را با هم به اشتراک بگذارند. وضعیت کار را فقط در حافظه،
بین فرایندهای پوسته نگه ندارید.

```python
from co_op_translator.api import (
    start_markdown_agent_translation,
    finish_markdown_agent_translation,
)

job = start_markdown_agent_translation(
    document=source_text,
    language_code="ko",
    source_path="docs/guide.md",
)
# Read job["chunks"]. Translate each chunk["source"] using chunk["prompt"].
# Keep every placeholder exactly as returned. Use chunk["id"] as chunk_id.
translated_chunks = [
    {"chunk_id": chunk_id, "translated_text": translated_text}
    for chunk_id, translated_text in completed_translations
]
result = finish_markdown_agent_translation(job, translated_chunks)
# Inspect result["warnings"], then use result["content"].
```

`source_text` و `completed_translations` بالا، منبع و ترجمه‌های واقعی هستند که عامل میزبان ارائه کرده است.
آن‌ها یک حلقهٔ خودکار برای ارائه‌دهنده نیستند. اگر مقصد مسیرهای نسبی را تغییر می‌دهد،
را پیش از ذخیره‌سازی فراخوانی کنید و نمونه‌کدهای بازنویسی‌شده را بررسی کنید: `rewrite_markdown_paths`
با MCP، نسخهٔ کامل و اصلی

```python
from co_op_translator.api import rewrite_markdown_paths

content = rewrite_markdown_paths(
    result["content"],
    source_path="docs/guide.md",
    target_path="translations/ko/docs/guide.md",
    policy={
        "language_code": "ko",
        "root_dir": ".",
        "translations_dir": "translations",
        "translation_types": ["markdown"],
    },
)
```

و بخش‌های ترجمه‌شده را به `job` بفرستید، سپس
`finish_markdown_agent_translation`بازگشتی را بنویسید. `content`.

## نوت‌بوک با کمک عامل

به‌جای آن، از `start_notebook_agent_translation(notebook, language_code, source_path)` و
`finish_notebook_agent_translation(job, translated_chunks)` استفاده کنید. بخش‌های سلول Markdown بازگشتی را ترجمه کنید. شناسه‌های سلول، کد، خروجی‌ها، تعداد اجراها و فراداده‌های نوت‌بوک را حفظ کنید. برای مسیرهای تغییرکرده از
استفاده کنید.
نتیجهٔ پایان‌دادن، رشتهٔ JSON را در `rewrite_notebook_paths` ذخیره می‌کند؛ Markdown
از `result["notebook"]`استفاده می‌کند.
را بررسی کنید، JSON نوت‌بوک را تجزیه کنید و سلول‌های غیر Markdown را با منبع مقایسه کنید. `result["content"]`پیکربندی و مرجع فعلی `result["warnings"]`از پیکربندی موجود استفاده کنید. دسته‌های مخزن به اطلاعات ورود Azure OpenAI، OpenAI یا
Anthropic نیاز دارند؛ متن تصاویر نیز به Azure AI Vision نیاز دارد. حالت عامل میزبان

## که در بالا آمده، از اطلاعات ورود این ارائه‌دهندگان استفاده نمی‌کند.

پیکربندی ارائه‌دهنده
API پایتون
راه‌اندازی و ابزارهای MCP

- [مرجع CLI](https://azure.github.io/co-op-translator/configuration/)
- [اگر رفتار متفاوت است، راهنمای نسخهٔ نصب‌شده و این مراجع را بررسی کنید.](https://azure.github.io/co-op-translator/api/)
- [از](https://azure.github.io/co-op-translator/mcp/)
- [برای مسیرهای تغییرکرده استفاده کنید.](https://azure.github.io/co-op-translator/cli/)

برای مسیرهای تغییرکرده از مرجع مربوط استفاده کنید.
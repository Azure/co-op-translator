# رابط برنامه‌نویسی پایتون

رابط برنامه‌نویسی عمومی و پایدار پایتون از `co_op_translator.api`صادر می‌شود. بیشتر یکپارچه‌سازی‌ها از یکی از این گردش‌کارها استفاده می‌کنند:

| سناریو | زمان استفاده | رابط‌های برنامه‌نویسی اصلی |
| --- | --- | --- |
| ترجمهٔ فایل‌ها یا اسناد به‌صورت جداگانه | برنامهٔ شما محتوای مبدأ را می‌خواند، برای ترجمه Co-op Translator را فراخوانی می‌کند و محل ذخیرهٔ نتیجه را تعیین می‌کند. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| آماده‌سازی محتوا برای ترجمه توسط عامل میزبان | میزبان MCP یا مدل برنامهٔ شما بخش‌ها را ترجمه می‌کند و Co-op Translator تقسیم‌بندی و بازسازی را انجام می‌دهد. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| ترجمهٔ یک مخزن کامل | می‌خواهید رابط برنامه‌نویسی پایتون مانند CLI عمل کند و کشف فایل‌ها، مسیرهای خروجی، فراداده، پاک‌سازی و نوشتن را مدیریت کند. | `run_translation` |

بیشتر ماژول‌های سطح پایین‌تر در `core`, `config`, `review`و `utils` جزئیات پیاده‌سازی هستند که این نقاط ورود رابط برنامه‌نویسی از آن‌ها استفاده می‌کنند.

کلاینت‌های MCP از همان رابط برنامه‌نویسی عمومی از طریق [سرور MCP](mcp.md)استفاده می‌کنند. اگر پایتون را مستقیماً فراخوانی می‌کنید، از این صفحه استفاده کنید و اگر می‌خواهید Co-op Translator را در اختیار یک عامل یا ویرایشگر قرار دهید، راهنمای MCP را ببینید. اگر می‌خواهید بین CLI، رابط برنامه‌نویسی پایتون و MCP انتخاب کنید، از [انتخاب گردش‌کار](workflows.md).

## گردش‌کار نخستین استفاده از رابط برنامه‌نویسی

اگر Co-op Translator را از کد پایتون فراخوانی می‌کنید، از اینجا شروع کنید:

1. یک ارائه‌دهندهٔ LLM را طبق توضیحات بخش [پیکربندی](configuration.md)پیکربندی کنید، مگر اینکه فقط بخش‌های Markdown یا دفترچهٔ یادداشت را برای ترجمهٔ عامل میزبان آماده می‌کنید.
2. تصمیم بگیرید که برنامهٔ شما مالک ورودی/خروجی فایل I/O است یا نه.
3. اگر برنامهٔ شما فایل‌های جداگانه را می‌خواند و می‌نویسد، از رابط‌های برنامه‌نویسی محتوا استفاده کنید.
4. از `run_translation` استفاده کنید، اگر Co-op Translator باید یک مخزن را مانند CLI پردازش کند.
5. از `run_review` پس از ترجمه استفاده کنید، اگر به بررسی‌های قطعی در خودکارسازی نیاز دارید.

| هدف | رابط برنامه‌نویسی برای شروع |
| --- | --- |
| ترجمهٔ یک رشته یا فایل Markdown | `translate_markdown_content` |
| ترجمهٔ یک محتوای دفترچهٔ یادداشت | `translate_notebook_content` |
| ترجمهٔ یک تصویر | `translate_image_content` |
| سپردن ترجمهٔ بخش‌های Markdown یا دفترچهٔ یادداشت به عامل میزبان | `start_markdown_agent_translation` یا `start_notebook_agent_translation` |
| بازنویسی پیوندهای ترجمه‌شده پس از انتخاب مسیر خروجی | `rewrite_markdown_paths` یا `rewrite_notebook_paths` |
| ترجمهٔ یک مخزن کامل | `run_translation` |
| بازبینی خروجی ترجمه‌شده | `run_review` |

## سناریو ۱: ترجمهٔ فایل‌ها یا اسناد به‌صورت جداگانه

اگر از قبل یک فایل، بافر ویرایشگر، محتوای دفترچهٔ یادداشت، درخواست MCP یا ورودی خط لولهٔ سفارشی دارید، از این گردش‌کار استفاده کنید. کد شما مالک ورودی/خروجی فایل I/O است:

1. محتوای مبدأ را بخوانید.
2. یک رابط برنامه‌نویسی ترجمهٔ محتوا را فراخوانی کنید.
3. در صورت نیاز، اگر محتوای ترجمه‌شده در پوشهٔ ترجمهٔ پروژه ذخیره می‌شود، یک رابط برنامه‌نویسی بازنویسی مسیر را فراخوانی کنید.
4. نتیجه را از برنامهٔ خود ذخیره یا بازگردانید.

رابط‌های برنامه‌نویسی ترجمهٔ محتوا فایل‌های پروژه را کشف نمی‌کنند، فراداده نمی‌نویسند، سلب مسئولیت اضافه نمی‌کنند و پیوندها را به‌طور خودکار بازنویسی نمی‌کنند.

### فایل Markdown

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

اگر Markdown ترجمه‌شده در ساختار یک پروژهٔ Co-op Translator قرار نمی‌گیرد، از `rewrite_markdown_paths` صرف‌نظر کنید و رشتهٔ ترجمه‌شده را مستقیماً ذخیره کنید.

### فایل دفترچهٔ یادداشت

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

`translate_notebook_content` سلول‌های Markdown را ترجمه می‌کند و سلول‌های غیر Markdown را دست‌نخورده نگه می‌دارد. بازنویسی مسیر فقط روی سلول‌های Markdown اعمال می‌شود.

### فایل تصویر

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

`translate_image_content` تصویر مبدأ را می‌خواند و یک تصویر رندرشدهٔ `PIL.Image.Image`برمی‌گرداند. فرادادهٔ تصویر ترجمه‌شده را نمی‌نویسد.

## سناریو ۲: ترجمهٔ یک مخزن کامل

اگر می‌خواهید رابط برنامه‌نویسی پایتون مانند `translate` CLI عمل کند، از این گردش‌کار استفاده کنید. `run_translation` فایل‌های پشتیبانی‌شده را کشف می‌کند، انواع محتوای انتخاب‌شده را ترجمه می‌کند، مسیرها را بازنویسی می‌کند، فایل‌های خروجی را می‌نویسد، فراداده را به‌روزرسانی می‌کند و کارهای نگه‌داری ترجمه، مانند پاک‌سازی، را انجام می‌دهد.

`run_translation` نقطهٔ ورود ترجیحی برای هماهنگ‌سازی پروژه است. `translate_project` به‌عنوان نام مستعار سازگار با همان رفتار صادر می‌شود.

فایل‌های Markdown مخزن فعلی را به کره‌ای و ژاپنی ترجمه کنید:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

فقط دفترچه‌های یادداشت را از یک ریشهٔ پروژهٔ مشخص ترجمه کنید:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

حجم ترجمه را بدون نوشتن فایل‌ها پیش‌نمایش کنید:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

برای اجرای عامل، تنظیمات صریح مبدأ، خروجی، کشف و زمینه را مشخص کنید:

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

`source` و `output` نام‌های مستعار `root_dir` و `translations_dir`.
حل‌کنندهٔ مسیر مشترک، پوشهٔ خروجی تودرتو درون پوشهٔ مبدأ را به‌طور خودکار مستثنا می‌کند. رشتهٔ زمینه یا فایل زمینهٔ UTF-8 پس از قواعد الزامی حفظ نحو و پیش از محتوای مبدأ درج می‌شود.
یک رشتهٔ زمینه یا فایل زمینهٔ UTF-8 پس از
قواعد الزامی حفظ نحو و پیش از محتوای مبدأ درج می‌شود.

فایل‌های متنی را در هر مرحلهٔ ترجمه به‌طور هم‌زمان ترجمه کنید:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` باید یک عدد صحیح مثبت باشد و مقدار پیش‌فرض آن `1`است. این مقدار تعداد کارهای فعال
فایل/ـ‌زبان را محدود می‌کند؛ از جمله ترجمه‌های منقضی‌شده و زبان‌هایی که فقط README دارند.
هم‌زمانی تصاویر بدون تغییر می‌ماند و ریشه‌ها و گروه‌ها همچنان به‌ترتیب اجرا می‌شوند. محدودیتی متناسب با سهمیه‌های ارائه‌دهندهٔ خود انتخاب کنید؛ این یک محدودکنندهٔ نرخ درخواست در دقیقه نیست. نتایج حتی اگر کارها خارج از ترتیب پایان یابند، به جفت
فایل
ـ‌زبان ورودی خود متصل می‌مانند.
فایل/ـ‌زبان ورودی خود متصل می‌مانند.

برای یکپارچه‌سازی، رویدادهای پیشرفت ساخت‌یافته ثبت کنید:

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

رویدادها از طرح‌وارهٔ نسخه‌دار `co-op.translation.event.v1`استفاده می‌کنند. یکپارچه‌سازی‌ها باید
به فیلدهای پایدار مانند `type` و `stage_key`متکی باشند، نه به متن
کنسول یا `stage_label`. هر رویداد شامل `schema`, `type`,
`run_id`و `timestamp`است؛ فیلدهای مختص هر نوع شامل فایل و زبان،
بلوک و تلاشِ تکرار، پیشرفت مرحله، برآوردها و شمار ترجمه‌های نهایی و شکست‌خورده هستند. رویدادها شامل اطلاعات کاربری ارائه‌دهنده، اعلان‌ها یا محتوای اسناد ترجمه‌شده نیستند.
رویدادها شامل اطلاعات کاربری ارائه‌دهنده، اعلان‌ها یا
محتوای اسناد ترجمه‌شده نیستند.

وقتی `plan_json_path` تنظیم شده باشد، طرح از
`co-op.translation.plan.v1`استفاده می‌کند. این طرح مسیرهای حل‌شده، الگوهای شامل و مستثنا، زبان‌ها، جفت‌های فایل‌ـ‌زبان جدید،
منقضی‌شده/و فعلی، برآوردها و اینکه آیا دسترسی به ارائه‌دهنده لازم است را ثبت می‌کند. یک طرح چندریشه‌ای شامل یک آرایه از رکوردهای هر ریشه است./و فعلی، برآوردها و
اینکه آیا دسترسی به ارائه‌دهنده لازم است را ثبت می‌کند. یک طرح چندریشه‌ای شامل یک `plans`
آرایه از رکوردهای هر ریشه است.

چند ریشهٔ محتوا را در یک فراخوانی ترجمه کنید:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

ترجمه‌ها را در گروه‌های خروجی مشخص بنویسید:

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

اگر هر زبان باید شامل یک زیردانشنامهٔ تو‌در‌تو باشد، از جای‌نگهدار ویژهٔ هر زبان استفاده کنید:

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

اگر هیچ‌یک از `markdown`, `notebook`، یا `images` تنظیم نشده باشند، رابط برنامه‌نویسی همهٔ انواع پشتیبانی‌شده را ترجمه می‌کند: Markdown، دفترچه‌های یادداشت و تصاویر.

<a id="configure-markdown-recovery-models"></a>

**پیکربندی مدل‌های بازیابی Markdown**

نام‌های استقرار را از نخستین منبع پیکربندی‌شدهٔ Azure OpenAI وارد کنید تا
یک مدل اصلی و یک مدل بازیابی برای اجرای ترجمهٔ پایتون انتخاب شود.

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

اگر استقرار اصلی دو بار در بررسی‌های خروجی یک بخش شکست بخورد، Co-op
Translator یک بار برای همان بخش از استقرار بازیابی استفاده می‌کند. اگر مترجم
ابتدای بخش را تأیید کرده باشد، فقط قسمت باقی‌مانده را ارسال می‌کند. بودجه
برای همهٔ فایل‌ها و گروه‌های این اجرا اعمال می‌شود. وقتی چند زبان درخواست می‌شوند،
بودجه به‌طور مساوی تقسیم می‌شود و هر فراخوانی اضافه، به‌ترتیب درخواست
اختصاص می‌یابد. اگر تعداد زبان‌ها از بودجه بیشتر باشد، هر زبان
می‌تواند یک فراخوانی داشته باشد، مشروط بر اینکه هنوز بودجه‌ای برای اجرا باقی مانده باشد.

اگر اعتبارسنجی جایگاه پیوند یا کد شکست بخورد، تلاش مجدد متن‌های قابل‌ویرایش را
ترجمه می‌کند، آن‌ها را در Markdown اصلی بازسازی می‌کند و نتیجه را اعتبارسنجی
می‌کند. در مسیریابی صریح مدل Markdown، اعتبارسنجی ترتیب اصلی نشانگرهای
پیوند و کد محافظت‌شده را در هر خط حفظ می‌کند و کد Markdown جدیدی را که
بیرون از این نشانگرها آمده باشد رد می‌کند.

### ویرایش‌های انسانی پذیرفته‌شده را با ارائه‌دهندهٔ وضعیت ترجمه حفظ کنید

به‌طور پیش‌فرض، Co-op Translator از سرگیری را در سطح فایل انجام می‌دهد. فایل‌های تکمیل‌شده با
هش‌های مبدأ یکسان رد می‌شوند و فایل‌های ناموفق در اجرای بعدی دوباره تلاش می‌شوند.
اگر مبدأ Markdown قدیمی باشد، کل فایل ترجمه‌شده از نو ساخته می‌شود.
در حال حاضر، از سرگیری پایدار در سطح بلوک در دسترس نیست. یکپارچه‌سازی‌های میزبانی‌شده
می‌توانند در صورت تمایل یک `TranslationStateProvider` برای حفظ ویرایش‌های انسانی
در بلوک‌های مبدأ که تغییری نکرده‌اند، وارد کنند.

ارائه‌دهنده، آخرین جفت پذیرفته‌شدهٔ مبدأ و/مقصد را فراهم می‌کند و هر نامزد جدید را ثبت می‌کند. پذیرش بر عهدهٔ یکپارچه‌سازی است؛ برای نمونه،
پس از ادغام درخواست ترجمه:
پس از ادغام یک درخواست ترجمه:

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

برای فایل‌های Markdown دارای خط پایهٔ پذیرفته‌شدهٔ معتبر، Co-op Translator بلوک‌های
سطح‌بالای Markdown را هم‌تراز می‌کند. بلوک‌های مبدأ تغییرنیافته از بلوک‌های ترجمه‌شدهٔ فعلی،
از جمله ویرایش‌های انسانی، استفاده می‌کنند؛ بلوک‌های مبدأ تغییر‌یافته یا افزوده‌شده برای
ترجمه فرستاده می‌شوند و بلوک‌های مبدأ حذف‌شده نیز حذف می‌شوند. اگر هم‌ترازی مبهم باشد،
ساختار مقصد تغییر کرده باشد، ترجمهٔ یک بلوک نامعتبر باشد یا خط پایه‌ای
در دسترس نباشد، Co-op Translator با اطمینان به مسیر ترجمهٔ کامل فایل
موجود بازمی‌گردد.

این رابط برنامه‌نویسی وضعیت ترجمهٔ سند را ذخیره می‌کند، نه حافظهٔ ترجمهٔ عبارت یا
بخش در چند سند. در حال حاضر، این قابلیت برای ترجمهٔ پروژه‌های Markdown
اعمال می‌شود. رفتار دفترچهٔ یادداشت و تصویر تغییری نمی‌کند. واردکردن `update=True`
همچنان بازسازی کامل را درخواست می‌کند.

اگر ترجمهٔ یک یا چند فایل ممکن نباشد، `run_translation` پس از پایان گردش‌کار پروژه، یک
`PartialTranslationError` ایجاد می‌کند، به‌جای آنکه
اجرای دارای خروجی‌های مفقود را موفق گزارش کند. فیلدهای `translated`, `failed`,
و `errors` نتیجهٔ ناقص را توصیف می‌کنند. یکپارچه‌سازی‌ها باید وضعیت ترجمهٔ پذیرفته‌شدهٔ قبلی را برای فایل‌های ناموفق نگه دارند.
وضعیت ترجمهٔ پذیرفته‌شدهٔ قبلی را برای فایل‌های ناموفق نگه دارند.

## بازبینی خروجی ترجمه‌شده

`run_review` بررسی‌های قطعی ترجمه را بدون اطلاعات کاربری LLM یا Vision اجرا می‌کند.

!!! یادداشت «بتا»
    `run_review` یک رابط برنامه‌نویسی بتا برای بازبینی قطعی است. این رابط ارائه‌دهندگان مدل را فراخوانی نمی‌کند و فایلی نمی‌نویسد، اما ممکن است بررسی‌ها و طرح‌واره‌های مسئله تغییر کنند.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

پس از ترجمه‌ای که فقط README را شامل می‌شود، برای بازبینی از همان محدوده استفاده کنید:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` فقط `README.md` را در هر ریشهٔ مبدأ پیکربندی‌شده بازبینی می‌کند،
از جمله `groups` سفارشی و پوشه‌های خروجی. سایر اسناد و READMEهای
تودرتو مستثنا هستند. اگر README مبدأ وجود نداشته باشد، خطای `ValueError`ایجاد می‌شود؛ بررسی‌های
ترجمهٔ ناموفق، خطای `RuntimeError`.

فقط فایل‌هایی را که نسبت به یک مرجع پایه تغییر کرده‌اند بازبینی کنید و خروجی سازگار با GitHub چاپ کنید:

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

## نمونه‌های رابط برنامه‌نویسی برای کپی و جای‌گذاری

محتوای Markdown را بدون نوشتن فایل ترجمه کنید:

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

ترجمهٔ Markdown از کدهای حصاردار، تورفته و درون‌خطی، URLهای HTTP(S) ،
مقصدهای بخش‌های GitHub، مقصدهای پیوند و تصویر Markdown و ویژگی‌های HTML محافظت می‌کند و سپس متن را به مدل می‌فرستد. برچسب‌های پیوند
`href`/`src` قابل‌مشاهده، متن HTML و نثر پیرامون قابل‌ترجمه باقی می‌مانند. نام متغیرهای محیطی،
دستورهای shell، مسیرهای فایل و شناسه‌های برنامه‌نویسی را در محدوده‌های کد قرار دهید،
یا با استفاده از
یا `context` راهنمایی صریح برای حفظ آن‌ها ارائه کنید.
`context_file`.

پیوندهای Markdown را ترجمه و بازنویسی کنید:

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

یک مخزن را از پایتون ترجمه کنید:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

چند ریشه را ترجمه کنید:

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

اصطلاحات واژه‌نامه را حفظ کنید:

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

## نقاط ورود عمومی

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

## رابط‌های برنامه‌نویسی ترجمهٔ محتوا

رابط‌های برنامه‌نویسی ترجمهٔ محتوا برای یکپارچه‌سازی‌هایی در نظر گرفته شده‌اند که محتوا را از قبل در حافظه دارند؛ مانند افزونهٔ ویرایشگر، ابزار MCP، پردازشگر دفترچهٔ یادداشت یا خط لولهٔ سفارشی.

| تابع | ورودی | خروجی | ورودی/خروجی فایل I/O | یادداشت‌ها |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | خیر | ناهمگام. فقط محتوای Markdown را ترجمه می‌کند. پیوندها را بازنویسی نمی‌کند، فراداده نمی‌نویسد و سلب مسئولیت اضافه نمی‌کند. |
| `translate_notebook_content` | JSON دفترچهٔ یادداشت `str` یا `dict` | JSON دفترچهٔ یادداشت `str` | خیر | ناهمگام. سلول‌های Markdown را ترجمه می‌کند و سلول‌های غیر Markdown را دست‌نخورده نگه می‌دارد. پیوندها را بازنویسی نمی‌کند، فراداده نمی‌نویسد و سلب مسئولیت اضافه نمی‌کند. |
| `translate_image_content` | مسیر تصویر | `PIL.Image.Image` | فقط تصویر منبع را می‌خواند | همگام. متن تصویر را استخراج و ترجمه می‌کند و سپس تصویر رندرشده را برمی‌گرداند. فرادادهٔ ترجمه‌شدهٔ تصویر را ذخیره نمی‌کند. |

`translate_markdown_content` و `translate_notebook_content` یک مقدار اختیاری را می‌پذیرند `source_path` از طریق گزینه‌هایشان. مسیر به‌عنوان زمینه به مترجم فرستاده می‌شود؛ پس از ترجمه، بازنویسی مسیرهای ویژهٔ پروژه همچنان بر عهدهٔ فراخواننده است.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

همین گزینه‌ها را می‌توان به‌صورت دیکشنری نیز فرستاد:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## APIهای ترجمه با کمک عامل

APIهای با کمک عامل، ارائه‌دهندهٔ LLM پیکربندی‌شده را از Co-op Translator فراخوانی نمی‌کنند. آن‌ها قطعه‌های Markdown یا نوت‌بوک را برای ترجمه به عامل میزبان آماده می‌کنند و سپس محتوای نهایی را از قطعه‌های ترجمه‌شده بازسازی می‌کنند.

| تابع | کاربرد |
| --- | --- |
| `start_markdown_agent_translation` | یک کار ترجمهٔ Markdown مستقل شامل قطعه‌ها، اعلان‌ها و وضعیت بازسازی برمی‌گرداند. |
| `finish_markdown_agent_translation` | Markdown را از یک کار و قطعه‌های ترجمه‌شده توسط عامل میزبان بازسازی می‌کند. |
| `start_notebook_agent_translation` | یک کار نوت‌بوک شامل قطعه‌های سلول Markdown برای ترجمه توسط عامل میزبان برمی‌گرداند. |
| `finish_notebook_agent_translation` | JSON نوت‌بوک را با حفظ سلول‌های کد، خروجی‌ها و فراداده بازسازی می‌کند. |

این گردش‌کار عمدتاً برای میزبان‌های MCP در نظر گرفته شده است. اگر به ترجمهٔ مخزن در محیط تولید نیاز دارید و می‌خواهید Co-op Translator فراخوانی‌های ارائه‌دهنده را مدیریت کند، از `translate_markdown_content`, `translate_notebook_content`، یا `run_translation`.

## APIهای بازنویسی مسیر

APIهای بازنویسی مسیر هیچ ترجمه‌ای انجام نمی‌دهند. آن‌ها پس از آن‌که فراخواننده مسیر منبع، مسیر مقصد ترجمه‌شده و چیدمان پروژه را مشخص کرد، پیوندها و مسیرهای فرانت‌متر را به‌روزرسانی می‌کنند.

| تابع | دامنه | یادداشت‌ها |
| --- | --- | --- |
| `rewrite_markdown_paths` | بدنهٔ Markdown و فرانت‌متر | پیوندهای Markdown و فیلدهای مسیر پشتیبانی‌شده در فرانت‌متر را برای یک مقصد ترجمه‌شده بازنویسی می‌کند. |
| `rewrite_notebook_paths` | سلول‌های Markdown در JSON نوت‌بوک | بازنویسی مسیر Markdown را برای هر سلول Markdown اعمال می‌کند و سلول‌های غیر Markdown را بدون تغییر می‌گذارد. |

آرگومان `policy` می‌تواند دیکشنری‌ای با فیلدهای زیر باشد:

| فیلد | الزامی | کاربرد |
| --- | --- | --- |
| `language_code` | بله | کد زبان مقصد، مانند `"ko"` یا `"pt-BR"`. |
| `root_dir` | خیر | ریشهٔ پروژهٔ مبدأ. مقدار پیش‌فرض `"."`. |
| `translations_dir` | خیر | پوشهٔ خروجی ترجمهٔ متن. مقدار پیش‌فرض `translations` در `root_dir`. |
| `translated_images_dir` | خیر | پوشهٔ خروجی تصویر ترجمه‌شده. مقدار پیش‌فرض `translated_images` در `root_dir`. |
| `translation_types` | خیر | انواع ترجمهٔ فعال. مقدار پیش‌فرض شامل Markdown، نوت‌بوک‌ها و تصاویر است. |
| `lang_subdir` | خیر | زیرپوشهٔ اختیاری در هر پوشهٔ زبان. |

## پارامترهای ترجمهٔ پروژه

| پارامتر | نوع | پیش‌فرض | کاربرد |
| --- | --- | --- | --- |
| `language_codes` | `str` | الزامی | کدهای زبان مقصد که با فاصله از هم جدا شده‌اند، مانند `"ko ja fr"`، یا `"all"`کدهای مستعار به مقادیر متعارف BCP 47 تبدیل می‌شوند. |
| `root_dir` | `str` | `"."` | ریشهٔ پروژه برای یک مقصد ترجمه. در صورت ارائهٔ `root_dirs` یا `groups` نادیده گرفته می‌شود. |
| `source` | `str \| Path \| None` | `None` | نام مستعار برای `root_dir` برای یک مقصد ترجمه. |
| `update` | `bool` | `False` | ترجمه‌های موجود را برای زبان‌های انتخاب‌شده حذف و دوباره ایجاد می‌کند. |
| `images` | `bool` | `False` | ترجمهٔ تصویر را با ارائه‌دهندهٔ پیکربندی‌شدهٔ [شامل می‌کند](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | ترجمهٔ Markdown را شامل می‌کند. |
| `notebook` | `bool` | `False` | ترجمهٔ نوت‌بوک Jupyter را شامل می‌کند. |
| `debug` | `bool` | `False` | ثبت گزارش اشکال‌زدایی را فعال می‌کند. |
| `save_logs` | `bool` | `False` | فایل‌های گزارش با سطح DEBUG را در پوشهٔ ریشهٔ `logs/` ذخیره می‌کند. |
| `yes` | `bool` | `True` | برای استفادهٔ برنامه‌ای و CI، اعلان‌ها را خودکار تأیید می‌کند. |
| `add_disclaimer` | `bool` | `False` | سلب مسئولیت ترجمهٔ ماشینی را به Markdown و نوت‌بوک‌های ترجمه‌شده اضافه می‌کند. |
| `translations_dir` | `str \| None` | `None` | پوشهٔ خروجی سفارشی برای ترجمهٔ متن. مسیرهای نسبی نسبت به هر ریشه تفسیر می‌شوند. |
| `output` | `str \| Path \| None` | `None` | نام مستعار برای `translations_dir`. |
| `image_dir` | `str \| None` | `None` | پوشهٔ خروجی سفارشی برای تصویر ترجمه‌شده. مسیرهای نسبی نسبت به هر ریشه تفسیر می‌شوند. |
| `root_dirs` | `Iterable[str] \| None` | `None` | چندین ریشه که تنظیمات خروجی یکسانی دارند. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | جفت‌های صریح `(root_dir, translations_dir)` . بر `root_dirs`. |
| `repo_url` | `str \| None` | `None` | اولویت دارد. |
| `glossaries` | `Iterable[str] \| None` | `None` | اصطلاحات واژه‌نامه‌ای که باید هنگام ترجمه حفظ شوند. موارد تکراری و خالی نرمال‌سازی می‌شوند. |
| `dry_run` | `bool` | `False` | حجم ترجمه را تخمین می‌زند و رفتار مهاجرت را بدون نوشتن فایل‌ها پیش‌نمایش می‌کند. |
| `concurrency` | `int` | `1` | حداکثر تعداد هم‌زمان فایل‌های متنی/ترجمهٔ زبان در هر مرحله. باید عددی مثبت باشد؛ هم‌زمانی تصویر را تغییر نمی‌دهد. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | نام‌های استقرار اختیاری Azure و بودجه‌ای برای کل اجرا جهت بازیابی قطعه‌های Markdown. |
| `include` | `Iterable[str] \| None` | `None` | مسیرهای منبعی را شامل می‌شود که با هر یک از الگوهای glob ارائه‌شده مطابقت دارند. |
| `exclude` | `Iterable[str] \| None` | `None` | مسیرهای منبعی را که با هر یک از الگوهای glob ارائه‌شده مطابقت دارند، مستثنا می‌کند. درخت خروجی حل‌شده همیشه مستثنا می‌شود، اگر درون منبع تو‌در‌تو باشد. |
| `context` | `str \| None` | `None` | راهنمای اصطلاح‌شناسی و سبک که پس از اعمال قواعد نحوی الزامی اجرا می‌شود. |
| `context_file` | `str \| Path \| None` | `None` | فایل UTF-8 حاوی زمینهٔ ترجمه. اگر `context` هم تنظیم شده باشد، محتوای فایل پس از آن افزوده می‌شود. |
| `progress_callback` | `Callable \| None` | `None` | دریافت می‌کند `co-op.translation.event.v1` شیء. |
| `json_events_path` | `str \| Path \| None` | `None` | رویدادهای پیشرفت را به‌صورت NDJSON می‌نویسد. هنگام اجرای آزمایشی غیرفعال است. |
| `plan_json_path` | `str \| Path \| None` | `None` | یک `co-op.translation.plan.v1` می‌نویسد، از جمله هنگام اجرای آزمایشی. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | آداپتور اختیاری برای ماندگاری خط مبنای پذیرفته‌شده و نامزد، جهت به‌روزرسانی تدریجی Markdown. حذف آن، رفتار موجودِ پردازش کامل فایل را حفظ می‌کند. |

## پارامترهای بازبینی

`run_review` عمداً تا حد امکان مشابه امضای `run_translation` است تا خودکارسازی بتواند با کمترین انشعاب میان گردش‌کارهای ترجمه و بازبینی جابه‌جا شود.

| پارامتر | نوع | پیش‌فرض | کاربرد |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | پوشه‌های زبان مقصد برای بازبینی. رشته‌های جداشده با فاصله و اشیای تکرارپذیر پذیرفته می‌شوند. `"all"` همهٔ زبان‌های ترجمهٔ کشف‌شده را بازبینی می‌کند. |
| `root_dir` | `str` | `"."` | ریشهٔ پروژه برای یک مقصد بازبینی. در صورت ارائهٔ `root_dirs` یا `groups` نادیده گرفته می‌شود. |
| `markdown` | `bool` | `False` | فایل‌های منبع Markdown و MDX را شامل می‌شود. |
| `notebook` | `bool` | `False` | فایل‌های منبع نوت‌بوک Jupyter را شامل می‌شود. |
| `images` | `bool` | `False` | برای هم‌ترازی با گزینه‌های ترجمه رزرو شده است. ارجاع‌های پیوند به تصاویر از Markdown بررسی می‌شوند. |
| `translations_dir` | `str \| None` | `None` | پوشهٔ خروجی سفارشی برای ترجمهٔ متن. مسیرهای نسبی نسبت به هر ریشه تفسیر می‌شوند. |
| `include` | `Iterable[str] \| None` | `None` | مسیرهای منبعی را شامل می‌شود که با هر یک از الگوهای glob ارائه‌شده مطابقت دارند. |
| `exclude` | `Iterable[str] \| None` | `None` | مسیرهای منبعی را که با هر یک از الگوهای glob ارائه‌شده مطابقت دارند، مستثنا می‌کند. درخت خروجی تو‌در‌تو به‌طور خودکار مستثنا می‌شود. |
| `root_dirs` | `Iterable[str] \| None` | `None` | چندین ریشه که تنظیمات خروجی یکسانی دارند. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | جفت‌های صریح `(root_dir, translations_dir)` . بر `root_dirs`. |
| `changed_from` | `str \| None` | `None` | اولویت دارد. |
| `readme_only` | `bool` | `False` | مرجع Git برای محدود کردن بازبینی به فایل‌های منبع تغییرکرده. `README.md` فقط `ValueError`. |
| `output_format` | `str` | `"text"` | را در هر ریشهٔ منبع بازبینی می‌کند. نبودن README منبع باعث بروز `"text"`, `"github"`می‌شود. `"json"`. |
| `fail_on_warnings` | `bool` | `False` | قالب خروجی بازبینی. مقادیر پشتیبانی‌شده عبارت‌اند از |
| `debug` | `bool` | `False` | ، و |
| `save_logs` | `bool` | `False` | هشدارها را علاوه بر خطاها نیز به‌عنوان شکست در نظر می‌گیرد. `logs/` ثبت گزارش اشکال‌زدایی را فعال می‌کند. |

فایل‌های گزارش با سطح DEBUG را در پوشهٔ ریشهٔ `markdown`, `notebook`ذخیره می‌کند. `images` اگر هیچ‌یک از

، یا `co-op.translation.verification.v1`تنظیم نشده باشند، API در صورت کاربرد، Markdown، نوت‌بوک‌ها و ارجاع‌های پیوند به تصاویر را بازبینی می‌کند. بازبینی ارائه‌دهندهٔ LLM را فراخوانی نمی‌کند و به کلیدهای API نیاز ندارد.
خروجی بازبینی JSON از
استفاده می‌کند. این خروجی
فایل‌های منبع و زبان‌های حل‌شده، وضعیت و تعداد موارد، مقادیر بولی برای
تازگی منبع، ساختار Markdown، کامل‌بودن ظاهری،
رشته‌های ثابت محافظت‌شده و پیوندها را گزارش می‌کند و سپس رکوردهای ساختاریافتهٔ موارد را می‌آورد. تشخیص بلوک‌های مفقود،
بلوک‌های تکراری و نثر مشکوکِ ترجمه‌نشده از روش‌های اکتشافی قطعی استفاده می‌کند. این بررسی‌ها آسیب یا حذف‌های احتمالی را علامت‌گذاری می‌کنند؛ آن‌ها کیفیت

## درستی زبانی یا سبک را نمی‌سنجند.

الزامات پیکربندی

- APIهای ترجمه‌ای که از ارائه‌دهنده استفاده می‌کنند، پیش از ترجمه به پیکربندی ارائه‌دهنده نیاز دارند:
- ترجمهٔ Markdown و نوت‌بوک به ارائه‌دهندهٔ LLM نیاز دارد. Azure OpenAI، OpenAI یا Anthropic را پیکربندی کنید. [ترجمهٔ تصویر از ارائه‌دهندهٔ تصویرِ](configuration.md#azure-ai-vision).
- `run_translation` پیکربندی‌شده استفاده می‌کند
- و `start_*_agent_translation` پیش از آغاز ترجمهٔ پروژه، بررسی‌های سبک اتصال را اجرا می‌کنند. `finish_*_agent_translation` APIهای با کمک عامل
- `rewrite_markdown_paths`, `rewrite_notebook_paths`و `run_review` ارائه‌دهندگان LLM متعلق به Co-op Translator را فراخوانی نمی‌کنند. برنامهٔ میزبان یا عامل MCP قطعه‌های آماده‌شده را ترجمه می‌کند.

قطعی هستند و به اعتبارنامهٔ ارائه‌دهنده نیاز ندارند.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

متغیرهای الزامی Azure OpenAI:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

متغیرهای الزامی OpenAI:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` متغیرهای الزامی Anthropic: `ANTHROPIC_MAX_TOKENS` و `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`اختیاری هستند. از Co-op Translator 0.22.0 به بعد، Microsoft Agent Framework کارخواه مدل پیش‌فرض برای همهٔ ارائه‌دهندگان است. همچنان می‌توان موقتاً Semantic Kernel را با [انتخاب کرد، اما این کار هشدار منسوخ‌شدن صادر می‌کند؛ برای آگاهی از برنامهٔ حذف مرحله‌ای، به](configuration.md#model-client-backend) پیکربندی

مراجعه کنید. [به‌طور پیش‌فرض، تصاویر از](azure-ai-setup.md#translate-images-with-azure-openai)GPT-6.1 Terra در Azure OpenAI استفاده می‌کنند. برای استفاده از OCR جداگانه، Document Intelligence Read را به‌شکل زیر پیکربندی کنید.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` قطعی است و به پیکربندی LLM یا Azure AI Vision نیاز ندارد.

## نکات رفتاری

- رابط‌های برنامه‌نویسی ترجمهٔ محتوا، ترجمه را از بازنویسی مسیرهای پروژه جدا نگه می‌دارند. برای تنظیم پیوندها، تابع `rewrite_markdown_paths` یا `rewrite_notebook_paths` را صریحاً فراخوانی کنید، اگر لازم است پیوندهای نسبی به پروژه در محتوای ترجمه‌شده برای مکان مقصد تنظیم شوند.
- رابط‌های برنامه‌نویسی هماهنگ‌سازی پروژه، رفتارهای مرتبط با پروژه را به ترجمهٔ محتوا اضافه می‌کنند؛ از جمله یافتن فایل‌ها، نوشتن، بازنویسی مسیرها، فراداده، پاک‌سازی و سلب مسئولیت‌های اختیاری.
- `run_translation` پیشرفت و خلاصهٔ برآوردها را با همان گزارشگر مبتنی بر Rich که CLI استفاده می‌کند، نمایش می‌دهد. خروجی غیرتعاملی به متن ساده تغییر می‌کند.
- `dry_run=True` برآوردها را با استفاده از به‌روزرسانی‌های مجازی README محاسبه می‌کند، اما README یا فایل‌های ترجمه را نمی‌نویسد.
- `groups` به‌ترتیب پردازش می‌شوند. پیش از آغاز کار، یک برآورد کلی نمایش داده می‌شود.
- اگر ترجمهٔ تصویر انتخاب شده باشد، نبود پیکربندی Vision پیش از شروع ترجمه باعث بروز خطا می‌شود.
- پوشه‌های زبان موجود که از نام مستعار استفاده می‌کنند شناسایی می‌شوند و می‌توان آن‌ها را در جریان اجرا به نام‌های استاندارد پوشهٔ زبان منتقل کرد.
- `run_review` در صورت نبود فایل‌های ترجمه‌شده، نبود یا قدیمی‌بودن فرادادهٔ ترجمه، نامعتبر بودن frontmatter مارک‌داون/یا حصارهای کد، و نامعتبر بودن JSON دفترچهٔ ترجمه‌شده، خطا می‌دهد.
- `run_review` به‌طور پیش‌فرض، نبود مقصدهای محلی پیوندهای مارک‌داون و تصویر را به‌صورت هشدار گزارش می‌کند.

## مسیر فراخوانی داخلی

رابط برنامه‌نویسی به همان پیاده‌سازی هسته‌ای واگذار می‌کند که CLI از آن استفاده می‌کند:

ترجمه:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`، یا `translate_image_content` برای ترجمهٔ درون‌حافظه‌ای.
2. `co_op_translator.api.translation.rewrite_markdown_paths` یا `rewrite_notebook_paths` برای پس‌پردازش صریح مسیرها.
3. `co_op_translator.api.translation.run_translation` برای هماهنگ‌سازی کامل پروژه.
4. `co_op_translator.config.Config`, `LLMConfig`، و `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. میکسین‌های متمرکز بر ترجمهٔ پروژه برای مارک‌داون، دفترچه‌ها و تصاویر.
8. مترجم‌های مارک‌داون، دفترچه، متن و تصویر در `co_op_translator.core`.

بازبینی:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. بررسی‌های قطعی در `co_op_translator.review.checks`

کلاس‌های زیر برای نگه‌دارندگان مفیدند، اما به‌عنوان API پایدار در سطح بسته صادر نمی‌شوند.

| کلاس | ماژول | مسئولیت |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | ترجمه را در سطح پروژه هماهنگ می‌کند، مدیریت پوشه‌ها و یکسان‌سازی فرادادهٔ هر زبان را انجام می‌دهد و کار را به مترجم‌های مارک‌داون، دفترچه و تصویر واگذار می‌کند. |
| `TranslationManager` | `co_op_translator.core.project.translation` | پردازش ناهمگام فایل‌ها برای مارک‌داون، دفترچه‌ها و تصاویر، شناسایی موارد قدیمی و به‌روزرسانی فرادادهٔ ترجمه را انجام می‌دهد. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | خواندن فایل‌های مارک‌داون، ترجمهٔ محتوا، بازنویسی مسیرها، فراداده، سلب مسئولیت‌ها و نوشتن را هماهنگ می‌کند. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | خواندن فایل‌های دفترچه، ترجمهٔ سلول‌های مارک‌داون، بازنویسی مسیرها، فراداده، سلب مسئولیت‌ها و نوشتن را هماهنگ می‌کند. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | یافتن تصاویر مبدأ، ترجمهٔ تصاویر، مسیرهای خروجی، فراداده و نوشتن را هماهنگ می‌کند. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | جفت‌های مارک‌داون ترجمه‌شده را پیدا می‌کند، کیفیت ترجمه را ارزیابی می‌کند و فرادادهٔ اطمینان را برای جریان‌های کاری ترمیم موارد کم‌اطمینان می‌خواند. |
| `ReviewRunner` | `co_op_translator.review.runner` | بررسی‌های قطعی را در میان فایل‌های مبدأ، زبان‌های مقصد و ریشه‌های ترجمهٔ پیکربندی‌شده هماهنگ می‌کند. |
| `ReviewTarget` | `co_op_translator.review.targets` | ریشهٔ مبدأ و پوشهٔ خروجی ترجمه‌ای را که برای آن ریشه بازبینی می‌شود، توصیف می‌کند. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | پوشه‌های زبان قدیمی با نام مستعار را شناسایی می‌کند و برنامه‌های انتقال به پوشه‌های استاندارد BCP 47 را آماده می‌کند. |
| `Config` | `co_op_translator.config.base_config` | فایل‌های `.env` را بارگیری می‌کند و بررسی می‌کند که ارائه‌دهندگان LLM موردنیاز و Vision اختیاری پیکربندی شده باشند. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Azure OpenAI، OpenAI یا Anthropic را به‌طور خودکار شناسایی می‌کند، متغیرهای محیطی موردنیاز را اعتبارسنجی می‌کند و آزمون‌های اتصال ارائه‌دهنده را اجرا می‌کند. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | ارائه‌دهندهٔ تصویر انتخاب‌شده را شناسایی می‌کند و آزمون‌های اتصال را برای ترجمهٔ تصویر اجرا می‌کند. |
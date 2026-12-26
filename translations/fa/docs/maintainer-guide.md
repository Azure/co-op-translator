# راهنمای نگه‌دارندگان

این صفحه خلاصه می‌کند که API، CLI و وب‌سایت مستندات چگونه به یکدیگر متصل شده‌اند.

## مرز API عمومی

API پایدار پایتون از این موارد صادر می‌شود:

```python
co_op_translator.api
```

API عمومی در قالب ابزارهای کمکی ترجمهٔ محتوا، بازنویسی مسیر، هماهنگ‌سازی پروژه و بازبینی سازمان‌دهی شده است:

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

`TranslationStateProvider` مرز ماندگاری برای یکپارچه‌سازی‌های میزبانی‌شده است.
باید نامزدهای تولیدشده را از مبناهای پذیرفته‌شده جدا نگه دارد تا
ترجمهٔ ادغام‌نشده نتواند به منبع حقیقت تبدیل شود.

هنگام افزودن APIهای عمومی جدید، این موارد را به‌روزرسانی کنید:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- آزمون‌های API مربوطه در `tests/co_op_translator/`مانند `test_api.py` یا `test_review_api.py`

از مستندسازی `core` ماژول‌های سطح پایین به‌عنوان API پایدار خودداری کنید، مگر اینکه پروژه قصد پشتیبانی مستقیم از آن‌ها را داشته باشد.

## نقاط ورود CLI

این بسته اسکریپت‌های Poetry زیر را تعریف می‌کند:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` بر اساس نام اسکریپت، درخواست را به مسیر مناسب هدایت می‌کند:

- `translate` فراخوانی می‌کند `co_op_translator.cli.translate.translate_command`
- `evaluate` فراخوانی می‌کند `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` فراخوانی می‌کند `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` فراخوانی می‌کند `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` دور می‌زند `__main__.py` و مستقیماً فراخوانی می‌کند `co_op_translator.mcp.server:main` مستقیماً.

هنگام افزودن یا تغییر گزینه‌های CLI، این موارد را به‌روزرسانی کنید:

- موارد مربوط `src/co_op_translator/cli/*.py` فرمان
- `docs/cli.md`
- آزمون‌های مرتبط با CLI، در صورت تغییر رفتار

## سرور MCP

سرور MCP در این مسیر پیاده‌سازی شده است:

```python
co_op_translator.mcp.server
```

سرور عمداً به‌جای فراخوانی مستقیم `core` ماژول‌های سطح پایین، API عمومی پایتون را پوشش می‌دهد. این مرز را حفظ کنید تا کلاینت‌های MCP، فراخواننده‌های پایتون و CLI رفتار یکسانی داشته باشند.

هنگام افزودن یا تغییر ابزارهای MCP، این موارد را به‌روزرسانی کنید:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` اگر سطح API عمومی تغییر کند

ابزارهای ترجمهٔ مخزن را می‌توان از طریق MCP فراخوانی کرد و قادرند فایل‌های زیادی را بنویسند. مقدار پیش‌فرض را `dry_run=True` حفظ کنید و پیش از ترجمهٔ پروژه در حالت غیرآزمایشی، `confirm_write=True` را الزامی کنید.

## جریان ترجمه

جریان کلی ترجمهٔ پروژه به این صورت است:

1. آرگومان‌های CLI یا پارامترهای API را تجزیه کنید.
2. پیکربندی LLM را با `LLMConfig`.
3. در صورت انتخاب ترجمهٔ تصویر، ارائه‌دهندهٔ تصویر پیکربندی‌شده را اعتبارسنجی کنید.
4. کدهای زبان را یکدست‌سازی کنید.
5. نام‌های مستعار قدیمی پوشه‌های زبان را شناسایی کنید.
6. حجم ترجمه را برآورد کنید.
7. بخش‌های زبان در README را به‌روزرسانی کنید/و در صورت لزوم، بخش‌های دوره را نیز.
8. ترجمهٔ پروژه را به `ProjectTranslator`.
9. `ProjectTranslator` واگذاری پردازش فایل‌ها به `TranslationManager`.

`TranslationManager` از ترکیب میکسین‌های متمرکز بر نوع فایل تشکیل شده است:

- `ProjectMarkdownTranslationMixin` خواندن فایل‌های Markdown، ترجمهٔ محتوا، بازنویسی مسیر، فراداده، سلب مسئولیت‌ها و نوشتن را انجام می‌دهد.
- `ProjectNotebookTranslationMixin` خواندن فایل‌های نوت‌بوک، ترجمهٔ سلول‌های Markdown، بازنویسی مسیر، فراداده، سلب مسئولیت‌ها و نوشتن را انجام می‌دهد.
- `ProjectImageTranslationMixin` کشف تصویرها و استخراج متن/ترجمه، نوشتن تصویرهای رندرشده و فراداده را انجام می‌دهد.

APIهای محتوایی سطح پایین‌تر، جریان کار پروژه را نادیده می‌گیرند:

1. `translate_markdown_content` و `translate_notebook_content` فقط محتوای درون‌حافظه‌ای را ترجمه می‌کنند.
2. `translate_image_content` متن را در یک تصویر ترجمه می‌کند و یک شیء تصویر رندرشده برمی‌گرداند.
3. `rewrite_markdown_paths` و `rewrite_notebook_paths` ابزارهای پس‌پردازش صریح هستند. آن‌ها هیچ ترجمه‌ای انجام نمی‌دهند و چیزی از پروژه نمی‌نویسند.

## جریان بازبینی

جریان بازبینی قطعی به این صورت است:

1. آرگومان‌های CLI یا پارامترهای API را تجزیه کنید.
2. کدهای زبان درخواستی را یکدست‌سازی کنید.
3. یک یا چند هدف بازبینی از `root_dir`, `root_dirs`یا `groups`.
4. در صورت تمایل، فایل‌های منبع را با استفاده از `--changed-from`.
5. بررسی‌های قطعی را برای ساختار، به‌روز بودن ترجمه، صحت Markdown و پیوندهای محلی اجرا کنید/و مسیرهای تصویر.
6. خروجی را به‌صورت متن یا Markdown سازگار با GitHub چاپ کنید.
7. اگر خطاهای بازبینی پیدا شدند، با وضعیت شکست خارج شوید.

جریان بازبینی به کلیدهای API نیاز ندارد و برای بررسی‌های محلی یا CI اختیاری مصرف‌کنندگان در دسترس می‌ماند. این مخزن `co-op-review` را به‌طور خودکار در هر درخواست ادغام اجرا نمی‌کند.

## به‌روزرسانی وابستگی‌های سنجاق‌شده

پس از تغییر وابستگی در `pyproject.toml`، اجرا کنید `poetry lock` و هر دو خروجی را با `poetry-plugin-export`دوباره تولید کنید. هش‌های SHA-256 را حفظ کنید.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

را حفظ کنید `az-ai-healthcheck[vision]` و `pyjwt[crypto]` در `requirements.txt` اگر صادرکننده نام‌های اضافی را حذف کرد. اجرا کنید `python -m pytest tests/test_dependency_manifests.py` تا نسخه‌ها، هش‌ها و وابستگی‌های اضافی را با فایل قفل بررسی کنید.

محیط‌های ساخت، مستندات و راه‌اندازی Poetry هرکدام `requirements-*.in` فایل‌های جداگانه‌ای دارند. برای به‌روزرسانی یکی از آن‌ها، فرمان موجود در سربرگ متناظر را با `.txt` اجرا کنید. کار fuzz از بستهٔ wheel لینوکس x86-64 برای Python 3.12 در `--upgrade`استفاده می‌کند `requirements-fuzz.txt`.

## وب‌سایت مستندات

پیکربندی وب‌سایت مستندات در این موارد تعریف شده است:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

پوشهٔ `docs/` منبع رسمی مستندات است. راهنمای جدیدی برای کاربران نهایی خارج از این پوشه اضافه نکنید، مگر اینکه پروژه عمداً سطح دیگری از مستندات منتشرشده را ایجاد کند.

ساخت محلی:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

پیش‌نمایش محلی:

```bash
python -m mkdocs serve
```

وب‌سایت تولیدشده در `site/`نوشته می‌شود؛ این مسیر در git نادیده گرفته شده است.

## گردش‌کار GitHub Pages

`.github/workflows/docs.yml` وب‌سایت را روی درخواست‌های ادغام می‌سازد و با هر بار ارسال به `main`.

گردش‌کار این موارد را نصب می‌کند:

```bash
pip install --require-hashes -r requirements-docs.txt
```

گردش‌کار مستندات فقط زنجیره‌ابزار مستندات را نصب می‌کند. `mkdocs.yml` اشاره می‌کند `mkdocstrings` به `src/` تا صفحه‌های API عمومی بتوانند از درخت منبع رندر شوند، بی‌آنکه مجموعهٔ کامل وابستگی‌های زمان اجرا نصب شود. اگر مستندات API در آینده هنگام ساخت به واردکردن ارائه‌دهندگان اختیاری زمان اجرا نیاز داشته باشند، هر دو مورد را `.github/workflows/docs.yml` و این راهنما را با هم به‌روزرسانی کنید.

## معیارهای کیفیت مستندات

پیش از ادغام تغییرات مستندات، اجرا کنید:

```bash
python -m mkdocs build --strict
git diff --check
```

از ساخت‌های سخت‌گیرانه استفاده کنید تا پیوندهای شکسته، موارد نامعتبر در پیمایش و مشکلات رندر API زودهنگام گزارش شوند.
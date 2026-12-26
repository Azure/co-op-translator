# AGENTS.md

## نمای کلی پروژه

Co‑op Translator یک ابزار خط فرمان پایتون و گردش‌کار GitHub Actions است که فایل‌های Markdown، نوت‌بوک‌های Jupyter و متن تصاویر را به چندین زبان ترجمه می‌کند. خروجی‌ها را در پوشه‌های مخصوص هر زبان سازمان‌دهی می‌کند و ترجمه‌ها را با محتوای منبع همگام نگه می‌دارد. این پروژه به‌صورت یک کتابخانه مدیریت‌شده با Poetry، همراه با نقاط ورود CLI، ساختاربندی شده است.

### مروری بر معماری

- نقاط ورود CLI (`translate`, `migrate-links`, `evaluate`) یک CLI یکپارچه را فراخوانی می‌کنند که کار را به جریان‌های ترجمه، انتقال پیوند و ارزیابی هدایت می‌کند.
- بارگذار پیکربندی، `.env` را می‌خواند و ارائه‌دهنده LLM را به‌طور خودکار تشخیص می‌دهد؛ (Azure OpenAI یا OpenAI) و در صورت درخواست، ارائه‌دهنده ترجمه تصویر پیکربندی‌شده را نیز تشخیص می‌دهد.
- هسته ترجمه، Markdown و نوت‌بوک‌ها را پردازش می‌کند؛ خط لوله بینایی نیز در صورت استفاده از `-img` متن را از تصاویر استخراج می‌کند.
- خروجی‌ها در `translations/<lang>/` برای متن و `translated_images/` برای تصاویر سازمان‌دهی می‌شوند و ساختار اصلی را حفظ می‌کنند.

### فناوری‌ها و چارچوب‌های کلیدی

- Python 3.11–3.14، ‏Poetry برای بسته‌بندی
- CLI: `click`
- LLM/SDKهای هوش مصنوعی: Azure OpenAI، ‏OpenAI، ‏Semantic Kernel، ‏Microsoft Agent Framework
- بینایی: Azure AI Vision، ‏Document Intelligence Read یا Azure OpenAI
- HTTP و داده: `httpx`, `pydantic`
- پردازش تصویر: `pillow`, `opencv-python`, `matplotlib`
- ابزارها: `pytest`, `black`, `ruff`

## دستورهای راه‌اندازی

### پیش‌نیازها

- Python 3.11–3.14
- اشتراک Azure (اختیاری، برای سرویس‌های هوش مصنوعی Azure)
- دسترسی به اینترنت برای LLM/و APIهای بینایی (برای مثال، Azure OpenAI/OpenAI، ‏Azure AI Vision)

### گزینه A: ‏Poetry (پیشنهادی)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### گزینه B: ‏pip/venv

```bash
# Create & activate virtual environment
python -m venv .venv
# Windows
.venv\\Scripts\\activate
# Linux/macOS
# source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# (Optional) Editable install for local development
pip install -e .
```

## استفاده برای کاربران نهایی

### Docker (تصویر منتشرشده)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

نکته‌ها:
- نقطه ورود پیش‌فرض `translate`است. برای جایگزینی آن از `--entrypoint migrate-links` برای انتقال پیوند استفاده کنید.
- مطمئن شوید بسته GHCR برای دریافت ناشناس عمومی باشد.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### پیکربندی محیط

یک فایل `.env` در ریشه مخزن ایجاد کنید و اطلاعات احراز هویت را وارد کنید؛/نقاط پایانی برای مدل زبانی انتخابی‌تان و (در صورت تمایل) سرویس بینایی را نیز ارائه دهید. برای راه‌اندازی مختص هر ارائه‌دهنده، ببینید: `docs/azure-ai-setup.md`.

### متغیرهای محیطی الزامی

باید دست‌کم یک ارائه‌دهنده LLM پیکربندی شده باشد. برای ترجمه تصویر، یک ارائه‌دهنده بینایی پیکربندی کنید.

- Azure OpenAI (ترجمه متن):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (گزینه جایگزین برای ترجمه متن):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (اختیاری)
  - `OPENAI_CHAT_MODEL_ID` (هنگام استفاده از ارائه‌دهنده OpenAI الزامی است)
  - `OPENAI_BASE_URL` (اختیاری؛ مقدار پیش‌فرض `https://api.openai.com/v1`)

- هنگام استفاده از `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (پیش‌فرض) از GPT-6.1 Terra در Azure OpenAI برای شناسایی و ترجمه استفاده می‌کند. به ورودی تصویر، حالت JSON و تلاش استدلالی کم نیاز دارد. در این حالت، اطلاعات احراز هویت جداگانه OCR را وارد نکنید.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` Document Intelligence Read را انتخاب می‌کند (`2024-11-30`)تنها در صورت تعیین صریح `azure_computer_vision` از Image Analysis منسوخ‌شده استفاده می‌کند.
  - `AZURE_AI_SERVICE_API_KEY` (ترجیح‌داده‌شده) یا قدیمی `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

نمونه `.env` قطعه‌کد:

```bash
# Custom Terra deployment for image translation
AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME="<your-terra-deployment>"

# Azure OpenAI (primary option)
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<your-azure-openai>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# OpenAI (alternative option)
OPENAI_API_KEY="..."
OPENAI_ORG_ID="..."            # optional
OPENAI_CHAT_MODEL_ID="gpt-4o"   # required when using OpenAI
OPENAI_BASE_URL="https://api.openai.com/v1" # optional
```

نکته‌ها:

- این ابزار ارائه‌دهنده LLM موجود را به‌طور خودکار تشخیص می‌دهد؛ Azure OpenAI یا OpenAI را پیکربندی کنید.
- OCR جداگانه به هر دو مورد `AZURE_AI_SERVICE_API_KEY` و `AZURE_AI_SERVICE_ENDPOINT`.
- CLI در صورت نبود متغیرهای الزامی، خطای روشنی نمایش می‌دهد.

## گردش‌کار توسعه

- کد منبع در مسیر `src/co_op_translator`قرار دارد؛ آزمون‌ها در مسیر `tests/`.
- CLIهای اصلی (از طریق نقاط ورود نصب می‌شوند):

```bash
# Translate content to one or more languages (space‑separated codes)
translate -l "fr es de"

# Restrict by content type
translate -l "ja" -md            # only Markdown
translate -l "ko" -nb            # only notebooks
translate -l "zh" -md -img       # Markdown + images

# Update links in previously translated notebooks/Markdown
migrate-links -l "all" -y
```

برای مستندات استفاده تکمیلی، ببینید: `docs/`.

## دستورالعمل‌های آزمون

آزمون‌ها را از ریشه مخزن اجرا کنید. برخی آزمون‌ها ممکن است به اطلاعات احراز هویت API نیاز داشته باشند؛ در صورت لزوم از اجرای آن‌ها صرف‌نظر کنید.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

پوشش اختیاری (به `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## دستورالعمل‌های سبک کدنویسی

- قالب‌بند: Black (پیکربندی‌شده در `pyproject.toml`، طول خط ۸۸)
- تحلیل‌گر ایستا: Ruff (پیکربندی‌شده در `pyproject.toml`، طول خط ۱۲۰)
- بررسی نوع: mypy (پیکربندی موجود است؛ در صورت نصب، آن را فعال کنید)

دستورها:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

کدهای منبع پایتون را در مسیر `src/`و آزمون‌ها را در مسیر `tests/`سازمان‌دهی کنید و در فضای نام بسته، واردسازی‌های صریح را ترجیح دهید (`co_op_translator.*`).

## ساخت و استقرار

مصنوعات ساخت در `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

منتشر می‌شوند. خودکارسازی از طریق GitHub Actions پشتیبانی می‌شود؛ ببینید:

- `docs/github-actions.md`

### تصویر کانتینر (GHCR)

- تصویر رسمی: `ghcr.io/azure/co-op-translator:<tag>`
- برچسب‌ها: `latest` (در شاخه main)برچسب‌های معنایی مانند `vX.Y.Z`و یک `sha` برچسب
- چندمعماری: `linux/amd64, linux/arm64` با Buildx پشتیبانی می‌شود
- الگوی Dockerfile: ساخت wheelهای وابستگی در مرحله سازنده (با `build-essential` و `python3-dev`) و نصب از wheelhouse محلی در مرحله اجرا (`pip install --no-index --find-links=/wheels`)
- گردش‌کار: `.github/workflows/docker-publish.yml` در GHCR می‌سازد و منتشر می‌کند

## ملاحظات امنیتی

- کلیدهای API و نقاط پایانی را در `.env` یا مخزن اسرار CI نگه دارید؛ هرگز اسرار را ثبت نکنید.
- برای ترجمه تصویر، از اطلاعات احراز هویت ارائه‌دهنده بینایی انتخاب‌شده استفاده کنید.
- سهمیه‌های ارائه‌دهنده و/محدودیت‌های نرخ را هنگام اجرای دسته‌های بزرگ ترجمه بررسی کنید.

## دستورالعمل‌های درخواست ادغام

### پیش از ارسال

1. **تغییرات خود را بیازمایید:**
   - نوت‌بوک‌های تحت‌تأثیر را به‌طور کامل اجرا کنید
   - مطمئن شوید همهٔ سلول‌ها بدون خطا اجرا می‌شوند
   - بررسی کنید که خروجی‌ها مناسب باشند

2. **به‌روزرسانی مستندات:**
   - را به‌روزرسانی کنید `README.md` اگر مفاهیم جدیدی اضافه می‌کنید
   - برای کدهای پیچیده در نوت‌بوک‌ها توضیح اضافه کنید
   - مطمئن شوید سلول‌های Markdown هدف را توضیح می‌دهند

3. **تغییرات فایل‌ها:**
   - از ثبت فایل‌های `.env` خودداری کنید (از `.env.example`)
   - ثبت نکنید `venv/` یا `__pycache__/` پوشه‌ها
   - خروجی‌های نوت‌بوک را نگه دارید، اگر مفاهیمی را نشان می‌دهند
   - فایل‌های موقت و نوت‌بوک‌های پشتیبان را حذف کنید (`*-backup.ipynb`)

4. **سبک و قالب‌بندی:**
   - از دستورالعمل‌های سبک و قالب‌بندی پیروی کنید
   - اجرا کنید `poetry run black .` و `poetry run ruff check .` تا مشکلات سبک و قالب‌بندی را بررسی کنید

5. **آزمون‌ها و راهنمای CLI را اضافه یا به‌روزرسانی کنید/آزمون‌ها و راهنمای CLI را اضافه یا به‌روزرسانی کنید:**
   - هنگام تغییر رفتار، آزمون اضافه یا به‌روزرسانی کنید
   - راهنمای CLI را با تغییرات هماهنگ نگه دارید


### پیام کامیت و راهبرد ادغام

به‌طور پیش‌فرض از راهبرد Squash and Merge استفاده می‌کنیم. پیام نهایی کامیت squash باید از این الگو پیروی کند:

```bash
<type>: <description> (#<PR number>)
```

نوع‌های مجاز:
- `Docs` — به‌روزرسانی‌های مستندات
- `Build` — سامانه ساخت، وابستگی‌ها، پیکربندی/CI
- `Core` — قابلیت‌ها و ویژگی‌های اصلی (برای مثال، `src/co_op_translator/core`)

نمونه‌ها:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

نکته‌ها:
- عنوان‌های PR اغلب بر اساس برچسب‌ها به‌طور خودکار پیشوند می‌گیرند؛ درست بودن پیشوند تولیدشده را بررسی کنید.

### قالب عنوان PR

عنوان‌هایی روشن و مختصر به‌کار ببرید. ساختاری مشابه کامیت نهایی squash را ترجیح دهید:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## اشکال‌زدایی و عیب‌یابی

- مشکلات رایج و راه‌حل‌ها: `docs/troubleshooting.md`
- زبان‌های پشتیبانی‌شده و نکته‌ها (از جمله قلم‌ها/مشکلات شناخته‌شده): `docs/supported-languages.md`
- برای رفع مشکلات پیوند در نوت‌بوک‌ها، دوباره اجرا کنید: `migrate-links -l "all" -y`

## نکته‌هایی برای عامل‌ها

- برای محیط‌های بازتولیدپذیر، Poetry را ترجیح دهید؛ در غیر این صورت از `requirements.txt`.
- هنگام فراخوانی CLIها در CI، اسرار الزامی را از طریق متغیرهای محیطی یا `.env` تزریق کنید.
- برای مصرف‌کنندگان مخزن چندپروژه‌ای، این مخزن مانند یک بستهٔ مستقل عمل می‌کند؛ هماهنگی میان زیربسته‌ها لازم نیست.

- راهنمای چندمعماری: `linux/arm64` را نگه دارید، اگر کاربران ARM (Apple Silicon/سرورهای ARM) هدف هستند؛ در غیر این صورت، `linux/amd64` به‌تنهایی برای سادگی کافی است.
- کاربرانی را که استفاده از کانتینر را ترجیح می‌دهند، به شروع سریع Docker در `README.md` ارجاع دهید؛ به‌دلیل تفاوت در نحوهٔ نقل‌قول‌گذاری، نمونه‌های Bash و PowerShell را هم بیاورید.
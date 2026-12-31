# GitHub Actions

وقتی می‌خواهید یک مخزن، مستندات تغییریافته را به‌طور خودکار ترجمه کند و یک درخواست ادغام با خروجی‌های تولیدشده باز کند، از GitHub Actions استفاده کنید.

با روش استاندارد `GITHUB_TOKEN` راه‌اندازی شروع کنید؛ این روش برای مخازن سازمانی نیز مناسب است، مشروط بر اینکه سیاست‌های سازمان اجازه دهند. اگر سازمان شما به هویت App نیاز دارد یا می‌خواهید اجرای خودکار گردش‌کارهای پایین‌دستی را داشته باشید، به [راه‌اندازی GitHub App](#github-app-setup) مراجعه کنید.

**ویرایش‌های دستی:** این گردش‌کارها فایل‌های مبدأ تغییریافته را دوباره به‌طور کامل ترجمه می‌کنند و ممکن است متن ویرایش‌شده در ترجمه‌هایشان را بازنویسی کنند. پیش از ادغام، هر درخواست ادغام را بررسی کنید. حفظ تغییرات پذیرفته‌شده در سطح بلوک‌های Markdown به یکپارچه‌سازی سفارشی با ارائه‌دهنده وضعیت ترجمهٔ API پایتون نیاز دارد: [ارائه‌دهندهٔ وضعیت ترجمهٔ API پایتون](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## اولین درخواست ادغام ترجمهٔ README شما

با یک فایل ریشه `README.md` و یک زبان مقصد شروع کنید. این گردش‌کار فقط Markdown را ترجمه می‌کند، بنابراین Azure AI Vision لازم نیست.

1. کپی کنید [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([قالب را در GitHub ببینید](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) در `.github/workflows/translate-readme.yml` مخزنی که می‌خواهید ترجمه کنید قرار دهید و آن را به شاخهٔ پیش‌فرض همان مخزن commit کنید. قالب از Action ریشه در `Azure/co-op-translator@main`استفاده می‌کند که CLI را از همان مرجع منبع نصب می‌کند. برای اجرای تکرارپذیر، یک commit بررسی‌شده را مشخص کنید.
2. باز کنید **اقدامات > ترجمهٔ README > اجرای گردش‌کار**, را انتخاب کنید و گزینهٔ **فقط پیش‌نمایش** را علامت‌خورده باقی بگذارید. برآورد توکن را در مرحلهٔ پیش‌نمایش بررسی کنید. پیش‌نمایش با ارائه‌دهندگان مدل تماس نمی‌گیرد، ترجمه‌ای نمی‌نویسد و درخواست ادغامی ایجاد نمی‌کند.
3. رمزهای محرمانهٔ یک [ارائه‌دهندهٔ متنی](#prerequisites)را اضافه کنید و گزینهٔ **اجازهٔ ایجاد و تأیید درخواست‌های ادغام توسط GitHub Actions** را در **تنظیمات > اقدامات > عمومی**. قالب برای کار خود این مجوزها را درخواست می‌کند: `contents: write` و `pull-requests: write` ؛ لازم نیست مجوزهای پیش‌فرض همهٔ گردش‌کارها را تغییر دهید. اگر سیاست سازمان این مجوزها یا این تنظیم را مسدود کرده است، از مدیر بخواهید دربارهٔ یک [GitHub App](#github-app-setup).
4. گردش‌کار را دوباره اجرا کنید و گزینهٔ **فقط پیش‌نمایش** را بردارید. گردش‌کار پیش‌نمایش می‌گیرد، ترجمه می‌کند، اجرا می‌کند `co-op-review --readme-only`و فقط پس از موفقیت ترجمه و بررسی، یک درخواست ادغام ترجمه ایجاد یا به‌روزرسانی می‌کند. خلاصهٔ گردش‌کار پیوند درخواست ادغام را در اختیار می‌گذارد.
5. متن و تغییرات فایل‌ها را در درخواست ادغام بررسی کنید و هر زمان آماده بودید آن را ادغام کنید. گردش‌کار به‌طور خودکار ادغام نمی‌کند.

درخواست ادغام فقط شامل `translations/<language>/README.md` و فایل فرادادهٔ زبان آن است. README مبدأ بدون تغییر می‌ماند و پیوندهای اسناد دیگر همچنان به اسناد مبدأ اشاره می‌کنند. متن درخواست ادغام، فایل‌های تغییریافته و نتایج بررسی ساختاری را فهرست می‌کند. اگر ترجمه یا بررسی با شکست مواجه شود، خلاصهٔ گردش‌کار و گزارش‌های گام ناموفق را بررسی کنید؛ در این صورت درخواستی برای ادغام ایجاد نمی‌شود. اگر تغییری وجود نداشته باشد، نیازی به درخواست ادغام جدید نیست.

**نکته‌ای دربارهٔ سازمان و CI:** استفاده از GitHub App اختیاری است و مالکیت سازمانی آن را الزامی نمی‌کند. با `GITHUB_TOKEN`، برای باز کردن، به‌روزرسانی یا بازگشایی درخواست ادغام در گردش‌کارهای مربوط به درخواست ادغام، لازم است کاربری با دسترسی نوشتن گزینهٔ **تأیید اجرای گردش‌کارها**. را انتخاب کند. این توکن، گردش‌کارهای رویداد push را راه‌اندازی نمی‌کند. برای CI پایین‌دستی بدون دخالت کاربر، به [راه‌اندازی GitHub App](#github-app-setup) و [قواعد راه‌اندازی گردش‌کار GitHub](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## پیش‌نیازها

پیش از ایجاد گردش‌کار، رمزهای محرمانهٔ سرویس هوش مصنوعی موردنیاز برای اجرای ترجمه را پیکربندی کنید.

ترجمهٔ متنی به یک ارائه‌دهندهٔ مدل زبانی نیاز دارد:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`، به‌علاوهٔ گزینهٔ اختیاری `OPENAI_ORG_ID` و `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`، به‌علاوهٔ گزینهٔ اختیاری `ANTHROPIC_BASE_URL`

ترجمهٔ تصویر به‌طور پیش‌فرض از GPT-6.1 Terra استفاده می‌کند. [مراحل مهاجرت را](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) پیش از ارتقای گردش‌کارهایی که `CO_OP_TRANSLATOR_VISION_PROVIDER`را حذف کرده‌اند، بررسی کنید. برای بازنویسی آن، ارائه‌دهنده را در `env` مرحلهٔ ترجمه تنظیم کنید.

- `azure_document_intelligence` استفاده می‌کند `AZURE_AI_SERVICE_API_KEY` و `AZURE_AI_SERVICE_ENDPOINT` رمزهای محرمانه را در کنار ارائه‌دهندهٔ متنی قرار دهید.
- `azure_openai` (پیش‌فرض) از رمزهای محرمانهٔ Azure OpenAI بالا استفاده می‌کند. برای استقراری سفارشی از Terra، جدا از مدل گفت‌وگو، مقدار `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` را تنظیم کنید.
- `azure_computer_vision` منسوخ شده است. Image Analysis 4.0 در ۲۵ سپتامبر ۲۰۲۸ بازنشسته می‌شود.

برای جزئیات پیکربندی محلی، به [پیکربندی](configuration.md) و [راه‌اندازی Azure AI](azure-ai-setup.md) مراجعه کنید.

## راه‌اندازی استاندارد

پس از آزمودن گردش‌کار README، از این راه‌اندازی برای ترجمهٔ فایل‌های Markdown مخزن به چند زبان استفاده کنید. پیش از باز کردن درخواست ادغام، بررسی Markdown را اجرا می‌کند و به Azure AI Vision نیاز ندارد.

### مرحلهٔ ۱: افزودن رمزهای محرمانهٔ مخزن

در مخزن مقصد، **تنظیمات** > **رمزهای محرمانه و متغیرها** > **اقدامات**, را باز کنید، سپس رمزهای محرمانهٔ ارائه‌دهنده‌ای را که گردش‌کارتان استفاده می‌کند اضافه کنید.

![گزینهٔ رمزهای محرمانهٔ Actions را انتخاب کنید](../../../docs/assets/github-actions/select-setting-action.png)

### مرحلهٔ ۲: فعال‌کردن مجوزهای گردش‌کار

بخش **تنظیمات** > **اقدامات** > **عمومی**.

را باز کنید. در بخش **مجوزهای گردش‌کار**:

1. گزینهٔ **اجازهٔ ایجاد و تأیید درخواست‌های ادغام توسط GitHub Actions**.
2. را فعال کنید. تنظیم را ذخیره کنید.

کار پایین، این مجوزها را صریحاً درخواست می‌کند: `contents: write` و `pull-requests: write` . مجوزهای پیش‌فرض گردش‌کار مخزن را بدون تغییر نگه دارید. اگر سیاست سازمان ایجاد درخواست ادغام را مسدود می‌کند، از مدیر دربارهٔ یک [GitHub App](#github-app-setup).

### مرحلهٔ ۳: افزودن گردش‌کار

ایجاد کنید `.github/workflows/co-op-translator.yml`:

```yaml
name: Co-op Translator

on:
  push:
    branches:
      - main

jobs:
  co-op-translator:
    runs-on: ubuntu-latest
    env:
      TARGET_LANGUAGES: "es fr de"

    permissions:
      contents: write
      pull-requests: write

    steps:
      - name: Checkout repository
        uses: actions/checkout@v4
        with:
          fetch-depth: 0

      - name: Set up Python
        uses: actions/setup-python@v7
        with:
          python-version: "3.11"

      - name: Install Co-op Translator
        run: |
          python -m pip install --upgrade pip
          pip install co-op-translator

      - name: Run Co-op Translator
        env:
          PYTHONIOENCODING: utf-8
          AZURE_OPENAI_API_KEY: ${{ secrets.AZURE_OPENAI_API_KEY }}
          AZURE_OPENAI_ENDPOINT: ${{ secrets.AZURE_OPENAI_ENDPOINT }}
          AZURE_OPENAI_MODEL_NAME: ${{ secrets.AZURE_OPENAI_MODEL_NAME }}
          AZURE_OPENAI_CHAT_DEPLOYMENT_NAME: ${{ secrets.AZURE_OPENAI_CHAT_DEPLOYMENT_NAME }}
          AZURE_OPENAI_API_VERSION: ${{ secrets.AZURE_OPENAI_API_VERSION }}
          OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
          OPENAI_ORG_ID: ${{ secrets.OPENAI_ORG_ID }}
          OPENAI_CHAT_MODEL_ID: ${{ secrets.OPENAI_CHAT_MODEL_ID }}
          OPENAI_BASE_URL: ${{ secrets.OPENAI_BASE_URL }}
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
          ANTHROPIC_MODEL: ${{ secrets.ANTHROPIC_MODEL }}
          ANTHROPIC_BASE_URL: ${{ secrets.ANTHROPIC_BASE_URL }}
        run: |
          translate -l "$TARGET_LANGUAGES" -md -y

      - name: Review Markdown translations
        run: |
          python - <<'PY'
          import os
          from co_op_translator.api import run_review

          run_review(
              language_codes=os.environ["TARGET_LANGUAGES"].split(),
              markdown=True,
              notebook=False,
              output_format="github",
          )
          PY

      - name: Create Pull Request with translations
        uses: peter-evans/create-pull-request@v5
        with:
          token: ${{ secrets.GITHUB_TOKEN }}
          commit-message: "Update translations via Co-op Translator"
          title: "Update translations via Co-op Translator"
          body: |
            This PR updates translations for recent changes to the main branch.
            Markdown structure, freshness, and local links were reviewed.
            Review translation wording before merging.

            Generated by Co-op Translator.
          branch: update-translations
          base: main
          labels: translation, automated-pr
          delete-branch: true
          add-paths: |
            translations/
```

مقدار `TARGET_LANGUAGES` را به زبان‌های موردنیاز پروژه‌تان تغییر دهید. بررسی با استفاده از API پایتون، فقط Markdown را بررسی می‌کند تا با مرحلهٔ ترجمه مطابقت داشته باشد. خطای ترجمه یا بررسی، کار را پیش از ایجاد درخواست ادغام متوقف می‌کند. گردش‌کار درخواست ادغام را خودکار ادغام نمی‌کند. برای مخازن بزرگ، یک `paths:` فیلتر در بخش `on.push` اضافه کنید تا گردش‌کار فقط هنگام تغییر مستندات اجرا شود.

### اختیاری: نوت‌بوک‌ها و تصاویر

برای نوت‌بوک‌ها، `-nb` را به فرمان ترجمه اضافه کنید و `notebook=True` را در مرحلهٔ بررسی تنظیم کنید. برای متن تصاویر، [انتخابگر ارائه‌دهنده و رمزهای محرمانهٔ لازم](#prerequisites) را در مرحلهٔ ترجمه وارد کنید، `env`را به فرمان اضافه کنید و `-img` را به `translated_images/` مرحلهٔ درخواست ادغام اضافه کنید. تصاویر ترجمه‌شده را به‌صورت بصری بررسی کنید؛ بررسی قطعی، متن تصویر یا دقت زبانی را تأیید نمی‌کند. `add-paths`بررسی بصری تصاویر ترجمه‌شده را فراموش نکنید؛ بررسی قطعی، متن تصویر یا دقت زبانی را تأیید نمی‌کند.

## راه‌اندازی GitHub App

اگر سازمان شما به هویت App نیاز دارد یا درخواست ادغام تولیدشده باید CI پایین‌دستی را بدون مرحلهٔ `GITHUB_TOKEN` تأیید راه‌اندازی کند، از یک GitHub App تأییدشده استفاده کنید. App سیاست سازمان را دور نمی‌زند؛ مدیران همچنان نصب و مجوزهای آن را کنترل می‌کنند.

### مرحلهٔ ۱: ایجاد یا نصب GitHub App

اگر Appای ارائه‌شده از سوی سازمان در دسترس است از آن استفاده کنید؛ در غیر این صورت، Appای با دسترسی خواندن و/نوشتن برای **محتوا** و **درخواست‌های ادغام**. ایجاد کنید. آن را با هرگونه تأیید موردنیاز سازمان روی مخزن مقصد نصب کنید.

این موارد را ثبت کنید:

- شناسهٔ App
- محتویات کلید خصوصی

آن‌ها را به‌عنوان رمزهای محرمانهٔ مخزن ذخیره کنید:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### مرحلهٔ ۲: تولید توکن App

این گام را بلافاصله پیش از گام موجودِ درخواست ادغام اضافه کنید. برای قالب README، از همان شرط موفقیت استفاده کنید تا پیش‌نمایش‌ها و ترجمه‌های ناموفق باعث درخواست توکن App نشوند:

```yaml
      - name: Authenticate GitHub App
        id: generate_token
        if: ${{ !inputs.preview && steps.translate.outcome == 'success' && steps.review.outcome == 'success' }}
        uses: actions/create-github-app-token@v2
        with:
          app-id: ${{ secrets.GH_APP_ID }}
          private-key: ${{ secrets.GH_APP_PRIVATE_KEY }}
          permission-contents: write
          permission-pull-requests: write
```

سپس فقط ورودی `token` گام موجودِ درخواست ادغام را به `${{ steps.generate_token.outputs.token }}`تغییر دهید. شرط موفقیت، شاخه، متن درخواست ادغام و `add-paths` آن را بدون تغییر نگه دارید. توکن به‌طور پیش‌فرض فقط برای مخزن فعلی مجوز دارد. هنگام استفاده از راه‌اندازی استاندارد به‌جای قالب README، `if` بالا را حذف کنید: آن گردش‌کار از شرط موفقیت پیش‌فرض استفاده می‌کند؛ بنابراین ایجاد توکن و درخواست ادغام فقط پس از موفقیت ترجمه و بررسی اجرا می‌شوند.

برای اطلاعات مربوط به نصب و مجوزهای توکن، به [Action رسمی create-github-app-token](https://github.com/actions/create-github-app-token/tree/v2) مراجعه کنید.

## محدودیت‌های اجراکننده

مدت‌زمان اجرای کار در اجراکننده‌های میزبانی‌شدهٔ GitHub محدود است. مخازن بزرگ یا زبان‌های مقصد متعدد ممکن است از این محدودیت فراتر بروند.

برای بارهای کاری ترجمهٔ بزرگ:

- در هر اجرا زبان‌های کمتری را ترجمه کنید.
- از پرچم‌های محتوا مانند `-md`, `-nb`یا `-img`.
- استفاده کنید. اگر اندازهٔ مخزن یا تأخیر مدل باعث می‌شود اجراکننده‌های میزبانی‌شده قابل‌اعتماد نباشند، از اجراکنندهٔ خودمیزبان استفاده کنید.

## بررسی در CI

از `co-op-review` استفاده کنید، اگر درخواست ادغام باید ترجمه‌های تولیدشده را بدون تماس با ارائه‌دهندگان LLM یا Vision اعتبارسنجی کند.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` یک فرمان بررسی قطعیِ بتا است. بررسی‌ها و طرح‌وارهٔ خروجی آن ممکن است تغییر کنند، اما برای CI ایمن طراحی شده است، چون فایلی نمی‌نویسد و با ارائه‌دهندگان مدل تماس نمی‌گیرد.
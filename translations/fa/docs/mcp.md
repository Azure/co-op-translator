# سرور MCP

Co-op Translator شامل یک سرور Model Context Protocol برای عامل‌ها، ویرایشگرها و کلاینت‌های سازگار با MCP است.

و کلاینت آن را راه‌اندازی می‌کند `co-op-translator-mcp` به‌طور خودکار از طریق `stdio` هنگامی که به ابزارهای Co-op Translator نیاز داشته باشد.

اگر بین CLI، Python API و MCP مردد هستید، با [انتخاب گردش‌کار](workflows.md).

وقتی از MCP استفاده کنید که بخواهید یک عامل یا ویرایشگر مستقیماً Co-op Translator را فراخوانی کند:

| هدف کاربر | ابزارهای MCP |
| --- | --- |
| ترجمه یک سند Markdown، نوت‌بوک یا تصویر | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| ترجمه محتوای Markdown یا نوت‌بوک با مدل عامل میزبان | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| بازنویسی پیوندهای Markdown یا نوت‌بوکِ ترجمه‌شده پس از انتخاب مسیر خروجی | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| ترجمه یک مخزن کامل مانند CLI | `run_translation`, `translate_project` |
| بازبینی خروجی ترجمه‌شده بدون اطلاعات احراز هویت LLM | `run_review` |
| بررسی قابلیت‌ها و وضعیت محیط | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

سرور MCP همان Python API عمومی را پوشش می‌دهد که در [Python API](api.md)مستند شده است. ابزارهای مبتنی بر ارائه‌دهنده از همان ارائه‌دهندگان پیکربندی‌شده CLI و Python API استفاده می‌کنند. ابزارهای کمکی عامل، بخش‌هایی را برای ترجمه در اختیار عامل میزبان MCP می‌گذارند و سپس از Co-op Translator برای بازسازی Markdown یا نوت‌بوک نهایی استفاده می‌کنند.

## مرحله ۱: نصب و پیکربندی Co-op Translator

Co-op Translator را در محیط Python مورد استفاده کلاینت MCP نصب کنید:

```bash
pip install co-op-translator
```

برای توسعه محلی از این مخزن، بسته را در حالت قابل‌ویرایش نصب کنید:

```bash
pip install -e .
```

حالت ترجمه‌ای را که کلاینت MCP استفاده خواهد کرد انتخاب کنید:

| حالت | مناسب برای | اطلاعات احراز هویت |
| --- | --- | --- |
| مبتنی بر ارائه‌دهنده | Co-op Translator فراخوانی می‌کند `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`، یا `run_translation`. | برای ترجمه به Azure OpenAI، OpenAI یا Anthropic نیاز است. ترجمه تصویر به ارائه‌دهندهٔ تصویر نیز نیاز دارد. |
| با کمک عامل | عامل میزبان MCP بخش‌های برگشتی از `start_markdown_agent_translation` یا `start_notebook_agent_translation`. | برای بخش‌های Markdown یا نوت‌بوک، نیازی به اطلاعات احراز هویت ارائه‌دهندهٔ LLM در Co-op Translator نیست. ترجمهٔ تصویر هنوز در حالت با کمک عامل پشتیبانی نمی‌شود. |

اگر ترجمهٔ Markdown یا نوت‌بوک را درون عاملی مانند Codex یا Claude Code شروع می‌کنید، با حالت با کمک عامل آغاز کنید. وقتی می‌خواهید خود Co-op Translator ارائه‌دهندگان پیکربندی‌شده‌تان را فراخوانی کند، تصاویر را ترجمه کنید یا مانند CLI ترجمه در سطح مخزن انجام دهید، از حالت مبتنی بر ارائه‌دهنده استفاده کنید.

برای گردش‌کارهای مبتنی بر ارائه‌دهنده، یک ارائه‌دهنده را پیکربندی کنید:

```bash
# Azure OpenAI
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# Or OpenAI
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"

# Or Anthropic
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

تصاویر به‌طور پیش‌فرض از [GPT-6.1 Terra در Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai)استفاده می‌کنند. برای استفاده از OCR جداگانه، Document Intelligence Read را به شکل زیر پیکربندی کنید.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! یادداشت
    حالت با کمک عامل در حال حاضر Markdown و سلول‌های Markdown نوت‌بوک را پوشش می‌دهد. ترجمهٔ تصویر همچنان از خط لولهٔ تصویر مبتنی بر ارائه‌دهنده و ارائه‌دهندهٔ تصویر انتخاب‌شده استفاده می‌کند.

## مرحله ۲: پیکربندی کلاینت MCP

برای `stdio` راه‌اندازی معمول محلی، Co-op Translator را به پیکربندی کلاینت MCP خود اضافه کنید. کلاینت فرایند را به‌طور خودکار راه‌اندازی و متوقف می‌کند.

پیکربندی بستهٔ نصب‌شده:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "co-op-translator-mcp",
      "args": []
    }
  }
}
```

پیکربندی دریافت‌شده از مخزن در Windows:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "C:\\Users\\you\\dev\\co-op-translator\\.venv\\Scripts\\python.exe",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "C:\\Users\\you\\dev\\co-op-translator"
    }
  }
}
```

پیکربندی دریافت‌شده از مخزن در macOS یا Linux:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "/Users/you/dev/co-op-translator/.venv/bin/python",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "/Users/you/dev/co-op-translator"
    }
  }
}
```

پس از تغییر پیکربندی کلاینت MCP، کلاینت را دوباره راه‌اندازی یا بارگذاری کنید تا سرور جدید را شناسایی کند.

## مرحله ۳: بررسی سرور در کلاینت

از کلاینت MCP بخواهید ابزارهای موجود را فهرست کند، یا ابتدا یکی از ابزارهای کمکی فقط‌خواندنی را فراخوانی کنید:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

بررسی‌های اولیهٔ مفید:

| ابزار | مورد بررسی |
| --- | --- |
| `get_api_overview` | دسترسی‌پذیری سرور را تأیید می‌کند و گردش‌کارهای موجود را نشان می‌دهد. |
| `list_supported_languages` | قابلیت بارگذاری داده‌های زبان بسته‌بندی‌شده را تأیید می‌کند. |
| `get_configuration_status` | دسترس‌پذیری ارائه‌دهندگان LLM و Vision را بدون افشای مقادیر محرمانه تأیید می‌کند. |

## مرحله ۴: انتخاب گردش‌کار

### ترجمهٔ فایل‌ها یا اسناد جداگانه

وقتی کلاینت MCP از قبل محتوای سند یا مسیر تصویر را دارد و باید Co-op Translator ارائه‌دهندگان ترجمهٔ پیکربندی‌شده را فراخوانی کند، از ابزارهای محتوای مبتنی بر ارائه‌دهنده استفاده کنید.

برای Markdown:

1. فراخوانی کنید `translate_markdown_content` با `document`, `language_code`، و در صورت تمایل `source_path`.
2. اگر نتیجهٔ ترجمه‌شده قرار است در یک ساختار خروجی Co-op Translator نوشته شود، فراخوانی کنید `rewrite_markdown_paths`.
3. بگذارید کلاینت نسخهٔ نهایی را بنویسد یا برگرداند `content`.

برای نوت‌بوک‌ها:

1. فراخوانی کنید `translate_notebook_content` با JSON نوت‌بوک و `language_code`.
2. فراخوانی کنید `rewrite_notebook_paths` اگر لازم است پیوندهای نوت‌بوک ترجمه‌شده با مسیر مقصد تنظیم شوند.
3. JSON نهایی نوت‌بوک را بنویسید یا برگردانید.

برای تصاویر:

1. فراخوانی کنید `translate_image_content` با `image_path`, `language_code`، و در صورت تمایل `root_dir` یا `fast_mode`.
2. مقدار برگشتی را بخوانید `data_base64` و `mime_type`.
3. اگر `output_path` ارائه شود، تصویر ترجمه‌شده نیز در آن مسیر ذخیره می‌شود.

ابزارهای محتوا، شناسایی پروژه، به‌روزرسانی فراداده، اعلان‌های رفع مسئولیت یا بازنویسی خودکار مسیر را انجام نمی‌دهند. اگر می‌خواهید عامل میزبان بدون اطلاعات احراز هویت ارائه‌دهندهٔ LLM در Co-op Translator بخش‌های Markdown یا نوت‌بوک را ترجمه کند، از گردش‌کار با کمک عامل در ادامه استفاده کنید.

### ترجمه با مدل عامل میزبان

وقتی می‌خواهید عامل میزبان MCP، مانند یک دستیار برنامه‌نویسی، متن ترجمه‌شده را تولید کند و به‌جای آن ارائه‌دهندهٔ LLM را برای Co-op Translator پیکربندی نکنید، از ابزارهای با کمک عامل استفاده کنید.

در یک کلاینت MCP مبتنی بر گفتگو، معمولاً نیازی نیست JSON ابزار را خودتان بنویسید. از عامل بخواهید از گردش‌کار با کمک عامل استفاده کند:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

برای نوت‌بوک‌ها، از همین الگو استفاده کنید:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

اگر کلاینت MCP شما از اعلان‌های سرور پشتیبانی می‌کند، از `agent_assisted_markdown_translation_prompt` استفاده کنید تا کلاینت همان دستورالعمل‌های گردش‌کار را بارگذاری کند.

برای Markdown:

1. فراخوانی کنید `start_markdown_agent_translation` با `document`, `language_code`، و در صورت تمایل `source_path`.
2. هر بخش برگشتی را در عامل میزبان ترجمه کنید و دستورالعمل‌های بخش را دنبال کنید `prompt`.
3. فراخوانی کنید `finish_markdown_agent_translation` با `job` اصلی و بخش‌های ترجمه‌شده با استفاده از `chunk_id` و `translated_text`.
4. اگر محتوا در مسیر مقصدِ ترجمه‌شده نوشته خواهد شد، فراخوانی کنید `rewrite_markdown_paths`.

برای نوت‌بوک‌ها:

1. فراخوانی کنید `start_notebook_agent_translation` با JSON نوت‌بوک و `language_code`.
2. هر بخش برگشتی را در عامل میزبان ترجمه کنید.
3. فراخوانی کنید `finish_notebook_agent_translation` با `job` اصلی و بخش‌های ترجمه‌شده.
4. اگر پیوندهای نوت‌بوک ترجمه‌شده باید با مسیر مقصد تنظیم شوند، فراخوانی کنید. `rewrite_notebook_paths` ابزارهای با کمک عامل، ارائه‌دهندهٔ LLM پیکربندی‌شده را از طریق Co-op Translator فراخوانی نمی‌کنند. ترجمهٔ بخش‌های برگشتی بر عهدهٔ عامل میزبان است. Co-op Translator بخش‌بندی Markdown، حفظ جای‌نگهدارها، بازسازی فرادادهٔ آغازین، جایگزینی سلول‌های نوت‌بوک و نرمال‌سازی پس از ترجمه را انجام می‌دهد.

ترجمهٔ یک مخزن کامل

### از

استفاده کنید `run_translation` وقتی کاربر می‌خواهد Co-op Translator مانند `translate` CLI عمل کند.

ترجمهٔ مخزن به‌طور پیش‌فرض `dry_run=true` است تا عامل بتواند پیش از تغییر فایل‌ها دامنهٔ کار را بررسی کند:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

نتیجهٔ `run_translation` شامل یک آرایهٔ `events` با رویدادهای پیشرفتِ نسخه‌دار است. کلاینت‌های MCP باید از فیلدهایی مانند
`co-op.translation.event.v1` ،
و `type`, `stage_key`, `completed`, `total`به‌جای `current_path` استفاده کنند.
را نیز ارسال کنید `json_events_path` تا آن رویدادها در یک فایل NDJSON هم نوشته شوند.
برای مجاز کردن نوشتن، فراخواننده باید هر دو مورد را تنظیم کند:

و `dry_run=false` به‌عنوان نام مستعار سازگاری برای `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` ارائه می‌شود `run_translation`.

### بازبینی خروجی ترجمه‌شده

از `run_review` برای بررسی‌های قطعی که به اطلاعات احراز هویت LLM یا Vision نیاز ندارند، استفاده کنید:

!!! یادداشت «بتا»
    MCP نسخهٔ بتای `run_review` API را در دسترس می‌گذارد. این API برای گردش‌کارهای بازبینی فقط‌خواندنی ایمن است، اما بررسی‌های بازبینی و طرح‌واره‌های مسئله ممکن است تغییر کنند.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

در صورت موجود بودن، نتیجه شامل خروجی متنیِ ثبت‌شده و خلاصهٔ ساختاریافتهٔ بازبینی است.

## اجرای دستی سرور

اجرای دستی عمدتاً برای اشکال‌زدایی یا انتقال‌هایی است که مانند سرورهای بلندمدت عمل می‌کنند.

سرور پیش‌فرض stdio را اشکال‌زدایی کنید:

```bash
co-op-translator-mcp
```

از نسخهٔ دریافت‌شده از مخزن اجرا کنید:

```bash
python -m co_op_translator.mcp.server
```

یک سرور HTTP یا SSE بلندمدت اجرا کنید:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

برای یکپارچه‌سازی محلی با ویرایشگر و عامل، پیکربندی مدیریت‌شده توسط کلاینت را ترجیح دهید؛ همان `stdio` پیکربندی مرحلهٔ ۲.

## ابزارها

| ابزار | کاربرد | می‌نویسد |
| --- | --- | --- |
| `translate_markdown_content` | یک رشتهٔ Markdown را ترجمه می‌کند. | خیر |
| `translate_notebook_content` | سلول‌های Markdown را در JSON نوت‌بوک ترجمه می‌کند. | خیر |
| `translate_image_content` | متن داخل یک تصویر را ترجمه می‌کند و دادهٔ تصویر را به‌شکل base64 برمی‌گرداند. | اختیاری است؛ فقط زمانی که `output_path` ارائه شود |
| `start_markdown_agent_translation` | بخش‌های Markdown را برای ترجمه توسط عامل میزبان آماده می‌کند، بدون نیاز به اطلاعات احراز هویت LLM در Co-op Translator. | خیر |
| `finish_markdown_agent_translation` | Markdown را از بخش‌های ترجمه‌شده توسط عامل میزبان بازسازی می‌کند. | خیر |
| `start_notebook_agent_translation` | بخش‌های سلول‌های Markdown نوت‌بوک را برای ترجمه توسط عامل میزبان آماده می‌کند. | خیر |
| `finish_notebook_agent_translation` | JSON نوت‌بوک را از بخش‌های ترجمه‌شده توسط عامل میزبان بازسازی می‌کند. | خیر |
| `rewrite_markdown_paths` | مسیرهای متن اصلی Markdown و فرادادهٔ آغازین را برای مقصد ترجمه‌شده بازنویسی می‌کند. | خیر |
| `rewrite_notebook_paths` | مسیرهای داخل سلول‌های Markdown نوت‌بوک را بازنویسی می‌کند. | خیر |
| `run_translation` | ترجمه در سطح پروژه را مانند CLI اجرا می‌کند. | بله، اگر `dry_run=false` و `confirm_write=true` |
| `translate_project` | نام مستعار سازگاری برای `run_translation`. | بله، اگر `dry_run=false` و `confirm_write=true` |
| `run_review` | بررسی‌های قطعی را اجرا می‌کند. | خیر |
| `get_configuration_status` | ارائه‌دهندگان LLM و Vision پیکربندی‌شده را بدون افشای اسرار گزارش می‌کند. | خیر |
| `list_supported_languages` | کدهای زبان مقصد پشتیبانی‌شده را فهرست می‌کند. | خیر |
| `get_api_overview` | گردش‌کارها و ابزارهای موجود MCP را شرح می‌دهد. | خیر |

## منابع

| URI منبع | کاربرد |
| --- | --- |
| `co-op://api` | نمای کلی JSON از گردش‌کارها و ابزارها. |
| `co-op://supported-languages` | فهرست JSON کدهای زبان پشتیبانی‌شده. |
| `co-op://configuration` | خلاصهٔ JSON از دسترس‌پذیری ارائه‌دهندگان، بدون اسرار. |

## اعلان‌ها

| اعلان | کاربرد |
| --- | --- |
| `translate_markdown_document_prompt` | کلاینت MCP را در ترجمهٔ محتوا و بازنویسی اختیاری مسیر راهنمایی می‌کند. |
| `agent_assisted_markdown_translation_prompt` | کلاینت MCP را در ترجمهٔ Markdown با عامل میزبان، بدون اطلاعات احراز هویت ارائه‌دهندهٔ LLM در Co-op Translator، راهنمایی می‌کند. |
| `translate_repository_prompt` | کلاینت MCP را در ترجمهٔ مخزن با اجرای آزمایشیِ اولیه راهنمایی می‌کند. |

## نمونه‌های آمادهٔ کپی و جای‌گذاری

ترجمهٔ محتوای Markdown:

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Hello\n\nWelcome to the course.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

بازنویسی پیوندهای Markdown ترجمه‌شده:

```json
{
  "tool": "rewrite_markdown_paths",
  "arguments": {
    "content": "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
    "source_path": "docs/guide.md",
    "target_path": "translations/ko/docs/guide.md",
    "policy": {
      "language_code": "ko",
      "root_dir": ".",
      "translations_dir": "translations",
      "translated_images_dir": "translated_images",
      "translation_types": ["markdown", "images"]
    }
  }
}
```

ترجمهٔ Markdown با مدل عامل میزبان:

```json
{
  "tool": "start_markdown_agent_translation",
  "arguments": {
    "document": "# Hello\n\nUse `pip install` to get started.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

پس از اینکه عامل میزبان هر بخش برگشتی را ترجمه کرد، کار را با شیء کامل `job` برگشتی از `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

پیش‌نمایش ترجمهٔ مخزن:

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": "ko",
    "root_dir": ".",
    "markdown": true,
    "dry_run": true
  }
}
```

## عیب‌یابی

| مشکل | راهکار پیشنهادی |
| --- | --- |
| کلاینت MCP نمی‌تواند `co-op-translator-mcp`. | را پیدا کند. از مسیر مطلق فایل اجرایی Python و `["-m", "co_op_translator.mcp.server"]` پیکربندی نسخهٔ دریافت‌شده از مخزن استفاده کنید. |
| سرور فهرست شده است، اما ترجمه با شکست مواجه می‌شود. | را فراخوانی کنید `get_configuration_status` و در دسترس بودن یک ارائه‌دهندهٔ LLM را تأیید کنید. |
| می‌خواهید Markdown یا نوت‌بوک را بدون اطلاعات احراز هویت ارائه‌دهنده ترجمه کنید. | از `start_markdown_agent_translation` / `finish_markdown_agent_translation` یا معادل‌های نوت‌بوک استفاده کنید تا عامل میزبان بخش‌ها را ترجمه کند. |
| ترجمهٔ تصویر با شکست مواجه می‌شود. | اطلاعات احراز هویت ارائه‌دهندهٔ تصویر انتخاب‌شده را بررسی و `get_configuration_status`. |
| را فراخوانی کنید. ترجمهٔ مخزن فایل‌ها را نمی‌نویسد. | را تنظیم کنید `dry_run=false` و `confirm_write=true` را فقط پس از تأیید صریح کاربر تنظیم کنید. |
| تغییرات پیکربندی کلاینت اعمال نمی‌شوند. | کلاینت MCP را دوباره راه‌اندازی یا بارگذاری کنید. |

## نکات ایمنی

- فراخوانی ابزارهای MCP تحت کنترل مدلِ برنامهٔ میزبان است؛ بنابراین ترجمهٔ مخزن به‌طور پیش‌فرض به‌شکل اجرای آزمایشی انجام می‌شود.
- ترجمهٔ کل مخزن می‌تواند فایل‌های زیادی ایجاد، به‌روزرسانی یا حذف کند. پیش از تنظیم `confirm_write=true`.
- ابزار وضعیت پیکربندی هرگز کلیدهای API، نقطه‌های پایانی یا مقادیر محرمانهٔ دیگر را برنمی‌گرداند.
- ترجمهٔ تصویر، داده‌های تصویریِ base64 را برمی‌گرداند. تصاویر بزرگ ممکن است پاسخ‌های بزرگی از ابزار ایجاد کنند.
- ابزارهای مبتنی بر عامل، بخش‌های منبع و اعلان‌ها را به میزبان MCP می‌فرستند. فقط از آن‌ها برای محتوایی استفاده کنید که کاربر با ارسال آن به مدل عاملِ میزبان مشکلی ندارد.
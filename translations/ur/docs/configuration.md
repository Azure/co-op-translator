# کنفیگریشن

Co-op Translator کے لیے زبان کے ماڈل کا ایک فراہم کنندہ درکار ہے۔ تصویری ترجمے کے لیے ایک [تصویری فراہم کنندہ](#azure-ai-vision).

کنفیگریشن ماحول کے متغیرات سے پڑھی جاتی ہے۔ مقامی پروجیکٹس کے لیے انہیں پروجیکٹ کی جڑ میں موجود ایک `.env` فائل میں رکھیں۔

Azure وسائل کی ترتیب کے لیے دیکھیں [Azure AI کی ترتیب](azure-ai-setup.md).

## مقامی رن ٹائم کی ترتیب

CLI کو مقامی طور پر چلانے سے پہلے ورچوئل ماحول استعمال کریں۔ Co-op Translator، Python 3.11 سے 3.14 تک کو سپورٹ کرتا ہے۔

CLI کے عام استعمال کے لیے، شائع شدہ پیکیج کو ورچوئل ماحول میں انسٹال کریں:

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

### ریپوزٹری کی ڈیولپمنٹ

ریپوزٹری کی ڈیولپمنٹ کے لیے، اس کے بجائے پروجیکٹ کی جڑ سے انحصارات انسٹال کریں:

```bash
poetry install
poetry run translate --help
```

CLI دستیاب ہونے کے بعد، ایک زبان کے ماڈل کا فراہم کنندہ ترتیب دیں `.env`.

## فراہم کنندہ کا انتخاب

یہ ٹول فراہم کنندگان کو اس ترتیب سے خودکار طور پر شناخت کرتا ہے:

1. Azure OpenAI
2. OpenAI
3. Anthropic

ترجمے کے لیے فراہم کنندہ کی اسناد درکار ہیں، سوائے ایسے پیش نظاروں کے جیسے `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`، اور `run_review` متعین دیکھ بھال کے آپریشنز ہیں اور ان کے لیے فراہم کنندہ کی اسناد درکار نہیں ہوتیں۔

## ماڈل کلائنٹ کا بیک اینڈ

Co-op Translator 0.22.0 سے شروع کرتے ہوئے، Azure OpenAI، OpenAI، اور Anthropic پہلے سے طے شدہ طور پر Microsoft Agent Framework استعمال کرتے ہیں۔ عام استعمال کے لیے بیک اینڈ کی کوئی ترتیب درکار نہیں۔

مطابقت کے لیے Semantic Kernel عارضی طور پر دستیاب ہے۔ اسے واضح طور پر منتخب کرنے کے لیے، یہ ترتیب دیں:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Semantic Kernel استعمال کرنے پر فرسودگی کی تنبیہ ظاہر ہوتی ہے۔ پیکیج میں Semantic Kernel کو 0.23.0 میں اختیاری انحصار بنانے اور 0.24.0 میں انضمام ہٹانے کا منصوبہ ہے، جو مطابقت کے نتائج اور صارفین کی رائے سے مشروط ہے۔ Anthropic کے لیے `agent-framework`درکار ہے؛ واضح طور پر `semantic-kernel` کو Anthropic کے ساتھ منتخب کرنے سے کنفیگریشن کی خرابی پیدا ہوتی ہے۔ غلط اقدار فراہم کنندہ پر مبنی مترجم کی ابتدائی کاری کے دوران خرابی پیدا کرتی ہیں، بجائے اس کے کہ خاموشی سے متبادل اختیار کیا جائے۔ پیش رفت پر نظر رکھیں اور رکاوٹوں کی اطلاع دیں [GitHub کا مسئلہ #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

Azure OpenAI استعمال کریں اگر آپ کا ماڈل Azure AI Foundry یا Azure OpenAI Service میں تعینات ہے۔

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

ترجمہ شروع ہونے سے پہلے رابطے کی جانچ میں اینڈ پوائنٹ، API key، API ورژن، اور تعیناتی کا نام استعمال ہوتا ہے۔

## OpenAI

OpenAI استعمال کریں اگر آپ براہِ راست OpenAI API کو کال کر رہے ہیں۔

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` درکار ہے کیونکہ مترجم کو API کالز کے لیے واضح چیٹ ماڈل چاہیے۔

چھوڑ دیں `OPENAI_ORG_ID` اور `OPENAI_BASE_URL` پہلے سے طے شدہ ترتیب کے لیے غیر متعین۔ تنظیمی ID صرف اسی صورت میں شامل کریں جب آپ کے اکاؤنٹ کو اس کی ضرورت ہو، اور بنیادی URL صرف تب شامل کریں جب آپ کوئی حسبِ ضرورت اینڈ پوائنٹ استعمال کر رہے ہوں۔ اختیاری ترتیبات کے لیے پلیس ہولڈر قدریں نقل نہ کریں۔

## Anthropic Claude

Claude API کو براہِ راست کال کرنے کے لیے Anthropic استعمال کریں۔ بنائیں [Anthropic API key](https://platform.claude.com/docs/en/get-started) اور منتخب کریں کوئی معاونت یافتہ [Claude ماڈل ID](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` اور `ANTHROPIC_MODEL` درکار ہیں۔ آپ کو یہ ترتیب دینے کی ضرورت نہیں `CO_OP_TRANSLATOR_MODEL_CLIENT`؛ Agent Framework پہلے سے طے شدہ بیک اینڈ ہے۔

چھوڑ دیں `ANTHROPIC_BASE_URL` Anthropic API کے لیے غیر متعین۔ اسے صرف تب سیٹ کریں جب کوئی حسبِ ضرورت اینڈ پوائنٹ استعمال کر رہے ہوں۔

`ANTHROPIC_MAX_TOKENS` پہلے سے طے شدہ قدر ہے `8192`، جس سے Meitei Mayek جیسے زیادہ ٹوکن استعمال کرنے والے اسکرپٹس کے لیے گنجائش رہتی ہے۔ اگر آپ کے ماڈل یا Anthropic سے مطابقت رکھنے والے اینڈ پوائنٹ میں آؤٹ پٹ کی حد اس سے کم ہو تو اسے کم کریں۔

## Azure AI Vision

تصویری ترجمے میں پہلے سے طے شدہ طور پر استعمال ہوتا ہے [Azure OpenAI پر GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)۔ یہ Terra چیٹ تعیناتی استعمال کرتا ہے یا، کسی مختلف متنی ماڈل کے لیے، اس نام کی تعیناتی استعمال کرتا ہے `gpt-6.1-terra`. حسبِ ضرورت تعیناتی کے لیے سیٹ کریں `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` ۔ OCR کی الگ keys پہلے سے طے شدہ ترتیب کو تبدیل نہیں کرتیں۔

الگ OCR کے لیے، اپنے موجودہ متنی فراہم کنندہ کے ساتھ Document Intelligence Read ترتیب دیں (Azure OpenAI، OpenAI یا Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

پرانے فراہم کنندہ کے لیے درکار ہے `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`۔ Microsoft، Image Analysis 4.0 کو اس تاریخ کو بند کر دے گا **25 ستمبر 2028**. [منتقلی کے مراحل دیکھیں](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

اگر تصویری ترجمے کے لیے `-img`, `images=True`منتخب کیا جائے، یا مواد کی قسم کا کوئی فلٹر نہ ہو، تو ٹول ترجمہ شروع ہونے سے پہلے Vision کی کنفیگریشن کی توثیق کرتا ہے۔

## اسناد کے متعدد سیٹ

کنفیگریشن کی تہہ، متغیرات کے نام کے آخر میں ایک ہی عددی لاحقہ لگا کر اسناد کے متعدد سیٹوں کو سپورٹ کرتی ہے:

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

ہر سیٹ مکمل ہونا چاہیے۔ ترجمہ آگے بڑھنے سے پہلے صحت کی جانچ ایک فعال سیٹ منتخب کرتی ہے۔

OpenAI اور Anthropic اسی لاحقے کے طریقۂ کار کو سپورٹ کرتے ہیں۔ اسناد کے سیٹ میں ہر متغیر کے لیے ایک ہی لاحقہ رکھیں، اختیاری اقدار سمیت، جیسے `OPENAI_BASE_URL_1` یا `ANTHROPIC_BASE_URL_1`.

## کمانڈ کے تقاضے

| کمانڈ یا API | LLM درکار | Vision درکار | نوٹس |
| --- | --- | --- | --- |
| `translate -md` | ہاں | نہیں | صرف Markdown کا ترجمہ کرتا ہے۔ |
| `translate -nb` | ہاں | نہیں | صرف نوٹ بکس کا ترجمہ کرتا ہے۔ |
| `translate -img` | ہاں | ہاں | صرف تصاویر کا ترجمہ کرتا ہے۔ |
| `translate` بغیر قسم کے فلیگز کے | ہاں | ہاں | پہلے سے طے شدہ موڈ میں Markdown، نوٹ بکس، اور تصاویر شامل ہیں۔ |
| `evaluate` | ہاں | نہیں | LLM کی جانچ استعمال کرتا ہے، الا یہ کہ `--fast` منتخب کیا جائے۔ |
| `migrate-links` | نہیں | نہیں | فراہم کنندہ کو کال کیے بغیر مقامی لنکس کی منتقلی کرتا ہے۔ |
| `co-op-review` | نہیں | نہیں | ترجمے کے ڈھانچے، تازگی، Markdown، نوٹ بکس، اور مقامی لنکس کی متعین جانچیں چلاتا ہے۔ |
| `run_translation(markdown=True)` | ہاں | نہیں | پروگرام کے ذریعے Markdown کا ترجمہ۔ |
| `run_translation(images=True)` | ہاں | ہاں | پروگرام کے ذریعے تصاویر کا ترجمہ۔ |
| `run_review(...)` | نہیں | نہیں | پروگرام کے ذریعے متعین جائزہ۔ |

## آؤٹ پٹ ڈائریکٹریز

متنی ترجمے کا ڈیفالٹ آؤٹ پٹ:

```text
translations/<language-code>/<source-relative-path>
```

ترجمہ شدہ تصاویر کا ڈیفالٹ آؤٹ پٹ:

```text
translated_images/<language-code>/<source-relative-path>
```

Python API ان ڈائریکٹریز کو تبدیل کر سکتی ہے، ان کے ذریعے `translations_dir` اور `image_dir`.
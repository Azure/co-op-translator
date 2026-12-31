# MCP سرور

Co-op Translator میں ایجنٹس، ایڈیٹرز اور MCP سے مطابقت رکھنے والے کلائنٹس کے لیے Model Context Protocol سرور شامل ہے۔

پہلے سے طے شدہ مقامی سیٹ اپ میں، صارفین الگ سرور کو دستی طور پر چلتا نہیں رکھتے۔ وہ اپنے MCP کلائنٹ کو تشکیل دیتے ہیں، اور کلائنٹ اسے شروع کرتا ہے `co-op-translator-mcp` خودکار طور پر `stdio` جب اسے Co-op Translator کے ٹولز درکار ہوں۔

اگر آپ CLI، Python API اور MCP کے درمیان انتخاب کر رہے ہیں، تو یہاں سے آغاز کریں: [اپنے کام کا طریقۂ کار منتخب کریں](workflows.md).

MCP اس وقت استعمال کریں جب کسی ایجنٹ یا ایڈیٹر کو براہِ راست Co-op Translator سے کام لینا ہو:

| صارف کا مقصد | MCP ٹولز |
| --- | --- |
| ایک Markdown دستاویز، نوٹ بک یا تصویر کا ترجمہ کریں | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| میزبان ایجنٹ کے ماڈل کی مدد سے Markdown یا نوٹ بک کے مواد کا ترجمہ کریں | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| آؤٹ پٹ کا راستہ منتخب کرنے کے بعد ترجمہ شدہ Markdown یا نوٹ بک کے لنکس دوبارہ لکھیں | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| CLI کی طرح پوری ریپوزٹری کا ترجمہ کریں | `run_translation`, `translate_project` |
| LLM اسناد کے بغیر ترجمہ شدہ آؤٹ پٹ کا جائزہ لیں | `run_review` |
| صلاحیتوں اور ماحول کی حالت کا معائنہ کریں | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

MCP سرور اسی عوامی Python API کو فراہم کرتا ہے جس کی دستاویزات یہاں ہیں: [Python API](api.md)۔ فراہم کنندہ پر مبنی ٹولز وہی تشکیل شدہ فراہم کنندگان استعمال کرتے ہیں جو CLI اور Python API استعمال کرتے ہیں۔ ایجنٹ کی مدد سے کام کرنے والے ٹولز، MCP میزبان ایجنٹ کے ترجمے کے لیے حصے تیار کرتے ہیں، پھر Co-op Translator کو استعمال کرتے ہوئے حتمی Markdown یا نوٹ بک دوبارہ تشکیل دیتے ہیں۔

## مرحلہ 1: Co-op Translator انسٹال اور تشکیل کریں

Co-op Translator کو اس Python ماحول میں انسٹال کریں جسے آپ کا MCP کلائنٹ استعمال کرے گا:

```bash
pip install co-op-translator
```

اس ریپوزٹری سے مقامی ترقی کے لیے، پیکیج کو قابلِ تدوین موڈ میں انسٹال کریں:

```bash
pip install -e .
```

ترجمے کا وہ موڈ منتخب کریں جسے آپ کا MCP کلائنٹ استعمال کرے گا:

| موڈ | اس مقصد کے لیے استعمال کریں | اسناد |
| --- | --- | --- |
| فراہم کنندہ پر مبنی | Co-op Translator کال کرتا ہے `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`، یا `run_translation`. | ترجمے کے لیے Azure OpenAI، OpenAI یا Anthropic درکار ہے۔ تصاویر کے ترجمے کے لیے تصویری فراہم کنندہ بھی درکار ہے۔ |
| ایجنٹ کی مدد سے | MCP میزبان ایجنٹ، واپس کیے گئے حصوں کا ترجمہ کرتا ہے `start_markdown_agent_translation` یا `start_notebook_agent_translation`. | Markdown یا نوٹ بک کے حصوں کے لیے Co-op Translator کے LLM فراہم کنندہ کی اسناد درکار نہیں۔ فی الحال ایجنٹ کی مدد سے موڈ میں تصاویر کا ترجمہ شامل نہیں ہے۔ |

اگر آپ Codex یا Claude Code جیسے ایجنٹ کے اندر Markdown یا نوٹ بک کے ترجمے سے آغاز کر رہے ہیں، تو ایجنٹ کی مدد سے موڈ استعمال کریں۔ فراہم کنندہ پر مبنی موڈ اس وقت استعمال کریں جب آپ چاہتے ہوں کہ Co-op Translator خود آپ کے تشکیل کردہ فراہم کنندگان کو کال کرے، تصاویر کا ترجمہ کر رہے ہوں، یا CLI کی طرح ریپوزٹری کی سطح پر ترجمہ چلا رہے ہوں۔

فراہم کنندہ پر مبنی کام کے طریقوں کے لیے ایک فراہم کنندہ تشکیل کریں:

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

تصاویر کے لیے پہلے سے طے شدہ فراہم کنندہ ہے [Azure OpenAI پر GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)۔ اس کے بجائے الگ OCR استعمال کرنے کے لیے، Document Intelligence Read کو یوں تشکیل دیں۔

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! نوٹ
    فی الحال ایجنٹ کی مدد سے موڈ میں Markdown اور نوٹ بک کے Markdown سیلز شامل ہیں۔ تصاویر کا ترجمہ اب بھی منتخب کردہ تصویری فراہم کنندہ کے ساتھ فراہم کنندہ پر مبنی تصویری پائپ لائن استعمال کرتا ہے۔

## مرحلہ 2: اپنا MCP کلائنٹ تشکیل کریں

عام مقامی `stdio` سیٹ اپ کے لیے، اپنے MCP کلائنٹ کی تشکیل میں Co-op Translator شامل کریں۔ کلائنٹ اس عمل کو خودکار طور پر شروع اور بند کرے گا۔

انسٹال شدہ پیکیج کی تشکیل:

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

Windows پر سورس چیک آؤٹ کی تشکیل:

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

macOS یا Linux پر سورس چیک آؤٹ کی تشکیل:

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

MCP کلائنٹ کی تشکیل میں تبدیلی کے بعد، کلائنٹ کو دوبارہ شروع کریں یا ری لوڈ کریں تاکہ وہ نیا سرور دریافت کر سکے۔

## مرحلہ 3: کلائنٹ میں سرور کی تصدیق کریں

MCP کلائنٹ سے دستیاب ٹولز کی فہرست دکھانے کو کہیں، یا پہلے صرف پڑھنے والے معاون ٹولز میں سے کسی ایک کو کال کریں:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

ابتدائی جانچ کے مفید طریقے:

| ٹول | کیا جانچنا ہے |
| --- | --- |
| `get_api_overview` | تصدیق کرتا ہے کہ سرور سے رابطہ ممکن ہے اور دستیاب کام کے طریقے دکھاتا ہے۔ |
| `list_supported_languages` | تصدیق کرتا ہے کہ پیکیج میں شامل زبان کا ڈیٹا لوڈ کیا جا سکتا ہے۔ |
| `get_configuration_status` | خفیہ اقدار ظاہر کیے بغیر LLM اور Vision فراہم کنندگان کی دستیابی کی تصدیق کرتا ہے۔ |

## مرحلہ 4: کام کا طریقۂ کار منتخب کریں

### انفرادی فائلوں یا دستاویزات کا ترجمہ کریں

مواد کے لیے فراہم کنندہ پر مبنی ٹولز اس وقت استعمال کریں جب MCP کلائنٹ کے پاس پہلے سے دستاویز کا مواد یا تصویر کا راستہ موجود ہو اور Co-op Translator کو تشکیل شدہ ترجمہ فراہم کنندگان کو کال کرنا ہو۔

Markdown کے لیے:

1. کال کریں `translate_markdown_content` کے ساتھ `document`, `language_code`، اور اختیاری طور پر `source_path`.
2. اگر ترجمہ شدہ نتیجہ Co-op Translator کے آؤٹ پٹ لے آؤٹ میں لکھا جائے گا، تو کال کریں `rewrite_markdown_paths`.
3. کلائنٹ کو حتمی نتیجہ لکھنے یا واپس کرنے دیں `content`.

نوٹ بکس کے لیے:

1. کال کریں `translate_notebook_content` نوٹ بک JSON اور `language_code`.
2. کے ساتھ کال کریں `rewrite_notebook_paths` اگر ترجمہ شدہ نوٹ بک کے لنکس کو ہدف کے راستے کے مطابق درست کرنا ہو۔
3. حتمی نوٹ بک JSON لکھیں یا واپس کریں۔

تصاویر کے لیے:

1. کال کریں `translate_image_content` کے ساتھ `image_path`, `language_code`، اور اختیاری `root_dir` یا `fast_mode`.
2. واپس کیے گئے `data_base64` کو پڑھیں اور `mime_type`.
3. اگر `output_path` فراہم کیا گیا ہو، تو ترجمہ شدہ تصویر بھی اسی راستے پر محفوظ ہو جاتی ہے۔

مواد کے ٹولز پروجیکٹ کی دریافت، میٹا ڈیٹا کی تازہ کاری، دستبرداری کے بیانات یا راستوں کی خودکار تبدیلی نہیں کرتے۔ اگر آپ چاہتے ہیں کہ میزبان ایجنٹ، Co-op Translator کے LLM فراہم کنندہ کی اسناد کے بغیر Markdown یا نوٹ بک کے حصوں کا ترجمہ کرے، تو ذیل میں ایجنٹ کی مدد سے کام کرنے کا طریقہ استعمال کریں۔

### میزبان ایجنٹ کے ماڈل سے ترجمہ کریں

ایجنٹ کی مدد سے کام کرنے والے ٹولز اس وقت استعمال کریں جب آپ چاہتے ہوں کہ MCP میزبان ایجنٹ، مثلاً کوئی کوڈنگ معاون، Co-op Translator کے لیے LLM فراہم کنندہ تشکیل دینے کے بجائے ترجمہ شدہ متن تیار کرے۔

گفتگو پر مبنی MCP کلائنٹ میں، عموماً آپ کو ٹول کا JSON خود لکھنے کی ضرورت نہیں ہوتی۔ ایجنٹ سے کہیں کہ ایجنٹ کی مدد سے کام کرنے کا طریقہ استعمال کرے:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

نوٹ بکس کے لیے بھی یہی طریقۂ کار استعمال کریں:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

اگر آپ کا MCP کلائنٹ سرور پرامپٹس کو سپورٹ کرتا ہے، تو استعمال کریں `agent_assisted_markdown_translation_prompt` تاکہ کلائنٹ وہی طریقۂ کار کی ہدایات لوڈ کر سکے۔

Markdown کے لیے:

1. کال کریں `start_markdown_agent_translation` کے ساتھ `document`, `language_code`، اور اختیاری طور پر `source_path`.
2. میزبان ایجنٹ میں واپس کیے گئے ہر حصے کا ترجمہ، حصے کی ہدایات کے مطابق کریں `prompt`.
3. کال کریں `finish_markdown_agent_translation` اصل `job` اور ترجمہ شدہ حصوں کے ساتھ، استعمال کرتے ہوئے `chunk_id` اور `translated_text`.
4. اگر مواد ترجمہ شدہ ہدف کے راستے پر لکھا جائے گا، تو کال کریں `rewrite_markdown_paths`.

نوٹ بکس کے لیے:

1. کال کریں `start_notebook_agent_translation` نوٹ بک JSON اور `language_code`.
2. میزبان ایجنٹ میں واپس کیے گئے ہر حصے کا ترجمہ کریں۔
3. کال کریں `finish_notebook_agent_translation` اصل `job` اور ترجمہ شدہ حصوں کے ساتھ۔
4. کال کریں `rewrite_notebook_paths` اگر ترجمہ شدہ نوٹ بک کے لنکس کو ہدف کے راستے کے مطابق درست کرنا ہو۔

ایجنٹ کی مدد سے کام کرنے والے ٹولز، Co-op Translator سے تشکیل شدہ LLM فراہم کنندہ کو کال نہیں کرتے۔ واپس کیے گئے حصوں کا ترجمہ کرنا میزبان ایجنٹ کی ذمہ داری ہے۔ Co-op Translator، Markdown کی حصوں میں تقسیم، پلیس ہولڈرز کا تحفظ، frontmatter کی دوبارہ تشکیل، نوٹ بک سیلز کی تبدیلی اور ترجمے کے بعد معمول پر لانے کا کام سنبھالتا ہے۔

### پوری ریپوزٹری کا ترجمہ کریں

استعمال کریں `run_translation` جب صارف چاہتا ہو کہ Co-op Translator، `translate` CLI کی طرح کام کرے۔

ریپوزٹری کا ترجمہ پہلے سے طے شدہ طور پر `dry_run=true` پر ہوتا ہے، تاکہ فائلوں میں تبدیلی سے پہلے ایجنٹ دائرۂ کار کا معائنہ کر سکے:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

نتیجے میں `run_translation` شامل ہوتا ہے، جس میں ورژن کے حامل `events` ایونٹس کی ایک
`co-op.translation.event.v1` صف موجود ہوتی ہے۔ MCP کلائنٹس کو ایسے فیلڈز استعمال کرنے چاہئیں جیسے
، `type`, `stage_key`, `completed`, `total`اور `current_path` کے بجائے
کیپچر کیے گئے کنسول متن کو پارس کریں۔ `json_events_path` کو بھی منتقل کریں تاکہ ان ایونٹس کو
NDJSON فائل میں بھی لکھا جا سکے۔

لکھنے کی اجازت دینے کے لیے، کال کرنے والے کو دونوں `dry_run=false` اور `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` کو `run_translation`.

### کے ساتھ مطابقت رکھنے والے متبادل کے طور پر ظاہر کیا گیا ہے

استعمال کریں `run_review` ایسی قابلِ تکرار جانچوں کے لیے جنہیں LLM یا Vision کی اسناد درکار نہیں:

!!! نوٹ "بیٹا"
    MCP بیٹا `run_review` API فراہم کرتا ہے۔ صرف پڑھنے والے جائزے کے کاموں کے لیے یہ محفوظ ہے، تاہم جائزے کی جانچیں اور مسئلوں کے اسکیما تبدیل ہو سکتے ہیں۔

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

دستیاب ہونے پر نتیجے میں کیپچر کیا گیا متنی آؤٹ پٹ اور جائزے کا منظم خلاصہ شامل ہوتا ہے۔

## سرور کو دستی طور پر چلانا

دستی طور پر چلانے کا مقصد عموماً ڈیبگنگ یا ایسے ٹرانسپورٹس ہیں جو طویل وقت تک چلنے والے سرورز کی طرح کام کرتے ہیں۔

پہلے سے طے شدہ stdio سرور کو ڈیبگ کریں:

```bash
co-op-translator-mcp
```

سورس چیک آؤٹ سے چلائیں:

```bash
python -m co_op_translator.mcp.server
```

طویل وقت تک چلنے والا HTTP یا SSE سرور چلائیں:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

مقامی ایڈیٹر اور ایجنٹ کے انضمام کے لیے، کلائنٹ کے زیرِ انتظام `stdio` مرحلہ 2 کی تشکیل کو ترجیح دیں۔

## ٹولز

| ٹول | مقصد | فائلیں لکھتا ہے |
| --- | --- | --- |
| `translate_markdown_content` | Markdown سٹرنگ کا ترجمہ کریں۔ | نہیں |
| `translate_notebook_content` | نوٹ بک JSON میں Markdown سیلز کا ترجمہ کریں۔ | نہیں |
| `translate_image_content` | ایک تصویر میں موجود متن کا ترجمہ کریں اور base64 تصویری ڈیٹا واپس کریں۔ | اختیاری، صرف اس وقت جب `output_path` فراہم کیا گیا ہو |
| `start_markdown_agent_translation` | Co-op Translator کی LLM اسناد کے بغیر میزبان ایجنٹ کے ترجمے کے لیے Markdown کے حصے تیار کریں۔ | نہیں |
| `finish_markdown_agent_translation` | میزبان ایجنٹ کے ترجمہ شدہ حصوں سے Markdown دوبارہ تشکیل دیں۔ | نہیں |
| `start_notebook_agent_translation` | میزبان ایجنٹ کے ترجمے کے لیے نوٹ بک کے Markdown سیلز کے حصے تیار کریں۔ | نہیں |
| `finish_notebook_agent_translation` | میزبان ایجنٹ کے ترجمہ شدہ حصوں سے نوٹ بک JSON دوبارہ تشکیل دیں۔ | نہیں |
| `rewrite_markdown_paths` | ترجمہ شدہ ہدف کے لیے Markdown کے متن اور frontmatter کے راستے دوبارہ لکھیں۔ | نہیں |
| `rewrite_notebook_paths` | نوٹ بک کے Markdown سیلز کے اندر راستے دوبارہ لکھیں۔ | نہیں |
| `run_translation` | CLI کی طرح پروجیکٹ کی سطح پر ترجمہ چلائیں۔ | ہاں، جب `dry_run=false` اور `confirm_write=true` |
| `translate_project` | کے ساتھ مطابقت رکھنے والا متبادل `run_translation`. | ہاں، جب `dry_run=false` اور `confirm_write=true` |
| `run_review` | قابلِ تکرار جائزے کی جانچیں چلائیں۔ | نہیں |
| `get_configuration_status` | راز ظاہر کیے بغیر تشکیل شدہ LLM اور Vision فراہم کنندگان کی اطلاع دیں۔ | نہیں |
| `list_supported_languages` | معاون ہدفی زبانوں کے کوڈز کی فہرست دیں۔ | نہیں |
| `get_api_overview` | دستیاب MCP کام کے طریقوں اور ٹولز کی وضاحت کریں۔ | نہیں |

## وسائل

| وسیلے کا URI | مقصد |
| --- | --- |
| `co-op://api` | کام کے طریقوں اور ٹولز کا JSON جائزہ۔ |
| `co-op://supported-languages` | معاون زبان کے کوڈز کی JSON فہرست۔ |
| `co-op://configuration` | راز کے بغیر فراہم کنندگان کی دستیابی کا JSON خلاصہ۔ |

## پرامپٹس

| پرامپٹ | مقصد |
| --- | --- |
| `translate_markdown_document_prompt` | مواد کے ترجمے اور اختیاری راستہ نویسی کے ذریعے MCP کلائنٹ کی رہنمائی کریں۔ |
| `agent_assisted_markdown_translation_prompt` | Co-op Translator کے LLM فراہم کنندہ کی اسناد کے بغیر، میزبان ایجنٹ سے Markdown کے ترجمے کے ذریعے MCP کلائنٹ کی رہنمائی کریں۔ |
| `translate_repository_prompt` | پہلے ڈرائی رن کے ساتھ ریپوزٹری کے ترجمے میں MCP کلائنٹ کی رہنمائی کریں۔ |

## کاپی پیسٹ کی مثالیں

Markdown مواد کا ترجمہ کریں:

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

ترجمہ شدہ Markdown لنکس دوبارہ لکھیں:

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

میزبان ایجنٹ کے ماڈل سے Markdown کا ترجمہ کریں:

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

میزبان ایجنٹ کی جانب سے واپس کیے گئے ہر حصے کا ترجمہ کرنے کے بعد، کام مکمل کرنے کے لیے مکمل `job` آبجیکٹ استعمال کریں جو `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

نے واپس کیا ہے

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

## ریپوزٹری کے ترجمے کا پیش منظر:

| مسئلہ | کیا آزمایا جائے |
| --- | --- |
| MCP کلائنٹ کو نہیں مل رہا `co-op-translator-mcp`. | Python کے قابلِ عمل فائل کا مطلق راستہ استعمال کریں اور `["-m", "co_op_translator.mcp.server"]` سورس چیک آؤٹ کی تشکیل استعمال کریں۔ |
| سرور فہرست میں موجود ہے لیکن ترجمہ ناکام ہو رہا ہے۔ | کال کریں `get_configuration_status` اور تصدیق کریں کہ LLM فراہم کنندہ دستیاب ہے۔ |
| آپ فراہم کنندہ کی اسناد کے بغیر Markdown یا نوٹ بک کا ترجمہ چاہتے ہیں۔ | استعمال کریں `start_markdown_agent_translation` / `finish_markdown_agent_translation` یا نوٹ بک کے مساوی ٹولز تاکہ میزبان ایجنٹ حصوں کا ترجمہ کرے۔ |
| تصویر کا ترجمہ ناکام ہو رہا ہے۔ | منتخب تصویری فراہم کنندہ کی اسناد چیک کریں اور کال کریں `get_configuration_status`. |
| ریپوزٹری کا ترجمہ فائلیں نہیں لکھ رہا۔ | سیٹ کریں `dry_run=false` اور `confirm_write=true` صرف صارف کی واضح منظوری کے بعد۔ |
| کلائنٹ کی تشکیل میں تبدیلیاں نظر نہیں آ رہیں۔ | MCP کلائنٹ کو دوبارہ شروع کریں یا ری لوڈ کریں۔ |

## حفاظتی نوٹس

- MCP ٹول کالز کو میزبان ایپلیکیشن کا ماڈل کنٹرول کرتا ہے، اس لیے ریپوزٹری کا ترجمہ پہلے سے طے شدہ طور پر ڈرائی رن ہوتا ہے۔
- مکمل ریپوزٹری کا ترجمہ بہت سی فائلیں بنا، اپ ڈیٹ یا حذف کر سکتا ہے۔ مقرر کرنے سے پہلے صارف کی واضح منظوری لازمی لیں `confirm_write=true`.
- کنفیگریشن اسٹیٹس ٹول کبھی بھی API کیز، اینڈ پوائنٹس یا دیگر خفیہ اقدار واپس نہیں کرتا۔
- تصویر کے ترجمے سے base64 تصویر کا ڈیٹا ملتا ہے۔ بڑی تصاویر سے ٹول کے جوابات بھی بڑے ہو سکتے ہیں۔
- ایجنٹ کی مدد سے چلنے والے ٹولز، ماخذ کے حصے اور پرامپٹس MCP ہوسٹ کو بھیجتے ہیں۔ انہیں صرف ایسے مواد کے ساتھ استعمال کریں جسے صارف اس ہوسٹ ایجنٹ ماڈل کو بھیجنے پر آمادہ ہو۔
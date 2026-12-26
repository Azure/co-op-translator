# ورک فلو کمانڈز

پروجیکٹ کے Python ماحول میں اور سورس روٹ سے کمانڈز چلائیں،
جب تک کوئی روٹ واضح طور پر فراہم نہ کیا گیا ہو۔ مثال میں دی گئی زبانوں کو
صارف کی منتخب کردہ زبانوں سے بدلیں۔

## ریپوزٹری کا ترجمہ اور ہم وقت سازی

ڈیفالٹ `translations/<lang>/` لے آؤٹ میں Markdown اور نوٹ بکس کے لیے:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

صرف `-md` استعمال کریں جب نوٹ بکس دائرۂ کار سے باہر ہوں۔ مواد کی قسم کا فلیگ دیے بغیر،
ترجمے میں تصاویر بھی شامل ہوتی ہیں اور Vision کی تشکیل درکار ہوتی ہے۔
جائزے کا CLI Markdown اور نوٹ بکس دونوں کو ایک ساتھ چیک کرتا ہے؛ `run_review` کو
استعمال کریں جب محدود دائرے کا جائزہ درکار ہو۔ جائزہ غلطیاں ملنے پر غیر صفر ایگزٹ
Python کے ذریعے چلانے پر غلطی اٹھاتا ہے۔ غلطیاں ملنے پر `RuntimeError` رپورٹ کردہ مسائل کا معائنہ کریں، اس سے پہلے کہ اسے عمل درآمد کی ناکامی سمجھیں۔
رپورٹ کردہ مسائل کا معائنہ کریں، اس سے پہلے کہ اسے عمل درآمد کی ناکامی سمجھیں۔

دوسری کمانڈ فراہم کنندہ کو کال کرتی ہے اور فائلیں لکھتی ہے۔ عام آرکیسٹریشن
README کی زبانوں کی جدولیں بھی اپ ڈیٹ کر سکتی ہے، پرانے زبان کے فولڈرز منتقل کر سکتی ہے، اور
یتیم تراجم صاف کر سکتی ہے۔ حتمی فرق کا معائنہ کریں۔ `-y` تعامل پر مبنی
اشاروں کو ہٹاتا ہے؛ یہ صارف کی اجازت کا دائرہ نہیں بڑھاتا۔

ساختہ پیش رفت میں `co-op.translation.event.v1`. پڑھیں `type`, `stage_key`,
`language`, `current_path`, `completed`، اور `total` جب موجود ہو۔ تعدادیں
ہر مرحلے کے لیے مخصوص ہوتی ہیں۔ صرف آخری ایونٹ نہیں، بلکہ خرابیوں اور حتمی جائزے کا بھی معائنہ کریں۔
`--dry-run` ایونٹ فائل نہیں لکھتا۔

حسب ضرورت لے آؤٹس کے لیے عوامی API استعمال کریں۔ یہ نئے
CLI آؤٹ پٹ ڈائریکٹری فلیگز پر انحصار کیے بغیر کام کرتا ہے:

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

حسب ضرورت لے آؤٹس کا احتیاط سے جائزہ لیں: اگر کوئی تشخیصی عمل تیار کردہ تراجم کو
سورس فائلیں سمجھے تو تعداد کی تشریح سے پہلے دریافت اور اخراج کے قواعد کا معائنہ کریں۔
جائزہ پاس کرانے کے لیے تراجم حذف نہ کریں اور نہ ہی انتباہات کی پوری قسم کو دبائیں۔

موجودہ MCP کے لیے، `run_translation` کو انہی ترتیبات کے ساتھ اور
`dry_run=true`استعمال کریں۔ پہلے سے مجاز کام انجام دینے کے لیے، `dry_run=false` اور
`confirm_write=true`ترتیب دیں۔ `ok`, `error`کا معائنہ کریں، اور `events`۔ `run_review`
اس کے بعد استعمال کریں۔ ٹول کے نام میزبان کے لحاظ سے مختلف نامی جگہ استعمال کر سکتے ہیں۔

## ایجنٹ کی مدد سے Markdown

عوامی Python API اور MCP میں تیاری کے لیے ایک ہی/مکمل کرنے کا معاہدہ استعمال ہوتا ہے۔ Python میں،
اگر الگ الگ کمانڈز کو حالت شیئر کرنی ہو تو جاب اور ترجمہ شدہ حصوں کو UTF-8 JSON کے طور پر محفوظ کریں، سورس اسکین سے باہر،
کیونکہ شیل کے مختلف پراسیسز کے درمیان جاب کی حالت صرف میموری میں محفوظ نہ رکھیں۔
کیونکہ شیل کے مختلف پراسیسز کے درمیان جاب کی حالت صرف میموری میں محفوظ نہ رکھیں۔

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

`source_text` اور `completed_translations` میزبان ایجنٹ کی فراہم کردہ اصل اور حقیقی
تراجم ہیں۔ یہ خودکار فراہم کنندہ لوپ نہیں ہیں۔ اگر منزل کے باعث نسبتی راستے بدل جائیں تو محفوظ کرنے سے پہلے
کو کال کریں `rewrite_markdown_paths`
اور دوبارہ لکھی گئی کوڈ مثالوں کا معائنہ کریں:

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

MCP کے ساتھ، مکمل اصل `job` اور ترجمہ شدہ حصے
`finish_markdown_agent_translation`کو بھیجیں، پھر واپس کردہ `content`.

## ایجنٹ کی مدد سے نوٹ بکس

اس کے بجائے `start_notebook_agent_translation(notebook, language_code, source_path)` اور
`finish_notebook_agent_translation(job, translated_chunks)` استعمال کریں۔ واپس کیے گئے
Markdown سیل کے حصوں کا ترجمہ کریں۔ سیل IDs، کوڈ، آؤٹ پٹس، عمل درآمد کی تعداد اور نوٹ بک کا میٹا ڈیٹا برقرار رکھیں۔
بدلے ہوئے راستوں کے لیے استعمال کریں۔ `rewrite_notebook_paths` بدلے ہوئے راستوں کے لیے۔
مکمل کرنے کے نتیجے میں JSON سٹرنگ محفوظ ہوتی ہے `result["notebook"]`میں؛ Markdown
استعمال کرتا ہے `result["content"]`کا معائنہ کریں `result["warnings"]`JSON پارس کریں، اور غیر Markdown سیلز کا سورس کے ساتھ موازنہ کریں۔
JSON پارس کریں، اور غیر Markdown سیلز کا سورس کے ساتھ موازنہ کریں۔

## تشکیل اور موجودہ حوالہ

موجودہ تشکیل استعمال کریں۔ ریپوزٹری کے بیچز کے لیے Azure OpenAI، OpenAI یا
Anthropic کی اسناد درکار ہیں؛ تصویر کے متن کے لیے Azure AI Vision بھی درکار ہے۔ اوپر بیان کردہ میزبان
ایجنٹ موڈ میں فراہم کنندہ کی یہ اسناد استعمال نہیں ہوتیں۔

- [فراہم کنندہ کی تشکیل](https://azure.github.io/co-op-translator/configuration/)
- [Python API](https://azure.github.io/co-op-translator/api/)
- [MCP کی ترتیب اور ٹولز](https://azure.github.io/co-op-translator/mcp/)
- [CLI حوالہ](https://azure.github.io/co-op-translator/cli/)

جب رویہ مختلف ہو تو نصب شدہ ورژن کی مدد اور ان حوالوں سے رجوع کریں۔
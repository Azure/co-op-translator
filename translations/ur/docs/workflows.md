# اپنا ورک فلو منتخب کریں

Co-op Translator کو تین طریقوں سے استعمال کیا جا سکتا ہے: CLI، Python API، اور MCP سرور۔ ان تینوں میں ترجمے کی یکساں صلاحیتیں ہیں، لیکن ہر ایک مختلف ورک فلو کے لیے موزوں ہے۔

یہ صفحہ اس وقت استعمال کریں جب آپ فیصلہ کر رہے ہوں کہ کہاں سے آغاز کرنا ہے۔

**اگر آپ ترجموں میں خود تبدیلیاں کرتے ہیں:** تو پہلے سے طے شدہ CLI اور Actions ورک فلو تبدیل شدہ ماخذ فائلوں کا مکمل ترجمہ دوبارہ کرتے ہیں، اس لیے ان فائلوں میں آپ کے لکھے ہوئے الفاظ مٹ سکتے ہیں۔ اپ ڈیٹ قبول کرنے سے پہلے فرق کا جائزہ لیں۔ قبول شدہ ترامیم کو Markdown کی بلاک سطح پر برقرار رکھنے کے لیے اختیاری [Python API ترجمہ اسٹیٹ فراہم کنندہ](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## فوری فیصلہ

| اگر آپ چاہتے ہیں کہ... | یہ استعمال کریں | یہاں سے آغاز کریں |
| --- | --- | --- |
| ٹرمینل سے کسی ریپوزٹری کا ترجمہ کریں یا اس کا جائزہ لیں | CLI | [CLI حوالہ](cli.md) |
| کسی Python اسکرپٹ، سروس، نوٹ بک، یا CI جاب میں ترجمہ شامل کریں | Python API | [Python API](api.md) |
| کسی AI ایجنٹ سے ریپوزٹری کی دستاویزات کا ترجمہ یا ہم وقت سازی کروائیں | ایجنٹ اسکل | [AI ایجنٹ ورک فلو](agents.md) |
| کسی ایڈیٹر یا MCP سے مطابقت رکھنے والے کلائنٹ کو ترجمے کے ٹولز استعمال کرنے دیں | MCP سرور | [MCP سرور](mcp.md) |
| اپنی ایپ میں پہلے سے لوڈ کردہ کسی ایک Markdown دستاویز، نوٹ بک، یا تصویر کا ترجمہ کریں | Python API یا MCP سرور | [Python API](api.md) یا [MCP سرور](mcp.md) |
| معیاری آؤٹ پٹ فولڈرز اور میٹا ڈیٹا کے ساتھ پوری ریپوزٹری کا ترجمہ کریں | CLI یا `run_translation` | [CLI حوالہ](cli.md) یا [Python API](api.md) |

## CLI کب استعمال کریں

CLI منتخب کریں جب کوئی شخص یا CI جاب شیل سے ریپوزٹری کے ترجمے کا عمل چلا رہا ہو۔

جب آپ چاہتے ہوں کہ Co-op Translator پروجیکٹ فائلیں تلاش کرے، ترجمہ شدہ آؤٹ پٹ بنائے، پروجیکٹ کی ترتیب برقرار رکھے، میٹا ڈیٹا اپ ڈیٹ کرے، اور جائزے کے کمانڈز چلائے، تو CLI سب سے براہِ راست راستہ ہے۔

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

یہ مثال Markdown اور نوٹ بکس کا ترجمہ کرتی ہے۔ شامل کریں `-img` صرف ترتیب دینے کے بعد [تصویر فراہم کرنے والا](configuration.md#azure-ai-vision)۔ صرف Markdown کے ساتھ پہلی بار چلانے کے لیے، ان مراحل پر عمل کریں: [آپ کا پہلا ترجمہ](first-translation.md).

یہ ان صورتوں کے لیے موزوں ہے:

- آپ اپنے ٹرمینل سے کسی ریپوزٹری کا ترجمہ کر رہے ہیں۔
- آپ CI یا ریلیز ورک فلو کے لیے بار بار چلائی جا سکنے والی کمانڈ چاہتے ہیں۔
- آپ کو پروجیکٹ کی فائلیں تلاش کرنے، آؤٹ پٹ کے راستے مقرر کرنے، میٹا ڈیٹا سنبھالنے، صفائی کرنے، اور جائزے کے لیے بلٹ اِن سہولتیں درکار ہیں۔
- آپ Python کوڈ لکھنے کے بجائے کمانڈ انٹرفیس کو ترجیح دیتے ہیں۔

## Python API کب استعمال کریں

Python API منتخب کریں جب آپ چاہتے ہوں کہ آپ کا اپنا کوڈ ورک فلو کو کنٹرول کرے۔

یہ API ایپلیکیشنز، آٹومیشن اسکرپٹس، نوٹ بکس، سروسز، اور حسبِ ضرورت پائپ لائنز کے لیے مفید ہے۔ یہ آپ کو انفرادی فائلوں کے لیے مواد کے ترجمے کی نچلی سطح کی APIs استعمال کرنے، یا CLI جیسی ریپوزٹری سطح کی آرکیسٹریشن چلانے کی سہولت دیتی ہے۔

ایک Markdown دستاویز کا ترجمہ کریں اور طے کریں کہ اسے کہاں محفوظ کرنا ہے:

```python
import asyncio
from pathlib import Path

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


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
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

Python سے ریپوزٹری کا ترجمہ چلائیں:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    notebook=True,
    images=False,
    dry_run=True,
)
```

یہ ان صورتوں کے لیے موزوں ہے:

- آپ کی ایپلیکیشن پہلے ہی فائلیں، بفرز، نوٹ بکس، یا تصویر کے بائٹس پڑھتی ہے۔
- آپ کو حسبِ ضرورت توثیق، اسٹوریج، لاگنگ، دوبارہ کوشش، یا منظوری کے عمل درکار ہیں۔
- آپ پوری ریپوزٹری پر عمل کیے بغیر ایک دستاویز، نوٹ بک، یا تصویر کا ترجمہ کرنا چاہتے ہیں۔
- آپ ریپوزٹری کا ترجمہ کرنا چاہتے ہیں، لیکن شیل کمانڈ کے بجائے Python آٹومیشن سے۔

## MCP سرور کب استعمال کریں

MCP سرور منتخب کریں جب آپ چاہتے ہوں کہ کوئی ایجنٹ، ایڈیٹر، یا MCP سے مطابقت رکھنے والا کلائنٹ Co-op Translator کے ٹولز استعمال کرے۔

معمول کے مقامی سیٹ اپ میں، صارف کو سرور دستی طور پر چلاتے رہنے کی ضرورت نہیں ہوتی۔ MCP کلائنٹ اسے شروع کرتا ہے `co-op-translator-mcp` کے ذریعے `stdio` جب اسے ٹولز کی ضرورت ہوتی ہے۔

ایجنٹ کے ذریعے سنبھالی جا سکنے والی صارف کی درخواستوں کی مثالیں:

- "اس Markdown فائل کا کوریائی میں ترجمہ کریں اور لنکس درست رکھیں۔"
- "اس Markdown فائل کا کوریائی میں ترجمہ کریں، ایجنٹ کی مدد سے MCP ورک فلو استعمال کریں، اور ترجمہ شدہ حصوں کے لیے اپنا ماڈل استعمال کریں۔"
- "اس نوٹ بک کا کوریائی میں ترجمہ کریں، کوڈ سیلز برقرار رکھیں، اور نوٹ بک دوبارہ بنانے کے لیے Co-op Translator MCP استعمال کریں۔"
- "اس تصویر کے متن کا جاپانی میں ترجمہ کریں اور نتیجہ محفوظ کریں۔"
- "ہسپانوی میں ریپوزٹری کے ترجمے کا خشک تجربہ چلائیں اور مجھے بتائیں کہ کیا تبدیلیاں ہوں گی۔"
- "جائزہ لیں کہ آیا کوریائی ترجمے کا آؤٹ پٹ تازہ ترین ہے۔"

Markdown اور نوٹ بکس کے لیے MCP دو طریقوں سے کام کر سکتا ہے:

| طریقہ | کب استعمال کریں | اہم ٹولز |
| --- | --- | --- |
| ایجنٹ کی مدد سے | MCP ہوسٹ ایجنٹ کو Co-op Translator کے LLM فراہم کنندہ کی اسناد کے بغیر، اپنے ماڈل سے حصوں کا ترجمہ کرنا چاہیے۔ | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| فراہم کنندہ کے ذریعے | Co-op Translator کو براہِ راست Azure OpenAI، OpenAI، یا Anthropic استعمال کرنا چاہیے۔ | `translate_markdown_content`, `translate_notebook_content` |

MCP کے ذریعے فراہم کنندہ استعمال کرنے والے Markdown ٹول کال کی شکل:

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Setup\n\nInstall Co-op Translator first.",
    "language_code": "ko",
    "options": {
      "source_path": "docs/setup.md"
    }
  }
}
```

MCP تصویر ٹول کال کی شکل:

```json
{
  "tool": "translate_image_content",
  "arguments": {
    "image_path": "assets/architecture.png",
    "language_code": "ko",
    "output_path": "translated_images/ko/assets/architecture.png"
  }
}
```

MCP کے ذریعے ریپوزٹری کا ترجمہ بطورِ طے شدہ خشک تجربہ ہوتا ہے:

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": ["ko"],
    "translate_markdown": true,
    "translate_notebooks": true,
    "translate_images": false,
    "dry_run": true
  }
}
```

یہ ان صورتوں کے لیے موزوں ہے:

- آپ کسی ایجنٹ یا ایڈیٹر کے اندر قدرتی زبان میں ترجمے کا ورک فلو چاہتے ہیں۔
- آپ Markdown یا نوٹ بک کا ایسا ترجمہ چاہتے ہیں جس میں میزبان ایجنٹ کا ماڈل تیار کردہ حصوں کا ترجمہ کرے۔
- آپ چاہتے ہیں کہ ایجنٹ پوری ریپوزٹری کے بجائے منتخب مواد کا ترجمہ کرے۔
- آپ ریپوزٹری کی تمام فائلوں میں تبدیلیاں کرنے سے پہلے منظوری کا مرحلہ چاہتے ہیں۔
- آپ ایسا واحد انٹرفیس چاہتے ہیں جو Markdown، نوٹ بک، تصویر، جائزے، اور راستے دوبارہ لکھنے کے ٹولز فراہم کرے۔

## یہ ایک دوسرے کے ساتھ کیسے کام کرتے ہیں

ریپوزٹریز کا ترجمہ کرنے والے افراد کے لیے CLI بہترین ڈیفالٹ انتخاب ہے۔ جب ورک فلو آپ کے کوڈ کے کنٹرول میں ہو تو Python API بہترین ہے۔ جب ورک فلو کسی ایجنٹ یا ایڈیٹر کے کنٹرول میں ہو تو MCP سرور بہترین ہے۔

تینوں طریقے ایک ہی عوامی Co-op Translator API استعمال کرتے ہیں، اس لیے آپ CLI سے آغاز کر سکتے ہیں، بعد میں Python کے ذریعے آٹومیشن کر سکتے ہیں، اور ایجنٹ کے ذریعے چلنے والے ورک فلو کی ضرورت پڑنے پر وہی صلاحیتیں MCP کلائنٹس کو فراہم کر سکتے ہیں۔
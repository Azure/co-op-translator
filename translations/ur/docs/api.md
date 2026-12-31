# Python API

مستحکم عوامی Python API یہاں سے ایکسپورٹ کیا جاتا ہے `co_op_translator.api`۔ زیادہ تر انضمامات ان میں سے ایک طریقۂ کار استعمال کرتے ہیں:

| منظرنامہ | اس صورت میں استعمال کریں | اہم APIs |
| --- | --- | --- |
| انفرادی فائلوں یا دستاویزات کا ترجمہ | آپ کی ایپلیکیشن اصل مواد پڑھتی ہے، ترجمے کے لیے Co-op Translator کو کال کرتی ہے اور طے کرتی ہے کہ نتیجہ کہاں محفوظ کرنا ہے۔ | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| میزبان ایجنٹ کے ترجمے کے لیے مواد تیار کریں | آپ کا MCP میزبان یا ایپلیکیشن ماڈل حصوں کا ترجمہ کرے گا، جبکہ Co-op Translator حصے بنانے اور دوبارہ جوڑنے کا کام سنبھالے گا۔ | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| پوری ریپوزٹری کا ترجمہ | آپ چاہتے ہیں کہ Python API، CLI کی طرح دریافت، آؤٹ پٹ پاتھ، میٹا ڈیٹا، صفائی اور فائلیں لکھنے کا کام سنبھالے۔ | `run_translation` |

ان کے تحت زیادہ تر نچلی سطح کے ماڈیولز `core`, `config`, `review`، اور `utils` ان API انٹری پوائنٹس کے زیر استعمال نفاذ کی تفصیلات ہیں۔

MCP کلائنٹس اسی عوامی API کو اس کے ذریعے استعمال کرتے ہیں: [MCP سرور](mcp.md)۔ Python کو براہ راست کال کرتے وقت یہ صفحہ استعمال کریں، اور Co-op Translator کو کسی ایجنٹ یا ایڈیٹر کے لیے دستیاب کرتے وقت MCP گائیڈ استعمال کریں۔ اگر آپ CLI، Python API اور MCP کے درمیان انتخاب کر رہے ہیں تو یہاں سے شروع کریں: [اپنا طریقۂ کار منتخب کریں](workflows.md).

## پہلی بار API استعمال کرنے کا طریقہ

اگر آپ Python کوڈ سے Co-op Translator کو کال کر رہے ہیں تو یہاں سے شروع کریں:

1. ایک LLM فراہم کنندہ کو اس طرح کنفیگر کریں جیسے یہاں بیان کیا گیا ہے: [کنفیگریشن](configuration.md)، الا یہ کہ آپ صرف میزبان ایجنٹ کے ترجمے کے لیے Markdown یا نوٹ بک کے حصے تیار کر رہے ہوں۔
2. فیصلہ کریں کہ آیا آپ کی ایپلیکیشن فائل I/O کی ذمہ دار ہے۔
3. جب آپ کی ایپلیکیشن انفرادی فائلیں پڑھتی اور لکھتی ہو تو مواد کے APIs استعمال کریں۔
4. استعمال کریں `run_translation` جب Co-op Translator کو CLI کی طرح ریپوزٹری پر کارروائی کرنی ہو۔
5. استعمال کریں `run_review` ترجمے کے بعد، اگر آپ کو خودکاری میں متعین جانچوں کی ضرورت ہو۔

| مقصد | شروع کرنے کے لیے API |
| --- | --- |
| ایک Markdown سٹرنگ یا فائل کا ترجمہ | `translate_markdown_content` |
| ایک نوٹ بک پے لوڈ کا ترجمہ | `translate_notebook_content` |
| ایک تصویر کا ترجمہ | `translate_image_content` |
| میزبان ایجنٹ سے Markdown یا نوٹ بک کے حصوں کا ترجمہ کروائیں | `start_markdown_agent_translation` یا `start_notebook_agent_translation` |
| آؤٹ پٹ پاتھ منتخب کرنے کے بعد ترجمہ شدہ لنکس دوبارہ لکھیں | `rewrite_markdown_paths` یا `rewrite_notebook_paths` |
| پوری ریپوزٹری کا ترجمہ | `run_translation` |
| ترجمہ شدہ آؤٹ پٹ کا جائزہ | `run_review` |

## منظرنامہ 1: انفرادی فائلوں یا دستاویزات کا ترجمہ

یہ طریقۂ کار اس وقت استعمال کریں جب آپ کے پاس پہلے سے فائل، ایڈیٹر بفر، نوٹ بک پے لوڈ، MCP درخواست یا حسب ضرورت پائپ لائن ان پٹ ہو۔ آپ کا کوڈ فائل I/O کا ذمہ دار ہے:

1. اصل مواد پڑھیں۔
2. مواد کا ترجمہ کرنے والے API کو کال کریں۔
3. اگر ترجمہ شدہ مواد کسی پروجیکٹ کے ترجمہ فولڈر میں لکھا جائے گا تو اختیاری طور پر پاتھ دوبارہ لکھنے والے API کو کال کریں۔
4. اپنی ایپلیکیشن سے نتیجہ محفوظ کریں یا واپس کریں۔

مواد کا ترجمہ کرنے والے APIs پروجیکٹ کی دریافت نہیں کرتے، میٹا ڈیٹا نہیں لکھتے، ڈسکلیمر شامل نہیں کرتے اور لنکس خودکار طور پر دوبارہ نہیں لکھتے۔

### Markdown فائل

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

اگر ترجمہ شدہ Markdown، Co-op Translator پروجیکٹ کے لے آؤٹ میں نہیں رکھا جائے گا تو چھوڑ دیں `rewrite_markdown_paths` اور ترجمہ شدہ سٹرنگ براہ راست محفوظ کریں۔

### نوٹ بک فائل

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

`translate_notebook_content` Markdown سیلز کا ترجمہ کرتا ہے اور غیر Markdown سیلز کو برقرار رکھتا ہے۔ پاتھ صرف Markdown سیلز میں دوبارہ لکھے جاتے ہیں۔

### تصویری فائل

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

`translate_image_content` اصل تصویر پڑھتا ہے اور رینڈر شدہ نتیجہ واپس کرتا ہے: `PIL.Image.Image`۔ یہ ترجمہ شدہ تصویر کا میٹا ڈیٹا نہیں لکھتا۔

## منظرنامہ 2: پوری ریپوزٹری کا ترجمہ

یہ طریقۂ کار اس وقت استعمال کریں جب آپ چاہتے ہوں کہ Python API اس کی طرح کام کرے: `translate` CLI۔ `run_translation` معاونت یافتہ فائلیں دریافت کرتا ہے، منتخب مواد کی اقسام کا ترجمہ کرتا ہے، پاتھ دوبارہ لکھتا ہے، آؤٹ پٹ فائلیں اور میٹا ڈیٹا لکھتا ہے اور صفائی جیسے ترجمے کی دیکھ بھال کے کام انجام دیتا ہے۔

`run_translation` پروجیکٹ کی کارروائی ترتیب دینے کے لیے ترجیحی انٹری پوائنٹ ہے۔ `translate_project` اسی رویے کے ساتھ مطابقت کے لیے متبادل نام کے طور پر ایکسپورٹ کیا جاتا ہے۔

موجودہ ریپوزٹری کی Markdown فائلوں کا کورین اور جاپانی میں ترجمہ کریں:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

کسی مخصوص پروجیکٹ روٹ سے صرف نوٹ بکس کا ترجمہ کریں:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

فائلیں لکھے بغیر ترجمے کے حجم کا پیش نظارہ کریں:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

ایجنٹ رن کے لیے واضح ماخذ، آؤٹ پٹ، دریافت اور سیاق و سباق کی ترتیبات استعمال کریں:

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

`source` اور `output` ان کے متبادل نام ہیں: `root_dir` اور `translations_dir`.
مشترکہ پاتھ ریزولور خودکار طور پر اس آؤٹ پٹ ڈائریکٹری کو خارج کرتا ہے
جو ماخذ کے اندر واقع ہو۔ سیاق و سباق کی سٹرنگ یا UTF-8 سیاقی فائل
نحو کو برقرار رکھنے کے لازمی اصولوں کے بعد اور اصل مواد سے پہلے داخل کی جاتی ہے۔

ترجمے کے ہر مرحلے میں ٹیکسٹ فائلوں کا بیک وقت ترجمہ کریں:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` ایک مثبت عدد صحیح ہونا چاہیے اور اس کی طے شدہ قدر ہے `1`۔ یہ فعال
فائل/زبان جابز کی تعداد محدود کرتا ہے، جن میں پرانے ترجمے اور صرف README والی زبانیں بھی شامل ہیں۔
تصاویر کی موجودہ بیک وقت کارروائی برقرار رہتی ہے، اور روٹس اور گروپس اب بھی
ترتیب وار چلتے ہیں۔ اپنے فراہم کنندہ کے کوٹے کے مطابق حد منتخب کریں؛ یہ
فی منٹ درخواستوں کی شرح محدود کرنے والا ٹول نہیں ہے۔ جابز کے بے ترتیب مکمل ہونے پر بھی نتائج اپنی متعلقہ ان پٹ
فائل/زبان کی جوڑی سے وابستہ رہتے ہیں۔

انضمام کے لیے پیش رفت کے ساختہ ایونٹس ریکارڈ کریں:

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

ایونٹس یہ ورژن شدہ اسکیما استعمال کرتے ہیں: `co-op.translation.event.v1`۔ انضمامات کو
مستحکم فیلڈز پر انحصار کرنا چاہیے، مثلاً `type` اور `stage_key`، نہ کہ انسانوں کے لیے دکھائے جانے والے
کنسول متن یا `stage_label`پر۔ ہر ایونٹ میں شامل ہیں `schema`, `type`,
`run_id`، اور `timestamp`؛ قسم کے لحاظ سے مخصوص فیلڈز میں فائل اور زبان،
دوبارہ کوشش کا بلاک اور کوشش، مرحلے کی پیش رفت، تخمینے، اور آخر میں ترجمہ شدہ اور
ناکام فائلوں کی تعداد شامل ہیں۔ ایونٹس میں فراہم کنندہ کی اسناد، پرامپٹس یا
ترجمہ شدہ دستاویزات کا مواد شامل نہیں ہوتا۔

جب `plan_json_path` سیٹ ہو تو منصوبہ استعمال کرتا ہے
`co-op.translation.plan.v1`۔ یہ حل شدہ پاتھ، شامل اور خارج کرنے کے
پیٹرنز، زبانیں، نئی/پرانی/موجودہ فائل-زبان کی جوڑیاں، تخمینے اور
آیا فراہم کنندہ تک رسائی درکار ہے، ریکارڈ کرتا ہے۔ متعدد روٹس والے منصوبے میں `plans`
ہر روٹ کے ریکارڈز کی ایک ارے ہوتی ہے۔

ایک کال میں مواد کے متعدد روٹس کا ترجمہ کریں:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

ترجمے واضح آؤٹ پٹ گروپس میں لکھیں:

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

جب ہر زبان کے اندر ایک ذیلی ڈائریکٹری ہونی چاہیے تو ہر زبان کے لیے پلیس ہولڈر استعمال کریں:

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

اگر ان میں سے کوئی بھی `markdown`, `notebook`، یا `images` سیٹ نہ ہو تو API تمام معاونت یافتہ اقسام کا ترجمہ کرتا ہے: Markdown، نوٹ بکس اور تصاویر۔

<a id="configure-markdown-recovery-models"></a>

**Markdown ریکوری ماڈلز کنفیگر کریں**

Python ترجمہ رن کے لیے بنیادی اور ریکوری ماڈل منتخب کرنے کی خاطر
پہلے کنفیگر کردہ Azure OpenAI ریسورس سے ڈیپلائمنٹ کے نام فراہم کریں۔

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

جب بنیادی ڈیپلائمنٹ کسی حصے کی آؤٹ پٹ جانچ میں دو بار ناکام ہو، Co-op
Translator اس حصے کے لیے ریکوری ڈیپلائمنٹ کو ایک بار استعمال کرتا ہے۔ اگر مترجم نے
حصے کے آغاز کی توثیق کر لی ہو تو وہ صرف گم شدہ حصہ بھیجتا ہے۔ بجٹ
اس رن کی تمام فائلوں اور گروپس پر لاگو ہوتا ہے۔ جب متعدد زبانوں کی
درخواست کی جائے تو بجٹ برابر تقسیم ہوتا ہے اور اضافی کالز
درخواست کی ترتیب سے مختص کی جاتی ہیں۔ اگر زبانوں کی تعداد بجٹ سے زیادہ ہو تو ہر زبان
ایک کال استعمال کر سکتی ہے، بشرطیکہ رن کا بجٹ باقی ہو۔

جب لنک یا کوڈ کی جگہ کی توثیق ناکام ہو تو دوبارہ کوشش میں قابل ترمیم
متن کے ٹکڑوں کا ترجمہ کیا جاتا ہے، انہیں اصل Markdown میں دوبارہ جوڑا جاتا ہے اور
نتیجے کی توثیق کی جاتی ہے۔ واضح Markdown ماڈل روٹنگ کے ساتھ توثیق ہر سطر میں
محفوظ لنک اور کوڈ مارکرز کی اصل ترتیب برقرار رکھتی ہے اور ان مارکرز سے باہر
شامل کیے گئے نئے Markdown کوڈ کو مسترد کرتی ہے۔

### ترجمے کی حالت فراہم کرنے والے کے ذریعے قبول شدہ انسانی ترمیمات محفوظ رکھیں

طے شدہ طور پر Co-op Translator فائل کی سطح پر دوبارہ کام شروع کرتا ہے۔ مکمل شدہ فائلیں جن کے
ماخذ ہیش مماثل ہوں چھوڑ دی جاتی ہیں، اور ناکام فائلوں پر اگلے
رن میں دوبارہ کوشش کی جاتی ہے۔ جب Markdown کا ماخذ پرانا ہو جائے تو پوری ترجمہ شدہ فائل دوبارہ بنائی جاتی ہے۔
بلاک کی سطح پر دوبارہ شروع کرنے کے لیے محفوظ شدہ حالت فی الحال دستیاب نہیں ہے۔ ہوسٹڈ
انضمامات اختیاری طور پر فراہم کر سکتے ہیں `TranslationStateProvider` تاکہ انسانی
ترمیمات ان ماخذ بلاکس میں محفوظ رہیں جو تبدیل نہیں ہوئے۔

فراہم کنندہ آخری قبول شدہ ماخذ/ہدف کی جوڑی فراہم کرتا ہے اور ہر نیا
امیدوار ریکارڈ کرتا ہے۔ قبولیت انضمام کی ذمہ داری رہتی ہے، مثلاً
ترجمے کی پل ریکویسٹ ضم ہونے کے بعد:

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

درست قبول شدہ بنیادی حالت والی Markdown فائلوں کے لیے Co-op Translator
اعلیٰ سطح کے Markdown بلاکس کو آپس میں ملاتا ہے۔ غیر تبدیل شدہ ماخذ بلاکس موجودہ ترجمہ شدہ
بلاکس کو، بشمول انسانی ترمیمات، دوبارہ استعمال کرتے ہیں؛ تبدیل شدہ یا نئے ماخذ بلاکس
ترجمے کے لیے بھیجے جاتے ہیں؛ حذف شدہ ماخذ بلاکس ہٹا دیے جاتے ہیں۔ اگر ملاپ غیر واضح ہو،
ہدف کا ڈھانچہ تبدیل ہو گیا ہو، کسی بلاک کا ترجمہ غلط ہو یا بنیادی حالت
دستیاب نہ ہو تو Co-op Translator محفوظ طریقے سے پوری فائل کے موجودہ
ترجمے کے طریقے پر واپس آ جاتا ہے۔

یہ API دستاویز کے ترجمے کی حالت محفوظ کرتا ہے، نہ کہ مختلف دستاویزات کے لیے فقرے یا
حصے کی ترجمہ میموری۔ یہ فی الحال Markdown پروجیکٹ کے
ترجمے پر لاگو ہوتا ہے۔ نوٹ بک اور تصاویر کا رویہ تبدیل نہیں ہوتا۔ فراہم کرنے پر `update=True`
اب بھی مکمل دوبارہ تخلیق کی درخواست کی جاتی ہے۔

اگر ایک یا زیادہ فائلوں کا ترجمہ نہ ہو سکے تو `run_translation` یہ خرابی اٹھاتا ہے:
`PartialTranslationError` پروجیکٹ کا طریقۂ کار ختم ہونے کے بعد، بجائے اس کے کہ
نامکمل آؤٹ پٹ کے ساتھ رن کو کامیاب ظاہر کرے۔ اس کے `translated`, `failed`,
اور `errors` فیلڈز جزوی نتیجے کی وضاحت کرتے ہیں۔ انضمامات کو
ناکام فائلوں کے لیے پہلے سے قبول شدہ ترجمے کی حالت برقرار رکھنی چاہیے۔

## ترجمہ شدہ آؤٹ پٹ کا جائزہ

`run_review` LLM یا Vision کی اسناد کے بغیر متعین ترجمہ جاتی جانچیں چلاتا ہے۔

!!! نوٹ "بیٹا"
    `run_review` ایک بیٹا متعین جائزہ API ہے۔ یہ ماڈل فراہم کنندگان کو کال نہیں کرتا یا فائلیں نہیں لکھتا، لیکن جانچیں اور مسائل کے اسکیما بدل سکتے ہیں۔

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

صرف README کے ترجمے کے بعد جائزے کے لیے بھی وہی دائرہ استعمال کریں:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` صرف ان کا جائزہ لیتا ہے: `README.md` ہر کنفیگر کردہ ماخذ روٹ کے تحت،
بشمول حسب ضرورت `groups` اور آؤٹ پٹ ڈائریکٹریز۔ دوسری دستاویزات اور اندرونی
README فائلیں خارج ہیں۔ ماخذ README موجود نہ ہو تو یہ خرابی اٹھتی ہے: `ValueError`؛ ناکام
ترجمہ جاتی جانچیں یہ خرابی اٹھاتی ہیں: `RuntimeError`.

بنیادی ریفرنس کے مقابلے میں صرف تبدیل شدہ فائلوں کا جائزہ لیں اور GitHub طرز کا آؤٹ پٹ پرنٹ کریں:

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

## کاپی پیسٹ کرنے کے لیے API مثالیں

فائلیں لکھے بغیر Markdown مواد کا ترجمہ کریں:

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

Markdown ترجمہ متن ماڈل کو بھیجنے سے پہلے باڑ سے محدود، انڈینٹ شدہ اور ان لائن کوڈ، HTTP(S) URLs،
GitHub فریگمنٹ کی منزلوں، Markdown لنک اور تصویر کی منزلوں، اور
`href`/`src` HTML خصوصیات کو محفوظ رکھتا ہے۔ نظر آنے والے لنک
لیبلز، HTML متن اور اردگرد کی نثر قابل ترجمہ رہتے ہیں۔ ماحول کے
متغیرات کے نام، شیل کمانڈز، فائل پاتھ اور پروگرامنگ شناخت کنندگان کو
کوڈ اسپینز میں رکھیں، یا محفوظ رکھنے کے لیے واضح ہدایات ان کے ذریعے فراہم کریں: `context` یا
`context_file`.

Markdown لنکس کا ترجمہ کریں اور انہیں دوبارہ لکھیں:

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

Python سے ریپوزٹری کا ترجمہ کریں:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

متعدد روٹس کا ترجمہ کریں:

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

اصطلاحات کی فرہنگ محفوظ رکھیں:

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

## عوامی انٹری پوائنٹس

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

## مواد کے ترجمے کے APIs

مواد کے ترجمے کے APIs ان انضمامات کے لیے ہیں جن کے پاس مواد پہلے سے میموری میں ہو، مثلاً ایڈیٹر ایکسٹینشن، MCP ٹول، نوٹ بک پروسیسر یا حسب ضرورت پائپ لائن۔

| فنکشن | ان پٹ | آؤٹ پٹ | فائل I/O | نوٹس |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | نہیں | غیر ہم وقت۔ صرف Markdown مواد کا ترجمہ کرتا ہے۔ یہ لنکس دوبارہ نہیں لکھتا، میٹا ڈیٹا نہیں لکھتا اور ڈسکلیمر شامل نہیں کرتا۔ |
| `translate_notebook_content` | نوٹ بک JSON `str` یا `dict` | نوٹ بک JSON `str` | نہیں | غیر ہم وقت۔ Markdown سیلز کا ترجمہ کرتا ہے اور غیر Markdown سیلز کو برقرار رکھتا ہے۔ یہ لنکس دوبارہ نہیں لکھتا، میٹا ڈیٹا نہیں لکھتا اور ڈسکلیمر شامل نہیں کرتا۔ |
| `translate_image_content` | تصویر کا راستہ | `PIL.Image.Image` | صرف ماخذ تصویر پڑھتا ہے | ہم وقتی۔ تصویر کا متن نکالتا اور ترجمہ کرتا ہے، پھر رینڈر کی گئی تصویر واپس کرتا ہے۔ یہ ترجمہ شدہ تصویر کا میٹا ڈیٹا محفوظ نہیں کرتا۔ |

`translate_markdown_content` اور `translate_notebook_content` اختیاری طور پر قبول کرتے ہیں `source_path` اپنے اختیارات کے ذریعے۔ راستہ مترجم کو سیاق و سباق کے طور پر دیا جاتا ہے؛ ترجمے کے بعد منصوبے کے لحاظ سے راستے میں تبدیلی کی ذمہ داری کالرز پر ہے۔

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

یہی اختیارات لغات کی صورت میں بھی دیے جا سکتے ہیں:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## ایجنٹ کی معاونت والے ترجمے کے APIs

ایجنٹ کی معاونت والے APIs، Co-op Translator سے ترتیب دیے گئے LLM فراہم کنندہ کو کال نہیں کرتے۔ یہ میزبان ایجنٹ کے ترجمے کے لیے Markdown یا نوٹ بک کے حصے تیار کرتے ہیں، پھر ترجمہ شدہ حصوں سے حتمی مواد دوبارہ تشکیل دیتے ہیں۔

| فنکشن | مقصد |
| --- | --- |
| `start_markdown_agent_translation` | حصوں، ہدایات اور دوبارہ تشکیل کی حالت سمیت ایک خود کفیل Markdown جاب واپس کرتا ہے۔ |
| `finish_markdown_agent_translation` | جاب اور میزبان ایجنٹ کے ترجمہ کردہ حصوں سے Markdown دوبارہ تشکیل دیتا ہے۔ |
| `start_notebook_agent_translation` | میزبان ایجنٹ کے ترجمے کے لیے Markdown سیل کے حصوں سمیت ایک نوٹ بک جاب واپس کرتا ہے۔ |
| `finish_notebook_agent_translation` | کوڈ سیلز، آؤٹ پٹس اور میٹا ڈیٹا برقرار رکھتے ہوئے نوٹ بک JSON دوبارہ تشکیل دیتا ہے۔ |

یہ ورک فلو بنیادی طور پر MCP ہوسٹس کے لیے ہے۔ اگر آپ کو پروڈکشن ریپوزٹری کا ترجمہ درکار ہے، جس میں Co-op Translator فراہم کنندہ کی کالز کا انتظام کرے، تو استعمال کریں `translate_markdown_content`, `translate_notebook_content`، یا `run_translation`.

## راستے کی تبدیلی کے APIs

راستے کی تبدیلی کے APIs کوئی ترجمہ نہیں کرتے۔ کالرز کے ماخذ راستے، ترجمہ شدہ ہدف راستے اور منصوبے کی ساخت معلوم ہونے کے بعد یہ لنکس اور فرنٹ میٹر کے راستوں کو اپ ڈیٹ کرتے ہیں۔

| فنکشن | دائرۂ کار | نوٹس |
| --- | --- | --- |
| `rewrite_markdown_paths` | Markdown کا متن اور فرنٹ میٹر | ترجمہ شدہ ہدف کے لیے Markdown لنکس اور معاونت یافتہ فرنٹ میٹر راستوں کے فیلڈز تبدیل کرتا ہے۔ |
| `rewrite_notebook_paths` | نوٹ بک JSON میں Markdown سیلز | ہر Markdown سیل پر Markdown راستے کی تبدیلی لاگو کرتا ہے اور غیر Markdown سیلز کو جوں کا توں چھوڑتا ہے۔ |

یہ `policy` دلیل ان فیلڈز والی لغت ہو سکتی ہے:

| فیلڈ | لازمی | مقصد |
| --- | --- | --- |
| `language_code` | ہاں | ہدف زبان کا کوڈ، جیسے `"ko"` یا `"pt-BR"`. |
| `root_dir` | نہیں | ماخذ منصوبے کی جڑ۔ طے شدہ قدر `"."`. |
| `translations_dir` | نہیں | متن کے ترجمے کی آؤٹ پٹ ڈائریکٹری۔ طے شدہ قدر `translations` کے تحت `root_dir`. |
| `translated_images_dir` | نہیں | ترجمہ شدہ تصاویر کی آؤٹ پٹ ڈائریکٹری۔ طے شدہ قدر `translated_images` کے تحت `root_dir`. |
| `translation_types` | نہیں | فعال ترجمے کی اقسام۔ طے شدہ طور پر Markdown، نوٹ بکس اور تصاویر شامل ہیں۔ |
| `lang_subdir` | نہیں | ہر زبان کے فولڈر کے اندر اختیاری ذیلی ڈائریکٹری۔ |

## منصوبے کے ترجمے کے پیرامیٹرز

| پیرامیٹر | قسم | طے شدہ قدر | مقصد |
| --- | --- | --- | --- |
| `language_codes` | `str` | لازمی | ہدف زبان کے کوڈز، خالی جگہوں سے جدا، جیسے `"ko ja fr"`، یا `"all"`۔ عرفی کوڈز کو معیاری BCP 47 اقدار میں معمول کے مطابق تبدیل کیا جاتا ہے۔ |
| `root_dir` | `str` | `"."` | ترجمے کے ایک ہدف کے لیے منصوبے کی جڑ۔ جب `root_dirs` یا `groups` فراہم کیے جائیں تو نظر انداز کیا جاتا ہے۔ |
| `source` | `str \| Path \| None` | `None` | کا متبادل `root_dir` ترجمے کے ایک ہدف کے لیے۔ |
| `update` | `bool` | `False` | منتخب زبانوں کے موجودہ تراجم حذف کرکے دوبارہ بنائیں۔ |
| `images` | `bool` | `False` | تصویر کا ترجمہ شامل کریں، اس کے ساتھ [ترتیب دیا گیا فراہم کنندہ](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Markdown کا ترجمہ شامل کریں۔ |
| `notebook` | `bool` | `False` | Jupyter نوٹ بک کا ترجمہ شامل کریں۔ |
| `debug` | `bool` | `False` | ڈیبگ لاگنگ فعال کریں۔ |
| `save_logs` | `bool` | `False` | DEBUG سطح کی لاگ فائلیں بنیادی `logs/` ڈائریکٹری میں محفوظ کریں۔ |
| `yes` | `bool` | `True` | پروگراماتی اور CI استعمال کے لیے اشاروں کی خودکار توثیق کریں۔ |
| `add_disclaimer` | `bool` | `False` | ترجمہ شدہ Markdown اور نوٹ بکس میں مشینی ترجمے کے اعلانات شامل کریں۔ |
| `translations_dir` | `str \| None` | `None` | متن کے ترجمے کی حسبِ ضرورت آؤٹ پٹ ڈائریکٹری۔ نسبتی راستے ہر جڑ کے لحاظ سے حل کیے جاتے ہیں۔ |
| `output` | `str \| Path \| None` | `None` | کا متبادل `translations_dir`. |
| `image_dir` | `str \| None` | `None` | ترجمہ شدہ تصاویر کی حسبِ ضرورت آؤٹ پٹ ڈائریکٹری۔ نسبتی راستے ہر جڑ کے لحاظ سے حل کیے جاتے ہیں۔ |
| `root_dirs` | `Iterable[str] \| None` | `None` | متعدد جڑیں جو ایک جیسی آؤٹ پٹ ترتیبات استعمال کرتی ہیں۔ |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | واضح `(root_dir, translations_dir)` جوڑے۔ کو ترجیح حاصل ہے `root_dirs`. |
| `repo_url` | `str \| None` | `None` | README زبان کی جدول سے متعلق رہنمائی رینڈر کرتے وقت استعمال ہونے والا ریپوزٹری URL۔ |
| `glossaries` | `Iterable[str] \| None` | `None` | ترجمے کے دوران برقرار رکھنے والی لغت کی اصطلاحات۔ دہرائی گئی اور خالی اصطلاحات کو معمول کے مطابق کیا جاتا ہے۔ |
| `dry_run` | `bool` | `False` | ترجمے کے حجم کا اندازہ لگائیں اور فائلیں لکھے بغیر منتقلی کے رویے کا پیش منظر دیکھیں۔ |
| `concurrency` | `int` | `1` | زیادہ سے زیادہ بیک وقت متنی فائل/ہر مرحلے میں زبان کے تراجم۔ مثبت عدد ہونا لازم ہے؛ اس سے تصویر کی ہم وقتی نہیں بدلتی۔ |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Markdown کے حصوں کی بحالی کے لیے اختیاری Azure تعیناتی کے نام اور پورے رن کا بجٹ۔ |
| `include` | `Iterable[str] \| None` | `None` | فراہم کردہ کسی بھی گلوب سے مطابقت رکھنے والے ماخذ راستے شامل کریں۔ |
| `exclude` | `Iterable[str] \| None` | `None` | فراہم کردہ کسی بھی گلوب سے مطابقت رکھنے والے ماخذ راستے خارج کریں۔ اگر حل شدہ آؤٹ پٹ ٹری ماخذ کے اندر ہو تو اسے ہمیشہ خارج کیا جاتا ہے۔ |
| `context` | `str \| None` | `None` | لازمی نحوی قواعد کے بعد لاگو ہونے والی اصطلاحات اور اسلوب سے متعلق رہنمائی۔ |
| `context_file` | `str \| Path \| None` | `None` | ترجمے کے سیاق و سباق پر مشتمل UTF-8 فائل۔ جب `context` بھی مقرر ہو، تو فائل کا مواد اس کے بعد شامل کیا جاتا ہے۔ |
| `progress_callback` | `Callable \| None` | `None` | وصول کرتا ہے `co-op.translation.event.v1` آبجیکٹس۔ |
| `json_events_path` | `str \| Path \| None` | `None` | پیش رفت کے واقعات NDJSON کی صورت میں لکھتا ہے۔ ڈرائی رن کے دوران غیر فعال ہے۔ |
| `plan_json_path` | `str \| Path \| None` | `None` | ایک `co-op.translation.plan.v1` منصوبہ لکھتا ہے، بشمول ڈرائی رن کے دوران۔ |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | اضافی Markdown اپ ڈیٹس کے لیے اختیاری قبول شدہ بنیادی حالت اور امیدوار کو محفوظ کرنے والا اڈاپٹر۔ اسے چھوڑنے سے موجودہ مکمل فائل والا رویہ برقرار رہتا ہے۔ |

## جائزے کے پیرامیٹرز

`run_review` جان بوجھ کر `run_translation` دستخط کی حتی الامکان نقل کرتا ہے تاکہ خودکاری کم سے کم شاخ بندی کے ساتھ ترجمے اور جائزے کے ورک فلو کے درمیان تبدیل ہو سکے۔

| پیرامیٹر | قسم | طے شدہ قدر | مقصد |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | جائزے کے لیے ہدف زبان کے فولڈرز۔ خالی جگہوں سے جدا سٹرنگز اور قابلِ تکرار مجموعے قبول کیے جاتے ہیں۔ `"all"` تمام دریافت شدہ ترجمہ زبانوں کا جائزہ لیتا ہے۔ |
| `root_dir` | `str` | `"."` | ایک جائزہ ہدف کے لیے منصوبے کی جڑ۔ جب `root_dirs` یا `groups` فراہم کیے جائیں تو نظر انداز کیا جاتا ہے۔ |
| `markdown` | `bool` | `False` | Markdown اور MDX ماخذ فائلیں شامل کریں۔ |
| `notebook` | `bool` | `False` | Jupyter نوٹ بک کی ماخذ فائلیں شامل کریں۔ |
| `images` | `bool` | `False` | ترجمے کے اختیارات سے مطابقت کے لیے محفوظ۔ تصاویر کے لنک حوالوں کی جانچ Markdown سے کی جاتی ہے۔ |
| `translations_dir` | `str \| None` | `None` | متن کے ترجمے کی حسبِ ضرورت آؤٹ پٹ ڈائریکٹری۔ نسبتی راستے ہر جڑ کے لحاظ سے حل کیے جاتے ہیں۔ |
| `include` | `Iterable[str] \| None` | `None` | فراہم کردہ کسی بھی گلوب سے مطابقت رکھنے والے ماخذ راستے شامل کریں۔ |
| `exclude` | `Iterable[str] \| None` | `None` | فراہم کردہ کسی بھی گلوب سے مطابقت رکھنے والے ماخذ راستے خارج کریں۔ اندر موجود آؤٹ پٹ ٹری خودکار طور پر خارج کیا جاتا ہے۔ |
| `root_dirs` | `Iterable[str] \| None` | `None` | متعدد جڑیں جو ایک جیسی آؤٹ پٹ ترتیبات استعمال کرتی ہیں۔ |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | واضح `(root_dir, translations_dir)` جوڑے۔ کو ترجیح حاصل ہے `root_dirs`. |
| `changed_from` | `str \| None` | `None` | ماخذ فائلوں میں صرف تبدیل شدہ فائلوں تک جائزہ محدود کرنے کے لیے استعمال ہونے والا Git حوالہ۔ |
| `readme_only` | `bool` | `False` | صرف جائزہ لیں `README.md` ہر ماخذ جڑ کے اندر۔ ماخذ README نہ ہونے پر `ValueError`. |
| `output_format` | `str` | `"text"` | جائزے کی آؤٹ پٹ کی شکل۔ معاونت یافتہ اقدار ہیں `"text"`, `"github"`، اور `"json"`. |
| `fail_on_warnings` | `bool` | `False` | غلطیوں کے علاوہ انتباہات کو بھی ناکامی شمار کریں۔ |
| `debug` | `bool` | `False` | ڈیبگ لاگنگ فعال کریں۔ |
| `save_logs` | `bool` | `False` | DEBUG سطح کی لاگ فائلیں بنیادی `logs/` ڈائریکٹری میں محفوظ کریں۔ |

اگر ان میں سے کوئی بھی `markdown`, `notebook`، یا `images` مقرر نہ ہو، تو API حسبِ اطلاق Markdown، نوٹ بکس اور تصاویر کے لنک حوالوں کا جائزہ لیتا ہے۔ جائزہ LLM فراہم کنندہ کو کال نہیں کرتا اور اسے API کیز درکار نہیں ہوتیں۔

JSON جائزے کی آؤٹ پٹ میں `co-op.translation.verification.v1`استعمال ہوتا ہے۔ یہ رپورٹ کرتا ہے
حل شدہ ماخذ فائلوں اور زبانوں، حالت اور مسئلے کی گنتی، اور ان کے لیے درست/غلط اقدار
ماخذ کی تازگی، Markdown کی ساخت، بظاہر مکمل ہونے، محفوظ شدہ
متون اور لنکس؛ اس کے بعد مسئلے کے منظم ریکارڈز آتے ہیں۔ غائب بلاک،
دہرے بلاک اور مشتبہ غیر ترجمہ شدہ نثر کی شناخت میں متعین
اندازے استعمال ہوتے ہیں۔ یہ جانچیں ممکنہ نقصان یا کمی کی نشان دہی کرتی ہیں؛
یہ لسانی درستی یا اسلوب کے معیار کی پیمائش نہیں کرتیں۔

## ترتیب کی ضروریات

فراہم کنندہ پر مبنی ترجمے کے APIs میں ترجمہ کرنے سے پہلے فراہم کنندہ کی ترتیب درکار ہے:

- Markdown اور نوٹ بک کے ترجمے کے لیے LLM فراہم کنندہ ضروری ہے۔ Azure OpenAI، OpenAI یا Anthropic ترتیب دیں۔
- تصویر کا ترجمہ استعمال کرتا ہے [ترتیب دیا گیا تصویری فراہم کنندہ](configuration.md#azure-ai-vision).
- `run_translation` منصوبے کا ترجمہ شروع ہونے سے پہلے ہلکی پھلکی رابطہ جانچ کرتا ہے۔
- ایجنٹ کی معاونت والے `start_*_agent_translation` اور `finish_*_agent_translation` APIs، Co-op Translator کے LLM فراہم کنندگان کو کال نہیں کرتے۔ میزبان ایپلیکیشن یا MCP ایجنٹ تیار کردہ حصوں کا ترجمہ کرتا ہے۔
- `rewrite_markdown_paths`, `rewrite_notebook_paths`، اور `run_review` متعین ہیں اور انہیں فراہم کنندہ کی اسناد درکار نہیں ہوتیں۔

Azure OpenAI کے لیے درکار متغیرات:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

OpenAI کے لیے درکار متغیرات:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

Anthropic کے لیے درکار متغیرات:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` اور `ANTHROPIC_MAX_TOKENS` اختیاری ہیں۔ Co-op Translator 0.22.0 سے تمام فراہم کنندگان کے لیے Microsoft Agent Framework طے شدہ ماڈل کلائنٹ ہے۔ Semantic Kernel کو عارضی طور پر اب بھی منتخب کیا جا سکتا ہے `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`کے ساتھ، لیکن ایسا کرنے پر فرسودگی کی تنبیہ جاری ہوتی ہے؛ مرحلہ وار اخراج کا منصوبہ دیکھیں [ترتیب](configuration.md#model-client-backend) مرحلہ وار اخراج کے منصوبے کے لیے۔

تصاویر کے لیے طے شدہ طور پر [Azure OpenAI پر GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)ہے۔ اس کے بجائے علیحدہ OCR استعمال کرنے کے لیے Document Intelligence Read کو حسبِ ذیل ترتیب دیں۔

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` متعین ہوتا ہے اور اسے LLM یا Azure AI Vision کی تشکیل درکار نہیں ہوتی۔

## رویّے سے متعلق نوٹس

- مواد کے ترجمے کی APIs ترجمے کو پروجیکٹ کے راستوں کی دوبارہ تحریر سے الگ رکھتی ہیں۔ کال کریں `rewrite_markdown_paths` یا `rewrite_notebook_paths` واضح طور پر، جب ترجمہ شدہ مواد میں ہدف کے مقام کے مطابق پروجیکٹ کے نسبتی لنکس کو ایڈجسٹ کرنا ہو۔
- پروجیکٹ آرکیسٹریشن APIs مواد کے ترجمے کے گرد پروجیکٹ سے متعلق رویّہ شامل کرتی ہیں، جس میں فائلوں کی تلاش، تحریر، راستوں کی دوبارہ تحریر، میٹاڈیٹا، صفائی، اور اختیاری دستبرداری کے بیانات شامل ہیں۔
- `run_translation` پیش رفت اور تخمینے کے خلاصے اسی Rich پر مبنی رپورٹ کنندہ کے ذریعے دکھاتا ہے جو CLI استعمال کرتا ہے۔ غیر تعاملی آؤٹ پٹ سادہ متن پر منتقل ہو جاتا ہے۔
- `dry_run=True` ورچوئل README اپ ڈیٹس استعمال کرتے ہوئے تخمینے لگاتا ہے، لیکن README یا ترجمے کی فائلیں نہیں لکھتا۔
- `groups` کو یکے بعد دیگرے پراسیس کیا جاتا ہے۔ کام شروع ہونے سے پہلے ایک مجموعی تخمینہ دکھایا جاتا ہے۔
- جب تصویری ترجمہ منتخب کیا جائے، تو ترجمہ شروع ہونے سے پہلے Vision کی گم شدہ تشکیل پر خرابی آتی ہے۔
- موجودہ عرف پر مبنی زبان کے فولڈرز کا پتا چلایا جاتا ہے، اور رن کے حصے کے طور پر انہیں زبان کے معیاری فولڈر ناموں میں منتقل کیا جا سکتا ہے۔
- `run_review` ترجمہ شدہ فائلیں غائب ہونے، ترجمے کا میٹاڈیٹا غائب یا پرانا ہونے، خراب Markdown فرنٹ میٹر،/کوڈ فینسز، اور ترجمہ شدہ نوٹ بک کے غلط JSON کی صورت میں ناکام ہوتا ہے۔
- `run_review` بطورِ طے شدہ، مقامی Markdown اور تصویر کے لنک کے ایسے اہداف کی نشان دہی کرتا ہے جو موجود نہ ہوں، بطور انتباہ۔

## اندرونی کال کا راستہ

API وہی بنیادی نفاذ استعمال کرتی ہے جو CLI بھی استعمال کرتا ہے:

ترجمہ:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`، یا `translate_image_content` میموری میں موجود ترجمے کے لیے۔
2. `co_op_translator.api.translation.rewrite_markdown_paths` یا `rewrite_notebook_paths` راستوں کی واضح بعد از پراسیسنگ کے لیے۔
3. `co_op_translator.api.translation.run_translation` مکمل پروجیکٹ آرکیسٹریشن کے لیے۔
4. `co_op_translator.config.Config`, `LLMConfig`، اور `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Markdown، نوٹ بکس، اور تصاویر کے لیے مخصوص پروجیکٹ ترجمہ مکس اِنز۔
8. کے تحت Markdown، نوٹ بک، متن، اور تصویر کے مترجم `co_op_translator.core`.

جائزہ:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. کے تحت متعین جانچیں `co_op_translator.review.checks`

درج ذیل کلاسیں دیکھ بھال کرنے والوں کے لیے مفید ہیں، لیکن پیکیج سطح کی مستحکم API کے طور پر برآمد نہیں کی جاتیں۔

| کلاس | ماڈیول | ذمہ داری |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | پروجیکٹ کی سطح پر ترجمے، ڈائریکٹری کے انتظام، فی زبان میٹاڈیٹا کو معمول پر لانے، اور Markdown، نوٹ بک، اور تصویری مترجمین کو کام سونپنے میں ہم آہنگی پیدا کرتی ہے۔ |
| `TranslationManager` | `co_op_translator.core.project.translation` | Markdown، نوٹ بکس، تصاویر، پرانے پن کی نشان دہی، اور ترجمے کے میٹاڈیٹا کی تازہ کاری کے لیے غیر متزامن فائل پراسیسنگ کا کام انجام دیتی ہے۔ |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Markdown فائلوں کو پڑھنے، مواد کا ترجمہ کرنے، راستوں کی دوبارہ تحریر، میٹاڈیٹا، دستبرداری کے بیانات، اور تحریر کے عمل کو منظم کرتی ہے۔ |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | نوٹ بک فائلوں کو پڑھنے، Markdown سیلز کا ترجمہ کرنے، راستوں کی دوبارہ تحریر، میٹاڈیٹا، دستبرداری کے بیانات، اور تحریر کے عمل کو منظم کرتی ہے۔ |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | ماخذ تصاویر کی تلاش، تصویر کے ترجمے، آؤٹ پٹ راستوں، میٹاڈیٹا، اور تحریر کے عمل کو منظم کرتی ہے۔ |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | ترجمہ شدہ Markdown کے جوڑے تلاش کرتی ہے، ترجمے کے معیار کا جائزہ لیتی ہے، اور کم اعتماد والے مرمتی طریقۂ کار کے لیے اعتماد کا میٹاڈیٹا پڑھتی ہے۔ |
| `ReviewRunner` | `co_op_translator.review.runner` | ماخذ فائلوں، ہدفی زبانوں، اور تشکیل شدہ ترجمہ روٹس میں متعین جائزہ جاتی جانچوں کو مربوط کرتی ہے۔ |
| `ReviewTarget` | `co_op_translator.review.targets` | ماخذ روٹ اور اس روٹ کے لیے جائزہ لی جانے والی ترجمے کی آؤٹ پٹ ڈائریکٹری کی وضاحت کرتی ہے۔ |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | پرانے عرفی زبان کے فولڈرز کا پتا لگاتی ہے اور معیاری BCP 47 فولڈر منتقلی کے منصوبے تیار کرتی ہے۔ |
| `Config` | `co_op_translator.config.base_config` | لوڈ کرتا ہے `.env` فائلیں اور جانچتا ہے کہ مطلوبہ LLM اور اختیاری Vision فراہم کنندگان تشکیل شدہ ہیں یا نہیں۔ |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Azure OpenAI، OpenAI، یا Anthropic کا خودکار طور پر پتا لگاتا ہے، مطلوبہ ماحول متغیرات کی توثیق کرتا ہے، اور فراہم کنندہ کے رابطے کی جانچ کرتا ہے۔ |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | منتخب کردہ تصویری فراہم کنندہ کا پتا لگاتا ہے اور تصویری ترجمے کے لیے رابطے کی جانچ کرتا ہے۔ |
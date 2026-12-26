# مینٹینر گائیڈ

یہ صفحہ خلاصہ پیش کرتا ہے کہ API، CLI، اور دستاویزات کی سائٹ آپس میں کیسے منسلک ہیں۔

## عوامی API کی حد

مستحکم Python API یہاں سے ایکسپورٹ کی جاتی ہے:

```python
co_op_translator.api
```

عوامی API کو مواد کے ترجمے کے معاون افعال، راستے دوبارہ لکھنے کے معاون افعال، پروجیکٹ کی تنظیم، اور جائزے میں تقسیم کیا گیا ہے:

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

`TranslationStateProvider` میزبانی شدہ انضماموں کے لیے مستقل مزاجی کی حد ہے۔
اسے تیار کردہ تجاویز کو منظور شدہ بنیادی نسخوں سے الگ رکھنا چاہیے تاکہ
غیر ضم شدہ ترجمہ معلومات کا مستند ماخذ نہ بن سکے۔

نئی عوامی APIs شامل کرتے وقت، ان چیزوں کو اپ ڈیٹ کریں:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- متعلقہ API ٹیسٹس، جو یہاں ہیں `tests/co_op_translator/`، مثلاً `test_api.py` یا `test_review_api.py`

نچلی سطح کے `core` ماڈیولز کو مستحکم API کے طور پر دستاویز کرنے سے گریز کریں، جب تک کہ پروجیکٹ براہِ راست ان کی معاونت کرنے کا ارادہ نہ رکھتا ہو۔

## CLI کے داخلے کے مقامات

پیکیج میں Poetry کی یہ اسکرپٹس متعین ہیں:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` اسکرپٹ کے نام کے مطابق کارروائی کرتا ہے:

- `translate` کو کال کرتا ہے `co_op_translator.cli.translate.translate_command`
- `evaluate` کو کال کرتا ہے `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` کو کال کرتا ہے `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` کو کال کرتا ہے `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` کو نظرانداز کرتا ہے `__main__.py` اور براہِ راست `co_op_translator.mcp.server:main` کو کال کرتا ہے۔

CLI کے اختیارات شامل کرتے یا تبدیل کرتے وقت، ان چیزوں کو اپ ڈیٹ کریں:

- متعلقہ `src/co_op_translator/cli/*.py` کمانڈ
- `docs/cli.md`
- اگر رویّے میں تبدیلی ہو تو CLI سے متعلق ٹیسٹس

## MCP سرور

MCP سرور یہاں نافذ کیا گیا ہے:

```python
co_op_translator.mcp.server
```

سرور جان بوجھ کر نچلی سطح کے `core` ماڈیولز کو کال کرنے کے بجائے عوامی Python API کو لپیٹتا ہے۔ اس حد کو برقرار رکھیں تاکہ MCP کلائنٹس، Python کالرز، اور CLI سب ایک جیسا رویّہ اختیار کریں۔

MCP ٹولز شامل کرتے یا تبدیل کرتے وقت، ان چیزوں کو اپ ڈیٹ کریں:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` اگر عوامی API کی سطح تبدیل ہو

ریپوزٹری کے ترجمے کے ٹولز MCP کے ذریعے ماڈل کے زیرِ استعمال آ سکتے ہیں اور بہت سی فائلیں لکھ سکتے ہیں۔ `dry_run=True` کو طے شدہ اختیار رکھیں اور `confirm_write=True` نان ڈرائی رن پروجیکٹ ترجمے سے پہلے اسے لازمی قرار دیں۔

## ترجمے کا بہاؤ

پروجیکٹ کے ترجمے کا اعلیٰ سطحی بہاؤ یہ ہے:

1. CLI دلائل یا API پیرامیٹرز پارس کریں۔
2. کے ذریعے LLM کی ترتیبات کی توثیق کریں۔ `LLMConfig`.
3. تصویر کے ترجمے کا انتخاب ہونے پر، ترتیب دیے گئے امیج فراہم کنندہ کی توثیق کریں۔
4. زبان کے کوڈز کو معمول پر لائیں۔
5. زبان کے فولڈرز کے پرانے عرفی نام شناخت کریں۔
6. ترجمے کے حجم کا اندازہ لگائیں۔
7. جہاں قابلِ اطلاق ہو، README کے زبان والے/کورس حصوں کو اپ ڈیٹ کریں۔
8. پروجیکٹ کے ترجمے کی ذمہ داری `ProjectTranslator`.
9. `ProjectTranslator` فائلوں کی پراسیسنگ کی ذمہ داری `TranslationManager`.

`TranslationManager` منتخب فائل اقسام کے مکس اِنز سے تشکیل پاتا ہے:

- `ProjectMarkdownTranslationMixin` Markdown فائلیں پڑھتا ہے، مواد کا ترجمہ کرتا ہے، راستے دوبارہ لکھتا ہے، میٹا ڈیٹا اور دستبرداری کے بیانات سنبھالتا ہے، اور فائلیں لکھتا ہے۔
- `ProjectNotebookTranslationMixin` نوٹ بک فائلیں پڑھتا ہے، Markdown سیلز کا ترجمہ کرتا ہے، راستے دوبارہ لکھتا ہے، میٹا ڈیٹا اور دستبرداری کے بیانات سنبھالتا ہے، اور فائلیں لکھتا ہے۔
- `ProjectImageTranslationMixin` تصاویر تلاش کرتا ہے، متن نکالتا ہے/اور اس کا ترجمہ کرتا ہے، رینڈر شدہ تصاویر لکھتا ہے، اور میٹا ڈیٹا سنبھالتا ہے۔

نچلی سطح کے مواد سے متعلق APIs پروجیکٹ کے ورک فلو کو چھوڑ دیتی ہیں:

1. `translate_markdown_content` اور `translate_notebook_content` صرف میموری میں موجود مواد کا ترجمہ کرتے ہیں۔
2. `translate_image_content` ایک تصویر میں موجود متن کا ترجمہ کرتا ہے اور رینڈر شدہ تصویر کا آبجیکٹ واپس کرتا ہے۔
3. `rewrite_markdown_paths` اور `rewrite_notebook_paths` واضح بعد از پراسیسنگ معاون افعال ہیں۔ یہ نہ ترجمہ کرتے ہیں، نہ پروجیکٹ میں کوئی تبدیلی لکھتے ہیں۔

## جائزے کا بہاؤ

جائزے کا مقررہ بہاؤ یہ ہے:

1. CLI دلائل یا API پیرامیٹرز پارس کریں۔
2. درخواست کردہ زبان کے کوڈز کو معمول پر لائیں۔
3. ایک یا زیادہ جائزہ اہداف بنائیں، ان سے `root_dir`, `root_dirs`، یا `groups`.
4. اختیاری طور پر ماخذ فائلوں کو محدود کریں، اس کے ذریعے `--changed-from`.
5. ساخت، ترجمے کی تازگی، Markdown کی سالمیت، اور مقامی لنک/اور تصاویر کے راستوں کے لیے مقررہ جانچیں چلائیں۔
6. متنی آؤٹ پٹ یا GitHub-flavored Markdown پرنٹ کریں۔
7. جائزے میں غلطیاں ملنے پر ناکامی کی حیثیت کے ساتھ ختم ہوں۔

جائزے کے بہاؤ کے لیے API کیز درکار نہیں ہوتیں اور یہ مقامی جانچ یا اختیاری صارف CI کے لیے دستیاب رہتا ہے۔ یہ ریپوزٹری ہر پل ریکویسٹ پر خودکار طور پر `co-op-review` نہیں چلتی۔

## مقررہ انحصار کی تازہ کاری

میں کسی انحصار کو تبدیل کرنے کے بعد، `pyproject.toml`چلائیں `poetry lock` اور دونوں ایکسپورٹس دوبارہ تیار کریں، اس کے ذریعے `poetry-plugin-export`. SHA-256 ہیشز برقرار رکھیں۔

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

کو برقرار رکھیں `az-ai-healthcheck[vision]` اور `pyjwt[crypto]` کو `requirements.txt` میں، اگر ایکسپورٹر اضافی نام شامل نہ کرے۔ `python -m pytest tests/test_dependency_manifests.py` چلائیں تاکہ ورژنز، ہیشز اور اضافی انحصارات کو لاک فائل کے مقابلے میں جانچا جا سکے۔

بِلڈ، دستاویزات، اور Poetry بوٹسٹریپ کے ماحول کی اپنی الگ `requirements-*.in` فائلیں ہیں۔ کسی ایک کو تازہ کرنے کے لیے، متعلقہ ہیڈر میں دی گئی کمانڈ `.txt` کے ساتھ چلائیں۔ `--upgrade`فَز جاب، `requirements-fuzz.txt`.

## میں Python 3.12 کے لیے Linux x86-64 وہیل استعمال کرتا ہے۔

دستاویزات کی سائٹ کی ترتیب یہاں سے متعین ہوتی ہے:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

یہ `docs/` ڈائریکٹری دستاویزات کا مستند ماخذ ہے۔ اس ڈائریکٹری سے باہر صارفین کے لیے نئی گائیڈز شامل نہ کریں، جب تک کہ پروجیکٹ جان بوجھ کر دستاویزات کی کوئی اور شائع شدہ جگہ متعارف نہ کرائے۔

مقامی طور پر بنائیں:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

مقامی طور پر پیش منظر دیکھیں:

```bash
python -m mkdocs serve
```

تیار کردہ سائٹ یہاں لکھی جاتی ہے `site/`، جسے git نظرانداز کرتا ہے۔

## GitHub Pages کا ورک فلو

`.github/workflows/docs.yml` پل ریکویسٹس پر سائٹ بناتا ہے اور پُشز پر اسے یہاں تعینات کرتا ہے `main`.

ورک فلو یہ چیزیں انسٹال کرتا ہے:

```bash
pip install --require-hashes -r requirements-docs.txt
```

دستاویزات کا ورک فلو صرف دستاویزات کے ٹول چین کو انسٹال کرتا ہے۔ `mkdocs.yml` نشاندہی کرتا ہے `mkdocstrings` کی طرف `src/` تاکہ مکمل رن ٹائم انحصارات کا سیٹ انسٹال کیے بغیر ماخذ ٹری سے عوامی API کے صفحات رینڈر کیے جا سکیں۔ اگر آئندہ API دستاویزات کو بِلڈ کے دوران اختیاری رن ٹائم فراہم کنندگان درآمد کرنے کی ضرورت ہو تو، `.github/workflows/docs.yml` اور اس گائیڈ دونوں کو ساتھ اپ ڈیٹ کریں۔

## دستاویزات کے معیار کا معیار

دستاویزات کی تبدیلیاں ضم کرنے سے پہلے، یہ کمانڈ چلائیں:

```bash
python -m mkdocs build --strict
git diff --check
```

سخت بِلڈ استعمال کریں تاکہ ٹوٹے ہوئے لنکس، غلط نیویگیشن اندراجات، اور API رینڈرنگ کے مسائل جلد سامنے آ جائیں۔
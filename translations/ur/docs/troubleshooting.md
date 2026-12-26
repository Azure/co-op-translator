# خرابیوں کا ازالہ

یہ صفحہ اس وقت استعمال کریں جب ترجمے کا عمل غیر متوقع طور پر کامیاب ہو، ترتیب کے دوران ناکام ہو، یا ایسا آؤٹ پٹ دے جس کا جائزہ لینا ضروری ہو۔

## یہاں سے شروع کریں

1. پہلے کوئی مخصوص کمانڈ چلائیں، مثلاً `translate -l "ko" -md`.
2. شامل کریں `-d` کنسول ڈیبگ لاگز کے لیے۔
3. شامل کریں `-s` ڈیبگ لاگز یہاں محفوظ کرنے کے لیے `<root-dir>/logs/`.
4. ترجمے کے بعد چلائیں تاکہ تازگی، ساخت، اور مقامی لنکس کی جانچ ہو۔ `co-op-review` ترجمے کے بعد چلائیں تاکہ تازگی، ساخت، اور مقامی لنکس کی جانچ ہو۔

```bash
translate -l "ko" -md -d -s
co-op-review -l "ko"
```

## ترتیب کی خرابیاں

### کوئی Language Model Provider نہیں

Error:

```text
No language model configuration found.
```

حل:

- Azure OpenAI، OpenAI، یا Anthropic ترتیب دیں۔
- تصدیق کریں کہ متغیرات اسی ماحول میں موجود ہیں جہاں کمانڈ چلائی جاتی ہے۔
- مقامی استعمال کے لیے، انہیں `.env` پروجیکٹ کی جڑ میں رکھیں۔

ملاحظہ کریں [ترتیب](configuration.md).

### Image Analysis کی ریٹائرمنٹ کی تنبیہ

اس تنبیہ کا مطلب ہے کہ تصاویر کا ترجمہ Azure Vision Image Analysis 4.0 استعمال کر رہا ہے۔ Microsoft اسے 25 ستمبر 2028 کو ریٹائر کر دے گا۔ موجودہ کالز ریٹائرمنٹ تک جاری رہ سکتی ہیں۔ [متبادل منتخب کریں](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) اپنے مقامی ماحول اور CI ورک فلو میں۔

### تصاویر فراہم کرنے والے کے اسناد موجود نہیں

- Document Intelligence Read کے لیے، یہ سیٹ کریں `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`, `AZURE_AI_SERVICE_API_KEY` اور `AZURE_AI_SERVICE_ENDPOINT`.
- طے شدہ GPT-6.1 Terra provider کے لیے، Azure OpenAI کے اسناد اور deployment چیک کریں۔ اگر deployment موجود نہ ہو تو، ترتیب شدہ resource پر `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` کی تصدیق کریں۔
- صرف متن کا ترجمہ کرنے کے لیے، استعمال کریں `-md`, `-nb` یا دونوں۔

### غلط Key یا Endpoint

علامات میں یہ شامل ہو سکتی ہیں `401`، اجازت کی مخفی کردہ خرابیاں، یا endpoint تک رسائی کی خرابیاں۔

حل:

- تصدیق کریں کہ key اسی Azure resource سے تعلق رکھتی ہے جس سے endpoint تعلق رکھتا ہے۔
- جب استعمال کریں تو تصدیق کریں کہ resource منتخب کردہ image provider کو سپورٹ کرتا ہے `-img`.
- تصدیق کریں کہ Azure OpenAI deployment کا نام اور API version آپ کی deployment سے مطابقت رکھتے ہیں۔
- ڈیبگ لاگز کے ساتھ چلائیں: `translate -l "ko" -md -d -s`.

## کسی فائل کا ترجمہ نہیں ہوا

عام وجوہات:

- منتخب کردہ flags آپ کی فائلوں سے مطابقت نہیں رکھتے۔
- ترجمہ شدہ فائلیں پہلے سے موجود ہیں۔
- ماخذ فائلیں خارج کردہ ڈائریکٹریوں میں ہیں۔
- کمانڈ غلط پروجیکٹ کی جڑ سے چل رہی ہے۔

جانچیں:

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -nb --dry-run
translate -l "ko" -img --dry-run
```

استعمال کریں `--root-dir` جب کمانڈ پروجیکٹ کی جڑ سے باہر چلائی جائے۔

## لنکس کا غیر متوقع رویہ

لنکس کی rewriting منتخب کردہ مواد کی اقسام پر منحصر ہے:

- `-nb` شامل ہو: notebook links ترجمہ شدہ notebooks کی طرف اشارہ کر سکتے ہیں۔
- `-nb` شامل نہ ہو: notebook links ماخذ notebooks کی طرف اشارہ کرتے رہ سکتے ہیں۔
- `-img` شامل ہو: image links ترجمہ شدہ images کی طرف اشارہ کر سکتے ہیں۔
- `-img` شامل نہ ہو: image links ماخذ images کی طرف اشارہ کرتے رہ سکتے ہیں۔

جب تمام اندرونی لنکس کو ترجیحاً ترجمہ شدہ آؤٹ پٹس کی طرف اشارہ کرنا چاہیے تو مکمل مواد کا ترجمہ چلائیں:

```bash
translate -l "ko" -md -nb -img
```

ترجمے کے بعد لنکس کا جائزہ چلائیں:

```bash
co-op-review -l "ko"
```

## Markdown رینڈرنگ کے مسائل

اگر ترجمہ شدہ Markdown غلط طور پر رینڈر ہو:

- چیک کریں کہ frontmatter کا آغاز اور اختتام `---`.
- چیک کریں کہ code fences کی تعداد ماخذ اور ترجمہ شدہ فائلوں میں یکساں ہے۔
- چلائیں `co-op-review` تاکہ ساخت کے عام مسائل پکڑے جا سکیں۔
- اگر آؤٹ پٹ خراب ہو گیا ہو تو مخصوص فائل کا دوبارہ ترجمہ کریں۔

```bash
co-op-review -l "ko" --format github
```

## GitHub Action چلا لیکن Pull Request نہیں بنا

اگر `peter-evans/create-pull-request` بتاتا ہے کہ branch، base سے آگے نہیں ہے، تو ورک فلو کو commit کرنے کے لیے کوئی فائل نہیں ملی۔

ممکنہ وجوہات:

- ترجمے کے عمل نے کوئی تبدیلی نہیں کی۔
- `.gitignore` شامل نہیں کرتا `translations/`, `translated_images/`، یا ترجمہ شدہ notebooks کو۔
- `add-paths` تیار کردہ آؤٹ پٹ ڈائریکٹریوں سے مطابقت نہیں رکھتا۔
- ترجمے کا مرحلہ وقت سے پہلے ختم ہو گیا۔

حل:

1. تصدیق کریں کہ تیار کردہ فائلیں یہاں موجود ہیں `translations/` یا `translated_images/`.
2. تصدیق کریں کہ `.gitignore` تیار کردہ آؤٹ پٹس کو نظر انداز نہیں کرتا۔
3. مطابقت رکھنے والے استعمال کریں `add-paths`:

   ```yaml
   with:
     add-paths: |
       translations/
       translated_images/
   ```

4. عارضی طور پر translate command میں debug flags شامل کریں:

   ```bash
   translate -l "ko" -md -d -s
   ```

5. تصدیق کریں کہ ورک فلو کی اجازتوں میں یہ شامل ہیں:

   ```yaml
   permissions:
     contents: write
     pull-requests: write
   ```

## ترجمے کا معیار

مشینی تراجم کے لیے انسانی جائزے کی ضرورت ہو سکتی ہے۔ استعمال کریں `evaluate` صرف اس وقت جب آپ تجرباتی معیار کی درجہ بندی اور کم اعتماد والے نتائج کی اصلاح کے ورک فلو چاہتے ہوں۔

!!! تنبیہ "تجرباتی"
    `evaluate` قواعد پر مبنی اور LLM پر مبنی جانچ استعمال کر سکتا ہے، اور اس کا اسکورنگ ماڈل اور میٹا ڈیٹا کا رویہ تبدیل ہو سکتا ہے۔ اسے لازمی CI gates میں شامل نہ کریں، الا یہ کہ آپ کا ورک فلو تبدیلیوں کے لیے تیار ہو۔

قطعی CI جانچ کے لیے، استعمال کریں `co-op-review` اس کے بجائے۔
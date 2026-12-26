# Azure AI سیٹ اپ

متن اور تصاویر کے ترجمے کے لیے Azure OpenAI ترتیب دینے یا OCR کی الگ سروس شامل کرنے کے لیے اس رہنما کو استعمال کریں۔

## Azure Vision Image Analysis سے منتقلی

!!! warning "Azure Vision Image Analysis 4.0، 25 ستمبر 2028 کو بند ہو جائے گا"
    Microsoft نے [Image Analysis 4.0 کو فرسودہ قرار دے دیا ہے](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis)۔ بند ہونے کے بعد درخواستیں ناکام ہو جائیں گی۔ اس فراہم کنندہ کو عارضی طور پر برقرار رکھنے کے لیے واضح طور پر `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` سیٹ کریں اور Azure AI Service کی اسناد برقرار رکھیں۔

0.25.0 سے، غیر متعین یا خالی فراہم کنندہ منتخب کرتا ہے **Azure OpenAI پر GPT-6.1 Terra**. یہ پوری تصویر آپ کے ترتیب دیے ہوئے Azure OpenAI وسائل کو بھیجتا ہے، چاہے OCR کی الگ کنجیاں موجود ہوں۔ اپ گریڈ کرنے سے پہلے اپنے ڈیٹا کی ہینڈلنگ کے تقاضوں اور تعیناتی کی جانچ کریں۔ اس سے `translate -img`متاثر ہوتے ہیں، ایسے رنز جن میں مواد کی قسم کے کوئی فلیگ نہ ہوں، اور API ورک فلو جو تصاویر کا ترجمہ کرتے ہیں۔ صرف متن والے رنز متاثر نہیں ہوتے۔

اپنے پروجیکٹ کی `.env` فائل یا ترجمے کے مرحلے کی `env` GitHub Actions میں درج ذیل میں سے ایک آپشن منتخب کریں۔

| فراہم کنندہ | ترتیب دیں `CO_OP_TRANSLATOR_VISION_PROVIDER` پر | کیا جانچنا ہے |
| --- | --- | --- |
| [Azure OpenAI پر GPT-6.1 Terra](#translate-images-with-azure-openai) | `azure_openai` (طے شدہ) | اپنی Terra تعیناتی ترتیب دیں۔ OCR کی الگ کنجی یا اینڈ پوائنٹ درکار نہیں۔ |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | اپنا متن والا ماڈل برقرار رکھیں۔ تصدیق کریں کہ `AZURE_AI_SERVICE_ENDPOINT` کے پیچھے موجود وسیلہ Read کو سپورٹ کرتا ہے اور کنجی اسی وسیلے کی ہے۔ |


Microsoft کی [OCR منتقلی کی رہنما دستاویز](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) Document Intelligence کو ایک متبادل کے طور پر درج کرتی ہے۔ پورا ورک فلو تبدیل کرنے سے پہلے نئی تصویر کے ساتھ نئے فراہم کنندہ کی جانچ کریں۔ موجودہ تراجم کیش سے دوبارہ استعمال کیے جا سکتے ہیں۔

## پیشگی تقاضے

- Azure سبسکرپشن۔
- Azure AI وسائل اور ماڈل تعیناتیاں بنانے یا استعمال کرنے کی اجازت۔
- اپنے منتخب کردہ فراہم کنندہ کے لیے درکار Azure وسائل تک رسائی۔

## Azure AI پروجیکٹ بنائیں

1. کھولیں [Azure AI Foundry](https://ai.azure.com).
2. پروجیکٹ بنائیں یا منتخب کریں۔
3. پروجیکٹ کے لیے AI ہب بنائیں یا منتخب کریں۔
4. بنانے کے بعد پروجیکٹ کا جائزہ کھولیں۔

## Azure OpenAI ماڈل تعینات کریں

1. پروجیکٹ میں **Models + endpoints**.
2. منتخب کریں **Deploy model**.
3. منتخب کریں `gpt-6.1-terra` طے شدہ تصویری ورک فلو کے لیے، یا متن کے لیے اپنا پسندیدہ ماڈل۔
4. ماڈل تعینات کریں۔
5. اینڈ پوائنٹ، تعیناتی کا نام، ماڈل کا نام، API کلید اور API ورژن نوٹ کر لیں۔

!!! note
    Azure OpenAI API ورژن، Azure AI Foundry میں دکھائے گئے ماڈل ورژن سے الگ ہے۔ اپنی تعیناتی کے لیے معاون API ورژن منتخب کریں۔

## Azure OpenAI کے ساتھ تصاویر کا ترجمہ کریں

جب `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`، تصاویر آپ کی چیٹ تعیناتی استعمال کرتی ہیں۔ کسی دوسرے متن والے ماڈل کے ساتھ، تصاویر طے شدہ طور پر اسی Azure وسیلے پر موجود `gpt-6.1-terra` نامی تعیناتی استعمال کرتی ہیں۔ دونوں میں سے کسی بھی نام کو بدلنے کے لیے `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` سیٹ کریں۔ نمبر والے اسناد کے سیٹ کے لیے مماثل لاحقہ استعمال کریں، مثلاً `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`۔ یہ ترتیب متن کے ترجمے کو کبھی تبدیل نہیں کرتی۔ Co-op Translator تعیناتیاں فراہم نہیں کرتا اور نہ ہی خودکار طور پر فراہم کنندگان تبدیل کرتا ہے۔

ایسی تعیناتی استعمال کریں جو Azure OpenAI v1 Chat Completions اینڈ پوائنٹ پر تصویری اِن پٹ، JSON آبجیکٹ جوابات اور کم استدلالی محنت کو سپورٹ کرتی ہو۔ درج ذیل مثال میں GPT-6.1 Terra استعمال کیا گیا ہے۔ تعیناتی کے نام کی جگہ وہ نام درج کریں جو آپ نے Foundry میں منتخب کیا تھا۔

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

ایک چھوٹے فولڈر پر `translate -l ko -img --root-dir ./sample-images --concurrency 1` چلائیں جس میں نئی تصاویر ہوں۔ موجودہ تراجم ماخذ کے لحاظ سے کیش کیے جاتے ہیں، اس لیے صرف فراہم کنندہ تبدیل کرنے سے انہیں تازہ نہیں کیا جاتا۔

- یہ موڈ پہلا مکمل فریم آپ کی ترتیب دی ہوئی Azure OpenAI تعیناتی کو بھیجتا ہے۔ آپ OCR کی الگ ترتیب چھوڑ سکتے ہیں اور `AZURE_AI_SERVICE_*`شامل نہ کریں۔ معیاری Azure OpenAI ترتیب اور ہیلتھ چیک کے لیے API ورژن برقرار رکھیں۔
- ابتدائی جانچ کے بعد، جس میں تصویر کی ایک چھوٹی آزمائش بھی شامل ہے، ہر تصویر اور ہدفی زبان کے لیے ایک درخواست ماخذ کا متن، ترجمہ اور مستطیلیں واپس کرتی ہے۔ نمبر والے اسناد کے سیٹ پر واپس جانے سے اضافی درخواستیں ہو سکتی ہیں۔ ہر تعیناتی کو یکساں صلاحیتیں سپورٹ کرنی ہوں گی۔
- رینڈرر غیر تبدیل شدہ متن کو اپنی جگہ رہنے دیتا ہے۔ غائب، غلط یا سمیٹے گئے مستطیلوں اور نامکمل جوابات کی صورت میں تصویر محفوظ کرنے سے پہلے ناکام ہو جاتی ہے۔ واضح طور پر خالی فہرست دینے سے اصل تصویر برقرار رہتی ہے۔
- شائع کرنے سے پہلے نتائج کا جائزہ لیں۔ الفاظ درست ہونے کے باوجود چھوٹے لیبل، گھوما ہوا متن، لپٹے ہوئے جملے اور قریب موجود آئیکنز غلط جگہ پر ہو سکتے ہیں۔

## تصاویر کے لیے الگ OCR ترتیب دیں

تصویر کا ترجمہ متن اور پکسل کثیرالاضلاع نکالتا ہے، متن کا ترجمہ کرتا ہے، پھر ترجمہ شدہ سطروں کو ماخذ تصویر میں دوبارہ رینڈر کرتا ہے۔ یہ پوری تصویر نئے سرے سے نہیں بناتا۔

اختیاری الگ OCR کے لیے **Document Intelligence Read** API ورژن `2024-11-30`کے ساتھ استعمال کریں۔ Document Intelligence وسیلہ یا Foundry کا ایسا/Azure AI Services وسیلہ استعمال کریں جو اس API کو سپورٹ کرتا ہو۔ اسے منتخب کرنے کے لیے `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`استعمال کریں۔ OCR کی اسناد بھی وہی `AZURE_AI_SERVICE_*` ذیل کے متغیرات استعمال کرتی ہیں، جن میں نمبر والے متبادل سیٹ بھی شامل ہیں۔

ماخذ PNG، JPEG اور WebP تصاویر کو OCR کے لیے PNG میں معمول کے مطابق تبدیل کیا جاتا ہے، مگر رینڈرر کی پکسل گرڈ تبدیل نہیں ہوتی۔ موجودہ رینڈرر کی طرح، متحرک تصویر کے صرف پہلے فریم کا ترجمہ ہوتا ہے۔

Document Intelligence منتخب کرنے پر Read سے براہِ راست رابطے کی جانچ ہوتی ہے۔

اپنے Azure AI پروجیکٹ میں Azure AI Services کی کلید اور اینڈ پوائنٹ تلاش کریں۔

![Azure AI سروس کی معلومات تلاش کریں](../../../docs/assets/find-azure-ai-info.png)

نوٹ کریں:

- Azure AI Service اینڈ پوائنٹ
- Azure AI Service API کلید

## ماحولیاتی متغیرات

اسناد اپنے `.env` فائل یا CI رازدارانہ متغیرات میں شامل کریں۔

```bash
# Separate OCR with Document Intelligence Read
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"

# Example text provider for translating extracted lines
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

متن کا ماڈل قابلِ ترتیب رہتا ہے: Terra ایک مثال ہے، کوئی سخت کوڈ شدہ ضرورت نہیں۔ Luna استعمال کرنے کے لیے، ماڈل اور تعیناتی کے متغیرات کو اپنی دستیاب Luna تعیناتی کے مطابق سیٹ کریں۔ منتخب کردہ تعیناتی کو ساختہ ترجمہ آؤٹ پٹ سپورٹ کرنا اور OCR کی ہر سطر کے لیے ایک آؤٹ پٹ برقرار رکھنا ضروری ہے۔

آپ `azure_openai` منتخب رکھ کر اسی `AZURE_AI_SERVICE_*` اسناد کو متبادل کے طور پر بھی ترتیب دے سکتے ہیں۔ اگر Azure OpenAI تصویر کا غلط یا نامکمل جواب دے، تو Co-op Translator صرف اسی تصویر اور زبان کے لیے Document Intelligence Read کے ساتھ دوبارہ کوشش کرتا ہے اور نکالی گئی سطروں کا چھوٹے بیچوں میں ترجمہ کرتا ہے۔ OCR کی اسناد نہ ہونے پر اصل جواب کی خرابی کی اطلاع دی جاتی ہے۔

پہلے صرف تصاویر کا ایک چھوٹا ترجمہ چلائیں:

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

ناکام تصاویر کو ناکامی کے طور پر رپورٹ کیا جاتا ہے اور CLI جزوی ناکامی کی صورت میں صفر سے مختلف ایگزٹ کوڈ دیتا ہے۔ ان کی جگہ اصل تصویر کی کامیاب دکھائی دینے والی نقول نہیں رکھی جاتیں، اور اگلی بار دوبارہ کوشش ہوتی ہے۔ کامیاب تصاویر جن میں کوئی متن نہ پہچانا گیا ہو، اصل تصویر برقرار رکھ سکتی ہیں۔ واضح کامیابی کی حیثیت محفوظ کیے جانے سے پہلے بنایا گیا تصویری میٹاڈیٹا ایک بار پھر پراسیس کیا جاتا ہے، کیونکہ پرانا میٹاڈیٹا اصل تصویر پر ناکام فال بیک کی نشاندہی کر سکتا ہے۔

Co-op Translator اختیاری متبادل اسناد کے سیٹ بھی سپورٹ کرتا ہے۔ مکمل فراہم کنندہ سیٹ کی نقل بنائیں اور لاحقے استعمال کریں، مثلاً `_1` یا `_2`؛ متبادل سیٹ کے تمام متغیرات میں ایک ہی لاحقہ ہونا چاہیے۔

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## اگلے مراحل

- واپس جائیں [ترتیب](configuration.md) پر تاکہ مقامی یا CI ماحولیاتی متغیرات سیٹ کر سکیں۔
- ترجمے کے کمانڈز کے لیے [CLI حوالہ](cli.md) استعمال کریں۔
- ترجمے کی پل درخواستوں کو خودکار بنانے کے لیے [GitHub Actions](github-actions.md) استعمال کریں۔
# الإعدادات

يتطلب Co-op Translator مزودًا واحدًا لنموذج لغوي. وتتطلب ترجمة الصور أيضًا [مزودًا للصور](#azure-ai-vision).

تُقرأ الإعدادات من متغيرات البيئة. للمشروعات المحلية، ضعها في `.env` ملف في جذر المشروع.

لإعداد موارد Azure، راجع [إعداد Azure AI](azure-ai-setup.md).

## إعداد بيئة التشغيل المحلية

استخدم بيئة افتراضية قبل تشغيل CLI محليًا. يدعم Co-op Translator إصدارات Python من 3.11 إلى 3.14.

للاستخدام المعتاد لـ CLI، ثبّت الحزمة المنشورة داخل بيئة افتراضية:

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

### تطوير المستودع

لتطوير المستودع، ثبّت التبعيات من جذر المشروع بدلًا من ذلك:

```bash
poetry install
poetry run translate --help
```

بعد إتاحة CLI، اضبط مزودًا واحدًا لنموذج لغوي في `.env`.

## اختيار المزوّد

يكتشف البرنامج المزوّدين تلقائيًا بهذا الترتيب:

1. Azure OpenAI
2. OpenAI
3. Anthropic

تتطلب الترجمة بيانات اعتماد المزوّد، باستثناء المعاينات مثل `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`، و `run_review` عمليات صيانة حتمية ولا تتطلب بيانات اعتماد للمزوّد.

## الواجهة الخلفية لعميل النموذج

بدءًا من Co-op Translator 0.22.0، تستخدم Azure OpenAI وOpenAI وAnthropic إطار عمل Microsoft Agent افتراضيًا. لا يلزم ضبط أي إعداد للواجهة الخلفية للاستخدام المعتاد.

يظل Semantic Kernel متاحًا مؤقتًا للتوافق. لاختياره صراحةً، عيّن:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

يؤدي استخدام Semantic Kernel إلى إصدار تحذير بالإهمال. ومن المخطط نقل Semantic Kernel إلى تبعية اختيارية في الحزمة 0.23.0 وإزالة التكامل في 0.24.0، وفقًا لنتائج التوافق وملاحظات المستخدمين. يتطلب Anthropic `agent-framework`؛ ويؤدي الاختيار الصريح لـ `semantic-kernel` مع Anthropic إلى خطأ في الإعدادات. تؤدي القيم غير الصالحة إلى فشل أثناء تهيئة المترجم المدعوم بمزوّد بدلًا من الرجوع تلقائيًا إلى خيار بديل. تابع عملية الإطلاق وأبلغ عن العوائق في [مشكلة GitHub #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

استخدم Azure OpenAI عندما يكون النموذج منشورًا في Azure AI Foundry أو Azure OpenAI Service.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

يتحقق فحص الاتصال من نقطة النهاية ومفتاح API وإصدار API واسم النشر قبل بدء الترجمة.

## OpenAI

استخدم OpenAI عند استدعاء واجهة OpenAI API مباشرةً.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` مطلوب لأن المترجم يحتاج إلى نموذج محادثة محدد صراحةً لإجراء استدعاءات API.

اترك `OPENAI_ORG_ID` و `OPENAI_BASE_URL` بدون تعيين للإعداد الافتراضي. أضف معرّف المؤسسة فقط إذا كان حسابك يحتاج إليه، أو عنوان URL أساسيًا فقط عند استخدام نقطة نهاية مخصصة. لا تنسخ قيمًا مؤقتة للإعدادات الاختيارية.

## Anthropic Claude

استخدم Anthropic عند استدعاء واجهة Claude API مباشرةً. أنشئ [مفتاح Anthropic API](https://platform.claude.com/docs/en/get-started) واختر [معرّف نموذج Claude](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` و `ANTHROPIC_MODEL` مطلوبان. لا تحتاج إلى تعيين `CO_OP_TRANSLATOR_MODEL_CLIENT`؛ إذ إن Agent Framework هو الواجهة الخلفية الافتراضية.

اترك `ANTHROPIC_BASE_URL` بدون تعيين لاستخدام Anthropic API. عيّنه فقط عند استخدام نقطة نهاية مخصصة.

`ANTHROPIC_MAX_TOKENS` تكون القيمة الافتراضية `8192`، ما يتيح مساحة للبرامج النصية كثيفة الرموز مثل Meitei Mayek. خفّضها إذا كان النموذج أو نقطة النهاية المتوافقة مع Anthropic يحدّ من المخرجات بأقل من ذلك.

## Azure AI Vision

تكون ترجمة الصور افتراضيًا على [GPT-6.1 Terra على Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). وهي تستخدم نشر Terra للمحادثة، أو النشر المسمى `gpt-6.1-terra`لنموذج نصي مختلف. عيّن `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` لنشر مخصص. ولا تغيّر مفاتيح OCR المنفصلة الخيار الافتراضي.

بالنسبة إلى OCR المنفصل، اضبط Document Intelligence Read إلى جانب مزوّد النص الحالي (Azure OpenAI أو OpenAI أو Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

يتطلب المزوّد القديم `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. ستوقف Microsoft Image Analysis 4.0 في **25 سبتمبر 2028**. [راجع خطوات الترحيل](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

إذا اختيرت ترجمة الصور مع `-img`, `images=True`، أو بدون عامل تصفية لنوع المحتوى، فسيتحقق البرنامج من إعدادات Vision قبل بدء الترجمة.

## مجموعات متعددة من بيانات الاعتماد

تدعم طبقة الإعدادات مجموعات متعددة من بيانات الاعتماد عبر إضافة اللاحقة نفسها إلى المتغيرات باستخدام الفهرس نفسه:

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

يجب أن تكون كل مجموعة مكتملة. يختار فحص السلامة مجموعة صالحة قبل متابعة الترجمة.

تدعم OpenAI وAnthropic اصطلاح اللاحقة نفسه. أبقِ كل متغير في مجموعة بيانات الاعتماد على اللاحقة نفسها، بما في ذلك القيم الاختيارية مثل `OPENAI_BASE_URL_1` أو `ANTHROPIC_BASE_URL_1`.

## متطلبات الأوامر

| الأمر أو واجهة API | يتطلب LLM | يتطلب Vision | ملاحظات |
| --- | --- | --- | --- |
| `translate -md` | نعم | لا | يترجم Markdown فقط. |
| `translate -nb` | نعم | لا | يترجم دفاتر الملاحظات فقط. |
| `translate -img` | نعم | نعم | يترجم الصور فقط. |
| `translate` من دون أعلام للنوع | نعم | نعم | يتضمن الوضع الافتراضي Markdown ودفاتر الملاحظات والصور. |
| `evaluate` | نعم | لا | يستخدم تقييم LLM ما لم يتم اختيار `--fast` . |
| `migrate-links` | لا | لا | ينفّذ ترحيل الروابط محليًا دون استدعاء المزوّد. |
| `co-op-review` | لا | لا | ينفّذ فحوصًا حتمية لبنية الترجمة وحداثتها وMarkdown ودفاتر الملاحظات والروابط المحلية. |
| `run_translation(markdown=True)` | نعم | لا | ترجمة Markdown برمجيًا. |
| `run_translation(images=True)` | نعم | نعم | ترجمة الصور برمجيًا. |
| `run_review(...)` | لا | لا | مراجعة حتمية برمجيًا. |

## مجلدات الإخراج

مجلد إخراج ترجمة النص الافتراضي:

```text
translations/<language-code>/<source-relative-path>
```

مجلد إخراج الصور المترجمة الافتراضي:

```text
translated_images/<language-code>/<source-relative-path>
```

يمكن لواجهة Python البرمجية تجاوز هذه المجلدات باستخدام `translations_dir` و `image_dir`.
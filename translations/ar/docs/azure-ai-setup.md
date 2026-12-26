# إعداد Azure AI

استخدم هذا الدليل لإعداد Azure OpenAI لترجمة النصوص والصور أو لإضافة خدمة OCR منفصلة.

## الترحيل من Azure Vision Image Analysis

!!! warning "يتوقف Azure Vision Image Analysis 4.0 عن العمل في 25 سبتمبر 2028"
    أعلنت Microsoft عن [إيقاف Image Analysis 4.0](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis). ستفشل الطلبات بعد إيقاف الخدمة. للاحتفاظ بهذا المزوّد مؤقتًا، عيّن صراحةً `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` واحتفظ ببيانات اعتماد Azure AI Service.

بدءًا من الإصدار 0.25.0، يؤدي عدم تعيين المزوّد أو تركه فارغًا إلى اختيار **GPT-6.1 Terra على Azure OpenAI**. يرسل هذا الإعداد الصورة كاملةً إلى مورد Azure OpenAI الذي أعددته، حتى في حال وجود مفاتيح OCR منفصلة. تحقّق من متطلبات معالجة بياناتك وإعداد النشر قبل الترقية. ويؤثر ذلك في `translate -img`، وعمليات التشغيل التي لا تتضمن علامات نوع المحتوى، وسير عمل API الذي يترجم الصور. أما عمليات التشغيل التي تقتصر على النصوص فلا تتأثر.

اختر أحد هذه الخيارات في ملف `.env` لمشروعك أو في خطوة الترجمة ضمن `env` في GitHub Actions.

| المزوّد | عيّن `CO_OP_TRANSLATOR_VISION_PROVIDER` إلى | ما يجب التحقق منه |
| --- | --- | --- |
| [GPT-6.1 Terra على Azure OpenAI](#translate-images-with-azure-openai) | `azure_openai` (الافتراضي) | أعدّ نشر Terra. لا حاجة إلى مفتاح OCR أو نقطة نهاية منفصلة. |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | احتفظ بنموذج النصوص. تحقّق من أن المورد الذي يقف وراء `AZURE_AI_SERVICE_ENDPOINT` يدعم Read وأن المفتاح تابع لذلك المورد. |


يسرد دليل الترحيل الخاص بـ Microsoft، [دليل الترحيل لـ OCR](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) ، خدمة Document Intelligence كبديل. اختبر المزوّد الجديد بصورة حديثة قبل تحويل سير العمل بالكامل. ويمكن إعادة استخدام الترجمات الحالية من ذاكرة التخزين المؤقت.

## المتطلبات الأساسية

- اشتراك Azure.
- إذن لإنشاء موارد Azure AI ونشر النماذج أو استخدامها.
- إمكانية الوصول إلى موارد Azure المطلوبة من قِبل المزوّد الذي اخترته.

## إنشاء مشروع Azure AI

1. افتح [Azure AI Foundry](https://ai.azure.com).
2. أنشئ مشروعًا أو حدّده.
3. أنشئ مركز AI للمشروع أو حدّده.
4. افتح نظرة عامة على المشروع بعد إنشائه.

## نشر نموذج Azure OpenAI

1. في المشروع، افتح **النماذج + نقاط النهاية**.
2. حدّد **نشر النموذج**.
3. اختر `gpt-6.1-terra` لسير عمل الصور الافتراضي، أو النموذج الذي تفضّله للنصوص.
4. انشر النموذج.
5. دوّن نقطة النهاية واسم النشر واسم النموذج ومفتاح API وإصدار API.

!!! note
    إصدار Azure OpenAI API منفصل عن إصدار النموذج الظاهر في Azure AI Foundry. اختر إصدار API مدعومًا لعملية النشر.

## ترجمة الصور باستخدام Azure OpenAI

عندما يكون `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`، تستخدم الصور عملية نشر الدردشة. ومع نموذج نصوص آخر، تستخدم الصور افتراضيًا عملية النشر المسماة `gpt-6.1-terra` على مورد Azure نفسه. عيّن `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` لتجاوز أي من الاسمين. ولمجموعات بيانات الاعتماد المرقّمة، استخدم اللاحقة المطابقة، مثل `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`. لا يغيّر هذا الإعداد ترجمة النصوص مطلقًا. ولا ينشئ Co-op Translator عمليات نشر ولا يبدّل المزوّدين تلقائيًا.

استخدم عملية نشر تدعم إدخال الصور واستجابات كائنات JSON وجهد استدلال منخفضًا على نقطة نهاية Azure OpenAI v1 Chat Completions. يستخدم المثال التالي GPT-6.1 Terra. استبدل اسم عملية النشر بالاسم الذي اخترته في Foundry.

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

شغّل `translate -l ko -img --root-dir ./sample-images --concurrency 1` على مجلد صغير يحتوي على صور حديثة. تُخزَّن الترجمات الحالية مؤقتًا بحسب المصدر، لذا فإن تبديل المزوّد وحده لا يؤدي إلى تحديثها.

- يرسل هذا الوضع الإطار الأول كاملًا إلى عملية نشر Azure OpenAI التي أعددتها. يمكنك تخطي إعداد OCR المنفصل وحذف `AZURE_AI_SERVICE_*`. احتفظ بإصدار API لإعداد Azure OpenAI القياسي وفحص السلامة.
- بعد فحوصات بدء التشغيل، بما فيها اختبار صورة صغير، يعيد طلب واحد لكل صورة ولكل لغة مستهدفة النص المصدر والترجمة والمستطيلات. وقد يؤدي الرجوع إلى مجموعة بيانات اعتماد مرقّمة إلى إضافة طلبات. يجب أن تدعم كل عملية نشر الإمكانات نفسها.
- يُبقي العارض النصوص التي لم تتغير في مواضعها. وتؤدي المستطيلات المفقودة أو غير الصالحة أو المنهارة، وكذلك الاستجابات غير المكتملة، إلى فشل معالجة الصورة قبل حفظها. أما القائمة الفارغة الصريحة فتبقي الصورة الأصلية.
- افحص النتائج قبل نشرها. فقد توضع التسميات الصغيرة والنصوص المدارة والجمل الملتفة والأيقونات القريبة في غير مواضعها، حتى إن كانت الكلمات صحيحة.

## إعداد OCR منفصل للصور

تستخرج ترجمة الصور النصوص ومضلعات البكسل، ثم تترجم النصوص، وبعد ذلك تعرض الأسطر المترجمة مجددًا على الصورة المصدر. ولا تعيد إنشاء الصورة بأكملها.

لاستخدام OCR منفصل اختياريًا، استخدم **Document Intelligence Read** مع إصدار API `2024-11-30`. استخدم مورد Document Intelligence أو مورد Foundry من نوع/Azure AI Services يدعم واجهة API هذه. حدّده باستخدام `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`. تستخدم بيانات اعتماد OCR متغيرات `AZURE_AI_SERVICE_*` أدناه نفسها، بما فيها مجموعات الرجوع المرقّمة.

تُحوَّل صور المصدر بصيغ PNG وJPEG وWebP إلى PNG لإجراء OCR دون تغيير شبكة بكسلات العارض. وكما هو الحال مع العارض الحالي، لا تُترجم إلا اللقطة الأولى من الصورة المتحركة.

يؤدي تحديد Document Intelligence إلى فحص الاتصال بخدمة Read مباشرةً.

في مشروع Azure AI، ابحث عن مفتاح Azure AI Services ونقطة النهاية.

![العثور على معلومات خدمة Azure AI](../../../docs/assets/find-azure-ai-info.png)

دوّن ما يلي:

- نقطة نهاية Azure AI Service
- مفتاح API لـ Azure AI Service

## متغيرات البيئة

أضف بيانات الاعتماد إلى ملف `.env` أو إلى أسرار CI.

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

يظل نموذج النصوص قابلًا للضبط؛ فـ Terra مثال وليس متطلبًا ثابتًا في الشيفرة. لاستخدام Luna، عيّن متغيرات النموذج وعملية النشر إلى عملية نشر Luna المتاحة لديك. يجب أن تدعم عملية النشر المحددة إخراج ترجمة منظّمًا وأن تحافظ على مخرج واحد لكل سطر OCR.

يمكنك أيضًا الإبقاء على `azure_openai` محددًا وإعداد بيانات الاعتماد نفسها الخاصة بـ `AZURE_AI_SERVICE_*` كخيار احتياطي. إذا أعاد Azure OpenAI استجابة صورة غير صالحة أو مبتورة، يعيد Co-op Translator المحاولة لتلك الصورة واللغة فقط باستخدام Document Intelligence Read، ويترجم الأسطر المستخرجة على دفعات صغيرة. وفي حال عدم توفر بيانات اعتماد OCR، يُبلّغ عن خطأ الاستجابة الأصلية.

ابدأ بترجمة صغيرة للصور فقط:

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

يُبلّغ عن الصور الفاشلة بوصفها حالات فشل، مع خروج CLI برمز غير صفري يشير إلى فشل جزئي. ولا تُستبدل بنسخ تبدو ناجحة من الصورة الأصلية، بل يُعاد إجراء المحاولة في التشغيل التالي. وقد تحتفظ الصور الناجحة التي لم يُتعرّف فيها على أي نص بالصورة الأصلية. وتُعاد معالجة بيانات الصور الوصفية المنشأة قبل تسجيل حالة نجاح صريحة مرة واحدة، إذ قد تصف البيانات الوصفية الأقدم حالة رجوع فاشلة إلى الصورة الأصلية.

يدعم Co-op Translator أيضًا مجموعات اختيارية من بيانات اعتماد الرجوع. انسخ مجموعة كاملة للمزوّد مع لاحقات مثل `_1` أو `_2`؛ ويجب أن تستخدم جميع المتغيرات في مجموعة الرجوع اللاحقة نفسها.

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## الخطوات التالية

- ارجع إلى [الإعداد](configuration.md) لإعداد متغيرات البيئة المحلية أو الخاصة بـ CI.
- استخدم [مرجع CLI](cli.md) لأوامر الترجمة.
- استخدم [GitHub Actions](github-actions.md) لأتمتة طلبات السحب الخاصة بالترجمة.
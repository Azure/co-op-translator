# اللغات المدعومة

يدعم Co-op Translator رموز اللغات التالية لإخراج ترجمة النصوص ودفاتر الملاحظات والصور.

إذا أردت إضافة لغة جديدة، فحدّث تعيينات اللغة والخطوط ضمن `src/co_op_translator/fonts/` واختبر اللغة قبل فتح طلب سحب.

| رمز اللغة | اسم اللغة | الخط | دعم RTL | المشكلات المعروفة |
| --- | --- | --- | --- | --- |
| en | الإنجليزية | NotoSans-Medium.ttf | لا | لا |
| fr | الفرنسية | NotoSans-Medium.ttf | لا | لا |
| es | الإسبانية | NotoSans-Medium.ttf | لا | لا |
| de | الألمانية | NotoSans-Medium.ttf | لا | لا |
| ru | الروسية | NotoSans-Medium.ttf | لا | لا |
| ar | العربية | NotoSansArabic-Medium.ttf | نعم | لا |
| fa | الفارسية (فارسي) | NotoSansArabic-Medium.ttf | نعم | لا |
| ur | الأردية | NotoSansArabic-Medium.ttf | نعم | لا |
| zh-CN | الصينية (المبسطة) | NotoSansCJK-Medium.ttc | لا | لا |
| zh-MO | الصينية (التقليدية، ماكاو) | NotoSansCJK-Medium.ttc | لا | لا |
| zh-HK | الصينية (التقليدية، هونغ كونغ) | NotoSansCJK-Medium.ttc | لا | لا |
| zh-TW | الصينية (التقليدية، تايوان) | NotoSansCJK-Medium.ttc | لا | لا |
| ja | اليابانية | NotoSansCJK-Medium.ttc | لا | لا |
| ko | الكورية | NotoSansCJK-Medium.ttc | لا | لا |
| hi | الهندية | NotoSansDevanagari-Medium.ttf | لا | لا |
| bn | البنغالية | NotoSansBengali-Medium.ttf | لا | لا |
| mr | الماراثية | NotoSansDevanagari-Medium.ttf | لا | لا |
| ne | النيبالية | NotoSansDevanagari-Medium.ttf | لا | لا |
| pa | البنجابية (الغورموخية) | NotoSansGurmukhi-Medium.ttf | لا | لا |
| pt-PT | البرتغالية (البرتغال) | NotoSans-Medium.ttf | لا | لا |
| pt-BR | البرتغالية (البرازيل) | NotoSans-Medium.ttf | لا | لا |
| it | الإيطالية | NotoSans-Medium.ttf | لا | لا |
| lt | الليتوانية | NotoSans-Medium.ttf | لا | لا |
| pl | البولندية | NotoSans-Medium.ttf | لا | لا |
| tr | التركية | NotoSans-Medium.ttf | لا | لا |
| el | اليونانية | NotoSans-Medium.ttf | لا | لا |
| th | التايلاندية | NotoSansThai-Medium.ttf | لا | لا |
| sv | السويدية | NotoSans-Medium.ttf | لا | لا |
| da | الدنماركية | NotoSans-Medium.ttf | لا | لا |
| no | النرويجية | NotoSans-Medium.ttf | لا | لا |
| fi | الفنلندية | NotoSans-Medium.ttf | لا | لا |
| nl | الهولندية | NotoSans-Medium.ttf | لا | لا |
| he | العبرية | NotoSansHebrew-Medium.ttf | نعم | لا |
| vi | الفيتنامية | NotoSans-Medium.ttf | لا | لا |
| id | الإندونيسية | NotoSans-Medium.ttf | لا | لا |
| ms | الملايوية | NotoSans-Medium.ttf | لا | لا |
| tl | التاغالوغية (الفلبينية) | NotoSans-Medium.ttf | لا | لا |
| sw | السواحيلية | NotoSans-Medium.ttf | لا | لا |
| hu | المجرية | NotoSans-Medium.ttf | لا | لا |
| cs | التشيكية | NotoSans-Medium.ttf | لا | لا |
| sk | السلوفاكية | NotoSans-Medium.ttf | لا | لا |
| ro | الرومانية | NotoSans-Medium.ttf | لا | لا |
| bg | البلغارية | NotoSans-Medium.ttf | لا | لا |
| sr | الصربية (السيريلية) | NotoSans-Medium.ttf | لا | لا |
| hr | الكرواتية | NotoSans-Medium.ttf | لا | لا |
| sl | السلوفينية | NotoSans-Medium.ttf | لا | لا |
| uk | الأوكرانية | NotoSans-Medium.ttf | لا | لا |
| my | البورمية (ميانمارية) | NotoSansMyanmar-Medium.ttf | لا | لا |
| ta | التاميلية | NotoSansTamil-Medium.ttf | لا | لا |
| et | الإستونية | NotoSans-Medium.ttf | لا | لا |
| pcm | الإنجليزية المبسطة النيجيرية | NotoSans-Medium.ttf | لا | لا |
| te | التيلوغوية | NotoSans-Medium.ttf | لا | لا |
| ml | المالايالامية | NotoSans-Medium.ttf | لا | لا |
| kn | الكانادا | NotoSans-Medium.ttf | لا | لا |
| km | الخميرية | NotoSansKhmer-Medium.ttf | لا | لا |

## اللغات غير المدعومة مؤقتًا

| رمز اللغة | اسم اللغة | الحالة | السبب |
| --- | --- | --- | --- |
| mni | المانيبورية (ميتي ماييك) | غير مدعومة مؤقتًا | لا تنتج عمليات نشر النموذج الحالية مخرجات صحيحة بلغة ميتي ماييك بشكل موثوق. وقد استُبعدت من `all` الترجمات، وتفشل الطلبات الصريحة قبل إجراء أي استدعاء للنموذج. ستُعاد مراجعة الدعم بعد تحديثات النماذج المستقبلية، وسيُستأنف بمجرد اجتياز فحوصات جودة الترجمة. |

## التحقق من جودة الكتابة

تُكتب بعض اللغات بأنظمة كتابة لا تنتجها النماذج بشكل موثوق. فقد يُبقي النموذج الضعيف النص الإنجليزي المصدر كما هو، أو ينقل اللغة المستهدفة صوتيًا بأحرف لاتينية، أو يلجأ إلى نظام كتابة مختلف. لمنع حفظ مثل هذه المخرجات على أنها ترجمة ناجحة، يمكن للغة أن تحدد `script_quality` سياسة في `src/co_op_translator/fonts/font_language_mappings.yml`:

```yaml
mni:
  name: "Manipuri (Meitei Mayek)"
  font: "NotoSansMeeteiMayek-Medium.ttf"
  script_quality:
    required_blocks: ["ABC0-ABFF", "AAE0-AAFF"]   # Meetei Mayek + Extensions
    forbidden_blocks: ["0980-09FF"]               # Bengali script
    min_required_share: 0.6
    max_forbidden_share: 0.02
```

بعد ترجمة كل مقطع، تُزال مقاطع التعليمات البرمجية والعناصر النائبة وعناوين URL ووجهات الروابط وعلامات HTML، ثم تُصنّف الأحرف المتبقية حسب كتلة Unicode. يُرفض المقطع عندما تقل نسبة الأحرف التي تقع ضمن `min_required_share` عن `required_blocks`، أو تتجاوز النسبة التي تقع ضمن `max_forbidden_share` النسبة `forbidden_blocks`تُسمح الأحرف اللاتينية حتى النسبة المتبقية، كي تبقى أسماء المنتجات والمعرّفات والاختصارات مكتوبة بالأحرف اللاتينية. ولا تخضع المقاطع التي يقل عدد `min_letters` أحرفها عن (الافتراضي 20) للتقييم.

تُعاد محاولة ترجمة المقطع المرفوض مرة واحدة باستخدام المطالبة نفسها. وإذا فشلت المحاولة مرة أخرى، يفشل الملف مع ظهور خطأ `script_quality` بدلًا من كتابته، ويتضمن حدث الترجمة `block_retry` النسب المقاسة. وتُطبّق مهام Agent Framework الفحص نفسه في `finish_markdown_agent_translation` وتُصدر خطأ `ValueError` يسمي المقاطع التي فشلت.

لا تتأثر اللغات التي لا تحتوي على كتلة `script_quality` .

## إضافة لغة

لإضافة دعم لغة جديدة:

1. أضف رمز اللغة واسم العرض إلى أدوات اللغة.
2. أضف خطًا أو عيّنه في `src/co_op_translator/fonts/font_language_mappings.yml`.
3. اختبر مخرجات ترجمة Markdown والصور.
4. افتح طلب سحب يتضمن التعيين وملاحظات التحقق.
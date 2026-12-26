# أوامر سير العمل

شغّل الأوامر باستخدام بيئة Python الخاصة بالمشروع ومن جذر المصدر،
ما لم يُحدَّد جذر صراحةً. استبدل اللغات الواردة في المثال بـ
اختيار المستخدم.

## ترجمة المستودع ومزامنته

بالنسبة إلى Markdown ودفاتر الملاحظات ضمن تخطيط `translations/<lang>/` افتراضي:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

استخدم فقط `-md` عندما تكون دفاتر الملاحظات خارج النطاق. من دون علامة لنوع المحتوى،
تشمل الترجمة الصور وتتطلب إعداد Vision.
تتحقق واجهة CLI للمراجعة من Markdown ودفاتر الملاحظات معًا؛ استخدم `run_review` مع
أنواع صريحة عندما تكون الحاجة إلى مراجعة أضيق نطاقًا. تُبلغ المراجعة عن حالة خروج غير صفرية
أو ترفع `RuntimeError` عبر Python عند العثور على أخطاء. افحص
المشكلات المُبلّغ عنها قبل اعتبار ذلك إخفاقًا في التنفيذ.

يُجري الأمر الثاني استدعاءات إلى المزوّد ويكتب الملفات. ويمكن للتنسيق المعتاد
أيضًا تحديث جداول اللغات في README، وترحيل مجلدات اللغات القديمة، و
تنظيف الترجمات اليتيمة. افحص الفروقات النهائية. `-y` يزيل
المطالبات التفاعلية؛ لكنه لا يوسّع نطاق تفويض المستخدم.

يستخدم التقدّم المنظّم `co-op.translation.event.v1`اقرأ `type`, `stage_key`,
`language`, `current_path`, `completed`و `total` عند توفرهما. تكون الأعداد خاصة بكل مرحلة. افحص الأخطاء والمراجعة النهائية، لا الحدث الأخير وحده.
لا يكتب ملف أحداث.
`--dry-run` بالنسبة إلى التخطيطات المخصصة، استخدم واجهة API العامة. يعمل هذا دون الاعتماد على علامات مجلد الإخراج الأحدث في CLI:

راجع التخطيطات المخصصة بعناية: إذا تعامل التشخيص مع الترجمات المُنشأة
على أنها ملفات مصدر، فتحقق من الاكتشاف والاستثناءات قبل تفسير العدد.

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

لا تحذف الترجمات ولا تكتم فئة تحذيرات كاملة كي تنجح المراجعة.
بالنسبة إلى MCP الحالي، استدعِ
بالإعدادات نفسها و

. لتنفيذ العمل الذي سبق التصريح به، عيّن `run_translation` و
`dry_run=true`. افحص `dry_run=false` و
`confirm_write=true`. استخدم `ok`, `error`بعد ذلك. قد تختلف مساحة أسماء الأدوات باختلاف المضيف. `events`Markdown بمساعدة الوكيل `run_review`
تستخدم واجهة Python API العامة وMCP عقد التحضير

## والإنهاء نفسه. عند استخدام Python،

احفظ المهمة والمقاطع المترجمة بتنسيق JSON بترميز UTF-8 خارج نطاق فحص المصدر إذا/كانت الأوامر المنفصلة بحاجة إلى مشاركة الحالة. لا تحتفظ بحالة المهمة في الذاكرة فقط
بين عمليات shell.
و
أعلاه هما المصدر والترجمات الفعلية التي يقدّمها وكيل المضيف. وهما ليسا حلقة مزوّد تلقائية.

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

`source_text` إذا غيّر المسار الوجهة المسارات النسبية، فاستدعِ `completed_translations` قبل الحفظ وافحص أمثلة التعليمات البرمجية التي أُعيدت كتابتها:
مع MCP، أرسل النص الأصلي كاملًا
والمقاطع المترجمة إلى `rewrite_markdown_paths`
، ثم اكتب ما أُعيد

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

دفاتر ملاحظات بمساعدة الوكيل `job` استخدم
`finish_markdown_agent_translation`و `content`.

## بدلًا من ذلك. ترجم

مقاطع خلايا Markdown المُعادة. حافظ على معرّفات الخلايا والتعليمات البرمجية والمخرجات `start_notebook_agent_translation(notebook, language_code, source_path)` وعدادات التنفيذ والبيانات الوصفية لدفتر الملاحظات. استخدم
`finish_notebook_agent_translation(job, translated_chunks)` للمسارات التي تغيّرت.
تخزّن نتيجة الإنهاء سلسلة JSON في
؛ ويستخدم Markdown `rewrite_notebook_paths` . افحص
، وحلّل JSON لدفتر الملاحظات `result["notebook"]`، وقارن الخلايا غير التابعة لـ Markdown بالمصدر.
الإعدادات والمرجع الحالي `result["content"]`استخدم الإعدادات الحالية. تحتاج دفعات المستودع إلى بيانات اعتماد Azure OpenAI أو OpenAI أو `result["warnings"]`Anthropic؛ كما يتطلب نص الصور Azure AI Vision. أما وضع وكيل المضيف
الموضّح أعلاه فلا يستخدم بيانات اعتماد هؤلاء المزوّدين.

## إعداد المزوّد

واجهة Python API
إعداد MCP وأدواته
مرجع CLI

- [راجع تعليمات الإصدار المثبّت والمراجع التالية عندما يختلف السلوك.](https://azure.github.io/co-op-translator/configuration/)
- [واجهة Python API](https://azure.github.io/co-op-translator/api/)
- [إعداد MCP وأدواته](https://azure.github.io/co-op-translator/mcp/)
- [مرجع CLI](https://azure.github.io/co-op-translator/cli/)

استشر تعليمات الإصدار المثبّت وهذه المراجع عندما يختلف السلوك.
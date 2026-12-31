# واجهة Python البرمجية

تُصدَّر واجهة Python البرمجية العامة المستقرة من `co_op_translator.api`. تستخدم معظم عمليات التكامل أحد مسارات العمل التالية:

| السيناريو | استخدم هذا عندما | واجهات API الرئيسية |
| --- | --- | --- |
| ترجمة ملفات أو مستندات منفردة | يقرأ تطبيقك المحتوى المصدر، ويستدعي Co-op Translator لترجمته، ويحدد مكان حفظ النتيجة. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| إعداد المحتوى لترجمته بواسطة وكيل المضيف | سيترجم مضيف MCP أو نموذج التطبيق لديك أجزاء المحتوى، بينما يتولى Co-op Translator تقسيمها وإعادة تجميعها. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| ترجمة مستودع كامل | تريد أن تعمل واجهة Python البرمجية مثل CLI وتتولى اكتشاف الملفات ومسارات الإخراج والبيانات الوصفية والتنظيف والكتابة. | `run_translation` |

تُعد معظم الوحدات منخفضة المستوى ضمن `core`, `config`, `review`، و `utils` تفاصيل تنفيذية تستخدمها نقاط الدخول هذه.

يستخدم عملاء MCP واجهة API العامة نفسها عبر [خادم MCP](mcp.md). استخدم هذه الصفحة عند استدعاء Python مباشرةً، ودليل MCP عند إتاحة Co-op Translator لوكيل أو محرر. إذا كنت تختار بين CLI وواجهة Python البرمجية وMCP، فابدأ بـ [اختر مسار العمل](workflows.md).

## مسار API لأول مرة

ابدأ هنا إذا كنت تستدعي Co-op Translator من تعليمات Python البرمجية:

1. هيّئ موفر LLM كما هو موضح في [الإعداد](configuration.md)، إلا إذا كنت تجهز أجزاء Markdown أو دفتر ملاحظات لترجمتها بواسطة وكيل المضيف فقط.
2. حدّد ما إذا كان تطبيقك يتولى إدخال/وإخراج الملفات.
3. استخدم واجهات API للمحتوى عندما يقرأ تطبيقك ملفات منفردة ويكتبها.
4. استخدم `run_translation` عندما ينبغي لـ Co-op Translator معالجة مستودع كما تفعل CLI.
5. استخدم `run_review` بعد الترجمة إذا كنت بحاجة إلى فحوصات حتمية ضمن الأتمتة.

| الهدف | واجهة API للبدء |
| --- | --- |
| ترجمة سلسلة Markdown أو ملف واحد | `translate_markdown_content` |
| ترجمة محتوى دفتر ملاحظات واحد | `translate_notebook_content` |
| ترجمة صورة واحدة | `translate_image_content` |
| إتاحة ترجمة أجزاء Markdown أو دفتر ملاحظات بواسطة وكيل المضيف | `start_markdown_agent_translation` أو `start_notebook_agent_translation` |
| إعادة كتابة الروابط المترجمة بعد اختيار مسار الإخراج | `rewrite_markdown_paths` أو `rewrite_notebook_paths` |
| ترجمة مستودع كامل | `run_translation` |
| مراجعة المحتوى المترجم | `run_review` |

## السيناريو 1: ترجمة ملفات أو مستندات منفردة

استخدم مسار العمل هذا عندما يكون لديك ملف أو مخزن مؤقت للمحرر أو محتوى دفتر ملاحظات أو طلب MCP أو مُدخل مخصص لخط أنابيب. يتولى تعليمك البرمجي إدخال/الملفات وإخراجها:

1. اقرأ المحتوى المصدر.
2. استدعِ واجهة API لترجمة المحتوى.
3. اختياريًا، استدعِ واجهة API لإعادة كتابة المسارات إذا كان المحتوى المترجم سيُكتب في مجلد ترجمة ضمن مشروع.
4. احفظ النتيجة أو أعدها من تطبيقك.

لا تنفذ واجهات API لترجمة المحتوى اكتشافًا للمشروع، ولا تكتب بيانات وصفية، ولا تضيف إخلاءات مسؤولية، ولا تعيد كتابة الروابط تلقائيًا.

### ملف Markdown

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

إذا لم يكن ملف Markdown المترجم سيُحفظ ضمن بنية مشروع Co-op Translator، فتجاوز `rewrite_markdown_paths` واحفظ السلسلة المترجمة مباشرةً.

### ملف دفتر ملاحظات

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

`translate_notebook_content` يترجم خلايا Markdown ويحافظ على الخلايا غير المكتوبة بـ Markdown. وتُطبّق إعادة كتابة المسارات على خلايا Markdown فقط.

### ملف صورة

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

`translate_image_content` يقرأ الصورة المصدر ويعيد `PIL.Image.Image`مُصيَّرة. ولا يكتب بيانات وصفية للصورة المترجمة.

## السيناريو 2: ترجمة مستودع كامل

استخدم مسار العمل هذا عندما تريد أن تعمل واجهة Python البرمجية مثل `translate` CLI. `run_translation` يكتشف الملفات المدعومة، ويترجم أنواع المحتوى المحددة، ويعيد كتابة المسارات، ويكتب ملفات الإخراج، ويحدّث البيانات الوصفية، وينفذ مهام صيانة الترجمة مثل التنظيف.

`run_translation` هي نقطة الدخول المفضلة لتنسيق عمل المشروع. `translate_project` مُصدَّر كاسم مستعار للتوافق وله السلوك نفسه.

ترجم ملفات Markdown في المستودع الحالي إلى الكورية واليابانية:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

ترجم دفاتر الملاحظات فقط من جذر مشروع محدد:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

عاين حجم الترجمة دون كتابة الملفات:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

استخدم إعدادات صريحة للمصدر والإخراج والاكتشاف والسياق عند تشغيل وكيل:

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

`source` و `output` اسمان مستعاران لـ `root_dir` و `translations_dir`.
يستبعد محلل المسارات المشترك تلقائيًا دليل الإخراج المتداخل
داخل المصدر. وتُدرج سلسلة السياق أو ملف السياق بترميز UTF-8 بعد
قواعد الحفاظ الإلزامية على البنية وقبل المحتوى المصدر.

ترجم الملفات النصية بالتوازي ضمن كل مرحلة ترجمة:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` يجب أن تكون قيمة `1`عددًا صحيحًا موجبًا، والقيمة الافتراضية هي
مهام/الملف واللغة، بما في ذلك الترجمات القديمة واللغات التي تقتصر على README.
تحتفظ الصور بدرجة التزامن الحالية، ويستمر تشغيل الجذور والمجموعات
بالتتابع. اختر حدًا يناسب حصص موفر الخدمة؛ فهذا ليس محددًا لمعدل
الطلبات في الدقيقة. وتظل النتائج مرتبطة بزوج
الملف/واللغة المُدخلين حتى عند انتهاء المهام بترتيب مختلف.

سجّل أحداث تقدم منظمة لعملية التكامل:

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

تستخدم الأحداث المخطط ذي الإصدار `co-op.translation.event.v1`. ينبغي لعمليات التكامل
الاعتماد على الحقول المستقرة مثل `type` و `stage_key`، لا على النصوص الموجهة للبشر في
وحدة التحكم أو `stage_label`. يتضمن كل حدث `schema`, `type`,
`run_id`و `timestamp`؛ وتشمل الحقول الخاصة بالنوع الملف واللغة،
وكتلة إعادة المحاولة والمحاولة، وتقدم المرحلة والتقديرات، والإجماليات النهائية للمترجم والفاشل.
ولا تتضمن الأحداث بيانات اعتماد موفر الخدمة أو المطالبات أو
محتويات المستندات المترجمة.

عند تعيين `plan_json_path` ، تستخدم الخطة
`co-op.translation.plan.v1`. وتسجل المسارات المحلولة وأنماط التضمين والاستبعاد
واللغات والملفات الجديدة/والقديمة/والحالية بحسب زوج الملف واللغة، والتقديرات،
وما إذا كان الوصول إلى موفر الخدمة مطلوبًا. وتتضمن خطة الجذور المتعددة `plans`
مصفوفة من السجلات، سجل لكل جذر.

ترجم عدة جذور للمحتوى في استدعاء واحد:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

اكتب الترجمات في مجموعات إخراج محددة صراحةً:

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

استخدم عنصرًا نائبًا لكل لغة عندما ينبغي أن تتضمن كل لغة دليلًا فرعيًا متداخلًا:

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

إذا لم يُعيَّن أي من `markdown`, `notebook`، أو `images` ، فإن واجهة API تترجم جميع الأنواع المدعومة: Markdown ودفاتر الملاحظات والصور.

<a id="configure-markdown-recovery-models"></a>

**إعداد نماذج استرداد Markdown**

مرّر أسماء عمليات النشر من أول مورد Azure OpenAI مُعدّ لاختيار
نموذج أساسي ونموذج استرداد لعملية ترجمة باستخدام Python.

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

إذا أخفق نشر النموذج الأساسي في فحوصات إخراج الجزء مرتين، يستخدم Co-op
Translator نشر الاسترداد مرة واحدة لذلك الجزء. وإذا كان المترجم قد
تحقق من بداية الجزء، فإنه يرسل الجزء الناقص فقط. وتسري الميزانية
على جميع الملفات والمجموعات في هذا التشغيل. وعند طلب لغات متعددة،
تُقسّم الميزانية بالتساوي، وتُخصّص أي استدعاءات إضافية بحسب
ترتيب الطلب. وإذا تجاوز عدد اللغات الميزانية، فيمكن لكل لغة
استخدام استدعاء واحد ما دامت هناك ميزانية متبقية للتشغيل.

عند إخفاق التحقق من مواضع الروابط أو التعليمات البرمجية، تعيد المحاولة ترجمة
المقاطع النصية القابلة للتحرير، ثم تعيد تجميعها في Markdown الأصلي وتتحقق من
النتيجة. وعند تحديد توجيه صريح لنموذج Markdown، يحافظ التحقق على
الترتيب الأصلي لعلامات الروابط والتعليمات البرمجية المحمية في كل سطر، ويرفض
تعليمات Markdown البرمجية الجديدة المضافة خارج تلك العلامات.

### الحفاظ على التعديلات البشرية المقبولة باستخدام موفر حالة الترجمة

افتراضيًا، يستأنف Co-op Translator العمل على مستوى الملف. ويتم تخطي الملفات المكتملة ذات
تجزئات المصدر المطابقة، وتُعاد محاولة ترجمة الملفات الفاشلة في التشغيل
التالي. وعندما يصبح مصدر Markdown قديمًا، يُعاد إنشاء الملف المترجم بأكمله.
حالة الاستئناف المحفوظة على مستوى الكتل غير متاحة حاليًا. ويمكن لعمليات التكامل المستضافة
تمرير `TranslationStateProvider` اختياريًا للحفاظ على التعديلات البشرية
في كتل المصدر التي لم تتغير.

يوفر هذا الموفر آخر زوج مقبول من المصدر/والهدف، ويسجل كل
مرشح جديد. وتبقى مسؤولية القبول على عاتق عملية التكامل، على سبيل المثال،
بعد دمج طلب سحب الترجمة:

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

بالنسبة إلى ملفات Markdown التي لها خط أساس مقبول وصالح، يطابق Co-op Translator
كتل Markdown من المستوى الأعلى. وتُعاد استخدام الكتل المصدرية غير المتغيرة مع
الكتل المترجمة الحالية، بما في ذلك التعديلات التي أجراها أشخاص؛ أما الكتل المصدرية المتغيرة أو المضافة فتُرسل
للترجمة؛ وتُحذف الكتل المصدرية المحذوفة. وإذا كان التطابق ملتبسًا، أو
تغيرت بنية الهدف، أو كانت ترجمة كتلة غير صالحة، أو لم يتوفر خط أساس،
فإن Co-op Translator يعود بأمان إلى مسار الترجمة الحالي
للملف بأكمله.

تخزن واجهة API هذه حالة ترجمة المستند، وليس ذاكرة ترجمة لعبارات أو مقاطع
تتجاوز المستندات. وهي تنطبق حاليًا على ترجمة مشاريع
Markdown. ولا يتغير سلوك دفاتر الملاحظات والصور. وتمرير `update=True`
يطلب مع ذلك إعادة الإنشاء الكامل.

إذا تعذرت ترجمة ملف واحد أو أكثر، فإن `run_translation` ترفع استثناء
`PartialTranslationError` بعد انتهاء سير عمل المشروع بدلًا من
الإبلاغ عن تشغيل ناجح مع مخرجات ناقصة. ويصف حقلا `translated`, `failed`,
و `errors` النتيجة الجزئية. وينبغي لعمليات التكامل الاحتفاظ بحالة الترجمة
المقبولة السابقة للملفات التي تعذرت ترجمتها.

## مراجعة المحتوى المترجم

`run_review` تنفذ فحوصات ترجمة حتمية من دون بيانات اعتماد LLM أو Vision.

!!! ملاحظة «تجريبية»
    `run_review` واجهة API للمراجعة الحتمية ما زالت تجريبية. فهي لا تستدعي موفري النماذج ولا تكتب ملفات، لكن قد تتطور مخططات الفحوصات والمشكلات.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

بعد ترجمة مقتصرة على README، استخدم النطاق نفسه للمراجعة:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` تراجع فقط ملفات `README.md` ضمن كل جذر مصدر مُعدّ،
بما في ذلك `groups` المخصصة وأدلة الإخراج. وتُستثنى المستندات الأخرى وملفات README
المتداخلة. ويؤدي غياب README المصدر إلى رفع `ValueError`؛ أما إخفاق
فحوصات الترجمة فيؤدي إلى رفع `RuntimeError`.

راجع الملفات التي تغيرت فقط مقارنةً بمرجع أساسي، واطبع المخرجات بتنسيق GitHub:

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

## أمثلة API جاهزة للنسخ واللصق

ترجم محتوى Markdown دون كتابة ملفات:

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

تحمي ترجمة Markdown التعليمات البرمجية المحاطة بسياج أو ذات مسافة بادئة أو المضمنة، وعناوين HTTP(S) URL،
ووجهات مقاطع GitHub، ووجهات روابط Markdown والصور، وسمات HTML قبل إرسال النص إلى النموذج. وتظل تسميات الروابط المرئية
`href`/`src` ونصوص HTML والنصوص المحيطة بها قابلة للترجمة. ضع أسماء
متغيرات البيئة وأوامر الصدفة ومسارات الملفات ومعرّفات البرمجة في
مقاطع التعليمات البرمجية، أو قدّم إرشادات صريحة للحفاظ عليها عبر
أو `context` ترجم الروابط في Markdown وأعد كتابتها:
`context_file`.

ترجم مستودعًا من Python:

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

ترجم جذورًا متعددة:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

حافظ على مصطلحات المسرد:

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

نقاط الدخول العامة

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

## نقاط الدخول العامة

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

## واجهات API لترجمة المحتوى

مخصصة لعمليات التكامل التي لديها محتوى موجود مسبقًا في الذاكرة، مثل إضافة محرر أو أداة MCP أو معالج دفاتر ملاحظات أو خط أنابيب مخصص.

| الدالة | الإدخال | الإخراج | إدخال/وإخراج الملفات | ملاحظات |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | لا | غير متزامنة. تترجم محتوى Markdown فقط. ولا تعيد كتابة الروابط أو تكتب بيانات وصفية أو تضيف إخلاءات مسؤولية. |
| `translate_notebook_content` | JSON دفتر ملاحظات `str` أو `dict` | JSON دفتر ملاحظات `str` | لا | غير متزامنة. تترجم خلايا Markdown وتحافظ على الخلايا غير المكتوبة بـ Markdown. ولا تعيد كتابة الروابط أو تكتب بيانات وصفية أو تضيف إخلاءات مسؤولية. |
| `translate_image_content` | مسار الصورة | `PIL.Image.Image` | يقرأ الصورة المصدر فقط | متزامن. يستخرج النص من الصورة ويترجمه، ثم يعيد صورة معروضة. لا يحفظ بيانات الصورة المترجمة الوصفية. |

`translate_markdown_content` و `translate_notebook_content` يقبلان وسيطًا اختياريًا `source_path` عبر خياراتهما. يُمرَّر المسار إلى المترجم كسياق؛ ويظل المتصلون مسؤولين عن أي إعادة كتابة للمسارات خاصة بالمشروع بعد الترجمة.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

يمكن أيضًا تمرير الخيارات نفسها كقواميس:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## واجهات برمجة التطبيقات للترجمة بمساعدة الوكلاء

لا تستدعي واجهات برمجة التطبيقات بمساعدة الوكلاء موفّر LLM المُعدّ من Co-op Translator. فهي تجهّز أجزاء Markdown أو دفاتر الملاحظات ليترجمها وكيل مضيف، ثم تعيد إنشاء المحتوى النهائي من الأجزاء المترجمة.

| الدالة | الغرض |
| --- | --- |
| `start_markdown_agent_translation` | إرجاع مهمة Markdown مكتفية ذاتيًا تتضمن الأجزاء والمطالبات وحالة إعادة الإنشاء. |
| `finish_markdown_agent_translation` | إعادة إنشاء Markdown من مهمة وأجزاء ترجمها وكيل مضيف. |
| `start_notebook_agent_translation` | إرجاع مهمة لدفتر ملاحظات تتضمن أجزاء خلايا Markdown لترجمتها بواسطة وكيل مضيف. |
| `finish_notebook_agent_translation` | إعادة إنشاء JSON لدفتر الملاحظات مع الحفاظ على خلايا التعليمات البرمجية والمخرجات والبيانات الوصفية. |

هذا سير العمل مخصص أساسًا لمضيفي MCP. إذا كنت بحاجة إلى ترجمة مستودع إنتاجية يدير فيها Co-op Translator استدعاءات الموفّر، فاستخدم `translate_markdown_content`, `translate_notebook_content`، أو `run_translation`.

## واجهات برمجة التطبيقات لإعادة كتابة المسارات

لا تنفّذ واجهات برمجة التطبيقات لإعادة كتابة المسارات أي ترجمة. بل تحدّث الروابط ومسارات البيانات الوصفية الأولية بعد أن يعرف المتصلون مسار المصدر ومسار الهدف المترجم وبنية المشروع.

| الدالة | النطاق | ملاحظات |
| --- | --- | --- |
| `rewrite_markdown_paths` | متن Markdown والبيانات الوصفية الأولية | تعيد كتابة روابط Markdown وحقول المسارات المدعومة في البيانات الوصفية الأولية لوجهة مترجمة. |
| `rewrite_notebook_paths` | خلايا Markdown في JSON لدفتر الملاحظات | تطبّق إعادة كتابة مسارات Markdown على كل خلية Markdown، وتترك الخلايا غير المكتوبة بـMarkdown دون تغيير. |

يمكن أن تكون وسيطة `policy` قاموسًا يتضمن الحقول التالية:

| الحقل | مطلوب | الغرض |
| --- | --- | --- |
| `language_code` | نعم | رمز اللغة المستهدفة، مثل `"ko"` أو `"pt-BR"`. |
| `root_dir` | لا | جذر المشروع المصدر. القيمة الافتراضية هي `"."`. |
| `translations_dir` | لا | دليل إخراج ترجمة النصوص. القيمة الافتراضية هي `translations` ضمن `root_dir`. |
| `translated_images_dir` | لا | دليل إخراج الصور المترجمة. القيمة الافتراضية هي `translated_images` ضمن `root_dir`. |
| `translation_types` | لا | أنواع الترجمة المفعّلة. الافتراضي هو Markdown ودفاتر الملاحظات والصور. |
| `lang_subdir` | لا | دليل فرعي اختياري ضمن مجلد كل لغة. |

## معلمات ترجمة المشروع

| المعلمة | النوع | الافتراضي | الغرض |
| --- | --- | --- | --- |
| `language_codes` | `str` | مطلوب | رموز اللغات المستهدفة مفصولة بمسافات، مثل `"ko ja fr"`، أو `"all"`. تُطبَّع الرموز البديلة إلى قيم BCP 47 معيارية. |
| `root_dir` | `str` | `"."` | جذر المشروع لوجهة ترجمة واحدة. يتم تجاهله عند توفير `root_dirs` أو `groups` . |
| `source` | `str \| Path \| None` | `None` | اسم بديل لـ `root_dir` لوجهة ترجمة واحدة. |
| `update` | `bool` | `False` | حذف الترجمات الحالية للغات المحددة وإعادة إنشائها. |
| `images` | `bool` | `False` | تضمين ترجمة الصور باستخدام الموفّر [المُعدّ](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | تضمين ترجمة Markdown. |
| `notebook` | `bool` | `False` | تضمين ترجمة دفاتر Jupyter. |
| `debug` | `bool` | `False` | تفعيل تسجيل التصحيح. |
| `save_logs` | `bool` | `False` | حفظ ملفات السجل بمستوى DEBUG ضمن الدليل الجذر `logs/` . |
| `yes` | `bool` | `True` | تأكيد المطالبات تلقائيًا للاستخدام البرمجي واستخدام CI. |
| `add_disclaimer` | `bool` | `False` | إضافة إخلاءات مسؤولية الترجمة الآلية إلى ملفات Markdown ودفاتر الملاحظات المترجمة. |
| `translations_dir` | `str \| None` | `None` | دليل مخصص لإخراج ترجمة النصوص. تُحل المسارات النسبية نسبةً إلى كل جذر. |
| `output` | `str \| Path \| None` | `None` | اسم بديل لـ `translations_dir`. |
| `image_dir` | `str \| None` | `None` | دليل مخصص لإخراج الصور المترجمة. تُحل المسارات النسبية نسبةً إلى كل جذر. |
| `root_dirs` | `Iterable[str] \| None` | `None` | جذور متعددة تشترك في إعدادات الإخراج نفسها. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | أزواج `(root_dir, translations_dir)` صريحة. لها الأولوية على `root_dirs`. |
| `repo_url` | `str \| None` | `None` | عنوان URL للمستودع المستخدم عند عرض إرشادات جدول لغات README. |
| `glossaries` | `Iterable[str] \| None` | `None` | مصطلحات المسرد التي يجب الحفاظ عليها أثناء الترجمة. تُوحّد المصطلحات المكررة والفارغة. |
| `dry_run` | `bool` | `False` | تقدير حجم الترجمة ومعاينة سلوك الترحيل دون كتابة ملفات. |
| `concurrency` | `int` | `1` | الحد الأقصى لعدد ملفات النص المتزامنة/ترجمات اللغات ضمن كل مرحلة. يجب أن يكون عددًا صحيحًا موجبًا؛ ولا يغيّر التزامن الخاص بالصور. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | أسماء نشر Azure اختيارية وميزانية على مستوى التشغيل لاستعادة أجزاء Markdown. |
| `include` | `Iterable[str] \| None` | `None` | تضمين مسارات المصدر المطابقة لأي نمط glob مُقدَّم. |
| `exclude` | `Iterable[str] \| None` | `None` | استبعاد مسارات المصدر المطابقة لأي نمط glob مُقدَّم. يُستبعد دائمًا شجر الإخراج المحلول إذا كان متداخلًا ضمن المصدر. |
| `context` | `str \| None` | `None` | إرشادات المصطلحات والأسلوب المطبّقة بعد قواعد الصياغة الإلزامية. |
| `context_file` | `str \| Path \| None` | `None` | ملف بترميز UTF-8 يتضمن سياق الترجمة. عند تعيين `context` أيضًا، يُضاف محتوى الملف بعده. |
| `progress_callback` | `Callable \| None` | `None` | يستقبل كائنات `co-op.translation.event.v1` . |
| `json_events_path` | `str \| Path \| None` | `None` | يكتب أحداث التقدم بتنسيق NDJSON. يكون معطّلًا أثناء التشغيل التجريبي. |
| `plan_json_path` | `str \| Path \| None` | `None` | يكتب خطة `co-op.translation.plan.v1` ، حتى أثناء التشغيل التجريبي. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | مهايئ اختياري لحفظ خط أساس مقبول ومرشح، لإجراء تحديثات Markdown تدريجية. يؤدي عدم تحديده إلى الإبقاء على السلوك الحالي للملف الكامل. |

## معلمات المراجعة

`run_review` يعكس عمدًا توقيع `run_translation` قدر الإمكان كي تتمكن الأتمتة من التبديل بين سيرَي عمل الترجمة والمراجعة بأقل قدر من التفرّع.

| المعلمة | النوع | الافتراضي | الغرض |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | مجلدات اللغات المستهدفة للمراجعة. تُقبل السلاسل المفصولة بمسافات والقيم القابلة للتكرار. `"all"` يراجع كل لغة ترجمة مكتشفة. |
| `root_dir` | `str` | `"."` | جذر المشروع لوجهة مراجعة واحدة. يتم تجاهله عند توفير `root_dirs` أو `groups` . |
| `markdown` | `bool` | `False` | تضمين ملفات المصدر Markdown وMDX. |
| `notebook` | `bool` | `False` | تضمين ملفات مصدر دفاتر Jupyter. |
| `images` | `bool` | `False` | محجوز للتوافق مع خيارات الترجمة. تُفحَص مراجع الروابط إلى الصور انطلاقًا من Markdown. |
| `translations_dir` | `str \| None` | `None` | دليل مخصص لإخراج ترجمة النصوص. تُحل المسارات النسبية نسبةً إلى كل جذر. |
| `include` | `Iterable[str] \| None` | `None` | تضمين مسارات المصدر المطابقة لأي نمط glob مُقدَّم. |
| `exclude` | `Iterable[str] \| None` | `None` | استبعاد مسارات المصدر المطابقة لأي نمط glob مُقدَّم. يُستبعد شجر الإخراج المتداخل تلقائيًا. |
| `root_dirs` | `Iterable[str] \| None` | `None` | جذور متعددة تشترك في إعدادات الإخراج نفسها. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | أزواج `(root_dir, translations_dir)` صريحة. لها الأولوية على `root_dirs`. |
| `changed_from` | `str \| None` | `None` | مرجع Git المستخدم لقصر المراجعة على ملفات المصدر التي تغيّرت. |
| `readme_only` | `bool` | `False` | مراجعة `README.md` فقط ضمن كل جذر مصدر. يؤدي غياب README المصدر إلى رفع `ValueError`. |
| `output_format` | `str` | `"text"` | تنسيق إخراج المراجعة. القيم المدعومة هي `"text"`, `"github"`، و `"json"`. |
| `fail_on_warnings` | `bool` | `False` | اعتبار التحذيرات إخفاقات، بالإضافة إلى الأخطاء. |
| `debug` | `bool` | `False` | تفعيل تسجيل التصحيح. |
| `save_logs` | `bool` | `False` | حفظ ملفات السجل بمستوى DEBUG ضمن الدليل الجذر `logs/` . |

إذا لم يتم تعيين أي من `markdown`, `notebook`أو `images` ، فستراجع واجهة API ملفات Markdown ودفاتر الملاحظات ومراجع روابط الصور حيثما ينطبق ذلك. لا تستدعي المراجعة موفّر LLM ولا تتطلب مفاتيح API.

يستخدم إخراج مراجعة JSON `co-op.translation.verification.v1`. ويعرض
ملفات المصدر واللغات التي تم حلها، وحالاتها وأعداد المشكلات، وقيمًا منطقية تشير إلى
حداثة المصدر، وبنية Markdown، والاكتمال الظاهري، والعناصر الحرفية
المحمية، والروابط، ثم سجلات المشكلات المنظّمة. ويعتمد اكتشاف الكتل المفقودة
والكتل المكررة والنص النثري المريب غير المترجم على أساليب استدلال حتمية.
تشير هذه الفحوص إلى الأضرار أو النواقص المحتملة؛ لكنها لا تقيس
الصحة اللغوية أو جودة الأسلوب.

## متطلبات الإعداد

تتطلب واجهات برمجة التطبيقات للترجمة المعتمدة على الموفّرات إعداد الموفّر قبل الترجمة:

- تتطلب ترجمة Markdown ودفاتر الملاحظات موفّر LLM. أعدّ Azure OpenAI أو OpenAI أو Anthropic.
- تستخدم ترجمة الصور موفّر الصور [المُعدّ](configuration.md#azure-ai-vision).
- `run_translation` وتجري فحوص اتصال خفيفة قبل بدء ترجمة المشروع.
- واجهات برمجة التطبيقات بمساعدة الوكلاء `start_*_agent_translation` و `finish_*_agent_translation` لا تستدعي موفّرات LLM الخاصة بـCo-op Translator. يتولى التطبيق المضيف أو وكيل MCP ترجمة الأجزاء المُعدّة.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`و `run_review` حتميتان ولا تتطلبان بيانات اعتماد للموفّر.

متغيرات Azure OpenAI المطلوبة:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

متغيرات OpenAI المطلوبة:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

متغيرات Anthropic المطلوبة:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` و `ANTHROPIC_MAX_TOKENS` اختياريان. يُعد Microsoft Agent Framework عميل النموذج الافتراضي لجميع الموفّرات ابتداءً من Co-op Translator 0.22.0. ويمكن الاستمرار مؤقتًا في اختيار Semantic Kernel باستخدام `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`، لكن ذلك يصدر تحذيرًا بالإهمال؛ راجع [الإعداد](configuration.md#model-client-backend) لمعرفة خطة الإزالة المرحلية.

تكون الصور مضبوطة افتراضيًا على [GPT-6.1 Terra على Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). لاستخدام OCR منفصل بدلًا من ذلك، أعدّ Document Intelligence Read كما يلي.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` حتمي ولا يتطلب إعداد LLM أو Azure AI Vision.

## ملاحظات حول السلوك

- تفصل واجهات برمجة تطبيقات ترجمة المحتوى الترجمة عن إعادة كتابة مسارات المشروع. استدعِ `rewrite_markdown_paths` أو `rewrite_notebook_paths` صراحةً عند الحاجة إلى تعديل الروابط النسبية للمشروع في المحتوى المترجم لتناسب موقعًا مستهدفًا.
- تضيف واجهات تنسيق المشروع سلوكًا خاصًا بالمشروع إلى ترجمة المحتوى، بما في ذلك اكتشاف الملفات وكتابتها وإعادة كتابة المسارات والبيانات الوصفية والتنظيف وإخلاءات المسؤولية الاختيارية.
- `run_translation` يعرض ملخصات التقدم والتقديرات باستخدام أداة إعداد التقارير نفسها المدعومة بـ Rich والمستخدمة في CLI. ويعود الإخراج غير التفاعلي إلى النص العادي.
- `dry_run=True` يحسب التقديرات باستخدام تحديثات افتراضية لملف README، لكنه لا يكتب ملف README ولا ملفات الترجمة.
- `groups` تُعالَج بالتتابع. ويُطبع تقدير إجمالي واحد قبل بدء العمل.
- عند اختيار ترجمة الصور، يؤدي غياب إعداد Vision إلى ظهور خطأ قبل بدء الترجمة.
- يُكتشف وجود مجلدات اللغات الحالية المعتمدة على الأسماء المستعارة، ويمكن ترحيلها إلى أسماء مجلدات اللغات القياسية ضمن عملية التشغيل.
- `run_review` يفشل عند غياب الملفات المترجمة، أو غياب بيانات الترجمة الوصفية أو تقادمها، أو وجود تنسيق غير صحيح في ترويسات Markdown الأمامية/أو كتل التعليمات البرمجية، أو JSON غير صالح لدفاتر الملاحظات المترجمة.
- `run_review` يصدر افتراضيًا تحذيرات بشأن أهداف روابط Markdown والصور المحلية المفقودة.

## مسار الاستدعاء الداخلي

تفوض واجهة API التنفيذ إلى التطبيق الأساسي نفسه الذي تستخدمه CLI:

الترجمة:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`، أو `translate_image_content` للترجمة في الذاكرة.
2. `co_op_translator.api.translation.rewrite_markdown_paths` أو `rewrite_notebook_paths` للمعالجة اللاحقة الصريحة للمسارات.
3. `co_op_translator.api.translation.run_translation` لتنسيق المشروع بالكامل.
4. `co_op_translator.config.Config`, `LLMConfig`، و `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. وحدات مزج لترجمة أجزاء محددة من المشروع، خاصةً Markdown ودفاتر الملاحظات والصور.
8. مترجمات Markdown ودفاتر الملاحظات والنصوص والصور ضمن `co_op_translator.core`.

المراجعة:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. الفحوصات الحتمية ضمن `co_op_translator.review.checks`

الفئات التالية مفيدة للمشرفين على الصيانة، لكنها غير مُصدَّرة باعتبارها واجهة API مستقرة على مستوى الحزمة.

| الفئة | الوحدة | المسؤولية |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | ينسق الترجمة على مستوى المشروع، وإدارة المجلدات، وتوحيد البيانات الوصفية لكل لغة، والتفويض إلى مترجمات Markdown ودفاتر الملاحظات والصور. |
| `TranslationManager` | `co_op_translator.core.project.translation` | ينفذ مهام معالجة الملفات غير المتزامنة الخاصة بـ Markdown ودفاتر الملاحظات والصور، واكتشاف العناصر المتقادمة، وتحديث البيانات الوصفية للترجمة. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | ينسق قراءة ملفات Markdown وترجمة المحتوى وإعادة كتابة المسارات والبيانات الوصفية وإخلاءات المسؤولية وكتابة الملفات. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | ينسق قراءة ملفات دفاتر الملاحظات وترجمة خلايا Markdown وإعادة كتابة المسارات والبيانات الوصفية وإخلاءات المسؤولية وكتابة الملفات. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | ينسق اكتشاف الصور المصدر وترجمتها ومسارات الإخراج والبيانات الوصفية وكتابة الملفات. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | يعثر على أزواج ملفات Markdown المترجمة، ويقيّم جودة الترجمة، ويقرأ بيانات الثقة الوصفية لسير عمل إصلاح الترجمات منخفضة الثقة. |
| `ReviewRunner` | `co_op_translator.review.runner` | ينسق فحوصات المراجعة الحتمية عبر الملفات المصدرية واللغات المستهدفة وجذور الترجمة المُعدّة. |
| `ReviewTarget` | `co_op_translator.review.targets` | يصف جذرًا مصدريًا ودليل إخراج الترجمة الذي تتم مراجعته لذلك الجذر. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | يكتشف مجلدات اللغات القديمة ذات الأسماء المستعارة ويُعد خطط ترحيل المجلدات إلى أسماء BCP 47 القياسية. |
| `Config` | `co_op_translator.config.base_config` | يحمّل `.env` الملفات ويتحقق مما إذا كانت موفّرات LLM المطلوبة وموفّرات Vision الاختيارية مُعدّة. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | يكتشف تلقائيًا Azure OpenAI أو OpenAI أو Anthropic، ويتحقق من متغيرات البيئة المطلوبة، وينفذ فحوصات الاتصال بالموفّر. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | يكتشف موفّر الصور المحدد وينفذ فحوصات الاتصال لترجمة الصور. |
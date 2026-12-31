# اختر سير العمل المناسب

يمكن استخدام Co-op Translator بثلاث طرق: واجهة سطر الأوامر (CLI)، وواجهة Python البرمجية، وخادم MCP. تشترك هذه الطرق في إمكانات الترجمة نفسها، لكن لكل منها سير عمل مختلف يناسبه.

استخدم هذه الصفحة عندما تقرر من أين تبدأ.

**إذا كنت تعدّل الترجمات يدويًا:** فإن سيرَي العمل الافتراضيين عبر CLI وActions يعيدان ترجمة الملفات المصدر التي تغيّرت بالكامل، لذا قد تُستبدل الصياغة التي أضفتها في تلك الملفات. راجع الفروق قبل قبول التحديث. للحفاظ على التعديلات المقبولة على مستوى كتل Markdown، استخدم موفّر حالة الترجمة الاختياري في [واجهة Python البرمجية](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## قرار سريع

| إذا كنت تريد... | استخدم | ابدأ هنا |
| --- | --- | --- |
| ترجمة مستودع أو مراجعته من الطرفية | CLI | [مرجع CLI](cli.md) |
| إضافة الترجمة إلى نص برمجي أو خدمة أو دفتر ملاحظات أو مهمة CI بلغة Python | واجهة Python البرمجية | [واجهة Python البرمجية](api.md) |
| السماح لوكيل ذكاء اصطناعي بترجمة وثائق المستودع أو مزامنتها | مهارة الوكيل | [سير عمل وكيل الذكاء الاصطناعي](agents.md) |
| السماح لمحرر أو عميل متوافق مع MCP باستدعاء أدوات الترجمة | خادم MCP | [خادم MCP](mcp.md) |
| ترجمة مستند Markdown أو دفتر ملاحظات أو صورة واحدة حمّلها تطبيقك مسبقًا | واجهة Python البرمجية أو خادم MCP | [واجهة Python البرمجية](api.md) أو [خادم MCP](mcp.md) |
| ترجمة مستودع كامل باستخدام مجلدات إخراج وبيانات وصفية قياسية | CLI أو `run_translation` | [مرجع CLI](cli.md) أو [واجهة Python البرمجية](api.md) |

## استخدم CLI عندما

اختر CLI عندما يتولى شخص أو مهمة CI ترجمة المستودع من خلال الصدفة.

يُعد CLI المسار الأكثر مباشرة عندما تريد من Co-op Translator اكتشاف ملفات المشروع، وإنشاء المخرجات المترجمة، والحفاظ على بنية المشروع، وتحديث البيانات الوصفية، وتشغيل أوامر المراجعة.

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

يترجم هذا المثال ملفات Markdown ودفاتر الملاحظات. أضف `-img` فقط بعد إعداد [موفّر صور](configuration.md#azure-ai-vision). للتشغيل الأول المخصص لـ Markdown فقط، اتبع [ترجمتك الأولى](first-translation.md).

يناسبك هذا الخيار إذا:

- كنت تترجم مستودعًا من الطرفية.
- كنت تريد أمرًا قابلًا للتكرار لسير عمل CI أو الإصدارات.
- كنت تريد اكتشافًا مدمجًا للمشروع، ومسارات إخراج، وبيانات وصفية، وتنظيفًا، ومراجعة.
- كنت تفضّل واجهة الأوامر على كتابة شيفرة Python.

## استخدم واجهة Python البرمجية عندما

اختر واجهة Python البرمجية عندما تريد أن يتحكم كودك الخاص في سير العمل.

تفيد الواجهة البرمجية في التطبيقات، ونصوص الأتمتة، ودفاتر الملاحظات، والخدمات، وخطوط المعالجة المخصصة. فهي تتيح لك استدعاء واجهات برمجية منخفضة المستوى لترجمة المحتوى في ملفات منفردة، أو تشغيل تنسيق الترجمة على مستوى المستودع نفسه الذي يستخدمه CLI.

ترجم مستند Markdown واحدًا وحدد مكان حفظه:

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

شغّل ترجمة مستودع من Python:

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

يناسبك هذا الخيار إذا:

- كان تطبيقك يقرأ الملفات أو المخازن المؤقتة أو دفاتر الملاحظات أو بايتات الصور بالفعل.
- كنت بحاجة إلى تحقق مخصص أو تخزين أو تسجيل أو إعادة محاولات أو مسارات موافقة.
- كنت تريد ترجمة مستند أو دفتر ملاحظات أو صورة واحدة دون معالجة مستودع كامل.
- كنت تريد ترجمة مستودع، لكن من خلال أتمتة Python بدلًا من أمر في الصدفة.

## استخدم خادم MCP عندما

اختر خادم MCP عندما تريد من وكيل أو محرر أو عميل متوافق مع MCP استدعاء أدوات Co-op Translator.

في الإعداد المحلي المعتاد، لا يحتاج المستخدم إلى إبقاء خادم قيد التشغيل يدويًا. يشغّل عميل MCP الخادم `co-op-translator-mcp` عبر `stdio` عندما يحتاج إلى الأدوات.

أمثلة على طلبات المستخدم التي يمكن لوكيل التعامل معها:

- «ترجم ملف Markdown هذا إلى الكورية وأبقِ الروابط صحيحة.»
- «ترجم ملف Markdown هذا إلى الكورية باستخدام سير عمل MCP بمساعدة الوكيل، واستعمل نموذجك الخاص لترجمة الأجزاء.»
- «ترجم دفتر الملاحظات هذا إلى الكورية، وحافظ على خلايا الشيفرة، واستخدم Co-op Translator MCP لإعادة بناء دفتر الملاحظات.»
- «ترجم النص في هذه الصورة إلى اليابانية واحفظ النتيجة.»
- «نفّذ تشغيلًا تجريبيًا لترجمة مستودع إلى الإسبانية وأخبرني بما سيتغير.»
- «تحقق مما إذا كان ناتج الترجمة الكورية محدّثًا.»

يمكن لـ MCP العمل في وضعين مع Markdown ودفاتر الملاحظات:

| الوضع | يُستخدم عندما | الأدوات الرئيسية |
| --- | --- | --- |
| بمساعدة الوكيل | ينبغي لوكيل مضيف MCP ترجمة الأجزاء باستخدام نموذجه الخاص، دون بيانات اعتماد موفّر نماذج اللغة الكبيرة (LLM) من Co-op Translator. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| مدعوم بموفّر | ينبغي لـ Co-op Translator استدعاء Azure OpenAI أو OpenAI أو Anthropic مباشرةً. | `translate_markdown_content`, `translate_notebook_content` |

صيغة استدعاء أداة Markdown في MCP المدعومة بموفّر:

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

صيغة استدعاء أداة الصور في MCP:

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

يكون تشغيل ترجمة المستودع تجريبيًا افتراضيًا عبر MCP:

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

يناسبك هذا الخيار إذا:

- كنت تريد سير عمل للترجمة باللغة الطبيعية داخل وكيل أو محرر.
- كنت تريد ترجمة Markdown أو دفاتر الملاحظات بحيث يترجم نموذج الوكيل المضيف الأجزاء المعدّة.
- كنت تريد من الوكيل ترجمة محتوى محدد بدلًا من مستودع كامل.
- كنت تريد خطوة للموافقة قبل إجراء تغييرات على مستوى المستودع بأكمله.
- كنت تريد واجهة واحدة تتيح أدوات Markdown ودفاتر الملاحظات والصور والمراجعة وإعادة كتابة المسارات.

## كيف تتكامل هذه الطرق

يُعد CLI الخيار الافتراضي الأفضل للبشر الذين يترجمون المستودعات. وتناسب واجهة Python البرمجية الحالات التي يتحكم فيها كودك بسير العمل. أما خادم MCP فيناسب الحالات التي يتحكم فيها وكيل أو محرر بسير العمل.

تستخدم المسارات الثلاثة جميعها واجهة Co-op Translator البرمجية العامة نفسها، لذا يمكنك البدء بـ CLI، ثم أتمتة العمل باستخدام Python لاحقًا، وإتاحة الإمكانات نفسها لعملاء MCP عندما تحتاج إلى سير عمل يقوده وكيل.
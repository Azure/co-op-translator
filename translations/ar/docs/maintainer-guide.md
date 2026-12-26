# دليل القائمين على الصيانة

تلخص هذه الصفحة كيفية ترابط واجهة API وCLI وموقع التوثيق.

## حدود واجهة API العامة

تُصدَّر واجهة Python API المستقرة من:

```python
co_op_translator.api
```

تُنظَّم واجهة API العامة في مساعدات ترجمة المحتوى، ومساعدات إعادة كتابة المسارات، وتنسيق المشاريع، والمراجعة:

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

`TranslationStateProvider` هي حدّ الاستمرارية للتكاملات المستضافة.
ينبغي أن تفصل المرشحين المُولَّدين عن الخطوط الأساسية المقبولة حتى لا
تصبح ترجمة غير مدمجة مصدر الحقيقة.

عند إضافة واجهات API عامة جديدة، حدّث:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- اختبارات API ذات الصلة ضمن `tests/co_op_translator/`، مثل `test_api.py` أو `test_review_api.py`

تجنّب توثيق وحدات `core` ذات المستوى الأدنى باعتبارها واجهة API مستقرة ما لم يكن المشروع يعتزم دعمها مباشرةً.

## نقاط دخول CLI

تُعرّف الحزمة نصوص Poetry البرمجية التالية:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` يوجّه التنفيذ حسب اسم البرنامج النصي:

- `translate` يستدعي `co_op_translator.cli.translate.translate_command`
- `evaluate` يستدعي `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` يستدعي `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` يستدعي `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` يتجاوز `__main__.py` ويستدعي `co_op_translator.mcp.server:main` مباشرةً.

عند إضافة خيارات CLI أو تغييرها، حدّث:

- الأمر ذي الصلة `src/co_op_translator/cli/*.py` المناسب
- `docs/cli.md`
- اختبارات CLI ذات الصلة، إذا تغير السلوك

## خادم MCP

يُنفَّذ خادم MCP في:

```python
co_op_translator.mcp.server
```

يغلّف الخادم عمدًا واجهة Python API العامة بدلًا من استدعاء `core` وحدات المستوى الأدنى. حافظ على هذا الحدّ بحيث يشترك عملاء MCP ومستخدمو Python وCLI في السلوك نفسه.

عند إضافة أدوات MCP أو تغييرها، حدّث:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` إذا تغير سطح واجهة API العامة

يمكن استدعاء أدوات ترجمة المستودع بواسطة النماذج عبر MCP، ويمكنها الكتابة في ملفات كثيرة. اجعل `dry_run=True` هو الإعداد الافتراضي، واشترط `confirm_write=True` قبل ترجمة المشروع دون تشغيل تجريبي.

## تدفق الترجمة

يتبع تدفق ترجمة المشروع عالي المستوى الخطوات التالية:

1. حلّل وسيطات CLI أو معلمات API.
2. تحقّق من إعدادات LLM باستخدام `LLMConfig`.
3. تحقّق من مزود الصور المُهيأ عند اختيار ترجمة الصور.
4. وحّد رموز اللغات.
5. اكتشف الأسماء المستعارة القديمة لمجلدات اللغات.
6. قدّر حجم الترجمة.
7. حدّث أقسام اللغات/والدورات في README عند الاقتضاء.
8. فوّض ترجمة المشروع إلى `ProjectTranslator`.
9. `ProjectTranslator` يفوّض معالجة الملفات إلى `TranslationManager`.

`TranslationManager` يتكوّن من مزائج مركزة بحسب أنواع الملفات:

- `ProjectMarkdownTranslationMixin` يتولى قراءة ملفات Markdown، وترجمة المحتوى، وإعادة كتابة المسارات، والبيانات الوصفية، وإخلاء المسؤولية، والكتابة.
- `ProjectNotebookTranslationMixin` يتولى قراءة ملفات الدفاتر، وترجمة خلايا Markdown، وإعادة كتابة المسارات، والبيانات الوصفية، وإخلاء المسؤولية، والكتابة.
- `ProjectImageTranslationMixin` يتولى اكتشاف الصور واستخراج النصوص/وترجمتها، وكتابة الصور المعروضة، والبيانات الوصفية.

تتجاوز واجهات المحتوى منخفضة المستوى سير عمل المشروع:

1. `translate_markdown_content` و `translate_notebook_content` لا يترجمان سوى المحتوى الموجود في الذاكرة.
2. `translate_image_content` يترجم نصًا في صورة واحدة ويعيد كائن صورة معروضًا.
3. `rewrite_markdown_paths` و `rewrite_notebook_paths` مساعدتا معالجة لاحقة صريحتان. لا تنفذان أي ترجمة ولا تكتبان إلى المشروع.

## تدفق المراجعة

يتبع تدفق المراجعة الحتمي الخطوات التالية:

1. حلّل وسيطات CLI أو معلمات API.
2. وحّد رموز اللغات المطلوبة.
3. أنشئ هدف مراجعة واحدًا أو أكثر من `root_dir`, `root_dirs`أو `groups`.
4. حدّد ملفات المصدر اختياريًا باستخدام `--changed-from`.
5. نفّذ فحوصات حتمية للبنية، وحداثة الترجمة، وسلامة Markdown، ومسارات الروابط المحلية/والصور.
6. اطبع إما مخرجات نصية أو Markdown بتنسيق GitHub.
7. اخرج بحالة فشل عند العثور على أخطاء في المراجعة.

لا يتطلب تدفق المراجعة مفاتيح API، ويظل متاحًا للفحوصات المحلية أو لتكامل CI اختياري للمستهلكين. لا يُشغّل هذا المستودع `co-op-review` تلقائيًا مع كل طلب سحب.

## تحديث التبعيات المثبتة بإصدارات محددة

بعد تغيير تبعية في `pyproject.toml`شغّل `poetry lock` وأعِد إنشاء كلا ملفي التصدير باستخدام `poetry-plugin-export`. احتفظ بقيم تجزئة SHA-256.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

أبقِ `az-ai-healthcheck[vision]` و `pyjwt[crypto]` في `requirements.txt` إذا حذف المُصدِّر الأسماء الإضافية. شغّل `python -m pytest tests/test_dependency_manifests.py` للتحقق من الإصدارات والتجزئات والإضافات مقابل ملف القفل.

تستخدم بيئات البناء والتوثيق وتهيئة Poetry ملفات `requirements-*.in` منفصلة. لتحديث أحدها، شغّل الأمر الموجود في الترويسة المقابلة `.txt` باستخدام `--upgrade`. تستخدم مهمة fuzz عجلة Linux x86-64 لـ Python 3.12 في `requirements-fuzz.txt`.

## موقع التوثيق

يُضبط موقع التوثيق بواسطة:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

المجلد `docs/` هو المصدر المعتمد للتوثيق. لا تضف أدلة جديدة للمستخدمين النهائيين خارج هذا المجلد، إلا إذا أنشأ المشروع عمدًا واجهة أخرى للتوثيق المنشور.

أنشئ الموقع محليًا:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

اعرض معاينة محلية:

```bash
python -m mkdocs serve
```

يُكتب الموقع المُولّد إلى `site/`، وهو مستثنى من git.

## سير عمل GitHub Pages

`.github/workflows/docs.yml` ينشئ الموقع عند طلبات السحب وينشره عند الدفع إلى `main`.

يثبّت سير العمل:

```bash
pip install --require-hashes -r requirements-docs.txt
```

يثبّت سير عمل التوثيق سلسلة أدوات التوثيق فقط. `mkdocs.yml` يشير `mkdocstrings` إلى `src/` حتى يمكن عرض صفحات واجهة API العامة من شجرة المصدر دون تثبيت مجموعة تبعيات وقت التشغيل كاملة. إذا تطلبت مستندات API المستقبلية استيراد مزودي وقت تشغيل اختياريين أثناء البناء، فحدّث كلًا من `.github/workflows/docs.yml` وهذا الدليل معًا.

## معيار جودة التوثيق

قبل دمج تغييرات التوثيق، شغّل:

```bash
python -m mkdocs build --strict
git diff --check
```

استخدم عمليات بناء صارمة لضمان اكتشاف الروابط المعطلة، وإدخالات التنقل غير الصالحة، ومشكلات عرض API
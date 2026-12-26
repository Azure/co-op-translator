# خادم MCP

يتضمن Co-op Translator خادمًا لبروتوكول Model Context Protocol للوكلاء والمحررات والعملاء المتوافقين مع MCP.

في الإعداد المحلي الافتراضي، لا يُبقي المستخدمون خادمًا منفصلًا قيد التشغيل يدويًا. بل يضبطون عميل MCP، ويبدأ العميل `co-op-translator-mcp` تلقائيًا عبر `stdio` عندما يحتاج إلى أدوات Co-op Translator.

إذا كنت تختار بين CLI وPython API وMCP، فابدأ بـ [اختر سير عملك](workflows.md).

استخدم MCP عندما ينبغي لوكيل أو محرر استدعاء Co-op Translator مباشرةً:

| هدف المستخدم | أدوات MCP |
| --- | --- |
| ترجمة مستند Markdown أو دفتر ملاحظات أو صورة واحدة | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| ترجمة محتوى Markdown أو دفتر ملاحظات باستخدام نموذج الوكيل المضيف | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| إعادة كتابة روابط Markdown أو دفتر الملاحظات المترجم بعد اختيار مسار الإخراج | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| ترجمة مستودع كامل مثل CLI | `run_translation`, `translate_project` |
| مراجعة المخرجات المترجمة دون بيانات اعتماد LLM | `run_review` |
| فحص الإمكانات وحالة البيئة | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

يغلّف خادم MCP واجهة Python API العامة نفسها والموثقة في [Python API](api.md). تستخدم الأدوات المعتمدة على المزوّدين المزوّدين المضبوطين أنفسهم المستخدمين في CLI وPython API. أما الأدوات المدعومة بالوكيل فتُعدّ أجزاءً ليترجمها وكيل مضيف MCP، ثم تستخدم Co-op Translator لإعادة إنشاء Markdown أو دفتر الملاحظات النهائي.

## الخطوة 1: تثبيت Co-op Translator وإعداده

ثبّت Co-op Translator في بيئة Python التي سيستخدمها عميل MCP:

```bash
pip install co-op-translator
```

للتطوير المحلي من هذا المستودع، ثبّت الحزمة في وضع التحرير:

```bash
pip install -e .
```

اختر وضع الترجمة الذي سيستخدمه عميل MCP:

| الوضع | يُستخدم من أجل | بيانات الاعتماد |
| --- | --- | --- |
| معتمد على المزوّد | يستدعي Co-op Translator `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`أو `run_translation`. | تتطلب الترجمة Azure OpenAI أو OpenAI أو Anthropic. وتتطلب ترجمة الصور أيضًا مزوّد صور. |
| مدعوم بالوكيل | يترجم وكيل مضيف MCP الأجزاء التي تُرجعها `start_markdown_agent_translation` أو `start_notebook_agent_translation`. | لا يلزم توفير بيانات اعتماد لمزوّد LLM من Co-op Translator لأجزاء Markdown أو دفتر الملاحظات. لم تُضمّن ترجمة الصور في الوضع المدعوم بالوكيل بعد. |

إذا كنت تبدأ بترجمة Markdown أو دفاتر الملاحظات داخل وكيل مثل Codex أو Claude Code، فابدأ بالوضع المدعوم بالوكيل. استخدم الوضع المعتمد على المزوّد عندما تريد أن يستدعي Co-op Translator المزوّدين الذين أعددتهم، أو عندما تترجم صورًا، أو تنفّذ ترجمة على مستوى المستودع مثل CLI.

اضبط مزوّدًا واحدًا لسير العمل المعتمد على المزوّد:

```bash
# Azure OpenAI
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# Or OpenAI
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"

# Or Anthropic
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

تُضبط الصور افتراضيًا على [GPT-6.1 Terra على Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). لاستخدام OCR منفصل بدلًا من ذلك، اضبط Document Intelligence Read كما يلي.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! ملاحظة
    يغطي الوضع المدعوم بالوكيل حاليًا Markdown وخلايا Markdown في دفاتر الملاحظات. ولا تزال ترجمة الصور تستخدم مسار الصور المعتمد على المزوّد مع مزوّد الصور المحدد.

## الخطوة 2: إعداد عميل MCP

للإعداد المحلي `stdio` المعتاد، أضف Co-op Translator إلى إعدادات عميل MCP. وسيبدأ العميل العملية ويوقفها تلقائيًا.

إعداد الحزمة المثبّتة:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "co-op-translator-mcp",
      "args": []
    }
  }
}
```

إعداد نسخة المصدر على Windows:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "C:\\Users\\you\\dev\\co-op-translator\\.venv\\Scripts\\python.exe",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "C:\\Users\\you\\dev\\co-op-translator"
    }
  }
}
```

إعداد نسخة المصدر على macOS أو Linux:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "/Users/you/dev/co-op-translator/.venv/bin/python",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "/Users/you/dev/co-op-translator"
    }
  }
}
```

بعد تغيير إعدادات عميل MCP، أعد تشغيل العميل أو أعد تحميله حتى يتعرّف على الخادم الجديد.

## الخطوة 3: التحقق من الخادم في العميل

اطلب من عميل MCP عرض الأدوات المتاحة، أو استدعِ أولًا إحدى الأدوات المساعدة للقراءة فقط:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

فحوصات أولية مفيدة:

| الأداة | ما ينبغي التحقق منه |
| --- | --- |
| `get_api_overview` | يؤكد إمكانية الوصول إلى الخادم ويعرض مسارات العمل المتاحة. |
| `list_supported_languages` | يؤكد إمكانية تحميل بيانات اللغة المضمّنة في الحزمة. |
| `get_configuration_status` | يؤكد توفر مزوّدي LLM والرؤية من دون كشف القيم السرية. |

## الخطوة 4: اختيار سير عمل

### ترجمة ملفات أو مستندات فردية

استخدم أدوات المحتوى المعتمدة على المزوّد عندما يتوفر لدى عميل MCP محتوى المستند أو مسار صورة، ويُفترض أن يستدعي Co-op Translator مزوّدي الترجمة المضبوطين.

لملفات Markdown:

1. استدعِ `translate_markdown_content` مع `document`, `language_code`واختياريًا `source_path`.
2. إذا كانت النتيجة المترجمة ستُكتب ضمن تخطيط إخراج Co-op Translator، فاستدعِ `rewrite_markdown_paths`.
3. دع العميل يكتب أو يعيد `content`.

للدفاتر:

1. استدعِ `translate_notebook_content` مع JSON دفتر الملاحظات و `language_code`.
2. استدعِ `rewrite_notebook_paths` إذا كان يلزم تعديل روابط دفتر الملاحظات المترجم لتناسب مسارًا مستهدفًا.
3. اكتب JSON دفتر الملاحظات النهائي أو أعده.

للصور:

1. استدعِ `translate_image_content` مع `image_path`, `language_code`واختياريًا `root_dir` أو `fast_mode`.
2. اقرأ القيمة المعادة `data_base64` و `mime_type`.
3. إذا تم توفير `output_path` فستُحفظ الصورة المترجمة أيضًا في ذلك المسار.

لا تنفّذ أدوات المحتوى اكتشاف المشروع أو تحديث البيانات الوصفية أو إضافة إخلاءات المسؤولية أو إعادة كتابة المسارات تلقائيًا. إذا أردت أن يترجم الوكيل المضيف أجزاء Markdown أو دفتر الملاحظات من دون بيانات اعتماد لمزوّد LLM في Co-op Translator، فاستخدم سير العمل المدعوم بالوكيل أدناه.

### الترجمة باستخدام نموذج الوكيل المضيف

استخدم الأدوات المدعومة بالوكيل عندما تريد أن ينتج وكيل مضيف MCP، مثل مساعد برمجة، النص المترجم بدلًا من إعداد مزوّد LLM لـ Co-op Translator.

في عميل MCP قائم على المحادثة، لا تحتاج عادةً إلى كتابة JSON للأداة بنفسك. اطلب من الوكيل استخدام سير العمل المدعوم بالوكيل:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

للدفاتر، استخدم النمط نفسه:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

إذا كان عميل MCP يدعم مطالبات الخادم، فاستخدم `agent_assisted_markdown_translation_prompt` ليحمّل العميل تعليمات سير العمل نفسها.

لملفات Markdown:

1. استدعِ `start_markdown_agent_translation` مع `document`, `language_code`واختياريًا `source_path`.
2. ترجم كل جزء مُعاد بواسطة الوكيل المضيف باتباع تعليمات الجزء `prompt`.
3. استدعِ `finish_markdown_agent_translation` مع الأصل `job` والأجزاء المترجمة باستخدام `chunk_id` و `translated_text`.
4. إذا كان المحتوى سيُكتب في مسار هدف مترجم، فاستدعِ `rewrite_markdown_paths`.

للدفاتر:

1. استدعِ `start_notebook_agent_translation` مع JSON دفتر الملاحظات و `language_code`.
2. ترجم كل جزء مُعاد بواسطة الوكيل المضيف.
3. استدعِ `finish_notebook_agent_translation` مع الأصل `job` والأجزاء المترجمة.
4. استدعِ `rewrite_notebook_paths` إذا كانت روابط دفتر الملاحظات المترجم تحتاج إلى تعديل لتناسب المسار المستهدف.

لا تستدعي الأدوات المدعومة بالوكيل مزوّد LLM المضبوط من Co-op Translator. ويتولى الوكيل المضيف ترجمة الأجزاء المُعادة. ويتولى Co-op Translator تقسيم Markdown إلى أجزاء، والحفاظ على العناصر النائبة، وإعادة إنشاء البيانات الوصفية التمهيدية، واستبدال خلايا دفتر الملاحظات، والتطبيع بعد الترجمة.

### ترجمة مستودع كامل

استخدم `run_translation` عندما يريد المستخدم أن يعمل Co-op Translator مثل `translate` CLI.

تكون الترجمة على مستوى المستودع مضبوطة افتراضيًا على `dry_run=true` كي يتمكن الوكيل من فحص النطاق قبل تغيير الملفات:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

تتضمن `run_translation` النتيجة `events` مصفوفة
`co-op.translation.event.v1` لأحداث التقدم ذات إصدارات. ينبغي لعملاء MCP استخدام حقول مثل
مثل `type`, `stage_key`, `completed`, `total`و `current_path` بدلًا من
تحليل نص وحدة التحكم الملتقط. مرّر `json_events_path` لكتابة تلك الأحداث أيضًا
في ملف NDJSON.

للسماح بالكتابة، يجب على المستدعي ضبط كل من `dry_run=false` و `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` يُتاح كاسم مستعار للتوافق مع `run_translation`.

### مراجعة المخرجات المترجمة

استخدم `run_review` لإجراء فحوصات حتمية لا تتطلب بيانات اعتماد LLM أو الرؤية:

!!! ملاحظة «بيتا»
    يتيح MCP واجهة API `run_review` التجريبية. وهي آمنة لسير عمل المراجعة للقراءة فقط، لكن فحوصات المراجعة ومخططات المشكلات قد تتغير.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

تتضمن النتيجة نصًا ملتقطًا وملخص مراجعة منظّمًا عند توفره.

## تشغيل الخادم يدويًا

تُستخدم عمليات التشغيل اليدوية أساسًا لتصحيح الأخطاء أو لوسائل النقل التي تعمل كخوادم طويلة الأمد.

تصحيح أخطاء خادم stdio الافتراضي:

```bash
co-op-translator-mcp
```

التشغيل من نسخة مصدر:

```bash
python -m co_op_translator.mcp.server
```

تشغيل خادم HTTP أو SSE طويل الأمد:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

لتكاملات المحررات والوكلاء المحلية، يُفضّل استخدام إعداد `stdio` الذي يديره العميل في الخطوة 2.

## الأدوات

| الأداة | الغرض | يكتب ملفات |
| --- | --- | --- |
| `translate_markdown_content` | ترجمة سلسلة Markdown. | لا |
| `translate_notebook_content` | ترجمة خلايا Markdown في JSON دفتر الملاحظات. | لا |
| `translate_image_content` | ترجمة النص في صورة واحدة وإرجاع بيانات الصورة بترميز base64. | اختياري، فقط عندما `output_path` يتم توفيره |
| `start_markdown_agent_translation` | إعداد أجزاء Markdown ليترجمها الوكيل المضيف من دون بيانات اعتماد LLM لـ Co-op Translator. | لا |
| `finish_markdown_agent_translation` | إعادة إنشاء Markdown من الأجزاء التي ترجمها الوكيل المضيف. | لا |
| `start_notebook_agent_translation` | إعداد أجزاء خلايا Markdown في دفتر الملاحظات ليترجمها الوكيل المضيف. | لا |
| `finish_notebook_agent_translation` | إعادة إنشاء JSON دفتر الملاحظات من الأجزاء التي ترجمها الوكيل المضيف. | لا |
| `rewrite_markdown_paths` | إعادة كتابة مسارات متن Markdown والبيانات الوصفية التمهيدية لتناسب هدفًا مترجمًا. | لا |
| `rewrite_notebook_paths` | إعادة كتابة المسارات داخل خلايا Markdown في دفتر الملاحظات. | لا |
| `run_translation` | تنفيذ ترجمة على مستوى المشروع مثل CLI. | نعم عندما يكون `dry_run=false` و `confirm_write=true` |
| `translate_project` | اسم مستعار للتوافق مع `run_translation`. | نعم عندما يكون `dry_run=false` و `confirm_write=true` |
| `run_review` | تنفيذ فحوصات مراجعة حتمية. | لا |
| `get_configuration_status` | الإبلاغ عن مزوّدي LLM والرؤية المُعدّين من دون كشف الأسرار. | لا |
| `list_supported_languages` | عرض رموز اللغات المستهدفة المدعومة. | لا |
| `get_api_overview` | وصف مسارات عمل MCP وأدواته المتاحة. | لا |

## الموارد

| URI المورد | الغرض |
| --- | --- |
| `co-op://api` | نظرة عامة بصيغة JSON على مسارات العمل والأدوات. |
| `co-op://supported-languages` | قائمة JSON برموز اللغات المدعومة. |
| `co-op://configuration` | ملخص JSON عن توفر المزوّدين من دون أسرار. |

## المطالبات

| المطالبة | الغرض |
| --- | --- |
| `translate_markdown_document_prompt` | إرشاد عميل MCP خلال ترجمة المحتوى مع إمكانية إعادة كتابة المسارات. |
| `agent_assisted_markdown_translation_prompt` | إرشاد عميل MCP خلال ترجمة Markdown بواسطة وكيل مضيف من دون بيانات اعتماد مزوّد LLM لـ Co-op Translator. |
| `translate_repository_prompt` | إرشاد عميل MCP خلال ترجمة مستودع تبدأ بالتشغيل التجريبي. |

## أمثلة للنسخ واللصق

ترجمة محتوى Markdown:

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Hello\n\nWelcome to the course.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

إعادة كتابة روابط Markdown المترجمة:

```json
{
  "tool": "rewrite_markdown_paths",
  "arguments": {
    "content": "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
    "source_path": "docs/guide.md",
    "target_path": "translations/ko/docs/guide.md",
    "policy": {
      "language_code": "ko",
      "root_dir": ".",
      "translations_dir": "translations",
      "translated_images_dir": "translated_images",
      "translation_types": ["markdown", "images"]
    }
  }
}
```

ترجمة Markdown باستخدام نموذج الوكيل المضيف:

```json
{
  "tool": "start_markdown_agent_translation",
  "arguments": {
    "document": "# Hello\n\nUse `pip install` to get started.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

بعد أن يترجم الوكيل المضيف كل جزء مُعاد، أكمل المهمة باستخدام الكائن `job` الكامل الذي أعاده `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

معاينة ترجمة المستودع:

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": "ko",
    "root_dir": ".",
    "markdown": true,
    "dry_run": true
  }
}
```

## استكشاف الأخطاء وإصلاحها

| المشكلة | ما ينبغي تجربته |
| --- | --- |
| لا يستطيع عميل MCP العثور على `co-op-translator-mcp`. | استخدم المسار المطلق لملف Python التنفيذي و `["-m", "co_op_translator.mcp.server"]` إعداد نسخة المصدر. |
| يظهر الخادم في القائمة لكن الترجمة تفشل. | استدعِ `get_configuration_status` وتأكد من توفر مزوّد LLM. |
| تريد ترجمة Markdown أو دفتر ملاحظات من دون بيانات اعتماد للمزوّد. | استخدم `start_markdown_agent_translation` / `finish_markdown_agent_translation` أو ما يعادله لدفاتر الملاحظات كي يترجم الوكيل المضيف الأجزاء. |
| تفشل ترجمة الصور. | تحقّق من بيانات اعتماد مزوّد الصور المحدد واستدعِ `get_configuration_status`. |
| لا تكتب ترجمة المستودع ملفات. | اضبط `dry_run=false` و `confirm_write=true` فقط بعد موافقة صريحة من المستخدم. |
| لا تظهر التغييرات على إعدادات العميل. | أعد تشغيل عميل MCP أو أعد تحميله. |

## ملاحظات السلامة

- تخضع استدعاءات أدوات MCP لتحكم النموذج في التطبيق المضيف، لذا تكون ترجمة المستودع في وضع التشغيل التجريبي افتراضيًا.
- قد تؤدي ترجمة المستودع بالكامل إلى إنشاء العديد من الملفات أو تحديثها أو إزالتها. اشترط موافقة صريحة من المستخدم قبل تعيين `confirm_write=true`.
- لا تُرجع أداة حالة التكوين مطلقًا مفاتيح API أو نقاط النهاية أو أي قيم سرية أخرى.
- تعيد ترجمة الصور بيانات صور بترميز base64. وقد تؤدي الصور الكبيرة إلى استجابات كبيرة من الأداة.
- ترسل الأدوات المدعومة بالوكلاء أجزاء المصدر والمطالبات إلى مضيف MCP. استخدمها فقط مع محتوى لا يمانع المستخدم في إرساله إلى نموذج الوكيل لدى ذلك المضيف.
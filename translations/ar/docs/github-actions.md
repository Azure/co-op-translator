# إجراءات GitHub

استخدم إجراءات GitHub عندما تريد ترجمة الوثائق التي تغيّرت في مستودعك تلقائيًا، وفتح طلب سحب يتضمن الملفات الناتجة.

ابدأ بالإعداد القياسي `GITHUB_TOKEN` بما في ذلك مستودعات المؤسسات التي تسمح سياساتها بذلك. راجع [إعداد تطبيق GitHub](#github-app-setup) إذا كانت مؤسستك تشترط استخدام هوية تطبيق أو كنت بحاجة إلى تشغيل مهام سير العمل التابعة تلقائيًا.

**التعديلات البشرية:** تعيد مهام سير العمل هذه ترجمة الملفات المصدر التي تغيّرت بالكامل، وقد تستبدل الصياغة المعدّلة في ترجماتها. راجع كل طلب سحب قبل دمجه. يتطلب الحفاظ على التعديلات المقبولة على مستوى كتل Markdown تكاملًا مخصصًا مع [موفّر حالة الترجمة في Python API](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## أول طلب سحب لترجمة README

ابدأ بملف جذري واحد `README.md` ولغة مستهدفة واحدة. تترجم مهمة سير العمل هذه ملفات Markdown فقط، لذا لا يلزم Azure AI Vision.

1. انسخ [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([اعرض القالب على GitHub](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) إلى `.github/workflows/translate-readme.yml` في المستودع الذي تريد ترجمته، ثم أرسله إلى الفرع الافتراضي لذلك المستودع. يستخدم القالب الإجراء الجذري في `Azure/co-op-translator@main`، الذي يثبّت واجهة سطر الأوامر من مرجع المصدر نفسه. ثبّت نسخة معتمدة من الإيداع لضمان إمكانية إعادة تشغيل المهام بالنتائج نفسها.
2. افتح **الإجراءات > ترجمة README > تشغيل مهمة سير العمل**, اختر لغة، واترك خيار **معاينة فقط** محددًا. راجع تقدير الرموز في خطوة المعاينة. لا تستدعي المعاينة موفّري النماذج، ولا تكتب ترجمات، ولا تنشئ طلب سحب.
3. أضف الأسرار اللازمة لأحد [موفّري ترجمة النصوص](#prerequisites)، وفعّل **السماح لإجراءات GitHub بإنشاء طلبات السحب واعتمادها** ضمن **الإعدادات > الإجراءات > عام**. يطلب القالب `contents: write` و `pull-requests: write` لمهمته؛ ولا تحتاج إلى تغيير الأذونات الافتراضية لكل مهام سير العمل. إذا كانت سياسة المؤسسة تمنع هذه الأذونات أو هذا الإعداد، فاطلب من مسؤول معرفة ما إذا كان هناك [تطبيق GitHub](#github-app-setup).
4. شغّل مهمة سير العمل مجددًا مع **معاينة فقط** غير محدد. ستجري معاينة وترجمة وتشغيل `co-op-review --readme-only`، ولن تنشئ طلب سحب للترجمة أو تحدّثه إلا بعد نجاح الترجمة والمراجعة. يتضمن ملخص مهمة سير العمل رابطًا إلى طلب السحب.
5. راجع الصياغة وتغييرات الملفات في طلب السحب، ثم ادمجه عندما تكون مستعدًا. لا تدمج مهمة سير العمل الطلب تلقائيًا.

لا يتضمن طلب السحب إلا `translations/<language>/README.md` وملف البيانات الوصفية للغته. يظل ملف README المصدر دون تغيير، وتواصل الروابط إلى المستندات الأخرى الإشارة إلى المستندات المصدر. يسرد نص طلب السحب الملفات التي تغيّرت ونتائج المراجعة البنيوية. إذا فشلت الترجمة أو المراجعة، فتحقق من ملخص مهمة سير العمل وسجلات الخطوة الفاشلة؛ لن يُنشأ أي طلب سحب. وإذا لم تحدث تغييرات، فلا حاجة إلى طلب سحب جديد.

**ملاحظة بشأن المؤسسات والتكامل المستمر:** استخدام تطبيق GitHub اختياري، وليس شرطًا لملكية المؤسسة. عند استخدام `GITHUB_TOKEN`، تتطلب مهام سير العمل الخاصة بطلبات السحب، سواء لإنشائها أو تحديثها أو إعادة فتحها، أن يختار مستخدم لديه صلاحية الكتابة **اعتماد مهام سير العمل لتشغيلها**. لا تُشغَّل مهام سير عمل الدفع بواسطة هذا الرمز المميز. للاطلاع على التكامل المستمر اللاحق الذي يعمل دون تدخل، راجع [إعداد تطبيق GitHub](#github-app-setup) و [قواعد تشغيل مهام سير العمل في GitHub](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## المتطلبات الأساسية

قبل إنشاء مهمة سير العمل، أعدّ أسرار خدمة الذكاء الاصطناعي التي تحتاج إليها عملية الترجمة.

تتطلب ترجمة النصوص موفّرًا واحدًا لنماذج اللغة:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`، بالإضافة إلى `OPENAI_ORG_ID` اختياريين و `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`، بالإضافة إلى `ANTHROPIC_BASE_URL`

تستخدم ترجمة الصور GPT-6.1 Terra افتراضيًا. [راجع خطوات الترحيل](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) قبل ترقية مهام سير العمل التي لا تتضمن `CO_OP_TRANSLATOR_VISION_PROVIDER`. حدّد الموفّر في خطوة الترجمة ضمن `env` لتغييره.

- `azure_document_intelligence` يستخدم `AZURE_AI_SERVICE_API_KEY` و `AZURE_AI_SERVICE_ENDPOINT` الأسرار إلى جانب موفّر النصوص لديك.
- `azure_openai` (الافتراضي) يستخدم أسرار Azure OpenAI المذكورة أعلاه. حدّد `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` لنشر Terra مخصص منفصل عن نموذج المحادثة.
- `azure_computer_vision` مهمل. سيتوقف Image Analysis 4.0 عن العمل في 25 سبتمبر 2028.

راجع [الإعدادات](configuration.md) و [إعداد Azure AI](azure-ai-setup.md) للاطلاع على تفاصيل الإعداد المحلي.

## الإعداد القياسي

بعد تجربة مهمة سير عمل README، استخدم هذا الإعداد لترجمة ملفات Markdown في مستودع إلى عدة لغات. يُجري مراجعة لملفات Markdown قبل فتح طلب سحب، ولا يتطلب Azure AI Vision.

### الخطوة 1: إضافة أسرار المستودع

في المستودع المستهدف، افتح **الإعدادات** > **الأسرار والمتغيرات** > **الإجراءات**, ثم أضف أسرار الموفّر التي ستستخدمها مهمة سير العمل.

![حدد أسرار الإجراءات](../../../docs/assets/github-actions/select-setting-action.png)

### الخطوة 2: تفعيل أذونات مهام سير العمل

افتح **الإعدادات** > **الإجراءات** > **عام**.

ضمن **أذونات مهام سير العمل**:

1. فعّل **السماح لإجراءات GitHub بإنشاء طلبات السحب واعتمادها**.
2. احفظ الإعداد.

تطلب المهمة أدناه `contents: write` و `pull-requests: write` صراحةً. اترك أذونات مهام سير العمل الافتراضية للمستودع دون تغيير. إذا كانت سياسة المؤسسة تمنع إنشاء طلبات السحب، فاطلب من مسؤول معرفة ما إذا كان هناك [تطبيق GitHub](#github-app-setup).

### الخطوة 3: إضافة مهمة سير العمل

أنشئ `.github/workflows/co-op-translator.yml`:

```yaml
name: Co-op Translator

on:
  push:
    branches:
      - main

jobs:
  co-op-translator:
    runs-on: ubuntu-latest
    env:
      TARGET_LANGUAGES: "es fr de"

    permissions:
      contents: write
      pull-requests: write

    steps:
      - name: Checkout repository
        uses: actions/checkout@v4
        with:
          fetch-depth: 0

      - name: Set up Python
        uses: actions/setup-python@v7
        with:
          python-version: "3.11"

      - name: Install Co-op Translator
        run: |
          python -m pip install --upgrade pip
          pip install co-op-translator

      - name: Run Co-op Translator
        env:
          PYTHONIOENCODING: utf-8
          AZURE_OPENAI_API_KEY: ${{ secrets.AZURE_OPENAI_API_KEY }}
          AZURE_OPENAI_ENDPOINT: ${{ secrets.AZURE_OPENAI_ENDPOINT }}
          AZURE_OPENAI_MODEL_NAME: ${{ secrets.AZURE_OPENAI_MODEL_NAME }}
          AZURE_OPENAI_CHAT_DEPLOYMENT_NAME: ${{ secrets.AZURE_OPENAI_CHAT_DEPLOYMENT_NAME }}
          AZURE_OPENAI_API_VERSION: ${{ secrets.AZURE_OPENAI_API_VERSION }}
          OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
          OPENAI_ORG_ID: ${{ secrets.OPENAI_ORG_ID }}
          OPENAI_CHAT_MODEL_ID: ${{ secrets.OPENAI_CHAT_MODEL_ID }}
          OPENAI_BASE_URL: ${{ secrets.OPENAI_BASE_URL }}
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
          ANTHROPIC_MODEL: ${{ secrets.ANTHROPIC_MODEL }}
          ANTHROPIC_BASE_URL: ${{ secrets.ANTHROPIC_BASE_URL }}
        run: |
          translate -l "$TARGET_LANGUAGES" -md -y

      - name: Review Markdown translations
        run: |
          python - <<'PY'
          import os
          from co_op_translator.api import run_review

          run_review(
              language_codes=os.environ["TARGET_LANGUAGES"].split(),
              markdown=True,
              notebook=False,
              output_format="github",
          )
          PY

      - name: Create Pull Request with translations
        uses: peter-evans/create-pull-request@v5
        with:
          token: ${{ secrets.GITHUB_TOKEN }}
          commit-message: "Update translations via Co-op Translator"
          title: "Update translations via Co-op Translator"
          body: |
            This PR updates translations for recent changes to the main branch.
            Markdown structure, freshness, and local links were reviewed.
            Review translation wording before merging.

            Generated by Co-op Translator.
          branch: update-translations
          base: main
          labels: translation, automated-pr
          delete-branch: true
          add-paths: |
            translations/
```

غيّر `TARGET_LANGUAGES` إلى اللغات التي يحتاج إليها مشروعك. تستخدم المراجعة Python API للتحقق من ملفات Markdown فقط، بما يتوافق مع خطوة الترجمة. يؤدي أي خطأ في الترجمة أو المراجعة إلى إيقاف المهمة قبل إنشاء طلب السحب. لا تدمج مهمة سير العمل طلب السحب تلقائيًا. للمستودعات الكبيرة، أضف عامل `paths:` تصفية ضمن `on.push` لتشغيل مهمة سير العمل عند تغيّر الوثائق فقط.

### اختياري: دفاتر الملاحظات والصور

بالنسبة إلى دفاتر الملاحظات، أضف `-nb` إلى أمر الترجمة، واضبط `notebook=True` في خطوة المراجعة. لترجمة نص الصور، مرّر محدد [الموفّر والأسرار المطلوبة](#prerequisites) في خطوة الترجمة ضمن `env`، وأضف `-img` إلى الأمر، وأضف `translated_images/` إلى خطوة طلب السحب ضمن `add-paths`. راجع الصور المترجمة بصريًا؛ فالمراجعة الحتمية لا تتحقق من نص الصور أو دقته اللغوية.

## إعداد تطبيق GitHub

استخدم تطبيق GitHub معتمدًا إذا كانت مؤسستك تشترط هوية تطبيق، أو إذا كان يجب أن يؤدي طلب السحب المُنشأ إلى تشغيل التكامل المستمر اللاحق دون خطوة `GITHUB_TOKEN` . لا يتجاوز التطبيق سياسات المؤسسة؛ إذ يظل المسؤولون يتحكمون في تثبيته وأذوناته.

### الخطوة 1: إنشاء تطبيق GitHub أو تثبيته

استخدم تطبيقًا متاحًا توفره المؤسسة إن وُجد، أو أنشئ تطبيقًا بصلاحية القراءة و/الكتابة على **المحتويات** و **طلبات السحب**. ثبّته على المستودع المستهدف بعد الحصول على أي موافقة مطلوبة من المؤسسة.

سجّل ما يلي:

- معرّف التطبيق
- محتوى المفتاح الخاص

خزّنهما كأسرار للمستودع:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### الخطوة 2: إنشاء رمز مميز للتطبيق

أضف هذه الخطوة مباشرةً قبل خطوة طلب السحب الحالية. في قالب README، استخدم شرط النجاح نفسه كي لا يُطلب رمز مميز للتطبيق أثناء المعاينات أو عند فشل الترجمة:

```yaml
      - name: Authenticate GitHub App
        id: generate_token
        if: ${{ !inputs.preview && steps.translate.outcome == 'success' && steps.review.outcome == 'success' }}
        uses: actions/create-github-app-token@v2
        with:
          app-id: ${{ secrets.GH_APP_ID }}
          private-key: ${{ secrets.GH_APP_PRIVATE_KEY }}
          permission-contents: write
          permission-pull-requests: write
```

ثم غيّر فقط `token` الإدخال في خطوة طلب السحب الحالية إلى `${{ steps.generate_token.outputs.token }}`. أبقِ شرط النجاح والفرع ونص طلب السحب و `add-paths` دون تغيير. يقتصر نطاق الرمز المميز افتراضيًا على المستودع الحالي. عند تكييف الإعداد القياسي بدلًا من قالب README، احذف `if` أعلاه: تستخدم مهمة سير العمل هذه شرط النجاح الافتراضي، لذا لا يُنشأ الرمز المميز ولا طلب السحب إلا بعد نجاح الترجمة والمراجعة.

راجع الإجراء الرسمي [create-github-app-token](https://github.com/actions/create-github-app-token/tree/v2) للاطلاع على أذونات التثبيت والرمز المميز.

## حدود عمال التشغيل

تفرض عمال التشغيل المستضافة على GitHub حدًا أقصى لمدة المهمة. وقد تتجاوز المستودعات الكبيرة أو كثرة اللغات المستهدفة هذا الحد.

لأعباء الترجمة الكبيرة:

- ترجم عددًا أقل من اللغات في كل تشغيل.
- استخدم أعلام المحتوى مثل `-md`, `-nb`، أو `-img`.
- استخدم عامل تشغيل مستضافًا ذاتيًا عندما يجعل حجم المستودع أو زمن استجابة النموذج عمال التشغيل المستضافة غير موثوقين.

## المراجعة في التكامل المستمر

استخدم `co-op-review` عندما ينبغي لطلب السحب التحقق من الترجمات المُنشأة دون استدعاء موفّري LLM أو Vision.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` هو أمر مراجعة حتمي تجريبي. قد تتطور فحوصاته ومخطط مخرجاته، لكنه مصمم ليكون آمنًا للاستخدام في التكامل المستمر لأنه لا يكتب ملفات ولا يستدعي موفّري النماذج.
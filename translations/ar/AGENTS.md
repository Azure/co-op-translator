# AGENTS.md

## نظرة عامة على المشروع

‏Co‑op Translator أداة سطر أوامر بلغة Python وسير عمل GitHub Actions لترجمة ملفات Markdown ودفاتر Jupyter والنصوص الموجودة في الصور إلى لغات متعددة. ينظم المخرجات في مجلدات خاصة بكل لغة، ويحافظ على تزامن الترجمات مع المحتوى المصدر. المشروع مكتبة مُدارة بواسطة Poetry، وتتوفر لها نقاط دخول لسطر الأوامر.

### نظرة عامة على البنية

- نقاط دخول سطر الأوامر (`translate`, `migrate-links`, `evaluate`) استدعاء واجهة موحدة لسطر الأوامر توجّه إلى مسارات الترجمة وترحيل الروابط والتقييم.
- يقرأ محمّل الإعدادات `.env` ويكتشف مزوّد LLM تلقائيًا (Azure OpenAI أو OpenAI) ومزوّد ترجمة الصور المُعدّ، إذا طُلب ذلك.
- يتولى محرك الترجمة معالجة Markdown ودفاتر الملاحظات؛ أما مسار الرؤية فيستخرج النص من الصور عند استخدام `-img` .
- تُنظّم المخرجات في `translations/<lang>/` للنصوص و `translated_images/` للصور، مع الحفاظ على البنية الأصلية.

### التقنيات وأطر العمل الأساسية

- Python 3.11–3.14، وPoetry لإدارة الحزم
- واجهة سطر الأوامر: `click`
- ‏LLM/حِزم تطوير الذكاء الاصطناعي: Azure OpenAI وOpenAI وSemantic Kernel وMicrosoft Agent Framework
- الرؤية: Azure AI Vision أو Document Intelligence Read أو Azure OpenAI
- ‏HTTP والبيانات: `httpx`, `pydantic`
- معالجة الصور: `pillow`, `opencv-python`, `matplotlib`
- الأدوات: `pytest`, `black`, `ruff`

## أوامر الإعداد

### المتطلبات المسبقة

- ‏Python 3.11–3.14
- اشتراك Azure (اختياري، لخدمات Azure AI)
- اتصال بالإنترنت لاستخدام واجهات/برمجة تطبيقات الرؤية الخاصة بـ LLM (مثل Azure OpenAI/وOpenAI وAzure AI Vision)

### الخيار أ: Poetry (موصى به)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### الخيار ب: pip/‏venv

```bash
# Create & activate virtual environment
python -m venv .venv
# Windows
.venv\\Scripts\\activate
# Linux/macOS
# source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# (Optional) Editable install for local development
pip install -e .
```

## استخدام المستخدم النهائي

### ‏Docker (الصورة المنشورة)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

ملاحظات:
- نقطة الدخول الافتراضية هي `translate`. تجاوزها باستخدام `--entrypoint migrate-links` لترحيل الروابط.
- تأكد من أن ظهور حزمة GHCR مضبوط على Public للسماح بالسحب دون مصادقة.

### واجهة سطر الأوامر (‏pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### إعداد البيئة

أنشئ ملف `.env` في جذر المستودع، وأضف بيانات الاعتماد ونقاط النهاية/لنموذج اللغة الذي اخترته، و (اختياريًا) لخدمة الرؤية. للاطلاع على إعداد خاص بكل مزوّد، راجع `docs/azure-ai-setup.md`.

### متغيرات البيئة المطلوبة

يجب إعداد مزوّد LLM واحد على الأقل. لترجمة الصور، أعدّ مزوّدًا للرؤية.

- ‏Azure OpenAI (ترجمة النصوص):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- ‏OpenAI (بديل لترجمة النصوص):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (اختياري)
  - `OPENAI_CHAT_MODEL_ID` (مطلوب عند استخدام مزوّد OpenAI)
  - `OPENAI_BASE_URL` (اختياري؛ القيمة الافتراضية هي `https://api.openai.com/v1`)

- اختر مزوّدًا لترجمة الصور عند استخدام `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (افتراضي) يستخدم GPT-6.1 Terra على Azure OpenAI لكل من التعرّف والترجمة. ويتطلب إدخال الصور ووضع JSON وانخفاض جهد الاستدلال. لا تُدخل بيانات اعتماد OCR المنفصلة في هذا الوضع.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` يختار Document Intelligence Read (`2024-11-30`). لا يُستخدم صراحةً إلا `azure_computer_vision` يستخدم Image Analysis المهمل.
  - `AZURE_AI_SERVICE_API_KEY` (مفضّل) أو `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

مثال `.env` مقتطف:

```bash
# Custom Terra deployment for image translation
AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME="<your-terra-deployment>"

# Azure OpenAI (primary option)
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<your-azure-openai>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# OpenAI (alternative option)
OPENAI_API_KEY="..."
OPENAI_ORG_ID="..."            # optional
OPENAI_CHAT_MODEL_ID="gpt-4o"   # required when using OpenAI
OPENAI_BASE_URL="https://api.openai.com/v1" # optional
```

ملاحظات:

- تكتشف الأداة مزوّد LLM المتاح تلقائيًا؛ أعدّ Azure OpenAI أو OpenAI.
- يتطلب OCR المنفصل كليهما: `AZURE_AI_SERVICE_API_KEY` و `AZURE_AI_SERVICE_ENDPOINT`.
- ستعرض واجهة سطر الأوامر خطأً واضحًا عند غياب المتغيرات المطلوبة.

## سير عمل التطوير

- توجد الشيفرة المصدرية ضمن `src/co_op_translator`؛ والاختبارات ضمن `tests/`.
- واجهات سطر الأوامر الأساسية (المثبتة عبر نقاط الدخول):

```bash
# Translate content to one or more languages (space‑separated codes)
translate -l "fr es de"

# Restrict by content type
translate -l "ja" -md            # only Markdown
translate -l "ko" -nb            # only notebooks
translate -l "zh" -md -img       # Markdown + images

# Update links in previously translated notebooks/Markdown
migrate-links -l "all" -y
```

اطلع على مستندات الاستخدام الإضافية في `docs/`.

## تعليمات الاختبار

شغّل الاختبارات من جذر المستودع. قد تتطلب بعض الاختبارات بيانات اعتماد لواجهات برمجة التطبيقات؛ تجاوزها عند الحاجة.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

تغطية اختيارية (تتطلب `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## إرشادات تنسيق الشيفرة

- أداة التنسيق: Black (المُعدّة في `pyproject.toml`، وطول السطر 88)
- أداة التدقيق: Ruff (المُعدّة في `pyproject.toml`، وطول السطر 120)
- فحص الأنواع: mypy (الإعداد موجود؛ فعّله إذا كان مثبتًا)

الأوامر:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

نظّم شيفرة Python المصدرية ضمن `src/`والاختبارات ضمن `tests/`واستخدم الاستيرادات الصريحة داخل مساحة أسماء الحزمة (`co_op_translator.*`).

## البناء والنشر

تُنشر نواتج البناء إلى `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

تُدعم الأتمتة عبر GitHub Actions؛ راجع:

- `docs/github-actions.md`

### صورة الحاوية (‏GHCR)

- الصورة الرسمية: `ghcr.io/azure/co-op-translator:<tag>`
- الوسوم: `latest` (على الفرع main)والوسوم الدلالية مثل `vX.Y.Z`بالإضافة إلى وسم `sha` ‏tag
- دعم معماريات متعددة: `linux/amd64, linux/arm64` مدعوم عبر Buildx
- نمط Dockerfile: بناء عجلات الاعتماديات في مرحلة البناء (باستخدام `build-essential` و `python3-dev`) وتثبيتها من مستودع العجلات المحلي في بيئة التشغيل (`pip install --no-index --find-links=/wheels`)
- سير العمل: `.github/workflows/docker-publish.yml` يبني الصور ويدفعها إلى GHCR

## اعتبارات الأمان

- احتفظ بمفاتيح API ونقاط النهاية في `.env` أو في مخزن أسرار CI؛ ولا تودع الأسرار مطلقًا في المستودع.
- لترجمة الصور، استخدم بيانات اعتماد مزوّد الرؤية المحدد.
- تحقق من حصص المزوّد/وحدود معدلات الطلبات عند تشغيل دفعات ترجمة كبيرة.

## إرشادات طلبات السحب

### قبل الإرسال

1. **اختبر تغييراتك:**
   - شغّل دفاتر الملاحظات المتأثرة كاملةً
   - تحقق من تنفيذ جميع الخلايا دون أخطاء
   - تأكد من ملاءمة المخرجات

2. **تحديثات الوثائق:**
   - حدّث `README.md` عند إضافة مفاهيم جديدة
   - أضف تعليقات في دفاتر الملاحظات لتوضيح الشيفرة المعقدة
   - تأكد من أن خلايا Markdown تشرح الغرض منها

3. **تغييرات الملفات:**
   - تجنب إيداع ملفات `.env` في المستودع (استخدم `.env.example`)
   - لا تودع `venv/` أو مجلدات `__pycache__/` في المستودع
   - احتفظ بمخرجات دفاتر الملاحظات عندما توضح المفاهيم
   - أزل الملفات المؤقتة والنسخ الاحتياطية من دفاتر الملاحظات (`*-backup.ipynb`)

4. **الأسلوب والتنسيق:**
   - اتبع إرشادات الأسلوب والتنسيق
   - شغّل `poetry run black .` و `poetry run ruff check .` للتحقق من مشكلات الأسلوب والتنسيق

5. **أضف/وحدّث الاختبارات ومساعدة CLI:**
   - أضف الاختبارات أو حدّثها عند تغيير السلوك
   - حافظ على اتساق مساعدة CLI مع التغييرات


### رسالة الإيداع واستراتيجية الدمج

نعتمد Squash and Merge افتراضيًا. ينبغي أن تتبع رسالة الإيداع النهائية بعد الدمج المضغوط التنسيق التالي:

```bash
<type>: <description> (#<PR number>)
```

الأنواع المسموح بها:
- `Docs` — تحديثات الوثائق
- `Build` — نظام البناء والاعتماديات والإعدادات/وCI
- `Core` — الوظائف والميزات الأساسية (مثل `src/co_op_translator/core`)

أمثلة:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

ملاحظات:
- غالبًا ما تُضاف بادئة تلقائيًا إلى عناوين طلبات السحب بناءً على التصنيفات؛ تحقق من صحة البادئة المُنشأة.

### تنسيق عنوان طلب السحب

استخدم عناوين واضحة وموجزة. يُفضّل اتباع البنية نفسها لرسالة الإيداع النهائية بعد الدمج المضغوط:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## تصحيح الأخطاء واستكشاف المشكلات وإصلاحها

- المشكلات الشائعة وحلولها: `docs/troubleshooting.md`
- اللغات المدعومة والملاحظات (بما في ذلك الخطوط/والمشكلات المعروفة): `docs/supported-languages.md`
- لمعالجة مشكلات الروابط في دفاتر الملاحظات، أعد تشغيل: `migrate-links -l "all" -y`

## ملاحظات للوكلاء

- يُفضّل استخدام Poetry لضمان بيئات قابلة لإعادة الإنتاج؛ وإلا فاستخدم `requirements.txt`.
- عند تشغيل واجهات سطر الأوامر في CI، مرّر الأسرار المطلوبة عبر متغيرات البيئة أو `.env` الحقن.
- بالنسبة إلى مستخدمي المستودعات متعددة الحزم، يعمل هذا المستودع كحزمة مستقلة؛ ولا حاجة إلى تنسيق بين الحزم الفرعية.

- إرشادات المعماريات المتعددة: أبقِ `linux/arm64` عندما يكون مستخدمو ARM (وApple Silicon/وخوادم ARM) ضمن الفئات المستهدفة؛ وإلا فإن `linux/amd64` فقط مقبول للتبسيط.
- وجّه المستخدمين إلى البدء السريع باستخدام Docker في `README.md` عندما يفضّلون استخدام الحاويات؛ وأدرج نسختَي Bash وPowerShell لاختلافات الاقتباس.
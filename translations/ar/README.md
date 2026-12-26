# مترجم Co-op

حافظ على تحديث وثائق GitHub متعددة اللغات مع تطور مصدرك.

يكتشف Co-op Translator تغييرات محتوى المصدر، ويحدّث الترجمات القديمة، ويحافظ على الروابط والبنية في Markdown ودفاتر Jupyter والصور.

**استخدام وكيل ذكاء اصطناعي?** ثبّت [مهارة Co-op Translator](./docs/agents.md) لترجمة وثائق المستودع، ومزامنة الملفات التي تغيّرت، ومراجعة النتائج. استخدمها عندما تتطلب اللغات المتعددة أو المستندات المرتبطة أو التحديثات المتكررة سير عمل قابلًا للتكرار.

ترجم Markdown والدفاتر باستخدام **Azure OpenAI أو OpenAI أو Anthropic**. تستخدم ترجمة الصور افتراضيًا **GPT-6.1 Terra على Azure OpenAI**. يقرأ النص ويترجمه في طلب واحد، ثم يضعه العارض الحالي على الصورة الأصلية. [اضبط Terra أو اختر Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

عند إعداد بيانات اعتماد Document Intelligence، يُعاد تنفيذ محاولة الصورة واللغة المعنيتين عند ورود استجابة غير صالحة للصورة من Azure OpenAI، باستخدام OCR وترجمة النص كلٌّ على حدة.

> [!WARNING]
> **الترقية من 0.24.x** — عند عدم تحديد موفّر صور، ترسل عمليات الصور الآن الصورة كاملة إلى Azure OpenAI. اضبط نشر Terra قبل الترقية، أو عيّن `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` لاستخدام OCR منفصل. للاحتفاظ مؤقتًا بالموفّر السابق، عيّن `azure_computer_vision` صراحةً. وستقوم Microsoft [بإيقاف Image Analysis 4.0 في 25 سبتمبر 2028](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). ولا تتأثر العمليات التي تقتصر على النص.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![حزمة Python](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![الحاوية: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![الترخيص: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![التنزيلات الشهرية](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[ابدأ](#get-started)** · **[اطّلع على مستودعات حقيقية](#see-co-op-translator-in-real-repositories)** · **[اقرأ الوثائق](https://azure.github.io/co-op-translator/)**

## شاهد النتيجة، ثم جرّبها

شاهد Co-op Translator أثناء استخدامه في **وكلاء الذكاء الاصطناعي للمبتدئين**: القسم نفسه من ملف README باللغتين الإنجليزية والكورية.

| الإنجليزية | الكورية |
| --- | --- |
| [![ملف README بالإنجليزية: بدء الاستخدام](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![ملف README بالكورية: بدء الاستخدام](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[المصدر بالإنجليزية](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [الترجمة الكورية](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[جرّب مثال الترجمة المصغّر](./docs/first-translation.md)**: اعرض معاينة لملفي Markdown دون بيانات اعتماد، ثم ترجمهما، وعدّل المصدر، وافحص فرق الترجمة ونتائج المراجعة.

تحدّث واجهة سطر الأوامر الملفات التي تغيّرت وتتخطى الترجمات التي لم تتغير.

**تعديل الترجمات يدويًا?** عند تغيّر المصدر، تعيد واجهة سطر الأوامر وسير عمل Actions الافتراضيان ترجمة الملف المتأثر بأكمله، وقد يستبدلان صياغتك. راجع كل تحديث قبل الدمج. يتطلب الحفاظ على التعديلات البشرية المقبولة على مستوى كتل Markdown خيارًا [موفّر حالة ترجمة Python API](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

يمكن لتكاملات Python اختيار [نشر Azure منفصل لاستعادة Markdown](./docs/api.md#configure-markdown-recovery-models).

## لماذا Co-op Translator؟

لا تنتهي الترجمة عندما يعيد النموذج نصًا. يجب أن تظل وثائق المستودع مكتملة وسهلة التصفح ومتزامنة بعد كل تغيير في المصدر.

| المشكلة | كيف يساعد Co-op Translator |
| --- | --- |
| محتوى المصدر يتغير باستمرار | تحدد تجزئات المصدر والبيانات الوصفية المحددة لكل لغة الملفات القديمة وتتخطى الترجمات التي لم تتغير. |
| لا تتسع استجابة موثوقة واحدة من النموذج للمستندات الطويلة | يُقسّم Markdown إلى أجزاء قابلة للإدارة، مع إعادة المحاولة وإعادة التقسيم للأقسام التي فشلت. |
| قد تغيّر النماذج بنية Markdown أو وجهات الروابط | تحافظ فحوصات البنية والحماية المعتمدة على المحلّل على عناوين URL في Markdown والرموز البرمجية وبنية Markdown. |
| يجب أن تتبع الروابط شجرة المستودع المترجمة | تُعاد كتابة الروابط النسبية إلى Markdown والدفاتر والصور وملفات README بما يتوافق مع `translations/<lang>/...`. |
| المستودع لا يقتصر على النصوص | يمكن لسير عمل واحد التعامل مع Markdown ودفاتر Jupyter ونصوص الصور ومراجعة المستودع على مستوى المستودع. |

## اطّلع على Co-op Translator في مستودعات حقيقية

استُخدم Co-op Translator في مستودعات تعليمية مفتوحة المصدر من Microsoft تجمع بين الدروس وعينات التعليمات البرمجية والروابط والدفاتر والملفات الداعمة.

| المستودع | الترجمات |
| --- | --- |
| [وكلاء الذكاء الاصطناعي للمبتدئين](https://github.com/microsoft/ai-agents-for-beginners) | [تصفّح الترجمات](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [الذكاء الاصطناعي التوليدي للمبتدئين](https://github.com/microsoft/generative-ai-for-beginners) | [تصفّح الترجمات](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP للمبتدئين](https://github.com/microsoft/mcp-for-beginners) | [تصفّح الترجمات](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>استكشف المزيد من مستودعات Microsoft التعليمية متعددة اللغات</summary>

- [LangChain4j للمبتدئين](https://github.com/microsoft/LangChain4j-for-Beginners)
- [AZD للمبتدئين](https://github.com/microsoft/AZD-for-beginners)
- [Edge AI للمبتدئين](https://github.com/microsoft/edgeai-for-beginners)
- [بناء وكلاء الذكاء الاصطناعي من الصفر إلى الإنتاج](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [مثال MCP Server وPostgreSQL - تحليل مبيعات التجزئة](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [الذكاء الاصطناعي التوليدي للمبتدئين باستخدام .NET](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [الذكاء الاصطناعي التوليدي للمبتدئين باستخدام Java](https://github.com/microsoft/generative-ai-for-beginners-java)
- [تعلّم الآلة للمبتدئين](https://aka.ms/ml-beginners)
- [علم البيانات للمبتدئين](https://aka.ms/datascience-beginners)
- [الذكاء الاصطناعي للمبتدئين](https://aka.ms/ai-beginners)
- [الأمن السيبراني للمبتدئين](https://github.com/microsoft/Security-101)
- [تطوير الويب للمبتدئين](https://aka.ms/webdev-beginners)
- [إنترنت الأشياء للمبتدئين](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## ابدأ

ثبّت Co-op Translator واعرض معاينة للعمل دون إعداد بيانات اعتماد الموفّر:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

اضبط [بيانات اعتماد Azure OpenAI أو OpenAI أو Anthropic](./docs/configuration.md)، ثم شغّل الترجمة والمراجعة الحتمية:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

للتشغيل الأول، ابدأ بـ [اختر سير العمل](./docs/workflows.md). فهو يقارن بين الترجمة المحلية، وأتمتة Python، وGitHub Actions، والحاويات، والتكامل مع الوكلاء أو المحررات.

لمواقع التوثيق ذات مجلد ترجمة مخصص، استخدم
`translate -r docs --translations-dir i18n -l "ko" -md` للكتابة إلى
`docs/i18n/ko/`. راجع [مرجع CLI](./docs/cli.md#common-examples) للاطلاع على قواعد المسارات.

لمجموعات النصوص الأكبر، استخدم `translate -l "ko ja" -md --concurrency 4` لمعالجة ما يصل إلى أربع ترجمات لملف/لغة في آنٍ واحد. القيمة الافتراضية هي واحد. راجع [التزامن النصي](./docs/cli.md#text-concurrency) للاطلاع على النطاق والاستخدام.

هل تريد طلب سحب للترجمة أولًا؟ اتبع [طلب السحب الأول لترجمة README](./docs/github-actions.md#your-first-readme-translation-pr): اختر لغة واحدة، واعرض معاينة للعمل، ثم أنشئ ترجمة README وراجعها قبل الدمج. لا حاجة إلى إعداد خدمة صور.

## آلية العمل

1. **التخطيط:** افحص المستودع، ووحّد رموز اللغات، وحدد محتوى المصدر الجديد أو القديم.
2. **الترجمة:** عالج Markdown وخلايا الدفاتر ونصوص الصور باستخدام الموفّرات المضبوطة. ويمكن لوكلاء مضيف MCP ترجمة أجزاء Markdown والدفاتر.
3. **الحفاظ على البنية:** احمِ التعليمات البرمجية ووجهات عناوين URL، ثم أعد كتابة المسارات النسبية لتناسب شجرة المستودع المترجمة.
4. **التتبع والمراجعة:** احفظ البيانات الوصفية المحددة لكل لغة كي تتمكن عمليات التشغيل اللاحقة من تخطي الملفات التي لم تتغير والإبلاغ عن الترجمات المفقودة أو القديمة أو غير المكتملة بنيويًا.

يظل المحتوى المترجم داخل المستودع، حيث يمكن مراجعته وإدارة إصداراته وتحديثه مع المصدر.

تستخدم ملفات المصدر وخلايا الدفاتر الآن SHA-256. عند الترقية، تؤدي البيانات الوصفية القديمة بتنسيق MD5 إلى اعتبار الترجمات قديمة مرة واحدة. اعرض معاينة للملفات المتأثرة باستخدام `translate -l "ko" -md --dry-run` قبل تشغيل دفعة ترجمة مدفوعة.

تتتبع البيانات الوصفية المحددة لكل لغة حداثة الترجمة؛ اقرأ المزيد حول [إدارة الترجمات بوصفها ملفات برمجية ذات إصدارات](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## اختر واجهتك

| الواجهة | الأنسب لـ | الدليل |
| --- | --- | --- |
| CLI | العمل على المستودع المحلي والبرامج النصية | [مرجع CLI](./docs/cli.md) |
| Python API | التطبيقات والأتمتة المخصصة | [Python API](./docs/api.md) |
| خادم MCP | سير عمل الوكلاء والمحررات، بما في ذلك ترجمة الوكلاء المضيفة لأجزاء Markdown والدفاتر | [خادم MCP](./docs/mcp.md) |
| GitHub Actions | ترجمة المستودعات في CI | [GitHub Actions](./docs/github-actions.md) |
| الحاوية | عمليات CLI المعزولة أو القابلة للتكرار | [تشغيل سريع](#container) |

### الحاوية

تشغيل سريع للحاوية باستخدام Bash أو Zsh:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

تشغيل سريع للحاوية باستخدام PowerShell:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## مُوصى به من Microsoft

- **سلسلة «مستقبل الذكاء الاصطناعي» من Microsoft:** [أطلق العنان للتعاون العالمي باستخدام Co-op Translator: أتمتة ترجمات Markdown والصور باستخدام Azure AI Foundry](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **افتح في Microsoft:** [إتاحة الوصول متعدد اللغات باستخدام Co-op Translator: دراسة حالة عن Phi-3 Cookbook](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [إتقان اللغات المتعددة: تعرّف على Co-op Translator باستخدام Azure](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![افتح في Microsoft: Co-op Translator وPhi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## دراسات حالة وتحليلات هندسية معمّقة

### دراسات الحالة

- [أتمتة ترجمات Markdown والصور باستخدام Co-op Translator: دراسة حالة Phi-3 Cookbook](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [ترجمة مناهج الذكاء الاصطناعي وتعلّم الآلة للمبتدئين في أقل من يوم](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### تحليلات هندسية معمّقة

- [إعادة التفكير في ترجمة الوثائق: التعامل مع الترجمات بوصفها أصولًا برمجية ذات إصدارات](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [إصلاح Markdown المعطوب في الترجمة الآلية: تعزيز متانة مسار إنتاج](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## الوثائق

- [موقع الوثائق](https://azure.github.io/co-op-translator/)
- [اختر سير العمل](./docs/workflows.md)
- [التكوين](./docs/configuration.md)
- [إعداد Azure AI](./docs/azure-ai-setup.md)
- [مرجع CLI](./docs/cli.md)
- [Python API](./docs/api.md)
- [خادم MCP](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [قالب لغات README](./docs/readme-languages-template.md)
- [اللغات المدعومة](./docs/supported-languages.md)
- [استكشاف الأخطاء وإصلاحها](./docs/troubleshooting.md)

### دليل خاص بـ Microsoft

> [!NOTE]
> لمشرفي مستودعات Microsoft «For Beginners» فقط.

- [تحديث قائمة «الدورات الأخرى»](./docs/microsoft-beginners.md)

## اللغات المدعومة والاستنساخ

يدعم Co-op Translator أكثر من 50 رمزًا للغات والإعدادات المحلية. وسّع هذا القسم لاستعراض ملفات README المترجمة والاطلاع على كيفية استنساخ المستودع دون أصول الترجمة.

<details>
<summary>عرض اللغات المدعومة وتعليمات sparse-checkout</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[العربية](./README.md) | [البنغالية](../bn/README.md) | [البلغارية](../bg/README.md) | [البورمية (ميانمار)](../my/README.md) | [الصينية (المبسطة)](../zh-CN/README.md) | [الصينية (التقليدية، هونغ كونغ)](../zh-HK/README.md) | [الصينية (التقليدية، ماكاو)](../zh-MO/README.md) | [الصينية (التقليدية، تايوان)](../zh-TW/README.md) | [الكرواتية](../hr/README.md) | [التشيكية](../cs/README.md) | [الدنماركية](../da/README.md) | [الهولندية](../nl/README.md) | [الإستونية](../et/README.md) | [الفنلندية](../fi/README.md) | [الفرنسية](../fr/README.md) | [الألمانية](../de/README.md) | [اليونانية](../el/README.md) | [العبرية](../he/README.md) | [الهندية](../hi/README.md) | [المجرية](../hu/README.md) | [الإندونيسية](../id/README.md) | [الإيطالية](../it/README.md) | [اليابانية](../ja/README.md) | [الكانادية](../kn/README.md) | [الخميرية](../km/README.md) | [الكورية](../ko/README.md) | [الليتوانية](../lt/README.md) | [الملايوية](../ms/README.md) | [المالايالامية](../ml/README.md) | [الماراثية](../mr/README.md) | [النيبالية](../ne/README.md) | [البيجين النيجيرية](../pcm/README.md) | [النرويجية](../no/README.md) | [الفارسية (الفارسية)](../fa/README.md) | [البولندية](../pl/README.md) | [البرتغالية (البرازيل)](../pt-BR/README.md) | [البرتغالية (البرتغال)](../pt-PT/README.md) | [البنجابية (الغورموخية)](../pa/README.md) | [الرومانية](../ro/README.md) | [الروسية](../ru/README.md) | [الصربية (السيريلية)](../sr/README.md) | [السلوفاكية](../sk/README.md) | [السلوفينية](../sl/README.md) | [الإسبانية](../es/README.md) | [السواحيلية](../sw/README.md) | [السويدية](../sv/README.md) | [التاغالوغية (الفلبينية)](../tl/README.md) | [التاميلية](../ta/README.md) | [التيلوغوية](../te/README.md) | [التايلاندية](../th/README.md) | [التركية](../tr/README.md) | [الأوكرانية](../uk/README.md) | [الأردية](../ur/README.md) | [الفيتنامية](../vi/README.md)

> **أتفضّل الاستنساخ محليًا؟?**
>
> يضم هذا المستودع ترجمات لأكثر من 50 لغة، مما يزيد حجم التنزيل بشكل ملحوظ. لاستنساخه دون الترجمات، استخدم ميزة sparse checkout:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> يوفّر لك هذا كل ما تحتاج إليه لإكمال الدورة التدريبية، مع تنزيل أسرع بكثير.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## المساهمة

هل تتقن لغة ولاحظت مشكلة في الترجمة؟ [قدّم مساهمتك الأولى دون برمجة](./CONTRIBUTING.md#your-first-contribution-no-coding-required) من خلال مشاركة مثال أو مراجعة تصحيح مقترح.

راجع [CONTRIBUTING.md](./CONTRIBUTING.md) للاطلاع على إعداد بيئة التطوير، واصطلاحات البرمجة، وإرشادات طلبات السحب.

[![المساهمون في co-op-translator](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## مدونة قواعد السلوك

اعتمد هذا المشروع [مدونة قواعد السلوك الخاصة بالمصادر المفتوحة من Microsoft](https://opensource.microsoft.com/codeofconduct/).
لمزيد من المعلومات، راجع [الأسئلة الشائعة حول مدونة قواعد السلوك](https://opensource.microsoft.com/codeofconduct/faq/) أو تواصل عبر [opencode@microsoft.com](mailto:opencode@microsoft.com) لطرح أسئلة أو تعليقات إضافية.

## الذكاء الاصطناعي المسؤول

تلتزم Microsoft بمساعدة عملائها على استخدام منتجات الذكاء الاصطناعي الخاصة بها بمسؤولية، ومشاركة ما تعلمته، وبناء شراكات قائمة على الثقة من خلال أدوات مثل ملاحظات الشفافية وتقييمات الأثر. ويمكن العثور على العديد من هذه الموارد في [https://aka.ms/RAI](https://aka.ms/RAI).
يرتكز نهج Microsoft تجاه الذكاء الاصطناعي المسؤول على مبادئ الذكاء الاصطناعي لديها، وهي الإنصاف والموثوقية والسلامة والخصوصية والأمان والشمولية والشفافية والمساءلة.

يمكن لنماذج اللغة الطبيعية والصور والكلام واسعة النطاق — مثل النماذج المستخدمة في هذا المثال — أن تتصرف بطرق قد تكون مجحفة أو غير موثوقة أو مسيئة، مما قد يؤدي إلى أضرار. يُرجى الرجوع إلى [مذكرة الشفافية لخدمة Azure OpenAI](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) للتعرّف على المخاطر والقيود.

النهج الموصى به للتخفيف من هذه المخاطر هو تضمين نظام أمان في بنيتك يمكنه اكتشاف السلوك الضار ومنعه. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) يوفّر طبقة حماية مستقلة قادرة على اكتشاف المحتوى الضار الذي ينشئه المستخدمون أو الذكاء الاصطناعي في التطبيقات والخدمات. يتضمن Azure AI Content Safety واجهات برمجة تطبيقات للنصوص والصور تتيح لك اكتشاف المواد الضارة. كما يتوفر لدينا استوديو تفاعلي لسلامة المحتوى يتيح لك عرض نماذج التعليمات البرمجية الخاصة باكتشاف المحتوى الضار عبر وسائط مختلفة واستكشافها وتجربتها. ترشدك الوثائق التالية [للبدء السريع](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) إلى كيفية إرسال الطلبات إلى الخدمة.

ومن الجوانب الأخرى التي ينبغي أخذها في الحسبان الأداء العام للتطبيق. في التطبيقات متعددة الوسائط ومتعددة النماذج، نعني بالأداء أن يعمل النظام كما تتوقع أنت ومستخدموك، بما في ذلك عدم إنشاء مخرجات ضارة. ومن المهم تقييم أداء تطبيقك ككل باستخدام [مقاييس جودة التوليد والمخاطر والسلامة](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

يمكنك تقييم تطبيق الذكاء الاصطناعي في بيئة التطوير لديك باستخدام [مجموعة أدوات تطوير البرمجيات prompt flow](https://microsoft.github.io/promptflow/index.html). سواء توفرت لديك مجموعة بيانات اختبار أو هدف، تُقاس مخرجات تطبيق الذكاء الاصطناعي التوليدي كمّيًا باستخدام أدوات التقييم المضمنة أو أدوات التقييم المخصصة التي تختارها. للبدء باستخدام مجموعة أدوات تطوير البرامج prompt flow لتقييم نظامك، يمكنك اتباع [دليل البدء السريع](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). بعد تنفيذ عملية تقييم، يمكنك [عرض النتائج بصريًا في Azure AI Studio](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## العلامات التجارية

قد يتضمن هذا المشروع علامات تجارية أو شعارات لمشاريع أو منتجات أو خدمات. ويخضع الاستخدام المصرح به لعلامات Microsoft التجارية
أو شعاراتها إلى
[إرشادات العلامات التجارية والهوية التجارية لـ Microsoft](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
يجب ألا يؤدي استخدام علامات Microsoft التجارية أو شعاراتها في الإصدارات المعدّلة من هذا المشروع إلى حدوث التباس أو الإيحاء برعاية Microsoft.
يخضع أي استخدام لعلامات تجارية أو شعارات تابعة لجهات خارجية لسياسات تلك الجهات.

## الحصول على المساعدة

لمعالجة مشكلات المشروع، افتح [بلاغًا على GitHub](https://github.com/Azure/co-op-translator/issues). ولطرح أسئلة حول إنشاء تطبيقات الذكاء الاصطناعي، استخدم قنوات مجتمع Microsoft Foundry:

[![Discord الخاص بـ Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![منتدى مطوري Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)
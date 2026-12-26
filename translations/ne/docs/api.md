# Python API

स्थिर सार्वजनिक Python API यहाँबाट निर्यात गरिएको छ `co_op_translator.api`। अधिकांश एकीकरणमा यीमध्ये एउटा कार्यप्रवाह प्रयोग गरिन्छ:

| परिदृश्य | यो कहिले प्रयोग गर्ने | मुख्य API हरू |
| --- | --- | --- |
| व्यक्तिगत फाइल वा कागजात अनुवाद गर्नुहोस् | तपाईंको एप्लिकेसनले स्रोत सामग्री पढ्छ, अनुवादका लागि Co-op Translator लाई कल गर्छ र नतिजा कहाँ बचत गर्ने भन्ने निर्णय गर्छ। | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| होस्ट-एजेन्ट अनुवादका लागि सामग्री तयार गर्नुहोस् | तपाईंको MCP होस्ट वा एप्लिकेसन मोडेलले खण्डहरू अनुवाद गर्नेछ, जबकि Co-op Translator ले खण्डीकरण र पुनर्निर्माण सम्हाल्नेछ। | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| पूरै रिपोजिटरी अनुवाद गर्नुहोस् | तपाईं Python API ले CLI जस्तै व्यवहार गरोस् र फाइल खोजी, आउटपुट पथ, मेटाडेटा, सफाइ तथा लेखन सम्हालोस् भन्ने चाहनुहुन्छ। | `run_translation` |

तल्लो तहका अधिकांश मोड्युलहरू `core`, `config`, `review`र `utils` यी API प्रवेशबिन्दुहरूले प्रयोग गर्ने कार्यान्वयनका आन्तरिक विवरण हुन्।

MCP क्लाइन्टहरूले उही सार्वजनिक API यसमार्फत प्रयोग गर्छन् [MCP Server](mcp.md)। Python लाई सिधै कल गर्दा यो पृष्ठ प्रयोग गर्नुहोस्, र Co-op Translator लाई एजेन्ट वा सम्पादकमा उपलब्ध गराउँदा MCP मार्गदर्शिका प्रयोग गर्नुहोस्। CLI, Python API र MCP मध्ये कुन रोज्ने भन्ने निर्णय गर्दै हुनुहुन्छ भने, यहाँबाट सुरु गर्नुहोस् [आफ्नो कार्यप्रवाह छान्नुहोस्](workflows.md).

## API प्रयोगको पहिलो चरण

Python कोडबाट Co-op Translator कल गर्दै हुनुहुन्छ भने यहाँबाट सुरु गर्नुहोस्:

1. यहाँ वर्णन गरिएअनुसार LLM प्रदायक कन्फिगर गर्नुहोस् [कन्फिगरेसन](configuration.md); होस्ट-एजेन्ट अनुवादका लागि Markdown वा नोटबुक खण्डहरू मात्र तयार पार्दै हुनुहुन्छ भने यो आवश्यक छैन।
2. तपाईंको एप्लिकेसनले फाइलको I/O सम्हाल्छ कि भन्ने निर्णय गर्नुहोस्।
3. तपाईंको एप्लिकेसनले व्यक्तिगत फाइलहरू पढ्ने र लेख्ने हो भने सामग्री API हरू प्रयोग गर्नुहोस्।
4. प्रयोग गर्नुहोस् `run_translation` जब Co-op Translator ले CLI जस्तै रिपोजिटरी प्रशोधन गर्नुपर्छ।
5. प्रयोग गर्नुहोस् `run_review` स्वचालनमा निश्चित जाँचहरू आवश्यक भएमा अनुवादपछि।

| लक्ष्य | सुरु गर्नुपर्ने API |
| --- | --- |
| एउटा Markdown स्ट्रिङ वा फाइल अनुवाद गर्नुहोस् | `translate_markdown_content` |
| एउटा नोटबुक पेलोड अनुवाद गर्नुहोस् | `translate_notebook_content` |
| एउटा छवि अनुवाद गर्नुहोस् | `translate_image_content` |
| होस्ट एजेन्टलाई Markdown वा नोटबुकका खण्डहरू अनुवाद गर्न दिनुहोस् | `start_markdown_agent_translation` वा `start_notebook_agent_translation` |
| आउटपुट पथ छानेपछि अनुवादित लिङ्कहरू पुनर्लेखन गर्नुहोस् | `rewrite_markdown_paths` वा `rewrite_notebook_paths` |
| पूरै रिपोजिटरी अनुवाद गर्नुहोस् | `run_translation` |
| अनुवादित आउटपुट समीक्षा गर्नुहोस् | `run_review` |

## परिदृश्य १: व्यक्तिगत फाइल वा कागजात अनुवाद गर्नुहोस्

तपाईंसँग पहिले नै फाइल, सम्पादक बफर, नोटबुक पेलोड, MCP अनुरोध वा आफू अनुकूल पाइपलाइन इनपुट हुँदा यो कार्यप्रवाह प्रयोग गर्नुहोस्। तपाईंको कोडले फाइलको I/O सम्हाल्छ:

1. स्रोत सामग्री पढ्नुहोस्।
2. सामग्री अनुवाद API कल गर्नुहोस्।
3. अनुवादित सामग्रीलाई परियोजना अनुवाद फोल्डरमा लेखिने भए वैकल्पिक रूपमा पथ पुनर्लेखन API कल गर्नुहोस्।
4. तपाईंको एप्लिकेसनबाट नतिजा बचत गर्नुहोस् वा फर्काउनुहोस्।

सामग्री अनुवाद API हरूले परियोजना खोजी गर्दैनन्, मेटाडेटा लेख्दैनन्, अस्वीकरण थप्दैनन् र लिङ्कहरू स्वतः पुनर्लेखन गर्दैनन्।

### Markdown फाइल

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

अनुवादित Markdown Co-op Translator परियोजना संरचनाभित्र रहने छैन भने `rewrite_markdown_paths` छोडेर अनुवादित स्ट्रिङ सिधै बचत गर्नुहोस्।

### नोटबुक फाइल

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

`translate_notebook_content` ले Markdown सेलहरू अनुवाद गर्छ र गैर-Markdown सेलहरू जस्ताको तस्तै राख्छ। पथ पुनर्लेखन Markdown सेलहरूमा मात्र लागू हुन्छ।

### छवि फाइल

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

`translate_image_content` स्रोत छवि पढ्छ र रेन्डर गरिएको `PIL.Image.Image`फर्काउँछ। यसले अनुवादित छवि मेटाडेटा लेख्दैन।

## परिदृश्य २: पूरै रिपोजिटरी अनुवाद गर्नुहोस्

Python API ले `translate` CLI `run_translation` जस्तै व्यवहार गरोस् भन्ने चाहनुहुन्छ भने यो कार्यप्रवाह प्रयोग गर्नुहोस्। यसले समर्थित फाइलहरू खोज्छ, छानिएका सामग्री प्रकारहरू अनुवाद गर्छ, पथहरू पुनर्लेखन गर्छ, आउटपुट फाइलहरू लेख्छ, मेटाडेटा अद्यावधिक गर्छ र सफाइजस्ता अनुवाद मर्मत कार्यहरू गर्छ।

`run_translation` परियोजना संयोजनका लागि सिफारिस गरिएको प्रवेशबिन्दु हो। `translate_project` उही व्यवहारसहित अनुकूलता उपनामका रूपमा निर्यात गरिएको छ।

हालको रिपोजिटरीका Markdown फाइलहरू कोरियन र जापानीमा अनुवाद गर्नुहोस्:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

विशिष्ट परियोजना मूलबाट नोटबुकहरू मात्र अनुवाद गर्नुहोस्:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

फाइलहरू नलेखी अनुवादको परिमाण पूर्वावलोकन गर्नुहोस्:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

एजेन्ट सञ्चालनका लागि स्पष्ट स्रोत, आउटपुट, खोजी र सन्दर्भ सेटिङहरू प्रयोग गर्नुहोस्:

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

`source` र `output` यी `root_dir` का उपनाम हुन् `translations_dir`.
साझा पथ समाधानकर्ताले स्रोतभित्र रहेको आउटपुट डाइरेक्टरीलाई स्वतः हटाउँछ।
सन्दर्भ स्ट्रिङ वा UTF-8 सन्दर्भ फाइल अनिवार्य सिन्ट्याक्स-संरक्षण नियमहरू पछि
र स्रोत सामग्री अघि राखिन्छ।

प्रत्येक अनुवाद चरणभित्र टेक्स्ट फाइलहरू एकैसाथ अनुवाद गर्नुहोस्:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` धनात्मक पूर्णाङ्क हुनुपर्छ र पूर्वनिर्धारित मान `1`हो। यसले सक्रिय
फाइल/र भाषा कार्यहरूको सीमा निर्धारण गर्छ; यसमा पुराना अनुवादहरू र README-मात्र भाषाहरू पनि पर्छन्।
छविहरूको विद्यमान समवर्ती प्रक्रिया जस्ताको तस्तै रहन्छ, र मूलहरू तथा समूहहरू अझै पनि
क्रमिक रूपमा चल्छन्। तपाईंको प्रदायकको कोटाअनुसार उपयुक्त सीमा छान्नुहोस्; यो
प्रति मिनेट अनुरोधको दर सीमित गर्ने उपकरण होइन। कार्यहरू क्रमबाहिर पूरा भए पनि नतिजाहरू
फाइल/र भाषा जोडीसँग सम्बन्धित रहन्छन्।

एकीकरणका लागि संरचित प्रगति घटनाहरू अभिलेख गर्नुहोस्:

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

घटनाहरूले संस्करणयुक्त स्किमाको प्रयोग गर्छन् `co-op.translation.event.v1`। एकीकरणहरूले
र `type` जस्ता स्थिर फिल्डहरूमा भर पर्नुपर्छ `stage_key`मानिसले देख्ने
कन्सोल पाठ वा `stage_label`मा होइन। प्रत्येक घटनामा `schema`, `type`,
`run_id`र `timestamp`हुन्छ; प्रकारअनुसारका फिल्डहरूमा फाइल र भाषा,
पुनःप्रयास खण्ड र प्रयास संख्या, चरणको प्रगति, अनुमान तथा अन्तिम अनुवादित र
असफल गणनाहरू समावेश हुन्छन्। घटनाहरूमा प्रदायकका प्रमाणिकरण विवरण, प्रम्प्ट वा
अनुवादित कागजातको सामग्री हुँदैन।

जब `plan_json_path` सेट गरिएको हुन्छ, योजनाले
`co-op.translation.plan.v1`प्रयोग गर्छ। यसले समाधान गरिएका पथहरू, समावेश तथा बहिष्करणका
ढाँचाहरू, भाषाहरू, नयाँ/पुराना/हालका फाइल-भाषा जोडीहरू, अनुमान र
प्रदायक पहुँच आवश्यक छ कि छैन भन्ने कुरा अभिलेख गर्छ। बहु-मूल योजनामा `plans`
प्रत्येक मूलका अभिलेखहरूको एरे हुन्छ।

एउटै कलमा धेरै सामग्री मूलहरू अनुवाद गर्नुहोस्:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

स्पष्ट आउटपुट समूहहरूमा अनुवाद लेख्नुहोस्:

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

प्रत्येक भाषामा नेस्ट गरिएको उपडाइरेक्टरी चाहिने हो भने प्रति-भाषा प्लेसहोल्डर प्रयोग गर्नुहोस्:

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

यदि यीमध्ये कुनै पनि `markdown`, `notebook`, वा `images` सेट गरिएको छैन भने API ले सबै समर्थित प्रकारहरू—Markdown, नोटबुक र छविहरू—अनुवाद गर्छ।

<a id="configure-markdown-recovery-models"></a>

**Markdown पुनःप्राप्ति मोडेलहरू कन्फिगर गर्नुहोस्**

Python अनुवाद सञ्चालनका लागि प्राथमिक र पुनःप्राप्ति मोडेल छान्न, पहिलो कन्फिगर गरिएको Azure OpenAI स्रोतका डिप्लोयमेन्ट नामहरू दिनुहोस्।
।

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

प्राथमिक डिप्लोयमेन्टले खण्डको आउटपुट जाँच दुई पटक असफल गरेमा Co-op
Translator ले त्यस खण्डका लागि पुनःप्राप्ति डिप्लोयमेन्ट एक पटक प्रयोग गर्छ। अनुवादकले
खण्डको सुरुआती भाग प्रमाणित गरिसकेको छ भने, उसले बाँकी रहेको भाग मात्र पठाउँछ। बजेट
यस सञ्चालनका सबै फाइल र समूहमा लागू हुन्छ। धेरै भाषा
अनुरोध गरिएमा, कुनै अतिरिक्त कल भए अनुरोधको
क्रमअनुसार बाँडिन्छ। भाषाको सङ्ख्या बजेटभन्दा बढी भएमा पनि प्रत्येक भाषाले एक कल
प्रयोग गर्न सक्छ, यदि सञ्चालनको बजेट बाँकी छ भने।

लिङ्क वा कोडको स्थान जाँच असफल भएमा, पुनःप्रयासले सम्पादनयोग्य
टेक्स्ट खण्डहरू अनुवाद गर्छ, तिनलाई मूल Markdown मा पुनःजोड्छ र नतिजा जाँच्छ।
स्पष्ट Markdown मोडेल रुटिङ हुँदा, जाँचले प्रत्येक पङ्क्तिमा सुरक्षित लिङ्क र
कोड मार्करहरूको मूल क्रम कायम राख्छ र ती मार्करबाहिर थपिएको
Markdown कोड अस्वीकार गर्छ।

### अनुवाद अवस्था प्रदायकमार्फत स्वीकृत मानवीय सम्पादनहरू सुरक्षित राख्नुहोस्

पूर्वनिर्धारित रूपमा, Co-op Translator फाइल-स्तरबाट काम पुनःसुरु गर्छ। स्रोत ह्यास
मिल्ने गरी पूरा भएका फाइलहरू छोडिन्छन् र असफल फाइलहरू अर्को सञ्चालनमा पुनः प्रयास गरिन्छ।
Markdown स्रोत पुरानो भएमा, अनुवादित फाइल पूरै फेरि तयार गरिन्छ।
अभिलेखित खण्ड-स्तरको पुनःसुरु अवस्था हाल उपलब्ध छैन। होस्ट गरिएको
एकीकरणले वैकल्पिक रूपमा एउटा `TranslationStateProvider` दिन सक्छ, जसले परिवर्तन नभएका स्रोत खण्डहरूमा भएका मानवीय
सम्पादनहरू सुरक्षित राख्छ।

प्रदायकले अन्तिम स्वीकृत स्रोत/र लक्षित जोडी उपलब्ध गराउँछ र प्रत्येक नयाँ
उम्मेदवार अभिलेख गर्छ। स्वीकृति एकीकरणकै जिम्मेवारी हो—उदाहरणका लागि,
अनुवाद पुल अनुरोध मर्ज भएपछि:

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

मान्य स्वीकृत आधाररेखा भएका Markdown फाइलहरूका लागि, Co-op Translator ले
शीर्ष-स्तरका Markdown खण्डहरू मिलाउँछ। अपरिवर्तित स्रोत खण्डहरूका हालका अनुवादित
खण्डहरू पुनःप्रयोग हुन्छन्, मानिसहरूले गरेका सम्पादनसहित; परिवर्तन भएका वा थपिएका स्रोत खण्डहरू
अनुवादका लागि पठाइन्छन्; मेटाइएका स्रोत खण्डहरू हटाइन्छन्। मिलान अस्पष्ट भएमा,
लक्षित संरचना परिवर्तन भएमा, खण्ड अनुवाद अमान्य भएमा वा आधाररेखा
उपलब्ध नभएमा, Co-op Translator सुरक्षित रूपमा विद्यमान पूरै-फाइल
अनुवाद प्रक्रियामा फर्कन्छ।

यो API ले कागजात अनुवाद अवस्था भण्डारण गर्छ, कागजातहरूबीच प्रयोग हुने वाक्यांश वा
खण्ड अनुवाद स्मृति होइन। हाल यो Markdown परियोजना
अनुवादमा लागू हुन्छ। नोटबुक र छविको व्यवहार परिवर्तन हुँदैन। `update=True`
दिँदा अझै पनि पूरै पुनःनिर्माण अनुरोध गरिन्छ।

यदि एक वा बढी फाइलहरू अनुवाद गर्न सकिएन भने, `run_translation` परियोजना कार्यप्रवाह सकिएपछि
`PartialTranslationError` बजाय
उठाउँछ। यसको `translated`, `failed`,
र `errors` फिल्डहरूले आंशिक नतिजा वर्णन गर्छन्। एकीकरणहरूले असफल फाइलहरूका लागि
अघिल्लो स्वीकृत अनुवाद अवस्था कायम राख्नुपर्छ।

## अनुवादित आउटपुट समीक्षा गर्नुहोस्

`run_review` LLM वा Vision प्रमाणिकरण विवरणबिना निश्चित अनुवाद जाँचहरू चलाउँछ।

!!! सूचना "Beta"
    `run_review` बिटा अवस्थामा रहेको निश्चित समीक्षा API हो। यसले मोडेल प्रदायकहरूलाई कल गर्दैन वा फाइलहरू लेख्दैन, तर जाँच र समस्या स्किमा परिवर्तन हुन सक्छन्।

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

README-मात्र अनुवादपछि, समीक्षाका लागि उही दायरा प्रयोग गर्नुहोस्:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` प्रत्येक कन्फिगर गरिएको स्रोत मूलभित्रका `README.md` मात्र समीक्षा गर्छ,
आफू अनुकूल `groups` र आउटपुट डाइरेक्टरीसहित। अन्य कागजात र भित्रका
README हरू समावेश हुँदैनन्। स्रोत README नभएमा `ValueError`उठ्छ;
अनुवाद जाँच असफल भएमा `RuntimeError`.

आधार रेफसँग तुलना गर्दा परिवर्तन भएका फाइलहरू मात्र समीक्षा गर्नुहोस् र GitHub-flavored आउटपुट छाप्नुहोस्:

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

## प्रतिलिपि गरेर टाँस्न मिल्ने API उदाहरणहरू

फाइलमा नलेखी Markdown सामग्री अनुवाद गर्नुहोस्:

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

Markdown अनुवादले पाठ मोडेलमा पठाउनुअघि फेन्स गरिएका, इन्डेन्ट गरिएका र इनलाइन कोड, HTTP(S) URL हरू,
GitHub फ्र्याग्मेन्ट गन्तव्यहरू, Markdown लिङ्क र छवि गन्तव्यहरू तथा
`href`/`src` HTML एट्रिब्युटहरू सुरक्षित राख्छ। देखिने लिङ्क
लेबल, HTML पाठ र वरपरको गद्य अनुवादयोग्य रहन्छन्। वातावरण
चरका नाम, शेल आदेश, फाइल पथ र प्रोग्रामिङ पहिचानकर्ताहरूलाई कोड
स्प्यानमा राख्नुहोस्, वा `context` वा
`context_file`.

मार्फत संरक्षणसम्बन्धी स्पष्ट निर्देशन दिनुहोस्।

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

Markdown लिङ्कहरू अनुवाद गर्नुहोस् र पुनर्लेखन गर्नुहोस्:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

Python बाट रिपोजिटरी अनुवाद गर्नुहोस्:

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

धेरै मूलहरू अनुवाद गर्नुहोस्:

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

## शब्दावलीका पदहरू सुरक्षित राख्नुहोस्:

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

::: co_op_translatorसार्वजनिक प्रवेशबिन्दुहरूtranslate_markdown_content

::: co_op_translator.api.translate_notebook_content

::: co_op_translator.api.translate_image_content

::: co_op_translator.api.start_markdown_agent_translation

::: co_op_translator.api.finish_markdown_agent_translation

::: co_op_translator.api.start_notebook_agent_translation

::: co_op_translator.api.finish_notebook_agent_translation

::: co_op_translator.api.rewrite_markdown_paths

::: co_op_translator.api.rewrite_notebook_paths

::: co_op_translator.api.

::: co_op_translator.api.

::: co_op_translator.api.

::: co_op_translator.api.

::: co_op_translator.api.

::: co_op_translator.api.

::: co_op_translator.api.run_translation

::: co_op_translator.api.translate_project

::: co_op_translator.api.run_review

## सामग्री अनुवाद API हरू

सामग्री अनुवाद API हरू ती एकीकरणहरूका लागि हुन् जससँग पहिले नै सम्पादक एक्सटेन्सन, MCP उपकरण, नोटबुक प्रोसेसर वा आफू अनुकूल पाइपलाइनजस्ता स्मृतिमा रहेको सामग्री हुन्छ।

| प्रकार्य | इनपुट | आउटपुट | फाइल I/O | टिप्पणीहरू |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | होइन | एसिन्क्रोनस। Markdown सामग्री मात्र अनुवाद गर्छ। यसले लिङ्क पुनर्लेखन, मेटाडेटा लेखन वा अस्वीकरण थप्ने काम गर्दैन। |
| `translate_notebook_content` | Notebook JSON `str` वा `dict` | Notebook JSON `str` | होइन | एसिन्क्रोनस। Markdown सेलहरू अनुवाद गर्छ र गैर-Markdown सेलहरू जस्ताको तस्तै राख्छ। यसले लिङ्क पुनर्लेखन, मेटाडेटा लेखन वा अस्वीकरण थप्ने काम गर्दैन। |
| `translate_image_content` | छवि पथ | `PIL.Image.Image` | स्रोत छवि मात्र पढ्छ | सिङ्क्रोनस। छविबाट पाठ निकालेर अनुवाद गर्छ, त्यसपछि रेन्डर गरिएको छवि फर्काउँछ। यसले अनुवाद गरिएको छविको मेटाडेटा बचत गर्दैन। |

`translate_markdown_content` र `translate_notebook_content` वैकल्पिक `source_path` आफ्ना विकल्पहरूमार्फत स्वीकार्छन्। पथ अनुवादकलाई सन्दर्भका रूपमा दिइन्छ; अनुवादपछि परियोजना-विशेष पथ पुनर्लेखन गर्ने जिम्मेवारी कलरहरूको हुन्छ।

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

उही विकल्पहरू डिक्शनरीका रूपमा पनि दिन सकिन्छ:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## एजेन्ट-सहायित अनुवाद API हरू

एजेन्ट-सहायित API हरूले Co-op Translator बाट कन्फिगर गरिएको LLM प्रदायकलाई कल गर्दैनन्। तिनले होस्ट एजेन्टले अनुवाद गर्नका लागि Markdown वा नोटबुकका खण्डहरू तयार गर्छन्, त्यसपछि अनुवाद गरिएका खण्डहरूबाट अन्तिम सामग्री पुनर्निर्माण गर्छन्।

| कार्य | उद्देश्य |
| --- | --- |
| `start_markdown_agent_translation` | खण्डहरू, प्रॉम्प्टहरू र पुनर्निर्माण अवस्था समावेश भएको स्वयंपूर्ण Markdown कार्य फर्काउँछ। |
| `finish_markdown_agent_translation` | कार्य र होस्ट एजेन्टले अनुवाद गरेका खण्डहरूबाट Markdown पुनर्निर्माण गर्छ। |
| `start_notebook_agent_translation` | होस्ट एजेन्टबाट अनुवाद गर्न Markdown-सेलका खण्डहरू भएको नोटबुक कार्य फर्काउँछ। |
| `finish_notebook_agent_translation` | कोड सेलहरू, आउटपुटहरू र मेटाडेटा जस्ताको तस्तै राख्दै नोटबुक JSON पुनर्निर्माण गर्छ। |

यो कार्यप्रवाह मुख्यतः MCP होस्टहरूका लागि हो। Co-op Translator ले प्रदायकका कलहरू व्यवस्थापन गर्ने गरी उत्पादन रिपोजिटरी अनुवाद गर्नुपरेमा, प्रयोग गर्नुहोस् `translate_markdown_content`, `translate_notebook_content`, वा `run_translation`.

## पथ पुनर्लेखन API हरू

पथ पुनर्लेखन API हरूले कुनै अनुवाद गर्दैनन्। कलरहरूलाई स्रोत पथ, अनुवादित लक्ष्य पथ र परियोजनाको संरचना थाहा भएपछि तिनले लिङ्कहरू र फ्रन्टम्याटरका पथहरू अद्यावधिक गर्छन्।

| कार्य | दायरा | टिप्पणीहरू |
| --- | --- | --- |
| `rewrite_markdown_paths` | Markdown मुख्य भाग र फ्रन्टम्याटर | अनुवादित लक्ष्यका लागि Markdown लिङ्कहरू र समर्थित फ्रन्टम्याटर पथ-फिल्डहरू पुनर्लेखन गर्छ। |
| `rewrite_notebook_paths` | नोटबुक JSON का Markdown सेलहरू | प्रत्येक Markdown सेलमा Markdown पथ पुनर्लेखन लागू गर्छ र गैर-Markdown सेलहरू अपरिवर्तित राख्छ। |

यो `policy` आर्गुमेन्टमा यी फिल्डहरू भएको डिक्शनरी हुन सक्छ:

| फिल्ड | आवश्यक | उद्देश्य |
| --- | --- | --- |
| `language_code` | हो | लक्ष्य भाषाको कोड, जस्तै `"ko"` वा `"pt-BR"`. |
| `root_dir` | होइन | स्रोत परियोजनाको मूल डाइरेक्टरी। पूर्वनिर्धारित मान `"."`. |
| `translations_dir` | होइन | पाठ अनुवादको आउटपुट डाइरेक्टरी। पूर्वनिर्धारित मान `translations` अन्तर्गतको `root_dir`. |
| `translated_images_dir` | होइन | अनुवादित छविको आउटपुट डाइरेक्टरी। पूर्वनिर्धारित मान `translated_images` अन्तर्गतको `root_dir`. |
| `translation_types` | होइन | सक्रिय गरिएका अनुवाद प्रकारहरू। पूर्वनिर्धारित रूपमा Markdown, नोटबुकहरू र छविहरू। |
| `lang_subdir` | होइन | प्रत्येक भाषा फोल्डरभित्रको वैकल्पिक उपडाइरेक्टरी। |

## परियोजना अनुवादका प्यारामिटरहरू

| प्यारामिटर | प्रकार | पूर्वनिर्धारित | उद्देश्य |
| --- | --- | --- | --- |
| `language_codes` | `str` | आवश्यक | स्पेसले छुट्याइएका लक्ष्य भाषाका कोडहरू, जस्तै `"ko ja fr"`, वा `"all"`। उपनाम कोडहरूलाई मानक BCP 47 मानहरूमा सामान्यीकृत गरिन्छ। |
| `root_dir` | `str` | `"."` | एउटै अनुवाद लक्ष्यका लागि परियोजनाको मूल डाइरेक्टरी। यदि `root_dirs` वा `groups` दिइएको छ भने यसलाई बेवास्ता गरिन्छ। |
| `source` | `str \| Path \| None` | `None` | एउटै अनुवाद लक्ष्यका लागि `root_dir` को उपनाम। |
| `update` | `bool` | `False` | चयन गरिएका भाषाका विद्यमान अनुवादहरू मेटाएर फेरि बनाउनुहोस्। |
| `images` | `bool` | `False` | अनुवादमा छवि पनि समावेश गर्नुहोस्; यसको लागि [कन्फिगर गरिएको प्रदायक](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Markdown अनुवाद समावेश गर्नुहोस्। |
| `notebook` | `bool` | `False` | Jupyter नोटबुक अनुवाद समावेश गर्नुहोस्। |
| `debug` | `bool` | `False` | डिबग लगिङ सक्षम गर्नुहोस्। |
| `save_logs` | `bool` | `False` | DEBUG-स्तरका लग फाइलहरू मूल `logs/` डाइरेक्टरीअन्तर्गत बचत गर्नुहोस्। |
| `yes` | `bool` | `True` | प्रोग्रामेटिक र CI प्रयोगका लागि प्रम्प्टहरूमा स्वतः सहमति दिनुहोस्। |
| `add_disclaimer` | `bool` | `False` | अनुवाद गरिएका Markdown र नोटबुकहरूमा मेसिन अनुवादसम्बन्धी अस्वीकरणहरू थप्नुहोस्। |
| `translations_dir` | `str \| None` | `None` | पाठ अनुवादको आफूले तोकेको आउटपुट डाइरेक्टरी। सापेक्ष पथहरू प्रत्येक मूल डाइरेक्टरीअनुसार निर्धारण हुन्छन्। |
| `output` | `str \| Path \| None` | `None` | को उपनाम `translations_dir`. |
| `image_dir` | `str \| None` | `None` | अनुवादित छविका लागि आफूले तोकेको आउटपुट डाइरेक्टरी। सापेक्ष पथहरू प्रत्येक मूल डाइरेक्टरीअनुसार निर्धारण हुन्छन्। |
| `root_dirs` | `Iterable[str] \| None` | `None` | एउटै आउटपुट सेटिङ साझा गर्ने धेरै मूल डाइरेक्टरीहरू। |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | स्पष्ट `(root_dir, translations_dir)` जोडीहरू। यसलाई प्राथमिकता दिइन्छ `root_dirs`. |
| `repo_url` | `str \| None` | `None` | README भाषाको तालिकासम्बन्धी निर्देशन रेन्डर गर्दा प्रयोग हुने रिपोजिटरी URL। |
| `glossaries` | `Iterable[str] \| None` | `None` | अनुवादको क्रममा जस्ताको तस्तै राख्नुपर्ने शब्दावलीका पदहरू। दोहोरिएका र खाली पदहरू सामान्यीकृत गरिन्छन्। |
| `dry_run` | `bool` | `False` | फाइल नलेखी अनुवादको परिमाण अनुमान गर्नुहोस् र स्थानान्तरणको व्यवहार पूर्वावलोकन गर्नुहोस्। |
| `concurrency` | `int` | `1` | प्रत्येक चरणभित्र एकैपटक हुने अधिकतम पाठ फाइल/भाषा अनुवादहरू। यो सकारात्मक पूर्णाङ्क हुनुपर्छ; यसले छवि समवर्तीपन परिवर्तन गर्दैन। |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Markdown खण्डको पुनःप्राप्तिका लागि वैकल्पिक Azure deployment नामहरू र सबै रनमा लागू हुने बजेट। |
| `include` | `Iterable[str] \| None` | `None` | दिइएको कुनै पनि glob सँग मेल खाने स्रोत पथहरू समावेश गर्नुहोस्। |
| `exclude` | `Iterable[str] \| None` | `None` | दिइएको कुनै पनि glob सँग मेल खाने स्रोत पथहरू हटाउनुहोस्। समाधान गरिएको आउटपुट ट्री स्रोतभित्र नेस्ट गरिएको भए सधैँ हटाइन्छ। |
| `context` | `str \| None` | `None` | अनिवार्य सिन्ट्याक्स नियमपछि लागू गरिने शब्दावली र शैलीसम्बन्धी निर्देशन। |
| `context_file` | `str \| Path \| None` | `None` | अनुवाद सन्दर्भ भएको UTF-8 फाइल। यदि `context` पनि सेट गरिएको छ भने, फाइलको सामग्री त्यसपछि थपिन्छ। |
| `progress_callback` | `Callable \| None` | `None` | प्राप्त गर्छ `co-op.translation.event.v1` अव्जेक्टहरू। |
| `json_events_path` | `str \| Path \| None` | `None` | प्रगति इभेन्टहरू NDJSON का रूपमा लेख्छ। ड्राइ रनमा निष्क्रिय हुन्छ। |
| `plan_json_path` | `str \| Path \| None` | `None` | एउटा `co-op.translation.plan.v1` योजना लेख्छ, ड्राइ रनमा समेत। |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | क्रमिक Markdown अद्यावधिकका लागि वैकल्पिक स्वीकृत आधाररेखा र उम्मेदवार स्थायित्व एडाप्टर। यसलाई नदिँदा विद्यमान पूर्ण-फाइल व्यवहार कायम रहन्छ। |

## समीक्षा प्यारामिटरहरू

`run_review` जानाजानी सम्भव भएसम्म `run_translation` सिग्नेचरकै ढाँचामा राखिएको छ, ताकि स्वचालनले न्यूनतम शाखीकरणसहित अनुवाद र समीक्षा कार्यप्रवाहबीच परिवर्तन गर्न सकोस्।

| प्यारामिटर | प्रकार | पूर्वनिर्धारित | उद्देश्य |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | समीक्षा गर्नुपर्ने लक्ष्य भाषा फोल्डरहरू। स्पेसले छुट्याइएका स्ट्रिङ र इटरेबलहरू स्वीकार गरिन्छन्। `"all"` ले फेला परेका सबै अनुवाद भाषाहरूको समीक्षा गर्छ। |
| `root_dir` | `str` | `"."` | एउटै समीक्षा लक्ष्यका लागि परियोजनाको मूल डाइरेक्टरी। यदि `root_dirs` वा `groups` दिइएको छ भने यसलाई बेवास्ता गरिन्छ। |
| `markdown` | `bool` | `False` | Markdown र MDX स्रोत फाइलहरू समावेश गर्नुहोस्। |
| `notebook` | `bool` | `False` | Jupyter नोटबुक स्रोत फाइलहरू समावेश गर्नुहोस्। |
| `images` | `bool` | `False` | अनुवाद विकल्पसँग समानता कायम राख्नका लागि मात्र आरक्षित। Markdown बाट छवितर्फ जाने लिङ्क सन्दर्भहरू जाँचिन्छन्। |
| `translations_dir` | `str \| None` | `None` | पाठ अनुवादको आफूले तोकेको आउटपुट डाइरेक्टरी। सापेक्ष पथहरू प्रत्येक मूल डाइरेक्टरीअनुसार निर्धारण हुन्छन्। |
| `include` | `Iterable[str] \| None` | `None` | दिइएको कुनै पनि glob सँग मेल खाने स्रोत पथहरू समावेश गर्नुहोस्। |
| `exclude` | `Iterable[str] \| None` | `None` | दिइएको कुनै पनि glob सँग मेल खाने स्रोत पथहरू हटाउनुहोस्। नेस्ट गरिएको आउटपुट ट्री स्वतः हटाइन्छ। |
| `root_dirs` | `Iterable[str] \| None` | `None` | एउटै आउटपुट सेटिङ साझा गर्ने धेरै मूल डाइरेक्टरीहरू। |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | स्पष्ट `(root_dir, translations_dir)` जोडीहरू। यसलाई प्राथमिकता दिइन्छ `root_dirs`. |
| `changed_from` | `str \| None` | `None` | समीक्षालाई परिवर्तन भएका स्रोत फाइलहरूमा सीमित गर्न प्रयोग हुने Git ref। |
| `readme_only` | `bool` | `False` | मात्र समीक्षा गर्नुहोस् `README.md` प्रत्येक स्रोत मूल डाइरेक्टरीअन्तर्गत। स्रोत README नभएमा `ValueError`. |
| `output_format` | `str` | `"text"` | समीक्षा आउटपुटको ढाँचा। समर्थित मानहरू `"text"`, `"github"`र `"json"`. |
| `fail_on_warnings` | `bool` | `False` | त्रुटिका अतिरिक्त चेतावनीलाई पनि असफलताका रूपमा लिनुहोस्। |
| `debug` | `bool` | `False` | डिबग लगिङ सक्षम गर्नुहोस्। |
| `save_logs` | `bool` | `False` | DEBUG-स्तरका लग फाइलहरू मूल `logs/` डाइरेक्टरीअन्तर्गत बचत गर्नुहोस्। |

यदि `markdown`, `notebook`, वा `images` मध्ये कुनै पनि सेट गरिएको छैन भने, API ले Markdown, नोटबुकहरू र लागू हुने ठाउँमा छवि लिङ्क सन्दर्भहरूको समीक्षा गर्छ। समीक्षाले LLM प्रदायकलाई कल गर्दैन र API कुञ्जीहरू आवश्यक पर्दैन।

JSON समीक्षा आउटपुटले `co-op.translation.verification.v1`प्रयोग गर्छ। यसले
समाधान गरिएका स्रोत फाइल र भाषाहरू, स्थिति तथा समस्याको गणना, र
स्रोतको नवीनता, Markdown संरचना, देखिने पूर्णता, सुरक्षित
लिटरल र लिङ्कहरूको बूलियन मानहरू, त्यसपछि संरचित समस्या रेकर्डहरू देखाउँछ। हराएका खण्ड,
दोहोरिएका खण्ड र शङ्कास्पद रूपमा अनुवाद नभएको गद्य पत्ता लगाउन नियतात्मक
ह्युरिस्टिकहरू प्रयोग गरिन्छन्। यी जाँचहरूले सम्भावित क्षति वा छुटेका अंशहरू देखाउँछन्;
तर भाषिक शुद्धता वा शैलीको गुणस्तर मापन गर्दैनन्।

## कन्फिगरेसन आवश्यकताहरू

प्रदायकमार्फत अनुवाद गर्ने API हरूमा अनुवाद गर्नुअघि प्रदायक कन्फिगर गरिएको हुनुपर्छ:

- Markdown र नोटबुक अनुवादका लागि LLM प्रदायक चाहिन्छ। Azure OpenAI, OpenAI वा Anthropic कन्फिगर गर्नुहोस्।
- छवि अनुवादले [कन्फिगर गरिएको छवि प्रदायक](configuration.md#azure-ai-vision).
- `run_translation` प्रयोग गर्छ र परियोजना अनुवाद सुरु हुनुअघि हल्का कनेक्टिभिटी जाँच गर्छ।
- एजेन्ट-सहायित `start_*_agent_translation` र `finish_*_agent_translation` API हरूले Co-op Translator का LLM प्रदायकलाई कल गर्दैनन्। तयार गरिएका खण्डहरू होस्ट अनुप्रयोग वा MCP एजेन्टले अनुवाद गर्छ।
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, र `run_review` नियतात्मक छन् र प्रदायकका प्रमाणपत्र आवश्यक पर्दैनन्।

आवश्यक Azure OpenAI चरहरू:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

आवश्यक OpenAI चरहरू:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

आवश्यक Anthropic चरहरू:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` र `ANTHROPIC_MAX_TOKENS` वैकल्पिक छन्। Co-op Translator 0.22.0 देखि सबै प्रदायकका लागि Microsoft Agent Framework पूर्वनिर्धारित मोडेल क्लाइन्ट हो। Semantic Kernel अस्थायी रूपमा चयन गर्न सकिन्छ `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, तर त्यसो गर्दा अवमूल्यनसम्बन्धी चेतावनी जारी हुन्छ; चरणबद्ध हटाउने योजना हेर्नुहोस् [कन्फिगरेसन](configuration.md#model-client-backend) मा।

छविहरूका लागि पूर्वनिर्धारित रूपमा [Azure OpenAI मा GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)प्रयोग हुन्छ। यसको सट्टा छुट्टै OCR प्रयोग गर्न, Document Intelligence Read लाई निम्नानुसार कन्फिगर गर्नुहोस्।

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` निर्धारित ढङ्गले काम गर्छ र LLM वा Azure AI Vision कन्फिगरेसन आवश्यक पर्दैन।

## व्यवहारसम्बन्धी टिप्पणीहरू

- सामग्री अनुवाद API ले अनुवादलाई परियोजना पथ पुनर्लेखनबाट अलग राख्छन्। यी कल गर्नुहोस् `rewrite_markdown_paths` वा `rewrite_notebook_paths` अनुवादित सामग्रीमा लक्षित स्थानका लागि परियोजना-सापेक्ष लिङ्कहरू समायोजन गर्नुपर्ने भए स्पष्ट रूपमा।
- परियोजना व्यवस्थापन API ले सामग्री अनुवादमा परियोजनासम्बन्धी व्यवहार थप्छन्, जसमा फाइल खोज, लेखन, पथ पुनर्लेखन, मेटाडेटा, सफाइ र वैकल्पिक अस्वीकरणहरू समावेश छन्।
- `run_translation` CLI ले प्रयोग गर्ने उही Rich-आधारित रिपोर्टरमार्फत प्रगति र अनुमानका सारांशहरू देखाउँछ। अन्तरक्रियात्मक नभएको आउटपुटमा साधारण पाठ प्रयोग हुन्छ।
- `dry_run=True` भर्चुअल README अद्यावधिकहरू प्रयोग गरेर अनुमान गणना गर्छ, तर README वा अनुवाद फाइलहरू लेख्दैन।
- `groups` क्रमिक रूपमा प्रशोधन गरिन्छ। काम सुरु हुनुअघि एउटा समग्र अनुमान छापिन्छ।
- छवि अनुवाद चयन गर्दा, अनुवाद सुरु हुनुअघि Vision कन्फिगरेसन नभएको अवस्थामा त्रुटि देखाइन्छ।
- पहिल्यै रहेका उपनाममा आधारित भाषा फोल्डरहरू पहिचान गरिन्छ र रनको भागका रूपमा तिनलाई मानक भाषा फोल्डरका नाममा सार्न सकिन्छ।
- `run_review` अनुवादित फाइल नभेटिएमा, अनुवाद मेटाडेटा नभएमा वा पुरानो भएमा, Markdown फ्रन्टम्याटर/कोड फेन्सहरू बिग्रिएका भएमा, वा अनुवाद गरिएको नोटबुक JSON अमान्य भएमा असफल हुन्छ।
- `run_review` पूर्वनिर्धारित रूपमा स्थानीय Markdown र छवि लिङ्कका लक्ष्य नभेटिएको चेतावनी दिन्छ।

## आन्तरिक कल मार्ग

API ले CLI ले प्रयोग गर्ने उही मूल कार्यान्वयनलाई प्रतिनिधि गर्छ:

अनुवाद:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, वा `translate_image_content` मेमोरीभित्रको अनुवादका लागि।
2. `co_op_translator.api.translation.rewrite_markdown_paths` वा `rewrite_notebook_paths` स्पष्ट पथ-पश्चात् प्रशोधनका लागि।
3. `co_op_translator.api.translation.run_translation` पूर्ण परियोजना व्यवस्थापनका लागि।
4. `co_op_translator.config.Config`, `LLMConfig`, र `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Markdown, नोटबुक र छविका लागि विशेषीकृत परियोजना अनुवाद मिक्सिनहरू।
8. अन्तर्गतका Markdown, नोटबुक, पाठ र छवि अनुवादकहरू `co_op_translator.core`.

समीक्षा:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. अन्तर्गतका निर्धारणात्मक जाँचहरू `co_op_translator.review.checks`

यी क्लासहरू मर्मतकर्ताहरूका लागि उपयोगी छन्, तर प्याकेज-स्तरको स्थिर API का रूपमा निर्यात गरिएका छैनन्।

| क्लास | मोड्युल | जिम्मेवारी |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | परियोजना-स्तरको अनुवाद, डाइरेक्टरी व्यवस्थापन, प्रत्येक भाषाको मेटाडेटा सामान्यीकरण, र Markdown, नोटबुक तथा छवि अनुवादकहरूलाई काम सुम्पने प्रक्रिया समन्वय गर्छ। |
| `TranslationManager` | `co_op_translator.core.project.translation` | Markdown, नोटबुक र छविका लागि एसिन्क्रोनस फाइल प्रशोधन, पुरानो सामग्री पत्ता लगाउने, र अनुवाद मेटाडेटा अद्यावधिक गर्ने काम गर्छ। |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Markdown फाइल पढ्ने, सामग्री अनुवाद गर्ने, पथ पुनर्लेखन गर्ने, मेटाडेटा तथा अस्वीकरणहरू व्यवस्थापन गर्ने र फाइल लेख्ने काम समन्वय गर्छ। |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | नोटबुक फाइल पढ्ने, Markdown कक्षहरू अनुवाद गर्ने, पथ पुनर्लेखन गर्ने, मेटाडेटा तथा अस्वीकरणहरू व्यवस्थापन गर्ने र फाइल लेख्ने काम समन्वय गर्छ। |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | स्रोत छविहरू खोज्ने, छवि अनुवाद गर्ने, आउटपुट पथ निर्धारण गर्ने, मेटाडेटा व्यवस्थापन गर्ने र फाइल लेख्ने काम समन्वय गर्छ। |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | अनुवादित Markdown जोडीहरू फेला पार्छ, अनुवादको गुणस्तर मूल्याङ्कन गर्छ, र कम विश्वासस्तर भएका सुधार कार्यप्रवाहका लागि विश्वासस्तरको मेटाडेटा पढ्छ। |
| `ReviewRunner` | `co_op_translator.review.runner` | स्रोत फाइलहरू, लक्षित भाषाहरू र कन्फिगर गरिएका अनुवाद मूलहरूमा निर्धारणात्मक समीक्षा जाँचहरू समन्वय गर्छ। |
| `ReviewTarget` | `co_op_translator.review.targets` | स्रोत मूल र त्यस मूलका लागि समीक्षा गरिएको अनुवाद आउटपुट डाइरेक्टरीको वर्णन गर्छ। |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | पुराना उपनाम भाषा फोल्डरहरू पत्ता लगाउँछ र मानक BCP 47 फोल्डरमा सार्ने योजना तयार गर्छ। |
| `Config` | `co_op_translator.config.base_config` | लोड गर्छ `.env` फाइलहरू र आवश्यक LLM तथा वैकल्पिक Vision प्रदायकहरू कन्फिगर गरिएका छन् कि छैनन् जाँच गर्छ। |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Azure OpenAI, OpenAI वा Anthropic स्वतः पहिचान गर्छ, आवश्यक वातावरणीय चलहरू प्रमाणित गर्छ, र प्रदायकको जडान जाँच गर्छ। |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | चयन गरिएको छवि प्रदायक पहिचान गर्छ र छवि अनुवादका लागि जडान जाँच गर्छ। |
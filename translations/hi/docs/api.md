# Python API

स्थिर सार्वजनिक Python API यहाँ से निर्यात किया जाता है: `co_op_translator.api`। अधिकांश एकीकरण इनमें से किसी एक वर्कफ़्लो का उपयोग करते हैं:

| परिदृश्य | इसका उपयोग कब करें | मुख्य API |
| --- | --- | --- |
| अलग-अलग फ़ाइलों या दस्तावेज़ों का अनुवाद करें | आपका एप्लिकेशन स्रोत सामग्री पढ़ता है, अनुवाद के लिए Co-op Translator को कॉल करता है और तय करता है कि परिणाम कहाँ सहेजना है। | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| होस्ट एजेंट द्वारा अनुवाद के लिए सामग्री तैयार करें | आपका MCP होस्ट या एप्लिकेशन मॉडल खंडों का अनुवाद करेगा, जबकि Co-op Translator खंड बनाने और पुनर्निर्माण का काम संभालेगा। | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| पूरी रिपॉज़िटरी का अनुवाद करें | आप चाहते हैं कि Python API CLI की तरह काम करे और खोज, आउटपुट पथ, मेटाडेटा, सफ़ाई और लेखन का काम संभाले। | `run_translation` |

इनके अंतर्गत अधिकांश निम्न-स्तरीय मॉड्यूल `core`, `config`, `review`, और `utils` इन API प्रवेश बिंदुओं द्वारा उपयोग किए जाने वाले कार्यान्वयन विवरण हैं।

MCP क्लाइंट उसी सार्वजनिक API का उपयोग इसके माध्यम से करते हैं: [MCP सर्वर](mcp.md)। Python को सीधे कॉल करते समय इस पेज का उपयोग करें, और किसी एजेंट या एडिटर को Co-op Translator उपलब्ध कराते समय MCP गाइड का उपयोग करें। यदि आप CLI, Python API और MCP के बीच चुनाव कर रहे हैं, तो यहाँ से शुरू करें: [अपना वर्कफ़्लो चुनें](workflows.md).

## पहली बार API उपयोग का क्रम

यदि आप Python कोड से Co-op Translator को कॉल कर रहे हैं, तो यहाँ से शुरू करें:

1. इसमें बताए अनुसार LLM प्रदाता कॉन्फ़िगर करें: [कॉन्फ़िगरेशन](configuration.md), जब तक कि आप केवल होस्ट एजेंट द्वारा अनुवाद के लिए Markdown या नोटबुक खंड तैयार नहीं कर रहे हों।
2. तय करें कि फ़ाइल I/O की ज़िम्मेदारी आपके एप्लिकेशन की है या नहीं।
3. जब आपका एप्लिकेशन अलग-अलग फ़ाइलें पढ़ता और लिखता है, तब सामग्री API का उपयोग करें।
4. इसका उपयोग करें: `run_translation` जब Co-op Translator को CLI की तरह रिपॉज़िटरी प्रोसेस करनी हो।
5. इसका उपयोग करें: `run_review` अनुवाद के बाद, यदि आपको ऑटोमेशन में नियतात्मक जाँच चाहिए।

| लक्ष्य | शुरू करने के लिए API |
| --- | --- |
| एक Markdown स्ट्रिंग या फ़ाइल का अनुवाद करें | `translate_markdown_content` |
| एक नोटबुक पेलोड का अनुवाद करें | `translate_notebook_content` |
| एक छवि का अनुवाद करें | `translate_image_content` |
| होस्ट एजेंट से Markdown या नोटबुक खंडों का अनुवाद करवाएँ | `start_markdown_agent_translation` या `start_notebook_agent_translation` |
| आउटपुट पथ चुनने के बाद अनुवादित लिंक फिर से लिखें | `rewrite_markdown_paths` या `rewrite_notebook_paths` |
| पूरी रिपॉज़िटरी का अनुवाद करें | `run_translation` |
| अनुवादित आउटपुट की समीक्षा करें | `run_review` |

## परिदृश्य 1: अलग-अलग फ़ाइलों या दस्तावेज़ों का अनुवाद

इस वर्कफ़्लो का उपयोग तब करें जब आपके पास पहले से कोई फ़ाइल, एडिटर बफ़र, नोटबुक पेलोड, MCP अनुरोध या कस्टम पाइपलाइन इनपुट हो। फ़ाइल I/O की ज़िम्मेदारी आपके कोड की है:

1. स्रोत सामग्री पढ़ें।
2. किसी सामग्री अनुवाद API को कॉल करें।
3. यदि अनुवादित सामग्री किसी प्रोजेक्ट अनुवाद फ़ोल्डर में लिखी जाएगी, तो वैकल्पिक रूप से पथ पुनर्लेखन API को कॉल करें।
4. अपने एप्लिकेशन से परिणाम सहेजें या लौटाएँ।

सामग्री अनुवाद API प्रोजेक्ट की खोज नहीं करते, मेटाडेटा नहीं लिखते, अस्वीकरण नहीं जोड़ते और लिंक अपने आप नहीं बदलते।

### Markdown फ़ाइल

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

यदि अनुवादित Markdown Co-op Translator प्रोजेक्ट लेआउट में नहीं रहेगा, तो इसे छोड़ें: `rewrite_markdown_paths` और अनुवादित स्ट्रिंग सीधे सहेजें।

### नोटबुक फ़ाइल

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

`translate_notebook_content` Markdown सेल का अनुवाद करता है और गैर-Markdown सेल को सुरक्षित रखता है। पथ पुनर्लेखन केवल Markdown सेल पर लागू होता है।

### छवि फ़ाइल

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

`translate_image_content` स्रोत छवि पढ़ता है और रेंडर किया हुआ यह लौटाता है: `PIL.Image.Image`। यह अनुवादित छवि का मेटाडेटा नहीं लिखता।

## परिदृश्य 2: पूरी रिपॉज़िटरी का अनुवाद

इस वर्कफ़्लो का उपयोग तब करें जब आप चाहते हों कि Python API इस तरह काम करे: `translate` CLI। `run_translation` समर्थित फ़ाइलें खोजता है, चुने हुए सामग्री प्रकारों का अनुवाद करता है, पथ फिर से लिखता है, आउटपुट फ़ाइलें लिखता है, मेटाडेटा अपडेट करता है और सफ़ाई जैसे अनुवाद रखरखाव कार्य करता है।

`run_translation` प्रोजेक्ट ऑर्केस्ट्रेशन का अनुशंसित प्रवेश बिंदु है। `translate_project` समान व्यवहार वाले संगतता उपनाम के रूप में निर्यात किया जाता है।

वर्तमान रिपॉज़िटरी की Markdown फ़ाइलों का कोरियाई और जापानी में अनुवाद करें:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

किसी विशिष्ट प्रोजेक्ट रूट से केवल नोटबुक का अनुवाद करें:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

फ़ाइलें लिखे बिना अनुवाद की मात्रा का पूर्वावलोकन करें:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

एजेंट रन के लिए स्पष्ट स्रोत, आउटपुट, खोज और संदर्भ सेटिंग का उपयोग करें:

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

`source` और `output` इनके उपनाम हैं: `root_dir` और `translations_dir`.
साझा पथ रिज़ॉल्वर नेस्टेड आउटपुट डायरेक्टरी को अपने आप बाहर रखता है
जो स्रोत के अंदर हो। संदर्भ स्ट्रिंग या UTF-8 संदर्भ फ़ाइल को इसके बाद रखा जाता है:
अनिवार्य सिंटैक्स-संरक्षण नियमों और स्रोत सामग्री से पहले।

प्रत्येक अनुवाद चरण में टेक्स्ट फ़ाइलों का समवर्ती अनुवाद करें:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` एक धनात्मक पूर्णांक होना चाहिए और इसका डिफ़ॉल्ट मान है `1`। यह सक्रिय कार्यों की संख्या सीमित करता है
फ़ाइल/भाषा कार्य, जिनमें पुराने अनुवाद और केवल README वाली भाषाएँ शामिल हैं।
छवियों की मौजूदा समवर्ती संख्या बनी रहती है, और रूट व समूह अब भी चलते हैं
क्रमिक रूप से। अपने प्रदाता के कोटा के अनुरूप सीमा चुनें; यह कोई
प्रति मिनट अनुरोध दर सीमक नहीं है। परिणाम अपने इनपुट से जुड़े रहते हैं
फ़ाइल/भाषा जोड़े के साथ, जब कार्य क्रम से बाहर पूरे होते हैं।

किसी एकीकरण के लिए संरचित प्रगति इवेंट रिकॉर्ड करें:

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

इवेंट इस संस्करणयुक्त स्कीमा का उपयोग करते हैं: `co-op.translation.event.v1`। एकीकरणों को
इन जैसे स्थिर फ़ील्ड पर निर्भर रहना चाहिए: `type` और `stage_key`, न कि मानव-पठनीय
कंसोल टेक्स्ट या `stage_label`पर। हर इवेंट में शामिल होते हैं `schema`, `type`,
`run_id`, और `timestamp`; प्रकार-विशिष्ट फ़ील्ड में फ़ाइल और भाषा,
पुनः प्रयास ब्लॉक और प्रयास, चरण की प्रगति, अनुमान, और अंतिम अनुवादित व
विफल गणनाएँ शामिल हैं। इवेंट में प्रदाता के क्रेडेंशियल, प्रॉम्प्ट या
अनुवादित दस्तावेज़ों की सामग्री नहीं होती।

जब `plan_json_path` सेट होता है, तो योजना इसका उपयोग करती है:
`co-op.translation.plan.v1`। यह रिज़ॉल्व किए गए पथ, शामिल और बाहर रखने के
पैटर्न, भाषाएँ, नई/पुरानी/वर्तमान फ़ाइल-भाषा जोड़ियाँ, अनुमान और
प्रदाता की पहुँच आवश्यक है या नहीं, रिकॉर्ड करती है। मल्टी-रूट योजना में एक `plans`
प्रति-रूट रिकॉर्ड की सरणी होती है।

एक ही कॉल में कई सामग्री रूट का अनुवाद करें:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

अनुवादों को स्पष्ट आउटपुट समूहों में लिखें:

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

जब हर भाषा में नेस्टेड उपडायरेक्टरी होनी चाहिए, तो प्रति-भाषा प्लेसहोल्डर का उपयोग करें:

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

यदि इनमें से कोई भी `markdown`, `notebook`, या `images` सेट नहीं है, तो API सभी समर्थित प्रकारों का अनुवाद करता है: Markdown, नोटबुक और छवियाँ।

<a id="configure-markdown-recovery-models"></a>

**Markdown पुनर्प्राप्ति मॉडल कॉन्फ़िगर करें**

Python अनुवाद रन के लिए प्राथमिक और पुनर्प्राप्ति मॉडल चुनने हेतु
पहले कॉन्फ़िगर किए गए Azure OpenAI संसाधन से डिप्लॉयमेंट नाम पास करें।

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

जब प्राथमिक डिप्लॉयमेंट किसी खंड की आउटपुट जाँच में दो बार विफल होता है, तो Co-op
Translator उस खंड के लिए पुनर्प्राप्ति डिप्लॉयमेंट का एक बार उपयोग करता है। यदि अनुवादक ने
खंड की शुरुआत सत्यापित कर ली हो, तो वह केवल छूटा हुआ हिस्सा भेजता है। बजट
इस रन की सभी फ़ाइलों और समूहों पर लागू होता है। जब कई भाषाओं का
अनुरोध किया जाता है, तो बजट बराबर बाँटा जाता है और अतिरिक्त कॉल
अनुरोध क्रम में आवंटित की जाती हैं। यदि भाषाओं की संख्या बजट से अधिक हो, तो प्रत्येक भाषा
एक कॉल का उपयोग कर सकती है, बशर्ते रन में बजट शेष हो।

जब लिंक या कोड की स्थिति का सत्यापन विफल होता है, तो पुनः प्रयास में संपादन योग्य
टेक्स्ट खंडों का अनुवाद होता है, उन्हें मूल Markdown में फिर से जोड़ा जाता है और
परिणाम सत्यापित होता है। स्पष्ट Markdown मॉडल रूटिंग के साथ, सत्यापन हर पंक्ति में
सुरक्षित लिंक और कोड मार्करों का मूल क्रम बनाए रखता है और नया
Markdown कोड अस्वीकार करता है जो उन मार्करों के बाहर जोड़ा गया हो।

### अनुवाद स्थिति प्रदाता की मदद से स्वीकृत मानवीय संपादन सुरक्षित रखें

डिफ़ॉल्ट रूप से, Co-op Translator फ़ाइल स्तर पर फिर से शुरू होता है। जिन पूरी हो चुकी फ़ाइलों के
स्रोत हैश मेल खाते हैं, उन्हें छोड़ दिया जाता है और विफल फ़ाइलों पर अगले
रन में दोबारा प्रयास किया जाता है। जब Markdown स्रोत पुराना हो जाता है, तो पूरी अनुवादित फ़ाइल फिर से बनाई जाती है।
स्थायी ब्लॉक-स्तरीय पुनरारंभ स्थिति अभी उपलब्ध नहीं है। होस्टेड
एकीकरण वैकल्पिक रूप से इसे पास कर सकते हैं: `TranslationStateProvider` ताकि मानवीय
संपादन उन स्रोत ब्लॉकों में सुरक्षित रहें जो बदले नहीं हैं।

प्रदाता अंतिम स्वीकृत स्रोत/लक्ष्य जोड़ा देता है और प्रत्येक नया
उम्मीदवार रिकॉर्ड करता है। स्वीकृति की ज़िम्मेदारी एकीकरण की ही रहती है—उदाहरण के लिए,
अनुवाद पुल अनुरोध मर्ज होने के बाद:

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

मान्य स्वीकृत आधार वाली Markdown फ़ाइलों के लिए, Co-op Translator
शीर्ष-स्तरीय Markdown ब्लॉकों का मिलान करता है। अपरिवर्तित स्रोत ब्लॉक वर्तमान अनुवादित
ब्लॉकों का पुनः उपयोग करते हैं, जिनमें लोगों द्वारा किए गए संपादन भी शामिल हैं; बदले या जोड़े गए स्रोत ब्लॉक
अनुवाद के लिए भेजे जाते हैं; हटाए गए स्रोत ब्लॉक निकाल दिए जाते हैं। यदि मिलान अस्पष्ट हो,
लक्ष्य संरचना बदल गई हो, ब्लॉक अनुवाद अमान्य हो या कोई आधार
उपलब्ध न हो, तो Co-op Translator सुरक्षित रूप से मौजूदा पूर्ण-फ़ाइल
अनुवाद प्रक्रिया पर लौट आता है।

यह API दस्तावेज़ की अनुवाद स्थिति संग्रहीत करता है, न कि दस्तावेज़ों के बीच साझा वाक्यांश या
खंड अनुवाद स्मृति। यह अभी Markdown प्रोजेक्ट
अनुवाद पर लागू होता है। नोटबुक और छवि का व्यवहार अपरिवर्तित रहता है। इसे पास करने पर `update=True`
अब भी पूर्ण पुनर्जनन का अनुरोध होता है।

यदि एक या अधिक फ़ाइलों का अनुवाद नहीं हो पाता, तो `run_translation` यह त्रुटि उठाता है:
`PartialTranslationError` प्रोजेक्ट वर्कफ़्लो पूरा होने के बाद, इसके बजाय कि
आउटपुट गायब होने पर भी रन को सफल बताया जाए। इसके `translated`, `failed`,
और `errors` फ़ील्ड आंशिक परिणाम का वर्णन करते हैं। एकीकरणों को विफल फ़ाइलों के लिए
पिछली स्वीकृत अनुवाद स्थिति बनाए रखनी चाहिए।

## अनुवादित आउटपुट की समीक्षा करें

`run_review` LLM या Vision क्रेडेंशियल के बिना नियतात्मक अनुवाद जाँच चलाता है।

!!! note "बीटा"
    `run_review` एक बीटा नियतात्मक समीक्षा API है। यह मॉडल प्रदाताओं को कॉल नहीं करता या फ़ाइलें नहीं लिखता, लेकिन जाँच और समस्या स्कीमा बदल सकते हैं।

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

केवल README अनुवाद के बाद, समीक्षा के लिए उसी दायरे का उपयोग करें:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` केवल इनकी समीक्षा करता है: `README.md` प्रत्येक कॉन्फ़िगर किए गए स्रोत रूट के अंतर्गत,
जिसमें कस्टम `groups` और आउटपुट डायरेक्टरी शामिल हैं। अन्य दस्तावेज़ और नेस्टेड
README बाहर रखे जाते हैं। स्रोत README न मिलने पर यह त्रुटि उठती है: `ValueError`; विफल
अनुवाद जाँच यह त्रुटि उठाती हैं: `RuntimeError`.

केवल बेस रेफ़ के मुकाबले बदली गई फ़ाइलों की समीक्षा करें और GitHub-शैली का आउटपुट प्रिंट करें:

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

## कॉपी-पेस्ट करने योग्य API उदाहरण

फ़ाइलें लिखे बिना Markdown सामग्री का अनुवाद करें:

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

Markdown अनुवाद टेक्स्ट को मॉडल के पास भेजने से पहले फ़ेंस्ड, इंडेंटेड और इनलाइन कोड, HTTP(S) URL,
GitHub फ़्रैगमेंट गंतव्य, Markdown लिंक और छवि गंतव्य, और
`href`/`src` HTML एट्रिब्यूट सुरक्षित रखता है। दिखाई देने वाले लिंक
लेबल, HTML टेक्स्ट और आसपास की गद्य सामग्री अनुवाद योग्य रहती है। पर्यावरण
वेरिएबल नाम, शेल कमांड, फ़ाइल पथ और प्रोग्रामिंग पहचानकर्ताओं को कोड
स्पैन में रखें, या इसके माध्यम से स्पष्ट संरक्षण निर्देश दें: `context` या
`context_file`.

Markdown लिंक का अनुवाद और पुनर्लेखन करें:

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

Python से रिपॉज़िटरी का अनुवाद करें:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

कई रूट का अनुवाद करें:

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

शब्दावली के शब्द सुरक्षित रखें:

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

## सार्वजनिक प्रवेश बिंदु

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

## सामग्री अनुवाद API

सामग्री अनुवाद API उन एकीकरणों के लिए हैं जिनके पास सामग्री पहले से मेमोरी में है, जैसे एडिटर एक्सटेंशन, MCP टूल, नोटबुक प्रोसेसर या कस्टम पाइपलाइन।

| फ़ंक्शन | इनपुट | आउटपुट | फ़ाइल I/O | टिप्पणियाँ |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | नहीं | एसिंक्रोनस। केवल Markdown सामग्री का अनुवाद करता है। यह लिंक नहीं बदलता, मेटाडेटा नहीं लिखता और अस्वीकरण नहीं जोड़ता। |
| `translate_notebook_content` | नोटबुक JSON `str` या `dict` | नोटबुक JSON `str` | नहीं | एसिंक्रोनस। Markdown सेल का अनुवाद करता है और गैर-Markdown सेल सुरक्षित रखता है। यह लिंक नहीं बदलता, मेटाडेटा नहीं लिखता और अस्वीकरण नहीं जोड़ता। |
| `translate_image_content` | छवि पथ | `PIL.Image.Image` | केवल स्रोत छवि पढ़ता है | समकालिक। छवि का पाठ निकालता और अनुवाद करता है, फिर रेंडर की गई छवि लौटाता है। यह अनुवादित छवि मेटाडेटा सहेजता नहीं है। |

`translate_markdown_content` और `translate_notebook_content` वैकल्पिक `source_path` को अपने विकल्पों के माध्यम से स्वीकार करते हैं। पथ अनुवादक को संदर्भ के रूप में दिया जाता है; अनुवाद के बाद परियोजना-विशिष्ट पथ पुनर्लेखन की ज़िम्मेदारी कॉलर की रहती है।

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

यही विकल्प डिक्शनरी के रूप में भी दिए जा सकते हैं:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## एजेंट-सहायता प्राप्त अनुवाद API

एजेंट-सहायता प्राप्त API, Co-op Translator से कॉन्फ़िगर किए गए LLM प्रदाता को कॉल नहीं करते। वे होस्ट एजेंट द्वारा अनुवाद के लिए Markdown या नोटबुक खंड तैयार करते हैं, फिर अनुवादित खंडों से अंतिम सामग्री का पुनर्निर्माण करते हैं।

| फ़ंक्शन | उद्देश्य |
| --- | --- |
| `start_markdown_agent_translation` | खंडों, प्रॉम्प्ट और पुनर्निर्माण स्थिति वाला स्व-पूर्ण Markdown जॉब लौटाएँ। |
| `finish_markdown_agent_translation` | जॉब और होस्ट एजेंट द्वारा अनुवादित खंडों से Markdown का पुनर्निर्माण करें। |
| `start_notebook_agent_translation` | होस्ट एजेंट अनुवाद के लिए Markdown-सेल खंडों वाला नोटबुक जॉब लौटाएँ। |
| `finish_notebook_agent_translation` | कोड सेल, आउटपुट और मेटाडेटा सुरक्षित रखते हुए नोटबुक JSON का पुनर्निर्माण करें। |

यह कार्यप्रवाह मुख्य रूप से MCP होस्ट के लिए है। यदि आपको उत्पादन रिपॉज़िटरी का अनुवाद चाहिए जिसमें Co-op Translator प्रदाता कॉल प्रबंधित करे, तो उपयोग करें `translate_markdown_content`, `translate_notebook_content`, या `run_translation`.

## पथ पुनर्लेखन API

पथ पुनर्लेखन API कोई अनुवाद नहीं करते। कॉलर को स्रोत पथ, अनुवादित लक्ष्य पथ और परियोजना लेआउट पता होने के बाद ये लिंक और frontmatter पथ अपडेट करते हैं।

| फ़ंक्शन | दायरा | टिप्पणियाँ |
| --- | --- | --- |
| `rewrite_markdown_paths` | Markdown बॉडी और frontmatter | अनुवादित लक्ष्य के लिए Markdown लिंक और समर्थित frontmatter पथ फ़ील्ड का पुनर्लेखन करता है। |
| `rewrite_notebook_paths` | नोटबुक JSON में Markdown सेल | हर Markdown सेल पर Markdown पथ पुनर्लेखन लागू करता है और गैर-Markdown सेल को अपरिवर्तित छोड़ता है। |

तर्क `policy` इन फ़ील्ड वाला डिक्शनरी हो सकता है:

| फ़ील्ड | आवश्यक | उद्देश्य |
| --- | --- | --- |
| `language_code` | हाँ | लक्ष्य भाषा कोड, जैसे `"ko"` या `"pt-BR"`. |
| `root_dir` | नहीं | एकल अनुवाद लक्ष्य के लिए स्रोत परियोजना रूट। डिफ़ॉल्ट है `"."`. |
| `translations_dir` | नहीं | पाठ अनुवाद आउटपुट डायरेक्टरी। डिफ़ॉल्ट है `translations` के अंतर्गत `root_dir`. |
| `translated_images_dir` | नहीं | अनुवादित छवि आउटपुट डायरेक्टरी। डिफ़ॉल्ट है `translated_images` के अंतर्गत `root_dir`. |
| `translation_types` | नहीं | सक्षम अनुवाद प्रकार। डिफ़ॉल्ट रूप से Markdown, नोटबुक और छवियाँ शामिल हैं। |
| `lang_subdir` | नहीं | प्रत्येक भाषा फ़ोल्डर के भीतर वैकल्पिक उप-डायरेक्टरी। |

## परियोजना अनुवाद पैरामीटर

| पैरामीटर | प्रकार | डिफ़ॉल्ट | उद्देश्य |
| --- | --- | --- | --- |
| `language_codes` | `str` | आवश्यक | स्पेस से अलग किए गए लक्ष्य भाषा कोड, जैसे `"ko ja fr"`, या `"all"`उपनाम कोड को मानक BCP 47 मानों में सामान्यीकृत किया जाता है। |
| `root_dir` | `str` | `"."` | एकल अनुवाद लक्ष्य के लिए परियोजना रूट। जब `root_dirs` या `groups` दिए गए हों, तो अनदेखा किया जाता है। |
| `source` | `str \| Path \| None` | `None` | के लिए उपनाम `root_dir` एकल अनुवाद लक्ष्य के लिए। |
| `update` | `bool` | `False` | चुनी हुई भाषाओं के मौजूदा अनुवाद हटाएँ और फिर से बनाएँ। |
| `images` | `bool` | `False` | इसके साथ छवि अनुवाद शामिल करें [कॉन्फ़िगर किया गया प्रदाता](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Markdown अनुवाद शामिल करें। |
| `notebook` | `bool` | `False` | Jupyter नोटबुक अनुवाद शामिल करें। |
| `debug` | `bool` | `False` | डिबग लॉगिंग सक्षम करें। |
| `save_logs` | `bool` | `False` | DEBUG-स्तर की लॉग फ़ाइलें रूट `logs/` डायरेक्टरी के अंतर्गत सहेजें। |
| `yes` | `bool` | `True` | प्रोग्रामेटिक और CI उपयोग के लिए प्रॉम्प्ट की स्वतः पुष्टि करें। |
| `add_disclaimer` | `bool` | `False` | अनुवादित Markdown और नोटबुक में मशीन अनुवाद अस्वीकरण जोड़ें। |
| `translations_dir` | `str \| None` | `None` | कस्टम पाठ अनुवाद आउटपुट डायरेक्टरी। सापेक्ष पथ हर रूट के आधार पर हल किए जाते हैं। |
| `output` | `str \| Path \| None` | `None` | के लिए उपनाम `translations_dir`. |
| `image_dir` | `str \| None` | `None` | कस्टम अनुवादित छवि आउटपुट डायरेक्टरी। सापेक्ष पथ हर रूट के आधार पर हल किए जाते हैं। |
| `root_dirs` | `Iterable[str] \| None` | `None` | एक जैसी आउटपुट सेटिंग साझा करने वाले कई रूट। |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | स्पष्ट `(root_dir, translations_dir)` जोड़े। इन्हें प्राथमिकता दी जाती है `root_dirs`. |
| `repo_url` | `str \| None` | `None` | README भाषा तालिका संबंधी मार्गदर्शन रेंडर करते समय उपयोग किया जाने वाला रिपॉज़िटरी URL। |
| `glossaries` | `Iterable[str] \| None` | `None` | अनुवाद के दौरान सुरक्षित रखे जाने वाले शब्दावली पद। डुप्लिकेट और खाली पद सामान्यीकृत किए जाते हैं। |
| `dry_run` | `bool` | `False` | फ़ाइलें लिखे बिना अनुवाद की मात्रा का अनुमान लगाएँ और माइग्रेशन व्यवहार का पूर्वावलोकन करें। |
| `concurrency` | `int` | `1` | एक चरण के भीतर एक साथ अधिकतम पाठ फ़ाइल/भाषा अनुवाद। धनात्मक पूर्णांक होना चाहिए; इससे छवि समवर्तिता नहीं बदलती। |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | वैकल्पिक Azure डिप्लॉयमेंट नाम और Markdown खंड पुनर्प्राप्ति के लिए पूरे रन का बजट। |
| `include` | `Iterable[str] \| None` | `None` | दिए गए किसी भी glob से मेल खाने वाले स्रोत पथ शामिल करें। |
| `exclude` | `Iterable[str] \| None` | `None` | दिए गए किसी भी glob से मेल खाने वाले स्रोत पथ बाहर रखें। स्रोत के भीतर नेस्ट होने पर हल किया गया आउटपुट ट्री हमेशा बाहर रखा जाता है। |
| `context` | `str \| None` | `None` | अनिवार्य सिंटैक्स नियमों के बाद लागू किए जाने वाले शब्दावली और शैली संबंधी निर्देश। |
| `context_file` | `str \| Path \| None` | `None` | अनुवाद संदर्भ वाली UTF-8 फ़ाइल। जब `context` भी सेट किया जाता है, तो फ़ाइल की सामग्री उसके बाद जोड़ी जाती है। |
| `progress_callback` | `Callable \| None` | `None` | प्राप्त करता है `co-op.translation.event.v1` ऑब्जेक्ट। |
| `json_events_path` | `str \| Path \| None` | `None` | प्रगति इवेंट को NDJSON के रूप में लिखता है। ड्राई रन के दौरान अक्षम रहता है। |
| `plan_json_path` | `str \| Path \| None` | `None` | एक `co-op.translation.plan.v1` योजना लिखता है, ड्राई रन के दौरान भी। |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | वृद्धिशील Markdown अपडेट के लिए वैकल्पिक स्वीकृत-बेसलाइन और उम्मीदवार स्थायित्व अडैप्टर। इसे छोड़ने पर मौजूदा पूर्ण-फ़ाइल व्यवहार बना रहता है। |

## समीक्षा पैरामीटर

`run_review` जानबूझकर यथासंभव `run_translation` सिग्नेचर से मेल रखता है, ताकि स्वचालन न्यूनतम शाखाकरण के साथ अनुवाद और समीक्षा कार्यप्रवाह के बीच स्विच कर सके।

| पैरामीटर | प्रकार | डिफ़ॉल्ट | उद्देश्य |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | समीक्षा के लिए लक्ष्य भाषा फ़ोल्डर। स्पेस से अलग की गई स्ट्रिंग और iterable, दोनों स्वीकार किए जाते हैं। `"all"` सभी खोजी गई अनुवाद भाषाओं की समीक्षा करता है। |
| `root_dir` | `str` | `"."` | एकल समीक्षा लक्ष्य के लिए परियोजना रूट। जब `root_dirs` या `groups` दिए गए हों, तो अनदेखा किया जाता है। |
| `markdown` | `bool` | `False` | Markdown और MDX स्रोत फ़ाइलें शामिल करें। |
| `notebook` | `bool` | `False` | Jupyter नोटबुक स्रोत फ़ाइलें शामिल करें। |
| `images` | `bool` | `False` | अनुवाद विकल्पों के साथ समानता के लिए आरक्षित। छवियों के लिंक संदर्भ Markdown से जाँचे जाते हैं। |
| `translations_dir` | `str \| None` | `None` | कस्टम पाठ अनुवाद आउटपुट डायरेक्टरी। सापेक्ष पथ हर रूट के आधार पर हल किए जाते हैं। |
| `include` | `Iterable[str] \| None` | `None` | दिए गए किसी भी glob से मेल खाने वाले स्रोत पथ शामिल करें। |
| `exclude` | `Iterable[str] \| None` | `None` | दिए गए किसी भी glob से मेल खाने वाले स्रोत पथ बाहर रखें। नेस्ट किया गया आउटपुट ट्री अपने आप बाहर रखा जाता है। |
| `root_dirs` | `Iterable[str] \| None` | `None` | एक जैसी आउटपुट सेटिंग साझा करने वाले कई रूट। |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | स्पष्ट `(root_dir, translations_dir)` जोड़े। इन्हें प्राथमिकता दी जाती है `root_dirs`. |
| `changed_from` | `str \| None` | `None` | बदली हुई स्रोत फ़ाइलों तक समीक्षा सीमित करने के लिए इस्तेमाल किया जाने वाला Git ref। |
| `readme_only` | `bool` | `False` | केवल समीक्षा करें `README.md` हर स्रोत रूट के अंतर्गत। स्रोत README न मिलने पर `ValueError`. |
| `output_format` | `str` | `"text"` | समीक्षा आउटपुट फ़ॉर्मैट। समर्थित मान हैं `"text"`, `"github"`, और `"json"`. |
| `fail_on_warnings` | `bool` | `False` | त्रुटियों के अलावा चेतावनियों को भी विफलता मानें। |
| `debug` | `bool` | `False` | डिबग लॉगिंग सक्षम करें। |
| `save_logs` | `bool` | `False` | DEBUG-स्तर की लॉग फ़ाइलें रूट `logs/` डायरेक्टरी के अंतर्गत सहेजें। |

यदि इनमें से कोई भी `markdown`, `notebook`, या `images` सेट नहीं है, तो API उपयुक्त होने पर Markdown, नोटबुक और छवि लिंक संदर्भों की समीक्षा करता है। समीक्षा किसी LLM प्रदाता को कॉल नहीं करती और इसके लिए API कुंजियों की आवश्यकता नहीं होती।

JSON समीक्षा आउटपुट में `co-op.translation.verification.v1`का उपयोग होता है। इसमें रिपोर्ट किए जाते हैं
हल की गई स्रोत फ़ाइलें और भाषाएँ, स्थिति और समस्या की गणनाएँ, तथा इनके लिए बूलियन मान
स्रोत की नवीनता, Markdown संरचना, संभावित पूर्णता, सुरक्षित रखे गए
लिटरल और लिंक; इसके बाद संरचित समस्या रिकॉर्ड आते हैं। अनुपलब्ध खंड,
डुप्लिकेट खंड और संदिग्ध रूप से अनूदित न हुए गद्य का पता लगाने के लिए नियतात्मक
ह्यूरिस्टिक्स का उपयोग होता है। ये जाँच संभावित क्षति या चूक की पहचान करती हैं;
ये भाषाई शुद्धता या शैली की गुणवत्ता नहीं मापतीं।

## कॉन्फ़िगरेशन आवश्यकताएँ

प्रदाता-आधारित अनुवाद API को अनुवाद से पहले प्रदाता कॉन्फ़िगरेशन चाहिए:

- Markdown और नोटबुक अनुवाद के लिए LLM प्रदाता आवश्यक है। Azure OpenAI, OpenAI या Anthropic कॉन्फ़िगर करें।
- छवि अनुवाद में इसका उपयोग होता है [कॉन्फ़िगर किया गया छवि प्रदाता](configuration.md#azure-ai-vision).
- `run_translation` परियोजना अनुवाद शुरू होने से पहले हल्की कनेक्टिविटी जाँच करता है।
- एजेंट-सहायता प्राप्त `start_*_agent_translation` और `finish_*_agent_translation` API, Co-op Translator के LLM प्रदाताओं को कॉल नहीं करते। तैयार किए गए खंडों का अनुवाद होस्ट एप्लिकेशन या MCP एजेंट करता है।
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, और `run_review` नियतात्मक हैं तथा इनके लिए प्रदाता क्रेडेंशियल की आवश्यकता नहीं है।

आवश्यक Azure OpenAI वेरिएबल:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

आवश्यक OpenAI वेरिएबल:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

आवश्यक Anthropic वेरिएबल:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` और `ANTHROPIC_MAX_TOKENS` वैकल्पिक हैं। Co-op Translator 0.22.0 से शुरू होकर सभी प्रदाताओं के लिए Microsoft Agent Framework डिफ़ॉल्ट मॉडल क्लाइंट है। Semantic Kernel को अस्थायी रूप से अभी भी चुना जा सकता है `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, लेकिन ऐसा करने पर हटाए जाने संबंधी चेतावनी जारी होती है; देखें [कॉन्फ़िगरेशन](configuration.md#model-client-backend) चरणबद्ध हटाने की योजना के लिए।

छवियों के लिए डिफ़ॉल्ट है [Azure OpenAI पर GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)। इसके बजाय अलग OCR का उपयोग करने के लिए, Document Intelligence Read को इस प्रकार कॉन्फ़िगर करें।

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` नियतात्मक है और इसके लिए LLM या Azure AI Vision कॉन्फ़िगरेशन की आवश्यकता नहीं होती।

## व्यवहार संबंधी टिप्पणियाँ

- सामग्री अनुवाद API, अनुवाद को प्रोजेक्ट पथों के पुनर्लेखन से अलग रखते हैं। कॉल करें `rewrite_markdown_paths` या `rewrite_notebook_paths` स्पष्ट रूप से, जब अनुवादित सामग्री में लक्ष्य स्थान के लिए प्रोजेक्ट-सापेक्ष लिंक समायोजित करने हों।
- प्रोजेक्ट ऑर्केस्ट्रेशन API, सामग्री अनुवाद के इर्द-गिर्द प्रोजेक्ट-स्तरीय व्यवहार जोड़ते हैं, जिसमें फ़ाइल खोज, लेखन, पथ पुनर्लेखन, मेटाडेटा, सफ़ाई और वैकल्पिक अस्वीकरण शामिल हैं।
- `run_translation` प्रगति और अनुमान का सारांश उसी Rich-आधारित रिपोर्टर के ज़रिए दिखाता है जिसका उपयोग CLI करता है। गैर-इंटरैक्टिव आउटपुट में सादा पाठ दिखाया जाता है।
- `dry_run=True` वर्चुअल README अपडेट का उपयोग करके अनुमान निकालता है, लेकिन README या अनुवाद फ़ाइलें नहीं लिखता।
- `groups` को क्रमिक रूप से संसाधित किया जाता है। काम शुरू होने से पहले एक समग्र अनुमान दिखाया जाता है।
- जब छवि अनुवाद चुना जाता है, तो अनुवाद शुरू होने से पहले अनुपलब्ध Vision कॉन्फ़िगरेशन के कारण त्रुटि होती है।
- मौजूदा उपनाम-आधारित भाषा फ़ोल्डरों का पता लगाया जाता है और रन के दौरान उन्हें मानक भाषा फ़ोल्डर नामों में माइग्रेट किया जा सकता है।
- `run_review` अनुवादित फ़ाइलें अनुपलब्ध होने, अनुवाद मेटाडेटा अनुपलब्ध या पुराना होने, विकृत Markdown frontmatter/कोड फ़ेंस और अमान्य अनुवादित नोटबुक JSON होने पर विफल होता है।
- `run_review` डिफ़ॉल्ट रूप से अनुपलब्ध स्थानीय Markdown और छवि लिंक लक्ष्यों की सूचना चेतावनियों के रूप में देता है।

## आंतरिक कॉल पथ

API उसी मुख्य कार्यान्वयन को सौंपता है जिसका उपयोग CLI करता है:

अनुवाद:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, या `translate_image_content` इन-मेमोरी अनुवाद के लिए।
2. `co_op_translator.api.translation.rewrite_markdown_paths` या `rewrite_notebook_paths` स्पष्ट पथ-पश्च-प्रसंस्करण के लिए।
3. `co_op_translator.api.translation.run_translation` पूर्ण प्रोजेक्ट ऑर्केस्ट्रेशन के लिए।
4. `co_op_translator.config.Config`, `LLMConfig`, और `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Markdown, नोटबुक और छवियों के लिए विशिष्ट प्रोजेक्ट अनुवाद मिक्सिन।
8. इसके अंतर्गत Markdown, नोटबुक, पाठ और छवि अनुवादक `co_op_translator.core`.

समीक्षा:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. इसके अंतर्गत नियतात्मक जाँचें `co_op_translator.review.checks`

निम्नलिखित क्लास मेंटेनर के लिए उपयोगी हैं, लेकिन पैकेज-स्तरीय स्थिर API के रूप में निर्यात नहीं किए जाते।

| क्लास | मॉड्यूल | ज़िम्मेदारी |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | प्रोजेक्ट-स्तरीय अनुवाद, निर्देशिका प्रबंधन, प्रति-भाषा मेटाडेटा सामान्यीकरण और Markdown, नोटबुक तथा छवि अनुवादकों को कार्य सौंपने का समन्वय करता है। |
| `TranslationManager` | `co_op_translator.core.project.translation` | Markdown, नोटबुक, छवियों, पुराने अनुवादों का पता लगाने और अनुवाद मेटाडेटा अपडेट करने के लिए एसिंक फ़ाइल प्रसंस्करण करता है। |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Markdown फ़ाइलों को पढ़ने, सामग्री का अनुवाद करने, पथों का पुनर्लेखन करने, मेटाडेटा और अस्वीकरण जोड़ने तथा फ़ाइलें लिखने का समन्वय करता है। |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | नोटबुक फ़ाइलों को पढ़ने, Markdown सेल का अनुवाद करने, पथों का पुनर्लेखन करने, मेटाडेटा और अस्वीकरण जोड़ने तथा फ़ाइलें लिखने का समन्वय करता है। |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | स्रोत छवियों को खोजने, छवियों का अनुवाद करने, आउटपुट पथ निर्धारित करने, मेटाडेटा जोड़ने और फ़ाइलें लिखने का समन्वय करता है। |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | अनुवादित Markdown जोड़ियाँ खोजता है, अनुवाद की गुणवत्ता का मूल्यांकन करता है और कम-विश्वास वाले सुधार कार्यप्रवाहों के लिए विश्वास मेटाडेटा पढ़ता है। |
| `ReviewRunner` | `co_op_translator.review.runner` | स्रोत फ़ाइलों, लक्ष्य भाषाओं और कॉन्फ़िगर किए गए अनुवाद रूट के बीच नियतात्मक समीक्षा जाँचों का समन्वय करता है। |
| `ReviewTarget` | `co_op_translator.review.targets` | किसी स्रोत रूट और उस रूट के लिए समीक्षा की जाने वाली अनुवाद आउटपुट निर्देशिका का वर्णन करता है। |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | पुराने उपनाम भाषा फ़ोल्डरों का पता लगाता है और मानक BCP 47 फ़ोल्डर माइग्रेशन योजनाएँ तैयार करता है। |
| `Config` | `co_op_translator.config.base_config` | लोड करता है `.env` फ़ाइलें और जाँचता है कि आवश्यक LLM तथा वैकल्पिक Vision प्रदाता कॉन्फ़िगर किए गए हैं या नहीं। |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Azure OpenAI, OpenAI या Anthropic का स्वतः पता लगाता है, आवश्यक पर्यावरण चर की पुष्टि करता है और प्रदाता कनेक्टिविटी जाँच चलाता है। |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | चयनित छवि प्रदाता का पता लगाता है और छवि अनुवाद के लिए कनेक्टिविटी जाँच चलाता है। |
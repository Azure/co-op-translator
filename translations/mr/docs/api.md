# Python API

स्थिर सार्वजनिक Python API येथून निर्यात केले जाते `co_op_translator.api`बहुतेक इंटिग्रेशन्स यांपैकी एखादा कार्यप्रवाह वापरतात:

| परिस्थिती | हे कधी वापरावे | मुख्य API |
| --- | --- | --- |
| वैयक्तिक फाइल्स किंवा दस्तऐवजांचे भाषांतर करा | तुमचे ॲप्लिकेशन स्रोत सामग्री वाचते, भाषांतरासाठी Co-op Translator ला कॉल करते आणि निकाल कुठे जतन करायचा ते ठरवते. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| होस्ट-एजंट भाषांतरासाठी सामग्री तयार करा | तुमचा MCP होस्ट किंवा ॲप्लिकेशन मॉडेल भागांचे भाषांतर करेल, तर Co-op Translator भाग पाडणे आणि पुन्हा एकत्र करणे हाताळेल. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| संपूर्ण रिपॉझिटरीचे भाषांतर करा | Python API ने CLI प्रमाणे वागावे आणि फाइल शोध, आउटपुट पथ, मेटाडेटा, क्लीनअप आणि लेखन हाताळावे अशी तुमची इच्छा आहे. | `run_translation` |

खालील बहुतांश निम्न-स्तरीय मॉड्यूल्स `core`, `config`, `review`आणि `utils` ही या API एंट्री पॉइंट्सद्वारे वापरली जाणारी अंमलबजावणीची अंतर्गत तपशील आहेत.

MCP क्लायंट समान सार्वजनिक API वापरतात [MCP Server](mcp.md)मार्फत. Python थेट कॉल करताना हे पृष्ठ वापरा; एजंट किंवा एडिटरला Co-op Translator उपलब्ध करून देताना MCP मार्गदर्शक वापरा. CLI, Python API आणि MCP यांपैकी निवड करत असल्यास, येथून सुरुवात करा [तुमचा कार्यप्रवाह निवडा](workflows.md).

## API वापरण्याचा पहिला प्रवाह

Python कोडमधून Co-op Translator कॉल करत असल्यास येथून सुरुवात करा:

1. मध्ये वर्णन केल्याप्रमाणे LLM प्रदाता कॉन्फिगर करा [कॉन्फिगरेशन](configuration.md)याशिवाय, तुम्ही होस्ट-एजंट भाषांतरासाठी फक्त Markdown किंवा नोटबुकचे भाग तयार करत असाल.
2. फाइल I/O.
3. तुमचे ॲप्लिकेशन वैयक्तिक फाइल्स वाचत आणि लिहित असल्यास कंटेंट API वापरा.
4. वापरा `run_translation` जेव्हा Co-op Translator ने CLI प्रमाणे रिपॉझिटरीवर प्रक्रिया करावी.
5. वापरा `run_review` स्वयंचलनात निश्चित तपासण्या आवश्यक असल्यास भाषांतरानंतर.

| उद्दिष्ट | सुरुवात करण्यासाठी API |
| --- | --- |
| एक Markdown स्ट्रिंग किंवा फाइलचे भाषांतर करा | `translate_markdown_content` |
| एका नोटबुक पेलोडचे भाषांतर करा | `translate_notebook_content` |
| एका प्रतिमेचे भाषांतर करा | `translate_image_content` |
| होस्ट एजंटकडून Markdown किंवा नोटबुकच्या भागांचे भाषांतर करून घ्या | `start_markdown_agent_translation` किंवा `start_notebook_agent_translation` |
| आउटपुट पथ निवडल्यानंतर भाषांतरित लिंक्स पुन्हा लिहा | `rewrite_markdown_paths` किंवा `rewrite_notebook_paths` |
| संपूर्ण रिपॉझिटरीचे भाषांतर करा | `run_translation` |
| भाषांतरित आउटपुटचे पुनरावलोकन करा | `run_review` |

## परिस्थिती 1: वैयक्तिक फाइल्स किंवा दस्तऐवजांचे भाषांतर

तुमच्याकडे आधीपासून फाइल, एडिटर बफर, नोटबुक पेलोड, MCP विनंती किंवा कस्टम पाइपलाइन इनपुट असल्यास हा कार्यप्रवाह वापरा. फाइल I/O ची जबाबदारी तुमच्या कोडची आहे:

1. स्रोत सामग्री वाचा.
2. कंटेंट भाषांतर API कॉल करा.
3. भाषांतरित सामग्री प्रकल्पाच्या भाषांतर फोल्डरमध्ये लिहिली जाणार असल्यास, पर्यायाने पथ पुनर्लेखन API कॉल करा.
4. तुमच्या ॲप्लिकेशनमधून निकाल जतन करा किंवा परत करा.

कंटेंट भाषांतर API प्रकल्पातील फाइल्स शोधत नाहीत, मेटाडेटा लिहीत नाहीत, अस्वीकरण जोडत नाहीत आणि लिंक्स आपोआप पुन्हा लिहीत नाहीत.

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

भाषांतरित Markdown Co-op Translator प्रकल्पाच्या रचनेत राहणार नसेल, तर `rewrite_markdown_paths` वगळा आणि भाषांतरित स्ट्रिंग थेट जतन करा.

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

`translate_notebook_content` Markdown सेल्सचे भाषांतर करते आणि Markdown नसलेले सेल्स जसेच्या तसे ठेवते. पथ पुनर्लेखन फक्त Markdown सेल्सवर लागू होते.

### प्रतिमा फाइल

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

`translate_image_content` स्रोत प्रतिमा वाचते आणि रेंडर केलेली `PIL.Image.Image`परत करते. ते भाषांतरित प्रतिमा मेटाडेटा लिहीत नाही.

## परिस्थिती 2: संपूर्ण रिपॉझिटरीचे भाषांतर

Python API ने `translate` CLI प्रमाणे वागावे अशी तुमची इच्छा असल्यास हा कार्यप्रवाह वापरा. `run_translation` समर्थित फाइल्स शोधते, निवडलेल्या कंटेंट प्रकारांचे भाषांतर करते, पथ पुन्हा लिहिते, आउटपुट फाइल्स लिहिते, मेटाडेटा अद्ययावत करते आणि क्लीनअपसारखी भाषांतर देखभालीची कामे करते.

`run_translation` प्रकल्पाचे ऑर्केस्ट्रेशन करण्यासाठी हा प्राधान्याचा एंट्री पॉइंट आहे. `translate_project` समान वर्तनासह सुसंगतता उपनाम म्हणून निर्यात केले जाते.

सध्याच्या रिपॉझिटरीतील Markdown फाइल्सचे कोरियन आणि जपानीमध्ये भाषांतर करा:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

विशिष्ट प्रकल्प रूटमधील फक्त नोटबुकचे भाषांतर करा:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

फाइल्स न लिहिता भाषांतराचे प्रमाण आधी पाहा:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

एजंट रनसाठी स्पष्ट स्रोत, आउटपुट, शोध आणि संदर्भ सेटिंग्ज वापरा:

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

`source` आणि `output` ही `root_dir` ची उपनावे आहेत `translations_dir`.
सामायिक पथ निराकरणकर्ता स्रोताच्या आत असलेली आउटपुट डिरेक्टरी आपोआप वगळतो.
संदर्भ स्ट्रिंग किंवा UTF-8 संदर्भ फाइल
अनिवार्य सिंटॅक्स-जतन नियमांनंतर आणि स्रोत सामग्रीच्या आधी समाविष्ट केली जाते.

प्रत्येक भाषांतर टप्प्यात मजकूर फाइल्सचे एकाच वेळी भाषांतर करा:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` धनात्मक पूर्णांक असणे आवश्यक आहे आणि डीफॉल्ट मूल्य `1`आहे. हे सक्रिय
फाइल/भाषा जॉब्सची संख्या मर्यादित करते; यात कालबाह्य भाषांतरे आणि फक्त README असलेल्या भाषांचाही समावेश होतो.
प्रतिमांसाठी विद्यमान समांतरता कायम राहते, तसेच रूट्स आणि गट अजूनही
क्रमाने चालतात. तुमच्या प्रदात्याच्या कोट्यांना अनुरूप मर्यादा निवडा; ही
प्रति मिनिट विनंत्यांवर मर्यादा घालणारी यंत्रणा नाही. जॉब्सचा क्रम बदलून पूर्ण झाला तरी निकाल त्यांच्या इनपुट
फाइल/आणि भाषा-जोडीशी संबंधित राहतात.

इंटिग्रेशनसाठी संरचित प्रगती इव्हेंट्स नोंदवा:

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

इव्हेंट्स आवृत्तीबद्ध स्कीमा वापरतात `co-op.translation.event.v1`. इंटिग्रेशन्सनी
सारख्या स्थिर फील्डवर अवलंबून राहावे `type` आणि `stage_key`यांवर; वापरकर्त्यांना दिसणाऱ्या
कन्सोल मजकुरावर किंवा `stage_label`वर नाही. प्रत्येक इव्हेंटमध्ये `schema`, `type`,
`run_id`आणि `timestamp`असतात; प्रकारानुसार फील्डमध्ये फाइल व भाषा,
पुन्हा प्रयत्नाचा भाग आणि प्रयत्न क्रमांक, टप्प्याची प्रगती, अंदाज तसेच अंतिम भाषांतरित आणि
अयशस्वी झालेल्या मोजण्या असतात. इव्हेंट्समध्ये प्रदात्याची क्रेडेन्शियल्स, प्रॉम्प्ट्स किंवा
भाषांतरित दस्तऐवजांचा मजकूर नसतो.

जेव्हा `plan_json_path` सेट केलेले असते, तेव्हा योजना वापरते
`co-op.translation.plan.v1`. यात निराकरण केलेले पथ, समाविष्ट आणि वगळण्याचे
नमुने, भाषा, नवीन/कालबाह्य/सध्याच्या फाइल-भाषा जोड्या, अंदाज आणि
प्रदात्याचा प्रवेश आवश्यक आहे का याची नोंद असते. अनेक रूट्सच्या योजनेत प्रत्येक रूटसाठी नोंदींचा `plans`
ॲरे असतो.

एका कॉलमध्ये अनेक कंटेंट रूट्सचे भाषांतर करा:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

स्पष्ट आउटपुट गटांमध्ये भाषांतरे लिहा:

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

प्रत्येक भाषेत नेस्टेड सबडिरेक्टरी असावी तेव्हा प्रति-भाषा प्लेसहोल्डर वापरा:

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

यांपैकी काहीही `markdown`, `notebook`, किंवा `images` सेट केलेले नसल्यास, API सर्व समर्थित प्रकारांचे भाषांतर करते: Markdown, नोटबुक आणि प्रतिमा.

<a id="configure-markdown-recovery-models"></a>

**Markdown पुनर्प्राप्ती मॉडेल्स कॉन्फिगर करा**

Python भाषांतर रनसाठी प्राथमिक आणि पुनर्प्राप्ती मॉडेल निवडण्यासाठी, प्रथम कॉन्फिगर केलेल्या Azure OpenAI संसाधनातील डिप्लॉयमेंट नावे द्या.
प्राथमिक डिप्लॉयमेंट भागाच्या आउटपुट तपासणीत दोनदा अपयशी ठरल्यास, Co-op Translator त्या भागासाठी पुनर्प्राप्ती डिप्लॉयमेंटचा एकदा वापर करतो.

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

प्राथमिक डिप्लॉयमेंट भागाच्या आउटपुट तपासणीत दोनदा अपयशी ठरल्यास, Co-op
Translator त्या भागासाठी पुनर्प्राप्ती डिप्लॉयमेंटचा एकदा वापर करतो. भाषांतरकर्त्याने
भागाची सुरुवात तपासली असल्यास, तो फक्त उर्वरित भाग पाठवतो. ही मर्यादा
या रनमधील सर्व फाइल्स आणि गटांना लागू होते. अनेक भाषांची
विनंती केल्यास, मर्यादा समान रीतीने विभागली जाते आणि अतिरिक्त कॉल
विनंतीच्या क्रमाने दिले जातात. भाषांची संख्या मर्यादेपेक्षा जास्त असल्यास, प्रत्येक भाषा
रनमध्ये कॉलची मर्यादा शिल्लक असेपर्यंत एक कॉल वापरू शकते.

लिंक किंवा कोडची जागा पडताळण्याची तपासणी अयशस्वी झाल्यास, पुन्हा प्रयत्नात संपादनयोग्य
मजकूर खंडांचे भाषांतर केले जाते, ते मूळ Markdown मध्ये पुन्हा जोडले जातात आणि
निकालाची पडताळणी केली जाते. Markdown मॉडेलचे स्पष्ट रूटिंग असल्यास, पडताळणी प्रत्येक ओळीवरील संरक्षित लिंक आणि कोड मार्करचा
मूळ क्रम कायम ठेवते आणि त्या मार्करच्या बाहेर जोडलेला नवीन
Markdown कोड नाकारते.

### भाषांतर स्थिती प्रदात्याद्वारे स्वीकारलेले मानवी बदल जतन करा

डीफॉल्टनुसार, Co-op Translator फाइलच्या स्तरावरून काम पुन्हा सुरू करतो. स्रोत हॅश जुळणाऱ्या पूर्ण झालेल्या फाइल्स
वगळल्या जातात आणि अयशस्वी फाइल्सचा पुढील रनमध्ये पुन्हा प्रयत्न केला जातो. Markdown स्रोत कालबाह्य झाल्यास,
संपूर्ण भाषांतरित फाइल पुन्हा तयार केली जाते.
जतन केलेली ब्लॉक-स्तरीय पुनर्प्रारंभ स्थिती सध्या उपलब्ध नाही. होस्ट केलेली
इंटिग्रेशन्स ऐच्छिकपणे एक `TranslationStateProvider` देऊ शकतात, जे बदललेले नसलेल्या स्रोत ब्लॉक्समधील मानवी
बदल जतन करते.

प्रदाता शेवटची स्वीकारलेली स्रोत/लक्ष्य जोडी पुरवतो आणि प्रत्येक नवीन
उमेदवाराची नोंद करतो. स्वीकारण्याची जबाबदारी इंटिग्रेशनचीच असते—उदाहरणार्थ,
भाषांतर पुल विनंती मर्ज झाल्यानंतर:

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

वैध स्वीकारलेला आधार असलेल्या Markdown फाइल्ससाठी, Co-op Translator
वरच्या स्तरावरील Markdown ब्लॉक्स जुळवतो. न बदललेले स्रोत ब्लॉक्स सध्याचे भाषांतरित
ब्लॉक्स पुन्हा वापरतात—लोकांनी केलेल्या बदलांसह; बदललेले किंवा जोडलेले स्रोत ब्लॉक्स
भाषांतरासाठी पाठवले जातात; हटवलेले स्रोत ब्लॉक्स काढले जातात. जुळवणी संदिग्ध असल्यास,
लक्ष्याची रचना बदलली असल्यास, ब्लॉकचे भाषांतर अवैध असल्यास किंवा आधार
उपलब्ध नसल्यास, Co-op Translator सुरक्षितपणे विद्यमान संपूर्ण-फाइल
भाषांतराच्या प्रक्रियेकडे परत जातो.

हे API दस्तऐवजाची भाषांतर स्थिती साठवते; दस्तऐवजांमधील वाक्यांश किंवा
खंडांसाठीची भाषांतर स्मृती नाही. सध्या हे Markdown प्रकल्प
भाषांतराला लागू होते. नोटबुक आणि प्रतिमांचे वर्तन बदलत नाही. पास करताना `update=True`
तरीही संपूर्ण पुनर्निर्मितीची विनंती होते.

एक किंवा अधिक फाइल्सचे भाषांतर करता न आल्यास, `run_translation` प्रकल्पाचा कार्यप्रवाह पूर्ण झाल्यानंतर
`PartialTranslationError` यशस्वी रन झाला असे सांगण्याऐवजी
उपस्थित नसलेल्या आउटपुटसह, त्रुटी दाखवते. त्यातील `translated`, `failed`,
आणि `errors` फील्ड्स अंशतः मिळालेल्या निकालाचे वर्णन करतात. इंटिग्रेशन्सनी अयशस्वी फाइल्ससाठी
मागील स्वीकारलेली भाषांतर स्थिती कायम ठेवावी.

## भाषांतरित आउटपुटचे पुनरावलोकन

`run_review` LLM किंवा Vision क्रेडेन्शियल्सशिवाय निश्चित भाषांतर तपासण्या चालवते.

!!! टीप "बीटा"
    `run_review` हे बीटा स्वरूपातील निश्चित पुनरावलोकन API आहे. हे मॉडेल प्रदात्यांना कॉल करत नाही किंवा फाइल्स लिहीत नाही; मात्र तपासण्या आणि समस्यांच्या स्कीमा बदलू शकतात.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

फक्त README चे भाषांतर केल्यानंतर, पुनरावलोकनासाठी हाच व्याप्ती वापरा:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` फक्त यांचे पुनरावलोकन करते `README.md` कॉन्फिगर केलेल्या प्रत्येक स्रोत रूटखालील
यामध्ये कस्टम `groups` आणि आउटपुट डिरेक्टरींचाही समावेश होतो. इतर दस्तऐवज आणि नेस्टेड
README वगळले जातात. स्रोत README नसल्यास `ValueError`दाखवते; अयशस्वी
भाषांतर तपासण्यांमुळे त्रुटी दाखवते `RuntimeError`.

बेस रेफच्या तुलनेत बदललेल्या फाइल्सचेच पुनरावलोकन करा आणि GitHub-flavored आउटपुट छापा:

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

## कॉपी-पेस्ट API उदाहरणे

फाइल न लिहिता Markdown सामग्रीचे भाषांतर करा:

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

Markdown भाषांतर करताना फेन्स्ड, इंडेंट केलेला आणि इनलाइन कोड, HTTP(S) URL,
GitHub फ्रॅगमेंट डेस्टिनेशन्स, Markdown लिंक आणि प्रतिमांची डेस्टिनेशन्स, तसेच
`href`/`src` मॉडेलकडे मजकूर पाठवण्यापूर्वी HTML ॲट्रिब्यूट्स संरक्षित केले जातात. दिसणारी लिंक
लेबले, HTML मजकूर आणि आजूबाजूचा गद्य मजकूर भाषांतरयोग्य राहतो. पर्यावरण
चलांची नावे, शेल कमांड्स, फाइल पथ आणि प्रोग्रामिंग आयडेंटिफायर्स कोड
स्पॅनमध्ये ठेवा किंवा याद्वारे जतन करण्याच्या स्पष्ट सूचना द्या `context` किंवा
`context_file`.

Markdown लिंक्सचे भाषांतर करून त्या पुन्हा लिहा:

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

Python मधून रिपॉझिटरीचे भाषांतर करा:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

अनेक रूट्सचे भाषांतर करा:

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

शब्दकोशातील संज्ञा जतन करा:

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

## सार्वजनिक एंट्री पॉइंट्स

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

## कंटेंट भाषांतर API

एडिटर एक्स्टेन्शन, MCP टूल, नोटबुक प्रोसेसर किंवा कस्टम पाइपलाइन यांसारख्या, मेमरीमध्ये आधीपासून सामग्री असलेल्या इंटिग्रेशन्ससाठी कंटेंट भाषांतर API तयार केले आहेत.

| फंक्शन | इनपुट | आउटपुट | फाइल I/O | टिपा |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | नाही | असिंक्रोनस. फक्त Markdown सामग्रीचे भाषांतर करते. लिंक्स पुन्हा लिहीत नाही, मेटाडेटा लिहीत नाही किंवा अस्वीकरण जोडत नाही. |
| `translate_notebook_content` | Notebook JSON `str` किंवा `dict` | Notebook JSON `str` | नाही | असिंक्रोनस. Markdown सेल्सचे भाषांतर करते आणि Markdown नसलेले सेल्स जसेच्या तसे ठेवते. लिंक्स पुन्हा लिहीत नाही, मेटाडेटा लिहीत नाही किंवा अस्वीकरण जोडत नाही. |
| `translate_image_content` | प्रतिमेचा मार्ग | `PIL.Image.Image` | फक्त स्रोत प्रतिमा वाचतो | समकालिक. प्रतिमेतील मजकूर काढून त्याचे भाषांतर करते आणि नंतर रेंडर केलेली प्रतिमा परत करते. भाषांतरित प्रतिमेचा मेटाडेटा जतन करत नाही. |

`translate_markdown_content` आणि `translate_notebook_content` पर्यायी स्वीकारतात `source_path` त्यांच्या पर्यायांद्वारे. हा मार्ग अनुवादकाला संदर्भ म्हणून दिला जातो; भाषांतरानंतर प्रकल्प-विशिष्ट मार्गांमध्ये आवश्यक बदल करण्याची जबाबदारी कॉल करणाऱ्यांची असते.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

हेच पर्याय शब्दकोश म्हणूनही देता येतात:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## एजंट-सहाय्यित भाषांतर API

एजंट-सहाय्यित API, Co-op Translator मधून कॉन्फिगर केलेल्या LLM प्रदात्याला कॉल करत नाहीत. ते होस्ट एजंटकडून भाषांतर करून घेण्यासाठी Markdown किंवा नोटबुकचे तुकडे तयार करतात, आणि नंतर भाषांतरित तुकड्यांमधून अंतिम मजकूर पुन्हा तयार करतात.

| फंक्शन | उद्देश |
| --- | --- |
| `start_markdown_agent_translation` | तुकडे, प्रॉम्प्ट आणि पुनर्रचना स्थिती असलेले स्वयंपूर्ण Markdown जॉब परत करते. |
| `finish_markdown_agent_translation` | जॉब आणि होस्ट-एजंटने भाषांतर केलेल्या तुकड्यांमधून Markdown पुन्हा तयार करते. |
| `start_notebook_agent_translation` | होस्ट-एजंटकडून भाषांतरासाठी Markdown सेलचे तुकडे असलेला नोटबुक जॉब परत करते. |
| `finish_notebook_agent_translation` | कोड सेल, आउटपुट आणि मेटाडेटा जतन करून नोटबुक JSON पुन्हा तयार करते. |

हा कार्यप्रवाह मुख्यतः MCP होस्टसाठी आहे. Co-op Translator कडून प्रदाता कॉल व्यवस्थापित करून घ्यायचे असतील आणि उत्पादनासाठी रिपॉझिटरीचे भाषांतर करायचे असेल, तर वापरा `translate_markdown_content`, `translate_notebook_content`, किंवा `run_translation`.

## मार्ग पुनर्लेखन API

मार्ग पुनर्लेखन API भाषांतर करत नाहीत. कॉल करणाऱ्यांना स्रोत मार्ग, भाषांतरित लक्ष्य मार्ग आणि प्रकल्पाची रचना माहीत झाल्यानंतर ते दुवे आणि फ्रंटमॅटरमधील मार्ग अद्ययावत करतात.

| फंक्शन | व्याप्ती | टिपा |
| --- | --- | --- |
| `rewrite_markdown_paths` | Markdown मुख्य भाग आणि फ्रंटमॅटर | भाषांतरित लक्ष्याकरिता Markdown दुवे आणि समर्थित फ्रंटमॅटर मार्ग-फील्ड पुन्हा लिहिते. |
| `rewrite_notebook_paths` | नोटबुक JSON मधील Markdown सेल | प्रत्येक Markdown सेलवर Markdown मार्ग पुनर्लेखन लागू करते आणि Markdown नसलेले सेल बदलत नाही. |

हा `policy` आर्ग्युमेंटमध्ये पुढील फील्ड असलेला शब्दकोश देता येतो:

| फील्ड | आवश्यक | उद्देश |
| --- | --- | --- |
| `language_code` | होय | लक्ष्य भाषेचा कोड, उदाहरणार्थ `"ko"` किंवा `"pt-BR"`. |
| `root_dir` | नाही | स्रोत प्रकल्पाचे मूळ फोल्डर. डीफॉल्ट मूल्य `"."`. |
| `translations_dir` | नाही | मजकूर भाषांतर आउटपुट फोल्डर. डीफॉल्ट मूल्य `translations` अंतर्गत `root_dir`. |
| `translated_images_dir` | नाही | भाषांतरित प्रतिमा आउटपुट फोल्डर. डीफॉल्ट मूल्य `translated_images` अंतर्गत `root_dir`. |
| `translation_types` | नाही | सक्षम केलेले भाषांतर प्रकार. डीफॉल्टमध्ये Markdown, नोटबुक आणि प्रतिमा असतात. |
| `lang_subdir` | नाही | प्रत्येक भाषा फोल्डरमधील पर्यायी उपफोल्डर. |

## प्रकल्प भाषांतर पॅरामीटर्स

| पॅरामीटर | प्रकार | डीफॉल्ट | उद्देश |
| --- | --- | --- | --- |
| `language_codes` | `str` | आवश्यक | स्पेसने वेगळे केलेले लक्ष्य भाषा कोड, उदाहरणार्थ `"ko ja fr"`, किंवा `"all"`. उपनाम कोडचे प्रमाणित BCP 47 मूल्यांमध्ये रूपांतर केले जाते. |
| `root_dir` | `str` | `"."` | एकाच भाषांतर लक्ष्याकरिता प्रकल्पाचे मूळ फोल्डर. जेव्हा `root_dirs` किंवा `groups` दिलेले असतात, तेव्हा दुर्लक्षित केले जाते. |
| `source` | `str \| Path \| None` | `None` | याचे उपनाम `root_dir` एकाच भाषांतर लक्ष्याकरिता. |
| `update` | `bool` | `False` | निवडलेल्या भाषांसाठी आधीची भाषांतरे हटवून पुन्हा तयार करा. |
| `images` | `bool` | `False` | यासह प्रतिमा भाषांतर समाविष्ट करा [कॉन्फिगर केलेला प्रदाता](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Markdown भाषांतर समाविष्ट करा. |
| `notebook` | `bool` | `False` | Jupyter नोटबुक भाषांतर समाविष्ट करा. |
| `debug` | `bool` | `False` | डीबग लॉगिंग सक्षम करा. |
| `save_logs` | `bool` | `False` | DEBUG-स्तरीय लॉग फाइल्स मूळ `logs/` डिरेक्टरीमध्ये जतन करा. |
| `yes` | `bool` | `True` | प्रोग्रामॅटिक आणि CI वापरासाठी प्रॉम्प्टना स्वयंचलितपणे संमती द्या. |
| `add_disclaimer` | `bool` | `False` | भाषांतरित Markdown आणि नोटबुकमध्ये मशीन भाषांतराबाबतचे अस्वीकरण जोडा. |
| `translations_dir` | `str \| None` | `None` | सानुकूल मजकूर भाषांतर आउटपुट फोल्डर. सापेक्ष मार्ग प्रत्येक मूळ फोल्डरच्या संदर्भात सोडवले जातात. |
| `output` | `str \| Path \| None` | `None` | याचे उपनाम `translations_dir`. |
| `image_dir` | `str \| None` | `None` | सानुकूल भाषांतरित प्रतिमा आउटपुट फोल्डर. सापेक्ष मार्ग प्रत्येक मूळ फोल्डरच्या संदर्भात सोडवले जातात. |
| `root_dirs` | `Iterable[str] \| None` | `None` | समान आउटपुट सेटिंग्ज असलेली अनेक मूळ फोल्डर. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | स्पष्ट `(root_dir, translations_dir)` जोड्या. यांना प्राधान्य दिले जाते `root_dirs`. |
| `repo_url` | `str \| None` | `None` | README भाषा तक्त्याचे मार्गदर्शन रेंडर करताना वापरली जाणारी रिपॉझिटरी URL. |
| `glossaries` | `Iterable[str] \| None` | `None` | भाषांतरादरम्यान जसेच्या तसे ठेवायचे शब्दकोशातील शब्द. पुनरावृत्त आणि रिकामे शब्द सामान्यीकृत केले जातात. |
| `dry_run` | `bool` | `False` | फाइल न लिहिता भाषांतराचे प्रमाण अंदाजित करा आणि स्थलांतराच्या वर्तनाचे पूर्वावलोकन करा. |
| `concurrency` | `int` | `1` | एकाच वेळी जास्तीत जास्त मजकूर फाइल/प्रत्येक टप्प्यातील भाषा भाषांतरे. धन पूर्णांक असणे आवश्यक; प्रतिमा समांतरतेत बदल होत नाही. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Markdown तुकड्यांच्या पुनर्प्राप्तीसाठी पर्यायी Azure डिप्लॉयमेंट नावे आणि संपूर्ण रनसाठीचे बजेट. |
| `include` | `Iterable[str] \| None` | `None` | दिलेल्या कोणत्याही ग्लॉबशी जुळणारे स्रोत मार्ग समाविष्ट करा. |
| `exclude` | `Iterable[str] \| None` | `None` | दिलेल्या कोणत्याही ग्लॉबशी जुळणारे स्रोत मार्ग वगळा. निराकरण केलेला आउटपुट ट्री स्रोताच्या आत असल्यास तो नेहमी वगळला जातो. |
| `context` | `str \| None` | `None` | अनिवार्य वाक्यरचना नियमांनंतर लागू केलेले संज्ञावली आणि शैलीविषयक मार्गदर्शन. |
| `context_file` | `str \| Path \| None` | `None` | भाषांतर संदर्भ असलेली UTF-8 फाइल. जेव्हा `context` देखील सेट केलेले असते, तेव्हा फाइलमधील मजकूर त्यानंतर जोडला जातो. |
| `progress_callback` | `Callable \| None` | `None` | स्वीकारते `co-op.translation.event.v1` ऑब्जेक्ट्स. |
| `json_events_path` | `str \| Path \| None` | `None` | प्रगतीच्या घटना NDJSON म्हणून लिहिते. ड्राय रनदरम्यान निष्क्रिय असते. |
| `plan_json_path` | `str \| Path \| None` | `None` | एक `co-op.translation.plan.v1` योजना लिहिते, ड्राय रनदरम्यानही. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | वाढीव Markdown अद्यतनांसाठी पर्यायी स्वीकारलेला-बेसलाइन आणि उमेदवार-जतन अडॅप्टर. तो न दिल्यास विद्यमान संपूर्ण-फाइल वर्तन कायम राहते. |

## पुनरावलोकन पॅरामीटर्स

`run_review` जाणीवपूर्वक याच्याशी साम्य राखते `run_translation` स्वाक्षरी, जेणेकरून स्वयंचलन भाषांतर आणि पुनरावलोकन कार्यप्रवाहांमध्ये कमीत कमी शाखांसह बदलू शकेल.

| पॅरामीटर | प्रकार | डीफॉल्ट | उद्देश |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | पुनरावलोकनासाठी लक्ष्य भाषा फोल्डर. स्पेसने वेगळे केलेल्या स्ट्रिंग आणि पुनरावृत्तीस समर्थन आहे. `"all"` प्रत्येक सापडलेल्या भाषांतर भाषेचे पुनरावलोकन करते. |
| `root_dir` | `str` | `"."` | एकाच पुनरावलोकन लक्ष्याकरिता प्रकल्पाचे मूळ फोल्डर. जेव्हा `root_dirs` किंवा `groups` दिलेले असतात, तेव्हा दुर्लक्षित केले जाते. |
| `markdown` | `bool` | `False` | Markdown आणि MDX स्रोत फाइल्स समाविष्ट करा. |
| `notebook` | `bool` | `False` | Jupyter नोटबुक स्रोत फाइल्स समाविष्ट करा. |
| `images` | `bool` | `False` | भाषांतर पर्यायांशी सुसंगततेसाठी राखीव. Markdown मधून प्रतिमांचे दुवे तपासले जातात. |
| `translations_dir` | `str \| None` | `None` | सानुकूल मजकूर भाषांतर आउटपुट फोल्डर. सापेक्ष मार्ग प्रत्येक मूळ फोल्डरच्या संदर्भात सोडवले जातात. |
| `include` | `Iterable[str] \| None` | `None` | दिलेल्या कोणत्याही ग्लॉबशी जुळणारे स्रोत मार्ग समाविष्ट करा. |
| `exclude` | `Iterable[str] \| None` | `None` | दिलेल्या कोणत्याही ग्लॉबशी जुळणारे स्रोत मार्ग वगळा. आतला आउटपुट ट्री आपोआप वगळला जातो. |
| `root_dirs` | `Iterable[str] \| None` | `None` | समान आउटपुट सेटिंग्ज असलेली अनेक मूळ फोल्डर. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | स्पष्ट `(root_dir, translations_dir)` जोड्या. यांना प्राधान्य दिले जाते `root_dirs`. |
| `changed_from` | `str \| None` | `None` | बदललेल्या स्रोत फाइल्सपुरते पुनरावलोकन मर्यादित करण्यासाठीचा Git ref. |
| `readme_only` | `bool` | `False` | फक्त पुनरावलोकन करा `README.md` प्रत्येक स्रोत मूळ फोल्डरमधील. स्रोत README नसल्यास `ValueError`. |
| `output_format` | `str` | `"text"` | पुनरावलोकन आउटपुट स्वरूप. समर्थित मूल्ये `"text"`, `"github"`, आणि `"json"`. |
| `fail_on_warnings` | `bool` | `False` | त्रुटींव्यतिरिक्त इशाऱ्यांनाही अपयश समजा. |
| `debug` | `bool` | `False` | डीबग लॉगिंग सक्षम करा. |
| `save_logs` | `bool` | `False` | DEBUG-स्तरीय लॉग फाइल्स मूळ `logs/` डिरेक्टरीमध्ये जतन करा. |

यांपैकी काहीही `markdown`, `notebook`, किंवा `images` सेट केलेले नसल्यास, लागू असेल तिथे API Markdown, नोटबुक आणि प्रतिमांच्या दुव्यांच्या संदर्भांचे पुनरावलोकन करते. पुनरावलोकन LLM प्रदात्याला कॉल करत नाही आणि API की आवश्यक नसतात.

JSON पुनरावलोकन आउटपुटमध्ये `co-op.translation.verification.v1`वापरले जाते. त्यात पुढील माहिती नोंदवली जाते:
निराकरण केलेल्या स्रोत फाइल्स आणि भाषा, स्थिती व समस्यांची संख्या, तसेच
स्रोताची अद्ययावतता, Markdown रचना, मजकूर पूर्ण असल्याचा अंदाज, संरक्षित
लिटरल आणि दुवे यांसाठीची बूलियन मूल्ये; त्यानंतर संरचित समस्या नोंदी. हरवलेले ब्लॉक,
डुप्लिकेट ब्लॉक आणि संशयास्पदरीत्या भाषांतर न झालेला मजकूर शोधण्यासाठी निर्धारक
तर्कनियम वापरले जातात. या तपासण्यांमुळे संभाव्य नुकसान किंवा वगळलेला मजकूर आढळतो; त्या
भाषिक अचूकता किंवा शैलीची गुणवत्ता मोजत नाहीत.

## कॉन्फिगरेशन आवश्यकता

प्रदाता-आधारित भाषांतर API वापरून भाषांतर करण्यापूर्वी प्रदाता कॉन्फिगर करणे आवश्यक आहे:

- Markdown आणि नोटबुक भाषांतरासाठी LLM प्रदाता आवश्यक आहे. Azure OpenAI, OpenAI किंवा Anthropic कॉन्फिगर करा.
- प्रतिमा भाषांतरासाठी [कॉन्फिगर केलेला प्रतिमा प्रदाता](configuration.md#azure-ai-vision).
- `run_translation` प्रकल्प भाषांतर सुरू होण्यापूर्वी हलक्या स्वरूपाच्या कनेक्टिव्हिटी तपासण्या करते.
- एजंट-सहाय्यित `start_*_agent_translation` आणि `finish_*_agent_translation` API, Co-op Translator च्या LLM प्रदात्यांना कॉल करत नाहीत. होस्ट अनुप्रयोग किंवा MCP एजंट तयार केलेल्या तुकड्यांचे भाषांतर करतो.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, आणि `run_review` निश्चित स्वरूपाचे असून त्यांना प्रदाता क्रेडेन्शियल्सची आवश्यकता नसते.

आवश्यक Azure OpenAI व्हेरिएबल्स:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

आवश्यक OpenAI व्हेरिएबल्स:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

आवश्यक Anthropic व्हेरिएबल्स:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` आणि `ANTHROPIC_MAX_TOKENS` Co-op Translator 0.22.0 पासून सर्व प्रदात्यांसाठी Microsoft Agent Framework हे डीफॉल्ट मॉडेल क्लायंट आहे. Semantic Kernel तात्पुरते निवडता येते `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, परंतु तसे केल्यास अवमूल्यनाची चेतावणी दिली जाते; टप्प्याटप्प्याने काढून टाकण्याच्या योजनेसाठी पहा [कॉन्फिगरेशन](configuration.md#model-client-backend) .

प्रतिमांसाठी डीफॉल्ट [Azure OpenAI वरील GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)आहे. त्याऐवजी स्वतंत्र OCR वापरण्यासाठी Document Intelligence Read पुढीलप्रमाणे कॉन्फिगर करा.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` निश्चित असते आणि यासाठी LLM किंवा Azure AI Vision कॉन्फिगरेशनची आवश्यकता नसते.

## वर्तनाविषयीच्या नोंदी

- सामग्री अनुवाद API अनुवादाला प्रकल्पाच्या पथांमध्ये बदल करण्यापासून वेगळे ठेवतात. कॉल करा `rewrite_markdown_paths` किंवा `rewrite_notebook_paths` अनुवादित सामग्रीतील प्रकल्प-सापेक्ष दुवे लक्ष्य स्थानानुसार समायोजित करायचे असतील तेव्हा स्पष्टपणे कॉल करा.
- प्रकल्प ऑर्केस्ट्रेशन API सामग्री अनुवादाभोवती प्रकल्प-संबंधित वर्तन जोडतात; यात फाइल शोधणे, लेखन, पथांमध्ये बदल, मेटाडेटा, स्वच्छता आणि ऐच्छिक अस्वीकरणे यांचा समावेश होतो.
- `run_translation` CLI द्वारे वापरल्या जाणाऱ्या त्याच Rich-आधारित रिपोर्टरद्वारे प्रगती आणि अंदाजाचा सारांश दाखवते. परस्परसंवादी नसलेले आउटपुट साध्या मजकुरात दाखवले जाते.
- `dry_run=True` व्हर्च्युअल README अद्यतने वापरून अंदाज काढते, पण README किंवा अनुवाद फाइल्स लिहित नाही.
- `groups` क्रमाने प्रक्रिया केली जातात. काम सुरू होण्यापूर्वी एकत्रित अंदाज दाखवला जातो.
- प्रतिमा अनुवाद निवडल्यास, अनुवाद सुरू होण्यापूर्वी Vision कॉन्फिगरेशन नसल्यास त्रुटी दिली जाते.
- उपनामावर आधारित विद्यमान भाषा फोल्डर शोधले जातात आणि प्रक्रियेचा भाग म्हणून त्यांची प्रमाणित भाषा फोल्डर नावांमध्ये स्थलांतर करता येते.
- `run_review` अनुवादित फाइल्स नसणे, अनुवाद मेटाडेटा नसणे किंवा कालबाह्य असणे, चुकीचे Markdown फ्रंटमॅटर/कोड फेन्स आणि अवैध अनुवादित नोटबुक JSON असल्यास अपयशी ठरते.
- `run_review` स्थानिक Markdown आणि प्रतिमा दुव्यांची लक्ष्ये नसल्यास, पूर्वनिर्धारितपणे त्याबद्दल चेतावणी देते.

## अंतर्गत कॉल पथ

API CLI द्वारे वापरल्या जाणाऱ्या त्याच मुख्य अंमलबजावणीकडे सोपवते:

अनुवाद:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, किंवा `translate_image_content` मेमरीतील अनुवादासाठी.
2. `co_op_translator.api.translation.rewrite_markdown_paths` किंवा `rewrite_notebook_paths` स्पष्ट पथ-पश्चात प्रक्रियेसाठी.
3. `co_op_translator.api.translation.run_translation` संपूर्ण प्रकल्प ऑर्केस्ट्रेशनसाठी.
4. `co_op_translator.config.Config`, `LLMConfig`, आणि `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Markdown, नोटबुक आणि प्रतिमांसाठी खास प्रकल्प अनुवाद मिक्सिन्स.
8. खालील Markdown, नोटबुक, मजकूर आणि प्रतिमा अनुवादक `co_op_translator.core`.

पुनरावलोकन:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. खालील निश्चित तपासण्या `co_op_translator.review.checks`

खालील वर्ग देखभाल करणाऱ्यांसाठी उपयुक्त आहेत, परंतु पॅकेज-स्तरीय स्थिर API म्हणून निर्यात केलेले नाहीत.

| वर्ग | मॉड्यूल | जबाबदारी |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | प्रकल्प-स्तरीय अनुवाद, निर्देशिका व्यवस्थापन, प्रत्येक भाषेसाठी मेटाडेटाचे सामान्यीकरण आणि Markdown, नोटबुक व प्रतिमा अनुवादकांकडे काम सोपवणे यांचा समन्वय साधतो. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Markdown, नोटबुक, प्रतिमा, कालबाह्य घटक शोधणे आणि अनुवाद मेटाडेटा अद्ययावत करणे यांसाठीची असिंक्रोनस फाइल प्रक्रिया करतो. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Markdown फाइल वाचणे, सामग्रीचा अनुवाद, पथांमध्ये बदल, मेटाडेटा, अस्वीकरणे आणि लेखन यांचा समन्वय साधतो. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | नोटबुक फाइल वाचणे, Markdown सेल्सचा अनुवाद, पथांमध्ये बदल, मेटाडेटा, अस्वीकरणे आणि लेखन यांचा समन्वय साधतो. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | स्रोत प्रतिमा शोधणे, प्रतिमांचा अनुवाद, आउटपुट पथ, मेटाडेटा आणि लेखन यांचा समन्वय साधतो. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | अनुवादित Markdown जोड्या शोधतो, अनुवादाच्या गुणवत्तेचे मूल्यमापन करतो आणि कमी-विश्वास दुरुस्ती प्रक्रियांसाठी विश्वास-पातळीचे मेटाडेटा वाचतो. |
| `ReviewRunner` | `co_op_translator.review.runner` | स्रोत फाइल्स, लक्ष्य भाषा आणि कॉन्फिगर केलेल्या अनुवाद मूळ निर्देशिकांमध्ये निश्चित पुनरावलोकन तपासण्यांचा समन्वय साधतो. |
| `ReviewTarget` | `co_op_translator.review.targets` | स्रोत मूळ निर्देशिका आणि त्या निर्देशिकेसाठी पुनरावलोकन केलेली अनुवाद आउटपुट निर्देशिका यांचे वर्णन करतो. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | जुने उपनाव भाषा फोल्डर शोधतो आणि प्रमाणित BCP 47 फोल्डर स्थलांतर योजना तयार करतो. |
| `Config` | `co_op_translator.config.base_config` | लोड करतो `.env` फाइल्स आणि आवश्यक LLM तसेच ऐच्छिक Vision प्रदाते कॉन्फिगर केले आहेत का ते तपासतो. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Azure OpenAI, OpenAI किंवा Anthropic आपोआप शोधतो, आवश्यक पर्यावरण चलांची वैधता तपासतो आणि प्रदात्याच्या कनेक्टिव्हिटी चाचण्या चालवतो. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | निवडलेला प्रतिमा प्रदाता शोधतो आणि प्रतिमा अनुवादासाठी कनेक्टिव्हिटी चाचण्या चालवतो. |
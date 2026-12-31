# Python API

நிலையான பொது Python API ஏற்றுமதி செய்யப்படுவது `co_op_translator.api`இலிருந்து. பெரும்பாலான ஒருங்கிணைப்புகள் இந்தப் பணிப்பாய்வுகளில் ஒன்றைப் பயன்படுத்துகின்றன:

| சூழல் | இதைப் பயன்படுத்த வேண்டிய நிலை | முக்கிய API-கள் |
| --- | --- | --- |
| தனிப்பட்ட கோப்புகள் அல்லது ஆவணங்களை மொழிபெயர்த்தல் | உங்கள் பயன்பாடு மூல உள்ளடக்கத்தைப் படித்து, மொழிபெயர்ப்புக்காக Co-op Translator-ஐ அழைத்து, முடிவை எங்கு சேமிப்பது என்பதைத் தீர்மானிக்கிறது. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| ஹோஸ்ட் ஏஜென்ட் மொழிபெயர்ப்புக்கான உள்ளடக்கத்தைத் தயாரித்தல் | உங்கள் MCP ஹோஸ்ட் அல்லது பயன்பாட்டு மாதிரி துண்டுகளை மொழிபெயர்க்கும்; அதேவேளை Co-op Translator துண்டாக்குதல் மற்றும் மறுகட்டமைப்பைக் கையாளும். | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| முழுக் களஞ்சியத்தையும் மொழிபெயர்த்தல் | CLI போலவே Python API செயல்பட்டு, கோப்புகளைக் கண்டறிதல், வெளியீட்டுப் பாதைகள், மெட்டாடேட்டா, சுத்தம் செய்தல் மற்றும் எழுதுதல் ஆகியவற்றைக் கையாள வேண்டும். | `run_translation` |

கீழ்நிலைத் தொகுதிகளில் பெரும்பாலானவை `core`, `config`, `review`மற்றும் `utils` இந்த API நுழைவுப் புள்ளிகள் பயன்படுத்தும் செயலாக்க விவரங்கள்.

MCP கிளையண்டுகள் இதே பொது API-ஐ [MCP Server](mcp.md)வழியாகப் பயன்படுத்துகின்றன. Python-ஐ நேரடியாக அழைக்கும்போது இந்தப் பக்கத்தைப் பயன்படுத்தவும்; Co-op Translator-ஐ ஏஜென்ட் அல்லது திருத்தியில் வழங்கும்போது MCP வழிகாட்டியைப் பயன்படுத்தவும். CLI, Python API, MCP ஆகியவற்றில் எதைத் தேர்வுசெய்வது என முடிவெடுக்கிறீர்கள் என்றால், இதிலிருந்து தொடங்குங்கள்: [உங்கள் பணிப்பாய்வைத் தேர்ந்தெடுக்கவும்](workflows.md).

## முதல் முறை API பணிப்பாய்வு

Python குறியீட்டிலிருந்து Co-op Translator-ஐ அழைக்கிறீர்கள் என்றால், இங்கே தொடங்குங்கள்:

1. விவரிக்கப்பட்டுள்ளபடி LLM வழங்குநரை உள்ளமைக்கவும் [உள்ளமைவு](configuration.md)ஹோஸ்ட்-ஏஜென்ட் மொழிபெயர்ப்புக்காக Markdown அல்லது notebook துண்டுகளை மட்டும் தயாரிக்கிறீர்கள் என்றால் தவிர.
2. உங்கள் பயன்பாடு கோப்பு/I/O-ஐக் கையாளுமா என்பதைத் தீர்மானிக்கவும்.
3. உங்கள் பயன்பாடு தனிப்பட்ட கோப்புகளைப் படித்து எழுதும்போது உள்ளடக்க API-களைப் பயன்படுத்தவும்.
4. பயன்படுத்தவும் `run_translation` CLI போல Co-op Translator ஒரு களஞ்சியத்தைச் செயலாக்க வேண்டுமெனில்.
5. பயன்படுத்தவும் `run_review` தானியக்கச் செயல்பாட்டில் நிர்ணயமான சரிபார்ப்புகள் தேவைப்பட்டால், மொழிபெயர்ப்புக்குப் பிறகு.

| நோக்கம் | தொடங்குவதற்கான API |
| --- | --- |
| ஒரு Markdown உரைச்சரத்தை அல்லது கோப்பை மொழிபெயர்த்தல் | `translate_markdown_content` |
| ஒரு notebook தரவுத்தொகுப்பை மொழிபெயர்த்தல் | `translate_notebook_content` |
| ஒரு படத்தை மொழிபெயர்த்தல் | `translate_image_content` |
| Markdown அல்லது notebook துண்டுகளை ஹோஸ்ட் ஏஜென்ட் மூலம் மொழிபெயர்த்தல் | `start_markdown_agent_translation` அல்லது `start_notebook_agent_translation` |
| வெளியீட்டுப் பாதையைத் தேர்ந்தெடுத்த பிறகு மொழிபெயர்க்கப்பட்ட இணைப்புகளை மீளெழுதுதல் | `rewrite_markdown_paths` அல்லது `rewrite_notebook_paths` |
| முழுக் களஞ்சியத்தையும் மொழிபெயர்த்தல் | `run_translation` |
| மொழிபெயர்க்கப்பட்ட வெளியீட்டை மதிப்பாய்வு செய்தல் | `run_review` |

## சூழல் 1: தனிப்பட்ட கோப்புகள் அல்லது ஆவணங்களை மொழிபெயர்த்தல்

ஏற்கெனவே ஒரு கோப்பு, திருத்தி இடையகம், notebook தரவுத்தொகுப்பு, MCP கோரிக்கை அல்லது தனிப்பயன் குழாய்வழி உள்ளீடு இருந்தால் இந்தப் பணிப்பாய்வைப் பயன்படுத்தவும். உங்கள் குறியீடு கோப்பு I/O-ஐக் கையாளும்:

1. மூல உள்ளடக்கத்தைப் படிக்கவும்.
2. உள்ளடக்க மொழிபெயர்ப்பு API-ஐ அழைக்கவும்.
3. மொழிபெயர்க்கப்பட்ட உள்ளடக்கம் திட்ட மொழிபெயர்ப்பு கோப்புறையில் எழுதப்படுமெனில், விருப்பத்திற்கேற்ப பாதை மீளெழுதும் API-ஐ அழைக்கவும்.
4. உங்கள் பயன்பாட்டிலிருந்து முடிவைச் சேமிக்கவும் அல்லது திருப்பியளிக்கவும்.

உள்ளடக்க மொழிபெயர்ப்பு API-கள் திட்டக் கோப்புகளைக் கண்டறியாது, மெட்டாடேட்டாவை எழுதாது, மறுப்புரைகளைச் சேர்க்காது, இணைப்புகளைத் தானாக மீளெழுதாது.

### Markdown கோப்பு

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

மொழிபெயர்க்கப்பட்ட Markdown, Co-op Translator திட்ட அமைப்பில் இருக்காது என்றால், `rewrite_markdown_paths` ஐத் தவிர்த்து மொழிபெயர்க்கப்பட்ட உரைச்சரத்தை நேரடியாகச் சேமிக்கவும்.

### Notebook கோப்பு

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

`translate_notebook_content` Markdown கலங்களை மொழிபெயர்த்து, Markdown அல்லாத கலங்களை அப்படியே வைத்திருக்கும். பாதை மீளெழுதுதல் Markdown கலங்களுக்கு மட்டுமே பொருந்தும்.

### படக் கோப்பு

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

`translate_image_content` மூலப் படத்தைப் படித்து, வழங்கப்பட்ட `PIL.Image.Image`ஐத் திருப்பியளிக்கும். இது மொழிபெயர்க்கப்பட்ட பட மெட்டாடேட்டாவை எழுதாது.

## சூழல் 2: முழுக் களஞ்சியத்தையும் மொழிபெயர்த்தல்

Python API, `translate` CLI `run_translation` போலச் செயல்பட வேண்டுமெனில் இந்தப் பணிப்பாய்வைப் பயன்படுத்தவும். ஆதரிக்கப்படும் கோப்புகளைக் கண்டறிந்து, தேர்ந்தெடுக்கப்பட்ட உள்ளடக்க வகைகளை மொழிபெயர்த்து, பாதைகளை மீளெழுதி, வெளியீட்டுக் கோப்புகளை எழுதி, மெட்டாடேட்டாவைப் புதுப்பித்து, சுத்தம் செய்தல் போன்ற மொழிபெயர்ப்பு பராமரிப்புப் பணிகளையும் செய்கிறது.

`run_translation` திட்டத்தின் ஒருங்கிணைப்புக்கான விருப்பமான நுழைவுப் புள்ளியாகும். `translate_project` அதே நடத்தையுடன் பொருந்துதன்மை மாற்றுப்பெயராக ஏற்றுமதி செய்யப்படுகிறது.

தற்போதைய களஞ்சியத்தில் உள்ள Markdown கோப்புகளை கொரிய மற்றும் ஜப்பானிய மொழிகளில் மொழிபெயர்க்கவும்:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

குறிப்பிட்ட திட்ட மூலத்திலிருந்து notebook-களை மட்டும் மொழிபெயர்க்கவும்:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

கோப்புகளை எழுதாமல், மொழிபெயர்ப்பின் அளவை முன்னோட்டமாகப் பார்க்கவும்:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

ஏஜென்ட் இயக்கத்திற்கான வெளிப்படையான மூலம், வெளியீடு, கண்டறிதல் மற்றும் சூழல் அமைப்புகளைப் பயன்படுத்தவும்:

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

`source` மற்றும் `output` என்பவை இதற்கான மாற்றுப்பெயர்கள்: `root_dir` மற்றும் `translations_dir`.
பகிரப்பட்ட பாதை தீர்வி, மூலத்துக்குள் அமைந்துள்ள வெளியீட்டு கோப்பகத்தைத் தானாக விலக்குகிறது.
சூழல் உரைச்சரம் அல்லது UTF-8 சூழல் கோப்பு,
கட்டாய தொடரியல் பாதுகாப்பு விதிகளுக்குப் பிறகும் மூல உள்ளடக்கத்திற்கு முன்பும் சேர்க்கப்படும்.

ஒவ்வொரு மொழிபெயர்ப்பு நிலையிலும் உரைக் கோப்புகளை ஒரே நேரத்தில் மொழிபெயர்க்கவும்:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` நேர்மறை முழு எண்ணாக இருக்க வேண்டும்; இயல்புநிலை `1`. இது செயலில் உள்ள
கோப்பு/மொழிப் பணிகளின் எண்ணிக்கையைக் கட்டுப்படுத்தும்; காலாவதியான மொழிபெயர்ப்புகளும் README-மட்டும் உள்ள மொழிகளும் இதில் அடங்கும்.
படங்கள் அவற்றின் தற்போதைய ஒரேநேரச் செயலாக்கத்தைத் தக்கவைக்கும்; மூலங்களும் குழுக்களும் இன்னும்
வரிசையாகவே இயங்கும். உங்கள் வழங்குநரின் ஒதுக்கீடுகளுக்குப் பொருந்தும் வரம்பைத் தேர்ந்தெடுக்கவும்; இது ஒரு
நிமிடத்திற்கான கோரிக்கை விகிதக் கட்டுப்படுத்தி அல்ல. பணிகள் ஒழுங்கற்ற வரிசையில் முடிந்தாலும், முடிவுகள் அவற்றின் உள்ளீட்டு
கோப்பு/மொழி இணைப்புடன் தொடர்புடையதாகவே இருக்கும்.

ஒருங்கிணைப்புக்காகக் கட்டமைக்கப்பட்ட முன்னேற்ற நிகழ்வுகளைப் பதிவு செய்யவும்:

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

நிகழ்வுகள் பதிப்பிடப்பட்ட திட்டவடிவமான `co-op.translation.event.v1`ஐப் பயன்படுத்துகின்றன. ஒருங்கிணைப்புகள்
போன்ற நிலையான புலங்களையும் `type` மற்றும் `stage_key`ஆகியவற்றையும் சார்ந்திருக்க வேண்டும்; மனிதர்கள் பார்க்கும்
கன்சோல் உரையையோ `stage_label`ஐயோ அல்ல. ஒவ்வொரு நிகழ்விலும் `schema`, `type`,
`run_id`மற்றும் `timestamp`இருக்கும்; வகைக்கே உரிய புலங்களில் கோப்பு மற்றும் மொழி,
மீள்முயற்சி தொகுதி மற்றும் முயற்சி, நிலை முன்னேற்றம், மதிப்பீடுகள், இறுதியாக மொழிபெயர்க்கப்பட்ட மற்றும்
தோல்வியடைந்த எண்ணிக்கைகள் அடங்கும். நிகழ்வுகளில் வழங்குநர் சான்றுகள், தூண்டல்கள் அல்லது
மொழிபெயர்க்கப்பட்ட ஆவண உள்ளடக்கங்கள் இடம்பெறாது.

எப்போது `plan_json_path` அமைக்கப்படுகிறதோ, திட்டம்
`co-op.translation.plan.v1`ஐப் பயன்படுத்தும். தீர்மானிக்கப்பட்ட பாதைகள், சேர்த்தல் மற்றும் விலக்கல்
முறைகள், மொழிகள், புதிய/காலாவதியான/தற்போதைய கோப்பு-மொழி இணைப்புகள், மதிப்பீடுகள் மற்றும்
வழங்குநர் அணுகல் தேவையா என்பதையும் பதிவு செய்கிறது. பல-மூலத் திட்டத்தில், ஒவ்வொரு மூலத்திற்குமான பதிவுகள் கொண்ட `plans`
வரிசை இருக்கும்.

ஒரே அழைப்பில் பல உள்ளடக்க மூலங்களை மொழிபெயர்க்கவும்:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

வெளிப்படையான வெளியீட்டுக் குழுக்களில் மொழிபெயர்ப்புகளை எழுதவும்:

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

ஒவ்வொரு மொழியிலும் உள்ளமைந்த துணைக் கோப்பகம் இருக்க வேண்டுமெனில், ஒவ்வொரு மொழிக்கும் தனித்த இடமாற்றுப் பெயரைப் பயன்படுத்தவும்:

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

இவற்றில் எதுவும் `markdown`, `notebook`அல்லது `images` அமைக்கப்படவில்லை என்றால், API ஆதரிக்கப்படும் அனைத்து வகைகளையும் மொழிபெயர்க்கும்: Markdown, notebook-கள் மற்றும் படங்கள்.

<a id="configure-markdown-recovery-models"></a>

**Markdown மீட்பு மாதிரிகளை உள்ளமைத்தல்**

Python மொழிபெயர்ப்பு இயக்கத்திற்கான முதன்மை மற்றும் மீட்பு மாதிரிகளைத் தேர்வுசெய்ய, முதலில் உள்ளமைக்கப்பட்ட Azure OpenAI வளத்திலிருந்து வரிசைப்படுத்தல் பெயர்களை வழங்கவும்.
முதன்மை வரிசைப்படுத்தல், துண்டின் வெளியீட்டுச் சரிபார்ப்புகளில் இரண்டு முறை தோல்வியடைந்தால், அந்தத் துண்டுக்கு Co-op Translator மீட்பு வரிசைப்படுத்தலை ஒருமுறை பயன்படுத்தும்.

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

முதன்மை வரிசைப்படுத்தல், துண்டின் வெளியீட்டுச் சரிபார்ப்புகளில் இரண்டு முறை தோல்வியுற்றால், Co-op
Translator அந்தத் துண்டுக்கு மீட்பு வரிசைப்படுத்தலை ஒருமுறை பயன்படுத்தும். மொழிபெயர்ப்பி
துண்டின் தொடக்கத்தைச் சரிபார்த்திருந்தால், விடுபட்ட பகுதியை மட்டுமே அனுப்பும். இந்த வரம்பு
இந்த இயக்கத்தில் உள்ள அனைத்து கோப்புகள் மற்றும் குழுக்களுக்கும் பொருந்தும். பல மொழிகள்
கோரப்பட்டால், வரம்பு சமமாகப் பகிரப்படும்; கூடுதல் அழைப்புகள் கோரிக்கை
வரிசைப்படி ஒதுக்கப்படும். மொழிகளின் எண்ணிக்கை வரம்பை விட அதிகமாக இருந்தாலும், இயக்கத்தில் வரம்பு மீதமிருக்கும் வரை ஒவ்வொரு மொழியும்
ஒரு அழைப்பைப் பயன்படுத்தலாம்.

இணைப்பு அல்லது குறியீட்டு இடமமைப்பு சரிபார்ப்பு தோல்வியடையும்போது, மீள்முயற்சி திருத்தக்கூடிய
உரைத் துண்டுகளை மொழிபெயர்த்து, அவற்றை அசல் Markdown-இல் மீண்டும் அமைத்து, முடிவைச் சரிபார்க்கும்.
Markdown மாதிரி வழிமாற்றம் வெளிப்படையாக அமைக்கப்பட்டால், சரிபார்ப்பு ஒவ்வொரு வரியிலும் பாதுகாக்கப்பட்ட இணைப்பு மற்றும் குறியீட்டு குறியீடுகளின் அசல்
வரிசையைத் தக்கவைத்து, அந்தக் குறியீடுகளுக்கு வெளியே புதிதாக அறிமுகப்படுத்தப்பட்ட
Markdown குறியீட்டை நிராகரிக்கும்.

### மொழிபெயர்ப்பு நிலை வழங்குநரைக் கொண்டு ஏற்றுக்கொள்ளப்பட்ட மனிதத் திருத்தங்களைப் பாதுகாத்தல்

இயல்பாக, Co-op Translator கோப்பு அளவில் மீண்டும் தொடங்கும். பொருந்தும் மூல ஹாஷ்களைக் கொண்ட
முடிக்கப்பட்ட கோப்புகள் தவிர்க்கப்படும்; தோல்வியுற்ற கோப்புகள் அடுத்த இயக்கத்தில் மீண்டும் முயற்சிக்கப்படும். Markdown மூலம் பழையதாக இருந்தால்,
மொழிபெயர்க்கப்பட்ட முழுக் கோப்பும் மீண்டும் உருவாக்கப்படும்.
தொடர்ந்து சேமிக்கப்படும் தொகுதி-நிலை மீள்தொடக்க நிலை தற்போது கிடைக்கவில்லை. ஹோஸ்ட் செய்யப்பட்ட
ஒருங்கிணைப்புகள் விருப்பத்திற்கேற்ப `TranslationStateProvider` ஐ வழங்கி, மாறாத மூலத்
தொகுதிகளில் உள்ள மனிதத் திருத்தங்களைப் பாதுகாக்கலாம்.

வழங்குநர், கடைசியாக ஏற்றுக்கொள்ளப்பட்ட மூல/இலக்கு இணைப்பை வழங்கி, ஒவ்வொரு புதிய
முன்மொழிவையும் பதிவு செய்கிறது. ஏற்றுக்கொள்வது ஒருங்கிணைப்பின் பொறுப்பு—எடுத்துக்காட்டாக, மொழிபெயர்ப்பு pull request இணைக்கப்பட்ட
பிறகு:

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

செல்லுபடியாகும் ஏற்றுக்கொள்ளப்பட்ட அடிப்படை கொண்ட Markdown கோப்புகளுக்கு, Co-op Translator
மேல்நிலை Markdown தொகுதிகளைப் பொருத்துகிறது. மாறாத மூலத் தொகுதிகளுக்கு, மனிதர்கள் செய்த திருத்தங்கள் உட்பட, தற்போதைய மொழிபெயர்க்கப்பட்ட
தொகுதிகள் மீண்டும் பயன்படுத்தப்படும்; மாற்றப்பட்ட அல்லது சேர்க்கப்பட்ட மூலத் தொகுதிகள் மொழிபெயர்ப்புக்கு அனுப்பப்படும்;
நீக்கப்பட்ட மூலத் தொகுதிகள் அகற்றப்படும். பொருத்தம் தெளிவற்றதாக இருந்தால்,
இலக்கு அமைப்பு மாறியிருந்தால், தொகுதி மொழிபெயர்ப்பு செல்லாததாக இருந்தால் அல்லது அடிப்படை எதுவும்
இல்லாவிட்டால், Co-op Translator பாதுகாப்பாக, ஏற்கெனவே உள்ள முழுக் கோப்பு
மொழிபெயர்ப்புப் பாதைக்குத் திரும்பும்.

இந்த API ஆவண மொழிபெயர்ப்பு நிலையைச் சேமிக்கிறது; ஆவணங்கள் முழுவதும் பகிரப்படும் சொற்றொடர் அல்லது
பகுதி மொழிபெயர்ப்பு நினைவகத்தை அல்ல. தற்போது இது Markdown திட்ட
மொழிபெயர்ப்புக்கு மட்டுமே பொருந்தும். Notebook மற்றும் படங்களின் நடத்தை மாறாது. இதை வழங்குவது `update=True`
முழுமையாக மீண்டும் உருவாக்குமாறு கோருகிறது.

ஒன்று அல்லது அதற்கு மேற்பட்ட கோப்புகளை மொழிபெயர்க்க முடியாவிட்டால், `run_translation` திட்டப் பணிப்பாய்வு முடிந்த பிறகு
`PartialTranslationError` வெற்றிகரமான இயக்கமாக, வெளியீடு விடுபட்ட நிலையிலும் தெரிவிப்பதற்குப் பதிலாக, ஒரு
எறியும். அதன் `translated`, `failed`,
மற்றும் `errors` புலங்கள் பகுதி முடிவை விவரிக்கும். ஒருங்கிணைப்புகள் தோல்வியடைந்த கோப்புகளுக்கான முந்தைய ஏற்றுக்கொள்ளப்பட்ட மொழிபெயர்ப்பு நிலையைத்
தக்கவைத்திருக்க வேண்டும்.

## மொழிபெயர்க்கப்பட்ட வெளியீட்டை மதிப்பாய்வு செய்தல்

`run_review` LLM அல்லது Vision சான்றுகள் இன்றி நிர்ணயமான மொழிபெயர்ப்புச் சரிபார்ப்புகளை இயக்குகிறது.

!!! குறிப்பு “Beta”
    `run_review` ஒரு பீட்டா நிர்ணயமான மதிப்பாய்வு API ஆகும். இது மாதிரி வழங்குநர்களை அழைக்கவோ கோப்புகளை எழுதவோ செய்யாது; ஆனால் சரிபார்ப்புகளும் சிக்கல் திட்டவடிவங்களும் மாறக்கூடும்.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

README-மட்டும் மொழிபெயர்ப்புக்குப் பிறகு, மதிப்பாய்வுக்கும் அதே வரம்பைப் பயன்படுத்தவும்:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` மதிப்பாய்வு செய்வது `README.md` உள்ளமைக்கப்பட்ட ஒவ்வொரு மூலத்திற்குக் கீழும் உள்ளவற்றை மட்டும்;
தனிப்பயன் `groups` மற்றும் வெளியீட்டுக் கோப்பகங்கள் உட்பட. பிற ஆவணங்களும் உள்ளமைந்த
README-களும் விலக்கப்படும். மூல README இல்லையெனில் `ValueError`எறியப்படும்; தோல்வியடைந்த
மொழிபெயர்ப்புச் சரிபார்ப்புகள் `RuntimeError`.

அடிப்படை ref-உடன் ஒப்பிடும்போது மாற்றப்பட்ட கோப்புகளை மட்டும் மதிப்பாய்வு செய்து, GitHub-flavored வெளியீட்டை அச்சிடவும்:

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

## நகலெடுத்து ஒட்டக்கூடிய API எடுத்துக்காட்டுகள்

கோப்புகளை எழுதாமல் Markdown உள்ளடக்கத்தை மொழிபெயர்க்கவும்:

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

Markdown மொழிபெயர்ப்பு, உரையை மாதிரிக்கு அனுப்புவதற்கு முன், வேலியிடப்பட்ட, உள்தள்ளப்பட்ட மற்றும் உள்ளமைந்த குறியீடு, HTTP(S) URL-கள்,
GitHub துண்டு இலக்குகள், Markdown இணைப்பு மற்றும் பட இலக்குகள், HTML பண்புக்கூறுகள் ஆகியவற்றைப் பாதுகாக்கிறது. காணக்கூடிய இணைப்பு
`href`/`src` லேபிள்கள், HTML உரை மற்றும் அதைச் சுற்றிய உரை மொழிபெயர்க்கக்கூடியவை. சூழல்
மாறிப் பெயர்கள், ஷெல் கட்டளைகள், கோப்புப் பாதைகள் மற்றும் நிரலாக்க அடையாளங்காட்டிகளை குறியீட்டு
பகுதிகளுக்குள் வைக்கவும் அல்லது வெளிப்படையான பாதுகாப்பு வழிகாட்டுதலை வழங்கவும்
அல்லது `context` மூலம்.
`context_file`.

Markdown இணைப்புகளை மொழிபெயர்த்து மீளெழுதவும்:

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

Python-இலிருந்து ஒரு களஞ்சியத்தை மொழிபெயர்க்கவும்:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

பல மூலங்களை மொழிபெயர்க்கவும்:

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

சொற்களஞ்சியச் சொற்களைப் பாதுகாக்கவும்:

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

## பொது நுழைவுப் புள்ளிகள்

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

## உள்ளடக்க மொழிபெயர்ப்பு API-கள்

திருத்தி நீட்டிப்பு, MCP கருவி, notebook செயலி அல்லது தனிப்பயன் குழாய்வழி போன்ற நினைவகத்தில் ஏற்கெனவே உள்ள உள்ளடக்கத்தைக் கொண்ட ஒருங்கிணைப்புகளுக்காக உள்ளடக்க மொழிபெயர்ப்பு API-கள் வடிவமைக்கப்பட்டுள்ளன.

| செயல்பாடு | உள்ளீடு | வெளியீடு | கோப்பு I/O | குறிப்புகள் |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | இல்லை | ஒத்திசைவற்றது. Markdown உள்ளடக்கத்தை மட்டும் மொழிபெயர்க்கிறது. இணைப்புகளை மீளெழுதவோ, மெட்டாடேட்டாவை எழுதவோ, மறுப்புரைகளைச் சேர்க்கவோ செய்யாது. |
| `translate_notebook_content` | Notebook JSON `str` அல்லது `dict` | Notebook JSON `str` | இல்லை | ஒத்திசைவற்றது. Markdown கலங்களை மொழிபெயர்த்து, Markdown அல்லாத கலங்களை அப்படியே வைத்திருக்கும். இணைப்புகளை மீளெழுதவோ, மெட்டாடேட்டாவை எழுதவோ, மறுப்புரைகளைச் சேர்க்கவோ செய்யாது. |
| `translate_image_content` | படத்தின் பாதை | `PIL.Image.Image` | மூலப் படத்தை மட்டும் படிக்கும் | ஒத்திசைவானது. படத்திலிருந்து உரையைப் பிரித்தெடுத்து மொழிபெயர்த்து, பின்னர் வரையப்பட்ட படத்தைத் திருப்பி அளிக்கும். மொழிபெயர்க்கப்பட்ட படத்தின் மீத்தரவைச் சேமிக்காது. |

`translate_markdown_content` மற்றும் `translate_notebook_content` விருப்பமான ஒன்றை ஏற்கின்றன `source_path` தங்கள் விருப்பங்களின் வழியாக. பாதை மொழிபெயர்ப்பாளருக்குச் சூழலாக அனுப்பப்படுகிறது; மொழிபெயர்ப்புக்குப் பிறகு திட்டத்திற்கேற்ப பாதையை மாற்றுவது அழைப்பாளர்களின் பொறுப்பாகும்.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

அதே விருப்பங்களை அகராதிகளாகவும் வழங்கலாம்:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## முகவர் உதவியுடனான மொழிபெயர்ப்பு API-கள்

முகவர் உதவியுடனான API-கள் Co-op Translator-இலிருந்து அமைக்கப்பட்ட LLM வழங்குநரை அழைப்பதில்லை. அவை Markdown அல்லது நோட்புக் துண்டுகளைத் தயாரித்து, அவற்றை வழங்கும் ஹோஸ்ட் முகவரால் மொழிபெயர்க்கச் செய்கின்றன; பின்னர் மொழிபெயர்க்கப்பட்ட துண்டுகளிலிருந்து இறுதி உள்ளடக்கத்தை மீண்டும் உருவாக்குகின்றன.

| செயல்பாடு | நோக்கம் |
| --- | --- |
| `start_markdown_agent_translation` | துண்டுகள், அறிவுறுத்தல்கள் மற்றும் மீளமைப்பு நிலை ஆகியவற்றைக் கொண்ட, தனித்துப் பயன்படுத்தக்கூடிய Markdown பணியைத் திருப்பி அளிக்கும். |
| `finish_markdown_agent_translation` | ஒரு பணியிலிருந்தும் ஹோஸ்ட் முகவரால் மொழிபெயர்க்கப்பட்ட துண்டுகளிலிருந்தும் Markdown-ஐ மீண்டும் உருவாக்கும். |
| `start_notebook_agent_translation` | ஹோஸ்ட் முகவர் மொழிபெயர்ப்பிற்கான Markdown-செல் துண்டுகளைக் கொண்ட நோட்புக் பணியைத் திருப்பி அளிக்கும். |
| `finish_notebook_agent_translation` | குறியீட்டு செல்கள், வெளியீடுகள் மற்றும் மீத்தரவைப் பாதுகாத்தபடி நோட்புக் JSON-ஐ மீண்டும் உருவாக்கும். |

இந்தப் பணிச்சுற்று பெரும்பாலும் MCP ஹோஸ்டுகளுக்காகவே வடிவமைக்கப்பட்டுள்ளது. வழங்குநர் அழைப்புகளை Co-op Translator நிர்வகிக்கும் வகையில், தயாரிப்பு சூழலில் களஞ்சியத்தை மொழிபெயர்க்க வேண்டுமெனில், இதைப் பயன்படுத்தவும் `translate_markdown_content`, `translate_notebook_content`, அல்லது `run_translation`.

## பாதை மாற்றும் API-கள்

பாதை மாற்றும் API-கள் மொழிபெயர்ப்பு செய்வதில்லை. மூலப் பாதை, மொழிபெயர்க்கப்பட்ட இலக்குப் பாதை மற்றும் திட்ட அமைப்பு ஆகியவற்றை அழைப்பாளர்கள் அறிந்த பிறகு, இணைப்புகள் மற்றும் frontmatter பாதைகளை அவை புதுப்பிக்கின்றன.

| செயல்பாடு | வரம்பு | குறிப்புகள் |
| --- | --- | --- |
| `rewrite_markdown_paths` | Markdown உரைப்பகுதியும் frontmatter-உம் | மொழிபெயர்க்கப்பட்ட இலக்கிற்கான Markdown இணைப்புகளையும் ஆதரிக்கப்படும் frontmatter பாதைப் புலங்களையும் மாற்றும். |
| `rewrite_notebook_paths` | நோட்புக் JSON-இல் உள்ள Markdown செல்கள் | ஒவ்வொரு Markdown செல்லிலும் Markdown பாதை மாற்றத்தைச் செய்து, Markdown அல்லாத செல்களை மாற்றாமல் விடும். |

இந்த `policy` வாதம் பின்வரும் புலங்களைக் கொண்ட அகராதியாக இருக்கலாம்:

| புலம் | தேவையானது | நோக்கம் |
| --- | --- | --- |
| `language_code` | ஆம் | போன்ற இலக்கு மொழிக் குறியீடு `"ko"` அல்லது `"pt-BR"`. |
| `root_dir` | இல்லை | மூலத் திட்டத்தின் வேர் அடைவு. இயல்புநிலை `"."`. |
| `translations_dir` | இல்லை | உரை மொழிபெயர்ப்பு வெளியீட்டு அடைவு. இயல்புநிலை `translations` இன் கீழ் `root_dir`. |
| `translated_images_dir` | இல்லை | மொழிபெயர்க்கப்பட்ட பட வெளியீட்டு அடைவு. இயல்புநிலை `translated_images` இன் கீழ் `root_dir`. |
| `translation_types` | இல்லை | இயல்புநிலையாக Markdown, நோட்புக்குகள் மற்றும் படங்கள் ஆகிய மொழிபெயர்ப்பு வகைகள் இயக்கப்படும். |
| `lang_subdir` | இல்லை | ஒவ்வொரு மொழி அடைவுக்குள்ளும் உள்ள விருப்பத் துணை அடைவு. |

## திட்ட மொழிபெயர்ப்பு அளவுருக்கள்

| அளவுரு | வகை | இயல்புநிலை | நோக்கம் |
| --- | --- | --- | --- |
| `language_codes` | `str` | தேவையானது | இடைவெளியால் பிரிக்கப்பட்ட இலக்கு மொழிக் குறியீடுகள்; எடுத்துக்காட்டாக `"ko ja fr"`, அல்லது `"all"`மாற்றுப் பெயர்க் குறியீடுகள் நியம BCP 47 மதிப்புகளாக இயல்பாக்கப்படும். |
| `root_dir` | `str` | `"."` | ஒரே மொழிபெயர்ப்பு இலக்கிற்கான திட்டத்தின் வேர் அடைவு. `root_dirs` அல்லது `groups` வழங்கப்பட்டால் புறக்கணிக்கப்படும். |
| `source` | `str \| Path \| None` | `None` | ஒரே மொழிபெயர்ப்பு இலக்கிற்கான இதன் மாற்றுப் பெயர் `root_dir` . |
| `update` | `bool` | `False` | தேர்ந்தெடுக்கப்பட்ட மொழிகளுக்கான ஏற்கெனவே உள்ள மொழிபெயர்ப்புகளை நீக்கி மீண்டும் உருவாக்கும். |
| `images` | `bool` | `False` | இதன் மூலம் பட மொழிபெயர்ப்பைச் சேர்க்கும் [அமைக்கப்பட்ட வழங்குநர்](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Markdown மொழிபெயர்ப்பைச் சேர்க்கும். |
| `notebook` | `bool` | `False` | Jupyter நோட்புக் மொழிபெயர்ப்பைச் சேர்க்கும். |
| `debug` | `bool` | `False` | பிழைத்திருத்தப் பதிவேற்றத்தை இயக்கும். |
| `save_logs` | `bool` | `False` | DEBUG நிலைப் பதிவுக் கோப்புகளை மூல `logs/` அடைவுக்குள் சேமிக்கும். |
| `yes` | `bool` | `True` | நிரல் மற்றும் CI பயன்பாட்டிற்கான உறுதிப்படுத்தல் கேள்விகளுக்கு தானாக ஒப்புதல் அளிக்கும். |
| `add_disclaimer` | `bool` | `False` | மொழிபெயர்க்கப்பட்ட Markdown மற்றும் நோட்புக்குகளில் இயந்திர மொழிபெயர்ப்பு மறுப்புக் குறிப்புகளைச் சேர்க்கும். |
| `translations_dir` | `str \| None` | `None` | தனிப்பயன் உரை மொழிபெயர்ப்பு வெளியீட்டு அடைவு. சார்பு பாதைகள் ஒவ்வொரு மூல அடைவையும் அடிப்படையாகக் கொண்டு தீர்மானிக்கப்படும். |
| `output` | `str \| Path \| None` | `None` | இதன் மாற்றுப் பெயர் `translations_dir`. |
| `image_dir` | `str \| None` | `None` | தனிப்பயன் மொழிபெயர்க்கப்பட்ட பட வெளியீட்டு அடைவு. சார்பு பாதைகள் ஒவ்வொரு மூல அடைவையும் அடிப்படையாகக் கொண்டு தீர்மானிக்கப்படும். |
| `root_dirs` | `Iterable[str] \| None` | `None` | ஒரே வெளியீட்டு அமைப்புகளைப் பகிரும் பல மூல அடைவுகள். |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | வெளிப்படையான `(root_dir, translations_dir)` இணைகள். இதற்கு முன்னுரிமை உண்டு `root_dirs`. |
| `repo_url` | `str \| None` | `None` | README மொழி அட்டவணை வழிகாட்டலை உருவாக்கும்போது பயன்படுத்தப்படும் களஞ்சிய URL. |
| `glossaries` | `Iterable[str] \| None` | `None` | மொழிபெயர்ப்பின்போது அப்படியே பாதுகாக்க வேண்டிய சொற்களஞ்சியச் சொற்கள். நகல்கள் மற்றும் வெற்று சொற்கள் இயல்பாக்கப்படும். |
| `dry_run` | `bool` | `False` | கோப்புகளை எழுதாமல் மொழிபெயர்ப்பு அளவை மதிப்பிட்டு, இடமாற்ற நடத்தையை முன்னோட்டமாகக் காண்பிக்கும். |
| `concurrency` | `int` | `1` | அதிகபட்ச ஒரேநேர உரைக் கோப்பு/ஒவ்வொரு நிலையிலும் மொழி மொழிபெயர்ப்புகள். நேர்மறை முழு எண்ணாக இருக்க வேண்டும்; படங்களுக்கான ஒரேநேரச் செயல்பாட்டை மாற்றாது. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | விருப்ப Azure deployment பெயர்களும் Markdown துண்டு மீட்புக்கான முழுச் செயல்பாட்டு வரவு செலவுத் திட்டமும். |
| `include` | `Iterable[str] \| None` | `None` | வழங்கப்பட்ட ஏதேனும் glob-உடன் பொருந்தும் மூலப் பாதைகளைச் சேர்க்கும். |
| `exclude` | `Iterable[str] \| None` | `None` | வழங்கப்பட்ட ஏதேனும் glob-உடன் பொருந்தும் மூலப் பாதைகளை விலக்கும். தீர்மானிக்கப்பட்ட வெளியீட்டு மரம், மூல அடைவுக்குள் அமைந்திருந்தால் எப்போதும் விலக்கப்படும். |
| `context` | `str \| None` | `None` | கட்டாய தொடரியல் விதிகளுக்குப் பிறகு பயன்படுத்தப்படும் சொற்களஞ்சிய மற்றும் நடை வழிகாட்டல். |
| `context_file` | `str \| Path \| None` | `None` | மொழிபெயர்ப்பு சூழலைக் கொண்ட UTF-8 கோப்பு. இதுவும் `context` அமைக்கப்பட்டிருந்தால், கோப்பின் உள்ளடக்கம் அதன் பின்னர் சேர்க்கப்படும். |
| `progress_callback` | `Callable \| None` | `None` | பெறுவது `co-op.translation.event.v1` பொருள்கள். |
| `json_events_path` | `str \| Path \| None` | `None` | NDJSON வடிவில் முன்னேற்ற நிகழ்வுகளை எழுதும். சோதனை ஓட்டத்தின்போது முடக்கப்படும். |
| `plan_json_path` | `str \| Path \| None` | `None` | ஒரு `co-op.translation.plan.v1` திட்டத்தை எழுதும்; சோதனை ஓட்டத்தின்போதும் எழுதும். |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | அதிகரிக்கும் Markdown புதுப்பிப்புகளுக்கான விருப்ப ஏற்றுக்கொள்ளப்பட்ட அடிப்படை மற்றும் வேட்பாளர் நிலைத்தன்மை அடாப்டர். இதைத் தவிர்த்தால், ஏற்கெனவே உள்ள முழுக் கோப்பு நடத்தையே தொடரும். |

## மதிப்பாய்வு அளவுருக்கள்

`run_review` வேண்டுமென்றே இதன் `run_translation` கையொப்பத்தை இயன்றவரை ஒத்திருக்கிறது; இதனால் தானியக்கச் செயல்முறைகள் மொழிபெயர்ப்பு மற்றும் மதிப்பாய்வு பணிச்சுற்றுகளுக்கு இடையில் குறைந்த கிளைபிரிப்புடன் மாறலாம்.

| அளவுரு | வகை | இயல்புநிலை | நோக்கம் |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | மதிப்பாய்வு செய்ய வேண்டிய இலக்கு மொழி அடைவுகள். இடைவெளியால் பிரிக்கப்பட்ட சரங்களும் மீள்செயலிகளும் ஏற்கப்படும். `"all"` கண்டறியப்பட்ட அனைத்து மொழிபெயர்ப்பு மொழிகளையும் மதிப்பாய்வு செய்யும். |
| `root_dir` | `str` | `"."` | ஒரே மதிப்பாய்வு இலக்கிற்கான திட்டத்தின் வேர் அடைவு. `root_dirs` அல்லது `groups` வழங்கப்பட்டால் புறக்கணிக்கப்படும். |
| `markdown` | `bool` | `False` | Markdown மற்றும் MDX மூலக் கோப்புகளைச் சேர்க்கும். |
| `notebook` | `bool` | `False` | Jupyter நோட்புக் மூலக் கோப்புகளைச் சேர்க்கும். |
| `images` | `bool` | `False` | மொழிபெயர்ப்பு விருப்பங்களுடன் ஒத்திசைவுக்காக ஒதுக்கப்பட்டுள்ளது. படங்களுக்கான இணைப்புக் குறிப்புகள் Markdown-இலிருந்து சரிபார்க்கப்படும். |
| `translations_dir` | `str \| None` | `None` | தனிப்பயன் உரை மொழிபெயர்ப்பு வெளியீட்டு அடைவு. சார்பு பாதைகள் ஒவ்வொரு மூல அடைவையும் அடிப்படையாகக் கொண்டு தீர்மானிக்கப்படும். |
| `include` | `Iterable[str] \| None` | `None` | வழங்கப்பட்ட ஏதேனும் glob-உடன் பொருந்தும் மூலப் பாதைகளைச் சேர்க்கும். |
| `exclude` | `Iterable[str] \| None` | `None` | வழங்கப்பட்ட ஏதேனும் glob-உடன் பொருந்தும் மூலப் பாதைகளை விலக்கும். உள்ளமைந்த வெளியீட்டு மரம் தானாகவே விலக்கப்படும். |
| `root_dirs` | `Iterable[str] \| None` | `None` | ஒரே வெளியீட்டு அமைப்புகளைப் பகிரும் பல மூல அடைவுகள். |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | வெளிப்படையான `(root_dir, translations_dir)` இணைகள். இதற்கு முன்னுரிமை உண்டு `root_dirs`. |
| `changed_from` | `str \| None` | `None` | மாற்றப்பட்ட மூலக் கோப்புகளுக்கு மட்டும் மதிப்பாய்வை வரம்பிடப் பயன்படுத்தப்படும் Git ref. |
| `readme_only` | `bool` | `False` | மட்டும் மதிப்பாய்வு செய்யும் `README.md` ஒவ்வொரு மூல அடைவுக்குள்ளும். மூல README இல்லாவிட்டால் `ValueError`. |
| `output_format` | `str` | `"text"` | எழுப்பப்படும். மதிப்பாய்வு வெளியீட்டு வடிவம். ஆதரிக்கப்படும் மதிப்புகள்: `"text"`, `"github"`, மற்றும் `"json"`. |
| `fail_on_warnings` | `bool` | `False` | பிழைகளுடன் எச்சரிக்கைகளையும் தோல்விகளாகக் கருதும். |
| `debug` | `bool` | `False` | பிழைத்திருத்தப் பதிவேற்றத்தை இயக்கும். |
| `save_logs` | `bool` | `False` | DEBUG நிலைப் பதிவுக் கோப்புகளை மூல `logs/` அடைவுக்குள் சேமிக்கும். |

இவற்றில் எதுவும் `markdown`, `notebook`, அல்லது `images` அமைக்கப்படவில்லை என்றால், பொருந்தும் இடங்களில் Markdown, நோட்புக்குகள் மற்றும் பட இணைப்புக் குறிப்புகளை API மதிப்பாய்வு செய்கிறது. மதிப்பாய்வு LLM வழங்குநரை அழைப்பதில்லை; API விசைகளும் தேவையில்லை.

JSON மதிப்பாய்வு வெளியீடு பயன்படுத்துவது `co-op.translation.verification.v1`. அதில் பின்வருவன தெரிவிக்கப்படும்:
தீர்மானிக்கப்பட்ட மூலக் கோப்புகளும் மொழிகளும், நிலை மற்றும் சிக்கல் எண்ணிக்கைகளும், பின்வருவனவற்றுக்கான பூலியன் மதிப்புகளும்:
மூலத்தின் புதுமைநிலை, Markdown அமைப்பு, முழுமையாகத் தோன்றும் நிலை, பாதுகாக்கப்பட்ட
எழுத்துருக்கள் மற்றும் இணைப்புகள்; தொடர்ந்து கட்டமைக்கப்பட்ட சிக்கல் பதிவுகளும். விடுபட்ட தொகுதி,
நகல் தொகுதி மற்றும் சந்தேகத்திற்குரிய மொழிபெயர்க்கப்படாத உரை கண்டறிதல் ஆகியவை தீர்மானகரமான
விதிமுறைகளைப் பயன்படுத்துகின்றன. இந்தச் சரிபார்ப்புகள் சாத்தியமான சேதம் அல்லது விடுபடுதல்களைச் சுட்டிக்காட்டும்;
மொழியியல் சரித்தன்மையையோ நடைத் தரத்தையோ அளவிடுவதில்லை.

## அமைப்புத் தேவைகள்

வழங்குநரைச் சார்ந்த மொழிபெயர்ப்பு API-களைப் பயன்படுத்துவதற்கு முன், வழங்குநர் அமைப்பை உள்ளமைக்க வேண்டும்:

- Markdown மற்றும் நோட்புக் மொழிபெயர்ப்புக்கு LLM வழங்குநர் தேவை. Azure OpenAI, OpenAI அல்லது Anthropic-ஐ உள்ளமைக்கவும்.
- பட மொழிபெயர்ப்பு இதைப் பயன்படுத்துகிறது [உள்ளமைக்கப்பட்ட பட வழங்குநரை](configuration.md#azure-ai-vision).
- `run_translation` திட்ட மொழிபெயர்ப்பு தொடங்குவதற்கு முன் எளிய இணைப்புச் சோதனைகளை இயக்குகிறது.
- முகவர் உதவியுடனான `start_*_agent_translation` மற்றும் `finish_*_agent_translation` API-கள் Co-op Translator LLM வழங்குநர்களை அழைப்பதில்லை. தயாரிக்கப்பட்ட துண்டுகளை ஹோஸ்ட் பயன்பாடு அல்லது MCP முகவர் மொழிபெயர்க்கிறது.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, மற்றும் `run_review` தீர்மானகரமானவை; வழங்குநர் சான்றுகளும் தேவையில்லை.

தேவையான Azure OpenAI மாறிகள்:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

தேவையான OpenAI மாறிகள்:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

தேவையான Anthropic மாறிகள்:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` மற்றும் `ANTHROPIC_MAX_TOKENS` விருப்பமானவை. Co-op Translator 0.22.0 தொடங்கி, எல்லா வழங்குநர்களுக்கும் Microsoft Agent Framework இயல்புநிலை மாதிரி கிளையண்டாகும். Semantic Kernel-ஐ இன்னும் தற்காலிகமாகத் தேர்ந்தெடுக்கலாம் `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, ஆனால் அவ்வாறு செய்வது நீக்கப்படவுள்ள அம்சம் குறித்த எச்சரிக்கையை வெளியிடும்; கட்டப்படியான நீக்கத் திட்டத்தைக் காண்க [அமைப்பை](configuration.md#model-client-backend) .

படங்கள் இயல்பாகப் பயன்படுத்துவது [Azure OpenAI-இல் GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai). அதற்குப் பதிலாகத் தனி OCR-ஐப் பயன்படுத்த, Document Intelligence Read-ஐப் பின்வருமாறு உள்ளமைக்கவும்.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` இது தீர்மானகரமானது; இதற்கு LLM அல்லது Azure AI Vision உள்ளமைவு தேவையில்லை.

## நடத்தை பற்றிய குறிப்புகள்

- உள்ளடக்க மொழிபெயர்ப்பு API-கள், மொழிபெயர்ப்பையும் திட்டப் பாதை மறுஎழுதலையும் தனித்தனியாக வைத்திருக்கின்றன. அழைக்கவும் `rewrite_markdown_paths` அல்லது `rewrite_notebook_paths` மொழிபெயர்க்கப்பட்ட உள்ளடக்கத்தில் இலக்கிடத்திற்கான திட்ட-சார்பு இணைப்புகளைச் சரிசெய்ய வேண்டியிருந்தால், வெளிப்படையாக அழைக்கவும்.
- உள்ளடக்க மொழிபெயர்ப்பைச் சுற்றி கோப்புகளைக் கண்டறிதல், எழுதுதல், பாதை மறுஎழுதுதல், மெட்டாடேட்டா, சுத்தப்படுத்துதல் மற்றும் விருப்பமான மறுப்புரைகள் உள்ளிட்ட திட்ட நடத்தைகளைத் திட்ட ஒருங்கிணைப்பு API-கள் சேர்க்கின்றன.
- `run_translation` CLI பயன்படுத்தும் அதே Rich-ஆதரவு அறிக்கையாளர் மூலம் முன்னேற்றம் மற்றும் மதிப்பீட்டுச் சுருக்கங்களை அச்சிடுகிறது. ஊடாடாத வெளியீடு எளிய உரைக்கு மாறுகிறது.
- `dry_run=True` மெய்நிகர் README புதுப்பிப்புகளைப் பயன்படுத்தி மதிப்பீடுகளைக் கணக்கிடுகிறது; ஆனால் README அல்லது மொழிபெயர்ப்புக் கோப்புகளை எழுதாது.
- `groups` தொடர்ச்சியாகச் செயலாக்கப்படுகின்றன. வேலை தொடங்குவதற்கு முன் ஒருங்கிணைந்த மதிப்பீடு ஒன்று அச்சிடப்படும்.
- பட மொழிபெயர்ப்பு தேர்ந்தெடுக்கப்பட்டால், மொழிபெயர்ப்பு தொடங்குவதற்கு முன்பே Vision உள்ளமைவு இல்லாதபோது பிழை எழுப்பப்படும்.
- ஏற்கெனவே உள்ள மாற்றுப்பெயர் அடிப்படையிலான மொழிக் கோப்புறைகள் கண்டறியப்பட்டு, இயக்கத்தின் ஒரு பகுதியாக அவை நிலையான மொழிக் கோப்புறைப் பெயர்களுக்கு மாற்றப்படலாம்.
- `run_review` மொழிபெயர்க்கப்பட்ட கோப்புகள் இல்லாமை, மொழிபெயர்ப்பு மெட்டாடேட்டா இல்லாமை அல்லது காலாவதியானது, தவறான Markdown முன்தலைப்பு/குறியீட்டுத் தொகுதிகள், மற்றும் தவறான மொழிபெயர்க்கப்பட்ட நோட்புக் JSON ஆகியவற்றில் தோல்வியடைகிறது.
- `run_review` உள்ளூர் Markdown மற்றும் பட இணைப்பு இலக்குகள் இல்லாததை இயல்பாக எச்சரிக்கைகளாக அறிவிக்கிறது.

## உள் அழைப்புப் பாதை

API, CLI பயன்படுத்தும் அதே மையச் செயலாக்கத்திடம் ஒப்படைக்கிறது:

மொழிபெயர்ப்பு:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, அல்லது `translate_image_content` நினைவகத்திலுள்ள மொழிபெயர்ப்புக்கு.
2. `co_op_translator.api.translation.rewrite_markdown_paths` அல்லது `rewrite_notebook_paths` வெளிப்படையான பாதைச் செயலாக்கத்திற்குப் பிந்தைய பணிகளுக்கு.
3. `co_op_translator.api.translation.run_translation` முழுமையான திட்ட ஒருங்கிணைப்புக்கு.
4. `co_op_translator.config.Config`, `LLMConfig`, மற்றும் `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Markdown, நோட்புக்குகள் மற்றும் படங்களுக்கான குறிப்பிட்ட திட்ட மொழிபெயர்ப்பு மிக்சின்கள்.
8. கீழுள்ள Markdown, நோட்புக், உரை மற்றும் பட மொழிபெயர்ப்பிகள் `co_op_translator.core`.

மறுஆய்வு:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. கீழுள்ள தீர்மானகரமான சரிபார்ப்புகள் `co_op_translator.review.checks`

பராமரிப்பாளர்களுக்கு பின்வரும் வகுப்புகள் பயனுள்ளவை; ஆனால் தொகுப்பு-நிலை நிலையான API-யின் பகுதியாக ஏற்றுமதி செய்யப்படுவதில்லை.

| வகுப்பு | மொடியூல் | பொறுப்பு |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | திட்ட-நிலை மொழிபெயர்ப்பு, கோப்பக மேலாண்மை, ஒவ்வொரு மொழிக்குமான மெட்டாடேட்டா இயல்பாக்கம் ஆகியவற்றை ஒருங்கிணைத்து, Markdown, நோட்புக் மற்றும் பட மொழிபெயர்ப்பிகளிடம் பணியை ஒப்படைக்கிறது. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Markdown, நோட்புக்குகள், படங்கள், காலாவதியானவற்றைக் கண்டறிதல் மற்றும் மொழிபெயர்ப்பு மெட்டாடேட்டா புதுப்பிப்புகளுக்கான ஒத்திசைவற்ற கோப்புச் செயலாக்கப் பணிகளைச் செய்கிறது. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Markdown கோப்புகளைப் படித்தல், உள்ளடக்கத்தை மொழிபெயர்த்தல், பாதைகளை மறுஎழுதுதல், மெட்டாடேட்டா மற்றும் மறுப்புரைகளைக் கையாளுதல், கோப்புகளை எழுதுதல் ஆகியவற்றை ஒருங்கிணைக்கிறது. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | நோட்புக் கோப்புகளைப் படித்தல், Markdown கலங்களை மொழிபெயர்த்தல், பாதைகளை மறுஎழுதுதல், மெட்டாடேட்டா மற்றும் மறுப்புரைகளைக் கையாளுதல், கோப்புகளை எழுதுதல் ஆகியவற்றை ஒருங்கிணைக்கிறது. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | மூலப் படங்களைக் கண்டறிதல், படங்களை மொழிபெயர்த்தல், வெளியீட்டுப் பாதைகளை அமைத்தல், மெட்டாடேட்டாவைக் கையாளுதல் மற்றும் கோப்புகளை எழுதுதல் ஆகியவற்றை ஒருங்கிணைக்கிறது. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | மொழிபெயர்க்கப்பட்ட Markdown ஜோடிகளைக் கண்டறிந்து, மொழிபெயர்ப்புத் தரத்தை மதிப்பிட்டு, குறைந்த நம்பகத்தன்மை கொண்ட திருத்தப் பணிகளுக்கான நம்பகத்தன்மை மெட்டாடேட்டாவைப் படிக்கிறது. |
| `ReviewRunner` | `co_op_translator.review.runner` | மூலக் கோப்புகள், இலக்கு மொழிகள் மற்றும் உள்ளமைக்கப்பட்ட மொழிபெயர்ப்பு மூலக் கோப்பகங்கள் ஆகியவற்றில் தீர்மானகரமான மறுஆய்வுச் சரிபார்ப்புகளை ஒருங்கிணைக்கிறது. |
| `ReviewTarget` | `co_op_translator.review.targets` | ஒரு மூலக் கோப்பகத்தையும், அதற்காக மறுஆய்வு செய்யப்படும் மொழிபெயர்ப்பு வெளியீட்டுக் கோப்பகத்தையும் விவரிக்கிறது. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | மரபுவழி மாற்றுப்பெயர் மொழிக் கோப்புறைகளைக் கண்டறிந்து, நிலையான BCP 47 கோப்புறை மாற்றத் திட்டங்களைத் தயாரிக்கிறது. |
| `Config` | `co_op_translator.config.base_config` | ஏற்றுகிறது `.env` கோப்புகளை; தேவையான LLM மற்றும் விருப்பமான Vision வழங்குநர்கள் உள்ளமைக்கப்பட்டுள்ளனவா என்பதையும் சரிபார்க்கிறது. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Azure OpenAI, OpenAI அல்லது Anthropic-ஐ தானாகக் கண்டறிந்து, தேவையான சூழல் மாறிகளைச் சரிபார்த்து, வழங்குநர் இணைப்புச் சோதனைகளை இயக்குகிறது. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | தேர்ந்தெடுக்கப்பட்ட பட வழங்குநரைக் கண்டறிந்து, பட மொழிபெயர்ப்புக்கான இணைப்புச் சோதனைகளை இயக்குகிறது. |
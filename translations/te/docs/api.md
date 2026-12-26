# Python API

స్థిరమైన పబ్లిక్ Python API ఎగుమతి చేయబడేది `co_op_translator.api`. చాలా ఇంటిగ్రేషన్లు ఈ వర్క్‌ఫ్లోలలో ఒకదాన్ని ఉపయోగిస్తాయి:

| సందర్భం | దీన్ని ఎప్పుడు ఉపయోగించాలి | ప్రధాన APIలు |
| --- | --- | --- |
| వ్యక్తిగత ఫైళ్లు లేదా పత్రాలను అనువదించండి | మీ అప్లికేషన్ మూల కంటెంట్‌ను చదివి, అనువాదం కోసం Co-op Translator‌ను పిలిచి, ఫలితాన్ని ఎక్కడ సేవ్ చేయాలో నిర్ణయిస్తుంది. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| హోస్ట్-ఏజెంట్ అనువాదం కోసం కంటెంట్‌ను సిద్ధం చేయండి | మీ MCP హోస్ట్ లేదా అప్లికేషన్ మోడల్ భాగాలను అనువదిస్తుంది; Co-op Translator భాగాలుగా విభజించడం, తిరిగి కలపడం నిర్వహిస్తుంది. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| మొత్తం రిపాజిటరీని అనువదించండి | Python API CLI మాదిరిగా పనిచేసి, ఫైళ్ల గుర్తింపు, అవుట్‌పుట్ మార్గాలు, మెటాడేటా, శుభ్రపరచడం, ఫైళ్ల రాతను నిర్వహించాలని మీరు కోరుకుంటున్నారు. | `run_translation` |

క్రింది తక్కువ-స్థాయి మాడ్యూళ్లలో చాలా `core`, `config`, `review`, మరియు `utils` ఈ API ఎంట్రీ పాయింట్లు ఉపయోగించే అమలు వివరాలు మాత్రమే.

MCP క్లయింట్లు కూడా [MCP Server](mcp.md)ద్వారా ఇదే పబ్లిక్ APIని ఉపయోగిస్తాయి. Python‌ను నేరుగా పిలిచేటప్పుడు ఈ పేజీని, Co-op Translator‌ను ఏజెంట్ లేదా ఎడిటర్‌కు అందుబాటులో ఉంచేటప్పుడు MCP మార్గదర్శిని ఉపయోగించండి. CLI, Python API, MCPలలో దేనిని ఎంచుకోవాలో నిర్ణయిస్తుంటే, దీనితో ప్రారంభించండి: [మీ వర్క్‌ఫ్లోను ఎంచుకోండి](workflows.md).

## మొదటిసారి APIని ఉపయోగించే విధానం

Python కోడ్ నుంచి Co-op Translator‌ను పిలుస్తుంటే ఇక్కడి నుంచి ప్రారంభించండి:

1. వివరించిన ప్రకారం LLM ప్రొవైడర్‌ను కాన్ఫిగర్ చేయండి [కాన్ఫిగరేషన్](configuration.md), లేదా హోస్ట్-ఏజెంట్ అనువాదం కోసం Markdown లేదా నోట్‌బుక్ భాగాలను మాత్రమే సిద్ధం చేస్తుంటే అలా చేయనవసరం లేదు.
2. మీ అప్లికేషన్ ఫైల్ ఇన్‌పుట్/అవుట్‌పుట్‌ను నిర్వహిస్తుందో నిర్ణయించండి.
3. మీ అప్లికేషన్ వ్యక్తిగత ఫైళ్లను చదివి, రాస్తే కంటెంట్ APIలను ఉపయోగించండి.
4. ఉపయోగించండి `run_translation` Co-op Translator CLI మాదిరిగా రిపాజిటరీని ప్రాసెస్ చేయాలనుకున్నప్పుడు.
5. ఉపయోగించండి `run_review` ఆటోమేషన్‌లో నిర్ణయాత్మక తనిఖీలు అవసరమైతే అనువాదం తర్వాత.

| లక్ష్యం | ప్రారంభించడానికి API |
| --- | --- |
| ఒక Markdown స్ట్రింగ్ లేదా ఫైల్‌ను అనువదించడం | `translate_markdown_content` |
| ఒక నోట్‌బుక్ పేలోడ్‌ను అనువదించడం | `translate_notebook_content` |
| ఒక చిత్రాన్ని అనువదించడం | `translate_image_content` |
| హోస్ట్ ఏజెంట్‌తో Markdown లేదా నోట్‌బుక్ భాగాలను అనువదింపజేయడం | `start_markdown_agent_translation` లేదా `start_notebook_agent_translation` |
| అవుట్‌పుట్ మార్గాన్ని ఎంచుకున్న తర్వాత అనువదించిన లింక్‌లను తిరిగి రాయడం | `rewrite_markdown_paths` లేదా `rewrite_notebook_paths` |
| పూర్తి రిపాజిటరీని అనువదించడం | `run_translation` |
| అనువదించిన అవుట్‌పుట్‌ను సమీక్షించడం | `run_review` |

## సందర్భం 1: వ్యక్తిగత ఫైళ్లు లేదా పత్రాలను అనువదించడం

మీ వద్ద ఇప్పటికే ఫైల్, ఎడిటర్ బఫర్, నోట్‌బుక్ పేలోడ్, MCP అభ్యర్థన లేదా అనుకూల పైప్‌లైన్ ఇన్‌పుట్ ఉన్నప్పుడు ఈ వర్క్‌ఫ్లోను ఉపయోగించండి. ఫైల్ ఇన్‌పుట్/అవుట్‌పుట్‌ను మీ కోడ్ నిర్వహిస్తుంది:

1. మూల కంటెంట్‌ను చదవండి.
2. కంటెంట్ అనువాద APIని పిలవండి.
3. అనువదించిన కంటెంట్‌ను ప్రాజెక్ట్ అనువాద ఫోల్డర్‌లో రాయాలనుకుంటే, ఐచ్ఛికంగా మార్గం తిరిగి రాసే APIని పిలవండి.
4. మీ అప్లికేషన్‌లో ఫలితాన్ని సేవ్ చేయండి లేదా తిరిగి ఇవ్వండి.

కంటెంట్ అనువాద APIలు ప్రాజెక్ట్‌లో ఫైళ్లను గుర్తించవు, మెటాడేటా రాయవు, నిరాకరణలను జోడించవు, లింక్‌లను స్వయంచాలకంగా తిరిగి రాయవు.

### Markdown ఫైల్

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

అనువదించిన Markdown Co-op Translator ప్రాజెక్ట్ లేఅవుట్‌లో ఉండకపోతే, `rewrite_markdown_paths` ను వదిలేసి అనువదించిన స్ట్రింగ్‌ను నేరుగా సేవ్ చేయండి.

### నోట్‌బుక్ ఫైల్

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

`translate_notebook_content` Markdown సెల్‌లను అనువదించి, Markdown కాని సెల్‌లను యథాతథంగా ఉంచుతుంది. మార్గాల పునర్రచన Markdown సెల్‌లకే వర్తిస్తుంది.

### చిత్ర ఫైల్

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

`translate_image_content` మూల చిత్రాన్ని చదివి, రెండర్ చేసిన `PIL.Image.Image`ను తిరిగి ఇస్తుంది. ఇది అనువదించిన చిత్ర మెటాడేటాను రాయదు.

## సందర్భం 2: మొత్తం రిపాజిటరీని అనువదించడం

Python API `translate` CLI మాదిరిగా పనిచేయాలని మీరు కోరుకున్నప్పుడు ఈ వర్క్‌ఫ్లోను ఉపయోగించండి. `run_translation` మద్దతు ఉన్న ఫైళ్లను గుర్తించి, ఎంచుకున్న కంటెంట్ రకాలను అనువదించి, మార్గాలను తిరిగి రాసి, అవుట్‌పుట్ ఫైళ్లను రాసి, మెటాడేటాను నవీకరించి, శుభ్రపరచడం వంటి అనువాద నిర్వహణ పనులను చేస్తుంది.

`run_translation` ప్రాజెక్ట్ ఆర్కెస్ట్రేషన్‌కు ప్రాధాన్యమున్న ఎంట్రీ పాయింట్. `translate_project` అదే ప్రవర్తనతో అనుకూలత అలియాస్‌గా ఎగుమతి చేయబడుతుంది.

ప్రస్తుత రిపాజిటరీలోని Markdown ఫైళ్లను కొరియన్, జపనీస్ భాషల్లోకి అనువదించండి:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

నిర్దిష్ట ప్రాజెక్ట్ రూట్‌లోని నోట్‌బుక్‌లను మాత్రమే అనువదించండి:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

ఫైళ్లు రాయకుండా అనువాద పరిమాణాన్ని ముందుగా అంచనా వేయండి:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

ఏజెంట్ రన్ కోసం స్పష్టమైన మూలం, అవుట్‌పుట్, గుర్తింపు, సందర్భ సెట్టింగ్‌లను ఉపయోగించండి:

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

`source` మరియు `output` లు వీటికి అలియాస్‌లు `root_dir` మరియు `translations_dir`.
భాగస్వామ్య మార్గ పరిష్కారకం, మూలంలోనే ఉన్న అవుట్‌పుట్ డైరెక్టరీని స్వయంచాలకంగా మినహాయిస్తుంది.
సందర్భ స్ట్రింగ్ లేదా UTF-8 సందర్భ ఫైల్,
తప్పనిసరి సింటాక్స్-సంరక్షణ నియమాల తర్వాత, మూల కంటెంట్‌కు ముందు చొప్పించబడుతుంది.

ప్రతి అనువాద దశలో టెక్స్ట్ ఫైళ్లను సమాంతరంగా అనువదించండి:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` ధనాత్మక పూర్ణాంకం అయి ఉండాలి; డిఫాల్ట్ విలువ `1`. ఇది ఏ సమయంలో క్రియాశీలంగా ఉండే
ఫైల్/భాషా పనుల సంఖ్యను పరిమితం చేస్తుంది; ఇందులో పాతబడిన అనువాదాలు, README-మాత్రమే భాషలు కూడా ఉంటాయి.
చిత్రాలకు వాటి ప్రస్తుత సమాంతర ప్రాసెసింగ్ పరిమితి కొనసాగుతుంది; రూట్లు, గ్రూపులు ఇప్పటికీ
క్రమానుగతంగా నడుస్తాయి. మీ ప్రొవైడర్ కోటాలకు సరిపోయే పరిమితిని ఎంచుకోండి; ఇది
నిమిషానికి అభ్యర్థనల రేట్ లిమిటర్ కాదు. పనులు క్రమం తప్పి పూర్తయినా, ఫలితాలు వాటి ఇన్‌పుట్
ఫైల్/భాషా జతతోనే అనుసంధానమై ఉంటాయి.

ఇంటిగ్రేషన్ కోసం నిర్మిత ప్రగతి ఈవెంట్‌లను నమోదు చేయండి:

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

ఈవెంట్‌లు వెర్షన్ చేయబడిన స్కీమాను ఉపయోగిస్తాయి `co-op.translation.event.v1`. ఇంటిగ్రేషన్లు ఆధారపడాల్సింది
మరియు `type` వంటి స్థిరమైన ఫీల్డ్‌లపై `stage_key`, వినియోగదారులకు చూపే
కన్సోల్ టెక్స్ట్ లేదా `stage_label`పై కాదు. ప్రతి ఈవెంట్‌లో `schema`, `type`,
`run_id`మరియు `timestamp`ఉంటాయి; రకాన్ని బట్టి ఫైల్, భాష,
రీట్రై బ్లాక్, ప్రయత్నం, దశ ప్రగతి, అంచనాలు, చివరగా అనువదించిన మరియు
విఫలమైన వాటి సంఖ్యలు ఉంటాయి. ఈవెంట్‌లలో ప్రొవైడర్ ఆధారాలు, ప్రాంప్ట్‌లు లేదా
అనువదించిన పత్రాల కంటెంట్ ఉండవు.

ఎప్పుడు `plan_json_path` సెట్ చేస్తే, ప్లాన్ ఉపయోగించేది
`co-op.translation.plan.v1`. ఇది పరిష్కరించిన మార్గాలు, చేర్చే, మినహాయించే నమూనాలు, భాషలు, కొత్త
ఫైల్-భాష జతలు,/పాతబడినవి,/ప్రస్తుత ఫైల్-భాష జతలు, అంచనాలు,
ప్రొవైడర్ యాక్సెస్ అవసరమా లేదా అన్న వివరాలను నమోదు చేస్తుంది. బహుళ-రూట్ ప్లాన్‌లో ప్రతి రూట్‌కు సంబంధించిన రికార్డుల `plans`
అర్రే ఉంటుంది.

ఒకే కాల్‌లో పలు కంటెంట్ రూట్లను అనువదించండి:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

అనువాదాలను స్పష్టంగా పేర్కొన్న అవుట్‌పుట్ గ్రూపుల్లో రాయండి:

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

ప్రతి భాషకు ఉపడైరెక్టరీ ఉండాలంటే, ఒక్కో భాషకు ప్లేస్‌హోల్డర్‌ను ఉపయోగించండి:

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

వీటిలో ఏదీ `markdown`, `notebook`, లేదా `images` సెట్ చేయకపోతే, API మద్దతు ఉన్న అన్ని రకాలను అనువదిస్తుంది: Markdown, నోట్‌బుక్‌లు, చిత్రాలు.

<a id="configure-markdown-recovery-models"></a>

**Markdown పునరుద్ధరణ మోడళ్లను కాన్ఫిగర్ చేయండి**

Python అనువాద రన్ కోసం ప్రాథమిక, పునరుద్ధరణ మోడల్‌ను ఎంచుకోవడానికి, ముందుగా కాన్ఫిగర్ చేసిన Azure OpenAI వనరు నుంచి డిప్లాయ్‌మెంట్ పేర్లను
పంపండి.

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

ప్రాథమిక డిప్లాయ్‌మెంట్ భాగం అవుట్‌పుట్ తనిఖీల్లో రెండుసార్లు విఫలమైతే, Co-op
Translator ఆ భాగానికి పునరుద్ధరణ డిప్లాయ్‌మెంట్‌ను ఒకసారి ఉపయోగిస్తుంది. అనువాదకుడు
భాగం ప్రారంభాన్ని ధృవీకరించి ఉంటే, మిగిలిన భాగాన్ని మాత్రమే పంపుతుంది. ఈ పరిమితి
ఈ రన్‌లోని అన్ని ఫైళ్లు, గ్రూపులకు వర్తిస్తుంది. పలు భాషలు
అభ్యర్థించినప్పుడు, పరిమితిని సమానంగా పంచుతారు; అదనపు కాల్‌లు
అభ్యర్థన క్రమం ప్రకారం కేటాయిస్తారు. భాషల సంఖ్య పరిమితిని మించితే, రన్‌లో
బడ్జెట్ మిగిలి ఉన్నంతవరకు ప్రతి భాషకు ఒక్క కాల్ ఉపయోగించవచ్చు.

లింక్ లేదా కోడ్ స్థాన ధృవీకరణ విఫలమైనప్పుడు, మళ్లీ ప్రయత్నించేటప్పుడు సవరించగల
టెక్స్ట్ భాగాలను అనువదించి, వాటిని అసలు Markdownలో తిరిగి అమర్చి, ఫలితాన్ని ధృవీకరిస్తుంది.
Markdown మోడల్ రూటింగ్‌ను స్పష్టంగా పేర్కొంటే, ధృవీకరణ ప్రతి లైన్‌లోని రక్షిత లింక్, కోడ్ మార్కర్ల
అసలు క్రమాన్ని అలాగే ఉంచి, ఆ మార్కర్ల వెలుపల కొత్త
Markdown కోడ్‌ను చేర్చడాన్ని తిరస్కరిస్తుంది.

### అంగీకరించిన మానవ సవరణలను అనువాద స్థితి ప్రొవైడర్‌తో సంరక్షించండి

డిఫాల్ట్‌గా, Co-op Translator ఫైల్ స్థాయిలోనే తిరిగి ప్రారంభిస్తుంది. మూల హ్యాష్‌లు సరిపోలే
పూర్తయిన ఫైళ్లను దాటవేస్తుంది; విఫలమైన ఫైళ్లను తదుపరి
రన్‌లో మళ్లీ ప్రయత్నిస్తుంది. Markdown మూలం పాతబడినప్పుడు, అనువదించిన ఫైల్ మొత్తాన్ని తిరిగి రూపొందిస్తుంది.
బ్లాక్-స్థాయి పునఃప్రారంభ స్థితిని నిల్వ చేయడం ప్రస్తుతం అందుబాటులో లేదు. హోస్ట్ చేసిన
ఇంటిగ్రేషన్లు ఐచ్ఛికంగా ఒక `TranslationStateProvider` ను పంపి, మార్పులేని మూల బ్లాక్‌లలోని మానవ
సవరణలను సంరక్షించవచ్చు.

ప్రొవైడర్ చివరిగా అంగీకరించిన మూల/లక్ష్య జతను అందించి, ప్రతి కొత్త
అభ్యర్థిని నమోదు చేస్తుంది. ఆమోద బాధ్యత ఇంటిగ్రేషన్‌దే—ఉదాహరణకు,
అనువాద పుల్ రిక్వెస్ట్ విలీనం అయిన తర్వాత:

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

చెల్లుబాటయ్యే అంగీకరించిన ఆధారం ఉన్న Markdown ఫైళ్లలో, Co-op Translator
అగ్రస్థాయి Markdown బ్లాక్‌లను సరిపోలుస్తుంది. మార్పులేని మూల బ్లాక్‌లకు ప్రస్తుత అనువదించిన
బ్లాక్‌లనే తిరిగి ఉపయోగిస్తుంది; వ్యక్తులు చేసిన సవరణలతో సహా. మారిన లేదా జోడించిన మూల బ్లాక్‌లను
అనువాదానికి పంపుతుంది; తొలగించిన మూల బ్లాక్‌లను తీసివేస్తుంది. సరిపోలిక స్పష్టంగా లేకపోతే,
లక్ష్య నిర్మాణం మారితే, బ్లాక్ అనువాదం చెల్లనిదైతే లేదా ఆధారం
అందుబాటులో లేకపోతే, Co-op Translator సురక్షితంగా ఇప్పటికే ఉన్న పూర్తి-ఫైల్
అనువాద విధానానికి తిరిగి వెళ్తుంది.

ఈ API పత్రాల అనువాద స్థితిని నిల్వ చేస్తుంది; పత్రాల మధ్య పదబంధాలు లేదా
భాగాల అనువాద మెమరీని కాదు. ప్రస్తుతం ఇది Markdown ప్రాజెక్ట్
అనువాదానికి వర్తిస్తుంది. నోట్‌బుక్, చిత్రాల ప్రవర్తన మారదు. దీన్ని పంపితే `update=True`
పూర్తి ఫైల్‌ను తిరిగి రూపొందించమని అభ్యర్థించినట్లే.

ఒకటి లేదా అంతకంటే ఎక్కువ ఫైళ్లను అనువదించలేకపోతే, `run_translation` ప్రాజెక్ట్ వర్క్‌ఫ్లో పూర్తయిన తర్వాత ఒక
`PartialTranslationError` ను విసురుతుంది; అవుట్‌పుట్ లేకపోయినా రన్ విజయవంతమైందని
నివేదించదు. దాని `translated`, `failed`,
మరియు `errors` ఫీల్డ్‌లు పాక్షిక ఫలితాన్ని వివరిస్తాయి. విఫలమైన ఫైళ్లకు మునుపటి అంగీకరించిన అనువాద స్థితిని ఇంటిగ్రేషన్లు
భద్రపరచాలి.

## అనువదించిన అవుట్‌పుట్‌ను సమీక్షించండి

`run_review` LLM లేదా Vision ఆధారాలు లేకుండానే నిర్ణయాత్మక అనువాద తనిఖీలను అమలు చేస్తుంది.

!!! గమనిక "బీటా"
    `run_review` ఇది బీటా దశలోని నిర్ణయాత్మక సమీక్ష API. ఇది మోడల్ ప్రొవైడర్లను పిలవదు, ఫైళ్లను రాయదు; అయితే తనిఖీలు, సమస్యల స్కీమాలు మారవచ్చు.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

README-మాత్రమే అనువాదం తర్వాత, సమీక్షకూ అదే పరిధిని ఉపయోగించండి:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` ప్రతి కాన్ఫిగర్ చేసిన మూల రూట్‌లోని `README.md` వాటిని మాత్రమే సమీక్షిస్తుంది;
అనుకూల `groups` మరియు అవుట్‌పుట్ డైరెక్టరీలు సహా. ఇతర పత్రాలు, లోపలి డైరెక్టరీల్లోని
README ఫైళ్లు మినహాయించబడతాయి. మూల README లేకపోతే `ValueError`విసురుతుంది; విఫలమైన
అనువాద తనిఖీలు `RuntimeError`.

బేస్ రిఫ్‌తో పోలిస్తే మారిన ఫైళ్లను మాత్రమే సమీక్షించి, GitHub ఫ్లేవర్డ్ అవుట్‌పుట్‌ను ముద్రించండి:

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

## కాపీ చేసి అతికించగల API ఉదాహరణలు

ఫైళ్లలో రాయకుండా Markdown కంటెంట్‌ను అనువదించండి:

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

Markdown అనువాదం, టెక్స్ట్‌ను మోడల్‌కు పంపే ముందు ఫెన్స్డ్, ఇండెంట్ చేసిన, ఇన్‌లైన్ కోడ్, HTTP(S) URLలు,
GitHub ఫ్రాగ్మెంట్ గమ్యస్థానాలు, Markdown లింక్, చిత్ర గమ్యస్థానాలు, HTML లక్షణాలను రక్షిస్తుంది. కనిపించే లింక్
`href`/`src` లేబుళ్లు, HTML టెక్స్ట్, వాటి చుట్టూ ఉన్న గద్యాన్ని అనువదించవచ్చు. పర్యావరణ
వేరియబుల్ పేర్లు, షెల్ కమాండ్‌లు, ఫైల్ మార్గాలు, ప్రోగ్రామింగ్ ఐడెంటిఫైయర్‌లను కోడ్
స్పాన్‌లలో ఉంచండి; లేదా స్పష్టమైన సంరక్షణ సూచనలను దీని ద్వారా అందించండి
లేదా `context` ను ఉపయోగించి.
`context_file`.

Markdown లింక్‌లను అనువదించి, తిరిగి రాయండి:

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

Python నుంచి రిపాజిటరీని అనువదించండి:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

పలు రూట్లను అనువదించండి:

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

పదకోశ పదాలను సంరక్షించండి:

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

## పబ్లిక్ ఎంట్రీ పాయింట్లు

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

## కంటెంట్ అనువాద APIలు

ఎడిటర్ ఎక్స్‌టెన్షన్, MCP టూల్, నోట్‌బుక్ ప్రాసెసర్ లేదా అనుకూల పైప్‌లైన్ వంటి, కంటెంట్ ఇప్పటికే మెమరీలో ఉన్న ఇంటిగ్రేషన్ల కోసం కంటెంట్ అనువాద APIలు ఉద్దేశించబడ్డాయి.

| ఫంక్షన్ | ఇన్‌పుట్ | అవుట్‌పుట్ | ఫైల్ ఇన్‌పుట్/అవుట్‌పుట్ | గమనికలు |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | లేదు | అసింక్. Markdown కంటెంట్‌ను మాత్రమే అనువదిస్తుంది. ఇది లింక్‌లను తిరిగి రాయదు, మెటాడేటాను రాయదు లేదా నిరాకరణలను జోడించదు. |
| `translate_notebook_content` | నోట్‌బుక్ JSON `str` లేదా `dict` | నోట్‌బుక్ JSON `str` | లేదు | అసింక్. Markdown సెల్‌లను అనువదించి, Markdown కాని సెల్‌లను యథాతథంగా ఉంచుతుంది. ఇది లింక్‌లను తిరిగి రాయదు, మెటాడేటాను రాయదు లేదా నిరాకరణలను జోడించదు. |
| `translate_image_content` | చిత్ర మార్గం | `PIL.Image.Image` | మూల చిత్రాన్ని మాత్రమే చదువుతుంది | సమకాలికం. చిత్రం నుంచి వచనాన్ని సంగ్రహించి అనువదించిన తర్వాత, రెండర్ చేసిన చిత్రాన్ని అందిస్తుంది. అనువదించిన చిత్ర మెటాడేటాను ఇది సేవ్ చేయదు. |

`translate_markdown_content` మరియు `translate_notebook_content` ఐచ్ఛిక `source_path` వాటి ఎంపికల ద్వారా స్వీకరిస్తాయి. మార్గాన్ని అనువాదకుడికి సందర్భంగా అందిస్తారు; అనువాదం తర్వాత ప్రాజెక్ట్‌కు ప్రత్యేకమైన మార్గ మార్పులను చేయాల్సిన బాధ్యత కాల్ చేసేవారిదే.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

అదే ఎంపికలను నిఘంటువులుగా కూడా అందించవచ్చు:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## ఏజెంట్ సహాయంతో చేసే అనువాద APIలు

ఏజెంట్ సహాయంతో పనిచేసే APIలు Co-op Translator నుంచి కాన్ఫిగర్ చేసిన LLM ప్రొవైడర్‌ను పిలవవు. అవి హోస్ట్ ఏజెంట్ అనువదించేందుకు Markdown లేదా నోట్‌బుక్ భాగాలను సిద్ధం చేసి, ఆపై అనువదించిన భాగాల నుంచి తుది కంటెంట్‌ను తిరిగి నిర్మిస్తాయి.

| ఫంక్షన్ | ఉద్దేశ్యం |
| --- | --- |
| `start_markdown_agent_translation` | భాగాలు, ప్రాంప్ట్‌లు, పునర్నిర్మాణ స్థితితో కూడిన స్వయం-సంపూర్ణ Markdown పని అంశాన్ని అందిస్తుంది. |
| `finish_markdown_agent_translation` | పని అంశం మరియు హోస్ట్ ఏజెంట్ అనువదించిన భాగాల నుంచి Markdown‌ను తిరిగి నిర్మిస్తుంది. |
| `start_notebook_agent_translation` | హోస్ట్ ఏజెంట్ అనువాదం కోసం Markdown సెల్ భాగాలతో కూడిన నోట్‌బుక్ పని అంశాన్ని అందిస్తుంది. |
| `finish_notebook_agent_translation` | కోడ్ సెల్‌లు, అవుట్‌పుట్‌లు, మెటాడేటాను అలాగే ఉంచుతూ నోట్‌బుక్ JSON‌ను తిరిగి నిర్మిస్తుంది. |

ఈ వర్క్‌ఫ్లో ప్రధానంగా MCP హోస్ట్‌ల కోసం ఉద్దేశించబడింది. ప్రొవైడర్ కాల్‌లను Co-op Translator నిర్వహించే ప్రొడక్షన్ రిపాజిటరీ అనువాదం కావాలంటే, దీన్ని ఉపయోగించండి `translate_markdown_content`, `translate_notebook_content`, లేదా `run_translation`.

## మార్గ పునర్రచన APIలు

మార్గ పునర్రచన APIలు ఎలాంటి అనువాదం చేయవు. మూల మార్గం, అనువదించిన గమ్య మార్గం, ప్రాజెక్ట్ లేఅవుట్ తెలిసిన తర్వాత, కాల్ చేసేవారు లింక్‌లు మరియు frontmatter మార్గాలను నవీకరించేందుకు ఇవి ఉపయోగపడతాయి.

| ఫంక్షన్ | పరిధి | గమనికలు |
| --- | --- | --- |
| `rewrite_markdown_paths` | Markdown బాడీ మరియు frontmatter | అనువదించిన గమ్యానికి Markdown లింక్‌లు మరియు మద్దతు ఉన్న frontmatter మార్గ ఫీల్డ్‌లను తిరిగి రాస్తుంది. |
| `rewrite_notebook_paths` | నోట్‌బుక్ JSON‌లోని Markdown సెల్‌లు | ప్రతి Markdown సెల్‌కు Markdown మార్గ పునర్రచనను వర్తింపజేసి, Markdown కాని సెల్‌లను మార్చకుండా వదిలేస్తుంది. |

ఈ `policy` ఆర్గ్యుమెంట్‌లో ఈ ఫీల్డ్‌లతో కూడిన నిఘంటువు ఉండవచ్చు:

| ఫీల్డ్ | తప్పనిసరి | ఉద్దేశ్యం |
| --- | --- | --- |
| `language_code` | అవును | వంటి లక్ష్య భాష కోడ్ `"ko"` లేదా `"pt-BR"`. |
| `root_dir` | కాదు | మూల ప్రాజెక్ట్ రూట్. డిఫాల్ట్‌గా `"."`. |
| `translations_dir` | కాదు | వచన అనువాద అవుట్‌పుట్ డైరెక్టరీ. డిఫాల్ట్‌గా `translations` కింద `root_dir`. |
| `translated_images_dir` | కాదు | అనువదించిన చిత్రాల అవుట్‌పుట్ డైరెక్టరీ. డిఫాల్ట్‌గా `translated_images` కింద `root_dir`. |
| `translation_types` | కాదు | ప్రారంభంలో Markdown, నోట్‌బుక్‌లు, చిత్రాలకు సెట్ చేయబడిన అనువాద రకాలు. |
| `lang_subdir` | కాదు | ప్రతి భాషా ఫోల్డర్‌లోని ఐచ్ఛిక ఉపడైరెక్టరీ. |

## ప్రాజెక్ట్ అనువాద పారామీటర్‌లు

| పారామీటర్ | రకం | డిఫాల్ట్ | ఉద్దేశ్యం |
| --- | --- | --- | --- |
| `language_codes` | `str` | తప్పనిసరి | వంటి ఖాళీలతో వేరు చేసిన లక్ష్య భాషా కోడ్‌లు `"ko ja fr"`, లేదా `"all"`. అలియాస్ కోడ్‌లు ప్రామాణిక BCP 47 విలువలుగా మార్చబడతాయి. |
| `root_dir` | `str` | `"."` | ఒకే అనువాద లక్ష్యానికి ప్రాజెక్ట్ రూట్. వీటిని అందించినప్పుడు విస్మరించబడుతుంది `root_dirs` లేదా `groups` అందించినప్పుడు. |
| `source` | `str \| Path \| None` | `None` | ఒకే అనువాద లక్ష్యానికి `root_dir` కు అలియాస్. |
| `update` | `bool` | `False` | ఎంచుకున్న భాషల కోసం ఇప్పటికే ఉన్న అనువాదాలను తొలగించి, మళ్లీ సృష్టిస్తుంది. |
| `images` | `bool` | `False` | దీనితో చిత్ర అనువాదాన్ని చేర్చండి [కాన్ఫిగర్ చేసిన ప్రొవైడర్](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Markdown అనువాదాన్ని చేర్చండి. |
| `notebook` | `bool` | `False` | Jupyter నోట్‌బుక్ అనువాదాన్ని చేర్చండి. |
| `debug` | `bool` | `False` | డీబగ్ లాగింగ్‌ను ప్రారంభించండి. |
| `save_logs` | `bool` | `False` | రూట్ `logs/` డైరెక్టరీ కింద DEBUG స్థాయి లాగ్ ఫైల్‌లను సేవ్ చేయండి. |
| `yes` | `bool` | `True` | ప్రోగ్రామాటిక్ మరియు CI వినియోగం కోసం ప్రాంప్ట్‌లను ఆటోమేటిక్‌గా నిర్ధారించండి. |
| `add_disclaimer` | `bool` | `False` | అనువదించిన Markdown మరియు నోట్‌బుక్‌లకు యంత్ర అనువాద నిరాకరణలను జోడించండి. |
| `translations_dir` | `str \| None` | `None` | అనుకూల వచన అనువాద అవుట్‌పుట్ డైరెక్టరీ. సాపేక్ష మార్గాలు ప్రతి రూట్‌కు అనుగుణంగా పరిష్కరించబడతాయి. |
| `output` | `str \| Path \| None` | `None` | దీనికి అలియాస్ `translations_dir`. |
| `image_dir` | `str \| None` | `None` | అనుకూల అనువదించిన చిత్రాల అవుట్‌పుట్ డైరెక్టరీ. సాపేక్ష మార్గాలు ప్రతి రూట్‌కు అనుగుణంగా పరిష్కరించబడతాయి. |
| `root_dirs` | `Iterable[str] \| None` | `None` | ఒకే అవుట్‌పుట్ సెట్టింగ్‌లను పంచుకునే బహుళ రూట్‌లు. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | స్పష్టంగా పేర్కొన్న `(root_dir, translations_dir)` జతలు. వీటికి ప్రాధాన్యత ఉంటుంది `root_dirs`. |
| `repo_url` | `str \| None` | `None` | README భాషా పట్టిక మార్గదర్శకాన్ని రెండర్ చేసేటప్పుడు ఉపయోగించే రిపాజిటరీ URL. |
| `glossaries` | `Iterable[str] \| None` | `None` | అనువాద సమయంలో యథాతథంగా ఉంచాల్సిన పదకోశ పదాలు. నకిలీ పదాలు, ఖాళీ పదాలు సరిచేయబడతాయి. |
| `dry_run` | `bool` | `False` | ఫైల్‌లు రాయకుండా అనువాద పరిమాణాన్ని అంచనా వేసి, వలస ప్రవర్తనను ప్రివ్యూ చేయండి. |
| `concurrency` | `int` | `1` | ప్రతి దశలో ఏకకాలంలో జరిగే గరిష్ఠ టెక్స్ట్ ఫైల్/భాషా అనువాదాలు. ఇది తప్పనిసరిగా ధనాత్మక పూర్ణసంఖ్య కావాలి; చిత్రాల సమకాలీనతను మార్చదు. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Markdown భాగాల పునరుద్ధరణ కోసం ఐచ్ఛిక Azure డిప్లాయ్‌మెంట్ పేర్లు మరియు మొత్తం రన్‌కు వర్తించే బడ్జెట్. |
| `include` | `Iterable[str] \| None` | `None` | అందించిన గ్లోబ్‌లలో దేనికైనా సరిపోలే మూల మార్గాలను చేర్చండి. |
| `exclude` | `Iterable[str] \| None` | `None` | అందించిన గ్లోబ్‌లలో దేనికైనా సరిపోలే మూల మార్గాలను మినహాయించండి. పరిష్కరించిన అవుట్‌పుట్ ట్రీ మూలం లోపల ఉన్నప్పుడు ఎల్లప్పుడూ మినహాయించబడుతుంది. |
| `context` | `str \| None` | `None` | తప్పనిసరి సింటాక్స్ నియమాల తర్వాత వర్తించే పరిభాష మరియు శైలి మార్గదర్శకం. |
| `context_file` | `str \| Path \| None` | `None` | అనువాద సందర్భం ఉన్న UTF-8 ఫైల్. దీనిని కూడా సెట్ చేసినప్పుడు `context` ఫైల్ కంటెంట్ దాని తర్వాత జోడించబడుతుంది. |
| `progress_callback` | `Callable \| None` | `None` | స్వీకరించే `co-op.translation.event.v1` ఆబ్జెక్ట్‌లు. |
| `json_events_path` | `str \| Path \| None` | `None` | ప్రోగ్రెస్ ఈవెంట్‌లను NDJSON రూపంలో రాస్తుంది. డ్రై రన్ సమయంలో నిలిపివేయబడుతుంది. |
| `plan_json_path` | `str \| Path \| None` | `None` | ఒక `co-op.translation.plan.v1` ప్లాన్‌ను రాస్తుంది; డ్రై రన్ సమయంలో కూడా. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | పెరుగుదల Markdown అప్‌డేట్‌ల కోసం ఐచ్ఛికంగా ఆమోదించిన బేస్‌లైన్ మరియు అభ్యర్థి నిల్వ అడాప్టర్. దీన్ని వదిలేస్తే, ప్రస్తుత పూర్తి-ఫైల్ ప్రవర్తన కొనసాగుతుంది. |

## సమీక్ష పారామీటర్‌లు

`run_review` ఉద్దేశపూర్వకంగా దీనిని పోలి ఉంటుంది `run_translation` సంతకం; తద్వారా ఆటోమేషన్ అనువాదం మరియు సమీక్ష వర్క్‌ఫ్లోల మధ్య కనీస శాఖలతో మారగలదు.

| పారామీటర్ | రకం | డిఫాల్ట్ | ఉద్దేశ్యం |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | సమీక్షించాల్సిన లక్ష్య భాషా ఫోల్డర్‌లు. ఖాళీలతో వేరు చేసిన స్ట్రింగ్‌లు, ఇటరబుల్‌లు ఆమోదించబడతాయి. `"all"` కనుగొన్న ప్రతి అనువాద భాషను సమీక్షిస్తుంది. |
| `root_dir` | `str` | `"."` | ఒకే సమీక్ష లక్ష్యానికి ప్రాజెక్ట్ రూట్. వీటిని అందించినప్పుడు విస్మరించబడుతుంది `root_dirs` లేదా `groups` అందించినప్పుడు. |
| `markdown` | `bool` | `False` | Markdown మరియు MDX మూల ఫైల్‌లను చేర్చండి. |
| `notebook` | `bool` | `False` | Jupyter నోట్‌బుక్ మూల ఫైల్‌లను చేర్చండి. |
| `images` | `bool` | `False` | అనువాద ఎంపికలతో సమానత్వం కోసం కేటాయించబడింది. Markdown నుంచి చిత్రాలకు ఉన్న లింక్ సూచనలను తనిఖీ చేస్తుంది. |
| `translations_dir` | `str \| None` | `None` | అనుకూల వచన అనువాద అవుట్‌పుట్ డైరెక్టరీ. సాపేక్ష మార్గాలు ప్రతి రూట్‌కు అనుగుణంగా పరిష్కరించబడతాయి. |
| `include` | `Iterable[str] \| None` | `None` | అందించిన గ్లోబ్‌లలో దేనికైనా సరిపోలే మూల మార్గాలను చేర్చండి. |
| `exclude` | `Iterable[str] \| None` | `None` | అందించిన గ్లోబ్‌లలో దేనికైనా సరిపోలే మూల మార్గాలను మినహాయించండి. లోపల ఉండే అవుట్‌పుట్ ట్రీ ఆటోమేటిక్‌గా మినహాయించబడుతుంది. |
| `root_dirs` | `Iterable[str] \| None` | `None` | ఒకే అవుట్‌పుట్ సెట్టింగ్‌లను పంచుకునే బహుళ రూట్‌లు. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | స్పష్టంగా పేర్కొన్న `(root_dir, translations_dir)` జతలు. వీటికి ప్రాధాన్యత ఉంటుంది `root_dirs`. |
| `changed_from` | `str \| None` | `None` | మారిన మూల ఫైల్‌లకే సమీక్షను పరిమితం చేయడానికి ఉపయోగించే Git ref. |
| `readme_only` | `bool` | `False` | ప్రతి మూల రూట్‌లోని వాటినే సమీక్షించండి `README.md` మూల README లేకపోతే `ValueError`. |
| `output_format` | `str` | `"text"` | సమీక్ష అవుట్‌పుట్ ఫార్మాట్. మద్దతు ఉన్న విలువలు `"text"`, `"github"`, మరియు `"json"`. |
| `fail_on_warnings` | `bool` | `False` | లోపాలతో పాటు హెచ్చరికలనూ వైఫల్యాలుగా పరిగణించండి. |
| `debug` | `bool` | `False` | డీబగ్ లాగింగ్‌ను ప్రారంభించండి. |
| `save_logs` | `bool` | `False` | రూట్ `logs/` డైరెక్టరీ కింద DEBUG స్థాయి లాగ్ ఫైల్‌లను సేవ్ చేయండి. |

వీటిలో ఏదీ `markdown`, `notebook`, లేదా `images` సెట్ చేయకపోతే, API Markdown, నోట్‌బుక్‌లు మరియు వర్తించే చోట చిత్ర లింక్ సూచనలను సమీక్షిస్తుంది. సమీక్ష LLM ప్రొవైడర్‌ను పిలవదు; API కీలు అవసరం లేదు.

JSON సమీక్ష అవుట్‌పుట్‌లో `co-op.translation.verification.v1`ఉపయోగించబడుతుంది. ఇందులో ఇవి నివేదించబడతాయి:
పరిష్కరించిన మూల ఫైల్‌లు మరియు భాషలు, స్థితి మరియు సమస్యల సంఖ్యలు, అలాగే వీటికి సంబంధించిన బూలియన్ విలువలు:
మూల తాజాదనం, Markdown నిర్మాణం, కనిపించే సంపూర్ణత, రక్షిత
లిటరల్‌లు మరియు లింక్‌లు; ఆ తర్వాత నిర్మిత సమస్య రికార్డ్‌లు ఉంటాయి. మిస్సింగ్ బ్లాక్,
నకిలీ బ్లాక్, అనుమానాస్పదంగా అనువదించని వచన గుర్తింపులు నిర్ణీత
హ్యూరిస్టిక్‌లను ఉపయోగిస్తాయి. ఈ తనిఖీలు సంభావ్య నష్టం లేదా లోపాలను సూచిస్తాయి;
భాషా సరైనతను లేదా శైలి నాణ్యతను కొలవవు.

## కాన్ఫిగరేషన్ అవసరాలు

ప్రొవైడర్ ఆధారిత అనువాద APIలతో అనువదించడానికి ముందు ప్రొవైడర్ కాన్ఫిగరేషన్ అవసరం:

- Markdown మరియు నోట్‌బుక్ అనువాదానికి LLM ప్రొవైడర్ అవసరం. Azure OpenAI, OpenAI లేదా Anthropic‌ను కాన్ఫిగర్ చేయండి.
- చిత్ర అనువాదం [కాన్ఫిగర్ చేసిన చిత్ర ప్రొవైడర్‌ను ఉపయోగిస్తుంది](configuration.md#azure-ai-vision).
- `run_translation` ప్రాజెక్ట్ అనువాదం ప్రారంభమయ్యే ముందు తేలికపాటి కనెక్టివిటీ తనిఖీలు చేస్తుంది.
- ఏజెంట్ సహాయంతో చేసే `start_*_agent_translation` మరియు `finish_*_agent_translation` APIలు Co-op Translator LLM ప్రొవైడర్‌లను పిలవవు. సిద్ధం చేసిన భాగాలను హోస్ట్ అప్లికేషన్ లేదా MCP ఏజెంట్ అనువదిస్తుంది.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, మరియు `run_review` నిర్ణీతమైనవి; ప్రొవైడర్ ఆధారాలు అవసరం లేదు.

అవసరమైన Azure OpenAI వేరియబుల్‌లు:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

అవసరమైన OpenAI వేరియబుల్‌లు:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

అవసరమైన Anthropic వేరియబుల్‌లు:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` మరియు `ANTHROPIC_MAX_TOKENS` ఐచ్ఛికం. Co-op Translator 0.22.0 నుంచి అన్ని ప్రొవైడర్‌లకు Microsoft Agent Framework డిఫాల్ట్ మోడల్ క్లయింట్. Semantic Kernel‌ను తాత్కాలికంగా ఇంకా ఎంచుకోవచ్చు `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, అయితే అలా చేస్తే నిలిపివేత హెచ్చరిక వెలువడుతుంది; దశలవారీ తొలగింపు ప్రణాళిక కోసం చూడండి [కాన్ఫిగరేషన్](configuration.md#model-client-backend) దశలవారీ తొలగింపు ప్రణాళిక కోసం.

చిత్రాలకు డిఫాల్ట్‌గా [Azure OpenAIలో GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)ఉపయోగించబడుతుంది. బదులుగా ప్రత్యేక OCR ఉపయోగించాలంటే, Document Intelligence Read‌ను ఈ విధంగా కాన్ఫిగర్ చేయండి.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` నిర్ణీతమైనది మరియు దీనికి LLM లేదా Azure AI Vision కాన్ఫిగరేషన్ అవసరం లేదు.

## ప్రవర్తన గమనికలు

- కంటెంట్ అనువాద APIలు అనువాదాన్ని ప్రాజెక్ట్ పాత్ రీరైటింగ్‌ నుంచి వేరుగా ఉంచుతాయి. కాల్ `rewrite_markdown_paths` లేదా `rewrite_notebook_paths` అనువదించిన కంటెంట్‌లో ప్రాజెక్ట్-సంబంధిత లింకులను లక్ష్య స్థానానికి అనుగుణంగా సర్దుబాటు చేయాల్సి వచ్చినప్పుడు స్పష్టంగా.
- ప్రాజెక్ట్ ఆర్కెస్ట్రేషన్ APIలు కంటెంట్ అనువాదానికి ఫైళ్ల గుర్తింపు, రైటింగ్, పాత్ రీరైటింగ్, మెటాడేటా, క్లీనప్ మరియు ఐచ్ఛిక నిరాకరణ ప్రకటనలతో సహా ప్రాజెక్ట్ ప్రవర్తనను జోడిస్తాయి.
- `run_translation` CLI ఉపయోగించే అదే Rich-ఆధారిత రిపోర్టర్ ద్వారా పురోగతి మరియు అంచనా సారాంశాలను ముద్రిస్తుంది. ఇంటరాక్టివ్ కాని అవుట్‌పుట్ సాధారణ టెక్స్ట్‌కు మారుతుంది.
- `dry_run=True` వర్చువల్ README అప్‌డేట్‌లను ఉపయోగించి అంచనాలను లెక్కిస్తుంది, కానీ README లేదా అనువాద ఫైళ్లను రాయదు.
- `groups` క్రమానుగతంగా ప్రాసెస్ చేయబడతాయి. పని ప్రారంభమయ్యే ముందు ఒకే సమగ్ర అంచనా ముద్రించబడుతుంది.
- చిత్ర అనువాదాన్ని ఎంచుకున్నప్పుడు, అనువాదం ప్రారంభమయ్యే ముందు Vision కాన్ఫిగరేషన్ లేకపోతే లోపం వస్తుంది.
- ఇప్పటికే ఉన్న అలియాస్-ఆధారిత భాషా ఫోల్డర్‌లు గుర్తించబడతాయి; రన్‌లో భాగంగా వాటిని ప్రామాణిక భాషా ఫోల్డర్ పేర్లకు మార్చవచ్చు.
- `run_review` అనువదించిన ఫైళ్లు లేకపోవడం, అనువాద మెటాడేటా లేకపోవడం లేదా పాతదై ఉండటం, తప్పుగా రూపొందిన Markdown frontmatter/code fences, మరియు చెల్లని అనువదించిన నోట్‌బుక్ JSON ఉన్నప్పుడు విఫలమవుతుంది.
- `run_review` స్థానిక Markdown మరియు చిత్ర లింకుల లక్ష్యాలు లేకపోతే, డిఫాల్ట్‌గా హెచ్చరికలుగా నివేదిస్తుంది.

## అంతర్గత కాల్ మార్గం

API CLI ఉపయోగించే అదే కోర్ అమలుకు అప్పగిస్తుంది:

అనువాదం:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, లేదా `translate_image_content` మెమరీలోని అనువాదం కోసం.
2. `co_op_translator.api.translation.rewrite_markdown_paths` లేదా `rewrite_notebook_paths` స్పష్టమైన పాత్ ప్రాసెసింగ్ కోసం.
3. `co_op_translator.api.translation.run_translation` పూర్తి ప్రాజెక్ట్ ఆర్కెస్ట్రేషన్ కోసం.
4. `co_op_translator.config.Config`, `LLMConfig`, మరియు `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Markdown, నోట్‌బుక్‌లు, చిత్రాల కోసం ప్రత్యేక ప్రాజెక్ట్ అనువాద మిక్సిన్‌లు.
8. దీనిలోని Markdown, నోట్‌బుక్, టెక్స్ట్ మరియు చిత్ర అనువాదకాలు `co_op_translator.core`.

సమీక్ష:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. దీనిలోని నిర్ణీత తనిఖీలు `co_op_translator.review.checks`

ఈ తరగతులు నిర్వహణదారులకు ఉపయోగకరమైనవి, కానీ ప్యాకేజీ-స్థాయి స్థిర APIలో ఎగుమతి చేయబడవు.

| తరగతి | మాడ్యూల్ | బాధ్యత |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | ప్రాజెక్ట్-స్థాయి అనువాదం, డైరెక్టరీ నిర్వహణ, ప్రతి భాషకు మెటాడేటా సాధారణీకరణ, అలాగే Markdown, నోట్‌బుక్ మరియు చిత్ర అనువాదకులకు అప్పగించడాన్ని సమన్వయం చేస్తుంది. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Markdown, నోట్‌బుక్‌లు, చిత్రాలు, పాతదైనదాని గుర్తింపు మరియు అనువాద మెటాడేటా అప్‌డేట్‌ల కోసం అసింక్రోనస్ ఫైల్ ప్రాసెసింగ్ పనిని నిర్వహిస్తుంది. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Markdown ఫైల్‌లను చదవడం, కంటెంట్ అనువాదం, పాత్ రీరైటింగ్, మెటాడేటా, నిరాకరణ ప్రకటనలు మరియు రైటింగ్‌ను సమన్వయం చేస్తుంది. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | నోట్‌బుక్ ఫైల్‌లను చదవడం, Markdown సెల్‌ల అనువాదం, పాత్ రీరైటింగ్, మెటాడేటా, నిరాకరణ ప్రకటనలు మరియు రైటింగ్‌ను సమన్వయం చేస్తుంది. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | మూల చిత్రాల గుర్తింపు, చిత్ర అనువాదం, అవుట్‌పుట్ పాత్‌లు, మెటాడేటా మరియు రైటింగ్‌ను సమన్వయం చేస్తుంది. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | అనువదించిన Markdown జతలను కనుగొంటుంది, అనువాద నాణ్యతను అంచనా వేస్తుంది మరియు తక్కువ-నమ్మక స్థాయి మరమ్మతు వర్క్‌ఫ్లోల కోసం నమ్మక స్థాయి మెటాడేటాను చదువుతుంది. |
| `ReviewRunner` | `co_op_translator.review.runner` | మూల ఫైళ్లు, లక్ష్య భాషలు మరియు కాన్ఫిగర్ చేసిన అనువాద మూలాల అంతటా నిర్ణీత సమీక్ష తనిఖీలను సమన్వయం చేస్తుంది. |
| `ReviewTarget` | `co_op_translator.review.targets` | ఒక మూల రూట్‌ను, అలాగే ఆ రూట్ కోసం సమీక్షించే అనువాద అవుట్‌పుట్ డైరెక్టరీని వివరిస్తుంది. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | పాత అలియాస్ భాషా ఫోల్డర్‌లను గుర్తించి, ప్రామాణిక BCP 47 ఫోల్డర్ మార్పిడి ప్రణాళికలను సిద్ధం చేస్తుంది. |
| `Config` | `co_op_translator.config.base_config` | లోడ్ చేస్తుంది `.env` ఫైళ్లను, అలాగే అవసరమైన LLM మరియు ఐచ్ఛిక Vision ప్రొవైడర్‌లు కాన్ఫిగర్ అయ్యాయో లేదో తనిఖీ చేస్తుంది. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Azure OpenAI, OpenAI లేదా Anthropic‌ను స్వయంచాలకంగా గుర్తిస్తుంది, అవసరమైన ఎన్విరాన్‌మెంట్ వేరియబుల్‌లను ధృవీకరిస్తుంది మరియు ప్రొవైడర్ కనెక్టివిటీ తనిఖీలను నిర్వహిస్తుంది. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | ఎంచుకున్న చిత్ర ప్రొవైడర్‌ను గుర్తించి, చిత్ర అనువాదం కోసం కనెక్టివిటీ తనిఖీలను నిర్వహిస్తుంది. |
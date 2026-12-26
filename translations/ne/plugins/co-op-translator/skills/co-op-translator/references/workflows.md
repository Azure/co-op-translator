# वर्कफ्लो आदेशहरू

परियोजनाको Python वातावरण प्रयोग गरी र स्रोतको मूल डाइरेक्टरीबाट आदेशहरू चलाउनुहोस्,
स्पष्ट रूपमा अर्को मूल डाइरेक्टरी नदिइएसम्म। उदाहरणका भाषाहरूलाई
प्रयोगकर्ताले चयन गरेका भाषाहरूले बदल्नुहोस्।

## रिपोजिटरी अनुवाद र सिङ्क्रोनाइजेसन

पूर्वनिर्धारित लेआउटका Markdown फाइल र नोटबुकहरूका लागि `translations/<lang>/` लेआउटमा:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

केवल `-md` नोटबुकहरू कार्यक्षेत्रबाहिर हुँदा प्रयोग गर्नुहोस्। सामग्री-प्रकारको फ्ल्याग नदिइएमा,
अनुवादमा छविहरू पनि समावेश हुन्छन् र Vision कन्फिगरेसन आवश्यक पर्छ।
समीक्षा CLI ले Markdown फाइल र नोटबुकहरू सँगै जाँच्छ; `run_review` लाई स्पष्ट प्रकारहरूसँग प्रयोग गर्नुहोस्
साँघुरो दायराको समीक्षा आवश्यक हुँदा। त्रुटिहरू भेटिएमा समीक्षाले शून्येतर निकास
स्थिति दिन्छ, वा Python मार्फत चलाउँदा `RuntimeError` उत्पन्न गर्छ।
रिपोर्ट गरिएका समस्याहरूलाई कार्यान्वयन विफलता मान्नुअघि जाँच्नुहोस्।

दोस्रो आदेशले सेवा प्रदायकलाई कल गर्छ र फाइलहरू लेख्छ। सामान्य सञ्चालनले
README का भाषा तालिकाहरू पनि अद्यावधिक गर्न, पुराना भाषा फोल्डरहरू माइग्रेट गर्न र
अनाथ अनुवादहरू सफा गर्न सक्छ। अन्तिम diff जाँच्नुहोस्। `-y` ले हटाउँछ
अन्तरक्रियात्मक प्रम्प्टहरू; यसले प्रयोगकर्ताको अनुमति विस्तार गर्दैन।

संरचित प्रगतिमा `co-op.translation.event.v1`प्रयोग हुन्छ। `type`, `stage_key`,
`language`, `current_path`, `completed`पढ्नुहोस्, र `total` उपलब्ध हुँदा पढ्नुहोस्। गणनाहरू
चरणअनुसारका हुन्छन्। केवल अन्तिम घटनामा होइन, त्रुटि र अन्तिम समीक्षा पनि जाँच्नुहोस्।
`--dry-run` ले घटना फाइल लेख्दैन।

अनुकूल लेआउटका लागि सार्वजनिक API प्रयोग गर्नुहोस्। नयाँ
CLI आउटपुट-डाइरेक्टरी फ्ल्यागहरूमा निर्भर नभई यसले काम गर्छ:

```python
from co_op_translator.api import run_review, run_translation

settings = dict(
    language_codes="ko ja",
    root_dir="./docs",
    translations_dir="i18n",
    markdown=True,
)
run_translation(**settings, dry_run=True)
# After checking the preview, run these in the same environment:
run_translation(**settings, json_events_path="translation-events.ndjson")
run_translation(**settings, dry_run=True)
run_review(**settings)
```

अनुकूल लेआउटहरूको समीक्षा सावधानीपूर्वक गर्नुहोस्: यदि कुनै निदानले सिर्जना गरिएका अनुवादहरूलाई
स्रोत फाइल ठान्छ भने, गणनाको अर्थ लगाउनुअघि खोज र बहिष्करणहरू जाँच्नुहोस्।
समीक्षा पास गराउन अनुवादहरू नमेट्नुहोस् वा चेतावनीको पूरै वर्ग दबाउनुहोस्।

पहिलेदेखि MCP प्रयोग भइरहेको भए, `run_translation` उही सेटिङहरूसहित कल गर्नुहोस् र
`dry_run=true`। पहिल्यै अनुमति दिइएको काम कार्यान्वयन गर्न, `dry_run=false` र
`confirm_write=true`सेट गर्नुहोस्। `ok`, `error`, र `events`जाँच्नुहोस्। `run_review`
पछि प्रयोग गर्नुहोस्। टुलका नामहरू होस्टअनुसार फरक नेमस्पेसमा हुन सक्छन्।

## एजेन्ट-सहायित Markdown

सार्वजनिक Python API र MCP ले उही prepare//finish सम्झौता प्रयोग गर्छन्। Python प्रयोग गर्दा,
यदि छुट्टाछुट्टै आदेशहरूले अवस्था साझा गर्नुपर्ने छ भने काम र अनुवाद गरिएका खण्डहरूलाई
स्रोत स्क्यानबाहिर UTF-8 JSON का रूपमा सुरक्षित गर्नुहोस्। शेलका
प्रक्रियाहरूबीच कामको अवस्था मेमोरीमा मात्र नराख्नुहोस्।

```python
from co_op_translator.api import (
    start_markdown_agent_translation,
    finish_markdown_agent_translation,
)

job = start_markdown_agent_translation(
    document=source_text,
    language_code="ko",
    source_path="docs/guide.md",
)
# Read job["chunks"]. Translate each chunk["source"] using chunk["prompt"].
# Keep every placeholder exactly as returned. Use chunk["id"] as chunk_id.
translated_chunks = [
    {"chunk_id": chunk_id, "translated_text": translated_text}
    for chunk_id, translated_text in completed_translations
]
result = finish_markdown_agent_translation(job, translated_chunks)
# Inspect result["warnings"], then use result["content"].
```

`source_text` र `completed_translations` माथिका सामग्री होस्ट एजेन्टले उपलब्ध गराएका स्रोत र वास्तविक
अनुवादहरू हुन्। यी स्वचालित सेवा-प्रदायक चक्र होइनन्। यदि गन्तव्यले सापेक्ष पथहरू परिवर्तन गर्छ भने,
बचत गर्नुअघि कल गर्नुहोस् र पुनर्लेखन गरिएका कोड उदाहरणहरू जाँच्नुहोस्: `rewrite_markdown_paths`
बचत गर्नुअघि पुनर्लेखन गरिएका कोड उदाहरणहरू जाँच्नुहोस्:

```python
from co_op_translator.api import rewrite_markdown_paths

content = rewrite_markdown_paths(
    result["content"],
    source_path="docs/guide.md",
    target_path="translations/ko/docs/guide.md",
    policy={
        "language_code": "ko",
        "root_dir": ".",
        "translations_dir": "translations",
        "translation_types": ["markdown"],
    },
)
```

MCP प्रयोग गर्दा, पूरा मूल `job` र अनुवाद गरिएका खण्डहरू
`finish_markdown_agent_translation`मा पठाउनुहोस्, त्यसपछि फर्काइएका `content`.

## एजेन्ट-सहायित नोटबुकहरू

प्रयोग गर्नुहोस् `start_notebook_agent_translation(notebook, language_code, source_path)` र
`finish_notebook_agent_translation(job, translated_chunks)` यसको सट्टा। फर्काइएका Markdown-सेलका खण्डहरू अनुवाद गर्नुहोस्।
सेल ID, कोड, आउटपुट, कार्यान्वयन गणना र नोटबुक मेटाडेटा जस्ताको तस्तै राख्नुहोस्।
प्रयोग गर्नुहोस् `rewrite_notebook_paths` परिवर्तित पथहरूका लागि।
समाप्ति नतिजाले JSON स्ट्रिङलाई `result["notebook"]`मा भण्डारण गर्छ; Markdown
ले `result["content"]`प्रयोग गर्छ। `result["warnings"]`जाँच्नुहोस्, नोटबुक
JSON पार्स गर्नुहोस्, र Markdown नभएका सेलहरूलाई स्रोतसँग तुलना गर्नुहोस्।

## कन्फिगरेसन र हालको सन्दर्भ

पहिलेदेखिको कन्फिगरेसन प्रयोग गर्नुहोस्। रिपोजिटरी ब्याचहरूका लागि Azure OpenAI, OpenAI वा
Anthropic का प्रमाण-पत्रहरू चाहिन्छ; छविको पाठका लागि Azure AI Vision पनि आवश्यक हुन्छ। माथिको होस्ट
एजेन्ट मोडले ती सेवा-प्रदायकका प्रमाण-पत्रहरू प्रयोग गर्दैन।

- [सेवा-प्रदायक कन्फिगरेसन](https://azure.github.io/co-op-translator/configuration/)
- [Python API](https://azure.github.io/co-op-translator/api/)
- [MCP सेटअप र टुलहरू](https://azure.github.io/co-op-translator/mcp/)
- [CLI सन्दर्भ](https://azure.github.io/co-op-translator/cli/)

व्यवहार फरक भएमा स्थापित संस्करणको मद्दत र यी सन्दर्भहरू हेर्नुहोस्।
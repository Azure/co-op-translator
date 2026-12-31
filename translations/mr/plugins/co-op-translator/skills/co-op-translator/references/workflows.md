# कार्यप्रवाह आदेश

प्रकल्पाच्या Python environment मध्ये आणि source root मधून आदेश चालवा,
स्पष्ट root दिलेला नसेल तर. उदाहरणातील भाषांच्या जागी
वापरकर्त्याने निवडलेल्या भाषा वापरा.

## रिपॉझिटरी भाषांतर आणि समक्रमण

डीफॉल्ट `translations/<lang>/` मांडणीतील Markdown आणि notebooks साठी:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

फक्त `-md` notebooks कार्यक्षेत्राबाहेर असतील तेव्हाच वापरा. content-type flag नसल्यास,
भाषांतरामध्ये images समाविष्ट असतात आणि Vision कॉन्फिगरेशन आवश्यक असते.
review CLI Markdown आणि notebooks एकत्र तपासते; `run_review` लहान व्याप्तीचा review आवश्यक असल्यास स्पष्ट प्रकारांसह
वापरा. त्रुटी आढळल्यास review नॉन-झिरो exit
स्थिती दाखवतो किंवा `RuntimeError` Python द्वारे वापरल्यास अपवाद निर्माण करतो. नोंदवलेल्या
समस्यांची तपासणी करा; त्यांना execution failure समजू नका.

दुसरा आदेश provider ला विनंत्या पाठवतो आणि files लिहितो. सामान्य orchestration
README मधील भाषा तक्तेही अद्ययावत करू शकते, जुन्या भाषा folders स्थलांतरित करू शकते आणि
अनाथ भाषांतरित files हटवू शकते. अंतिम diff तपासा. `-y` परस्परसंवादी
सूचना काढून टाकतो; त्यामुळे वापरकर्त्याची अधिकृतता वाढत नाही.

संरचित प्रगतीसाठी `co-op.translation.event.v1`वापरा. वाचा `type`, `stage_key`,
`language`, `current_path`, `completed`आणि `total` उपलब्ध असल्यास. मोजण्या
टप्प्यानुसार असतात. केवळ शेवटच्या घटनेऐवजी त्रुटी आणि अंतिम review तपासा.
`--dry-run` event file लिहित नाही.

सानुकूल मांडणींसाठी सार्वजनिक API वापरा. हे नवीन CLI output-directory flags वर
अवलंबून न राहता कार्य करते:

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

सानुकूल मांडण्यांचा काळजीपूर्वक review करा: diagnostics मध्ये तयार केलेली भाषांतरे
source files म्हणून गणली जात असल्यास, मोजणीचा अर्थ लावण्यापूर्वी discovery आणि exclusions तपासा.
review यशस्वी करण्यासाठी भाषांतरे हटवू नका किंवा संपूर्ण warning class दडपू नका.

आधीपासूनच्या MCP साठी, `run_translation` समान settings सह आणि
`dry_run=true`वापरा. आधीच अधिकृत केलेले काम execute करण्यासाठी, `dry_run=false` आणि
`confirm_write=true`सेट करा. तपासा `ok`, `error`आणि `events`. त्यानंतर `run_review`
वापरा. Tool names मध्ये host-विशिष्ट namespace असू शकते.

## एजंटच्या सहाय्याने Markdown

सार्वजनिक Python API आणि MCP मध्ये समान prepare//finish करार वापरला जातो. Python वापरताना,
स्वतंत्र आदेशांमध्ये state सामायिक करायची असल्यास job आणि भाषांतरित chunks UTF-8 JSON म्हणून source scan च्या बाहेर
जतन करा. shell processes दरम्यान job state केवळ memory मध्ये
ठेवू नका.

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

`source_text` आणि `completed_translations` वरील हे host agent ने पुरवलेले source आणि प्रत्यक्ष
भाषांतरे आहेत. हे स्वयंचलित provider loop नाही.
destination मुळे relative paths बदलत असल्यास, जतन करण्यापूर्वी `rewrite_markdown_paths`
वापरा आणि पुन्हा लिहिलेली code examples तपासा:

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

MCP सह, पूर्ण मूळ `job` आणि भाषांतरित chunks
`finish_markdown_agent_translation`कडे पाठवा, नंतर परत आलेले `content`.

## एजंटच्या सहाय्याने notebooks

वापरा `start_notebook_agent_translation(notebook, language_code, source_path)` आणि
`finish_notebook_agent_translation(job, translated_chunks)` त्याऐवजी. परत आलेल्या Markdown-cell chunks चे भाषांतर करा.
cell IDs, code, outputs, execution counts आणि notebook metadata जसेच्या तसे ठेवा. बदललेल्या paths साठी
वापरा. `rewrite_notebook_paths` .
finish result मध्ये JSON string `result["notebook"]`मध्ये साठवली जाते; Markdown
वापरते `result["content"]`. तपासा `result["warnings"]`, notebook JSON parse करा
आणि Markdown नसलेल्या cells ची source शी तुलना करा.

## कॉन्फिगरेशन आणि सध्याचा संदर्भ

विद्यमान कॉन्फिगरेशन वापरा. रिपॉझिटरीच्या batch कामांसाठी Azure OpenAI, OpenAI किंवा
Anthropic credentials आवश्यक आहेत; images मधील मजकुरासाठी Azure AI Vision देखील आवश्यक आहे. वरील host
agent mode मध्ये हे provider credentials वापरले जात नाहीत.

- [Provider कॉन्फिगरेशन](https://azure.github.io/co-op-translator/configuration/)
- [Python API](https://azure.github.io/co-op-translator/api/)
- [MCP सेटअप आणि tools](https://azure.github.io/co-op-translator/mcp/)
- [CLI संदर्भ](https://azure.github.io/co-op-translator/cli/)

वर्तन वेगळे असल्यास, स्थापित आवृत्तीची help आणि हे संदर्भ पाहा.
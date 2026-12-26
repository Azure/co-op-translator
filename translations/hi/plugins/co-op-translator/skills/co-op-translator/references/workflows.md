# वर्कफ़्लो कमांड

कमांड प्रोजेक्ट के Python परिवेश का उपयोग करके और स्रोत रूट से चलाएँ,
जब तक कि कोई स्पष्ट रूट न दिया गया हो। उदाहरण में दी गई भाषाओं को
उपयोगकर्ता की पसंद की भाषाओं से बदलें।

## रिपॉज़िटरी का अनुवाद और सिंक्रनाइज़ेशन

डिफ़ॉल्ट `translations/<lang>/` लेआउट में:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

केवल `-md` का उपयोग तब करें जब नोटबुक दायरे से बाहर हों। सामग्री-प्रकार फ़्लैग के बिना,
अनुवाद में छवियाँ शामिल होती हैं और इसके लिए Vision कॉन्फ़िगरेशन आवश्यक है।
समीक्षा CLI, Markdown और नोटबुक की एक साथ जाँच करता है; `run_review` के साथ
अधिक सीमित समीक्षा की आवश्यकता होने पर स्पष्ट प्रकारों का उपयोग करें। त्रुटियाँ मिलने पर समीक्षा गैर-शून्य एक्ज़िट
स्थिति रिपोर्ट करती है, या Python के माध्यम से `RuntimeError` उत्पन्न करती है।
इसे निष्पादन की विफलता मानने से पहले रिपोर्ट की गई समस्याओं की जाँच करें।

दूसरा कमांड प्रोवाइडर को कॉल करता है और फ़ाइलें लिखता है। सामान्य ऑर्केस्ट्रेशन
README की भाषा तालिकाएँ भी अपडेट कर सकता है, पुरानी भाषा फ़ोल्डरों को माइग्रेट कर सकता है, और
अनाथ अनुवादों को साफ़ कर सकता है। अंतिम diff की जाँच करें। `-y` इंटरैक्टिव
प्रॉम्प्ट हटाता है; इससे उपयोगकर्ता की अनुमति का दायरा नहीं बढ़ता।

संरचित प्रगति में `co-op.translation.event.v1`का उपयोग होता है। `type`, `stage_key`,
`language`, `current_path`, `completed`और `total` उपलब्ध होने पर इनकी जानकारी पढ़ें। गणनाएँ
चरण-विशिष्ट होती हैं। केवल अंतिम इवेंट पर निर्भर न रहें; त्रुटियों और अंतिम समीक्षा की जाँच करें।
`--dry-run` इवेंट फ़ाइल नहीं लिखता।

कस्टम लेआउट के लिए सार्वजनिक API का उपयोग करें। यह नए
CLI आउटपुट-डायरेक्टरी फ़्लैग पर निर्भर हुए बिना काम करता है:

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

कस्टम लेआउट की सावधानी से समीक्षा करें: यदि कोई डायग्नोस्टिक जनरेट किए गए अनुवादों को
स्रोत फ़ाइलें मानता है, तो संख्या का अर्थ समझने से पहले खोज और अपवर्जन की जाँच करें।
समीक्षा पास कराने के लिए अनुवाद न हटाएँ और न ही चेतावनियों की किसी पूरी श्रेणी को दबाएँ।

मौजूदा MCP के लिए, कॉल करें `run_translation` उन्हीं सेटिंग्स के साथ और
`dry_run=true`पहले से अधिकृत काम निष्पादित करने के लिए, सेट करें `dry_run=false` और
`confirm_write=true`की जाँच करें `ok`, `error`और `events`। उपयोग करें `run_review`
बाद में। टूल नामों में होस्ट-विशिष्ट नेमस्पेस हो सकता है।

## एजेंट-सहायता प्राप्त Markdown

सार्वजनिक Python API और MCP एक ही prepare/finish अनुबंध का उपयोग करते हैं। Python के साथ,
यदि अलग-अलग कमांड को स्थिति साझा करनी हो, तो जॉब और अनुवादित चंक्स को स्रोत स्कैन के बाहर UTF-8 JSON के रूप में
सहेजें। शेल प्रक्रियाओं के बीच जॉब की स्थिति केवल मेमोरी में न रखें।
।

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

`source_text` और `completed_translations` ऊपर दिए गए स्रोत और होस्ट एजेंट द्वारा दिए गए वास्तविक
अनुवाद हैं। ये स्वचालित प्रोवाइडर लूप नहीं हैं। यदि गंतव्य में रिलेटिव पथ बदलते हैं, तो सहेजने से पहले
कॉल करें `rewrite_markdown_paths`
और दोबारा लिखे गए कोड उदाहरणों की जाँच करें:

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

MCP के साथ, पूरा मूल `job` और अनुवादित चंक्स भेजें
`finish_markdown_agent_translation`को, फिर लौटाए गए `content`.

## एजेंट-सहायता प्राप्त नोटबुक

का उपयोग करें `start_notebook_agent_translation(notebook, language_code, source_path)` और
`finish_notebook_agent_translation(job, translated_chunks)` इसके बजाय। लौटाए गए Markdown-सेल चंक्स का अनुवाद करें। सेल ID, कोड, आउटपुट, निष्पादन
गणनाएँ और नोटबुक मेटाडेटा सुरक्षित रखें। बदले हुए पथों के लिए
का उपयोग करें। `rewrite_notebook_paths` बदले हुए पथों के लिए।
finish परिणाम JSON स्ट्रिंग को `result["notebook"]`में रखता है; Markdown
का उपयोग करता है `result["content"]`। `result["warnings"]`की जाँच करें, नोटबुक
JSON को पार्स करें और गैर-Markdown सेल की स्रोत से तुलना करें।

## कॉन्फ़िगरेशन और वर्तमान संदर्भ

मौजूदा कॉन्फ़िगरेशन का उपयोग करें। रिपॉज़िटरी बैचों के लिए Azure OpenAI, OpenAI या
Anthropic क्रेडेंशियल आवश्यक हैं; छवियों के पाठ के लिए Azure AI Vision भी आवश्यक है। ऊपर दिया गया होस्ट
एजेंट मोड इन प्रोवाइडर क्रेडेंशियल का उपयोग नहीं करता।

- [प्रोवाइडर कॉन्फ़िगरेशन](https://azure.github.io/co-op-translator/configuration/)
- [Python API](https://azure.github.io/co-op-translator/api/)
- [MCP सेटअप और टूल](https://azure.github.io/co-op-translator/mcp/)
- [CLI संदर्भ](https://azure.github.io/co-op-translator/cli/)

व्यवहार अलग होने पर इंस्टॉल किए गए संस्करण की सहायता और इन संदर्भों को देखें।
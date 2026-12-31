# अपना वर्कफ़्लो चुनें

Co-op Translator का उपयोग तीन तरीकों से किया जा सकता है: CLI, Python API और MCP सर्वर। इनमें अनुवाद की समान क्षमताएँ हैं, लेकिन हर तरीका अलग वर्कफ़्लो के लिए उपयुक्त है।

इस पृष्ठ का उपयोग तब करें जब आप तय कर रहे हों कि शुरुआत कहाँ से करें।

**यदि आप अनुवादों को हाथ से संपादित करते हैं:** डिफ़ॉल्ट CLI और Actions वर्कफ़्लो बदली हुई स्रोत फ़ाइलों का पूरा पुनः अनुवाद करते हैं, इसलिए उन फ़ाइलों में आपकी शब्दावली अधिलेखित हो सकती है। अपडेट स्वीकार करने से पहले अंतर की समीक्षा करें। स्वीकार किए गए संपादनों को Markdown ब्लॉक-स्तर पर सुरक्षित रखने के लिए वैकल्पिक [Python API अनुवाद स्थिति प्रदाता](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## त्वरित निर्णय

| यदि आप चाहते हैं कि... | उपयोग करें | यहाँ से शुरू करें |
| --- | --- | --- |
| टर्मिनल से किसी रिपॉज़िटरी का अनुवाद या समीक्षा करना | CLI | [CLI संदर्भ](cli.md) |
| किसी Python स्क्रिप्ट, सेवा, notebook या CI जॉब में अनुवाद जोड़ना | Python API | [Python API](api.md) |
| किसी AI एजेंट से रिपॉज़िटरी के दस्तावेज़ों का अनुवाद या सिंक्रनाइज़ेशन करवाना | एजेंट स्किल | [AI एजेंट वर्कफ़्लो](agents.md) |
| किसी एडिटर या MCP-संगत क्लाइंट से अनुवाद टूल इस्तेमाल करवाना | MCP सर्वर | [MCP सर्वर](mcp.md) |
| किसी ऐसे Markdown दस्तावेज़, notebook या इमेज का अनुवाद करना जिसे आपके ऐप ने पहले से लोड किया हो | Python API या MCP सर्वर | [Python API](api.md) या [MCP सर्वर](mcp.md) |
| मानक आउटपुट फ़ोल्डरों और मेटाडेटा के साथ पूरी रिपॉज़िटरी का अनुवाद करना | CLI या `run_translation` | [CLI संदर्भ](cli.md) या [Python API](api.md) |

## CLI का उपयोग कब करें

जब कोई व्यक्ति या CI जॉब शेल से रिपॉज़िटरी अनुवाद चला रहा हो, तो CLI चुनें।

जब आप चाहते हों कि Co-op Translator प्रोजेक्ट फ़ाइलों को खोजे, अनुवादित आउटपुट बनाए, प्रोजेक्ट का लेआउट सुरक्षित रखे, मेटाडेटा अपडेट करे और समीक्षा कमांड चलाए, तो CLI सबसे सीधा तरीका है।

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

यह उदाहरण Markdown और notebooks का अनुवाद करता है। जोड़ें `-img` केवल कॉन्फ़िगर करने के बाद [इमेज प्रोवाइडर](configuration.md#azure-ai-vision)। Markdown के पहले अनुवाद के लिए, यह तरीका अपनाएँ: [आपका पहला अनुवाद](first-translation.md).

इन स्थितियों के लिए उपयुक्त:

- आप अपने टर्मिनल से किसी रिपॉज़िटरी का अनुवाद कर रहे हैं।
- आप CI या रिलीज़ वर्कफ़्लो के लिए एक बार-बार चलाया जा सकने वाला कमांड चाहते हैं।
- आप अंतर्निहित प्रोजेक्ट खोज, आउटपुट पाथ, मेटाडेटा, सफ़ाई और समीक्षा चाहते हैं।
- आप Python कोड लिखने के बजाय कमांड इंटरफ़ेस पसंद करते हैं।

## Python API का उपयोग कब करें

जब आप चाहते हों कि वर्कफ़्लो कोड के नियंत्रण में हो, तो Python API चुनें।

यह API ऐप्लिकेशन, ऑटोमेशन स्क्रिप्ट, notebooks, सेवाओं और कस्टम पाइपलाइनों के लिए उपयोगी है। इससे आप अलग-अलग फ़ाइलों के लिए निम्न-स्तरीय सामग्री अनुवाद API कॉल कर सकते हैं या CLI द्वारा इस्तेमाल किए जाने वाले उसी रिपॉज़िटरी-स्तरीय ऑर्केस्ट्रेशन को चला सकते हैं।

एक Markdown दस्तावेज़ का अनुवाद करें और तय करें कि उसे कहाँ सहेजना है:

```python
import asyncio
from pathlib import Path

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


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
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

Python से रिपॉज़िटरी का अनुवाद चलाएँ:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    notebook=True,
    images=False,
    dry_run=True,
)
```

इन स्थितियों के लिए उपयुक्त:

- आपका ऐप पहले से फ़ाइलें, बफ़र, notebooks या इमेज बाइट पढ़ता है।
- आपको कस्टम सत्यापन, संग्रहण, लॉगिंग, पुनः प्रयास या अनुमोदन वर्कफ़्लो चाहिए।
- आप पूरी रिपॉज़िटरी को संसाधित किए बिना किसी एक दस्तावेज़, notebook या इमेज का अनुवाद करना चाहते हैं।
- आप रिपॉज़िटरी का अनुवाद चाहते हैं, लेकिन शेल कमांड के बजाय Python ऑटोमेशन से।

## MCP सर्वर का उपयोग कब करें

जब आप चाहते हों कि कोई एजेंट, एडिटर या MCP-संगत क्लाइंट Co-op Translator टूल इस्तेमाल करे, तो MCP सर्वर चुनें।

सामान्य स्थानीय सेटअप में, उपयोगकर्ता को सर्वर को हाथ से चालू रखकर नहीं चलाना पड़ता। MCP क्लाइंट उसे शुरू करता है `co-op-translator-mcp` के माध्यम से `stdio` जब उसे टूल की ज़रूरत होती है।

एजेंट उपयोगकर्ता के ऐसे अनुरोधों को संभाल सकता है:

- "इस Markdown फ़ाइल का कोरियाई में अनुवाद करें और लिंक सही रखें।"
- "इस Markdown फ़ाइल का कोरियाई में एजेंट-सहायता वाले MCP वर्कफ़्लो से अनुवाद करें और अनुवादित अंशों के लिए अपना मॉडल इस्तेमाल करें।"
- "इस notebook का कोरियाई में अनुवाद करें, कोड सेल सुरक्षित रखें और notebook को फिर से बनाने के लिए Co-op Translator MCP का उपयोग करें।"
- "इस इमेज के पाठ का जापानी में अनुवाद करें और परिणाम सहेजें।"
- "रिपॉज़िटरी का स्पैनिश में अनुवाद करने का ड्राई रन करें और बताएं कि क्या बदलेगा।"
- "जाँचें कि कोरियाई अनुवाद आउटपुट नवीनतम है या नहीं।"

Markdown और notebooks के लिए MCP दो मोड में काम कर सकता है:

| मोड | कब उपयोग करें | मुख्य टूल |
| --- | --- | --- |
| एजेंट-सहायता प्राप्त | MCP होस्ट एजेंट को Co-op Translator LLM प्रदाता के क्रेडेंशियल के बिना, अपने मॉडल से अंशों का अनुवाद करना चाहिए। | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| प्रदाता-आधारित | Co-op Translator को सीधे Azure OpenAI, OpenAI या Anthropic को कॉल करना चाहिए। | `translate_markdown_content`, `translate_notebook_content` |

MCP प्रदाता-आधारित Markdown टूल कॉल का प्रारूप:

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Setup\n\nInstall Co-op Translator first.",
    "language_code": "ko",
    "options": {
      "source_path": "docs/setup.md"
    }
  }
}
```

MCP इमेज टूल कॉल का प्रारूप:

```json
{
  "tool": "translate_image_content",
  "arguments": {
    "image_path": "assets/architecture.png",
    "language_code": "ko",
    "output_path": "translated_images/ko/assets/architecture.png"
  }
}
```

MCP के ज़रिए रिपॉज़िटरी अनुवाद डिफ़ॉल्ट रूप से ड्राई रन होता है:

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": ["ko"],
    "translate_markdown": true,
    "translate_notebooks": true,
    "translate_images": false,
    "dry_run": true
  }
}
```

इन स्थितियों के लिए उपयुक्त:

- आप किसी एजेंट या एडिटर के भीतर प्राकृतिक भाषा में अनुवाद वर्कफ़्लो चाहते हैं।
- आप Markdown या notebook का ऐसा अनुवाद चाहते हैं जिसमें होस्ट एजेंट मॉडल तैयार किए गए अंशों का अनुवाद करे।
- आप चाहते हैं कि एजेंट पूरी रिपॉज़िटरी के बजाय चुनी हुई सामग्री का अनुवाद करे।
- आप रिपॉज़िटरी-व्यापी बदलाव लिखने से पहले अनुमोदन का चरण चाहते हैं।
- आप Markdown, notebook, इमेज, समीक्षा और पाथ-रीराइटिंग टूल उपलब्ध कराने वाला एक इंटरफ़ेस चाहते हैं।

## ये एक-दूसरे के साथ कैसे काम करते हैं

रिपॉज़िटरी का अनुवाद करने वाले लोगों के लिए CLI सबसे अच्छा डिफ़ॉल्ट विकल्प है। जब वर्कफ़्लो आपके कोड के नियंत्रण में हो, तो Python API सबसे उपयुक्त है। जब वर्कफ़्लो किसी एजेंट या एडिटर के नियंत्रण में हो, तो MCP सर्वर सबसे उपयुक्त है।

तीनों तरीके एक ही सार्वजनिक Co-op Translator API का उपयोग करते हैं। इसलिए आप CLI से शुरुआत कर सकते हैं, बाद में Python से ऑटोमेशन कर सकते हैं और एजेंट-आधारित वर्कफ़्लो की ज़रूरत पड़ने पर MCP क्लाइंट को वही क्षमताएँ उपलब्ध करा सकते हैं।
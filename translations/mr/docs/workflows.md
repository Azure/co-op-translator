# तुमचा कार्यप्रवाह निवडा

Co-op Translator तीन प्रकारे वापरता येतो: CLI, Python API आणि MCP सर्व्हर. त्यांची भाषांतर क्षमता सारखीच आहे, पण प्रत्येक वेगळ्या कार्यप्रवाहासाठी योग्य आहे.

कुठून सुरुवात करायची हे ठरवत असताना हे पृष्ठ वापरा.

**तुम्ही भाषांतरे हाताने संपादित करत असल्यास:** डीफॉल्ट CLI आणि Actions कार्यप्रवाह बदललेल्या स्रोत फाइल्सचे संपूर्ण पुन्हा भाषांतर करतात, त्यामुळे त्या फाइल्समधील तुमची शब्दरचना अधिलिखित होऊ शकते. अपडेट स्वीकारण्यापूर्वी diff तपासा. स्वीकारलेल्या संपादनांचे Markdown ब्लॉक-स्तरीय जतन करण्यासाठी, पर्यायी [Python API translation state provider](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## झटपट निर्णय

| तुम्हाला ... करायचे असल्यास | वापरा | येथून सुरुवात करा |
| --- | --- | --- |
| टर्मिनलमधून रेपॉझिटरीचे भाषांतर करा किंवा पुनरावलोकन करा | CLI | [CLI संदर्भ](cli.md) |
| Python script, service, notebook किंवा CI job मध्ये भाषांतर जोडा | Python API | [Python API](api.md) |
| AI एजंटकडून रेपॉझिटरी दस्तऐवजांचे भाषांतर किंवा समक्रमण करून घ्या | एजंट कौशल्य | [AI एजंट कार्यप्रवाह](agents.md) |
| एडिटर किंवा MCP-सुसंगत क्लायंटला भाषांतर साधने वापरू द्या | MCP सर्व्हर | [MCP सर्व्हर](mcp.md) |
| तुमच्या अॅपने आधीच लोड केलेल्या एका Markdown दस्तऐवजाचे, notebook चे किंवा image चे भाषांतर करा | Python API किंवा MCP सर्व्हर | [Python API](api.md) किंवा [MCP सर्व्हर](mcp.md) |
| ठरावीक आउटपुट फोल्डर आणि मेटाडेटासह संपूर्ण रेपॉझिटरीचे भाषांतर करा | CLI किंवा `run_translation` | [CLI संदर्भ](cli.md) किंवा [Python API](api.md) |

## CLI कधी वापरावे

एखादी व्यक्ती किंवा CI job shell मधून रेपॉझिटरी भाषांतर चालवत असेल, तेव्हा CLI निवडा.

Co-op Translator ने प्रोजेक्ट फाइल्स शोधाव्यात, भाषांतरित आउटपुट तयार करावे, प्रोजेक्टची रचना जतन करावी, मेटाडेटा अपडेट करावा आणि पुनरावलोकनाच्या कमांड चालवाव्यात असे तुम्हाला हवे असल्यास CLI हा सर्वात थेट मार्ग आहे.

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

या उदाहरणात Markdown आणि notebooks चे भाषांतर होते. जोडा `-img` फक्त कॉन्फिगर केल्यानंतर [प्रतिमा प्रदाता](configuration.md#azure-ai-vision). फक्त Markdown साठीच्या पहिल्या रनसाठी, अनुसरण करा [तुमचे पहिले भाषांतर](first-translation.md).

योग्य पर्याय:

- तुम्ही टर्मिनलमधून रेपॉझिटरीचे भाषांतर करत आहात.
- CI किंवा रिलीज कार्यप्रवाहांसाठी तुम्हाला पुन्हा वापरता येणारी कमांड हवी आहे.
- तुम्हाला प्रोजेक्ट शोधणे, आउटपुटचे मार्ग, मेटाडेटा, साफसफाई आणि पुनरावलोकन यांसाठी अंगभूत सुविधा हव्या आहेत.
- Python कोड लिहिण्याऐवजी कमांड इंटरफेस वापरणे तुम्हाला पसंत आहे.

## Python API कधी वापरावे

तुमच्या स्वतःच्या कोडने कार्यप्रवाह नियंत्रित करावा असेल, तेव्हा Python API निवडा.

अॅप्लिकेशन्स, ऑटोमेशन स्क्रिप्ट्स, notebooks, सेवा आणि सानुकूल पाइपलाइन्ससाठी API उपयुक्त आहे. याच्या मदतीने तुम्ही वैयक्तिक फाइल्ससाठी कमी-स्तरीय मजकूर भाषांतर API कॉल करू शकता किंवा CLI वापरत असलेलेच रेपॉझिटरी-स्तरीय समन्वयन चालवू शकता.

एका Markdown दस्तऐवजाचे भाषांतर करा आणि तो कुठे जतन करायचा ते ठरवा:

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

Python मधून रेपॉझिटरीचे भाषांतर चालवा:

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

योग्य पर्याय:

- तुमचे अॅप्लिकेशन आधीच फाइल्स, buffers, notebooks किंवा image bytes वाचते.
- तुम्हाला सानुकूल प्रमाणीकरण, संचयन, लॉगिंग, पुन्हा प्रयत्न किंवा मंजुरीची प्रक्रिया हवी आहे.
- संपूर्ण रेपॉझिटरीवर प्रक्रिया न करता एका दस्तऐवजाचे, notebook चे किंवा image चे भाषांतर करायचे आहे.
- तुम्हाला रेपॉझिटरीचे भाषांतर करायचे आहे, पण shell कमांडऐवजी Python ऑटोमेशनमधून.

## MCP सर्व्हर कधी वापरावा

एखाद्या एजंटने, एडिटरने किंवा MCP-सुसंगत क्लायंटने Co-op Translator साधने वापरावीत असेल, तेव्हा MCP सर्व्हर निवडा.

नेहमीच्या स्थानिक सेटअपमध्ये वापरकर्त्याला सर्व्हर स्वतःहून सतत चालू ठेवावा लागत नाही. MCP क्लायंट तो सुरू करतो `co-op-translator-mcp` गरजेनुसार `stdio` जेव्हा त्याला साधनांची आवश्यकता असते.

एजंट हाताळू शकेल अशा वापरकर्त्याच्या विनंत्यांची उदाहरणे:

- "या Markdown फाइलचे कोरियनमध्ये भाषांतर करा आणि लिंक्स योग्य ठेवा."
- "या Markdown फाइलचे कोरियनमध्ये भाषांतर करण्यासाठी एजंट-सहाय्यित MCP कार्यप्रवाह वापरा आणि भाषांतरित भागांसाठी तुमचे स्वतःचे मॉडेल वापरा."
- "या notebook चे कोरियनमध्ये भाषांतर करा, कोड सेल जतन करा आणि notebook पुन्हा तयार करण्यासाठी Co-op Translator MCP वापरा."
- "या image मधील मजकूर जपानीमध्ये भाषांतरित करा आणि परिणाम जतन करा."
- "स्पॅनिश भाषांतराची रेपॉझिटरीसाठी ड्राय रन करा आणि काय बदल होईल ते मला सांगा."
- "कोरियन भाषांतराचे आउटपुट अद्ययावत आहे का ते तपासा."

Markdown आणि notebooks साठी MCP दोन पद्धतींनी काम करू शकते:

| पद्धत | कधी वापरावे | मुख्य साधने |
| --- | --- | --- |
| एजंट-सहाय्यित | MCP होस्ट एजंटने Co-op Translator LLM provider ची क्रेडेन्शियल्स न वापरता, स्वतःच्या मॉडेलने भागांचे भाषांतर करावे. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Provider-आधारित | Co-op Translator ने थेट Azure OpenAI, OpenAI किंवा Anthropic ला कॉल करावे. | `translate_markdown_content`, `translate_notebook_content` |

MCP provider-आधारित Markdown टूल कॉलचा नमुना:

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

MCP image टूल कॉलचा नमुना:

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

MCP द्वारे रेपॉझिटरी भाषांतरासाठी डीफॉल्टने ड्राय रन केले जाते:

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

योग्य पर्याय:

- एजंट किंवा एडिटरमध्ये नैसर्गिक भाषेतील भाषांतर कार्यप्रवाह हवे आहेत.
- होस्ट एजंट मॉडेलने तयार केलेल्या भागांचे भाषांतर करावे असे Markdown किंवा notebook भाषांतर हवे आहे.
- संपूर्ण रेपॉझिटरीऐवजी निवडलेल्या मजकुराचे भाषांतर एजंटने करावे असे तुम्हाला वाटते.
- संपूर्ण रेपॉझिटरीमध्ये बदल लिहिण्यापूर्वी मंजुरीची पायरी हवी आहे.
- Markdown, notebook, image, पुनरावलोकन आणि मार्ग-पुन्हा-लिहिण्याची साधने उपलब्ध करून देणारा एकच इंटरफेस हवा आहे.

## हे एकत्र कसे कार्य करतात

रेपॉझिटरीचे भाषांतर करणाऱ्या व्यक्तींसाठी CLI हा सर्वोत्तम डीफॉल्ट पर्याय आहे. तुमचा कोड कार्यप्रवाह नियंत्रित करत असल्यास Python API सर्वोत्तम आहे. एजंट किंवा एडिटर कार्यप्रवाह नियंत्रित करत असल्यास MCP सर्व्हर सर्वोत्तम आहे.

तिन्ही पर्याय समान सार्वजनिक Co-op Translator API वापरतात. त्यामुळे तुम्ही CLI ने सुरुवात करू शकता, नंतर Python वापरून ऑटोमेशन करू शकता आणि एजंटद्वारे चालवल्या जाणाऱ्या कार्यप्रवाहांची गरज भासल्यास MCP क्लायंटना त्याच क्षमता उपलब्ध करून देऊ शकता.
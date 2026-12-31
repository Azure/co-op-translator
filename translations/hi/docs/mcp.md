# MCP सर्वर

Co-op Translator में एजेंटों, एडिटरों और MCP-संगत क्लाइंट्स के लिए Model Context Protocol सर्वर शामिल है।

डिफ़ॉल्ट स्थानीय सेटअप में, उपयोगकर्ताओं को अलग सर्वर हाथ से चालू रखने की आवश्यकता नहीं होती। वे अपना MCP क्लाइंट कॉन्फ़िगर करते हैं, और क्लाइंट Co-op Translator के टूल की आवश्यकता होने पर उसे `co-op-translator-mcp` अपने-आप `stdio` चालू करता है।

यदि आप CLI, Python API और MCP में से चुन रहे हैं, तो शुरुआत करें [अपना वर्कफ़्लो चुनें](workflows.md).

MCP का उपयोग तब करें, जब आप चाहते हों कि कोई एजेंट या एडिटर सीधे Co-op Translator को कॉल करे:

| उपयोगकर्ता का लक्ष्य | MCP टूल |
| --- | --- |
| एक Markdown दस्तावेज़, नोटबुक या इमेज का अनुवाद करें | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| होस्ट एजेंट मॉडल की मदद से Markdown या नोटबुक सामग्री का अनुवाद करें | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| आउटपुट पथ चुनने के बाद अनूदित Markdown या नोटबुक के लिंक फिर से लिखें | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| CLI की तरह पूरे रिपॉज़िटरी का अनुवाद करें | `run_translation`, `translate_project` |
| LLM क्रेडेंशियल के बिना अनूदित आउटपुट की समीक्षा करें | `run_review` |
| क्षमताओं और परिवेश की स्थिति देखें | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

MCP सर्वर उसी सार्वजनिक Python API को रैप करता है जिसका दस्तावेज़ीकरण यहाँ दिया गया है [Python API](api.md). प्रदाता-आधारित टूल CLI और Python API में कॉन्फ़िगर किए गए उन्हीं प्रदाताओं का उपयोग करते हैं। एजेंट-सहायित टूल MCP होस्ट एजेंट के अनुवाद के लिए सामग्री के खंड तैयार करते हैं, फिर अंतिम Markdown या नोटबुक को फिर से बनाने के लिए Co-op Translator का उपयोग करते हैं।

## चरण 1: Co-op Translator इंस्टॉल और कॉन्फ़िगर करें

उस Python परिवेश में Co-op Translator इंस्टॉल करें जिसका उपयोग आपका MCP क्लाइंट करेगा:

```bash
pip install co-op-translator
```

इस रिपॉज़िटरी से स्थानीय विकास के लिए, पैकेज को संपादन योग्य मोड में इंस्टॉल करें:

```bash
pip install -e .
```

वह अनुवाद मोड चुनें जिसका उपयोग आपका MCP क्लाइंट करेगा:

| मोड | इसका उपयोग करें | क्रेडेंशियल |
| --- | --- | --- |
| प्रदाता-आधारित | Co-op Translator कॉल करता है `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`या `run_translation`. | अनुवाद के लिए Azure OpenAI, OpenAI या Anthropic आवश्यक है। इमेज अनुवाद के लिए इमेज प्रदाता भी आवश्यक है। |
| एजेंट-सहायित | MCP होस्ट एजेंट द्वारा लौटाए गए खंडों का अनुवाद किया जाता है `start_markdown_agent_translation` या `start_notebook_agent_translation`. | Markdown या नोटबुक खंडों के लिए Co-op Translator के LLM प्रदाता क्रेडेंशियल आवश्यक नहीं हैं। एजेंट-सहायित मोड में अभी इमेज अनुवाद शामिल नहीं है। |

यदि आप Codex या Claude Code जैसे एजेंट में Markdown या नोटबुक अनुवाद से शुरुआत कर रहे हैं, तो एजेंट-सहायित मोड चुनें। जब आप चाहते हों कि Co-op Translator स्वयं आपके कॉन्फ़िगर किए हुए प्रदाताओं को कॉल करे, इमेज का अनुवाद कर रहे हों, या CLI की तरह रिपॉज़िटरी-स्तर पर अनुवाद चला रहे हों, तो प्रदाता-आधारित मोड का उपयोग करें।

प्रदाता-आधारित वर्कफ़्लो के लिए एक प्रदाता कॉन्फ़िगर करें:

```bash
# Azure OpenAI
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# Or OpenAI
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"

# Or Anthropic
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

इमेज के लिए डिफ़ॉल्ट है [Azure OpenAI पर GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai). अलग OCR का उपयोग करने के लिए, Document Intelligence Read को इस प्रकार कॉन्फ़िगर करें।

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! नोट
    एजेंट-सहायित मोड में अभी Markdown और नोटबुक के Markdown सेल शामिल हैं। इमेज अनुवाद अब भी चुने हुए इमेज प्रदाता के साथ प्रदाता-आधारित इमेज पाइपलाइन का उपयोग करता है।

## चरण 2: अपना MCP क्लाइंट कॉन्फ़िगर करें

सामान्य स्थानीय `stdio` सेटअप के लिए, अपने MCP क्लाइंट कॉन्फ़िगरेशन में Co-op Translator जोड़ें। क्लाइंट प्रक्रिया को अपने-आप शुरू और बंद करेगा।

इंस्टॉल किए गए पैकेज का कॉन्फ़िगरेशन:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "co-op-translator-mcp",
      "args": []
    }
  }
}
```

Windows पर सोर्स चेकआउट का कॉन्फ़िगरेशन:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "C:\\Users\\you\\dev\\co-op-translator\\.venv\\Scripts\\python.exe",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "C:\\Users\\you\\dev\\co-op-translator"
    }
  }
}
```

macOS या Linux पर सोर्स चेकआउट का कॉन्फ़िगरेशन:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "/Users/you/dev/co-op-translator/.venv/bin/python",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "/Users/you/dev/co-op-translator"
    }
  }
}
```

MCP क्लाइंट कॉन्फ़िगरेशन बदलने के बाद, क्लाइंट को रीस्टार्ट या रीलोड करें ताकि वह नया सर्वर खोज सके।

## चरण 3: क्लाइंट में सर्वर की पुष्टि करें

MCP क्लाइंट से उपलब्ध टूल की सूची माँगें, या पहले केवल-पढ़ने वाले हेल्पर में से किसी एक को कॉल करें:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

शुरुआत में उपयोगी जाँचें:

| टूल | क्या जाँचें |
| --- | --- |
| `get_api_overview` | पुष्टि करता है कि सर्वर तक पहुँचा जा सकता है और उपलब्ध वर्कफ़्लो दिखाता है। |
| `list_supported_languages` | पुष्टि करता है कि पैकेज की भाषा-संबंधी जानकारी लोड की जा सकती है। |
| `get_configuration_status` | गुप्त मान उजागर किए बिना LLM और Vision प्रदाताओं की उपलब्धता की पुष्टि करता है। |

## चरण 4: वर्कफ़्लो चुनें

### अलग-अलग फ़ाइलों या दस्तावेज़ों का अनुवाद करें

प्रदाता-आधारित सामग्री टूल का उपयोग तब करें, जब MCP क्लाइंट के पास पहले से दस्तावेज़ की सामग्री या इमेज का पथ हो और Co-op Translator को कॉन्फ़िगर किए गए अनुवाद प्रदाताओं को कॉल करना हो।

Markdown के लिए:

1. कॉल करें `translate_markdown_content` के साथ `document`, `language_code`, और वैकल्पिक रूप से `source_path`.
2. यदि अनूदित परिणाम को Co-op Translator के आउटपुट लेआउट में लिखा जाएगा, तो कॉल करें `rewrite_markdown_paths`.
3. क्लाइंट से अंतिम लिखवाएँ या लौटाएँ `content`.

नोटबुक के लिए:

1. कॉल करें `translate_notebook_content` नोटबुक JSON और `language_code`.
2. के साथ कॉल करें `rewrite_notebook_paths` यदि अनूदित नोटबुक के लिंक को लक्ष्य पथ के अनुसार बदलना हो।
3. अंतिम नोटबुक JSON लिखें या लौटाएँ।

इमेज के लिए:

1. कॉल करें `translate_image_content` के साथ `image_path`, `language_code`, और वैकल्पिक `root_dir` या `fast_mode`.
2. लौटाया गया पढ़ें `data_base64` और `mime_type`.
3. यदि `output_path` दिया गया है, तो अनूदित इमेज भी उस पथ पर सहेजी जाती है।

सामग्री टूल प्रोजेक्ट की खोज, मेटाडेटा अपडेट, अस्वीकरण या पथों को अपने-आप फिर से लिखने का काम नहीं करते। यदि आप चाहते हैं कि होस्ट एजेंट Co-op Translator के LLM प्रदाता क्रेडेंशियल के बिना Markdown या नोटबुक खंडों का अनुवाद करे, तो नीचे दिया गया एजेंट-सहायित वर्कफ़्लो इस्तेमाल करें।

### होस्ट एजेंट मॉडल से अनुवाद करें

एजेंट-सहायित टूल का उपयोग तब करें, जब आप चाहते हों कि कोडिंग असिस्टेंट जैसा MCP होस्ट एजेंट अनूदित पाठ तैयार करे, न कि Co-op Translator के लिए LLM प्रदाता कॉन्फ़िगर करना पड़े।

चैट-आधारित MCP क्लाइंट में, आम तौर पर आपको टूल JSON स्वयं लिखने की आवश्यकता नहीं होती। एजेंट से एजेंट-सहायित वर्कफ़्लो इस्तेमाल करने को कहें:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

नोटबुक के लिए भी यही तरीका अपनाएँ:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

यदि आपका MCP क्लाइंट सर्वर प्रॉम्प्ट का समर्थन करता है, तो उपयोग करें `agent_assisted_markdown_translation_prompt` ताकि क्लाइंट वही वर्कफ़्लो निर्देश लोड करे।

Markdown के लिए:

1. कॉल करें `start_markdown_agent_translation` के साथ `document`, `language_code`, और वैकल्पिक रूप से `source_path`.
2. होस्ट एजेंट में लौटाए गए हर खंड का अनुवाद, खंड के निर्देशों का पालन करते हुए करें `prompt`.
3. कॉल करें `finish_markdown_agent_translation` मूल `job` और अनूदित खंडों के साथ, उपयोग करके `chunk_id` और `translated_text`.
4. यदि सामग्री किसी अनूदित लक्ष्य पथ पर लिखी जाएगी, तो कॉल करें `rewrite_markdown_paths`.

नोटबुक के लिए:

1. कॉल करें `start_notebook_agent_translation` नोटबुक JSON और `language_code`.
2. होस्ट एजेंट में लौटाए गए हर खंड का अनुवाद करें।
3. कॉल करें `finish_notebook_agent_translation` मूल `job` और अनूदित खंडों के साथ।
4. कॉल करें `rewrite_notebook_paths` यदि अनूदित नोटबुक के लिंक को लक्ष्य पथ के अनुसार बदलना हो।

एजेंट-सहायित टूल Co-op Translator से कॉन्फ़िगर किए गए LLM प्रदाता को कॉल नहीं करते। लौटाए गए खंडों का अनुवाद करने की ज़िम्मेदारी होस्ट एजेंट की होती है। Co-op Translator Markdown खंडों में बाँटने, प्लेसहोल्डर सुरक्षित रखने, frontmatter फिर से बनाने, नोटबुक सेल बदलने और अनुवाद के बाद सामान्यीकरण का काम करता है।

### पूरे रिपॉज़िटरी का अनुवाद करें

का उपयोग करें `run_translation` जब उपयोगकर्ता चाहता हो कि Co-op Translator का व्यवहार `translate` CLI जैसा हो।

रिपॉज़िटरी अनुवाद का डिफ़ॉल्ट है `dry_run=true` ताकि फ़ाइलों में बदलाव से पहले एजेंट दायरे की जाँच कर सके:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

परिणाम `run_translation` में एक `events` ऐरे शामिल होता है, जिसमें संस्करण-सहित
`co-op.translation.event.v1` प्रगति इवेंट होते हैं। MCP क्लाइंट को ऐसे फ़ील्ड का उपयोग करना चाहिए
जैसे `type`, `stage_key`, `completed`, `total`, और `current_path` के बजाय
कैप्चर किए गए कंसोल टेक्स्ट को पार्स करना। पास करें `json_events_path` ताकि वे इवेंट भी लिखे जाएँ
एक NDJSON फ़ाइल में।

लिखने की अनुमति देने के लिए, कॉलर को दोनों सेट करने होंगे `dry_run=false` और `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` को `run_translation`.

### के साथ संगतता उपनाम के रूप में उपलब्ध कराया गया है

का उपयोग करें `run_review` ऐसी नियतात्मक जाँचों के लिए जिनमें LLM या Vision क्रेडेंशियल की आवश्यकता नहीं होती:

!!! नोट: "बीटा"
    MCP बीटा `run_review` API उपलब्ध कराता है। केवल-पढ़ने वाले समीक्षा वर्कफ़्लो के लिए यह सुरक्षित है, लेकिन समीक्षा जाँच और समस्या स्कीमा बदल सकते हैं।

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

परिणाम में कैप्चर किया गया टेक्स्ट आउटपुट और उपलब्ध होने पर एक संरचित समीक्षा सारांश शामिल होता है।

## सर्वर को हाथ से चलाना

हाथ से चलाना मुख्यतः डीबग करने या ऐसे ट्रांसपोर्ट के लिए है जो लंबे समय तक चलने वाले सर्वर की तरह काम करते हैं।

डिफ़ॉल्ट stdio सर्वर को डीबग करें:

```bash
co-op-translator-mcp
```

सोर्स चेकआउट से चलाएँ:

```bash
python -m co_op_translator.mcp.server
```

लंबे समय तक चलने वाला HTTP या SSE सर्वर चलाएँ:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

स्थानीय एडिटर और एजेंट इंटीग्रेशन के लिए, क्लाइंट-प्रबंधित `stdio` चरण 2 का कॉन्फ़िगरेशन इस्तेमाल करना बेहतर है।

## टूल

| टूल | उद्देश्य | फ़ाइलें लिखता है |
| --- | --- | --- |
| `translate_markdown_content` | Markdown स्ट्रिंग का अनुवाद करें। | नहीं |
| `translate_notebook_content` | नोटबुक JSON में Markdown सेल का अनुवाद करें। | नहीं |
| `translate_image_content` | एक इमेज में टेक्स्ट का अनुवाद करें और base64 इमेज डेटा लौटाएँ। | वैकल्पिक, केवल तभी जब `output_path` दिया गया हो |
| `start_markdown_agent_translation` | होस्ट एजेंट के अनुवाद के लिए Markdown खंड तैयार करें—इसके लिए Co-op Translator के LLM क्रेडेंशियल की आवश्यकता नहीं है। | नहीं |
| `finish_markdown_agent_translation` | होस्ट एजेंट से अनूदित खंडों से Markdown फिर से बनाएँ। | नहीं |
| `start_notebook_agent_translation` | होस्ट एजेंट के अनुवाद के लिए नोटबुक के Markdown सेल के खंड तैयार करें। | नहीं |
| `finish_notebook_agent_translation` | होस्ट एजेंट से अनूदित खंडों से नोटबुक JSON फिर से बनाएँ। | नहीं |
| `rewrite_markdown_paths` | अनूदित लक्ष्य के लिए Markdown बॉडी और frontmatter के पथ फिर से लिखें। | नहीं |
| `rewrite_notebook_paths` | नोटबुक के Markdown सेल के भीतर पथ फिर से लिखें। | नहीं |
| `run_translation` | CLI की तरह प्रोजेक्ट-स्तर पर अनुवाद चलाएँ। | हाँ, जब `dry_run=false` और `confirm_write=true` |
| `translate_project` | के लिए संगतता उपनाम `run_translation`. | हाँ, जब `dry_run=false` और `confirm_write=true` |
| `run_review` | नियतात्मक समीक्षा जाँच चलाएँ। | नहीं |
| `get_configuration_status` | गुप्त जानकारी उजागर किए बिना कॉन्फ़िगर किए गए LLM और Vision प्रदाताओं की जानकारी दें। | नहीं |
| `list_supported_languages` | समर्थित लक्ष्य भाषा कोड की सूची दें। | नहीं |
| `get_api_overview` | उपलब्ध MCP वर्कफ़्लो और टूल का वर्णन करें। | नहीं |

## संसाधन

| संसाधन URI | उद्देश्य |
| --- | --- |
| `co-op://api` | वर्कफ़्लो और टूल का JSON अवलोकन। |
| `co-op://supported-languages` | समर्थित भाषा कोड की JSON सूची। |
| `co-op://configuration` | गुप्त जानकारी के बिना प्रदाता उपलब्धता का JSON सारांश। |

## प्रॉम्प्ट

| प्रॉम्प्ट | उद्देश्य |
| --- | --- |
| `translate_markdown_document_prompt` | सामग्री अनुवाद और वैकल्पिक पथ पुनर्लेखन के लिए MCP क्लाइंट का मार्गदर्शन करें। |
| `agent_assisted_markdown_translation_prompt` | Co-op Translator के LLM प्रदाता क्रेडेंशियल के बिना होस्ट एजेंट से Markdown अनुवाद कराने के लिए MCP क्लाइंट का मार्गदर्शन करें। |
| `translate_repository_prompt` | पहले ड्राई-रन करके रिपॉज़िटरी अनुवाद कराने के लिए MCP क्लाइंट का मार्गदर्शन करें। |

## कॉपी-पेस्ट उदाहरण

Markdown सामग्री का अनुवाद करें:

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Hello\n\nWelcome to the course.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

अनूदित Markdown लिंक फिर से लिखें:

```json
{
  "tool": "rewrite_markdown_paths",
  "arguments": {
    "content": "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
    "source_path": "docs/guide.md",
    "target_path": "translations/ko/docs/guide.md",
    "policy": {
      "language_code": "ko",
      "root_dir": ".",
      "translations_dir": "translations",
      "translated_images_dir": "translated_images",
      "translation_types": ["markdown", "images"]
    }
  }
}
```

होस्ट एजेंट मॉडल से Markdown का अनुवाद करें:

```json
{
  "tool": "start_markdown_agent_translation",
  "arguments": {
    "document": "# Hello\n\nUse `pip install` to get started.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

होस्ट एजेंट द्वारा लौटाए गए हर खंड का अनुवाद करने के बाद, पूरे `job` ऑब्जेक्ट का उपयोग करके काम पूरा करें, जो इससे लौटाया गया है `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

रिपॉज़िटरी अनुवाद का पूर्वावलोकन करें:

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": "ko",
    "root_dir": ".",
    "markdown": true,
    "dry_run": true
  }
}
```

## समस्या-निवारण

| समस्या | क्या आज़माएँ |
| --- | --- |
| MCP क्लाइंट को यह नहीं मिल रहा `co-op-translator-mcp`. | Python के निष्पादन योग्य का पूरा पथ और `["-m", "co_op_translator.mcp.server"]` सोर्स चेकआउट कॉन्फ़िगरेशन का उपयोग करें। |
| सर्वर सूची में है, लेकिन अनुवाद विफल हो जाता है। | कॉल करें `get_configuration_status` और पुष्टि करें कि कोई LLM प्रदाता उपलब्ध है। |
| आप प्रदाता क्रेडेंशियल के बिना Markdown या नोटबुक का अनुवाद करना चाहते हैं। | का उपयोग करें `start_markdown_agent_translation` / `finish_markdown_agent_translation` या नोटबुक के समकक्ष टूल का, ताकि होस्ट एजेंट खंडों का अनुवाद करे। |
| इमेज अनुवाद विफल हो जाता है। | चुने हुए इमेज प्रदाता के क्रेडेंशियल जाँचें और कॉल करें `get_configuration_status`. |
| रिपॉज़िटरी अनुवाद फ़ाइलें नहीं लिखता। | सेट करें `dry_run=false` और `confirm_write=true` केवल उपयोगकर्ता की स्पष्ट स्वीकृति के बाद। |
| क्लाइंट कॉन्फ़िगरेशन में किए गए बदलाव दिखाई नहीं देते। | MCP क्लाइंट को रीस्टार्ट या रीलोड करें। |

## सुरक्षा संबंधी नोट

- MCP टूल कॉल होस्ट एप्लिकेशन द्वारा मॉडल के नियंत्रण में होते हैं, इसलिए रिपॉज़िटरी अनुवाद डिफ़ॉल्ट रूप से ड्राई-रन होता है।
- सेट करने से पहले उपयोगकर्ता की स्पष्ट अनुमति आवश्यक करें `confirm_write=true`.
- कॉन्फ़िगरेशन स्थिति टूल कभी भी API कुंजियाँ, एंडपॉइंट या अन्य गोपनीय मान नहीं लौटाता।
- इमेज अनुवाद बेस64 इमेज डेटा लौटाता है। बड़ी इमेज से टूल के बड़े जवाब बन सकते हैं।
- एजेंट-सहायता वाले टूल स्रोत के अंश और प्रॉम्प्ट MCP होस्ट को भेजते हैं। उनका उपयोग केवल ऐसी सामग्री के साथ करें जिसे उपयोगकर्ता उस होस्ट एजेंट मॉडल को भेजने में सहज हो।
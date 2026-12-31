# MCP सर्व्हर

Co-op Translator मध्ये एजंट, संपादक आणि MCP-सुसंगत क्लायंटसाठी Model Context Protocol सर्व्हर समाविष्ट आहे.

डीफॉल्ट स्थानिक सेटअपमध्ये, वापरकर्ते स्वतंत्र सर्व्हर स्वतःहून चालू ठेवत नाहीत. ते त्यांचा MCP क्लायंट कॉन्फिगर करतात आणि क्लायंट सुरू करतो `co-op-translator-mcp` आपोआप `stdio` जेव्हा त्याला Co-op Translator साधनांची आवश्यकता असते.

CLI, Python API आणि MCP यांपैकी निवड करत असाल, तर सुरुवात करा [तुमचा कार्यप्रवाह निवडा](workflows.md).

एखाद्या एजंटने किंवा संपादकाने Co-op Translator ला थेट कॉल करावे असे असल्यास MCP वापरा:

| वापरकर्त्याचे उद्दिष्ट | MCP साधने |
| --- | --- |
| एक Markdown दस्तऐवज, नोटबुक किंवा प्रतिमा अनुवादित करा | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| होस्ट एजंट मॉडेल वापरून Markdown किंवा नोटबुकमधील मजकूर अनुवादित करा | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| आउटपुटचा मार्ग निवडल्यानंतर अनुवादित Markdown किंवा नोटबुकमधील दुवे पुन्हा लिहा | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| CLI प्रमाणे संपूर्ण रिपॉझिटरी अनुवादित करा | `run_translation`, `translate_project` |
| LLM क्रेडेन्शियल्सशिवाय अनुवादित आउटपुटचे पुनरावलोकन करा | `run_review` |
| क्षमता आणि पर्यावरणाची स्थिती तपासा | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

MCP सर्व्हर याच सार्वजनिक Python API चा वापर करतो, ज्याचे दस्तऐवजीकरण येथे केले आहे [Python API](api.md). प्रदात्यावर आधारित साधने CLI आणि Python API प्रमाणेच कॉन्फिगर केलेले प्रदाते वापरतात. एजंट-सहाय्यित साधने MCP होस्ट एजंटला अनुवाद करण्यासाठी भाग तयार करतात, त्यानंतर अंतिम Markdown किंवा नोटबुक पुन्हा तयार करण्यासाठी Co-op Translator वापरतात.

## पायरी 1: Co-op Translator स्थापित आणि कॉन्फिगर करा

तुमचा MCP क्लायंट वापरणार असलेल्या Python वातावरणात Co-op Translator स्थापित करा:

```bash
pip install co-op-translator
```

या रिपॉझिटरीमधून स्थानिक विकासासाठी, पॅकेज संपादनयोग्य मोडमध्ये स्थापित करा:

```bash
pip install -e .
```

तुमचा MCP क्लायंट वापरणार असलेला अनुवाद मोड निवडा:

| मोड | यासाठी वापरा | क्रेडेन्शियल्स |
| --- | --- | --- |
| प्रदात्यावर आधारित | Co-op Translator कॉल करतो `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`किंवा `run_translation`. | अनुवादासाठी Azure OpenAI, OpenAI किंवा Anthropic आवश्यक आहे. प्रतिमा अनुवादासाठी प्रतिमा प्रदाताही आवश्यक आहे. |
| एजंट-सहाय्यित | MCP होस्ट एजंट कडून परत आलेले भाग अनुवादित केले जातात `start_markdown_agent_translation` किंवा `start_notebook_agent_translation`. | Markdown किंवा नोटबुकमधील भागांसाठी Co-op Translator LLM प्रदात्याची क्रेडेन्शियल्स आवश्यक नाहीत. एजंट-सहाय्यित मोडमध्ये अद्याप प्रतिमा अनुवाद समाविष्ट नाही. |

तुम्ही Codex किंवा Claude Code सारख्या एजंटमध्ये Markdown किंवा नोटबुक अनुवादाने सुरुवात करत असाल, तर एजंट-सहाय्यित मोड वापरा. Co-op Translator ने स्वतः तुमचे कॉन्फिगर केलेले प्रदाते कॉल करावेत असे असल्यास, प्रतिमा अनुवादित करताना किंवा CLI प्रमाणे रिपॉझिटरी-स्तरीय अनुवाद करताना प्रदात्यावर आधारित मोड वापरा.

प्रदात्यावर आधारित कार्यप्रवाहांसाठी एक प्रदाता कॉन्फिगर करा:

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

प्रतिमांसाठी डीफॉल्ट आहे [Azure OpenAI वरील GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai). त्याऐवजी स्वतंत्र OCR वापरण्यासाठी, Document Intelligence Read खालीलप्रमाणे कॉन्फिगर करा.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! टीप
    एजंट-सहाय्यित मोडमध्ये सध्या Markdown आणि नोटबुकमधील Markdown सेल समाविष्ट आहेत. प्रतिमा अनुवादासाठी निवडलेल्या प्रतिमा प्रदात्यासह प्रदात्यावर आधारित प्रतिमा पाइपलाइन वापरली जाते.

## पायरी 2: तुमचा MCP क्लायंट कॉन्फिगर करा

नेहमीच्या स्थानिक `stdio` सेटअपसाठी, तुमच्या MCP क्लायंटच्या कॉन्फिगरेशनमध्ये Co-op Translator जोडा. क्लायंट प्रक्रिया आपोआप सुरू आणि बंद करेल.

स्थापित पॅकेजचे कॉन्फिगरेशन:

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

Windows वरील सोर्स चेकआउटचे कॉन्फिगरेशन:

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

macOS किंवा Linux वरील सोर्स चेकआउटचे कॉन्फिगरेशन:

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

MCP क्लायंट कॉन्फिगरेशन बदलल्यानंतर, नवीन सर्व्हर शोधता यावा यासाठी क्लायंट रीस्टार्ट करा किंवा रीलोड करा.

## पायरी 3: क्लायंटमध्ये सर्व्हरची पडताळणी करा

MCP क्लायंटला उपलब्ध साधनांची यादी दाखवण्यास सांगा किंवा आधी केवळ-वाचनीय सहाय्यकांपैकी एखाद्याला कॉल करा:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

सुरुवातीच्या उपयुक्त तपासण्या:

| साधन | काय तपासावे |
| --- | --- |
| `get_api_overview` | सर्व्हरशी संपर्क होतो याची खात्री करते आणि उपलब्ध कार्यप्रवाह दाखवते. |
| `list_supported_languages` | पॅकेज केलेला भाषा डेटा लोड करता येतो याची खात्री करते. |
| `get_configuration_status` | गुप्त मूल्ये उघड न करता LLM आणि Vision प्रदात्यांची उपलब्धता तपासते. |

## पायरी 4: कार्यप्रवाह निवडा

### स्वतंत्र फाइल्स किंवा दस्तऐवज अनुवादित करा

MCP क्लायंटकडे आधीच दस्तऐवजाचा मजकूर किंवा प्रतिमेचा मार्ग असल्यास आणि Co-op Translator ने कॉन्फिगर केलेल्या अनुवाद प्रदात्यांना कॉल करावे असे असल्यास, प्रदात्यावर आधारित मजकूर साधने वापरा.

Markdown साठी:

1. कॉल करा `translate_markdown_content` यासह `document`, `language_code`आणि पर्यायीपणे `source_path`.
2. अनुवादित निकाल Co-op Translator आउटपुट लेआउटमध्ये लिहिला जाणार असल्यास, कॉल करा `rewrite_markdown_paths`.
3. अंतिम मजकूर क्लायंटकडून लिहून घ्या किंवा परत मिळवा `content`.

नोटबुकसाठी:

1. कॉल करा `translate_notebook_content` नोटबुक JSON आणि यासह `language_code`.
2. कॉल करा `rewrite_notebook_paths` अनुवादित नोटबुकमधील दुवे लक्ष्य मार्गानुसार बदलण्याची आवश्यकता असल्यास.
3. अंतिम नोटबुक JSON लिहा किंवा परत मिळवा.

प्रतिमांसाठी:

1. कॉल करा `translate_image_content` यासह `image_path`, `language_code`आणि पर्यायी `root_dir` किंवा `fast_mode`.
2. परत आलेले वाचा `data_base64` आणि `mime_type`.
3. जर `output_path` दिले असल्यास, अनुवादित प्रतिमाही त्या मार्गावर जतन केली जाते.

मजकूर साधने प्रकल्प शोध, मेटाडेटा अद्यतने, अस्वीकरणे किंवा स्वयंचलित मार्ग-पुनर्लेखन करत नाहीत. Co-op Translator LLM प्रदात्याच्या क्रेडेन्शियल्सशिवाय होस्ट एजंटने Markdown किंवा नोटबुकचे भाग अनुवादित करावेत असे असल्यास, खालील एजंट-सहाय्यित कार्यप्रवाह वापरा.

### होस्ट एजंट मॉडेल वापरून अनुवाद करा

Co-op Translator साठी LLM प्रदाता कॉन्फिगर करण्याऐवजी, कोडिंग सहाय्यकासारख्या MCP होस्ट एजंटने अनुवादित मजकूर तयार करावा असे असल्यास एजंट-सहाय्यित साधने वापरा.

चॅट-आधारित MCP क्लायंटमध्ये, साधारणपणे तुम्हाला स्वतः टूल JSON लिहिण्याची गरज नसते. एजंटला एजंट-सहाय्यित कार्यप्रवाह वापरण्यास सांगा:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

नोटबुकसाठीही हीच पद्धत वापरा:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

तुमचा MCP क्लायंट सर्व्हर प्रॉम्प्ट्सना समर्थन देत असल्यास, वापरा `agent_assisted_markdown_translation_prompt` क्लायंटकडून त्याच कार्यप्रवाह सूचना लोड करून घेण्यासाठी.

Markdown साठी:

1. कॉल करा `start_markdown_agent_translation` यासह `document`, `language_code`आणि पर्यायीपणे `source_path`.
2. भागाच्या सूचनांचे पालन करून होस्ट एजंटमध्ये परत आलेला प्रत्येक भाग अनुवादित करा `prompt`.
3. कॉल करा `finish_markdown_agent_translation` मूळ `job` आणि अनुवादित भागांसह, वापरून `chunk_id` आणि `translated_text`.
4. मजकूर अनुवादित लक्ष्य मार्गावर लिहिला जाणार असल्यास, कॉल करा `rewrite_markdown_paths`.

नोटबुकसाठी:

1. कॉल करा `start_notebook_agent_translation` नोटबुक JSON आणि यासह `language_code`.
2. होस्ट एजंटमध्ये परत आलेला प्रत्येक भाग अनुवादित करा.
3. कॉल करा `finish_notebook_agent_translation` मूळ `job` आणि अनुवादित भागांसह.
4. कॉल करा `rewrite_notebook_paths` अनुवादित नोटबुकमधील दुवे लक्ष्य मार्गानुसार बदलण्याची आवश्यकता असल्यास.

एजंट-सहाय्यित साधने Co-op Translator कडून कॉन्फिगर केलेल्या LLM प्रदात्याला कॉल करत नाहीत. परत आलेल्या भागांचे अनुवाद करण्याची जबाबदारी होस्ट एजंटची असते. Co-op Translator Markdown चे भाग करणे, प्लेसहोल्डर जतन करणे, frontmatter पुन्हा तयार करणे, नोटबुक सेल बदलणे आणि अनुवादानंतर सामान्यीकरण करणे हाताळतो.

### संपूर्ण रिपॉझिटरी अनुवादित करा

वापरा `run_translation` जेव्हा वापरकर्त्याला Co-op Translator ने याप्रमाणे काम करावे असेल `translate` CLI.

रिपॉझिटरी अनुवादासाठी डीफॉल्ट पर्याय आहे `dry_run=true` जेणेकरून फाइल बदलण्यापूर्वी एजंट व्याप्ती तपासू शकेल:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

द `run_translation` निकालामध्ये एक `events` आवृत्तीबद्ध असलेली अ‍ॅरे
`co-op.translation.event.v1` प्रगती इव्हेंट्स. MCP क्लायंटने यांसारखी फील्ड वापरावीत
जसे `type`, `stage_key`, `completed`, `total`आणि `current_path` याऐवजी
कॅप्चर केलेला कन्सोल मजकूर पार्स करणे. हे द्या `json_events_path` ते इव्हेंट लिहिण्यासाठीही
NDJSON फाइलमध्ये.

लेखनास अनुमती देण्यासाठी, कॉलरने दोन्ही सेट करणे आवश्यक आहे `dry_run=false` आणि `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` यासाठी सुसंगतता उपनाव म्हणून उपलब्ध केले आहे `run_translation`.

### अनुवादित आउटपुटचे पुनरावलोकन करा

वापरा `run_review` LLM किंवा Vision क्रेडेन्शियल्सची आवश्यकता नसलेल्या निर्धारक तपासण्यांसाठी:

!!! टीप "बीटा"
    MCP बीटा उघड करते `run_review` API. केवळ-वाचनीय पुनरावलोकन कार्यप्रवाहांसाठी ते सुरक्षित आहे; मात्र पुनरावलोकन तपासण्या आणि समस्यांच्या स्कीमा बदलू शकतात.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

निकालामध्ये उपलब्ध असल्यास कॅप्चर केलेला मजकूर आउटपुट आणि संरचित पुनरावलोकन सारांश समाविष्ट असतो.

## सर्व्हरचे स्वहस्ते रन

स्वहस्ते रन मुख्यतः डीबगिंगसाठी किंवा दीर्घकाळ चालणाऱ्या सर्व्हरसारखे वर्तन करणाऱ्या ट्रान्सपोर्टसाठी असतात.

डीफॉल्ट stdio सर्व्हर डीबग करा:

```bash
co-op-translator-mcp
```

सोर्स चेकआउटमधून चालवा:

```bash
python -m co_op_translator.mcp.server
```

दीर्घकाळ चालणारा HTTP किंवा SSE सर्व्हर चालवा:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

स्थानिक संपादक आणि एजंट एकत्रीकरणांसाठी, क्लायंटद्वारे व्यवस्थापित केलेले `stdio` पायरी 2 मधील कॉन्फिगरेशन पसंत करा.

## साधने

| साधन | उद्देश | फाइल्स लिहिते |
| --- | --- | --- |
| `translate_markdown_content` | Markdown स्ट्रिंग अनुवादित करा. | नाही |
| `translate_notebook_content` | नोटबुक JSON मधील Markdown सेल अनुवादित करा. | नाही |
| `translate_image_content` | एका प्रतिमेतील मजकूर अनुवादित करून base64 प्रतिमा डेटा परत करा. | पर्यायी, फक्त जेव्हा `output_path` दिलेले असेल |
| `start_markdown_agent_translation` | Co-op Translator LLM क्रेडेन्शियल्सशिवाय होस्ट एजंटकडून अनुवाद करून घेण्यासाठी Markdown चे भाग तयार करा. | नाही |
| `finish_markdown_agent_translation` | होस्ट एजंटकडून अनुवादित केलेल्या भागांमधून Markdown पुन्हा तयार करा. | नाही |
| `start_notebook_agent_translation` | होस्ट एजंटकडून अनुवाद करून घेण्यासाठी नोटबुकमधील Markdown सेलचे भाग तयार करा. | नाही |
| `finish_notebook_agent_translation` | होस्ट एजंटकडून अनुवादित केलेल्या भागांमधून नोटबुक JSON पुन्हा तयार करा. | नाही |
| `rewrite_markdown_paths` | अनुवादित लक्ष्याकरिता Markdown मजकूर आणि frontmatter मधील मार्ग पुन्हा लिहा. | नाही |
| `rewrite_notebook_paths` | नोटबुकमधील Markdown सेलमध्ये असलेले मार्ग पुन्हा लिहा. | नाही |
| `run_translation` | CLI प्रमाणे प्रकल्प-स्तरीय अनुवाद चालवा. | होय, जेव्हा `dry_run=false` आणि `confirm_write=true` |
| `translate_project` | यासाठी सुसंगतता उपनाव `run_translation`. | होय, जेव्हा `dry_run=false` आणि `confirm_write=true` |
| `run_review` | निर्धारक पुनरावलोकन तपासण्या चालवा. | नाही |
| `get_configuration_status` | गुपिते उघड न करता कॉन्फिगर केलेले LLM आणि Vision प्रदाते नोंदवा. | नाही |
| `list_supported_languages` | समर्थित लक्ष्य भाषा कोडची यादी दाखवा. | नाही |
| `get_api_overview` | उपलब्ध MCP कार्यप्रवाह आणि साधनांचे वर्णन करा. | नाही |

## संसाधने

| संसाधन URI | उद्देश |
| --- | --- |
| `co-op://api` | कार्यप्रवाह आणि साधनांचा JSON आढावा. |
| `co-op://supported-languages` | समर्थित भाषा कोडची JSON यादी. |
| `co-op://configuration` | गुपितांशिवाय प्रदात्यांच्या उपलब्धतेचा JSON सारांश. |

## प्रॉम्प्ट्स

| प्रॉम्प्ट | उद्देश |
| --- | --- |
| `translate_markdown_document_prompt` | मजकूर अनुवाद आणि पर्यायी मार्ग-पुनर्लेखनासाठी MCP क्लायंटला मार्गदर्शन करा. |
| `agent_assisted_markdown_translation_prompt` | Co-op Translator LLM प्रदाता क्रेडेन्शियल्सशिवाय होस्ट एजंटकडून Markdown अनुवाद करून घेण्यासाठी MCP क्लायंटला मार्गदर्शन करा. |
| `translate_repository_prompt` | आधी ड्राय-रन करून रिपॉझिटरी अनुवाद करण्यासाठी MCP क्लायंटला मार्गदर्शन करा. |

## कॉपी-पेस्ट उदाहरणे

Markdown मजकूर अनुवादित करा:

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

अनुवादित Markdown दुवे पुन्हा लिहा:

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

होस्ट एजंट मॉडेल वापरून Markdown अनुवादित करा:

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

होस्ट एजंटने परत आलेला प्रत्येक भाग अनुवादित केल्यानंतर, संपूर्ण `job` ऑब्जेक्ट वापरून काम पूर्ण करा, जो परत आला आहे `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

रिपॉझिटरी अनुवादाचे पूर्वावलोकन करा:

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

## समस्यानिवारण

| समस्या | काय करून पाहावे |
| --- | --- |
| MCP क्लायंटला सापडत नाही `co-op-translator-mcp`. | Python एक्झिक्युटेबलचा पूर्ण मार्ग वापरा आणि `["-m", "co_op_translator.mcp.server"]` सोर्स चेकआउट कॉन्फिगरेशन. |
| सर्व्हर यादीत दिसतो, पण अनुवाद अयशस्वी होतो. | कॉल करा `get_configuration_status` आणि LLM प्रदाता उपलब्ध असल्याची खात्री करा. |
| तुम्हाला प्रदाता क्रेडेन्शियल्सशिवाय Markdown किंवा नोटबुक अनुवादित करायचे आहे. | वापरा `start_markdown_agent_translation` / `finish_markdown_agent_translation` किंवा नोटबुकसाठीचे समतुल्य पर्याय, जेणेकरून होस्ट एजंट भागांचा अनुवाद करेल. |
| प्रतिमा अनुवाद अयशस्वी होतो. | निवडलेल्या प्रतिमा प्रदात्याची क्रेडेन्शियल्स तपासा आणि कॉल करा `get_configuration_status`. |
| रिपॉझिटरी अनुवाद फाइल्स लिहित नाही. | सेट करा `dry_run=false` आणि `confirm_write=true` फक्त वापरकर्त्याची स्पष्ट मान्यता मिळाल्यानंतर. |
| क्लायंट कॉन्फिगरेशनमधील बदल दिसत नाहीत. | MCP क्लायंट रीस्टार्ट करा किंवा रीलोड करा. |

## सुरक्षा सूचना

- MCP टूल कॉल्स होस्ट अॅप्लिकेशनमधील मॉडेलद्वारे नियंत्रित असतात, त्यामुळे रिपॉझिटरी अनुवाद डीफॉल्टनुसार ड्राय-रन असतो.
- संपूर्ण रिपॉझिटरीचे भाषांतर केल्याने अनेक फाइल्स तयार होऊ शकतात, अपडेट होऊ शकतात किंवा काढून टाकल्या जाऊ शकतात. सेट करण्यापूर्वी वापरकर्त्याची स्पष्ट मंजुरी घ्या `confirm_write=true`.
- कॉन्फिगरेशन स्थिती साधन कधीही API की, एंडपॉइंट किंवा इतर गुप्त मूल्ये परत करत नाही.
- प्रतिमा भाषांतर बेस64 प्रतिमा डेटा परत करते. मोठ्या प्रतिमांमुळे साधनाचे प्रतिसाद मोठे होऊ शकतात.
- एजंट-सहाय्यित साधने स्रोताचे भाग आणि प्रॉम्प्ट MCP होस्टकडे पाठवतात. वापरकर्ता त्या होस्ट एजंट मॉडेलकडे पाठवण्यास तयार असलेल्या आशयासोबतच त्यांचा वापर करा.
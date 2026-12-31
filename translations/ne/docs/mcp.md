# MCP सर्भर

Co-op Translator मा एजेन्टहरू, सम्पादकहरू र MCP-सँग मिल्ने क्लाइन्टहरूका लागि Model Context Protocol सर्भर समावेश छ।

पूर्वनिर्धारित स्थानीय सेटअपमा प्रयोगकर्ताहरूले छुट्टै सर्भर आफैँ चलाइराख्नु पर्दैन। उनीहरूले आफ्नो MCP क्लाइन्ट कन्फिगर गर्छन्, र क्लाइन्टले सुरु गर्छ `co-op-translator-mcp` स्वचालित रूपमा `stdio` जब Co-op Translator का उपकरणहरू आवश्यक पर्छन्।

CLI, Python API र MCP मध्ये छनोट गर्दै हुनुहुन्छ भने, यहाँबाट सुरु गर्नुहोस् [आफ्नो कार्यप्रवाह छान्नुहोस्](workflows.md).

एजेन्ट वा सम्पादकले Co-op Translator लाई सीधै कल गर्नुपर्ने अवस्थामा MCP प्रयोग गर्नुहोस्:

| प्रयोगकर्ताको उद्देश्य | MCP उपकरणहरू |
| --- | --- |
| एउटा Markdown कागजात, नोटबुक वा छवि अनुवाद गर्ने | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| होस्ट एजेन्ट मोडेल प्रयोग गरी Markdown वा नोटबुक सामग्री अनुवाद गर्ने | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| आउटपुट पथ छानेपछि अनुवाद गरिएको Markdown वा नोटबुकका लिङ्कहरू पुनर्लेखन गर्ने | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| CLI जस्तै पूरा रिपोजिटरी अनुवाद गर्ने | `run_translation`, `translate_project` |
| LLM प्रमाणहरूबिना अनुवादित आउटपुटको समीक्षा गर्ने | `run_review` |
| क्षमता र वातावरणको स्थिति जाँच्ने | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

MCP सर्भरले यहाँ दस्तावेजीकृत उही सार्वजनिक Python API प्रयोग गर्छ [Python API](api.md). प्रदायकमा आधारित उपकरणहरूले CLI र Python API सँग उही कन्फिगर गरिएका प्रदायकहरू प्रयोग गर्छन्। एजेन्ट-सहायता प्राप्त उपकरणहरूले MCP होस्ट एजेन्टलाई अनुवाद गर्नका लागि खण्डहरू तयार गर्छन्, त्यसपछि Co-op Translator प्रयोग गरेर अन्तिम Markdown वा नोटबुक पुनर्निर्माण गर्छन्।

## चरण १: Co-op Translator स्थापना र कन्फिगर गर्नुहोस्

आफ्नो MCP क्लाइन्टले प्रयोग गर्ने Python वातावरणमा Co-op Translator स्थापना गर्नुहोस्:

```bash
pip install co-op-translator
```

यस रिपोजिटरीबाट स्थानीय विकासका लागि प्याकेजलाई editable मोडमा स्थापना गर्नुहोस्:

```bash
pip install -e .
```

आफ्नो MCP क्लाइन्टले प्रयोग गर्ने अनुवाद मोड छान्नुहोस्:

| मोड | यसका लागि प्रयोग गर्नुहोस् | प्रमाणहरू |
| --- | --- | --- |
| प्रदायकमा आधारित | Co-op Translator ले कल गर्छ `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, वा `run_translation`. | अनुवादका लागि Azure OpenAI, OpenAI वा Anthropic आवश्यक पर्छ। छवि अनुवादका लागि छवि प्रदायक पनि आवश्यक पर्छ। |
| एजेन्ट-सहायता प्राप्त | MCP होस्ट एजेन्टले बाट फर्काइएका खण्डहरू अनुवाद गर्छ `start_markdown_agent_translation` वा `start_notebook_agent_translation`. | Markdown वा नोटबुकका खण्डहरूका लागि Co-op Translator LLM प्रदायकका प्रमाणहरू आवश्यक पर्दैन। एजेन्ट-सहायता प्राप्त मोडले हाल छवि अनुवाद समेट्दैन। |

Codex वा Claude Code जस्ता एजेन्टभित्र Markdown वा नोटबुक अनुवादबाट सुरु गर्दै हुनुहुन्छ भने, एजेन्ट-सहायता प्राप्त मोडबाट सुरु गर्नुहोस्। Co-op Translator ले नै कन्फिगर गरिएका प्रदायकहरू कल गरोस्, छविहरू अनुवाद गर्दै हुनुहुन्छ वा CLI जस्तै रिपोजिटरी-स्तरको अनुवाद गर्दै हुनुहुन्छ भने प्रदायकमा आधारित मोड प्रयोग गर्नुहोस्।

प्रदायकमा आधारित कार्यप्रवाहका लागि एउटा प्रदायक कन्फिगर गर्नुहोस्:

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

छविहरूका लागि पूर्वनिर्धारित रूपमा [Azure OpenAI मा GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)प्रयोग हुन्छ। यसको सट्टा छुट्टै OCR प्रयोग गर्न, Document Intelligence Read यसरी कन्फिगर गर्नुहोस्।

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! टिप्पणी
    एजेन्ट-सहायता प्राप्त मोडले हाल Markdown र नोटबुकका Markdown सेलहरू समेट्छ। छवि अनुवादका लागि चयन गरिएको छवि प्रदायकसहित प्रदायकमा आधारित छवि पाइपलाइन नै प्रयोग हुन्छ।

## चरण २: आफ्नो MCP क्लाइन्ट कन्फिगर गर्नुहोस्

सामान्य स्थानीय `stdio` सेटअपका लागि, आफ्नो MCP क्लाइन्टको कन्फिगरेसनमा Co-op Translator थप्नुहोस्। क्लाइन्टले प्रक्रिया स्वतः सुरु र बन्द गर्नेछ।

स्थापित प्याकेजको कन्फिगरेसन:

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

Windows मा स्रोत चेकआउटको कन्फिगरेसन:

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

macOS वा Linux मा स्रोत चेकआउटको कन्फिगरेसन:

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

MCP क्लाइन्टको कन्फिगरेसन परिवर्तन गरेपछि, नयाँ सर्भर पत्ता लगाउन क्लाइन्ट पुनः सुरु वा रिलोड गर्नुहोस्।

## चरण ३: क्लाइन्टमा सर्भर जाँच गर्नुहोस्

MCP क्लाइन्टलाई उपलब्ध उपकरणहरूको सूची दिन भन्नुहोस्, वा पहिले पढ्न-मात्र सहयोगी उपकरणहरू मध्ये कुनै एउटा कल गर्नुहोस्:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

सुरुमा जाँच्न उपयोगी उपकरणहरू:

| उपकरण | के जाँच्ने |
| --- | --- |
| `get_api_overview` | सर्भरमा पहुँच गर्न सकिन्छ भन्ने पुष्टि गर्छ र उपलब्ध कार्यप्रवाहहरू देखाउँछ। |
| `list_supported_languages` | प्याकेज गरिएका भाषा डेटा लोड गर्न सकिन्छ भन्ने पुष्टि गर्छ। |
| `get_configuration_status` | गोप्य मानहरू नदेखाई LLM र Vision प्रदायकहरूको उपलब्धता पुष्टि गर्छ। |

## चरण ४: कार्यप्रवाह छान्नुहोस्

### व्यक्तिगत फाइल वा कागजातहरू अनुवाद गर्नुहोस्

MCP क्लाइन्टसँग कागजातको सामग्री वा छविको पथ पहिल्यै छ र Co-op Translator ले कन्फिगर गरिएका अनुवाद प्रदायकहरू कल गर्नुपर्ने अवस्थामा प्रदायकमा आधारित सामग्री उपकरणहरू प्रयोग गर्नुहोस्।

Markdown का लागि:

1. कल गर्नुहोस् `translate_markdown_content` सहित `document`, `language_code`, र वैकल्पिक रूपमा `source_path`.
2. अनुवादित नतिजा Co-op Translator को आउटपुट लेआउटमा लेखिने हो भने, कल गर्नुहोस् `rewrite_markdown_paths`.
3. क्लाइन्टलाई अन्तिम लेख्न वा फर्काउन दिनुहोस् `content`.

नोटबुकका लागि:

1. कल गर्नुहोस् `translate_notebook_content` नोटबुक JSON र `language_code`.
2. कल गर्नुहोस् `rewrite_notebook_paths` अनुवादित नोटबुकका लिङ्कहरूलाई लक्षित पथअनुसार मिलाउनुपर्ने भए।
3. अन्तिम नोटबुक JSON लेख्नुहोस् वा फर्काउनुहोस्।

छविहरूका लागि:

1. कल गर्नुहोस् `translate_image_content` सहित `image_path`, `language_code`, र वैकल्पिक `root_dir` वा `fast_mode`.
2. फर्काइएको पढ्नुहोस् `data_base64` र `mime_type`.
3. यदि `output_path` दिइएको छ भने, अनुवादित छवि पनि त्यही पथमा सुरक्षित गरिन्छ।

सामग्री उपकरणहरूले परियोजना पत्ता लगाउने, मेटाडेटा अद्यावधिक गर्ने, अस्वीकरण थप्ने वा पथहरू स्वतः पुनर्लेखन गर्ने काम गर्दैनन्। Co-op Translator LLM प्रदायकका प्रमाणहरूबिना होस्ट एजेन्टले Markdown वा नोटबुकका खण्डहरू अनुवाद गरोस् भन्ने चाहनुहुन्छ भने, तलको एजेन्ट-सहायता प्राप्त कार्यप्रवाह प्रयोग गर्नुहोस्।

### होस्ट एजेन्ट मोडेलबाट अनुवाद गर्नुहोस्

Co-op Translator का लागि LLM प्रदायक कन्फिगर गर्नुको सट्टा, कोडिङ सहायकजस्तो MCP होस्ट एजेन्टले अनुवादित पाठ तयार गरोस् भन्ने चाहनुहुन्छ भने एजेन्ट-सहायता प्राप्त उपकरणहरू प्रयोग गर्नुहोस्।

च्याट-आधारित MCP क्लाइन्टमा सामान्यतया उपकरणको JSON आफैँ लेख्नु पर्दैन। एजेन्टलाई एजेन्ट-सहायता प्राप्त कार्यप्रवाह प्रयोग गर्न भन्नुहोस्:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

नोटबुकका लागि पनि यही ढाँचा प्रयोग गर्नुहोस्:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

तपाईंको MCP क्लाइन्टले सर्भर प्रम्प्टहरू समर्थन गर्छ भने, क्लाइन्टलाई उही कार्यप्रवाह निर्देशनहरू लोड गराउन प्रयोग गर्नुहोस् `agent_assisted_markdown_translation_prompt` ।

Markdown का लागि:

1. कल गर्नुहोस् `start_markdown_agent_translation` सहित `document`, `language_code`, र वैकल्पिक रूपमा `source_path`.
2. होस्ट एजेन्टमा फर्काइएको प्रत्येक खण्डलाई खण्डसम्बन्धी निर्देशनअनुसार अनुवाद गर्नुहोस् `prompt`.
3. कल गर्नुहोस् `finish_markdown_agent_translation` मूल `job` र अनुवादित खण्डहरू प्रयोग गरेर `chunk_id` र `translated_text`.
4. सामग्री अनुवादित लक्षित पथमा लेखिने हो भने, कल गर्नुहोस् `rewrite_markdown_paths`.

नोटबुकका लागि:

1. कल गर्नुहोस् `start_notebook_agent_translation` नोटबुक JSON र `language_code`.
2. होस्ट एजेन्टमा फर्काइएको प्रत्येक खण्ड अनुवाद गर्नुहोस्।
3. कल गर्नुहोस् `finish_notebook_agent_translation` मूल `job` र अनुवादित खण्डहरू प्रयोग गरेर।
4. कल गर्नुहोस् `rewrite_notebook_paths` अनुवादित नोटबुकका लिङ्कहरूलाई लक्षित पथअनुसार मिलाउनुपर्ने भए।

एजेन्ट-सहायता प्राप्त उपकरणहरूले Co-op Translator बाट कन्फिगर गरिएको LLM प्रदायक कल गर्दैनन्। फर्काइएका खण्डहरूको अनुवाद गर्ने जिम्मेवारी होस्ट एजेन्टको हुन्छ। Co-op Translator ले Markdown खण्डीकरण, प्लेसहोल्डर संरक्षण, फ्रन्टम्याटर पुनर्निर्माण, नोटबुक सेल प्रतिस्थापन र अनुवादपछिको सामान्यीकरण गर्छ।

### पूरै रिपोजिटरी अनुवाद गर्नुहोस्

प्रयोग गर्नुहोस् `run_translation` प्रयोगकर्ताले Co-op Translator लाई यसरी काम गराउन चाहेको अवस्थामा `translate` CLI।

रिपोजिटरी अनुवादको पूर्वनिर्धारित सेटिङ `dry_run=true` हो, ताकि फाइल परिवर्तन गर्नुअघि एजेन्टले दायरा जाँच्न सकोस्:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

नतिजामा `run_translation` एरे समावेश हुन्छ, जसमा संस्करणसहितका `events` प्रगति घटनाहरू हुन्छन्। MCP क्लाइन्टहरूले
`co-op.translation.event.v1` जस्ता फिल्डहरू प्रयोग गर्नुपर्छ।
जस्तै `type`, `stage_key`, `completed`, `total`, र `current_path` को सट्टा
ग्रहण गरिएको कन्सोल पाठ पार्स गर्नुहोस्। ती घटनाहरू `json_events_path` पनि लेख्न
NDJSON फाइलमा, पास गर्नुहोस्।

लेखन अनुमति दिनका लागि, कलकर्ताले दुवै सेट गर्नुपर्छ `dry_run=false` र `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` लाई यसको अनुकूलता उपनामका रूपमा उपलब्ध गराइएको छ `run_translation`.

### अनुवादित आउटपुटको समीक्षा गर्नुहोस्

प्रयोग गर्नुहोस् `run_review` LLM वा Vision प्रमाणहरू नचाहिने निश्चित जाँचहरूका लागि:

!!! टिप्पणी "बिटा"
    MCP ले बिटा `run_review` API उपलब्ध गराउँछ। पढ्न-मात्र समीक्षा कार्यप्रवाहका लागि यो सुरक्षित छ, तर समीक्षा जाँच र समस्या स्किमाहरू परिवर्तन हुन सक्छन्।

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

उपलब्ध हुँदा नतिजामा ग्रहण गरिएको पाठ आउटपुट र संरचित समीक्षा सारांश समावेश हुन्छ।

## सर्भर म्यानुअल रूपमा चलाउने

म्यानुअल रूपमा चलाउनु मुख्यतः डिबग गर्न वा लामो समयसम्म चल्ने सर्भरजस्तो व्यवहार गर्ने ट्रान्सपोर्टका लागि हो।

पूर्वनिर्धारित stdio सर्भर डिबग गर्नुहोस्:

```bash
co-op-translator-mcp
```

स्रोत चेकआउटबाट चलाउनुहोस्:

```bash
python -m co_op_translator.mcp.server
```

लामो समयसम्म चल्ने HTTP वा SSE सर्भर चलाउनुहोस्:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

स्थानीय सम्पादक र एजेन्ट एकीकरणका लागि क्लाइन्ट-व्यवस्थापित `stdio` चरण २ को कन्फिगरेसन प्रयोग गर्नुहोस्।

## उपकरणहरू

| उपकरण | उद्देश्य | फाइलहरू लेख्छ |
| --- | --- | --- |
| `translate_markdown_content` | Markdown स्ट्रिङ अनुवाद गर्छ। | होइन |
| `translate_notebook_content` | नोटबुक JSON का Markdown सेलहरू अनुवाद गर्छ। | होइन |
| `translate_image_content` | एउटा छविमा भएको पाठ अनुवाद गरेर base64 छवि डेटा फर्काउँछ। | वैकल्पिक, तब मात्र जब `output_path` दिइएको हुन्छ |
| `start_markdown_agent_translation` | Co-op Translator LLM प्रमाणहरूबिना होस्ट एजेन्टले अनुवाद गर्नका लागि Markdown खण्डहरू तयार गर्छ। | होइन |
| `finish_markdown_agent_translation` | होस्ट एजेन्टले अनुवाद गरेका खण्डहरूबाट Markdown पुनर्निर्माण गर्छ। | होइन |
| `start_notebook_agent_translation` | होस्ट एजेन्टले अनुवाद गर्नका लागि नोटबुकका Markdown-सेल खण्डहरू तयार गर्छ। | होइन |
| `finish_notebook_agent_translation` | होस्ट एजेन्टले अनुवाद गरेका खण्डहरूबाट नोटबुक JSON पुनर्निर्माण गर्छ। | होइन |
| `rewrite_markdown_paths` | अनुवादित लक्षित पथका लागि Markdown को मुख्य भाग र फ्रन्टम्याटरका पथहरू पुनर्लेखन गर्छ। | होइन |
| `rewrite_notebook_paths` | नोटबुकका Markdown सेलहरूभित्रका पथहरू पुनर्लेखन गर्छ। | होइन |
| `run_translation` | CLI जस्तै परियोजना-स्तरको अनुवाद चलाउँछ। | तब हो, जब `dry_run=false` र `confirm_write=true` |
| `translate_project` | यसको अनुकूलता उपनाम `run_translation`. | तब हो, जब `dry_run=false` र `confirm_write=true` |
| `run_review` | निश्चित समीक्षा जाँचहरू चलाउँछ। | होइन |
| `get_configuration_status` | गोप्य जानकारी नदेखाई कन्फिगर गरिएका LLM र Vision प्रदायकहरूको विवरण दिन्छ। | होइन |
| `list_supported_languages` | समर्थित लक्षित भाषा कोडहरूको सूची दिन्छ। | होइन |
| `get_api_overview` | उपलब्ध MCP कार्यप्रवाह र उपकरणहरूको वर्णन गर्छ। | होइन |

## स्रोतहरू

| स्रोत URI | उद्देश्य |
| --- | --- |
| `co-op://api` | कार्यप्रवाह र उपकरणहरूको JSON अवलोकन। |
| `co-op://supported-languages` | समर्थित भाषा कोडहरूको JSON सूची। |
| `co-op://configuration` | गोप्य जानकारीबिनाको JSON प्रदायक उपलब्धता सारांश। |

## प्रम्प्टहरू

| प्रम्प्ट | उद्देश्य |
| --- | --- |
| `translate_markdown_document_prompt` | वैकल्पिक पथ पुनर्लेखनसहित सामग्री अनुवादका लागि MCP क्लाइन्टलाई मार्गदर्शन गर्छ। |
| `agent_assisted_markdown_translation_prompt` | Co-op Translator LLM प्रदायकका प्रमाणहरूबिना होस्ट एजेन्टबाट Markdown अनुवाद गर्न MCP क्लाइन्टलाई मार्गदर्शन गर्छ। |
| `translate_repository_prompt` | पहिले ड्राइ-रन गर्ने रिपोजिटरी अनुवादका लागि MCP क्लाइन्टलाई मार्गदर्शन गर्छ। |

## प्रतिलिपि गरेर टाँस्न मिल्ने उदाहरणहरू

Markdown सामग्री अनुवाद गर्नुहोस्:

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

अनुवादित Markdown लिङ्कहरू पुनर्लेखन गर्नुहोस्:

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

होस्ट एजेन्ट मोडेलबाट Markdown अनुवाद गर्नुहोस्:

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

होस्ट एजेन्टले फर्काइएका प्रत्येक खण्ड अनुवाद गरेपछि, पूरा `job` द्वारा फर्काइएको वस्तु प्रयोग गरेर काम पूरा गर्नुहोस् `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

रिपोजिटरी अनुवादको पूर्वावलोकन गर्नुहोस्:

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

## समस्या निवारण

| समस्या | के प्रयास गर्ने |
| --- | --- |
| MCP क्लाइन्टले फेला पार्न सक्दैन `co-op-translator-mcp`. | Python को निरपेक्ष executable पथ र प्रयोग गर्नुहोस् `["-m", "co_op_translator.mcp.server"]` स्रोत चेकआउट कन्फिगरेसन। |
| सर्भर सूचीमा देखिन्छ तर अनुवाद असफल हुन्छ। | कल गर्नुहोस् `get_configuration_status` र LLM प्रदायक उपलब्ध छ भन्ने पुष्टि गर्नुहोस्। |
| तपाईं प्रदायकका प्रमाणहरूबिना Markdown वा नोटबुक अनुवाद गर्न चाहनुहुन्छ। | प्रयोग गर्नुहोस् `start_markdown_agent_translation` / `finish_markdown_agent_translation` वा नोटबुकका समकक्ष उपकरणहरू, ताकि होस्ट एजेन्टले खण्डहरू अनुवाद गरोस्। |
| छवि अनुवाद असफल हुन्छ। | चयन गरिएको छवि प्रदायकका प्रमाणहरू जाँच्नुहोस् र कल गर्नुहोस् `get_configuration_status`. |
| रिपोजिटरी अनुवादले फाइलहरू लेख्दैन। | सेट गर्नुहोस् `dry_run=false` र `confirm_write=true` प्रयोगकर्ताको स्पष्ट अनुमतिपछि मात्र। |
| क्लाइन्ट कन्फिगरेसनका परिवर्तनहरू देखिँदैनन्। | MCP क्लाइन्ट पुनः सुरु वा रिलोड गर्नुहोस्। |

## सुरक्षा टिप्पणीहरू

- MCP उपकरण कलहरू होस्ट अनुप्रयोगले नियन्त्रण गर्ने मोडेलबाट गरिन्छन्, त्यसैले पूर्वनिर्धारित रूपमा रिपोजिटरी अनुवाद ड्राइ-रन हुन्छ।
- पूर्ण रिपोजिटरी अनुवादले धेरै फाइलहरू सिर्जना, अद्यावधिक वा हटाउन सक्छ। सेट गर्नुअघि प्रयोगकर्ताको स्पष्ट स्वीकृति लिनुहोस् `confirm_write=true`.
- कन्फिगरेसन स्थिति उपकरणले कहिल्यै API कुञ्जीहरू, एन्डपोइन्टहरू वा अन्य गोप्य मानहरू फर्काउँदैन।
- छवि अनुवादले base64 छवि डेटा फर्काउँछ। ठूला छविहरूले उपकरणका प्रतिक्रियाहरूलाई ठूलो बनाउन सक्छन्।
- एजेन्ट-सहायित उपकरणहरूले स्रोतका अंशहरू र प्रम्प्टहरू MCP होस्टमा पठाउँछन्। प्रयोगकर्ता त्यो होस्टको एजेन्ट मोडेलमा पठाउन सहज हुने सामग्रीमा मात्र तिनलाई प्रयोग गर्नुहोस्।
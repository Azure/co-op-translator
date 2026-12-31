# MCP సర్వర్

Co-op Translatorలో ఏజెంట్లు, ఎడిటర్లు, MCP-అనుకూల క్లయింట్ల కోసం Model Context Protocol సర్వర్ ఉంది.

డిఫాల్ట్ స్థానిక సెటప్‌లో, వినియోగదారులు ప్రత్యేక సర్వర్‌ను చేతితో నిరంతరం నడపాల్సిన అవసరం లేదు. వారు తమ MCP క్లయింట్‌ను కాన్ఫిగర్ చేస్తే, క్లయింట్ Co-op Translator సాధనాలు అవసరమైనప్పుడు వాటిని `co-op-translator-mcp` స్వయంచాలకంగా `stdio` ప్రారంభిస్తుంది.

CLI, Python API, MCPలలో దేనిని ఎంచుకోవాలో నిర్ణయిస్తున్నట్లయితే, దీనితో ప్రారంభించండి: [మీ వర్క్‌ఫ్లోను ఎంచుకోండి](workflows.md).

ఏజెంట్ లేదా ఎడిటర్ Co-op Translatorను నేరుగా పిలవాలంటే MCPను ఉపయోగించండి:

| వినియోగదారు లక్ష్యం | MCP సాధనాలు |
| --- | --- |
| ఒక Markdown పత్రం, నోట్‌బుక్ లేదా చిత్రాన్ని అనువదించడం | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| హోస్ట్ ఏజెంట్ మోడల్‌తో Markdown లేదా నోట్‌బుక్ కంటెంట్‌ను అనువదించడం | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| అవుట్‌పుట్ మార్గాన్ని ఎంచుకున్న తర్వాత, అనువదించిన Markdown లేదా నోట్‌బుక్ లింక్‌లను తిరిగి రాయడం | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| CLI మాదిరిగా మొత్తం రిపాజిటరీని అనువదించడం | `run_translation`, `translate_project` |
| LLM ఆధారాలేమీ లేకుండా అనువదించిన అవుట్‌పుట్‌ను సమీక్షించడం | `run_review` |
| సామర్థ్యాలు, పర్యావరణ స్థితిని పరిశీలించడం | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

MCP సర్వర్, ఇక్కడ వివరించిన అదే పబ్లిక్ Python APIని చుట్టి అందిస్తుంది: [Python API](api.md). ప్రొవైడర్ ఆధారిత సాధనాలు CLI, Python APIల మాదిరిగానే కాన్ఫిగర్ చేసిన ప్రొవైడర్లను ఉపయోగిస్తాయి. ఏజెంట్ సహాయంతో పనిచేసే సాధనాలు, MCP హోస్ట్ ఏజెంట్ అనువదించేందుకు భాగాలను సిద్ధం చేస్తాయి; ఆపై Co-op Translatorను ఉపయోగించి తుది Markdown లేదా నోట్‌బుక్‌ను పునర్నిర్మిస్తాయి.

## దశ 1: Co-op Translatorను ఇన్‌స్టాల్ చేసి కాన్ఫిగర్ చేయండి

మీ MCP క్లయింట్ ఉపయోగించే Python వాతావరణంలో Co-op Translatorను ఇన్‌స్టాల్ చేయండి:

```bash
pip install co-op-translator
```

ఈ రిపాజిటరీ నుంచి స్థానిక అభివృద్ధి కోసం, ప్యాకేజీని editable modeలో ఇన్‌స్టాల్ చేయండి:

```bash
pip install -e .
```

మీ MCP క్లయింట్ ఉపయోగించే అనువాద విధానాన్ని ఎంచుకోండి:

| విధానం | దీన్ని ఉపయోగించాల్సిన సందర్భం | ఆధారాలు |
| --- | --- | --- |
| ప్రొవైడర్ ఆధారితం | Co-op Translator పిలుస్తుంది `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`లేదా `run_translation`. | అనువాదానికి Azure OpenAI, OpenAI లేదా Anthropic అవసరం. చిత్ర అనువాదానికి ఇమేజ్ ప్రొవైడర్ కూడా అవసరం. |
| ఏజెంట్ సహాయంతో | MCP హోస్ట్ ఏజెంట్, వీటి నుంచి అందిన భాగాలను అనువదిస్తుంది: `start_markdown_agent_translation` లేదా `start_notebook_agent_translation`. | Markdown లేదా నోట్‌బుక్ భాగాల కోసం Co-op Translator LLM ప్రొవైడర్ ఆధారాలు అవసరం లేదు. ఏజెంట్ సహాయ విధానంలో చిత్ర అనువాదం ఇంకా అందుబాటులో లేదు. |

Codex లేదా Claude Code వంటి ఏజెంట్‌లో Markdown లేదా నోట్‌బుక్ అనువాదంతో ప్రారంభిస్తున్నట్లయితే, ఏజెంట్ సహాయ విధానంతో మొదలుపెట్టండి. Co-op Translator మీ కాన్ఫిగర్ చేసిన ప్రొవైడర్లను స్వయంగా పిలవాలనుకున్నప్పుడు, చిత్రాలను అనువదిస్తున్నప్పుడు లేదా CLI మాదిరిగా రిపాజిటరీ స్థాయిలో అనువదిస్తున్నప్పుడు ప్రొవైడర్ ఆధారిత విధానాన్ని ఉపయోగించండి.

ప్రొవైడర్ ఆధారిత వర్క్‌ఫ్లోల కోసం ఒక ప్రొవైడర్‌ను కాన్ఫిగర్ చేయండి:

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

చిత్రాల కోసం డిఫాల్ట్‌గా ఉపయోగించేది [Azure OpenAIలో GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai). బదులుగా ప్రత్యేక OCR ఉపయోగించాలంటే, Document Intelligence Readను ఈ విధంగా కాన్ఫిగర్ చేయండి.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! గమనిక
    ఏజెంట్ సహాయ విధానం ప్రస్తుతం Markdown, నోట్‌బుక్ Markdown సెల్‌లకు మాత్రమే వర్తిస్తుంది. చిత్ర అనువాదం ఇప్పటికీ ఎంచుకున్న ఇమేజ్ ప్రొవైడర్‌తో ప్రొవైడర్ ఆధారిత ఇమేజ్ పైప్‌లైన్‌ను ఉపయోగిస్తుంది.

## దశ 2: మీ MCP క్లయింట్‌ను కాన్ఫిగర్ చేయండి

సాధారణ స్థానిక `stdio` సెటప్ కోసం, మీ MCP క్లయింట్ కాన్ఫిగరేషన్‌కు Co-op Translatorను జోడించండి. క్లయింట్ ఈ ప్రక్రియను స్వయంచాలకంగా ప్రారంభించి ఆపుతుంది.

ఇన్‌స్టాల్ చేసిన ప్యాకేజీ కాన్ఫిగరేషన్:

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

Windowsలో సోర్స్ చెక్‌అవుట్ కాన్ఫిగరేషన్:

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

macOS లేదా Linuxలో సోర్స్ చెక్‌అవుట్ కాన్ఫిగరేషన్:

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

MCP క్లయింట్ కాన్ఫిగరేషన్ మార్చిన తర్వాత, కొత్త సర్వర్‌ను గుర్తించేందుకు క్లయింట్‌ను పునఃప్రారంభించండి లేదా మళ్లీ లోడ్ చేయండి.

## దశ 3: క్లయింట్‌లో సర్వర్‌ను ధృవీకరించండి

అందుబాటులో ఉన్న సాధనాల జాబితాను చూపమని MCP క్లయింట్‌ను అడగండి లేదా ముందుగా చదవడానికి మాత్రమే ఉపయోగించే సహాయక సాధనాల్లో ఒకదాన్ని పిలవండి:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

ప్రారంభంలో ఉపయోగపడే తనిఖీలు:

| సాధనం | తనిఖీ చేయాల్సిన అంశం |
| --- | --- |
| `get_api_overview` | సర్వర్‌ను చేరుకోగలమని నిర్ధారించి, అందుబాటులో ఉన్న వర్క్‌ఫ్లోలను చూపిస్తుంది. |
| `list_supported_languages` | ప్యాకేజీతో వచ్చిన భాషా డేటాను లోడ్ చేయగలమని నిర్ధారిస్తుంది. |
| `get_configuration_status` | రహస్య విలువలను బయటపెట్టకుండా LLM, Vision ప్రొవైడర్లు అందుబాటులో ఉన్నారో నిర్ధారిస్తుంది. |

## దశ 4: వర్క్‌ఫ్లోను ఎంచుకోండి

### వ్యక్తిగత ఫైళ్లు లేదా పత్రాలను అనువదించండి

MCP క్లయింట్ వద్ద ఇప్పటికే పత్ర కంటెంట్ లేదా చిత్ర మార్గం ఉన్నప్పుడు, కాన్ఫిగర్ చేసిన అనువాద ప్రొవైడర్లను Co-op Translator పిలవాలంటే ప్రొవైడర్ ఆధారిత కంటెంట్ సాధనాలను ఉపయోగించండి.

Markdown కోసం:

1. పిలవండి `translate_markdown_content` దీనితో `document`, `language_code`, అవసరమైతే `source_path`.
2. అనువదించిన ఫలితాన్ని Co-op Translator అవుట్‌పుట్ లేఅవుట్‌లో రాయాలంటే, పిలవండి `rewrite_markdown_paths`.
3. క్లయింట్‌తో తుది ఫలితాన్ని రాయించండి లేదా తిరిగి ఇవ్వించండి `content`.

నోట్‌బుక్‌ల కోసం:

1. పిలవండి `translate_notebook_content` నోట్‌బుక్ JSONతో, అలాగే `language_code`.
2. పిలవండి `rewrite_notebook_paths` అనువదించిన నోట్‌బుక్ లింక్‌లను లక్ష్య మార్గానికి అనుగుణంగా మార్చాల్సి ఉంటే.
3. తుది నోట్‌బుక్ JSONను రాయండి లేదా తిరిగి ఇవ్వండి.

చిత్రాల కోసం:

1. పిలవండి `translate_image_content` దీనితో `image_path`, `language_code`, అవసరమైతే `root_dir` లేదా `fast_mode`.
2. తిరిగి వచ్చినదాన్ని చదవండి `data_base64` మరియు `mime_type`.
3. ఒకవేళ `output_path` అందిస్తే, అనువదించిన చిత్రాన్ని కూడా ఆ మార్గంలో సేవ్ చేస్తుంది.

కంటెంట్ సాధనాలు ప్రాజెక్ట్‌ను గుర్తించడం, మెటాడేటాను నవీకరించడం, నిరాకరణలను జోడించడం లేదా మార్గాలను స్వయంచాలకంగా తిరిగి రాయడం చేయవు. Co-op Translator LLM ప్రొవైడర్ ఆధారాలు లేకుండా హోస్ట్ ఏజెంట్‌తో Markdown లేదా నోట్‌బుక్ భాగాలను అనువదించాలనుకుంటే, దిగువ ఏజెంట్ సహాయ వర్క్‌ఫ్లోను ఉపయోగించండి.

### హోస్ట్ ఏజెంట్ మోడల్‌తో అనువదించండి

Co-op Translator కోసం LLM ప్రొవైడర్‌ను కాన్ఫిగర్ చేయడానికి బదులుగా, కోడింగ్ అసిస్టెంట్ వంటి MCP హోస్ట్ ఏజెంట్ అనువదించిన పాఠ్యాన్ని తయారుచేయాలనుకుంటే ఏజెంట్ సహాయ సాధనాలను ఉపయోగించండి.

చాట్ ఆధారిత MCP క్లయింట్‌లో, సాధారణంగా టూల్ JSONను మీరే రాయాల్సిన అవసరం లేదు. ఏజెంట్ సహాయ వర్క్‌ఫ్లోను ఉపయోగించమని ఏజెంట్‌ను అడగండి:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

నోట్‌బుక్‌ల కోసం కూడా ఇదే విధానాన్ని ఉపయోగించండి:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

మీ MCP క్లయింట్ సర్వర్ ప్రాంప్ట్‌లకు మద్దతిస్తే, ఉపయోగించండి `agent_assisted_markdown_translation_prompt` అదే వర్క్‌ఫ్లో సూచనలను క్లయింట్ లోడ్ చేసుకునేలా.

Markdown కోసం:

1. పిలవండి `start_markdown_agent_translation` దీనితో `document`, `language_code`, అవసరమైతే `source_path`.
2. తిరిగి వచ్చిన ప్రతి భాగాన్ని, ఆ భాగం సూచనలను అనుసరిస్తూ హోస్ట్ ఏజెంట్‌లో అనువదించండి `prompt`.
3. పిలవండి `finish_markdown_agent_translation` అసలు `job` మరియు అనువదించిన భాగాలతో, వీటిని ఉపయోగించి `chunk_id` మరియు `translated_text`.
4. కంటెంట్‌ను అనువదించిన లక్ష్య మార్గంలో రాయాల్సి ఉంటే, పిలవండి `rewrite_markdown_paths`.

నోట్‌బుక్‌ల కోసం:

1. పిలవండి `start_notebook_agent_translation` నోట్‌బుక్ JSONతో, అలాగే `language_code`.
2. తిరిగి వచ్చిన ప్రతి భాగాన్ని హోస్ట్ ఏజెంట్‌లో అనువదించండి.
3. పిలవండి `finish_notebook_agent_translation` అసలు `job` మరియు అనువదించిన భాగాలతో.
4. పిలవండి `rewrite_notebook_paths` అనువదించిన నోట్‌బుక్ లింక్‌లను లక్ష్య మార్గానికి అనుగుణంగా మార్చాల్సి ఉంటే.

ఏజెంట్ సహాయ సాధనాలు Co-op Translator నుంచి కాన్ఫిగర్ చేసిన LLM ప్రొవైడర్‌ను పిలవవు. తిరిగి వచ్చిన భాగాలను అనువదించే బాధ్యత హోస్ట్ ఏజెంట్‌దే. Markdown భాగాలుగా విభజించడం, ప్లేస్‌హోల్డర్‌లను అలాగే ఉంచడం, frontmatterను పునర్నిర్మించడం, నోట్‌బుక్ సెల్‌లను భర్తీ చేయడం, అనువాదానంతర సాధారణీకరణ చేయడం వంటి పనులను Co-op Translator నిర్వహిస్తుంది.

### మొత్తం రిపాజిటరీని అనువదించండి

ఉపయోగించండి `run_translation` వినియోగదారు Co-op Translator, ఈ విధంగా పనిచేయాలని కోరినప్పుడు `translate` CLI.

రిపాజిటరీ అనువాదంలో డిఫాల్ట్‌గా `dry_run=true` ఉపయోగించబడుతుంది, తద్వారా ఫైళ్లలో మార్పులు చేసే ముందు ఏజెంట్ పరిధిని పరిశీలించగలదు:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

ఆ `run_translation` ఫలితంలో ఒక `events` శ్రేణి ఉంటుంది; అందులో సంస్కరణలతో కూడిన
`co-op.translation.event.v1` ప్రోగ్రెస్ ఈవెంట్‌లు ఉంటాయి. MCP క్లయింట్లు ఇలాంటి ఫీల్డ్‌లను ఉపయోగించాలి
వంటి `type`, `stage_key`, `completed`, `total`, మరియు `current_path` బదులుగా
క్యాప్చర్ చేసిన కన్సోల్ వచనాన్ని పార్స్ చేయడం. ఆ ఈవెంట్‌లను కూడా `json_events_path` అందించండి
ఒక NDJSON ఫైల్‌లో రాయడానికి.

రాయడానికి అనుమతించాలంటే, పిలిచేవారు రెండింటినీ సెట్ చేయాలి `dry_run=false` మరియు `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` దీనికి అనుకూలత అలియాస్‌గా అందించబడుతుంది `run_translation`.

### అనువదించిన అవుట్‌పుట్‌ను సమీక్షించండి

ఉపయోగించండి `run_review` LLM లేదా Vision ఆధారాలు అవసరం లేని, స్థిరమైన తనిఖీల కోసం:

!!! గమనిక "Beta"
    MCP బీటా `run_review` APIని అందిస్తుంది. చదవడానికి మాత్రమే ఉపయోగించే సమీక్ష వర్క్‌ఫ్లోలకు ఇది సురక్షితం; అయితే సమీక్ష తనిఖీలు, సమస్యల స్కీమాలు మారవచ్చు.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

ఫలితంలో క్యాప్చర్ చేసిన వచన అవుట్‌పుట్, అందుబాటులో ఉన్నప్పుడు నిర్మిత సమీక్ష సారాంశం ఉంటాయి.

## సర్వర్‌ను చేతితో నడపడం

చేతితో నడపడం ప్రధానంగా డీబగ్గింగ్ కోసం లేదా దీర్ఘకాలం నడిచే సర్వర్‌ల మాదిరిగా పనిచేసే ట్రాన్స్‌పోర్ట్‌ల కోసం ఉపయోగపడుతుంది.

డిఫాల్ట్ stdio సర్వర్‌ను డీబగ్ చేయండి:

```bash
co-op-translator-mcp
```

సోర్స్ చెక్‌అవుట్ నుంచి నడపండి:

```bash
python -m co_op_translator.mcp.server
```

దీర్ఘకాలం నడిచే HTTP లేదా SSE సర్వర్‌ను నడపండి:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

స్థానిక ఎడిటర్, ఏజెంట్ ఇంటిగ్రేషన్‌ల కోసం, క్లయింట్ నిర్వహించే `stdio` దశ 2లోని కాన్ఫిగరేషన్‌కు ప్రాధాన్యత ఇవ్వండి.

## సాధనాలు

| సాధనం | ఉద్దేశ్యం | ఫైళ్లను రాస్తుంది |
| --- | --- | --- |
| `translate_markdown_content` | Markdown స్ట్రింగ్‌ను అనువదిస్తుంది. | లేదు |
| `translate_notebook_content` | నోట్‌బుక్ JSONలోని Markdown సెల్‌లను అనువదిస్తుంది. | లేదు |
| `translate_image_content` | ఒక చిత్రంలోని వచనాన్ని అనువదించి, base64 చిత్ర డేటాను తిరిగి ఇస్తుంది. | ఐచ్ఛికం; ఈ సందర్భంలో మాత్రమే `output_path` అందించబడుతుంది |
| `start_markdown_agent_translation` | Co-op Translator LLM ఆధారాలు లేకుండా హోస్ట్ ఏజెంట్ అనువదించేందుకు Markdown భాగాలను సిద్ధం చేస్తుంది. | లేదు |
| `finish_markdown_agent_translation` | హోస్ట్ ఏజెంట్ అనువదించిన భాగాల నుంచి Markdownను పునర్నిర్మిస్తుంది. | లేదు |
| `start_notebook_agent_translation` | హోస్ట్ ఏజెంట్ అనువదించేందుకు నోట్‌బుక్ Markdown సెల్‌ల భాగాలను సిద్ధం చేస్తుంది. | లేదు |
| `finish_notebook_agent_translation` | హోస్ట్ ఏజెంట్ అనువదించిన భాగాల నుంచి నోట్‌బుక్ JSONను పునర్నిర్మిస్తుంది. | లేదు |
| `rewrite_markdown_paths` | అనువదించిన లక్ష్యానికి Markdown బాడీ, frontmatter మార్గాలను తిరిగి రాస్తుంది. | లేదు |
| `rewrite_notebook_paths` | నోట్‌బుక్ Markdown సెల్‌లలోని మార్గాలను తిరిగి రాస్తుంది. | లేదు |
| `run_translation` | CLI మాదిరిగా ప్రాజెక్ట్ స్థాయిలో అనువాదం చేస్తుంది. | అవును, ఈ సందర్భంలో `dry_run=false` మరియు `confirm_write=true` |
| `translate_project` | దీనికి అనుకూలత అలియాస్ `run_translation`. | అవును, ఈ సందర్భంలో `dry_run=false` మరియు `confirm_write=true` |
| `run_review` | స్థిరమైన సమీక్ష తనిఖీలు చేస్తుంది. | లేదు |
| `get_configuration_status` | రహస్యాలను బయటపెట్టకుండా కాన్ఫిగర్ చేసిన LLM, Vision ప్రొవైడర్లను నివేదిస్తుంది. | లేదు |
| `list_supported_languages` | మద్దతు ఉన్న లక్ష్య భాషా కోడ్‌లను జాబితా చేస్తుంది. | లేదు |
| `get_api_overview` | అందుబాటులో ఉన్న MCP వర్క్‌ఫ్లోలు, సాధనాలను వివరిస్తుంది. | లేదు |

## వనరులు

| వనరు URI | ఉద్దేశ్యం |
| --- | --- |
| `co-op://api` | వర్క్‌ఫ్లోలు, సాధనాల JSON అవలోకనం. |
| `co-op://supported-languages` | మద్దతు ఉన్న భాషా కోడ్‌ల JSON జాబితా. |
| `co-op://configuration` | రహస్యాలు లేకుండా ప్రొవైడర్ల లభ్యత సారాంశం JSON. |

## ప్రాంప్ట్‌లు

| ప్రాంప్ట్ | ఉద్దేశ్యం |
| --- | --- |
| `translate_markdown_document_prompt` | కంటెంట్ అనువాదం, ఐచ్ఛిక మార్గాల తిరిగి-రచన కోసం MCP క్లయింట్‌కు మార్గనిర్దేశం చేస్తుంది. |
| `agent_assisted_markdown_translation_prompt` | Co-op Translator LLM ప్రొవైడర్ ఆధారాలు లేకుండా హోస్ట్ ఏజెంట్ ద్వారా Markdown అనువాదం చేయడానికి MCP క్లయింట్‌కు మార్గనిర్దేశం చేస్తుంది. |
| `translate_repository_prompt` | ముందుగా డ్రై-రన్ చేసే రిపాజిటరీ అనువాదం కోసం MCP క్లయింట్‌కు మార్గనిర్దేశం చేస్తుంది. |

## కాపీ చేసి అతికించగల ఉదాహరణలు

Markdown కంటెంట్‌ను అనువదించండి:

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

అనువదించిన Markdown లింక్‌లను తిరిగి రాయండి:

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

హోస్ట్ ఏజెంట్ మోడల్‌తో Markdownను అనువదించండి:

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

హోస్ట్ ఏజెంట్ తిరిగి వచ్చిన ప్రతి భాగాన్ని అనువదించిన తర్వాత, పూర్తిగా ఉన్న `job` ద్వారా తిరిగి వచ్చిన ఆబ్జెక్ట్‌తో పనిని ముగించండి `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

రిపాజిటరీ అనువాదాన్ని ముందుగా పరిశీలించండి:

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

## సమస్య పరిష్కారం

| సమస్య | ఏం ప్రయత్నించాలి |
| --- | --- |
| MCP క్లయింట్‌కు ఇది కనిపించడం లేదు `co-op-translator-mcp`. | Python executable యొక్క సంపూర్ణ మార్గాన్ని ఉపయోగించి `["-m", "co_op_translator.mcp.server"]` సోర్స్ చెక్‌అవుట్ కాన్ఫిగరేషన్‌ను ఉపయోగించండి. |
| సర్వర్ జాబితాలో ఉంది, కానీ అనువాదం విఫలమవుతోంది. | పిలవండి `get_configuration_status` LLM ప్రొవైడర్ అందుబాటులో ఉందో నిర్ధారించండి. |
| ప్రొవైడర్ ఆధారాలు లేకుండా Markdown లేదా నోట్‌బుక్‌ను అనువదించాలనుకుంటున్నారు. | ఉపయోగించండి `start_markdown_agent_translation` / `finish_markdown_agent_translation` లేదా నోట్‌బుక్‌కు సంబంధించిన సమానమైన వాటిని ఉపయోగించండి; అప్పుడు హోస్ట్ ఏజెంట్ భాగాలను అనువదిస్తుంది. |
| చిత్ర అనువాదం విఫలమవుతోంది. | ఎంచుకున్న ఇమేజ్ ప్రొవైడర్ ఆధారాలను తనిఖీ చేసి, పిలవండి `get_configuration_status`. |
| రిపాజిటరీ అనువాదం ఫైళ్లను రాయడం లేదు. | సెట్ చేయండి `dry_run=false` మరియు `confirm_write=true` వినియోగదారు స్పష్టంగా ఆమోదించిన తర్వాత మాత్రమే. |
| క్లయింట్ కాన్ఫిగరేషన్‌లోని మార్పులు కనిపించడం లేదు. | MCP క్లయింట్‌ను పునఃప్రారంభించండి లేదా మళ్లీ లోడ్ చేయండి. |

## భద్రతా గమనికలు

- హోస్ట్ అప్లికేషన్‌లోని మోడల్ MCP సాధనాల కాల్‌లను నియంత్రిస్తుంది కాబట్టి, రిపాజిటరీ అనువాదం డిఫాల్ట్‌గా డ్రై-రన్ విధానంలో ఉంటుంది.
- పూర్తి రిపోజిటరీ అనువాదం అనేక ఫైళ్లను సృష్టించవచ్చు, నవీకరించవచ్చు లేదా తొలగించవచ్చు. దీన్ని సెట్ చేయడానికి ముందు వినియోగదారు నుంచి స్పష్టమైన ఆమోదం తప్పనిసరిగా పొందండి `confirm_write=true`.
- కాన్ఫిగరేషన్ స్థితి సాధనం API కీలు, ఎండ్‌పాయింట్లు లేదా ఇతర రహస్య విలువలను ఎప్పుడూ తిరిగి ఇవ్వదు.
- చిత్ర అనువాదం base64 చిత్ర డేటాను తిరిగి ఇస్తుంది. పెద్ద చిత్రాలు పెద్ద సాధన ప్రతిస్పందనలకు దారితీయవచ్చు.
- ఏజెంట్ సహాయంతో పనిచేసే సాధనాలు సోర్స్ భాగాలను, ప్రాంప్ట్‌లను MCP హోస్ట్‌కు పంపుతాయి. ఆ హోస్ట్ ఏజెంట్ మోడల్‌కు పంపడానికి వినియోగదారు సమ్మతించే కంటెంట్‌తో మాత్రమే వాటిని ఉపయోగించండి.
# MCP சேவையகம்

Co-op Translator, முகவர்கள், எடிட்டர்கள் மற்றும் MCP-இணக்கமான கிளையண்டுகளுக்கான Model Context Protocol சேவையகத்தை உள்ளடக்கியுள்ளது.

இயல்புநிலை உள்ளமைவு அமைப்பில், பயனர்கள் தனிச் சேவையகத்தைத் தாங்களாகவே தொடர்ந்து இயக்க வேண்டியதில்லை. அவர்கள் தங்கள் MCP கிளையண்டை உள்ளமைக்கிறார்கள்; கிளையண்ட் தொடங்கும் `co-op-translator-mcp` தானாகவே `stdio` Co-op Translator கருவிகள் தேவைப்படும்போது.

CLI, Python API, MCP ஆகியவற்றில் எதைத் தேர்ந்தெடுப்பது என்று முடிவெடுக்கிறீர்கள் என்றால், இதிலிருந்து தொடங்குங்கள்: [உங்கள் பணிமுறையைத் தேர்ந்தெடுக்கவும்](workflows.md).

ஒரு முகவர் அல்லது எடிட்டர் Co-op Translator-ஐ நேரடியாக அழைக்க வேண்டுமெனில் MCP-ஐப் பயன்படுத்தவும்:

| பயனரின் நோக்கம் | MCP கருவிகள் |
| --- | --- |
| ஒரு Markdown ஆவணம், நோட்புக் அல்லது படத்தை மொழிபெயர்த்தல் | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| ஹோஸ்ட் முகவர் மாதிரியைப் பயன்படுத்தி Markdown அல்லது நோட்புக் உள்ளடக்கத்தை மொழிபெயர்த்தல் | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| வெளியீட்டுப் பாதையைத் தேர்ந்தெடுத்த பிறகு, மொழிபெயர்க்கப்பட்ட Markdown அல்லது நோட்புக் இணைப்புகளை மீண்டும் எழுதுதல் | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| CLI-ஐப் போலவே முழு களஞ்சியத்தையும் மொழிபெயர்த்தல் | `run_translation`, `translate_project` |
| LLM நற்சான்றுகள் இல்லாமல் மொழிபெயர்க்கப்பட்ட வெளியீட்டை மதிப்பாய்வு செய்தல் | `run_review` |
| திறன்கள் மற்றும் சூழல் நிலையை ஆய்வு செய்தல் | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

MCP சேவையகம், இதில் ஆவணப்படுத்தப்பட்டுள்ள அதே பொதுவான Python API-ஐச் சுற்றி அமைக்கப்பட்டுள்ளது: [Python API](api.md). வழங்குநரைச் சார்ந்த கருவிகள், CLI மற்றும் Python API போன்றே உள்ளமைக்கப்பட்ட வழங்குநர்களைப் பயன்படுத்துகின்றன. முகவர் உதவியுடன் செயல்படும் கருவிகள், MCP ஹோஸ்ட் முகவர் மொழிபெயர்ப்பதற்கான பகுதிகளைத் தயாரித்து, இறுதி Markdown அல்லது நோட்புக்கை மீண்டும் உருவாக்க Co-op Translator-ஐப் பயன்படுத்துகின்றன.

## படி 1: Co-op Translator-ஐ நிறுவி உள்ளமைக்கவும்

உங்கள் MCP கிளையண்ட் பயன்படுத்தும் Python சூழலில் Co-op Translator-ஐ நிறுவவும்:

```bash
pip install co-op-translator
```

இந்தக் களஞ்சியத்திலிருந்து உள்ளக மேம்பாட்டுக்காக, தொகுப்பைத் திருத்தக்கூடிய முறையில் நிறுவவும்:

```bash
pip install -e .
```

உங்கள் MCP கிளையண்ட் பயன்படுத்தும் மொழிபெயர்ப்பு முறையைத் தேர்ந்தெடுக்கவும்:

| முறை | இதற்குப் பயன்படுத்தவும் | நற்சான்றுகள் |
| --- | --- | --- |
| வழங்குநரைச் சார்ந்தது | Co-op Translator அழைப்புகள் `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`அல்லது `run_translation`. | மொழிபெயர்ப்புக்கு Azure OpenAI, OpenAI அல்லது Anthropic தேவை. பட மொழிபெயர்ப்புக்கும் பட வழங்குநர் தேவை. |
| முகவர் உதவியுடன் | MCP ஹோஸ்ட் முகவர், இதிலிருந்து திரும்பப்பெறும் பகுதிகளை மொழிபெயர்க்கிறது: `start_markdown_agent_translation` அல்லது `start_notebook_agent_translation`. | Markdown அல்லது நோட்புக் பகுதிகளுக்கு Co-op Translator LLM வழங்குநர் நற்சான்றுகள் தேவையில்லை. முகவர் உதவியுடன் செயல்படும் முறை தற்போது பட மொழிபெயர்ப்பை உள்ளடக்கவில்லை. |

Codex அல்லது Claude Code போன்ற முகவரில் Markdown அல்லது நோட்புக் மொழிபெயர்ப்புடன் தொடங்குகிறீர்கள் என்றால், முகவர் உதவியுடன் செயல்படும் முறையிலிருந்து தொடங்கவும். Co-op Translator தானே உங்கள் உள்ளமைக்கப்பட்ட வழங்குநர்களை அழைக்க வேண்டுமெனில், படங்களை மொழிபெயர்க்கிறீர்கள் என்றால், அல்லது CLI-ஐப் போல களஞ்சிய அளவிலான மொழிபெயர்ப்பை இயக்குகிறீர்கள் என்றால் வழங்குநரைச் சார்ந்த முறையைப் பயன்படுத்தவும்.

வழங்குநரைச் சார்ந்த பணிமுறைகளுக்கு ஒரு வழங்குநரை உள்ளமைக்கவும்:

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

படங்களுக்கான இயல்புநிலை [Azure OpenAI-இல் GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai). அதற்குப் பதிலாகத் தனியான OCR-ஐப் பயன்படுத்த, Document Intelligence Read-ஐப் பின்வருமாறு உள்ளமைக்கவும்.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! குறிப்பு
    முகவர் உதவியுடன் செயல்படும் முறை தற்போது Markdown மற்றும் நோட்புக் Markdown கலங்களை உள்ளடக்கியுள்ளது. பட மொழிபெயர்ப்புக்கு, தேர்ந்தெடுக்கப்பட்ட பட வழங்குநருடன் வழங்குநரைச் சார்ந்த படச் செயலாக்கத் தொடர் இன்னும் பயன்படுத்தப்படுகிறது.

## படி 2: உங்கள் MCP கிளையண்டை உள்ளமைக்கவும்

வழக்கமான உள்ளக `stdio` அமைப்புக்கு, உங்கள் MCP கிளையண்ட் உள்ளமைவில் Co-op Translator-ஐச் சேர்க்கவும். கிளையண்ட் செயல்முறையைத் தானாகத் தொடங்கி நிறுத்தும்.

நிறுவப்பட்ட தொகுப்பு உள்ளமைவு:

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

Windows-இல் மூலக் குறியீட்டு வெளியேற்ற உள்ளமைவு:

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

macOS அல்லது Linux-இல் மூலக் குறியீட்டு வெளியேற்ற உள்ளமைவு:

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

MCP கிளையண்ட் உள்ளமைவை மாற்றிய பிறகு, புதிய சேவையகத்தைக் கண்டறிய கிளையண்டை மறுதொடக்கம் செய்யவும் அல்லது மீளேற்றவும்.

## படி 3: கிளையண்டில் சேவையகத்தைச் சரிபார்க்கவும்

கிடைக்கக்கூடிய கருவிகளைப் பட்டியலிடுமாறு MCP கிளையண்டிடம் கேட்கவும் அல்லது முதலில் படிக்க மட்டுமே பயன்படும் உதவிக் கருவிகளில் ஒன்றை அழைக்கவும்:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

தொடக்கத்தில் பயனுள்ள சரிபார்ப்புகள்:

| கருவி | எதைச் சரிபார்க்கிறது |
| --- | --- |
| `get_api_overview` | சேவையகத்தை அணுக முடிகிறதா என்பதை உறுதிசெய்து, கிடைக்கக்கூடிய பணிமுறைகளைக் காட்டுகிறது. |
| `list_supported_languages` | தொகுப்பில் உள்ள மொழித் தரவை ஏற்ற முடிகிறதா என்பதை உறுதிசெய்கிறது. |
| `get_configuration_status` | இரகசிய மதிப்புகளை வெளிப்படுத்தாமல் LLM மற்றும் Vision வழங்குநர்கள் கிடைப்பதை உறுதிசெய்கிறது. |

## படி 4: பணிமுறையைத் தேர்ந்தெடுக்கவும்

### தனிப்பட்ட கோப்புகள் அல்லது ஆவணங்களை மொழிபெயர்க்கவும்

MCP கிளையண்டிடம் ஏற்கெனவே ஆவண உள்ளடக்கம் அல்லது படப் பாதை இருந்து, உள்ளமைக்கப்பட்ட மொழிபெயர்ப்பு வழங்குநர்களை Co-op Translator அழைக்க வேண்டுமெனில், வழங்குநரைச் சார்ந்த உள்ளடக்கக் கருவிகளைப் பயன்படுத்தவும்.

Markdown-க்கு:

1. அழைக்கவும் `translate_markdown_content` உடன் `document`, `language_code`, மேலும் விருப்பமாக `source_path`.
2. மொழிபெயர்க்கப்பட்ட முடிவு Co-op Translator வெளியீட்டு அமைப்பில் எழுதப்படுமெனில், அழைக்கவும் `rewrite_markdown_paths`.
3. இறுதி `content`.

ஐ கிளையண்ட் எழுதவோ திருப்பியளிக்கவோ செய்யட்டும்

1. நோட்புக்குகளுக்கு: `translate_notebook_content` அழைக்கவும் `language_code`.
2. நோட்புக் JSON மற்றும் `rewrite_notebook_paths` உடன்
3. மொழிபெயர்க்கப்பட்ட நோட்புக் இணைப்புகள் இலக்குப் பாதைக்கு ஏற்ப மாற்றப்பட வேண்டுமெனில் அழைக்கவும்.

இறுதி நோட்புக் JSON-ஐ எழுதவும் அல்லது திருப்பியளிக்கவும்.

1. படங்களுக்கு: `translate_image_content` அழைக்கவும் `image_path`, `language_code`உடன் `root_dir` , மேலும் விருப்பமாக `fast_mode`.
2. அல்லது `data_base64` திருப்பியளிக்கப்பட்டதைப் படிக்கவும் `mime_type`.
3. மற்றும் `output_path` வழங்கப்பட்டிருந்தால், மொழிபெயர்க்கப்பட்ட படமும் அந்தப் பாதையில் சேமிக்கப்படும்.

உள்ளடக்கக் கருவிகள் திட்டக் கண்டறிதல், மெட்டாடேட்டா புதுப்பித்தல், மறுப்புக் குறிப்புகள் அல்லது தானியங்கிப் பாதை மீளெழுதுதல் ஆகியவற்றைச் செய்வதில்லை. Co-op Translator LLM வழங்குநர் நற்சான்றுகள் இல்லாமல் Markdown அல்லது நோட்புக் பகுதிகளை ஹோஸ்ட் முகவர் மொழிபெயர்க்க வேண்டுமெனில், கீழே உள்ள முகவர் உதவியுடன் செயல்படும் பணிமுறையைப் பயன்படுத்தவும்.

### ஹோஸ்ட் முகவர் மாதிரியைப் பயன்படுத்தி மொழிபெயர்க்கவும்

Co-op Translator-க்காக LLM வழங்குநரை உள்ளமைப்பதற்குப் பதிலாக, கோடிங் உதவியாளர் போன்ற MCP ஹோஸ்ட் முகவர் மொழிபெயர்க்கப்பட்ட உரையை உருவாக்க வேண்டுமெனில், முகவர் உதவியுடன் செயல்படும் கருவிகளைப் பயன்படுத்தவும்.

அரட்டை அடிப்படையிலான MCP கிளையண்டில், கருவி JSON-ஐ நீங்களே எழுத வேண்டியதில்லை. முகவர் உதவியுடன் செயல்படும் பணிமுறையைப் பயன்படுத்துமாறு முகவரிடம் கேளுங்கள்:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

நோட்புக்குகளுக்கும் இதே முறையைப் பயன்படுத்தவும்:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

உங்கள் MCP கிளையண்ட் சேவையகத் தூண்டுதல்களை ஆதரித்தால், இதைப் பயன்படுத்தவும் `agent_assisted_markdown_translation_prompt` அதே பணிமுறை வழிமுறைகளை கிளையண்ட் ஏற்றிக்கொள்ளச் செய்ய.

Markdown-க்கு:

1. அழைக்கவும் `start_markdown_agent_translation` உடன் `document`, `language_code`, மேலும் விருப்பமாக `source_path`.
2. திருப்பியளிக்கப்பட்ட ஒவ்வொரு பகுதியையும், அந்தப் பகுதியைப் பின்பற்றி ஹோஸ்ட் முகவரில் மொழிபெயர்க்கவும் `prompt`.
3. அழைக்கவும் `finish_markdown_agent_translation` அசல் `job` மற்றும் மொழிபெயர்க்கப்பட்ட பகுதிகளுடன் `chunk_id` மற்றும் `translated_text`.
4. உள்ளடக்கம் மொழிபெயர்க்கப்பட்ட இலக்குப் பாதையில் எழுதப்படுமெனில், அழைக்கவும் `rewrite_markdown_paths`.

நோட்புக்குகளுக்கு:

1. அழைக்கவும் `start_notebook_agent_translation` நோட்புக் JSON மற்றும் `language_code`.
2. திருப்பியளிக்கப்பட்ட ஒவ்வொரு பகுதியையும் ஹோஸ்ட் முகவரில் மொழிபெயர்க்கவும்.
3. அழைக்கவும் `finish_notebook_agent_translation` அசல் `job` மற்றும் மொழிபெயர்க்கப்பட்ட பகுதிகளுடன்.
4. மொழிபெயர்க்கப்பட்ட நோட்புக் இணைப்புகளை இலக்குப் பாதைக்கு ஏற்ப மாற்ற வேண்டுமெனில் அழைக்கவும். `rewrite_notebook_paths` முகவர் உதவியுடன் செயல்படும் கருவிகள் Co-op Translator வழியாக உள்ளமைக்கப்பட்ட LLM வழங்குநரை அழைப்பதில்லை. திருப்பியளிக்கப்பட்ட பகுதிகளை மொழிபெயர்ப்பதற்கு ஹோஸ்ட் முகவரே பொறுப்பு. Markdown பகுதிப்பிரித்தல், இடம்காட்டி பாதுகாப்பு, frontmatter மீளமைத்தல், நோட்புக் கல மாற்றீடு மற்றும் மொழிபெயர்ப்புக்குப் பிந்தைய இயல்பாக்கம் ஆகியவற்றை Co-op Translator கையாளுகிறது.

முழுக் களஞ்சியத்தையும் மொழிபெயர்க்கவும்

### பயனர் Co-op Translator-ஐப் போலச் செயல்பட வேண்டுமெனில் இதைப் பயன்படுத்தவும்

CLI. `run_translation` களஞ்சிய மொழிபெயர்ப்பின் இயல்புநிலை அமைப்பு `translate` எனவே, கோப்புகளில் மாற்றங்களைச் செய்வதற்கு முன் ஒரு முகவர் வரம்பை ஆய்வு செய்யலாம்:

எழுதுதலை அனுமதிக்க, அழைப்பாளர் இரண்டையும் அமைக்க வேண்டும் `dry_run=true` மற்றும்

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

பதிவு முடிவில் பதிப்பிடப்பட்ட `run_translation` வரிசையுடன் ஒரு `events` உள்ளடங்கும்
`co-op.translation.event.v1` போன்ற முன்னேற்ற நிகழ்வுகள். MCP கிளையண்டுகள் புலங்களைப் பயன்படுத்த வேண்டும்; அவை
மற்றும் `type`, `stage_key`, `completed`, `total`போன்றவை; கைப்பற்றப்பட்ட கன்சோல் உரையை `current_path` பாகுபடுத்துவதற்குப் பதிலாக. இதை அனுப்பவும்
அந்த நிகழ்வுகளையும் எழுத `json_events_path` ஒரு NDJSON கோப்பில்.
எழுதுதலை அனுமதிக்க, அழைப்பாளர் இரண்டையும் அமைக்க வேண்டும்

மற்றும் `dry_run=false` என்பது இதற்கான பொருந்தக்கூடிய மாற்றுப் பெயராக வழங்கப்படுகிறது `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` மொழிபெயர்க்கப்பட்ட வெளியீட்டை மதிப்பாய்வு செய்யவும் `run_translation`.

### LLM அல்லது Vision நற்சான்றுகள் தேவையில்லாத நிர்ணயமான சரிபார்ப்புகளுக்கு இதைப் பயன்படுத்தவும்:

குறிப்பு: “பீட்டா” `run_review` MCP, பீட்டா

!!! API-ஐ வழங்குகிறது. படிக்க மட்டுமே பயன்படும் மதிப்பாய்வுப் பணிமுறைகளுக்கு இது பாதுகாப்பானது; இருப்பினும், மதிப்பாய்வுச் சரிபார்ப்புகளும் சிக்கல் வடிவமைப்புகளும் மாறக்கூடும்.
    கிடைக்கும்போது, முடிவில் கைப்பற்றப்பட்ட உரை வெளியீடும் கட்டமைக்கப்பட்ட மதிப்பாய்வுச் சுருக்கமும் இருக்கும். `run_review` கைமுறை சேவையக இயக்கங்கள்

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

கைமுறை இயக்கங்கள் முக்கியமாகப் பிழைத்திருத்தத்திற்காக அல்லது நீண்ட நேரம் இயங்கும் சேவையகங்களைப் போன்ற போக்குவரத்து முறைகளுக்காகப் பயன்படுகின்றன.

## இயல்புநிலை stdio சேவையகத்தைப் பிழைத்திருத்தவும்:

மூலக் குறியீட்டு வெளியேற்றத்திலிருந்து இயக்கவும்:

நீண்ட நேரம் இயங்கும் HTTP அல்லது SSE சேவையகத்தை இயக்கவும்:

```bash
co-op-translator-mcp
```

உள்ளக எடிட்டர் மற்றும் முகவர் ஒருங்கிணைப்புகளுக்கு, கிளையண்டால் நிர்வகிக்கப்படும்

```bash
python -m co_op_translator.mcp.server
```

படி 2-இல் உள்ள உள்ளமைவை விரும்பிப் பயன்படுத்தவும்.

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

கருவிகள் `stdio` கருவி

## நோக்கம்

| கோப்புகளை எழுதுமா | Markdown சரத்தை மொழிபெயர்க்கும். | இல்லை |
| --- | --- | --- |
| `translate_markdown_content` | நோட்புக் JSON-இல் உள்ள Markdown கலங்களை மொழிபெயர்க்கும். | இல்லை |
| `translate_notebook_content` | ஒரு படத்தில் உள்ள உரையை மொழிபெயர்த்து, base64 படத் தரவைத் திருப்பியளிக்கும். | விருப்பமானது; மட்டும் |
| `translate_image_content` | வழங்கப்பட்டால் | Co-op Translator LLM நற்சான்றுகள் இல்லாமல் ஹோஸ்ட் முகவர் மொழிபெயர்ப்பதற்கான Markdown பகுதிகளைத் தயாரிக்கும். `output_path` இல்லை |
| `start_markdown_agent_translation` | ஹோஸ்ட் முகவர் மொழிபெயர்த்த பகுதிகளிலிருந்து Markdown-ஐ மீண்டும் உருவாக்கும். | இல்லை |
| `finish_markdown_agent_translation` | ஹோஸ்ட் முகவர் மொழிபெயர்ப்பதற்கான நோட்புக் Markdown-கலப் பகுதிகளைத் தயாரிக்கும். | இல்லை |
| `start_notebook_agent_translation` | ஹோஸ்ட் முகவர் மொழிபெயர்த்த பகுதிகளிலிருந்து நோட்புக் JSON-ஐ மீண்டும் உருவாக்கும். | இல்லை |
| `finish_notebook_agent_translation` | மொழிபெயர்க்கப்பட்ட இலக்குக்கான Markdown உட்பகுதி மற்றும் frontmatter பாதைகளை மீண்டும் எழுதும். | இல்லை |
| `rewrite_markdown_paths` | நோட்புக் Markdown கலங்களுக்குள் உள்ள பாதைகளை மீண்டும் எழுதும். | இல்லை |
| `rewrite_notebook_paths` | CLI-ஐப் போலத் திட்ட அளவிலான மொழிபெயர்ப்பை இயக்கும். | ஆம், எப்போது |
| `run_translation` | மற்றும் | இதற்கான பொருந்தக்கூடிய மாற்றுப் பெயர் `dry_run=false` ஆம், எப்போது `confirm_write=true` |
| `translate_project` | மற்றும் `run_translation`. | நிர்ணயமான மதிப்பாய்வுச் சரிபார்ப்புகளை இயக்கும். `dry_run=false` இல்லை `confirm_write=true` |
| `run_review` | இரகசியங்களை வெளிப்படுத்தாமல், உள்ளமைக்கப்பட்ட LLM மற்றும் Vision வழங்குநர்களைப் பற்றிய தகவலை வழங்கும். | இல்லை |
| `get_configuration_status` | ஆதரிக்கப்படும் இலக்கு மொழிக் குறியீடுகளைப் பட்டியலிடும். | இல்லை |
| `list_supported_languages` | கிடைக்கக்கூடிய MCP பணிமுறைகள் மற்றும் கருவிகளை விவரிக்கும். | இல்லை |
| `get_api_overview` | வளங்கள் | வள URI |

## நோக்கம்

| பணிமுறைகள் மற்றும் கருவிகளின் JSON மேலோட்டம். | ஆதரிக்கப்படும் மொழிக் குறியீடுகளின் JSON பட்டியல். |
| --- | --- |
| `co-op://api` | இரகசியங்கள் இல்லாத வழங்குநர் கிடைப்புநிலைச் சுருக்கம்; JSON வடிவில். |
| `co-op://supported-languages` | தூண்டுதல்கள் |
| `co-op://configuration` | தூண்டுதல் |

## நோக்கம்

| உள்ளடக்க மொழிபெயர்ப்பு மற்றும் விருப்பமான பாதை மீளெழுதலுக்கான MCP கிளையண்ட் வழிகாட்டி. | Co-op Translator LLM வழங்குநர் நற்சான்றுகள் இல்லாமல், ஹோஸ்ட் முகவர் மூலம் Markdown மொழிபெயர்ப்பதற்கான MCP கிளையண்ட் வழிகாட்டி. |
| --- | --- |
| `translate_markdown_document_prompt` | முதலில் சோதனை இயக்கத்துடன் களஞ்சியத்தை மொழிபெயர்ப்பதற்கான MCP கிளையண்ட் வழிகாட்டி. |
| `agent_assisted_markdown_translation_prompt` | நகலெடுத்து ஒட்டுவதற்கான எடுத்துக்காட்டுகள் |
| `translate_repository_prompt` | Markdown உள்ளடக்கத்தை மொழிபெயர்க்கவும்: |

## மொழிபெயர்க்கப்பட்ட Markdown இணைப்புகளை மீண்டும் எழுதவும்:

ஹோஸ்ட் முகவர் மாதிரியைப் பயன்படுத்தி Markdown-ஐ மொழிபெயர்க்கவும்:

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

ஹோஸ்ட் முகவர் திருப்பியளிக்கப்பட்ட ஒவ்வொரு பகுதியையும் மொழிபெயர்த்த பிறகு, முழுமையான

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

பொருளைக் கொண்டு பணியை முடிக்கவும்; இது இதனால் திருப்பியளிக்கப்பட்டது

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

களஞ்சிய மொழிபெயர்ப்பை முன்னோட்டமிடவும்: `job` பிழைத்திருத்தம் `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

சிக்கல்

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

## என்ன முயற்சிக்கலாம்

| MCP கிளையண்டால் இதைக் கண்டறிய முடியவில்லை | முழுமையான Python இயங்கக்கூடிய கோப்புப் பாதையையும் |
| --- | --- |
| மூலக் குறியீட்டு வெளியேற்ற உள்ளமைவையும் பயன்படுத்தவும். `co-op-translator-mcp`. | சேவையகம் பட்டியலிடப்பட்டுள்ளது, ஆனால் மொழிபெயர்ப்பு தோல்வியடைகிறது. `["-m", "co_op_translator.mcp.server"]` அழைக்கவும் |
| ஒரு LLM வழங்குநர் கிடைக்கிறாரா என்பதை உறுதிப்படுத்தவும். | வழங்குநர் நற்சான்றுகள் இல்லாமல் Markdown அல்லது நோட்புக்கை மொழிபெயர்க்க விரும்புகிறீர்கள். `get_configuration_status` இதைப் பயன்படுத்தவும் |
| அல்லது நோட்புக்குக்கான இணையான கருவிகளைப் பயன்படுத்தவும்; இதனால் ஹோஸ்ட் முகவர் பகுதிகளை மொழிபெயர்க்கும். | பட மொழிபெயர்ப்பு தோல்வியடைகிறது. `start_markdown_agent_translation` / `finish_markdown_agent_translation` தேர்ந்தெடுக்கப்பட்ட பட வழங்குநரின் நற்சான்றுகளைச் சரிபார்த்து, அழைக்கவும் |
| களஞ்சிய மொழிபெயர்ப்பு கோப்புகளை எழுதவில்லை. | அமைக்கவும் `get_configuration_status`. |
| மற்றும் | பயனர் வெளிப்படையாக ஒப்புதல் அளித்த பிறகே. `dry_run=false` கிளையண்ட் உள்ளமைவில் செய்த மாற்றங்கள் தோன்றவில்லை. `confirm_write=true` MCP கிளையண்டை மறுதொடக்கம் செய்யவும் அல்லது மீளேற்றவும். |
| பாதுகாப்புக் குறிப்புகள் | MCP கருவி அழைப்புகள் ஹோஸ்ட் பயன்பாட்டால் கட்டுப்படுத்தப்படும் மாதிரியின் அடிப்படையில் செயல்படுகின்றன; எனவே, களஞ்சிய மொழிபெயர்ப்பு இயல்பாகவே சோதனை இயக்கமாக இருக்கும். |

## பாதுகாப்புக் குறிப்புகள்

- MCP கருவி அழைப்புகள் ஹோஸ்ட் பயன்பாட்டால் கட்டுப்படுத்தப்படும் மாதிரியின் அடிப்படையில் செயல்படுகின்றன; எனவே, களஞ்சிய மொழிபெயர்ப்பு இயல்பாகவே சோதனை இயக்கமாக இருக்கும்.
- முழு களஞ்சியத்தையும் மொழிபெயர்ப்பதால் பல கோப்புகள் உருவாக்கப்படலாம், புதுப்பிக்கப்படலாம் அல்லது நீக்கப்படலாம். அமைப்பைச் செய்வதற்கு முன் பயனரின் வெளிப்படையான ஒப்புதலைப் பெறவும் `confirm_write=true`.
- அமைவு நிலைக் கருவி API விசைகள், முடிவுநிலைகள் அல்லது பிற ரகசிய மதிப்புகளை ஒருபோதும் வழங்காது.
- பட மொழிபெயர்ப்பு base64 படத் தரவை வழங்கும். பெரிய படங்கள் பெரிய கருவி பதில்களை உருவாக்கக்கூடும்.
- முகவர் உதவியுடனான கருவிகள் மூலத் துண்டுகளையும் அறிவுறுத்தல்களையும் MCP ஹோஸ்டுக்கு அனுப்பும். அந்த ஹோஸ்ட் முகவர் மாதிரியுடன் பகிர்வதில் பயனர் வசதியாக இருக்கும் உள்ளடக்கத்துடன் மட்டுமே அவற்றைப் பயன்படுத்தவும்.
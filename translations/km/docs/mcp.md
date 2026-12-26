# ម៉ាស៊ីនមេ MCP

Co-op Translator មានម៉ាស៊ីនមេ Model Context Protocol សម្រាប់ភ្នាក់ងារ កម្មវិធីកែសម្រួល និងកម្មវិធីអតិថិជនដែលឆបគ្នាជាមួយ MCP។

សម្រាប់ការដំឡើងក្នុងម៉ាស៊ីនមូលដ្ឋានតាមលំនាំដើម អ្នកប្រើមិនចាំបាច់បើកម៉ាស៊ីនមេដាច់ដោយឡែកដោយដៃទេ។ ពួកគេកំណត់រចនាសម្ព័ន្ធកម្មវិធីអតិថិជន MCP របស់ពួកគេ ហើយកម្មវិធីអតិថិជននឹងចាប់ផ្ដើម `co-op-translator-mcp` ដោយស្វ័យប្រវត្តិតាម `stdio` នៅពេលវាត្រូវការឧបករណ៍ Co-op Translator។

ប្រសិនបើអ្នកកំពុងសម្រេចចិត្តរវាង CLI, Python API និង MCP សូមចាប់ផ្ដើមពី [ជ្រើសរើសលំហូរការងាររបស់អ្នក](workflows.md).

ប្រើ MCP នៅពេលភ្នាក់ងារ ឬកម្មវិធីកែសម្រួលគួរតែហៅ Co-op Translator ដោយផ្ទាល់៖

| គោលដៅអ្នកប្រើ | ឧបករណ៍ MCP |
| --- | --- |
| បកប្រែឯកសារ Markdown, notebook ឬរូបភាពមួយ | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| បកប្រែមាតិកា Markdown ឬ notebook ដោយប្រើម៉ូដែលភ្នាក់ងារមេ | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| សរសេរតំណ Markdown ឬ notebook ដែលបានបកប្រែឡើងវិញ បន្ទាប់ពីជ្រើសរើសទីតាំងលទ្ធផល | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| បកប្រែឃ្លាំងកូដទាំងមូល ដូច CLI | `run_translation`, `translate_project` |
| ពិនិត្យលទ្ធផលដែលបានបកប្រែ ដោយមិនចាំបាច់មានព័ត៌មានសម្គាល់ LLM | `run_review` |
| ពិនិត្យសមត្ថភាព និងស្ថានភាពបរិស្ថាន | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

ម៉ាស៊ីនមេ MCP ប្រើ Python API សាធារណៈដូចគ្នា ដែលមានឯកសារណែនាំនៅក្នុង [Python API](api.md). ឧបករណ៍ដែលប្រើអ្នកផ្ដល់សេវា ប្រើអ្នកផ្ដល់សេវាដែលបានកំណត់រចនាសម្ព័ន្ធដូចគ្នានឹង CLI និង Python API។ ឧបករណ៍ជំនួយដោយភ្នាក់ងាររៀបចំកំណាត់សម្រាប់ឱ្យភ្នាក់ងារមេ MCP បកប្រែ បន្ទាប់មកប្រើ Co-op Translator ដើម្បីបង្កើត Markdown ឬ notebook ចុងក្រោយឡើងវិញ។

## ជំហានទី 1៖ ដំឡើង និងកំណត់រចនាសម្ព័ន្ធ Co-op Translator

ដំឡើង Co-op Translator ក្នុងបរិស្ថាន Python ដែលកម្មវិធីអតិថិជន MCP របស់អ្នកនឹងប្រើ៖

```bash
pip install co-op-translator
```

សម្រាប់ការអភិវឌ្ឍក្នុងម៉ាស៊ីនមូលដ្ឋានពីឃ្លាំងកូដនេះ សូមដំឡើងកញ្ចប់ក្នុងរបៀប editable៖

```bash
pip install -e .
```

ជ្រើសរើសរបៀបបកប្រែដែលកម្មវិធីអតិថិជន MCP របស់អ្នកនឹងប្រើ៖

| របៀប | ប្រើសម្រាប់ | ព័ត៌មានសម្គាល់ |
| --- | --- | --- |
| ប្រើអ្នកផ្ដល់សេវា | ការហៅ Co-op Translator `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`ឬ `run_translation`. | ការបកប្រែត្រូវការសេវា Azure OpenAI, OpenAI ឬ Anthropic។ ការបកប្រែរូបភាពក៏ត្រូវការអ្នកផ្ដល់សេវារូបភាពផងដែរ។ |
| ជំនួយដោយភ្នាក់ងារ | ភ្នាក់ងារមេ MCP បកប្រែកំណាត់ដែលបានត្រឡប់មកពី `start_markdown_agent_translation` ឬ `start_notebook_agent_translation`. | មិនត្រូវការព័ត៌មានសម្គាល់អ្នកផ្ដល់សេវា LLM របស់ Co-op Translator សម្រាប់កំណាត់ Markdown ឬ notebook ទេ។ របៀបជំនួយដោយភ្នាក់ងារមិនទាន់គាំទ្រការបកប្រែរូបភាពនៅឡើយទេ។ |

ប្រសិនបើអ្នកចាប់ផ្ដើមបកប្រែ Markdown ឬ notebook នៅក្នុងភ្នាក់ងារដូចជា Codex ឬ Claude Code សូមចាប់ផ្ដើមដោយរបៀបជំនួយដោយភ្នាក់ងារ។ ប្រើរបៀបប្រើអ្នកផ្ដល់សេវា នៅពេលអ្នកចង់ឱ្យ Co-op Translator ហៅអ្នកផ្ដល់សេវាដែលអ្នកបានកំណត់រចនាសម្ព័ន្ធដោយខ្លួនវា នៅពេលបកប្រែរូបភាព ឬនៅពេលបកប្រែកម្រិតឃ្លាំងកូដដូច CLI។

កំណត់រចនាសម្ព័ន្ធអ្នកផ្ដល់សេវាមួយ សម្រាប់លំហូរការងារដែលប្រើអ្នកផ្ដល់សេវា៖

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

តាមលំនាំដើម រូបភាពប្រើ [GPT-6.1 Terra លើ Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). ដើម្បីប្រើ OCR ដាច់ដោយឡែក សូមកំណត់រចនាសម្ព័ន្ធ Document Intelligence Read ដូចខាងក្រោម។

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! ចំណាំ
    បច្ចុប្បន្ន របៀបជំនួយដោយភ្នាក់ងារគាំទ្រតែ Markdown និងក្រឡា Markdown ក្នុង notebook ប៉ុណ្ណោះ។ ការបកប្រែរូបភាពនៅតែប្រើលំហូរការងារបកប្រែរូបភាពដែលប្រើអ្នកផ្ដល់សេវា ដោយប្រើអ្នកផ្ដល់សេវារូបភាពដែលបានជ្រើសរើស។

## ជំហានទី 2៖ កំណត់រចនាសម្ព័ន្ធកម្មវិធីអតិថិជន MCP របស់អ្នក

សម្រាប់ការដំឡើង `stdio` ធម្មតាក្នុងម៉ាស៊ីនមូលដ្ឋាន សូមបន្ថែម Co-op Translator ទៅក្នុងការកំណត់រចនាសម្ព័ន្ធកម្មវិធីអតិថិជន MCP របស់អ្នក។ កម្មវិធីអតិថិជននឹងចាប់ផ្ដើម និងបិទដំណើរការដោយស្វ័យប្រវត្តិ។

ការកំណត់រចនាសម្ព័ន្ធកញ្ចប់ដែលបានដំឡើង៖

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

ការកំណត់រចនាសម្ព័ន្ធពីឃ្លាំងកូដនៅលើ Windows៖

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

ការកំណត់រចនាសម្ព័ន្ធពីឃ្លាំងកូដនៅលើ macOS ឬ Linux៖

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

បន្ទាប់ពីផ្លាស់ប្ដូរការកំណត់រចនាសម្ព័ន្ធកម្មវិធីអតិថិជន MCP សូមចាប់ផ្ដើមកម្មវិធីអតិថិជនឡើងវិញ ឬផ្ទុកវាឡើងវិញ ដើម្បីឱ្យវាអាចរកឃើញម៉ាស៊ីនមេថ្មី។

## ជំហានទី 3៖ ផ្ទៀងផ្ទាត់ម៉ាស៊ីនមេនៅក្នុងកម្មវិធីអតិថិជន

ស្នើឱ្យកម្មវិធីអតិថិជន MCP រាយបញ្ជីឧបករណ៍ដែលមាន ឬហៅមុខងារជំនួយសម្រាប់អានតែប៉ុណ្ណោះមួយជាមុន៖

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

ការត្រួតពិនិត្យដំបូងដែលមានប្រយោជន៍៖

| ឧបករណ៍ | អ្វីដែលត្រូវត្រួតពិនិត្យ |
| --- | --- |
| `get_api_overview` | បញ្ជាក់ថាអាចភ្ជាប់ទៅម៉ាស៊ីនមេបាន ហើយបង្ហាញលំហូរការងារដែលមាន។ |
| `list_supported_languages` | បញ្ជាក់ថាអាចផ្ទុកទិន្នន័យភាសាដែលបានដាក់ជាមួយកញ្ចប់បាន។ |
| `get_configuration_status` | បញ្ជាក់ភាពមានរបស់អ្នកផ្ដល់សេវា LLM និង Vision ដោយមិនបង្ហាញតម្លៃសម្ងាត់។ |

## ជំហានទី 4៖ ជ្រើសរើសលំហូរការងារ

### បកប្រែឯកសារ ឬឯកសារផ្សេងៗជាបុគ្គល

ប្រើឧបករណ៍មាតិកាដែលប្រើអ្នកផ្ដល់សេវា នៅពេលកម្មវិធីអតិថិជន MCP មានមាតិកាឯកសារ ឬផ្លូវរូបភាពរួចហើយ ហើយអ្នកចង់ឱ្យ Co-op Translator ហៅអ្នកផ្ដល់សេវាបកប្រែដែលបានកំណត់រចនាសម្ព័ន្ធ។

សម្រាប់ Markdown៖

1. ហៅ `translate_markdown_content` ដោយប្រើ `document`, `language_code`ហើយអាចបន្ថែម `source_path`.
2. ប្រសិនបើលទ្ធផលដែលបានបកប្រែនឹងត្រូវសរសេរទៅក្នុងប្លង់លទ្ធផលរបស់ Co-op Translator សូមហៅ `rewrite_markdown_paths`.
3. ឱ្យកម្មវិធីអតិថិជនសរសេរ ឬត្រឡប់ `content`.

ចុងក្រោយ

1. សម្រាប់ notebook៖ `translate_notebook_content` ហៅ `language_code`.
2. ដោយប្រើ JSON របស់ notebook និង `rewrite_notebook_paths` ហៅ
3. ប្រសិនបើត្រូវកែតម្រូវតំណ notebook ដែលបានបកប្រែឱ្យសមនឹងផ្លូវគោលដៅ។

សរសេរ ឬត្រឡប់ JSON របស់ notebook ចុងក្រោយ។

1. សម្រាប់រូបភាព៖ `translate_image_content` ហៅ `image_path`, `language_code`ដោយប្រើ `root_dir` និងអាចបន្ថែម `fast_mode`.
2. អានតម្លៃ `data_base64` ដែលបានត្រឡប់មក និង `mime_type`.
3. ប្រសិនបើ `output_path` ត្រូវបានផ្ដល់ លទ្ធផលរូបភាពដែលបានបកប្រែក៏ត្រូវបានរក្សាទុកទៅផ្លូវនោះផងដែរ។

ឧបករណ៍មាតិកាមិនស្វែងរកគម្រោង មិនធ្វើបច្ចុប្បន្នភាពទិន្នន័យមេតា មិនបន្ថែមសេចក្ដីបដិសេធ និងមិនសរសេរផ្លូវឡើងវិញដោយស្វ័យប្រវត្តិទេ។ ប្រសិនបើអ្នកចង់ឱ្យភ្នាក់ងារមេបកប្រែកំណាត់ Markdown ឬ notebook ដោយមិនចាំបាច់មានព័ត៌មានសម្គាល់អ្នកផ្ដល់សេវា LLM របស់ Co-op Translator សូមប្រើលំហូរការងារជំនួយដោយភ្នាក់ងារខាងក្រោម។

### បកប្រែដោយប្រើម៉ូដែលភ្នាក់ងារមេ

ប្រើឧបករណ៍ជំនួយដោយភ្នាក់ងារ នៅពេលអ្នកចង់ឱ្យភ្នាក់ងារមេ MCP ដូចជាជំនួយការសរសេរកូដ បង្កើតអត្ថបទដែលបានបកប្រែ ជំនួសឱ្យការកំណត់រចនាសម្ព័ន្ធអ្នកផ្ដល់សេវា LLM សម្រាប់ Co-op Translator។

នៅក្នុងកម្មវិធីអតិថិជន MCP ដែលប្រើការជជែក ជាធម្មតាអ្នកមិនចាំបាច់សរសេរ JSON របស់ឧបករណ៍ដោយខ្លួនឯងទេ។ ស្នើឱ្យភ្នាក់ងារប្រើលំហូរការងារជំនួយដោយភ្នាក់ងារ៖

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

សម្រាប់ notebook សូមប្រើទម្រង់ដូចគ្នា៖

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

ប្រសិនបើកម្មវិធីអតិថិជន MCP របស់អ្នកគាំទ្រប្រអប់បញ្ចូលរបស់ម៉ាស៊ីនមេ សូមប្រើ `agent_assisted_markdown_translation_prompt` ដើម្បីឱ្យកម្មវិធីអតិថិជនផ្ទុកសេចក្ដីណែនាំលំហូរការងារដូចគ្នា។

សម្រាប់ Markdown៖

1. ហៅ `start_markdown_agent_translation` ដោយប្រើ `document`, `language_code`ហើយអាចបន្ថែម `source_path`.
2. បកប្រែកំណាត់នីមួយៗក្នុងភ្នាក់ងារមេ ដោយធ្វើតាមកំណាត់ `prompt`.
3. ហៅ `finish_markdown_agent_translation` ដោយប្រើ `job` ដើម `chunk_id` និងកំណាត់ដែលបានបកប្រែ។ `translated_text`.
4. ប្រសិនបើមាតិកានឹងត្រូវសរសេរទៅផ្លូវគោលដៅដែលបានបកប្រែ សូមហៅ `rewrite_markdown_paths`.

សម្រាប់ notebook៖

1. ហៅ `start_notebook_agent_translation` ដោយប្រើ JSON របស់ notebook និង `language_code`.
2. បកប្រែកំណាត់នីមួយៗនៅក្នុងភ្នាក់ងារមេ។
3. ហៅ `finish_notebook_agent_translation` ដោយប្រើ `job` ដើម និងកំណាត់ដែលបានបកប្រែ។
4. ហៅ `rewrite_notebook_paths` ប្រសិនបើត្រូវកែតម្រូវតំណ notebook ដែលបានបកប្រែឱ្យសមនឹងផ្លូវគោលដៅ។

ឧបករណ៍ជំនួយដោយភ្នាក់ងារមិនហៅអ្នកផ្ដល់សេវា LLM ដែលបានកំណត់រចនាសម្ព័ន្ធពី Co-op Translator ទេ។ ភ្នាក់ងារមេទទួលខុសត្រូវលើការបកប្រែកំណាត់ដែលបានត្រឡប់មក។ Co-op Translator គ្រប់គ្រងការបែងចែក Markdown ជាកំណាត់ ការរក្សាទុកកន្លែងដាក់ជំនួស ការបង្កើត frontmatter ឡើងវិញ ការជំនួសក្រឡា notebook និងការធ្វើឱ្យទម្រង់មានស្ដង់ដារបន្ទាប់ពីការបកប្រែ។

### បកប្រែឃ្លាំងកូដទាំងមូល

ប្រើ `run_translation` នៅពេលអ្នកប្រើចង់ឱ្យ Co-op Translator ដំណើរការដូច `translate` CLI។

តាមលំនាំដើម ការបកប្រែឃ្លាំងកូដប្រើ `dry_run=true` ដើម្បីឱ្យភ្នាក់ងារអាចពិនិត្យវិសាលភាព មុនពេលកែប្រែឯកសារ៖

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

លទ្ធផល `run_translation` មាន `events` អារេមួយដែលមានព្រឹត្តិការណ៍
`co-op.translation.event.v1` វឌ្ឍនភាពដែលមានកំណែ។ កម្មវិធីអតិថិជន MCP គួរប្រើវាលដូចជា
ដូចជា `type`, `stage_key`, `completed`, `total`និង `current_path` ជំនួសឱ្យ
ការញែកអត្ថបទកុងសូលដែលបានចាប់យក។ បញ្ជូន `json_events_path` ដើម្បីសរសេរព្រឹត្តិការណ៍ទាំងនោះផងដែរ
ទៅឯកសារ NDJSON។

ដើម្បីអនុញ្ញាតឱ្យសរសេរទិន្នន័យ អ្នកហៅត្រូវកំណត់ទាំង `dry_run=false` និង `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` ត្រូវបានបង្ហាញជាឈ្មោះក្លែងក្លាយសម្រាប់ភាពឆបគ្នាជំនួសឱ្យ `run_translation`.

### ពិនិត្យលទ្ធផលដែលបានបកប្រែ

ប្រើ `run_review` សម្រាប់ការត្រួតពិនិត្យដែលមានលទ្ធផលកំណត់ និងមិនត្រូវការព័ត៌មានសម្គាល់ LLM ឬ Vision៖

!!! ចំណាំ៖ «បេតា»
    MCP បង្ហាញ API `run_review` បេតា។ វាមានសុវត្ថិភាពសម្រាប់លំហូរការងារពិនិត្យដែលអានតែប៉ុណ្ណោះ ប៉ុន្តែការត្រួតពិនិត្យ និងគ្រោងការណ៍បញ្ហាអាចនឹងមានការផ្លាស់ប្ដូរ។

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

លទ្ធផលរួមមានអត្ថបទដែលបានចាប់យក និងសេចក្ដីសង្ខេបពិនិត្យដែលមានរចនាសម្ព័ន្ធ នៅពេលមាន។

## ការដំណើរការម៉ាស៊ីនមេដោយដៃ

ការដំណើរការដោយដៃភាគច្រើនប្រើសម្រាប់ការបំបាត់កំហុស ឬសម្រាប់ការដឹកជញ្ជូនដែលដំណើរការដូចម៉ាស៊ីនមេដែលបន្តរត់រយៈពេលយូរ។

បំបាត់កំហុសម៉ាស៊ីនមេ stdio តាមលំនាំដើម៖

```bash
co-op-translator-mcp
```

ដំណើរការពីការចម្លងឃ្លាំងកូដ៖

```bash
python -m co_op_translator.mcp.server
```

ដំណើរការម៉ាស៊ីនមេ HTTP ឬ SSE ដែលនៅដំណើរការជាបន្ត៖

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

សម្រាប់ការរួមបញ្ចូលជាមួយកម្មវិធីកែសម្រួល និងភ្នាក់ងារក្នុងម៉ាស៊ីនមូលដ្ឋាន គួរប្រើការកំណត់រចនាសម្ព័ន្ធ `stdio` ដែលគ្រប់គ្រងដោយកម្មវិធីអតិថិជន ក្នុងជំហានទី 2។

## ឧបករណ៍

| ឧបករណ៍ | គោលបំណង | សរសេរឯកសារ |
| --- | --- | --- |
| `translate_markdown_content` | បកប្រែអត្ថបទ Markdown។ | ទេ |
| `translate_notebook_content` | បកប្រែក្រឡា Markdown ក្នុង JSON របស់ notebook។ | ទេ |
| `translate_image_content` | បកប្រែអត្ថបទក្នុងរូបភាពមួយ ហើយត្រឡប់ទិន្នន័យរូបភាពជា base64។ | ជាជម្រើស មានតែនៅពេល `output_path` ត្រូវបានផ្ដល់ |
| `start_markdown_agent_translation` | រៀបចំកំណាត់ Markdown សម្រាប់ឱ្យភ្នាក់ងារមេបកប្រែ ដោយមិនចាំបាច់មានព័ត៌មានសម្គាល់ LLM របស់ Co-op Translator។ | ទេ |
| `finish_markdown_agent_translation` | បង្កើត Markdown ឡើងវិញពីកំណាត់ដែលភ្នាក់ងារមេបានបកប្រែ។ | ទេ |
| `start_notebook_agent_translation` | រៀបចំកំណាត់ក្រឡា Markdown របស់ notebook សម្រាប់ឱ្យភ្នាក់ងារមេបកប្រែ។ | ទេ |
| `finish_notebook_agent_translation` | បង្កើត JSON របស់ notebook ឡើងវិញពីកំណាត់ដែលភ្នាក់ងារមេបានបកប្រែ។ | ទេ |
| `rewrite_markdown_paths` | សរសេរផ្លូវនៅក្នុងតួ Markdown និង frontmatter ឡើងវិញ ឱ្យសមនឹងគោលដៅដែលបានបកប្រែ។ | ទេ |
| `rewrite_notebook_paths` | សរសេរផ្លូវនៅក្នុងក្រឡា Markdown របស់ notebook ឡើងវិញ។ | ទេ |
| `run_translation` | ដំណើរការការបកប្រែកម្រិតគម្រោងដូច CLI។ | បាទ/ចាស នៅពេល `dry_run=false` និង `confirm_write=true` |
| `translate_project` | ឈ្មោះក្លែងក្លាយសម្រាប់ភាពឆបគ្នារបស់ `run_translation`. | បាទ/ចាស នៅពេល `dry_run=false` និង `confirm_write=true` |
| `run_review` | ដំណើរការការត្រួតពិនិត្យដែលមានលទ្ធផលកំណត់។ | ទេ |
| `get_configuration_status` | រាយការណ៍អ្នកផ្ដល់សេវា LLM និង Vision ដែលបានកំណត់រចនាសម្ព័ន្ធ ដោយមិនបង្ហាញព័ត៌មានសម្ងាត់។ | ទេ |
| `list_supported_languages` | រាយបញ្ជីកូដភាសាគោលដៅដែលគាំទ្រ។ | ទេ |
| `get_api_overview` | ពិពណ៌នាអំពីលំហូរការងារ និងឧបករណ៍ MCP ដែលមាន។ | ទេ |

## ធនធាន

| URI ធនធាន | គោលបំណង |
| --- | --- |
| `co-op://api` | ទិដ្ឋភាពទូទៅជា JSON នៃលំហូរការងារ និងឧបករណ៍។ |
| `co-op://supported-languages` | បញ្ជីកូដភាសាដែលគាំទ្រជា JSON។ |
| `co-op://configuration` | សេចក្ដីសង្ខេបភាពមានរបស់អ្នកផ្ដល់សេវាជា JSON ដោយមិនបង្ហាញព័ត៌មានសម្ងាត់។ |

## ប្រអប់បញ្ចូល

| ប្រអប់បញ្ចូល | គោលបំណង |
| --- | --- |
| `translate_markdown_document_prompt` | ណែនាំកម្មវិធីអតិថិជន MCP ឱ្យបកប្រែមាតិកា និងសរសេរផ្លូវឡើងវិញជាជម្រើស។ |
| `agent_assisted_markdown_translation_prompt` | ណែនាំកម្មវិធីអតិថិជន MCP ឱ្យបកប្រែ Markdown ដោយប្រើភ្នាក់ងារមេ ដោយមិនចាំបាច់មានព័ត៌មានសម្គាល់អ្នកផ្ដល់សេវា LLM របស់ Co-op Translator។ |
| `translate_repository_prompt` | ណែនាំកម្មវិធីអតិថិជន MCP ឱ្យបកប្រែឃ្លាំងកូដ ដោយចាប់ផ្ដើមពីការដំណើរការសាកល្បង។ |

## ឧទាហរណ៍សម្រាប់ចម្លងបិទភ្ជាប់

បកប្រែមាតិកា Markdown៖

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

សរសេរតំណ Markdown ដែលបានបកប្រែឡើងវិញ៖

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

បកប្រែ Markdown ដោយប្រើម៉ូដែលភ្នាក់ងារមេ៖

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

បន្ទាប់ពីភ្នាក់ងារមេបកប្រែកំណាត់នីមួយៗដែលបានត្រឡប់មក សូមបញ្ចប់ការងារដោយប្រើវត្ថុ `job` ពេញលេញដែលបានត្រឡប់មកដោយ `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

មើលជាមុនការបកប្រែឃ្លាំងកូដ៖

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

## ការដោះស្រាយបញ្ហា

| បញ្ហា | អ្វីដែលត្រូវសាកល្បង |
| --- | --- |
| កម្មវិធីអតិថិជន MCP រកមិនឃើញ `co-op-translator-mcp`. | ប្រើផ្លូវពេញលេញទៅកាន់ឯកសារប្រតិបត្តិ Python និង `["-m", "co_op_translator.mcp.server"]` ការកំណត់រចនាសម្ព័ន្ធពីឃ្លាំងកូដ។ |
| ម៉ាស៊ីនមេមានក្នុងបញ្ជី ប៉ុន្តែការបកប្រែបរាជ័យ។ | ហៅ `get_configuration_status` ហើយបញ្ជាក់ថាមានអ្នកផ្ដល់សេវា LLM។ |
| អ្នកចង់បកប្រែ Markdown ឬ notebook ដោយមិនមានព័ត៌មានសម្គាល់អ្នកផ្ដល់សេវា។ | ប្រើ `start_markdown_agent_translation` / `finish_markdown_agent_translation` ឬឧបករណ៍ដែលត្រូវគ្នាសម្រាប់ notebook ដើម្បីឱ្យភ្នាក់ងារមេបកប្រែកំណាត់។ |
| ការបកប្រែរូបភាពបរាជ័យ។ | ពិនិត្យព័ត៌មានសម្គាល់របស់អ្នកផ្ដល់សេវារូបភាពដែលបានជ្រើសរើស ហើយហៅ `get_configuration_status`. |
| ការបកប្រែឃ្លាំងកូដមិនសរសេរឯកសារទេ។ | កំណត់ `dry_run=false` និង `confirm_write=true` លុះត្រាតែអ្នកប្រើបានអនុម័តយ៉ាងច្បាស់លាស់។ |
| ការផ្លាស់ប្ដូរការកំណត់រចនាសម្ព័ន្ធកម្មវិធីអតិថិជនមិនបង្ហាញឡើងទេ។ | ចាប់ផ្ដើមកម្មវិធីអតិថិជន MCP ឡើងវិញ ឬផ្ទុកវាឡើងវិញ។ |

## កំណត់ចំណាំសុវត្ថិភាព

- ការហៅឧបករណ៍ MCP ត្រូវបានគ្រប់គ្រងដោយម៉ូដែលរបស់កម្មវិធីមេ ដូច្នេះតាមលំនាំដើម ការបកប្រែឃ្លាំងកូដគឺជាការដំណើរការសាកល្បងប៉ុណ្ណោះ។
- ការបកប្រែឃ្លាំងកូដទាំងមូលអាចបង្កើត ធ្វើបច្ចុប្បន្នភាព ឬលុបឯកសារជាច្រើន។ ត្រូវទាមទារការយល់ព្រមច្បាស់លាស់ពីអ្នកប្រើ មុនពេលកំណត់ `confirm_write=true`.
- ឧបករណ៍ស្ថានភាពការកំណត់រចនាសម្ព័ន្ធមិនដែលបង្ហាញសោ API ចំណុចបញ្ចប់ ឬតម្លៃសម្ងាត់ផ្សេងទៀតទេ។
- ការបកប្រែរូបភាពបញ្ជូនទិន្នន័យរូបភាពជា base64 ត្រឡប់មកវិញ។ រូបភាពធំៗអាចបង្កើតការឆ្លើយតបពីឧបករណ៍ដែលមានទំហំធំ។
- ឧបករណ៍ដែលមានជំនួយពីភ្នាក់ងារបញ្ជូនកំណាត់ប្រភព និងប្រអប់បញ្ចូលទៅកាន់ម៉ាស៊ីន MCP។ ប្រើវាតែជាមួយខ្លឹមសារដែលអ្នកប្រើសុខចិត្តផ្ញើទៅកាន់ម៉ូដែលភ្នាក់ងារម៉ាស៊ីននោះប៉ុណ្ណោះ។
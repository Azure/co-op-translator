# MCP സെർവർ

ഏജന്റുകൾക്കും എഡിറ്ററുകൾക്കും MCP-അനുയോജ്യമായ ക്ലയന്റുകൾക്കുമായി Co-op Translator-ൽ Model Context Protocol സെർവർ ഉൾപ്പെടുത്തിയിട്ടുണ്ട്.

സ്ഥിരസ്ഥിതിയായ പ്രാദേശിക സജ്ജീകരണത്തിൽ, ഉപയോക്താക്കൾ പ്രത്യേകം ഒരു സെർവർ കൈകൊണ്ട് പ്രവർത്തിപ്പിക്കേണ്ടതില്ല. അവർ MCP ക്ലയന്റ് കോൺഫിഗർ ചെയ്യുന്നു; ആവശ്യമായപ്പോൾ ക്ലയന്റ് ആരംഭിക്കുന്നു `co-op-translator-mcp` സ്വയമേവ `stdio` Co-op Translator ടൂളുകൾ ഉപയോഗിക്കേണ്ടിവരുമ്പോൾ.

CLI, Python API, MCP എന്നിവയിൽ ഏതാണ് തിരഞ്ഞെടുക്കേണ്ടതെന്ന് തീരുമാനിക്കുകയാണെങ്കിൽ, ഇവിടെ നിന്ന് തുടങ്ങുക: [നിങ്ങളുടെ പ്രവർത്തനരീതി തിരഞ്ഞെടുക്കുക](workflows.md).

ഒരു ഏജന്റോ എഡിറ്ററോ Co-op Translator-നെ നേരിട്ട് വിളിക്കേണ്ടതുണ്ടെങ്കിൽ MCP ഉപയോഗിക്കുക:

| ഉപയോക്താവിന്റെ ലക്ഷ്യം | MCP ടൂളുകൾ |
| --- | --- |
| ഒരു Markdown പ്രമാണം, നോട്ട്ബുക്ക്, അല്ലെങ്കിൽ ചിത്രം വിവർത്തനം ചെയ്യുക | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| ഹോസ്റ്റ് ഏജന്റ് മോഡൽ ഉപയോഗിച്ച് Markdown അല്ലെങ്കിൽ നോട്ട്ബുക്ക് ഉള്ളടക്കം വിവർത്തനം ചെയ്യുക | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| ഔട്ട്പുട്ട് പാത തിരഞ്ഞെടുത്ത ശേഷം വിവർത്തനം ചെയ്ത Markdown അല്ലെങ്കിൽ നോട്ട്ബുക്ക് ലിങ്കുകൾ തിരുത്തുക | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| CLI പോലെ ഒരു മുഴുവൻ റീപോസിറ്ററി വിവർത്തനം ചെയ്യുക | `run_translation`, `translate_project` |
| LLM ക്രെഡൻഷ്യലുകളില്ലാതെ വിവർത്തനം ചെയ്ത ഔട്ട്പുട്ട് പരിശോധിക്കുക | `run_review` |
| സവിശേഷതകളും പരിസ്ഥിതി നിലയും പരിശോധിക്കുക | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

MCP സെർവർ ഇതിൽ രേഖപ്പെടുത്തിയിരിക്കുന്ന അതേ പൊതുവായ Python API ആണ് ഉപയോഗിക്കുന്നത്: [Python API](api.md). പ്രൊവൈഡർ-അധിഷ്ഠിത ടൂളുകൾ CLI, Python API എന്നിവയുടെ അതേ കോൺഫിഗർ ചെയ്ത പ്രൊവൈഡറുകൾ ഉപയോഗിക്കുന്നു. ഏജന്റ് സഹായത്തോടെയുള്ള ടൂളുകൾ MCP ഹോസ്റ്റ് ഏജന്റ് വിവർത്തനം ചെയ്യുന്നതിനായി ഭാഗങ്ങൾ തയ്യാറാക്കുകയും, തുടർന്ന് അന്തിമ Markdown അല്ലെങ്കിൽ നോട്ട്ബുക്ക് പുനർനിർമിക്കാൻ Co-op Translator ഉപയോഗിക്കുകയും ചെയ്യുന്നു.

## ഘട്ടം 1: Co-op Translator ഇൻസ്റ്റാൾ ചെയ്ത് കോൺഫിഗർ ചെയ്യുക

നിങ്ങളുടെ MCP ക്ലയന്റ് ഉപയോഗിക്കുന്ന Python പരിസ്ഥിതിയിൽ Co-op Translator ഇൻസ്റ്റാൾ ചെയ്യുക:

```bash
pip install co-op-translator
```

ഈ റീപോസിറ്ററിയിൽ നിന്ന് പ്രാദേശികമായി വികസിപ്പിക്കുമ്പോൾ, എഡിറ്റുചെയ്യാവുന്ന മോഡിൽ പാക്കേജ് ഇൻസ്റ്റാൾ ചെയ്യുക:

```bash
pip install -e .
```

നിങ്ങളുടെ MCP ക്ലയന്റ് ഉപയോഗിക്കുന്ന വിവർത്തന മോഡ് തിരഞ്ഞെടുക്കുക:

| മോഡ് | ഇത് ഉപയോഗിക്കേണ്ടത് | ക്രെഡൻഷ്യലുകൾ |
| --- | --- | --- |
| പ്രൊവൈഡർ-അധിഷ്ഠിതം | Co-op Translator വിളിക്കുന്നു `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`അല്ലെങ്കിൽ `run_translation`. | വിവർത്തനത്തിന് Azure OpenAI, OpenAI, അല്ലെങ്കിൽ Anthropic ആവശ്യമാണ്. ചിത്ര വിവർത്തനത്തിന് ഒരു ഇമേജ് പ്രൊവൈഡറും ആവശ്യമാണ്. |
| ഏജന്റ് സഹായത്തോടെയുള്ളത് | MCP ഹോസ്റ്റ് ഏജന്റ്, ഇതിൽ നിന്ന് ലഭിക്കുന്ന ഭാഗങ്ങൾ വിവർത്തനം ചെയ്യുന്നു: `start_markdown_agent_translation` അല്ലെങ്കിൽ `start_notebook_agent_translation`. | Markdown അല്ലെങ്കിൽ നോട്ട്ബുക്ക് ഭാഗങ്ങൾക്കായി Co-op Translator LLM പ്രൊവൈഡർ ക്രെഡൻഷ്യലുകൾ ആവശ്യമില്ല. ഏജന്റ് സഹായത്തോടെയുള്ള മോഡിൽ ചിത്ര വിവർത്തനം ഇതുവരെ ഉൾപ്പെടുത്തിയിട്ടില്ല. |

Codex അല്ലെങ്കിൽ Claude Code പോലുള്ള ഏജന്റിനുള്ളിൽ Markdown അല്ലെങ്കിൽ നോട്ട്ബുക്ക് വിവർത്തനം തുടങ്ങുകയാണെങ്കിൽ, ഏജന്റ് സഹായത്തോടെയുള്ള മോഡിൽ ആരംഭിക്കുക. Co-op Translator തന്നെ കോൺഫിഗർ ചെയ്ത പ്രൊവൈഡറുകൾ വിളിക്കണമെന്ന് ആഗ്രഹിക്കുമ്പോഴോ, ചിത്രങ്ങൾ വിവർത്തനം ചെയ്യുമ്പോഴോ, CLI പോലെ റീപോസിറ്ററി തലത്തിലുള്ള വിവർത്തനം നടത്തുമ്പോഴോ പ്രൊവൈഡർ-അധിഷ്ഠിത മോഡ് ഉപയോഗിക്കുക.

പ്രൊവൈഡർ-അധിഷ്ഠിത പ്രവർത്തനരീതികൾക്കായി ഒരു പ്രൊവൈഡർ കോൺഫിഗർ ചെയ്യുക:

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

ചിത്രങ്ങൾക്കായി സ്ഥിരസ്ഥിതിയായി ഉപയോഗിക്കുന്നത് [Azure OpenAI-യിലെ GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai). പകരം വേറിട്ട OCR ഉപയോഗിക്കാൻ, Document Intelligence Read ഇപ്രകാരം കോൺഫിഗർ ചെയ്യുക.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! കുറിപ്പ്
    ഏജന്റ് സഹായത്തോടെയുള്ള മോഡിൽ നിലവിൽ Markdown-ഉം നോട്ട്ബുക്ക് Markdown സെല്ലുകളും ഉൾപ്പെടുന്നു. ചിത്ര വിവർത്തനം തിരഞ്ഞെടുത്ത ഇമേജ് പ്രൊവൈഡറുള്ള പ്രൊവൈഡർ-അധിഷ്ഠിത ഇമേജ് പൈപ്പ്‌ലൈൻ തന്നെയാണ് ഉപയോഗിക്കുന്നത്.

## ഘട്ടം 2: നിങ്ങളുടെ MCP ക്ലയന്റ് കോൺഫിഗർ ചെയ്യുക

സാധാരണ പ്രാദേശിക `stdio` സജ്ജീകരണത്തിനായി, നിങ്ങളുടെ MCP ക്ലയന്റ് കോൺഫിഗറേഷനിൽ Co-op Translator ചേർക്കുക. ക്ലയന്റ് പ്രക്രിയ സ്വയമേവ ആരംഭിക്കുകയും നിർത്തുകയും ചെയ്യും.

ഇൻസ്റ്റാൾ ചെയ്ത പാക്കേജിന്റെ കോൺഫിഗറേഷൻ:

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

Windows-ൽ സോഴ്‌സ് ചെക്ക്ഔട്ട് കോൺഫിഗറേഷൻ:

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

macOS അല്ലെങ്കിൽ Linux-ൽ സോഴ്‌സ് ചെക്ക്ഔട്ട് കോൺഫിഗറേഷൻ:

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

MCP ക്ലയന്റ് കോൺഫിഗറേഷൻ മാറ്റിയ ശേഷം, പുതിയ സെർവർ കണ്ടെത്താൻ ക്ലയന്റ് പുനരാരംഭിക്കുകയോ റീലോഡ് ചെയ്യുകയോ ചെയ്യുക.

## ഘട്ടം 3: ക്ലയന്റിൽ സെർവർ പരിശോധിക്കുക

ലഭ്യമായ ടൂളുകളുടെ പട്ടിക കാണിക്കാൻ MCP ക്ലയന്റിനോട് ആവശ്യപ്പെടുക, അല്ലെങ്കിൽ ആദ്യം വായിക്കാൻ മാത്രമുള്ള സഹായികളിലൊന്ന് വിളിക്കുക:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

ആദ്യം പരിശോധിക്കാൻ ഉപകാരപ്രദമായവ:

| ടൂൾ | എന്താണ് പരിശോധിക്കേണ്ടത് |
| --- | --- |
| `get_api_overview` | സെർവർ ലഭ്യമാണെന്ന് ഉറപ്പാക്കുകയും ലഭ്യമായ പ്രവർത്തനരീതികൾ കാണിക്കുകയും ചെയ്യുന്നു. |
| `list_supported_languages` | പാക്കേജിലുള്ള ഭാഷാ ഡാറ്റ ലോഡ് ചെയ്യാനാകുമെന്ന് ഉറപ്പാക്കുന്നു. |
| `get_configuration_status` | രഹസ്യ മൂല്യങ്ങൾ വെളിപ്പെടുത്താതെ LLM, Vision പ്രൊവൈഡറുകളുടെ ലഭ്യത ഉറപ്പാക്കുന്നു. |

## ഘട്ടം 4: ഒരു പ്രവർത്തനരീതി തിരഞ്ഞെടുക്കുക

### വ്യക്തിഗത ഫയലുകളോ പ്രമാണങ്ങളോ വിവർത്തനം ചെയ്യുക

MCP ക്ലയന്റിന് ഇതിനകം പ്രമാണ ഉള്ളടക്കമോ ചിത്ര പാതയോ ഉള്ളപ്പോൾ, കോൺഫിഗർ ചെയ്ത വിവർത്തന പ്രൊവൈഡറുകളെ Co-op Translator വിളിക്കണമെങ്കിൽ പ്രൊവൈഡർ-അധിഷ്ഠിത ഉള്ളടക്ക ടൂളുകൾ ഉപയോഗിക്കുക.

Markdown-നായി:

1. വിളിക്കുക `translate_markdown_content` ഉപയോഗിച്ച് `document`, `language_code`, കൂടാതെ ഐച്ഛികമായി `source_path`.
2. വിവർത്തനം ചെയ്ത ഫലം Co-op Translator ഔട്ട്പുട്ട് ലേഔട്ടിൽ എഴുതേണ്ടതുണ്ടെങ്കിൽ, വിളിക്കുക `rewrite_markdown_paths`.
3. അന്തിമ ഫലം ക്ലയന്റ് എഴുതുകയോ തിരികെ നൽകുകയോ ചെയ്യട്ടെ `content`.

നോട്ട്ബുക്കുകൾക്കായി:

1. വിളിക്കുക `translate_notebook_content` നോട്ട്ബുക്ക് JSON-ഉം ഉപയോഗിച്ച് `language_code`.
2. വിളിക്കുക `rewrite_notebook_paths` വിവർത്തനം ചെയ്ത നോട്ട്ബുക്ക് ലിങ്കുകൾ ലക്ഷ്യ പാതയ്ക്കായി ക്രമീകരിക്കേണ്ടതുണ്ടെങ്കിൽ.
3. അന്തിമ നോട്ട്ബുക്ക് JSON എഴുതുകയോ തിരികെ നൽകുകയോ ചെയ്യുക.

ചിത്രങ്ങൾക്കായി:

1. വിളിക്കുക `translate_image_content` ഉപയോഗിച്ച് `image_path`, `language_code`, കൂടാതെ ഐച്ഛികമായി `root_dir` അല്ലെങ്കിൽ `fast_mode`.
2. തിരികെ ലഭിച്ച `data_base64` വായിക്കുക, തുടർന്ന് `mime_type`.
3. നൽകിയിട്ടുണ്ടെങ്കിൽ `output_path` വിവർത്തനം ചെയ്ത ചിത്രവും ആ പാതയിൽ സംരക്ഷിക്കപ്പെടും.

ഉള്ളടക്ക ടൂളുകൾ പ്രോജക്റ്റ് കണ്ടെത്തൽ, മെറ്റാഡാറ്റ അപ്‌ഡേറ്റുകൾ, നിരാകരണ കുറിപ്പുകൾ, അല്ലെങ്കിൽ പാതകൾ സ്വയമേവ പുനരെഴുതൽ എന്നിവ നടത്തുന്നില്ല. Co-op Translator LLM പ്രൊവൈഡർ ക്രെഡൻഷ്യലുകളില്ലാതെ Markdown അല്ലെങ്കിൽ നോട്ട്ബുക്ക് ഭാഗങ്ങൾ ഹോസ്റ്റ് ഏജന്റ് വിവർത്തനം ചെയ്യണമെന്ന് ആഗ്രഹിക്കുന്നുവെങ്കിൽ, താഴെയുള്ള ഏജന്റ് സഹായത്തോടെയുള്ള പ്രവർത്തനരീതി ഉപയോഗിക്കുക.

### ഹോസ്റ്റ് ഏജന്റ് മോഡൽ ഉപയോഗിച്ച് വിവർത്തനം ചെയ്യുക

Co-op Translator-നായി LLM പ്രൊവൈഡർ കോൺഫിഗർ ചെയ്യുന്നതിനുപകരം, കോഡിംഗ് അസിസ്റ്റന്റ് പോലുള്ള MCP ഹോസ്റ്റ് ഏജന്റ് വിവർത്തനം ചെയ്ത വാചകം സൃഷ്ടിക്കണമെന്ന് ആഗ്രഹിക്കുമ്പോൾ ഏജന്റ് സഹായത്തോടെയുള്ള ടൂളുകൾ ഉപയോഗിക്കുക.

ചാറ്റ് അധിഷ്ഠിത MCP ക്ലയന്റിൽ, സാധാരണയായി ടൂൾ JSON സ്വയം എഴുതേണ്ടതില്ല. ഏജന്റിനോട് ഏജന്റ് സഹായത്തോടെയുള്ള പ്രവർത്തനരീതി ഉപയോഗിക്കാൻ ആവശ്യപ്പെടുക:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

നോട്ട്ബുക്കുകൾക്കായി ഇതേ രീതി ഉപയോഗിക്കുക:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

നിങ്ങളുടെ MCP ക്ലയന്റ് സെർവർ പ്രോംപ്റ്റുകളെ പിന്തുണയ്ക്കുന്നുവെങ്കിൽ, ഉപയോഗിക്കുക `agent_assisted_markdown_translation_prompt` അതുവഴി ക്ലയന്റിന് അതേ പ്രവർത്തന നിർദ്ദേശങ്ങൾ ലോഡ് ചെയ്യാം.

Markdown-നായി:

1. വിളിക്കുക `start_markdown_agent_translation` ഉപയോഗിച്ച് `document`, `language_code`, കൂടാതെ ഐച്ഛികമായി `source_path`.
2. തിരികെ ലഭിച്ച ഓരോ ഭാഗവും ഹോസ്റ്റ് ഏജന്റിൽ വിവർത്തനം ചെയ്യുക; അതിനായി ഭാഗത്തിന്റെ `prompt`.
3. വിളിക്കുക `finish_markdown_agent_translation` യഥാർത്ഥ `job` ഉം ഉപയോഗിച്ച് വിവർത്തനം ചെയ്ത ഭാഗങ്ങളും `chunk_id` ഉം നൽകുക `translated_text`.
4. ഉള്ളടക്കം വിവർത്തനം ചെയ്ത ലക്ഷ്യ പാതയിൽ എഴുതേണ്ടതുണ്ടെങ്കിൽ, വിളിക്കുക `rewrite_markdown_paths`.

നോട്ട്ബുക്കുകൾക്കായി:

1. വിളിക്കുക `start_notebook_agent_translation` നോട്ട്ബുക്ക് JSON-ഉം ഉപയോഗിച്ച് `language_code`.
2. തിരികെ ലഭിച്ച ഓരോ ഭാഗവും ഹോസ്റ്റ് ഏജന്റിൽ വിവർത്തനം ചെയ്യുക.
3. വിളിക്കുക `finish_notebook_agent_translation` യഥാർത്ഥ `job` ഉം വിവർത്തനം ചെയ്ത ഭാഗങ്ങളും ഉപയോഗിച്ച്.
4. വിളിക്കുക `rewrite_notebook_paths` വിവർത്തനം ചെയ്ത നോട്ട്ബുക്ക് ലിങ്കുകൾ ലക്ഷ്യ പാതയ്ക്കായി ക്രമീകരിക്കേണ്ടതുണ്ടെങ്കിൽ.

ഏജന്റ് സഹായത്തോടെയുള്ള ടൂളുകൾ Co-op Translator-ൽ നിന്ന് കോൺഫിഗർ ചെയ്ത LLM പ്രൊവൈഡറെ വിളിക്കുന്നില്ല. തിരികെ ലഭിച്ച ഭാഗങ്ങൾ വിവർത്തനം ചെയ്യേണ്ടത് ഹോസ്റ്റ് ഏജന്റാണ്. Markdown ഭാഗങ്ങളാക്കൽ, പ്ലേസ്‌ഹോൾഡറുകൾ സംരക്ഷിക്കൽ, frontmatter പുനർനിർമാണം, നോട്ട്ബുക്ക് സെൽ മാറ്റിസ്ഥാപിക്കൽ, വിവർത്തനാനന്തര നോർമലൈസേഷൻ എന്നിവ Co-op Translator കൈകാര്യം ചെയ്യുന്നു.

### മുഴുവൻ റീപോസിറ്ററിയും വിവർത്തനം ചെയ്യുക

ഉപയോഗിക്കുക `run_translation` ഉപയോക്താവിന് Co-op Translator ഇങ്ങനെ പ്രവർത്തിക്കണമെന്ന് ആഗ്രഹിക്കുമ്പോൾ `translate` CLI.

റീപോസിറ്ററി വിവർത്തനത്തിന്റെ സ്ഥിരസ്ഥിതി `dry_run=true` ആണ്; അതിനാൽ ഫയലുകളിൽ മാറ്റങ്ങൾ വരുത്തുന്നതിന് മുമ്പ് ഏജന്റിന് പരിധി പരിശോധിക്കാനാകും:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

ഇതിലെ `run_translation` ഫലത്തിൽ ഒരു `events` അറേ ഉൾപ്പെടുന്നു; അതിൽ പതിപ്പ് രേഖപ്പെടുത്തിയ
`co-op.translation.event.v1` പുരോഗതി ഇവന്റുകൾ ഉണ്ടാകും. MCP ക്ലയന്റുകൾ ഇങ്ങനെയുള്ള ഫീൽഡുകൾ ഉപയോഗിക്കണം:
പോലുള്ളവ `type`, `stage_key`, `completed`, `total`, കൂടാതെ `current_path` എന്നതിനുപകരം
പിടിച്ചെടുത്ത കൺസോൾ വാചകം പാഴ്സ് ചെയ്യണം. ഇവന്റുകൾ ഒരു NDJSON ഫയലിലും എഴുതാൻ നൽകുക `json_events_path` എന്നത്
.

എഴുതാൻ അനുവദിക്കുന്നതിന്, വിളിക്കുന്നയാൾ രണ്ടും സജ്ജമാക്കണം: `dry_run=false` കൂടാതെ `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` ഇതിനുള്ള අනුකൂලതാ അപരനാമമായി ലഭ്യമാക്കിയിരിക്കുന്നു: `run_translation`.

### വിവർത്തനം ചെയ്ത ഔട്ട്പുട്ട് പരിശോധിക്കുക

ഉപയോഗിക്കുക `run_review` LLM അല്ലെങ്കിൽ Vision ക്രെഡൻഷ്യലുകൾ ആവശ്യമില്ലാത്ത നിർണായക പരിശോധനകൾക്കായി:

!!! കുറിപ്പ് "ബീറ്റ"
    MCP ബീറ്റ `run_review` API ലഭ്യമാക്കുന്നു. വായിക്കാൻ മാത്രമുള്ള പരിശോധനാ പ്രവർത്തനരീതികൾക്ക് ഇത് സുരക്ഷിതമാണ്; എന്നാൽ പരിശോധനാ പരിശോധനകളും പ്രശ്നങ്ങളുടെ സ്കീമകളും മാറാം.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

ഫലത്തിൽ പിടിച്ചെടുത്ത വാചക ഔട്ട്പുട്ടും ലഭ്യമെങ്കിൽ ഘടനാപരമായ പരിശോധനാ സംഗ്രഹവും ഉൾപ്പെടുന്നു.

## സെർവർ കൈകൊണ്ട് പ്രവർത്തിപ്പിക്കൽ

ഡീബഗ്ഗിംഗിനോ ദീർഘനേരം പ്രവർത്തിക്കുന്ന സെർവറുകളെപ്പോലെ പ്രവർത്തിക്കുന്ന ട്രാൻസ്പോർട്ടുകൾക്കോ ആണ് പ്രധാനമായും കൈകൊണ്ടുള്ള പ്രവർത്തനം.

സ്ഥിരസ്ഥിതിയായ stdio സെർവർ ഡീബഗ് ചെയ്യുക:

```bash
co-op-translator-mcp
```

സോഴ്‌സ് ചെക്ക്ഔട്ടിൽ നിന്ന് പ്രവർത്തിപ്പിക്കുക:

```bash
python -m co_op_translator.mcp.server
```

ദീർഘനേരം പ്രവർത്തിക്കുന്ന HTTP അല്ലെങ്കിൽ SSE സെർവർ പ്രവർത്തിപ്പിക്കുക:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

പ്രാദേശിക എഡിറ്റർ, ഏജന്റ് സംയോജനങ്ങൾക്ക് ക്ലയന്റ് കൈകാര്യം ചെയ്യുന്ന `stdio` ഘട്ടം 2-ലെ കോൺഫിഗറേഷൻ തിരഞ്ഞെടുക്കുക.

## ടൂളുകൾ

| ടൂൾ | ഉദ്ദേശ്യം | ഫയലുകൾ എഴുതുന്നു |
| --- | --- | --- |
| `translate_markdown_content` | ഒരു Markdown സ്ട്രിംഗ് വിവർത്തനം ചെയ്യുക. | ഇല്ല |
| `translate_notebook_content` | നോട്ട്ബുക്ക് JSON-ലെ Markdown സെല്ലുകൾ വിവർത്തനം ചെയ്യുക. | ഇല്ല |
| `translate_image_content` | ഒരു ചിത്രത്തിലെ വാചകം വിവർത്തനം ചെയ്ത് base64 ചിത്ര ഡാറ്റ തിരികെ നൽകുക. | ഐച്ഛികം; മാത്രം `output_path` നൽകിയിട്ടുണ്ടെങ്കിൽ |
| `start_markdown_agent_translation` | Co-op Translator LLM ക്രെഡൻഷ്യലുകളില്ലാതെ ഹോസ്റ്റ് ഏജന്റ് വിവർത്തനം ചെയ്യുന്നതിനായി Markdown ഭാഗങ്ങൾ തയ്യാറാക്കുക. | ഇല്ല |
| `finish_markdown_agent_translation` | ഹോസ്റ്റ് ഏജന്റ് വിവർത്തനം ചെയ്ത ഭാഗങ്ങളിൽ നിന്ന് Markdown പുനർനിർമിക്കുക. | ഇല്ല |
| `start_notebook_agent_translation` | ഹോസ്റ്റ് ഏജന്റ് വിവർത്തനം ചെയ്യുന്നതിനായി നോട്ട്ബുക്കിലെ Markdown സെൽ ഭാഗങ്ങൾ തയ്യാറാക്കുക. | ഇല്ല |
| `finish_notebook_agent_translation` | ഹോസ്റ്റ് ഏജന്റ് വിവർത്തനം ചെയ്ത ഭാഗങ്ങളിൽ നിന്ന് നോട്ട്ബുക്ക് JSON പുനർനിർമിക്കുക. | ഇല്ല |
| `rewrite_markdown_paths` | വിവർത്തനം ചെയ്ത ലക്ഷ്യത്തിനായി Markdown ഉള്ളടക്കത്തിലെയും frontmatter-ലെയും പാതകൾ പുനരെഴുതുക. | ഇല്ല |
| `rewrite_notebook_paths` | നോട്ട്ബുക്ക് Markdown സെല്ലുകളിലെ പാതകൾ പുനരെഴുതുക. | ഇല്ല |
| `run_translation` | CLI പോലെ പ്രോജക്റ്റ് തലത്തിൽ വിവർത്തനം നടത്തുക. | അതെ, എപ്പോൾ `dry_run=false` കൂടാതെ `confirm_write=true` |
| `translate_project` | ഇതിനുള്ള അනුകൂലതാ അപരനാമം `run_translation`. | അതെ, എപ്പോൾ `dry_run=false` കൂടാതെ `confirm_write=true` |
| `run_review` | നിർണായക പരിശോധനകൾ നടത്തുക. | ഇല്ല |
| `get_configuration_status` | രഹസ്യങ്ങൾ വെളിപ്പെടുത്താതെ കോൺഫിഗർ ചെയ്ത LLM, Vision പ്രൊവൈഡറുകൾ റിപ്പോർട്ട് ചെയ്യുക. | ഇല്ല |
| `list_supported_languages` | പിന്തുണയ്ക്കുന്ന ലക്ഷ്യ ഭാഷാ കോഡുകൾ പട്ടികപ്പെടുത്തുക. | ഇല്ല |
| `get_api_overview` | ലഭ്യമായ MCP പ്രവർത്തനരീതികളും ടൂളുകളും വിവരിക്കുക. | ഇല്ല |

## വിഭവങ്ങൾ

| വിഭവ URI | ഉദ്ദേശ്യം |
| --- | --- |
| `co-op://api` | പ്രവർത്തനരീതികളുടെയും ടൂളുകളുടെയും JSON അവലോകനം. |
| `co-op://supported-languages` | പിന്തുണയ്ക്കുന്ന ഭാഷാ കോഡുകളുടെ JSON പട്ടിക. |
| `co-op://configuration` | രഹസ്യങ്ങളില്ലാത്ത പ്രൊവൈഡർ ലഭ്യതാ JSON സംഗ്രഹം. |

## പ്രോംപ്റ്റുകൾ

| പ്രോംപ്റ്റ് | ഉദ്ദേശ്യം |
| --- | --- |
| `translate_markdown_document_prompt` | ഉള്ളടക്ക വിവർത്തനവും ഐച്ഛിക പാത പുനരെഴുത്തും നടത്താൻ MCP ക്ലയന്റിനെ നയിക്കുക. |
| `agent_assisted_markdown_translation_prompt` | Co-op Translator LLM പ്രൊവൈഡർ ക്രെഡൻഷ്യലുകളില്ലാതെ ഹോസ്റ്റ് ഏജന്റ് Markdown വിവർത്തനം നടത്താൻ MCP ക്ലയന്റിനെ നയിക്കുക. |
| `translate_repository_prompt` | ആദ്യം ഡ്രൈ-റൺ നടത്തി റീപോസിറ്ററി വിവർത്തനം ചെയ്യാൻ MCP ക്ലയന്റിനെ നയിക്കുക. |

## പകർത്തി ഒട്ടിക്കാവുന്ന ഉദാഹരണങ്ങൾ

Markdown ഉള്ളടക്കം വിവർത്തനം ചെയ്യുക:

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

വിവർത്തനം ചെയ്ത Markdown ലിങ്കുകൾ പുനരെഴുതുക:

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

ഹോസ്റ്റ് ഏജന്റ് മോഡൽ ഉപയോഗിച്ച് Markdown വിവർത്തനം ചെയ്യുക:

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

ഹോസ്റ്റ് ഏജന്റ് തിരികെ ലഭിച്ച ഓരോ ഭാഗവും വിവർത്തനം ചെയ്ത ശേഷം, പൂർണ്ണമായ `job` വസ്തു ഉപയോഗിച്ച് ജോലി പൂർത്തിയാക്കുക; ഇത് തിരികെ നൽകുന്നത് `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

റീപോസിറ്ററി വിവർത്തനം പ്രിവ്യൂ ചെയ്യുക:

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

## പ്രശ്നപരിഹാരം

| പ്രശ്നം | എന്ത് ചെയ്യണം |
| --- | --- |
| MCP ക്ലയന്റിന് കണ്ടെത്താനാകുന്നില്ല `co-op-translator-mcp`. | Python എക്സിക്യൂട്ടബിളിന്റെ സമ്പൂർണ്ണ പാത ഉപയോഗിക്കുക; കൂടാതെ `["-m", "co_op_translator.mcp.server"]` സോഴ്‌സ് ചെക്ക്ഔട്ട് കോൺഫിഗറേഷൻ ഉപയോഗിക്കുക. |
| സെർവർ പട്ടികയിൽ കാണുന്നുണ്ടെങ്കിലും വിവർത്തനം പരാജയപ്പെടുന്നു. | വിളിക്കുക `get_configuration_status` LLM പ്രൊവൈഡർ ലഭ്യമാണെന്ന് ഉറപ്പാക്കുക. |
| പ്രൊവൈഡർ ക്രെഡൻഷ്യലുകളില്ലാതെ Markdown അല്ലെങ്കിൽ നോട്ട്ബുക്ക് വിവർത്തനം ചെയ്യണം. | ഉപയോഗിക്കുക `start_markdown_agent_translation` / `finish_markdown_agent_translation` അല്ലെങ്കിൽ നോട്ട്ബുക്കിനുള്ള തത്തുല്യമായ ടൂളുകൾ; അങ്ങനെ ഹോസ്റ്റ് ഏജന്റ് ഭാഗങ്ങൾ വിവർത്തനം ചെയ്യും. |
| ചിത്ര വിവർത്തനം പരാജയപ്പെടുന്നു. | തിരഞ്ഞെടുത്ത ഇമേജ് പ്രൊവൈഡറിന്റെ ക്രെഡൻഷ്യലുകൾ പരിശോധിച്ച് വിളിക്കുക `get_configuration_status`. |
| റീപോസിറ്ററി വിവർത്തനം ഫയലുകൾ എഴുതുന്നില്ല. | സജ്ജമാക്കുക `dry_run=false` കൂടാതെ `confirm_write=true` ഉപയോക്താവിന്റെ വ്യക്തമായ അംഗീകാരത്തിന് ശേഷം മാത്രം. |
| ക്ലയന്റ് കോൺഫിഗറേഷനിലെ മാറ്റങ്ങൾ പ്രാബല്യത്തിൽ വരുന്നില്ല. | MCP ക്ലയന്റ് പുനരാരംഭിക്കുകയോ റീലോഡ് ചെയ്യുകയോ ചെയ്യുക. |

## സുരക്ഷാ കുറിപ്പുകൾ

- MCP ടൂൾ കോളുകൾ ഹോസ്റ്റ് ആപ്ലിക്കേഷനാണ് മോഡലിന്റെ നിയന്ത്രണത്തിൽ നടത്തുന്നത്; അതിനാൽ റീപോസിറ്ററി വിവർത്തനം സ്ഥിരസ്ഥിതിയായി ഡ്രൈ-റൺ ആയിരിക്കും.
- മുഴുവൻ റിപ്പോസിറ്ററിയും വിവർത്തനം ചെയ്യുന്നത് നിരവധി ഫയലുകൾ സൃഷ്ടിക്കാനോ അപ്‌ഡേറ്റ് ചെയ്യാനോ നീക്കം ചെയ്യാനോ ഇടയാക്കാം. സജ്ജീകരിക്കുന്നതിന് മുമ്പ് ഉപയോക്താവിന്റെ വ്യക്തമായ അനുമതി ആവശ്യപ്പെടുക `confirm_write=true`.
- കോൺഫിഗറേഷൻ നില ഉപകരണം API keys, endpoints അല്ലെങ്കിൽ മറ്റ് രഹസ്യ മൂല്യങ്ങൾ ഒരിക്കലും തിരികെ നൽകില്ല.
- ഇമേജ് വിവർത്തനം base64 ഇമേജ് ഡാറ്റ തിരികെ നൽകുന്നു. വലിയ ഇമേജുകൾ വലിയ ടൂൾ പ്രതികരണങ്ങൾക്ക് കാരണമാകാം.
- ഏജന്റ് സഹായത്തോടെയുള്ള ടൂളുകൾ സോഴ്‌സ് ഭാഗങ്ങളും പ്രോംപ്റ്റുകളും MCP ഹോസ്റ്റിലേക്ക് അയയ്ക്കുന്നു. ആ ഹോസ്റ്റ് ഏജന്റ് മോഡലിലേക്ക് അയയ്ക്കുന്നതിൽ ഉപയോക്താവിന് സമ്മതമുള്ള ഉള്ളടക്കത്തിൽ മാത്രമേ അവ ഉപയോഗിക്കാവൂ.
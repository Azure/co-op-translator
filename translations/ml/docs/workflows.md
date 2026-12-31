# നിങ്ങളുടെ വർക്ക്‌ഫ്ലോ തിരഞ്ഞെടുക്കുക

Co-op Translator മൂന്ന് രീതികളിൽ ഉപയോഗിക്കാം: CLI, Python API, MCP server. ഇവയ്ക്ക് ഒരേ വിവർത്തനശേഷികളാണുള്ളത്, എന്നാൽ ഓരോന്നും വ്യത്യസ്ത വർക്ക്‌ഫ്ലോകൾക്കാണ് അനുയോജ്യം.

എവിടെ നിന്ന് തുടങ്ങണമെന്ന് തീരുമാനിക്കുമ്പോൾ ഈ പേജ് ഉപയോഗിക്കുക.

**വിവർത്തനങ്ങൾ കൈകൊണ്ട് എഡിറ്റ് ചെയ്യുന്നുവെങ്കിൽ:** സ്ഥിരസ്ഥിതിയായ CLI, Actions വർക്ക്‌ഫ്ലോകൾ മാറ്റം വരുത്തിയ സോഴ്‌സ് ഫയലുകൾ മുഴുവനായി വീണ്ടും വിവർത്തനം ചെയ്യുന്നതിനാൽ, ആ ഫയലുകളിലെ നിങ്ങളുടെ വാചകരീതി മായ്ച്ചുകളയപ്പെടാം. ഒരു അപ്‌ഡേറ്റ് സ്വീകരിക്കുന്നതിന് മുമ്പ് diff പരിശോധിക്കുക. സ്വീകരിച്ച എഡിറ്റുകൾ Markdown ബ്ലോക്ക് തലത്തിൽ നിലനിർത്താൻ, ഐച്ഛികമായ [Python API വിവർത്തന നില ദാതാവ്](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## വേഗത്തിലുള്ള തീരുമാനം

| നിങ്ങൾക്ക് വേണ്ടത്... | ഉപയോഗിക്കുക | ഇവിടെ തുടങ്ങുക |
| --- | --- | --- |
| ടെർമിനലിൽ നിന്ന് ഒരു റിപ്പോസിറ്ററി വിവർത്തനം ചെയ്യുകയോ അവലോകനം ചെയ്യുകയോ ചെയ്യുക | CLI | [CLI റഫറൻസ്](cli.md) |
| Python script, service, notebook, അല്ലെങ്കിൽ CI job-ലേക്ക് വിവർത്തനം ചേർക്കുക | Python API | [Python API](api.md) |
| ഒരു AI agent-നെ റിപ്പോസിറ്ററി ഡോക്യുമെന്റേഷൻ വിവർത്തനം ചെയ്യാനോ സമന്വയിപ്പിക്കാനോ അനുവദിക്കുക | Agent skill | [AI agent വർക്ക്‌ഫ്ലോ](agents.md) |
| ഒരു editor-നെയോ MCP-യുമായി പൊരുത്തപ്പെടുന്ന client-നെയോ വിവർത്തന ഉപകരണങ്ങൾ വിളിക്കാൻ അനുവദിക്കുക | MCP Server | [MCP Server](mcp.md) |
| നിങ്ങളുടെ ആപ്പ് ഇതിനകം ലോഡ് ചെയ്തിട്ടുള്ള ഒരു Markdown ഡോക്യുമെന്റ്, notebook, അല്ലെങ്കിൽ ചിത്രം വിവർത്തനം ചെയ്യുക | Python API അല്ലെങ്കിൽ MCP Server | [Python API](api.md) അല്ലെങ്കിൽ [MCP Server](mcp.md) |
| സാധാരണ ഔട്ട്‌പുട്ട് ഫോൾഡറുകളും മെറ്റാഡാറ്റയും ഉപയോഗിച്ച് ഒരു മുഴുവൻ റിപ്പോസിറ്ററി വിവർത്തനം ചെയ്യുക | CLI അല്ലെങ്കിൽ `run_translation` | [CLI റഫറൻസ്](cli.md) അല്ലെങ്കിൽ [Python API](api.md) |

## ഇനിപ്പറയുന്ന സാഹചര്യങ്ങളിൽ CLI ഉപയോഗിക്കുക

ഒരു വ്യക്തിയോ CI job-ഓ shell-ൽ നിന്ന് റിപ്പോസിറ്ററി വിവർത്തനം നിയന്ത്രിക്കുമ്പോൾ CLI തിരഞ്ഞെടുക്കുക.

പ്രോജക്റ്റ് ഫയലുകൾ കണ്ടെത്താനും വിവർത്തനം ചെയ്ത ഔട്ട്‌പുട്ടുകൾ സൃഷ്ടിക്കാനും പ്രോജക്റ്റ് ഘടന നിലനിർത്താനും മെറ്റാഡാറ്റ അപ്‌ഡേറ്റ് ചെയ്യാനും അവലോകന കമാൻഡുകൾ പ്രവർത്തിപ്പിക്കാനും Co-op Translator-നെ അനുവദിക്കണമെങ്കിൽ CLI ആണ് ഏറ്റവും നേരിട്ടുള്ള മാർഗം.

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

ഈ ഉദാഹരണം Markdown-ഉം notebooks-ഉം വിവർത്തനം ചെയ്യുന്നു. ചേർക്കുക `-img` കോൺഫിഗർ ചെയ്തതിനുശേഷം മാത്രം [ഒരു ഇമേജ് പ്രൊവൈഡർ](configuration.md#azure-ai-vision). Markdown മാത്രം ഉൾപ്പെടുന്ന ആദ്യ റൺ നടത്താൻ, പിന്തുടരുക [നിങ്ങളുടെ ആദ്യ വിവർത്തനം](first-translation.md).

ഏറ്റവും അനുയോജ്യം:

- നിങ്ങൾ ടെർമിനലിൽ നിന്ന് ഒരു റിപ്പോസിറ്ററി വിവർത്തനം ചെയ്യുന്നു.
- CI അല്ലെങ്കിൽ release വർക്ക്‌ഫ്ലോകൾക്കായി ആവർത്തിച്ച് ഉപയോഗിക്കാവുന്ന ഒരു കമാൻഡ് വേണം.
- പ്രോജക്റ്റ് കണ്ടെത്തൽ, ഔട്ട്‌പുട്ട് പാതകൾ, മെറ്റാഡാറ്റ, ക്ലീൻഅപ്പ്, അവലോകനം എന്നിവ അന്തർനിർമ്മിതമായി വേണം.
- Python കോഡ് എഴുതുന്നതിനേക്കാൾ കമാൻഡ് ഇന്റർഫേസാണ് നിങ്ങൾക്ക് ഇഷ്ടം.

## ഇനിപ്പറയുന്ന സാഹചര്യങ്ങളിൽ Python API ഉപയോഗിക്കുക

നിങ്ങളുടെ സ്വന്തം കോഡ് വർക്ക്‌ഫ്ലോ നിയന്ത്രിക്കണമെങ്കിൽ Python API തിരഞ്ഞെടുക്കുക.

ആപ്ലിക്കേഷനുകൾ, ഓട്ടോമേഷൻ സ്ക്രിപ്റ്റുകൾ, notebooks, services, ഇഷ്ടാനുസൃത pipelines എന്നിവയ്ക്ക് API പ്രയോജനകരമാണ്. ഓരോ ഫയലിനും താഴ്ന്നതലത്തിലുള്ള ഉള്ളടക്ക വിവർത്തന API-കൾ വിളിക്കാനോ, CLI ഉപയോഗിക്കുന്ന അതേ റിപ്പോസിറ്ററി-തല orchestration പ്രവർത്തിപ്പിക്കാനോ ഇത് നിങ്ങളെ അനുവദിക്കുന്നു.

ഒരു Markdown ഡോക്യുമെന്റ് വിവർത്തനം ചെയ്ത് അത് എവിടെ സംരക്ഷിക്കണമെന്ന് തീരുമാനിക്കുക:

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

Python-ൽ നിന്ന് ഒരു റിപ്പോസിറ്ററി വിവർത്തനം നടത്തുക:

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

ഏറ്റവും അനുയോജ്യം:

- നിങ്ങളുടെ ആപ്പ് ഇതിനകം ഫയലുകൾ, buffers, notebooks, അല്ലെങ്കിൽ ഇമേജ് ബൈറ്റുകൾ വായിക്കുന്നു.
- ഇഷ്ടാനുസൃത പരിശോധന, സംഭരണം, ലോഗിംഗ്, വീണ്ടും ശ്രമിക്കൽ, അല്ലെങ്കിൽ അംഗീകാര നടപടിക്രമങ്ങൾ ആവശ്യമാണ്.
- ഒരു മുഴുവൻ റിപ്പോസിറ്ററി പ്രോസസ്സ് ചെയ്യാതെ ഒറ്റ ഡോക്യുമെന്റ്, notebook, അല്ലെങ്കിൽ ചിത്രം വിവർത്തനം ചെയ്യണം.
- റിപ്പോസിറ്ററി വിവർത്തനം വേണം, പക്ഷേ shell കമാൻഡിന് പകരം Python ഓട്ടോമേഷനിൽ നിന്ന്.

## ഇനിപ്പറയുന്ന സാഹചര്യങ്ങളിൽ MCP Server ഉപയോഗിക്കുക

ഒരു agent, editor, അല്ലെങ്കിൽ MCP-യുമായി പൊരുത്തപ്പെടുന്ന client Co-op Translator ഉപകരണങ്ങൾ വിളിക്കണമെങ്കിൽ MCP server തിരഞ്ഞെടുക്കുക.

സാധാരണ പ്രാദേശിക സജ്ജീകരണത്തിൽ, ഉപയോക്താവ് server സ്വമേധയാ പ്രവർത്തിപ്പിച്ചുകൊണ്ടിരിക്കേണ്ടതില്ല. MCP client ആരംഭിക്കുന്നത് `co-op-translator-mcp` ഉപകരണങ്ങൾ ആവശ്യമായി വരുമ്പോഴാണ് `stdio` .

ഒരു agent കൈകാര്യം ചെയ്യാവുന്ന ഉപയോക്തൃ അഭ്യർത്ഥനകളുടെ ഉദാഹരണങ്ങൾ:

- "ഈ Markdown ഫയൽ കൊറിയൻ ഭാഷയിലേക്ക് വിവർത്തനം ചെയ്ത് ലിങ്കുകൾ ശരിയായി നിലനിർത്തുക."
- "വിവർത്തനം ചെയ്ത ഭാഗങ്ങൾക്കായി നിങ്ങളുടെ സ്വന്തം മോഡൽ ഉപയോഗിച്ച്, agent സഹായത്തോടെയുള്ള MCP വർക്ക്‌ഫ്ലോ വഴി ഈ Markdown ഫയൽ കൊറിയൻ ഭാഷയിലേക്ക് വിവർത്തനം ചെയ്യുക."
- "ഈ notebook കൊറിയൻ ഭാഷയിലേക്ക് വിവർത്തനം ചെയ്യുക, കോഡ് സെല്ലുകൾ നിലനിർത്തുക, notebook പുനർനിർമ്മിക്കാൻ Co-op Translator MCP ഉപയോഗിക്കുക."
- "ഈ ചിത്രത്തിലെ വാചകം ജാപ്പനീസ് ഭാഷയിലേക്ക് വിവർത്തനം ചെയ്ത് ഫലം സംരക്ഷിക്കുക."
- "ഒരു റിപ്പോസിറ്ററി വിവർത്തനം സ്പാനിഷിലേക്ക് dry-run ചെയ്ത് എന്തൊക്കെ മാറുമെന്ന് എന്നോട് പറയുക."
- "കൊറിയൻ വിവർത്തന ഔട്ട്‌പുട്ട് ഏറ്റവും പുതിയതാണോ എന്ന് പരിശോധിക്കുക."

Markdown-നും notebooks-നും MCP രണ്ട് രീതികളിൽ പ്രവർത്തിക്കാം:

| രീതി | എപ്പോൾ ഉപയോഗിക്കണം | പ്രധാന ഉപകരണങ്ങൾ |
| --- | --- | --- |
| Agent സഹായത്തോടെയുള്ളത് | Co-op Translator LLM പ്രൊവൈഡർ ക്രെഡൻഷ്യലുകൾ ഇല്ലാതെ, MCP host agent സ്വന്തം മോഡൽ ഉപയോഗിച്ച് ഭാഗങ്ങൾ വിവർത്തനം ചെയ്യണം. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| പ്രൊവൈഡർ-അധിഷ്ഠിതം | Co-op Translator Azure OpenAI, OpenAI, അല്ലെങ്കിൽ Anthropic-നെ നേരിട്ട് വിളിക്കണം. | `translate_markdown_content`, `translate_notebook_content` |

MCP പ്രൊവൈഡർ-അധിഷ്ഠിത Markdown tool call രൂപം:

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

MCP ഇമേജ് tool call രൂപം:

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

MCP വഴി റിപ്പോസിറ്ററി വിവർത്തനം സ്ഥിരസ്ഥിതിയായി dry-run ആണ്:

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

ഏറ്റവും അനുയോജ്യം:

- ഒരു agent-ലോ editor-ലോ സ്വാഭാവിക ഭാഷയിലുള്ള വിവർത്തന വർക്ക്‌ഫ്ലോകൾ വേണം.
- തയ്യാറാക്കിയ ഭാഗങ്ങൾ host agent മോഡൽ വിവർത്തനം ചെയ്യുന്ന Markdown അല്ലെങ്കിൽ notebook വിവർത്തനം വേണം.
- ഒരു മുഴുവൻ റിപ്പോസിറ്ററിക്ക് പകരം തിരഞ്ഞെടുത്ത ഉള്ളടക്കം agent വിവർത്തനം ചെയ്യണം.
- റിപ്പോസിറ്ററി മുഴുവനായുള്ള എഴുത്തുകൾക്ക് മുമ്പ് അംഗീകാര ഘട്ടം വേണം.
- Markdown, notebook, ഇമേജ്, അവലോകനം, പാത പുനരെഴുത്ത് ഉപകരണങ്ങൾ ലഭ്യമാക്കുന്ന ഒരൊറ്റ ഇന്റർഫേസ് വേണം.

## ഇവ എങ്ങനെ ഒത്തുചേരുന്നു

റിപ്പോസിറ്ററികൾ വിവർത്തനം ചെയ്യുന്ന മനുഷ്യർക്ക് CLI ആണ് ഏറ്റവും നല്ല സ്ഥിരസ്ഥിതി തിരഞ്ഞെടുപ്പ്. നിങ്ങളുടെ കോഡ് വർക്ക്‌ഫ്ലോ നിയന്ത്രിക്കുമ്പോൾ Python API ആണ് ഏറ്റവും അനുയോജ്യം. ഒരു agent അല്ലെങ്കിൽ editor വർക്ക്‌ഫ്ലോ നിയന്ത്രിക്കുമ്പോൾ MCP server ആണ് ഏറ്റവും അനുയോജ്യം.

മൂന്ന് വഴികളും ഒരേ പൊതു Co-op Translator API ഉപയോഗിക്കുന്നു. അതിനാൽ CLI-യിൽ തുടങ്ങി, പിന്നീട് Python ഉപയോഗിച്ച് ഓട്ടോമേറ്റ് ചെയ്യുകയും, agent നിയന്ത്രിത വർക്ക്‌ഫ്ലോകൾ ആവശ്യമുള്ളപ്പോൾ അതേ കഴിവുകൾ MCP clients-ന് ലഭ്യമാക്കുകയും ചെയ്യാം.
# ക്രമീകരണം

Co-op Translator-ന് ഒരു ഭാഷാ മോഡൽ ദാതാവ് ആവശ്യമാണ്. ചിത്ര വിവർത്തനത്തിന് ഒരു [ചിത്ര ദാതാവും](#azure-ai-vision).

ക്രമീകരണം പരിസ്ഥിതി വേരിയബിളുകളിൽ നിന്നാണ് വായിക്കുന്നത്. പ്രാദേശിക പ്രോജക്റ്റുകൾക്കായി, അവയെ പ്രോജക്റ്റിന്റെ റൂട്ട് ഡയറക്ടറിയിലെ ഒരു `.env` ഫയലിൽ ഇടുക.

Azure റിസോഴ്‌സ് സജ്ജീകരണത്തിന്, കാണുക [Azure AI സജ്ജീകരണം](azure-ai-setup.md).

## പ്രാദേശിക റൺടൈം സജ്ജീകരണം

CLI പ്രാദേശികമായി പ്രവർത്തിപ്പിക്കുന്നതിന് മുമ്പ് ഒരു വെർച്വൽ എൻവയോൺമെന്റ് ഉപയോഗിക്കുക. Co-op Translator Python 3.11 മുതൽ 3.14 വരെയുള്ള പതിപ്പുകളെ പിന്തുണയ്ക്കുന്നു.

സാധാരണ CLI ഉപയോഗത്തിനായി, പ്രസിദ്ധീകരിച്ച പാക്കേജ് ഒരു വെർച്വൽ എൻവയോൺമെന്റിൽ ഇൻസ്റ്റാൾ ചെയ്യുക:

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install co-op-translator
translate --help
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install co-op-translator
translate --help
```

### റിപ്പോസിറ്ററി വികസനം

റിപ്പോസിറ്ററി വികസനത്തിനായി, പകരം പ്രോജക്റ്റിന്റെ റൂട്ട് ഡയറക്ടറിയിൽ നിന്ന് ഡിപെൻഡൻസികൾ ഇൻസ്റ്റാൾ ചെയ്യുക:

```bash
poetry install
poetry run translate --help
```

CLI ലഭ്യമായ ശേഷം, ഇതിൽ ഒരു ഭാഷാ മോഡൽ ദാതാവിനെ ക്രമീകരിക്കുക `.env`.

## ദാതാവിന്റെ തിരഞ്ഞെടുപ്പ്

ഉപകരണം ദാതാക്കളെ ഈ ക്രമത്തിൽ സ്വയം കണ്ടെത്തുന്നു:

1. Azure OpenAI
2. OpenAI
3. Anthropic

വിവർത്തനത്തിന് ദാതാവിന്റെ ക്രെഡൻഷ്യലുകൾ ആവശ്യമാണ്; എന്നാൽ ഇതുപോലുള്ള പ്രിവ്യൂകൾക്ക് `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`, കൂടാതെ `run_review` എന്നിവ നിർണിത പരിപാലന പ്രവർത്തനങ്ങളാണ്; അവയ്ക്ക് ദാതാവിന്റെ ക്രെഡൻഷ്യലുകൾ ആവശ്യമില്ല.

## മോഡൽ ക്ലയന്റ് ബാക്ക്‌എൻഡ്

Co-op Translator 0.22.0 മുതൽ, Azure OpenAI, OpenAI, Anthropic എന്നിവ ഡിഫോൾട്ടായി Microsoft Agent Framework ഉപയോഗിക്കുന്നു. സാധാരണ ഉപയോഗത്തിന് ബാക്ക്‌എൻഡ് ക്രമീകരണം ആവശ്യമില്ല.

അനുയോജ്യതയ്ക്കായി Semantic Kernel താൽക്കാലികമായി ലഭ്യമാണ്. അത് വ്യക്തമായി തിരഞ്ഞെടുക്കാൻ, ഇത് സജ്ജമാക്കുക:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Semantic Kernel ഉപയോഗിക്കുമ്പോൾ ഒഴിവാക്കൽ മുന്നറിയിപ്പ് ലഭിക്കും. അനുയോജ്യതാ പരിശോധനകളുടെയും ഉപയോക്തൃ പ്രതികരണങ്ങളുടെയും ഫലത്തിന് വിധേയമായി, 0.23.0-ൽ Semantic Kernel-നെ ഐച്ഛിക ഡിപെൻഡൻസിയാക്കി മാറ്റാനും 0.24.0-ൽ ഇന്റഗ്രേഷൻ നീക്കം ചെയ്യാനുമാണ് പാക്കേജിന്റെ പദ്ധതി. Anthropic-ന് `agent-framework`ആവശ്യമാണ്; `semantic-kernel` Anthropic-നൊപ്പം വ്യക്തമായി തിരഞ്ഞെടുക്കുന്നത് ക്രമീകരണ പിശകുണ്ടാക്കും. അസാധുവായ മൂല്യങ്ങൾ, നിശ്ശബ്ദമായി മറ്റൊരു ക്രമീകരണത്തിലേക്ക് മാറുന്നതിനുപകരം, ദാതാവിനെ ആശ്രയിക്കുന്ന ട്രാൻസ്‌ലേറ്റർ ആരംഭിക്കുമ്പോൾ തന്നെ പരാജയപ്പെടും. നടപ്പാക്കലിന്റെ പുരോഗതി പിന്തുടരുകയും തടസ്സങ്ങൾ റിപ്പോർട്ട് ചെയ്യുകയും ചെയ്യുക [GitHub പ്രശ്നത്തിൽ #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

നിങ്ങളുടെ മോഡൽ Azure AI Foundry-ലോ Azure OpenAI Service-ലോ വിന്യസിച്ചിട്ടുണ്ടെങ്കിൽ Azure OpenAI ഉപയോഗിക്കുക.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

വിവർത്തനം ആരംഭിക്കുന്നതിന് മുമ്പ് കണക്റ്റിവിറ്റി പരിശോധന എൻഡ്‌പോയിന്റ്, API കീ, API പതിപ്പ്, ഡിപ്ലോയ്‌മെന്റ് പേര് എന്നിവ ഉപയോഗിക്കുന്നു.

## OpenAI

OpenAI API നേരിട്ട് വിളിക്കുമ്പോൾ OpenAI ഉപയോഗിക്കുക.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` API കോളുകൾക്കായി ട്രാൻസ്‌ലേറ്ററിന് വ്യക്തമായ ചാറ്റ് മോഡൽ ആവശ്യമുള്ളതിനാൽ ഇത് നിർബന്ധമാണ്.

ഡിഫോൾട്ട് സജ്ജീകരണത്തിനായി `OPENAI_ORG_ID` യും `OPENAI_BASE_URL` സജ്ജീകരിക്കാതെ വിടുക. നിങ്ങളുടെ അക്കൗണ്ടിന് ആവശ്യമാണെങ്കിൽ മാത്രം ഒരു ഓർഗനൈസേഷൻ ഐഡി ചേർക്കുക; കസ്റ്റം എൻഡ്‌പോയിന്റ് ഉപയോഗിക്കുമ്പോൾ മാത്രം ബേസ് URL ചേർക്കുക. ഐച്ഛിക ക്രമീകരണങ്ങൾക്കായി പ്ലേസ്‌ഹോൾഡർ മൂല്യങ്ങൾ പകർത്തരുത്.

## Anthropic Claude

Claude API നേരിട്ട് വിളിക്കുമ്പോൾ Anthropic ഉപയോഗിക്കുക. ഒരു [Anthropic API കീ](https://platform.claude.com/docs/en/get-started) സൃഷ്ടിച്ച് പിന്തുണയ്ക്കുന്ന ഒരു [Claude മോഡൽ ഐഡി](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` യും `ANTHROPIC_MODEL` യും ആവശ്യമാണ്. ഇത് സജ്ജീകരിക്കേണ്ടതില്ല `CO_OP_TRANSLATOR_MODEL_CLIENT`; Agent Framework ആണ് ഡിഫോൾട്ട് ബാക്ക്‌എൻഡ്.

Anthropic API-ക്കായി `ANTHROPIC_BASE_URL` സജ്ജീകരിക്കാതെ വിടുക. കസ്റ്റം എൻഡ്‌പോയിന്റ് ഉപയോഗിക്കുമ്പോൾ മാത്രം ഇത് സജ്ജമാക്കുക.

`ANTHROPIC_MAX_TOKENS` യുടെ ഡിഫോൾട്ട് മൂല്യം `8192`ആണ്; ഇത് Meitei Mayek പോലുള്ള ടോക്കൺ സാന്ദ്രമായ സ്ക്രിപ്റ്റുകൾക്ക് ഇടം നൽകുന്നു. നിങ്ങളുടെ മോഡലോ Anthropic-അനുയോജ്യമായ എൻഡ്‌പോയിന്റോ അതിലും കുറവ് ഔട്ട്‌പുട്ട് പരിമിതപ്പെടുത്തുന്നുവെങ്കിൽ, ഈ മൂല്യം കുറയ്ക്കുക.

## Azure AI Vision

ചിത്ര വിവർത്തനത്തിന്റെ ഡിഫോൾട്ട് [Azure OpenAI-യിലെ GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)ആണ്. ഇത് Terra ചാറ്റ് ഡിപ്ലോയ്‌മെന്റാണ് ഉപയോഗിക്കുന്നത്; അല്ലെങ്കിൽ, വേറൊരു ടെക്സ്റ്റ് മോഡലിനായി, പേരിട്ടിരിക്കുന്ന ഡിപ്ലോയ്‌മെന്റാണ് ഉപയോഗിക്കുന്നത് `gpt-6.1-terra`സജ്ജമാക്കുക `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` കസ്റ്റം ഡിപ്ലോയ്‌മെന്റിനായി. വേർതിരിച്ച OCR കീകൾ ഡിഫോൾട്ടിനെ മാറ്റില്ല.

വേർതിരിച്ച OCR-നായി, നിലവിലുള്ള ടെക്സ്റ്റ് ദാതാവിനൊപ്പം Document Intelligence Read ക്രമീകരിക്കുക (Azure OpenAI, OpenAI അല്ലെങ്കിൽ Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

പഴയ ദാതാവിന് ഇത് ആവശ്യമാണ് `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. Microsoft Image Analysis 4.0-ന്റെ സേവനം അവസാനിപ്പിക്കുന്നത് **2028 സെപ്റ്റംബർ 25-ന്**. [മൈഗ്രേഷൻ ഘട്ടങ്ങൾ പരിശോധിക്കുക](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

ചിത്ര വിവർത്തനം തിരഞ്ഞെടുക്കുമ്പോൾ `-img`, `images=True`, അല്ലെങ്കിൽ ഉള്ളടക്ക-തരം ഫിൽട്ടർ ഇല്ലാത്തപ്പോൾ, വിവർത്തനം ആരംഭിക്കുന്നതിന് മുമ്പ് ഉപകരണം Vision ക്രമീകരണം സാധൂകരിക്കുന്നു.

## ഒന്നിലധികം ക്രെഡൻഷ്യൽ സെറ്റുകൾ

വേരിയബിളുകൾക്ക് ഒരേ സൂചികയുടെ പ്രത്യയം ചേർത്ത് ഒന്നിലധികം ക്രെഡൻഷ്യൽ സെറ്റുകൾ ഉപയോഗിക്കാൻ ക്രമീകരണ പാളി പിന്തുണയ്ക്കുന്നു:

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"

AZURE_OPENAI_API_KEY_2="..."
AZURE_OPENAI_ENDPOINT_2="https://<resource-2>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_2="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_2="<deployment-2>"
AZURE_OPENAI_API_VERSION_2="2024-12-01-preview"
```

ഓരോ സെറ്റും പൂർണ്ണമായിരിക്കണം. വിവർത്തനം തുടരുന്നതിന് മുമ്പ് ഹെൽത്ത് ചെക്ക് പ്രവർത്തിക്കുന്ന ഒരു സെറ്റ് തിരഞ്ഞെടുക്കുന്നു.

OpenAI, Anthropic എന്നിവയും ഇതേ പ്രത്യയ രീതി പിന്തുണയ്ക്കുന്നു. ഒരു ക്രെഡൻഷ്യൽ സെറ്റിലെ എല്ലാ വേരിയബിളുകൾക്കും ഒരേ പ്രത്യയം നൽകുക; ഇതുപോലുള്ള ഐച്ഛിക മൂല്യങ്ങൾക്കും `OPENAI_BASE_URL_1` അല്ലെങ്കിൽ `ANTHROPIC_BASE_URL_1`.

## കമാൻഡ് ആവശ്യകതകൾ

| കമാൻഡ് അല്ലെങ്കിൽ API | LLM ആവശ്യമാണ് | Vision ആവശ്യമാണ് | കുറിപ്പുകൾ |
| --- | --- | --- | --- |
| `translate -md` | അതെ | ഇല്ല | Markdown മാത്രം വിവർത്തനം ചെയ്യുന്നു. |
| `translate -nb` | അതെ | ഇല്ല | നോട്ട്ബുക്കുകൾ മാത്രം വിവർത്തനം ചെയ്യുന്നു. |
| `translate -img` | അതെ | അതെ | ചിത്രങ്ങൾ മാത്രം വിവർത്തനം ചെയ്യുന്നു. |
| `translate` ടൈപ്പ് ഫ്ലാഗുകളൊന്നുമില്ലാതെ | അതെ | അതെ | ഡിഫോൾട്ട് മോഡിൽ Markdown, നോട്ട്ബുക്കുകൾ, ചിത്രങ്ങൾ എന്നിവ ഉൾപ്പെടുന്നു. |
| `evaluate` | അതെ | ഇല്ല | ഇത് തിരഞ്ഞെടുത്തിട്ടില്ലെങ്കിൽ LLM മൂല്യനിർണയം ഉപയോഗിക്കുന്നു `--fast` തിരഞ്ഞെടുത്തിരിക്കുന്നു. |
| `migrate-links` | ഇല്ല | ഇല്ല | ദാതാവിനെ വിളിക്കാതെ പ്രാദേശിക ലിങ്ക് മൈഗ്രേഷൻ നടത്തുന്നു. |
| `co-op-review` | ഇല്ല | ഇല്ല | നിർണിത വിവർത്തന ഘടന, പുതുമ, Markdown, നോട്ട്ബുക്ക്, പ്രാദേശിക ലിങ്ക് പരിശോധനകൾ നടത്തുന്നു. |
| `run_translation(markdown=True)` | അതെ | ഇല്ല | പ്രോഗ്രാമാറ്റിക് Markdown വിവർത്തനം. |
| `run_translation(images=True)` | അതെ | അതെ | പ്രോഗ്രാമാറ്റിക് ചിത്ര വിവർത്തനം. |
| `run_review(...)` | ഇല്ല | ഇല്ല | പ്രോഗ്രാമാറ്റിക് നിർണിത അവലോകനം. |

## ഔട്ട്‌പുട്ട് ഡയറക്ടറികൾ

ഡിഫോൾട്ട് ടെക്സ്റ്റ് വിവർത്തന ഔട്ട്‌പുട്ട്:

```text
translations/<language-code>/<source-relative-path>
```

ഡിഫോൾട്ട് വിവർത്തനം ചെയ്ത ചിത്ര ഔട്ട്‌പുട്ട്:

```text
translated_images/<language-code>/<source-relative-path>
```

Python API ഉപയോഗിച്ച് ഈ ഡയറക്ടറികൾ അസാധുവാക്കാം `translations_dir` യും `image_dir`.
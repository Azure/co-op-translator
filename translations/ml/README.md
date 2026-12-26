# Co-op Translator

നിങ്ങളുടെ സോഴ്‌സ് മാറുന്നതിനനുസരിച്ച് ബഹുഭാഷാ GitHub ഡോക്യുമെന്റേഷൻ പുതുക്കി നിലനിർത്തുക.

മാറിയ സോഴ്‌സ് ഉള്ളടക്കം Co-op Translator കണ്ടെത്തുകയും പഴകിയ വിവർത്തനങ്ങൾ പുതുക്കുകയും Markdown, Jupyter notebook-ുകൾ, ചിത്രങ്ങൾ എന്നിവയുടെ ലിങ്കുകളും ഘടനയും നിലനിർത്തുകയും ചെയ്യുന്നു.

**ഒരു AI ഏജന്റ് ഉപയോഗിച്ച്?** ഇൻസ്റ്റാൾ ചെയ്യുക [Co-op Translator skill](./docs/agents.md) റിപ്പോസിറ്ററി ഡോക്യുമെന്റേഷൻ വിവർത്തനം ചെയ്യാനും മാറിയ ഫയലുകൾ സമന്വയിപ്പിക്കാനും ഫലങ്ങൾ അവലോകനം ചെയ്യാനും. ഒന്നിലധികം ഭാഷകൾ, ലിങ്ക് ചെയ്ത ഡോക്യുമെന്റുകൾ, അല്ലെങ്കിൽ പതിവായ പുതുക്കലുകൾ എന്നിവയ്ക്ക് ആവർത്തിക്കാവുന്ന പ്രവർത്തനരീതി ആവശ്യമുള്ളപ്പോൾ ഇത് ഉപയോഗിക്കുക.

Markdown-ഉം notebook-ുകളും ഇതുപയോഗിച്ച് വിവർത്തനം ചെയ്യുക **Azure OpenAI, OpenAI, അല്ലെങ്കിൽ Anthropic**. ചിത്ര വിവർത്തനത്തിന്റെ ഡിഫോൾട്ട് ക്രമീകരണം **Azure OpenAI-യിലെ GPT-6.1 Terra ആണ്**. ഇത് ഒരു അഭ്യർത്ഥനയിൽ തന്നെ വാചകം വായിച്ച് വിവർത്തനം ചെയ്യുന്നു; തുടർന്ന് നിലവിലുള്ള renderer അത് യഥാർഥ ചിത്രത്തിൽ സ്ഥാപിക്കുന്നു. [Terra ക്രമീകരിക്കുക അല്ലെങ്കിൽ Document Intelligence Read തിരഞ്ഞെടുക്കുക](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Document Intelligence ക്രെഡൻഷ്യലുകൾ ക്രമീകരിച്ചിരിക്കുമ്പോൾ, അസാധുവായ Azure OpenAI ചിത്ര പ്രതികരണം ആ ചിത്രത്തിനും ഭാഷയ്ക്കുമായി, വേർതിരിച്ച OCR-ഉം വാചക വിവർത്തനവും ഉപയോഗിച്ച് വീണ്ടും ശ്രമിക്കുന്നു.

> [!WARNING]
> **0.24.x-ൽ നിന്ന് അപ്‌ഗ്രേഡ് ചെയ്യുമ്പോൾ** — ചിത്ര ദാതാവൊന്നും തിരഞ്ഞെടുത്തിട്ടില്ലെങ്കിൽ, ചിത്ര പ്രവർത്തനങ്ങൾ ഇപ്പോൾ മുഴുവൻ ചിത്രവും Azure OpenAI-ലേക്ക് അയയ്ക്കുന്നു. അപ്‌ഗ്രേഡ് ചെയ്യുന്നതിന് മുമ്പ് നിങ്ങളുടെ Terra deployment ക്രമീകരിക്കുക, അല്ലെങ്കിൽ വേർതിരിച്ച OCR-നായി `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` സജ്ജമാക്കുക. പഴയ ദാതാവിനെ താൽക്കാലികമായി തുടർന്നുപയോഗിക്കാൻ, `azure_computer_vision` വ്യക്തമായി സജ്ജമാക്കുക. Microsoft [2028 സെപ്റ്റംബർ 25-ന് Image Analysis 4.0 പിൻവലിക്കും](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). വാചകം മാത്രമുള്ള പ്രവർത്തനങ്ങളെ ഇത് ബാധിക്കില്ല.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Python പാക്കേജ്](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![കണ്ടെയ്നർ: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![ലൈസൻസ്: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![പ്രതിമാസ ഡൗൺലോഡുകൾ](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[ആരംഭിക്കുക](#get-started)** · **[യഥാർഥ റിപ്പോസിറ്ററികൾ കാണുക](#see-co-op-translator-in-real-repositories)** · **[ഡോക്യുമെന്റേഷൻ വായിക്കുക](https://azure.github.io/co-op-translator/)**

## ഫലം കാണുക, തുടർന്ന് പരീക്ഷിച്ചുനോക്കുക

Co-op Translator ഉപയോഗിക്കുന്നത് കാണുക **തുടക്കക്കാർക്കായുള്ള AI ഏജന്റുകൾ**: അതേ README വിഭാഗം ഇംഗ്ലീഷിലും കൊറിയനിലും.

| ഇംഗ്ലീഷ് | കൊറിയൻ |
| --- | --- |
| [![ഇംഗ്ലീഷ് README: ആരംഭിക്കുക](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![കൊറിയൻ README: ആരംഭിക്കുക](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[ഇംഗ്ലീഷ് സോഴ്‌സ്](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [കൊറിയൻ വിവർത്തനം](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[ചെറിയ വിവർത്തന ഉദാഹരണം പരീക്ഷിക്കുക](./docs/first-translation.md)**: ക്രെഡൻഷ്യലുകളില്ലാതെ രണ്ട് Markdown ഫയലുകൾ പ്രിവ്യൂ ചെയ്യുക, അവ വിവർത്തനം ചെയ്യുക, സോഴ്‌സ് തിരുത്തുക, വിവർത്തനത്തിലെ വ്യത്യാസവും അവലോകന ഫലങ്ങളും പരിശോധിക്കുക.

CLI മാറിയ ഫയലുകൾ പുതുക്കുകയും മാറ്റമില്ലാത്ത വിവർത്തനങ്ങൾ ഒഴിവാക്കുകയും ചെയ്യുന്നു.

**വിവർത്തനങ്ങൾ കൈകൊണ്ട് തിരുത്തുന്നത്?** സോഴ്‌സ് മാറുമ്പോൾ, ഡിഫോൾട്ട് CLI-യും Actions പ്രവർത്തനരീതികളും ബാധിക്കപ്പെട്ട മുഴുവൻ ഫയലും വീണ്ടും വിവർത്തനം ചെയ്യുകയും നിങ്ങളുടെ വാചകത്തിന് പകരം പുതിയത് എഴുതുകയും ചെയ്യാം. ലയിപ്പിക്കുന്നതിന് മുമ്പ് ഓരോ പുതുക്കലും അവലോകനം ചെയ്യുക. Markdown ബ്ലോക്ക് തലത്തിൽ അംഗീകരിച്ച മനുഷ്യ തിരുത്തലുകൾ നിലനിർത്താൻ ഐച്ഛികമായ [Python API വിവർത്തന സ്റ്റേറ്റ് ദാതാവ്](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Python സംയോജനങ്ങൾക്ക് വേറൊരു [Markdown വീണ്ടെടുക്കലിനായുള്ള Azure deployment](./docs/api.md#configure-markdown-recovery-models).

## എന്തുകൊണ്ട് Co-op Translator?

ഒരു മോഡൽ വാചകം നൽകുമ്പോൾ വിവർത്തനം പൂർത്തിയാകുന്നില്ല. ഓരോ സോഴ്‌സ് മാറ്റത്തിനുശേഷവും റിപ്പോസിറ്ററി-തലത്തിലുള്ള ഡോക്യുമെന്റേഷൻ പൂർണ്ണമായും നാവിഗേറ്റ് ചെയ്യാവുന്നതുമായും സമന്വയിപ്പിച്ച നിലയിലുമായും തുടരേണ്ടതുണ്ട്.

| പ്രശ്നം | Co-op Translator നൽകുന്ന സഹായം |
| --- | --- |
| സോഴ്‌സ് ഉള്ളടക്കം നിരന്തരം മാറുന്നു | സോഴ്‌സ് ഹാഷുകളും ഭാഷാനുസൃത മെറ്റാഡാറ്റയും പഴകിയ ഫയലുകൾ കണ്ടെത്തുകയും മാറ്റമില്ലാത്ത വിവർത്തനങ്ങൾ ഒഴിവാക്കുകയും ചെയ്യുന്നു. |
| നീണ്ട ഡോക്യുമെന്റുകൾക്ക് വിശ്വസനീയമായ ഒറ്റ മോഡൽ പ്രതികരണത്തിൽ ഉൾക്കൊള്ളാനാകില്ല | Markdown കൈകാര്യം ചെയ്യാവുന്ന ഭാഗങ്ങളായി വിഭജിക്കുന്നു; പരാജയപ്പെട്ട വിഭാഗങ്ങൾക്കായി വീണ്ടും ശ്രമിക്കുകയും വീണ്ടും വിഭജിക്കുകയും ചെയ്യുന്നു. |
| മോഡലുകൾക്ക് Markdown ഘടനയോ ലക്ഷ്യസ്ഥാനങ്ങളോ മാറ്റാൻ കഴിയും | ഘടനാ പരിശോധനകളും parser-അടിസ്ഥാനത്തിലുള്ള സംരക്ഷണവും Markdown URL-കൾ, കോഡ്, Markdown ഘടന എന്നിവ നിലനിർത്തുന്നു. |
| ലിങ്കുകൾ വിവർത്തനം ചെയ്ത റിപ്പോസിറ്ററി ട്രീയെ പിന്തുടരണം | Markdown, notebook-ുകൾ, ചിത്രങ്ങൾ, README ഫയലുകൾ എന്നിവയ്ക്കുള്ള ആപേക്ഷിക ലിങ്കുകൾ ഇതിൽ പുനരാലേഖനം ചെയ്യുന്നു `translations/<lang>/...`. |
| ഒരു റിപ്പോസിറ്ററിയിൽ ഗദ്യവാചകങ്ങൾ മാത്രമല്ല ഉള്ളത് | Markdown, Jupyter notebook-ുകൾ, ചിത്രങ്ങളിലെ വാചകം, റിപ്പോസിറ്ററി-തല അവലോകനം എന്നിവ ഒരു പ്രവർത്തനരീതിയിൽ കൈകാര്യം ചെയ്യാം. |

## യഥാർഥ റിപ്പോസിറ്ററികളിൽ Co-op Translator ഉപയോഗിക്കുന്നത് കാണുക

പാഠങ്ങൾ, കോഡ് ഉദാഹരണങ്ങൾ, ലിങ്കുകൾ, notebook-ുകൾ, അനുബന്ധ ആസ്തികൾ എന്നിവ ഉൾക്കൊള്ളുന്ന Microsoft ഓപ്പൺ സോഴ്‌സ് പഠന റിപ്പോസിറ്ററികളിൽ Co-op Translator ഉപയോഗിച്ചിട്ടുണ്ട്.

| റിപ്പോസിറ്ററി | വിവർത്തനങ്ങൾ |
| --- | --- |
| [തുടക്കക്കാർക്കായുള്ള AI ഏജന്റുകൾ](https://github.com/microsoft/ai-agents-for-beginners) | [വിവർത്തനങ്ങൾ കാണുക](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [തുടക്കക്കാർക്കായുള്ള ജനറേറ്റീവ് AI](https://github.com/microsoft/generative-ai-for-beginners) | [വിവർത്തനങ്ങൾ കാണുക](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [തുടക്കക്കാർക്കായുള്ള MCP](https://github.com/microsoft/mcp-for-beginners) | [വിവർത്തനങ്ങൾ കാണുക](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>ഭാഷാന്തരപ്പെടുത്തിയ കൂടുതൽ Microsoft പഠന റിപ്പോസിറ്ററികൾ പരിശോധിക്കുക</summary>

- [തുടക്കക്കാർക്കായുള്ള LangChain4j](https://github.com/microsoft/LangChain4j-for-Beginners)
- [തുടക്കക്കാർക്കായുള്ള AZD](https://github.com/microsoft/AZD-for-beginners)
- [തുടക്കക്കാർക്കായുള്ള Edge AI](https://github.com/microsoft/edgeai-for-beginners)
- [ആദ്യഘട്ടം മുതൽ പ്രൊഡക്ഷൻ വരെയുള്ള AI ഏജന്റുകൾ നിർമ്മിക്കൽ](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [MCP Server, PostgreSQL മാതൃക — റീട്ടെയിൽ വിൽപ്പന വിശകലനം](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [.NET ഉപയോഗിച്ചുള്ള തുടക്കക്കാർക്കായുള്ള ജനറേറ്റീവ് AI](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [Java ഉപയോഗിച്ചുള്ള തുടക്കക്കാർക്കായുള്ള ജനറേറ്റീവ് AI](https://github.com/microsoft/generative-ai-for-beginners-java)
- [തുടക്കക്കാർക്കായുള്ള ML](https://aka.ms/ml-beginners)
- [തുടക്കക്കാർക്കായുള്ള ഡാറ്റാ സയൻസ്](https://aka.ms/datascience-beginners)
- [തുടക്കക്കാർക്കായുള്ള AI](https://aka.ms/ai-beginners)
- [തുടക്കക്കാർക്കായുള്ള സൈബർ സുരക്ഷ](https://github.com/microsoft/Security-101)
- [തുടക്കക്കാർക്കായുള്ള വെബ് ഡെവലപ്‌മെന്റ്](https://aka.ms/webdev-beginners)
- [തുടക്കക്കാർക്കായുള്ള IoT](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## ആരംഭിക്കുക

ദാതാവിന്റെ ക്രെഡൻഷ്യലുകൾ ക്രമീകരിക്കാതെ തന്നെ Co-op Translator ഇൻസ്റ്റാൾ ചെയ്ത് ജോലി പ്രിവ്യൂ ചെയ്യുക:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

ക്രമീകരിക്കുക [Azure OpenAI, OpenAI, അല്ലെങ്കിൽ Anthropic ക്രെഡൻഷ്യലുകൾ](./docs/configuration.md), തുടർന്ന് വിവർത്തനവും നിർണ്ണായക അവലോകനവും നടത്തുക:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

ആദ്യമായി പ്രവർത്തിപ്പിക്കുമ്പോൾ ആരംഭിക്കുക [നിങ്ങളുടെ പ്രവർത്തനരീതി തിരഞ്ഞെടുക്കുക](./docs/workflows.md). ഇത് പ്രാദേശിക വിവർത്തനം, Python ഓട്ടോമേഷൻ, GitHub Actions, കണ്ടെയ്നറുകൾ, ഏജന്റ് അല്ലെങ്കിൽ എഡിറ്റർ സംയോജനം എന്നിവ താരതമ്യം ചെയ്യുന്നു.

ഇഷ്ടാനുസൃത വിവർത്തന ഫോൾഡറുള്ള ഡോക്യുമെന്റേഷൻ സൈറ്റുകൾക്കായി, ഉപയോഗിക്കുക
`translate -r docs --translations-dir i18n -l "ko" -md` ഇവിടേക്ക് എഴുതാൻ
`docs/i18n/ko/`. പാതാ നിയമങ്ങൾക്കായി കാണുക [CLI റഫറൻസ്](./docs/cli.md#common-examples) .

വലിയ വാചക ബാച്ചുകൾക്കായി ഉപയോഗിക്കുക `translate -l "ko ja" -md --concurrency 4` ഒരേസമയം പരമാവധി നാല് ഫയലുകളുടെ/ഭാഷാ വിവർത്തനങ്ങൾ കൈകാര്യം ചെയ്യാൻ. ഡിഫോൾട്ട് ഒന്ന് ആണ്. കാണുക [വാചക സമകാലികത](./docs/cli.md#text-concurrency) പരിധിയും ഉപയോഗവും അറിയാൻ.

ആദ്യം ഒരു വിവർത്തന pull request വേണോ? പിന്തുടരുക [നിങ്ങളുടെ ആദ്യ README വിവർത്തന PR](./docs/github-actions.md#your-first-readme-translation-pr): ഒരു ഭാഷ തിരഞ്ഞെടുക്കുക, ജോലി പ്രിവ്യൂ ചെയ്യുക, തുടർന്ന് ലയിപ്പിക്കുന്നതിന് മുമ്പ് README വിവർത്തനം സൃഷ്ടിച്ച് അവലോകനം ചെയ്യുക. ചിത്ര സേവനം ക്രമീകരിക്കേണ്ടതില്ല.

## ഇത് എങ്ങനെ പ്രവർത്തിക്കുന്നു

1. **ആസൂത്രണം ചെയ്യുക:** റിപ്പോസിറ്ററി സ്കാൻ ചെയ്യുക, ഭാഷാ കോഡുകൾ ഏകീകരിക്കുക, പുതിയതോ കാലഹരണപ്പെട്ടതോ ആയ സോഴ്‌സ് ഉള്ളടക്കം കണ്ടെത്തുക.
2. **വിവർത്തനം ചെയ്യുക:** ക്രമീകരിച്ച ദാതാക്കളുപയോഗിച്ച് Markdown, notebook സെല്ലുകൾ, ചിത്രങ്ങളിലെ വാചകം എന്നിവ കൈകാര്യം ചെയ്യുക. MCP ഹോസ്റ്റ് ഏജന്റുകൾക്ക് Markdown-ഉം notebook ഭാഗങ്ങളും വിവർത്തനം ചെയ്യാനാകും.
3. **ഘടന നിലനിർത്തുക:** കോഡും URL ലക്ഷ്യസ്ഥാനങ്ങളും സംരക്ഷിക്കുക, തുടർന്ന് വിവർത്തനം ചെയ്ത റിപ്പോസിറ്ററി ട്രീയ്ക്കായി ആപേക്ഷിക പാതകൾ പുനരാലേഖനം ചെയ്യുക.
4. **പിന്തുടർന്ന് അവലോകനം ചെയ്യുക:** ഭാഷാനുസൃത മെറ്റാഡാറ്റ സംരക്ഷിക്കുക; പിന്നീട് മാറ്റമില്ലാത്ത ഫയലുകൾ ഒഴിവാക്കാനും കാണാതായതോ പഴകിയതോ ഘടനാപരമായി അപൂർണ്ണമായതോ ആയ വിവർത്തനങ്ങൾ റിപ്പോർട്ട് ചെയ്യാനും ഇത് സഹായിക്കുന്നു.

വിവർത്തനം ചെയ്ത ഉള്ളടക്കം റിപ്പോസിറ്ററിയിൽ തന്നെ തുടരും; അവിടെ അത് അവലോകനം ചെയ്യാനും പതിപ്പുകൾ നിലനിർത്താനും സോഴ്‌സിനൊപ്പം പുതുക്കാനും കഴിയും.

സോഴ്‌സ് ഫയലുകളും notebook സെല്ലുകളും ഇപ്പോൾ SHA-256 ഉപയോഗിക്കുന്നു. അപ്‌ഗ്രേഡ് ചെയ്യുമ്പോൾ, പഴയ MD5 മെറ്റാഡാറ്റ വിവർത്തനങ്ങളെ ഒരിക്കൽ കാലഹരണപ്പെട്ടതായി അടയാളപ്പെടുത്തും. പണമടച്ചുള്ള വിവർത്തന ബാച്ച് പ്രവർത്തിപ്പിക്കുന്നതിന് മുമ്പ് ബാധിക്കപ്പെട്ട ഫയലുകൾ ഇതുപയോഗിച്ച് പ്രിവ്യൂ ചെയ്യുക `translate -l "ko" -md --dry-run` പണമടച്ചുള്ള വിവർത്തന ബാച്ച് പ്രവർത്തിപ്പിക്കുന്നതിന് മുമ്പ്.

ഭാഷാനുസൃത മെറ്റാഡാറ്റ വിവർത്തനങ്ങളുടെ പുതുമ നില പിന്തുടരുന്നു; കൂടുതൽ വായിക്കുക [വിവർത്തനങ്ങളെ പതിപ്പുള്ള സോഫ്റ്റ്‌വെയർ ആസ്തികളായി കൈകാര്യം ചെയ്യുന്നതിനെക്കുറിച്ച്](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## നിങ്ങളുടെ ഇന്റർഫേസ് തിരഞ്ഞെടുക്കുക

| ഇന്റർഫേസ് | ഏറ്റവും അനുയോജ്യം | വഴികാട്ടി |
| --- | --- | --- |
| CLI | പ്രാദേശിക റിപ്പോസിറ്ററി പ്രവർത്തനങ്ങൾക്കും സ്ക്രിപ്റ്റുകൾക്കും | [CLI റഫറൻസ്](./docs/cli.md) |
| Python API | ആപ്ലിക്കേഷനുകൾക്കും ഇഷ്ടാനുസൃത ഓട്ടോമേഷനും | [Python API](./docs/api.md) |
| MCP സെർവർ | Markdown-ഉം notebook ഭാഗങ്ങളും ഹോസ്റ്റ് ഏജന്റ് ഉപയോഗിച്ച് വിവർത്തനം ചെയ്യുന്നതുൾപ്പെടെയുള്ള ഏജന്റ്, എഡിറ്റർ പ്രവർത്തനരീതികൾക്ക് | [MCP സെർവർ](./docs/mcp.md) |
| GitHub Actions | CI-യിലെ റിപ്പോസിറ്ററി വിവർത്തനത്തിന് | [GitHub Actions](./docs/github-actions.md) |
| കണ്ടെയ്നർ | വേർതിരിച്ചോ ആവർത്തിക്കാവുന്ന രീതിയിലോ ഉള്ള CLI പ്രവർത്തനങ്ങൾക്ക് | [ദ്രുത പ്രവർത്തനം](#container) |

### കണ്ടെയ്നർ

Bash അല്ലെങ്കിൽ Zsh ഉപയോഗിച്ചുള്ള ദ്രുത കണ്ടെയ്നർ പ്രവർത്തനം:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

PowerShell ഉപയോഗിച്ചുള്ള ദ്രുത കണ്ടെയ്നർ പ്രവർത്തനം:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Microsoft അവതരിപ്പിച്ചത്

- **Microsoft-ന്റെ The Future of AI പരമ്പര:** [Co-op Translator ഉപയോഗിച്ച് ആഗോള സഹകരണം സാധ്യമാക്കുക: Azure AI Foundry ഉപയോഗിച്ച് Markdown-ഉം ചിത്രങ്ങളും സ്വയമേവ വിവർത്തനം ചെയ്യുക](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Microsoft-ൽ തുറക്കുക:** [Co-op Translator ഉപയോഗിച്ച് ബഹുഭാഷാ പ്രവേശനക്ഷമത സാധ്യമാക്കുക: Phi-3 Cookbook-നെക്കുറിച്ചുള്ള ഒരു കേസ് സ്റ്റഡി](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [ബഹുഭാഷാ മികവ് കൈവരിക്കുക: Azure ഉപയോഗിച്ചുള്ള Co-op Translator പരിചയപ്പെടുക](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Microsoft-ൽ തുറക്കുക: Co-op Translator-ഉം Phi-3 Cookbook-ഉം](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## കേസ് സ്റ്റഡികളും എഞ്ചിനീയറിങ് വിശദമായ പഠനങ്ങളും

### കേസ് സ്റ്റഡികൾ

- [Co-op Translator ഉപയോഗിച്ച് Markdown-ഉം ചിത്രങ്ങളും സ്വയമേവ വിവർത്തനം ചെയ്യുക: Phi-3 Cookbook കേസ് സ്റ്റഡി](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [തുടക്കക്കാർക്കായുള്ള AI, ML പാഠ്യപദ്ധതികൾ ഒരു ദിവസത്തിൽ താഴെ സമയംകൊണ്ട് വിവർത്തനം ചെയ്യുക](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### എഞ്ചിനീയറിങ് വിശദമായ പഠനങ്ങൾ

- [ഡോക്യുമെന്റേഷൻ വിവർത്തനത്തെ പുനർവിചിന്തനം ചെയ്യുക: വിവർത്തനങ്ങളെ പതിപ്പുള്ള സോഫ്റ്റ്‌വെയർ ആസ്തികളായി കാണുക](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [AI വിവർത്തനത്തിലെ തകരാറായ Markdown പരിഹരിക്കൽ: പ്രൊഡക്ഷൻ പൈപ്പ്‌ലൈൻ കൂടുതൽ കരുത്തുറ്റതാക്കൽ](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## ഡോക്യുമെന്റേഷൻ

- [ഡോക്യുമെന്റേഷൻ സൈറ്റ്](https://azure.github.io/co-op-translator/)
- [നിങ്ങളുടെ പ്രവർത്തനരീതി തിരഞ്ഞെടുക്കുക](./docs/workflows.md)
- [ക്രമീകരണം](./docs/configuration.md)
- [Azure AI സജ്ജീകരണം](./docs/azure-ai-setup.md)
- [CLI റഫറൻസ്](./docs/cli.md)
- [Python API](./docs/api.md)
- [MCP സെർവർ](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [README ഭാഷാ ടെംപ്ലേറ്റ്](./docs/readme-languages-template.md)
- [പിന്തുണയ്ക്കുന്ന ഭാഷകൾ](./docs/supported-languages.md)
- [പ്രശ്നപരിഹാരം](./docs/troubleshooting.md)

### Microsoft-നുള്ള പ്രത്യേക വഴികാട്ടി

> [!NOTE]
> Microsoft “For Beginners” റിപ്പോസിറ്ററികളുടെ പരിപാലകർക്കു മാത്രം.

- [“മറ്റ് കോഴ്സുകൾ” പട്ടിക പുതുക്കൽ](./docs/microsoft-beginners.md)

## പിന്തുണയ്ക്കുന്ന ഭാഷകളും ക്ലോണിംഗും

Co-op Translator 50-ലധികം ഭാഷാ, ലോക്കേൽ കോഡുകൾ പിന്തുണയ്ക്കുന്നു. വിവർത്തനം ചെയ്ത README ഫയലുകൾ കാണാനും വിവർത്തന ആസ്തികളില്ലാതെ റിപ്പോസിറ്ററി എങ്ങനെ ക്ലോൺ ചെയ്യാമെന്ന് അറിയാനും ഈ വിഭാഗം വികസിപ്പിക്കുക.

<details>
<summary>പിന്തുണയ്ക്കുന്ന ഭാഷകളും sparse-checkout നിർദ്ദേശങ്ങളും കാണുക</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[അറബി](../ar/README.md) | [ബംഗാളി](../bn/README.md) | [ബൾഗേറിയൻ](../bg/README.md) | [ബർമീസ് (മ്യാൻമർ)](../my/README.md) | [ചൈനീസ് (ലളിതവൽക്കരിച്ച)](../zh-CN/README.md) | [ചൈനീസ് (പരമ്പരാഗതം, ഹോങ്കോങ്)](../zh-HK/README.md) | [ചൈനീസ് (പരമ്പരാഗതം, മക്കാവു)](../zh-MO/README.md) | [ചൈനീസ് (പരമ്പരാഗതം, തായ്‌വാൻ)](../zh-TW/README.md) | [ക്രൊയേഷ്യൻ](../hr/README.md) | [ചെക്ക്](../cs/README.md) | [ഡാനിഷ്](../da/README.md) | [ഡച്ച്](../nl/README.md) | [എസ്റ്റോണിയൻ](../et/README.md) | [ഫിന്നിഷ്](../fi/README.md) | [ഫ്രഞ്ച്](../fr/README.md) | [ജർമ്മൻ](../de/README.md) | [ഗ്രീക്ക്](../el/README.md) | [ഹീബ്രു](../he/README.md) | [ഹിന്ദി](../hi/README.md) | [ഹംഗേറിയൻ](../hu/README.md) | [ഇന്തോനേഷ്യൻ](../id/README.md) | [ഇറ്റാലിയൻ](../it/README.md) | [ജാപ്പനീസ്](../ja/README.md) | [കന്നഡ](../kn/README.md) | [ഖ്മേർ](../km/README.md) | [കൊറിയൻ](../ko/README.md) | [ലിത്വാനിയൻ](../lt/README.md) | [മലായ്](../ms/README.md) | [മലയാളം](./README.md) | [മറാത്തി](../mr/README.md) | [നേപ്പാളി](../ne/README.md) | [നൈജീരിയൻ പിഡ്ജിൻ](../pcm/README.md) | [നോർവീജിയൻ](../no/README.md) | [പേർഷ്യൻ (ഫാർസി)](../fa/README.md) | [പോളിഷ്](../pl/README.md) | [പോർച്ചുഗീസ് (ബ്രസീൽ)](../pt-BR/README.md) | [പോർച്ചുഗീസ് (പോർച്ചുഗൽ)](../pt-PT/README.md) | [പഞ്ചാബി (ഗുരുമുഖി)](../pa/README.md) | [റൊമാനിയൻ](../ro/README.md) | [റഷ്യൻ](../ru/README.md) | [സെർബിയൻ (സിറിലിക്)](../sr/README.md) | [സ്ലോവാക്](../sk/README.md) | [സ്ലോവേനിയൻ](../sl/README.md) | [സ്പാനിഷ്](../es/README.md) | [സ്വാഹിലി](../sw/README.md) | [സ്വീഡിഷ്](../sv/README.md) | [ടഗാലോഗ് (ഫിലിപ്പിനോ)](../tl/README.md) | [തമിഴ്](../ta/README.md) | [തെലുങ്ക്](../te/README.md) | [തായ്](../th/README.md) | [തുർക്കിഷ്](../tr/README.md) | [ഉക്രേനിയൻ](../uk/README.md) | [ഉർദു](../ur/README.md) | [വിയറ്റ്നാമീസ്](../vi/README.md)

> **പ്രാദേശികമായി ക്ലോൺ ചെയ്യാൻ താൽപ്പര്യമുണ്ടോ?**
>
> ഈ റിപ്പോസിറ്ററിയിൽ 50-ലധികം ഭാഷകളിലുള്ള വിവർത്തനങ്ങൾ ഉൾപ്പെടുന്നതിനാൽ ഡൗൺലോഡ് വലുപ്പം ഗണ്യമായി കൂടുന്നു. വിവർത്തനങ്ങളില്ലാതെ ക്ലോൺ ചെയ്യാൻ sparse checkout ഉപയോഗിക്കുക:
>
> **ബാഷ് / മാക്ഒഎസ് / ലിനക്സ്:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (വിൻഡോസ്):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> വളരെ വേഗത്തിലുള്ള ഡൗൺലോഡിലൂടെ കോഴ്‌സ് പൂർത്തിയാക്കാൻ ആവശ്യമായ എല്ലാം ഇതിലൂടെ ലഭിക്കും.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## സംഭാവന നൽകൽ

ഒരു ഭാഷ അറിയാമോ, വിവർത്തനത്തിൽ പ്രശ്നം ശ്രദ്ധയിൽപ്പെട്ടോ? [കോഡിംഗ് ചെയ്യാതെ തന്നെ നിങ്ങളുടെ ആദ്യ സംഭാവന നൽകൂ](./CONTRIBUTING.md#your-first-contribution-no-coding-required) ഒരു ഉദാഹരണം പങ്കിട്ടോ നിർദ്ദേശിച്ച തിരുത്തൽ അവലോകനം ചെയ്തോ.

വികസന സജ്ജീകരണം, കോഡിംഗ് രീതികൾ, പുൾ റിക്വസ്റ്റ് മാർഗ്ഗനിർദ്ദേശങ്ങൾ എന്നിവയ്ക്കായി [CONTRIBUTING.md](./CONTRIBUTING.md) കാണുക.

[![co-op-translator സംഭാവകർ](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## പെരുമാറ്റച്ചട്ടം

ഈ പ്രോജക്റ്റ് സ്വീകരിച്ചിരിക്കുന്നത് [Microsoft ഓപ്പൺ സോഴ്‌സ് പെരുമാറ്റച്ചട്ടമാണ്](https://opensource.microsoft.com/codeofconduct/).
കൂടുതൽ വിവരങ്ങൾക്ക് കാണുക [പെരുമാറ്റച്ചട്ടത്തെക്കുറിച്ചുള്ള പതിവുചോദ്യങ്ങൾ](https://opensource.microsoft.com/codeofconduct/faq/) അല്ലെങ്കിൽ ബന്ധപ്പെടുക [opencode@microsoft.com](mailto:opencode@microsoft.com) കൂടുതൽ ചോദ്യങ്ങളോ അഭിപ്രായങ്ങളോ ഉണ്ടെങ്കിൽ.

## ഉത്തരവാദിത്തമുള്ള AI

ഞങ്ങളുടെ AI ഉൽപ്പന്നങ്ങൾ ഉത്തരവാദിത്തത്തോടെ ഉപയോഗിക്കാൻ ഉപഭോക്താക്കളെ സഹായിക്കാനും, ഞങ്ങളുടെ പഠനങ്ങൾ പങ്കിടാനും, സുതാര്യതാ കുറിപ്പുകളും ആഘാത വിലയിരുത്തലുകളും പോലുള്ള ഉപകരണങ്ങളിലൂടെ വിശ്വാസാധിഷ്ഠിത പങ്കാളിത്തങ്ങൾ കെട്ടിപ്പടുക്കാനും Microsoft പ്രതിജ്ഞാബദ്ധമാണ്. ഈ വിഭവങ്ങളിൽ പലതും ഇവിടെ ലഭ്യമാണ് [https://aka.ms/RAI](https://aka.ms/RAI).
നീതി, വിശ്വാസ്യതയും സുരക്ഷയും, സ്വകാര്യതയും സുരക്ഷയും, ഉൾക്കൊള്ളൽ, സുതാര്യത, ഉത്തരവാദിത്തം എന്നീ ഞങ്ങളുടെ AI തത്വങ്ങളിലാണ് ഉത്തരവാദിത്തമുള്ള AI സംബന്ധിച്ച Microsoft-ന്റെ സമീപനം അധിഷ്ഠിതമായിരിക്കുന്നത്.

ഈ ഉദാഹരണത്തിൽ ഉപയോഗിച്ചിരിക്കുന്നവ പോലുള്ള, വലിയ തോതിലുള്ള സ്വാഭാവിക ഭാഷാ, ചിത്രം, സംഭാഷണ മോഡലുകൾ അന്യായമോ വിശ്വാസ്യതയില്ലാത്തതോ അപമാനകരമോ ആയ രീതിയിൽ പ്രവർത്തിക്കാൻ സാധ്യതയുണ്ട്; അതിന്റെ ഫലമായി ദോഷങ്ങളുണ്ടാകാം. ദയവായി പരിശോധിക്കുക [Azure OpenAI സേവനത്തിന്റെ സുതാര്യതാ കുറിപ്പ്](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) അപകടങ്ങളെയും പരിമിതികളെയും കുറിച്ച് അറിയാൻ.

ഈ അപകടസാധ്യതകൾ കുറയ്ക്കുന്നതിനുള്ള ശുപാർശ ചെയ്യുന്ന മാർഗം, ഹാനികരമായ പെരുമാറ്റം കണ്ടെത്താനും തടയാനും കഴിയുന്ന ഒരു സുരക്ഷാ സംവിധാനം നിങ്ങളുടെ ആർക്കിടെക്ചറിൽ ഉൾപ്പെടുത്തുന്നതാണ്. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) ആപ്ലിക്കേഷനുകളിലും സേവനങ്ങളിലും ഉപയോക്താക്കൾ സൃഷ്ടിച്ചതും AI സൃഷ്ടിച്ചതുമായ ഹാനികരമായ ഉള്ളടക്കം കണ്ടെത്താൻ കഴിയുന്ന ഒരു സ്വതന്ത്ര സംരക്ഷണ പാളി നൽകുന്നു. ഹാനികരമായ ഉള്ളടക്കം കണ്ടെത്താൻ സഹായിക്കുന്ന ടെക്സ്റ്റ്, ഇമേജ് API-കൾ Azure AI Content Safety-യിൽ ഉൾപ്പെടുന്നു. വിവിധ രീതികളിലുള്ള ഹാനികരമായ ഉള്ളടക്കം കണ്ടെത്തുന്നതിനുള്ള സാമ്പിൾ കോഡ് കാണാനും പരിശോധിക്കാനും പരീക്ഷിക്കാനും കഴിയുന്ന ഒരു സംവേദനാത്മക Content Safety Studio-യും ഞങ്ങൾ നൽകുന്നു. താഴെക്കൊടുത്തിരിക്കുന്ന [ദ്രുതാരംഭ ഡോക്യുമെന്റേഷൻ](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) സേവനത്തിലേക്ക് അഭ്യർത്ഥനകൾ അയയ്ക്കുന്നത് എങ്ങനെയെന്ന് കാണിച്ചുതരുന്നു.

കണക്കിലെടുക്കേണ്ട മറ്റൊരു വശം ആപ്ലിക്കേഷന്റെ മൊത്തത്തിലുള്ള പ്രകടനമാണ്. മൾട്ടി-മോഡൽ, മൾട്ടി-മോഡൽസ് ആപ്ലിക്കേഷനുകളിൽ, ഹാനികരമായ ഔട്ട്പുട്ടുകൾ സൃഷ്ടിക്കാതിരിക്കുന്നതടക്കം, നിങ്ങളും നിങ്ങളുടെ ഉപയോക്താക്കളും പ്രതീക്ഷിക്കുന്ന രീതിയിൽ സിസ്റ്റം പ്രവർത്തിക്കുന്നതായാണ് ഞങ്ങൾ പ്രകടനത്തെ കണക്കാക്കുന്നത്. നിങ്ങളുടെ മൊത്തത്തിലുള്ള ആപ്ലിക്കേഷന്റെ പ്രകടനം വിലയിരുത്തുന്നത് പ്രധാനമാണ്, അതിനായി ഉപയോഗിക്കുക [ജനറേഷൻ ഗുണനിലവാരവും അപകടസാധ്യത, സുരക്ഷാ മെട്രിക്കുകളും](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

നിങ്ങളുടെ വികസന പരിതസ്ഥിതിയിൽ AI ആപ്ലിക്കേഷൻ വിലയിരുത്താൻ ഉപയോഗിക്കാം [prompt flow SDK](https://microsoft.github.io/promptflow/index.html). പരീക്ഷണ ഡാറ്റാസെറ്റോ ലക്ഷ്യമോ നൽകിയാൽ, ബിൽറ്റ്-ഇൻ ഇവാലുവേറ്ററുകളോ നിങ്ങൾക്ക് ഇഷ്ടമുള്ള കസ്റ്റം ഇവാലുവേറ്ററുകളോ ഉപയോഗിച്ച് നിങ്ങളുടെ ജനറേറ്റീവ് AI ആപ്ലിക്കേഷൻ സൃഷ്ടിക്കുന്ന ഔട്ട്പുട്ടുകൾ അളവുപരമായി വിലയിരുത്തും. നിങ്ങളുടെ സിസ്റ്റം വിലയിരുത്താൻ prompt flow sdk ഉപയോഗിച്ച് തുടങ്ങാൻ, പിന്തുടരുക [ദ്രുതാരംഭ ഗൈഡ്](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). ഒരു വിലയിരുത്തൽ റൺ നടപ്പിലാക്കിയ ശേഷം, നിങ്ങൾക്ക് [Azure AI Studio-യിൽ ഫലങ്ങൾ ദൃശ്യവൽക്കരിക്കാം](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## വ്യാപാരമുദ്രകൾ

ഈ പ്രോജക്റ്റിൽ പ്രോജക്റ്റുകൾ, ഉൽപ്പന്നങ്ങൾ, സേവനങ്ങൾ എന്നിവയുടെ വ്യാപാരമുദ്രകളോ ലോഗോകളോ ഉണ്ടായിരിക്കാം. Microsoft-ന്റെ വ്യാപാരമുദ്രകളുടെയോ
ലോഗോകളുടെയോ അംഗീകൃത ഉപയോഗം ഇതിന് വിധേയമാണ്, കൂടാതെ
[Microsoft-ന്റെ വ്യാപാരമുദ്ര, ബ്രാൻഡ് മാർഗ്ഗനിർദ്ദേശങ്ങൾ](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
പാലിക്കേണ്ടതുമാണ്. ഈ പ്രോജക്റ്റിന്റെ പരിഷ്കരിച്ച പതിപ്പുകളിൽ Microsoft-ന്റെ വ്യാപാരമുദ്രകളോ ലോഗോകളോ ഉപയോഗിക്കുന്നത് ആശയക്കുഴപ്പമുണ്ടാക്കുകയോ Microsoft-ന്റെ സ്പോൺസർഷിപ്പ് ഉണ്ടെന്ന ധാരണ സൃഷ്ടിക്കുകയോ ചെയ്യരുത്.
മൂന്നാം കക്ഷികളുടെ വ്യാപാരമുദ്രകളോ ലോഗോകളോ ഉപയോഗിക്കുന്നത് ആ മൂന്നാം കക്ഷികളുടെ നയങ്ങൾക്ക് വിധേയമാണ്.

## സഹായം തേടുക

പ്രോജക്റ്റിലെ പ്രശ്നങ്ങൾക്കായി ഒരു [GitHub issue](https://github.com/Azure/co-op-translator/issues)തുറക്കുക. AI ആപ്ലിക്കേഷനുകൾ നിർമ്മിക്കുന്നതിനെക്കുറിച്ചുള്ള ചോദ്യങ്ങൾക്ക് Microsoft Foundry കമ്മ്യൂണിറ്റി ചാനലുകൾ ഉപയോഗിക്കുക:

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Microsoft Foundry Developer Forum](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)
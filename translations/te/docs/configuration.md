# కాన్ఫిగరేషన్

Co-op Translator‌కు ఒక భాషా మోడల్ ప్రొవైడర్ అవసరం. చిత్ర అనువాదానికి అదనంగా ఒక [చిత్ర ప్రొవైడర్](#azure-ai-vision).

కాన్ఫిగరేషన్ పర్యావరణ వేరియబుల్స్ నుండి చదవబడుతుంది. స్థానిక ప్రాజెక్టుల కోసం, వాటిని `.env` ప్రాజెక్ట్ రూట్‌లోని ఫైల్‌లో ఉంచండి.

Azure వనరుల సెటప్ కోసం, చూడండి [Azure AI సెటప్](azure-ai-setup.md).

## స్థానిక రన్‌టైమ్ సెటప్

స్థానికంగా CLIని అమలు చేయడానికి ముందు వర్చువల్ ఎన్విరాన్‌మెంట్‌ను ఉపయోగించండి. Co-op Translator, Python 3.11 నుంచి 3.14 వరకు మద్దతు ఇస్తుంది.

సాధారణ CLI వినియోగం కోసం, వర్చువల్ ఎన్విరాన్‌మెంట్‌లో ప్రచురిత ప్యాకేజీని ఇన్‌స్టాల్ చేయండి:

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

### రిపాజిటరీ అభివృద్ధి

రిపాజిటరీ అభివృద్ధి కోసం, బదులుగా ప్రాజెక్ట్ రూట్ నుండి డిపెండెన్సీలను ఇన్‌స్టాల్ చేయండి:

```bash
poetry install
poetry run translate --help
```

CLI అందుబాటులోకి వచ్చిన తర్వాత, ఇందులో ఒక భాషా మోడల్ ప్రొవైడర్‌ను కాన్ఫిగర్ చేయండి `.env`.

## ప్రొవైడర్ ఎంపిక

సాధనం ప్రొవైడర్లను ఈ క్రమంలో స్వయంచాలకంగా గుర్తిస్తుంది:

1. Azure OpenAI
2. OpenAI
3. Anthropic

అనువాదానికి ప్రొవైడర్ ఆధారాలు అవసరం; అయితే వంటి ప్రివ్యూలకు `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`తో పాటు `run_review` నిర్ణయాత్మక నిర్వహణ చర్యలు, ప్రొవైడర్ ఆధారాలు అవసరం లేకుండానే జరుగుతాయి.

## మోడల్ క్లయింట్ బ్యాకెండ్

Co-op Translator 0.22.0 నుంచి, Azure OpenAI, OpenAI, Anthropicలు డిఫాల్ట్‌గా Microsoft Agent Framework‌ను ఉపయోగిస్తాయి. సాధారణ వినియోగానికి బ్యాకెండ్ సెట్టింగ్ అవసరం లేదు.

అనుకూలత కోసం Semantic Kernel తాత్కాలికంగా అందుబాటులో ఉంటుంది. దాన్ని స్పష్టంగా ఎంచుకోవడానికి, ఇలా సెట్ చేయండి:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Semantic Kernel‌ను ఉపయోగించినప్పుడు, అది నిలిపివేయబడబోతోందని హెచ్చరిక వస్తుంది. అనుకూలత ఫలితాలు మరియు వినియోగదారుల అభిప్రాయాలను బట్టి, Semantic Kernel‌ను ఐచ్ఛిక డిపెండెన్సీగా మార్చాలని 0.23.0లో, అలాగే ఇంటిగ్రేషన్‌ను 0.24.0లో తొలగించాలని ప్యాకేజీ ప్రణాళిక వేసింది. Anthropic‌కు ఇది అవసరం `agent-framework`; Anthropic‌తో దీన్ని స్పష్టంగా ఎంచుకుంటే `semantic-kernel` కాన్ఫిగరేషన్ లోపం వస్తుంది. చెల్లని విలువలు, మౌనంగా ప్రత్యామ్నాయానికి వెళ్లకుండా, ప్రొవైడర్‌ను ఉపయోగించే ట్రాన్స్‌లేటర్ ప్రారంభ సమయంలోనే విఫలమవుతాయి. రోల్‌అవుట్‌ను అనుసరించి, అడ్డంకులను ఇక్కడ నివేదించండి [GitHub ఇష్యూ #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

మీ మోడల్ Azure AI Foundry లేదా Azure OpenAI Service‌లో అమలవుతున్నప్పుడు Azure OpenAIని ఉపయోగించండి.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

అనువాదం ప్రారంభమయ్యే ముందు, కనెక్టివిటీ తనిఖీ ఎండ్‌పాయింట్, API కీ, API వెర్షన్, డిప్లాయ్‌మెంట్ పేరును ఉపయోగిస్తుంది.

## OpenAI

OpenAI APIని నేరుగా పిలుస్తున్నప్పుడు OpenAIని ఉపయోగించండి.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` అవసరం, ఎందుకంటే API కాల్స్ కోసం ట్రాన్స్‌లేటర్‌కు స్పష్టమైన చాట్ మోడల్ కావాలి.

వదిలేయండి `OPENAI_ORG_ID` మరియు `OPENAI_BASE_URL` డిఫాల్ట్ సెటప్ కోసం సెట్ చేయకుండా ఉంచండి. మీ ఖాతాకు అవసరమైతేనే సంస్థ IDని జోడించండి; కస్టమ్ ఎండ్‌పాయింట్‌ను ఉపయోగిస్తున్నప్పుడే బేస్ URLని జోడించండి. ఐచ్ఛిక సెట్టింగ్‌ల కోసం ప్లేస్‌హోల్డర్ విలువలను కాపీ చేయవద్దు.

## Anthropic Claude

Claude APIని నేరుగా పిలుస్తున్నప్పుడు Anthropicని ఉపయోగించండి. ఒక [Anthropic API కీ](https://platform.claude.com/docs/en/get-started) ని సృష్టించి, మద్దతు ఉన్న [Claude మోడల్ ID](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` మరియు `ANTHROPIC_MODEL` అవసరం. మీరు సెట్ చేయాల్సిన అవసరం లేదు `CO_OP_TRANSLATOR_MODEL_CLIENT`; Agent Framework డిఫాల్ట్ బ్యాకెండ్.

వదిలేయండి `ANTHROPIC_BASE_URL` Anthropic API కోసం సెట్ చేయకుండా ఉంచండి. కస్టమ్ ఎండ్‌పాయింట్‌ను ఉపయోగిస్తున్నప్పుడే దీన్ని సెట్ చేయండి.

`ANTHROPIC_MAX_TOKENS` డిఫాల్ట్‌గా `8192`గా ఉంటుంది; ఇది Meitei Mayek వంటి టోకెన్లు అధికంగా ఉండే స్క్రిప్ట్‌లకు తగిన స్థలాన్ని ఇస్తుంది. మీ మోడల్ లేదా Anthropic‌కు అనుకూలమైన ఎండ్‌పాయింట్ అవుట్‌పుట్‌ను అంతకంటే తక్కువకు పరిమితం చేస్తే, దీన్ని తగ్గించండి.

## Azure AI Vision

చిత్ర అనువాదం డిఫాల్ట్‌గా [Azure OpenAIలోని GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)ని ఉపయోగిస్తుంది. ఇది Terra చాట్ డిప్లాయ్‌మెంట్‌ను లేదా, వేరే టెక్స్ట్ మోడల్ కోసం, ఈ పేరుతో ఉన్న డిప్లాయ్‌మెంట్‌ను ఉపయోగిస్తుంది `gpt-6.1-terra`సెట్ చేయండి `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` కస్టమ్ డిప్లాయ్‌మెంట్ కోసం. OCR కోసం ప్రత్యేక కీలు డిఫాల్ట్‌ను మార్చవు.

ప్రత్యేక OCR కోసం, ఇప్పటికే ఉన్న మీ టెక్స్ట్ ప్రొవైడర్‌తో పాటు Document Intelligence Read‌ను కాన్ఫిగర్ చేయండి (Azure OpenAI, OpenAI లేదా Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

లెగసీ ప్రొవైడర్‌కు ఇది అవసరం `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. Microsoft Image Analysis 4.0ను ఈ తేదీన నిలిపివేస్తుంది **సెప్టెంబర్ 25, 2028**. [మైగ్రేషన్ దశలను సమీక్షించండి](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

చిత్ర అనువాదాన్ని ఎంచుకుని, `-img`, `images=True`లేదా కంటెంట్-రకం ఫిల్టర్ ఏదీ లేకపోతే, అనువాదం ప్రారంభమయ్యే ముందు సాధనం Vision కాన్ఫిగరేషన్‌ను ధృవీకరిస్తుంది.

## బహుళ ఆధారాల సమితులు

వేరియబుల్స్‌కు ఒకే సూచికను జతచేయడం ద్వారా, కాన్ఫిగరేషన్ లేయర్ బహుళ ఆధారాల సమితులకు మద్దతు ఇస్తుంది:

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

ప్రతి సమితీ పూర్తిగా ఉండాలి. అనువాదం కొనసాగకముందు, హెల్త్ చెక్ పనిచేసే సమితిని ఎంచుకుంటుంది.

OpenAI మరియు Anthropicలు ఇదే ప్రత్యయ పద్ధతికి మద్దతు ఇస్తాయి. ఆధారాల సమితిలోని ప్రతి వేరియబుల్‌కు, ఐచ్ఛిక విలువలతో సహా, ఒకే ప్రత్యయాన్ని ఉంచండి `OPENAI_BASE_URL_1` లేదా `ANTHROPIC_BASE_URL_1`.

## కమాండ్ అవసరాలు

| కమాండ్ లేదా API | LLM అవసరం | Vision అవసరం | గమనికలు |
| --- | --- | --- | --- |
| `translate -md` | అవును | కాదు | Markdownను మాత్రమే అనువదిస్తుంది. |
| `translate -nb` | అవును | కాదు | నోట్‌బుక్‌లను మాత్రమే అనువదిస్తుంది. |
| `translate -img` | అవును | అవును | చిత్రాలను మాత్రమే అనువదిస్తుంది. |
| `translate` రకం ఫ్లాగ్‌లు ఏవీ లేకుండా | అవును | అవును | డిఫాల్ట్ మోడ్‌లో Markdown, నోట్‌బుక్‌లు, చిత్రాలు ఉంటాయి. |
| `evaluate` | అవును | కాదు | ఇది LLM మూల్యాంకనాన్ని ఉపయోగిస్తుంది; అయితే `--fast` ఎంచుకుంటే మినహా. |
| `migrate-links` | కాదు | కాదు | ప్రొవైడర్‌ను పిలవకుండా స్థానిక లింక్ మైగ్రేషన్‌ను నిర్వహిస్తుంది. |
| `co-op-review` | కాదు | కాదు | నిర్ణయాత్మక అనువాద నిర్మాణం, తాజాదనం, Markdown, నోట్‌బుక్, స్థానిక లింక్ తనిఖీలను అమలు చేస్తుంది. |
| `run_translation(markdown=True)` | అవును | కాదు | ప్రోగ్రామాటిక్ Markdown అనువాదం. |
| `run_translation(images=True)` | అవును | అవును | ప్రోగ్రామాటిక్ చిత్ర అనువాదం. |
| `run_review(...)` | కాదు | కాదు | ప్రోగ్రామాటిక్ నిర్ణయాత్మక సమీక్ష. |

## అవుట్‌పుట్ డైరెక్టరీలు

టెక్స్ట్ అనువాదానికి డిఫాల్ట్ అవుట్‌పుట్:

```text
translations/<language-code>/<source-relative-path>
```

అనువదించిన చిత్రాల డిఫాల్ట్ అవుట్‌పుట్:

```text
translated_images/<language-code>/<source-relative-path>
```

Python API ఈ డైరెక్టరీలను ఇలా మార్చగలదు `translations_dir` మరియు `image_dir`.
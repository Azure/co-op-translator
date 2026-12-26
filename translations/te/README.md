# Co-op Translator

మీ సోర్స్ మారుతున్న కొద్దీ, బహుభాషా GitHub డాక్యుమెంటేషన్‌ను తాజాగా ఉంచండి.

Co-op Translator సోర్స్ కంటెంట్‌లో మార్పులను గుర్తించి, పాత అనువాదాలను నవీకరిస్తుంది; Markdown, Jupyter నోట్‌బుక్‌లు, చిత్రాల లింక్‌లు మరియు నిర్మాణాన్ని యథాతథంగా ఉంచుతుంది.

**AI ఏజెంట్‌ను ఉపయోగించడం?** ఇన్‌స్టాల్ చేయండి [Co-op Translator స్కిల్](./docs/agents.md) రిపాజిటరీ డాక్యుమెంటేషన్‌ను అనువదించడానికి, మారిన ఫైళ్లను సమకాలీకరించడానికి, ఫలితాలను సమీక్షించడానికి దీన్ని ఉపయోగించండి. బహుళ భాషలు, లింక్ చేసిన డాక్యుమెంట్‌లు లేదా పునరావృతమయ్యే నవీకరణలకు స్థిరమైన వర్క్‌ఫ్లో అవసరమైనప్పుడు దీన్ని ఉపయోగించండి.

దీనితో Markdown మరియు నోట్‌బుక్‌లను అనువదించండి **Azure OpenAI, OpenAI లేదా Anthropic**. చిత్ర అనువాదం కోసం డిఫాల్ట్‌గా ఉపయోగించేది **Azure OpenAIలో GPT-6.1 Terra**. ఇది ఒకే అభ్యర్థనలో వచనాన్ని చదివి అనువదిస్తుంది; ఆ తర్వాత ఇప్పటికే ఉన్న రెండరర్ దాన్ని అసలు చిత్రంపై ఉంచుతుంది. [Terraని కాన్ఫిగర్ చేయండి లేదా Document Intelligence Readని ఎంచుకోండి](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Document Intelligence ఆధారాలు కాన్ఫిగర్ చేసి ఉంటే, చెల్లని Azure OpenAI చిత్ర ప్రతిస్పందన వచ్చినప్పుడు, ఆ చిత్రం మరియు భాష కోసం వేర్వేరు OCR, వచన అనువాదాలను ఉపయోగించి మళ్లీ ప్రయత్నిస్తుంది.

> [!WARNING]
> **0.24.x నుంచి అప్‌గ్రేడ్ చేయడం** — చిత్ర ప్రొవైడర్‌ను ఎంచుకోకపోతే, చిత్ర అనువాద పనులు ఇప్పుడు పూర్తి చిత్రాన్ని Azure OpenAIకి పంపుతాయి. అప్‌గ్రేడ్ చేయడానికి ముందు మీ Terra డిప్లాయ్‌మెంట్‌ను కాన్ఫిగర్ చేయండి లేదా సపరేట్ OCR కోసం `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` ని సెట్ చేయండి. మునుపటి ప్రొవైడర్‌ను తాత్కాలికంగా కొనసాగించడానికి, `azure_computer_vision` ని స్పష్టంగా సెట్ చేయండి. Microsoft [Image Analysis 4.0ను సెప్టెంబర్ 25, 2028న నిలిపివేస్తుంది](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). వచనం మాత్రమే ఉన్న పనులపై ప్రభావం ఉండదు.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Python ప్యాకేజీ](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![కంటైనర్: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![లైసెన్స్: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![నెలవారీ డౌన్‌లోడ్‌లు](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[ప్రారంభించండి](#get-started)** · **[నిజమైన రిపాజిటరీలను చూడండి](#see-co-op-translator-in-real-repositories)** · **[డాక్యుమెంటేషన్ చదవండి](https://azure.github.io/co-op-translator/)**

## ఫలితాన్ని చూడండి, ఆపై ప్రయత్నించండి

Co-op Translator వినియోగాన్ని ఇక్కడ చూడండి: **ప్రారంభకుల కోసం AI ఏజెంట్లు**: అదే README విభాగం ఇంగ్లీష్ మరియు కొరియన్‌లో.

| ఇంగ్లీష్ | కొరియన్ |
| --- | --- |
| [![ఇంగ్లీష్ README: ప్రారంభించడం](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![కొరియన్ README: ప్రారంభించడం](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[ఇంగ్లీష్ సోర్స్](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [కొరియన్ అనువాదం](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[చిన్న అనువాద ఉదాహరణను ప్రయత్నించండి](./docs/first-translation.md)**: ఆధారాలు లేకుండానే రెండు Markdown ఫైళ్ల ప్రివ్యూను చూడండి, వాటిని అనువదించండి, సోర్స్‌ను సవరించండి, అనువాదంలోని తేడాలు మరియు సమీక్ష ఫలితాలను పరిశీలించండి.

CLI మారిన ఫైళ్లను నవీకరిస్తుంది; మారని అనువాదాలను దాటవేస్తుంది.

**అనువాదాలను చేతితో సవరించడం?** సోర్స్ మారినప్పుడు, డిఫాల్ట్ CLI మరియు Actions వర్క్‌ఫ్లోలు ప్రభావితమైన మొత్తం ఫైల్‌ను మళ్లీ అనువదిస్తాయి; దాంతో మీ పదప్రయోగం భర్తీ కావచ్చు. విలీనం చేయడానికి ముందు ప్రతి నవీకరణను సమీక్షించండి. Markdown బ్లాక్ స్థాయిలో ఆమోదించిన మానవ సవరణలను నిలుపుకోవడానికి ఐచ్ఛికమైన [Python API అనువాద స్థితి ప్రొవైడర్](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Python ఇంటిగ్రేషన్‌లు వేరొక [Markdown పునరుద్ధరణ కోసం Azure డిప్లాయ్‌మెంట్‌ను ఎంచుకోవచ్చు](./docs/api.md#configure-markdown-recovery-models).

## Co-op Translator ఎందుకు?

మోడల్ వచనాన్ని అందించినప్పుడు అనువాదం పూర్తయినట్లు కాదు. రిపాజిటరీ స్థాయి డాక్యుమెంటేషన్ ప్రతి సోర్స్ మార్పు తర్వాత సంపూర్ణంగా, సులభంగా నావిగేట్ చేయగలిగేలా, సమకాలీకరించబడేలా ఉండాలి.

| సమస్య | Co-op Translator అందించే సహాయం |
| --- | --- |
| సోర్స్ కంటెంట్ నిరంతరం మారుతుంది | సోర్స్ హ్యాష్‌లు, భాషకు సంబంధించిన మెటాడేటా పాత ఫైళ్లను గుర్తించి, మారని అనువాదాలను దాటవేస్తాయి. |
| పొడవైన డాక్యుమెంట్‌లను ఒక నమ్మదగిన మోడల్ ప్రతిస్పందనలో పూర్తిగా ప్రాసెస్ చేయలేం | Markdownను నిర్వహించగలిగే భాగాలుగా విభజించి, విఫలమైన విభాగాల కోసం మళ్లీ ప్రయత్నించడం, తిరిగి భాగాలుగా విభజించడం చేస్తుంది. |
| మోడల్‌లు Markdown నిర్మాణాన్ని లేదా గమ్యస్థానాలను మార్చవచ్చు | నిర్మాణ తనిఖీలు, పార్సర్ ఆధారిత రక్షణ Markdown URLలు, కోడ్, Markdown నిర్మాణాన్ని యథాతథంగా ఉంచుతాయి. |
| లింక్‌లు అనువదించిన రిపాజిటరీ నిర్మాణాన్ని అనుసరించాలి | Markdown, నోట్‌బుక్‌లు, చిత్రాలు, README ఫైళ్లకు సంబంధించిన సాపేక్ష లింక్‌లు ఇలా తిరిగి వ్రాయబడతాయి: `translations/<lang>/...`. |
| రిపాజిటరీలో గద్యానికి మించిన కంటెంట్ ఉంటుంది | ఒకే వర్క్‌ఫ్లో Markdown, Jupyter నోట్‌బుక్‌లు, చిత్ర వచనం, రిపాజిటరీ స్థాయి సమీక్షను నిర్వహించగలదు. |

## నిజమైన రిపాజిటరీల్లో Co-op Translatorను చూడండి

పాఠాలు, కోడ్ నమూనాలు, లింక్‌లు, నోట్‌బుక్‌లు, అనుబంధ ఆస్తులను కలిగి ఉన్న Microsoft ఓపెన్-సోర్స్ అభ్యాస రిపాజిటరీల్లో Co-op Translatorను ఉపయోగించారు.

| రిపాజిటరీ | అనువాదాలు |
| --- | --- |
| [ప్రారంభకుల కోసం AI ఏజెంట్లు](https://github.com/microsoft/ai-agents-for-beginners) | [అనువాదాలను బ్రౌజ్ చేయండి](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [ప్రారంభకుల కోసం జనరేటివ్ AI](https://github.com/microsoft/generative-ai-for-beginners) | [అనువాదాలను బ్రౌజ్ చేయండి](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [ప్రారంభకుల కోసం MCP](https://github.com/microsoft/mcp-for-beginners) | [అనువాదాలను బ్రౌజ్ చేయండి](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>బహుభాషా Microsoft అభ్యాస రిపాజిటరీలను మరిన్ని అన్వేషించండి</summary>

- [ప్రారంభకుల కోసం LangChain4j](https://github.com/microsoft/LangChain4j-for-Beginners)
- [ప్రారంభకుల కోసం AZD](https://github.com/microsoft/AZD-for-beginners)
- [ప్రారంభకుల కోసం Edge AI](https://github.com/microsoft/edgeai-for-beginners)
- [AI ఏజెంట్‌లను మొదటి నుంచి ప్రొడక్షన్ వరకు నిర్మించడం](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [MCP Server and PostgreSQL Sample - రిటైల్ అమ్మకాల విశ్లేషణ](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [.NET ఉపయోగించి ప్రారంభకుల కోసం జనరేటివ్ AI](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [Java ఉపయోగించి ప్రారంభకుల కోసం జనరేటివ్ AI](https://github.com/microsoft/generative-ai-for-beginners-java)
- [ప్రారంభకుల కోసం ML](https://aka.ms/ml-beginners)
- [ప్రారంభకుల కోసం డేటా సైన్స్](https://aka.ms/datascience-beginners)
- [ప్రారంభకుల కోసం AI](https://aka.ms/ai-beginners)
- [ప్రారంభకుల కోసం సైబర్ భద్రత](https://github.com/microsoft/Security-101)
- [ప్రారంభకుల కోసం వెబ్ డెవలప్‌మెంట్](https://aka.ms/webdev-beginners)
- [ప్రారంభకుల కోసం IoT](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## ప్రారంభించండి

ప్రొవైడర్ ఆధారాలను కాన్ఫిగర్ చేయకుండానే Co-op Translatorను ఇన్‌స్టాల్ చేసి, పనిని ప్రివ్యూలో చూడండి:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

కాన్ఫిగర్ చేయండి [Azure OpenAI, OpenAI లేదా Anthropic ఆధారాలను](./docs/configuration.md)ఆపై అనువాదం, నిర్ణీత సమీక్షను అమలు చేయండి:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

మొదటిసారి అమలు చేయడానికి, దీనితో ప్రారంభించండి [మీ వర్క్‌ఫ్లోను ఎంచుకోండి](./docs/workflows.md). ఇది స్థానిక అనువాదం, Python ఆటోమేషన్, GitHub Actions, కంటైనర్‌లు, ఏజెంట్ లేదా ఎడిటర్ ఇంటిగ్రేషన్‌ను పోల్చి చూపుతుంది.

అనుకూల అనువాద ఫోల్డర్ ఉన్న డాక్యుమెంటేషన్ సైట్‌లలో, దీనిని ఉపయోగించండి
`translate -r docs --translations-dir i18n -l "ko" -md` దీనికి రాయడానికి
`docs/i18n/ko/`. పాత్ నియమాల కోసం చూడండి: [CLI రిఫరెన్స్](./docs/cli.md#common-examples) .

పెద్ద వచన బ్యాచ్‌ల కోసం, దీనిని ఉపయోగించండి `translate -l "ko ja" -md --concurrency 4` ఒకేసారి గరిష్ఠంగా నాలుగు ఫైళ్ల/భాషా అనువాదాలను ప్రాసెస్ చేయడానికి. డిఫాల్ట్ ఒకటి. చూడండి: [వచన సమాంతర ప్రాసెసింగ్](./docs/cli.md#text-concurrency) దాని పరిధి, వినియోగం గురించి.

ముందుగా అనువాద పుల్ రిక్వెస్ట్ కావాలా? అనుసరించండి: [మీ మొదటి README అనువాద PR](./docs/github-actions.md#your-first-readme-translation-pr): ఒక భాషను ఎంచుకుని, పనిని ప్రివ్యూలో చూడండి; ఆపై విలీనం చేయడానికి ముందు README అనువాదాన్ని రూపొందించి సమీక్షించండి. చిత్ర సేవను సెటప్ చేయాల్సిన అవసరం లేదు.

## ఇది ఎలా పనిచేస్తుంది

1. **ప్రణాళిక రూపొందించండి:** రిపాజిటరీని స్కాన్ చేసి, భాషా కోడ్‌లను ప్రామాణీకరించి, కొత్త లేదా పాతబడిన సోర్స్ కంటెంట్‌ను గుర్తించండి.
2. **అనువదించండి:** కాన్ఫిగర్ చేసిన ప్రొవైడర్‌లతో Markdown, నోట్‌బుక్ సెల్‌లు, చిత్ర వచనాన్ని ప్రాసెస్ చేయండి. MCP హోస్ట్ ఏజెంట్‌లు Markdown, నోట్‌బుక్ భాగాలను అనువదించగలవు.
3. **నిర్మాణాన్ని భద్రపరచండి:** కోడ్, URL గమ్యస్థానాలను రక్షించి, అనువదించిన రిపాజిటరీ నిర్మాణానికి అనుగుణంగా సాపేక్ష పాత్‌లను తిరిగి రాయండి.
4. **ట్రాక్ చేసి సమీక్షించండి:** భాషకు సంబంధించిన మెటాడేటాను సేవ్ చేయండి; తద్వారా తర్వాతి అమలుల్లో మారని ఫైళ్లను దాటవేసి, లేని, పాతబడిన లేదా నిర్మాణపరంగా అసంపూర్ణమైన అనువాదాలను నివేదించవచ్చు.

అనువదించిన కంటెంట్ రిపాజిటరీలోనే ఉంటుంది; అక్కడ దాన్ని సమీక్షించవచ్చు, వెర్షన్‌లుగా నిర్వహించవచ్చు, సోర్స్‌తో పాటు నవీకరించవచ్చు.

సోర్స్ ఫైళ్లు, నోట్‌బుక్ సెల్‌లు ఇప్పుడు SHA-256ను ఉపయోగిస్తాయి. అప్‌గ్రేడ్ చేసినప్పుడు, పాత MD5 మెటాడేటా అనువాదాలను ఒకసారి పాతబడినవిగా గుర్తిస్తుంది. చెల్లింపు అనువాద బ్యాచ్‌ను అమలు చేయడానికి ముందు ప్రభావిత ఫైళ్లను ప్రివ్యూలో చూడండి: `translate -l "ko" -md --dry-run` దీన్ని ఉపయోగించి

భాషకు సంబంధించిన మెటాడేటా అనువాదాల తాజాదనాన్ని ట్రాక్ చేస్తుంది; దీని గురించి మరింత చదవండి: [వెర్షన్ చేయబడిన సాఫ్ట్‌వేర్ ఆర్టిఫాక్ట్‌లుగా అనువాదాలను నిర్వహించడం](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## మీ ఇంటర్‌ఫేస్‌ను ఎంచుకోండి

| ఇంటర్‌ఫేస్ | దేనికి అనుకూలం | మార్గదర్శి |
| --- | --- | --- |
| CLI | స్థానిక రిపాజిటరీ పని, స్క్రిప్ట్‌లు | [CLI రిఫరెన్స్](./docs/cli.md) |
| Python API | అప్లికేషన్‌లు, అనుకూల ఆటోమేషన్ | [Python API](./docs/api.md) |
| MCP సర్వర్ | Markdown, నోట్‌బుక్ భాగాలను హోస్ట్ ఏజెంట్‌తో అనువదించడంతో సహా, ఏజెంట్ మరియు ఎడిటర్ వర్క్‌ఫ్లోలు | [MCP సర్వర్](./docs/mcp.md) |
| GitHub Actions | CIలో రిపాజిటరీ అనువాదం | [GitHub Actions](./docs/github-actions.md) |
| కంటైనర్ | వేరుచేసిన లేదా పునరావృతం చేయగల CLI అమలులు | [త్వరిత అమలు](#container) |

### కంటైనర్

Bash లేదా Zshతో కంటైనర్‌ను త్వరగా అమలు చేయడం:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

PowerShellతో కంటైనర్‌ను త్వరగా అమలు చేయడం:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Microsoft ద్వారా ప్రదర్శించబడింది

- **Microsoft యొక్క The Future of AI సిరీస్:** [Co-op Translatorతో ప్రపంచవ్యాప్త సహకారాన్ని సాధించండి: Azure AI Foundry ఉపయోగించి Markdown, చిత్ర అనువాదాలను ఆటోమేట్ చేయండి](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Microsoftలో తెరవండి:** [Co-op Translatorతో బహుభాషా అందుబాటును సాధించడం: Phi-3 Cookbookపై కేస్ స్టడీ](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [బహుభాషా నైపుణ్యాన్ని సాధించడం: Azureతో Co-op Translatorను అన్వేషించండి](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Microsoftలో తెరవండి: Co-op Translator మరియు Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## కేస్ స్టడీలు, ఇంజినీరింగ్ లోతైన విశ్లేషణలు

### కేస్ స్టడీలు

- [Co-op Translator ఉపయోగించి Markdown, చిత్ర అనువాదాలను ఆటోమేట్ చేయడం: Phi-3 Cookbook కేస్ స్టడీ](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [AI, ML ప్రారంభకుల పాఠ్యప్రణాళికలను ఒక రోజులోపు అనువదించడం](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### ఇంజినీరింగ్ లోతైన విశ్లేషణలు

- [డాక్యుమెంటేషన్ అనువాదంపై పునరాలోచన: అనువాదాలను వెర్షన్ చేయబడిన సాఫ్ట్‌వేర్ ఆస్తులుగా పరిగణించడం](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [AI అనువాదంలో విరిగిన Markdownను సరిచేయడం: ప్రొడక్షన్ పైప్‌లైన్‌ను మరింత దృఢం చేయడం](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## డాక్యుమెంటేషన్

- [డాక్యుమెంటేషన్ సైట్](https://azure.github.io/co-op-translator/)
- [మీ వర్క్‌ఫ్లోను ఎంచుకోండి](./docs/workflows.md)
- [కాన్ఫిగరేషన్](./docs/configuration.md)
- [Azure AI సెటప్](./docs/azure-ai-setup.md)
- [CLI రిఫరెన్స్](./docs/cli.md)
- [Python API](./docs/api.md)
- [MCP సర్వర్](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [README భాషల టెంప్లేట్](./docs/readme-languages-template.md)
- [మద్దతు ఉన్న భాషలు](./docs/supported-languages.md)
- [సమస్య పరిష్కారం](./docs/troubleshooting.md)

### Microsoftకు ప్రత్యేకమైన మార్గదర్శి

> [!NOTE]
> Microsoft “For Beginners” రిపాజిటరీల నిర్వహణదారుల కోసం మాత్రమే.

- [“other courses” జాబితాను నవీకరించడం](./docs/microsoft-beginners.md)

## మద్దతు ఉన్న భాషలు, క్లోనింగ్

Co-op Translator 50కి పైగా భాష, లొకేల్ కోడ్‌లకు మద్దతు ఇస్తుంది. అనువదించిన README ఫైళ్లను బ్రౌజ్ చేయడానికి, అనువాద ఆస్తులు లేకుండా రిపాజిటరీని ఎలా క్లోన్ చేయాలో చూడడానికి ఈ విభాగాన్ని విస్తరించండి.

<details>
<summary>మద్దతు ఉన్న భాషలు, sparse-checkout సూచనలను చూడండి</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[అరబిక్](../ar/README.md) | [బెంగాలీ](../bn/README.md) | [బల్గేరియన్](../bg/README.md) | [బర్మీస్ (మయన్మార్)](../my/README.md) | [చైనీస్ (సరళీకృత)](../zh-CN/README.md) | [చైనీస్ (సాంప్రదాయిక, హాంకాంగ్)](../zh-HK/README.md) | [చైనీస్ (సాంప్రదాయిక, మకావు)](../zh-MO/README.md) | [చైనీస్ (సాంప్రదాయిక, తైవాన్)](../zh-TW/README.md) | [క్రొయేషియన్](../hr/README.md) | [చెక్](../cs/README.md) | [డానిష్](../da/README.md) | [డచ్](../nl/README.md) | [ఎస్టోనియన్](../et/README.md) | [ఫిన్నిష్](../fi/README.md) | [ఫ్రెంచ్](../fr/README.md) | [జర్మన్](../de/README.md) | [గ్రీక్](../el/README.md) | [హీబ్రూ](../he/README.md) | [హిందీ](../hi/README.md) | [హంగేరియన్](../hu/README.md) | [ఇండోనేషియన్](../id/README.md) | [ఇటాలియన్](../it/README.md) | [జపనీస్](../ja/README.md) | [కన్నడ](../kn/README.md) | [ఖ్మేర్](../km/README.md) | [కొరియన్](../ko/README.md) | [లిథువేనియన్](../lt/README.md) | [మలయ్](../ms/README.md) | [మలయాళం](../ml/README.md) | [మరాఠీ](../mr/README.md) | [నేపాలీ](../ne/README.md) | [నైజీరియన్ పిడ్జిన్](../pcm/README.md) | [నార్వేజియన్](../no/README.md) | [పర్షియన్ (ఫార్సీ)](../fa/README.md) | [పోలిష్](../pl/README.md) | [పోర్చుగీస్ (బ్రెజిల్)](../pt-BR/README.md) | [పోర్చుగీస్ (పోర్చుగల్)](../pt-PT/README.md) | [పంజాబీ (గుర్ముఖీ)](../pa/README.md) | [రొమేనియన్](../ro/README.md) | [రష్యన్](../ru/README.md) | [సెర్బియన్ (సిరిలిక్)](../sr/README.md) | [స్లోవాక్](../sk/README.md) | [స్లోవేనియన్](../sl/README.md) | [స్పానిష్](../es/README.md) | [స్వాహిలి](../sw/README.md) | [స్వీడిష్](../sv/README.md) | [టగలాగ్ (ఫిలిపినో)](../tl/README.md) | [తమిళం](../ta/README.md) | [తెలుగు](./README.md) | [థాయ్](../th/README.md) | [టర్కిష్](../tr/README.md) | [ఉక్రేనియన్](../uk/README.md) | [ఉర్దూ](../ur/README.md) | [వియత్నామీస్](../vi/README.md)

> **స్థానికంగా క్లోన్ చేయాలనుకుంటున్నారా??**
>
> ఈ రిపాజిటరీలో 50కి పైగా భాషల అనువాదాలు ఉన్నాయి, ఇవి డౌన్‌లోడ్ పరిమాణాన్ని గణనీయంగా పెంచుతాయి. అనువాదాలు లేకుండా క్లోన్ చేయడానికి, స్పార్స్ చెక్‌అవుట్‌ను ఉపయోగించండి:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> దీనివల్ల చాలా వేగంగా డౌన్‌లోడ్ చేసుకుంటూ, కోర్సును పూర్తి చేయడానికి అవసరమైనవన్నీ మీకు లభిస్తాయి.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## సహకారం అందించడం

మీకు ఏదైనా భాష వచ్చా, అనువాదంలో సమస్య కనిపించిందా? [కోడింగ్ లేకుండానే మీ మొదటి సహకారం అందించండి](./CONTRIBUTING.md#your-first-contribution-no-coding-required) ఉదాహరణను పంచుకోవడం ద్వారా లేదా సూచించిన దిద్దుబాటును సమీక్షించడం ద్వారా.

అభివృద్ధి సెటప్, కోడింగ్ నియమాలు, పుల్ రిక్వెస్ట్ మార్గదర్శకాల కోసం [CONTRIBUTING.md](./CONTRIBUTING.md) చూడండి.

[![co-op-translator సహకారదారులు](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## ప్రవర్తనా నియమావళి

ఈ ప్రాజెక్ట్ అనుసరిస్తున్నది [Microsoft ఓపెన్ సోర్స్ ప్రవర్తనా నియమావళి](https://opensource.microsoft.com/codeofconduct/).
మరింత సమాచారం కోసం, చూడండి [ప్రవర్తనా నియమావళి తరచుగా అడిగే ప్రశ్నలు](https://opensource.microsoft.com/codeofconduct/faq/) లేదా సంప్రదించండి [opencode@microsoft.com](mailto:opencode@microsoft.com) అదనపు ప్రశ్నలు లేదా వ్యాఖ్యలతో.

## బాధ్యతాయుతమైన AI

పారదర్శకత గమనికలు, ప్రభావ అంచనాల వంటి సాధనాల ద్వారా మా వినియోగదారులు మా AI ఉత్పత్తులను బాధ్యతాయుతంగా ఉపయోగించడంలో సహాయం చేయడానికి, మా నేర్చుకున్న విషయాలను పంచుకోవడానికి, నమ్మకంపై ఆధారపడిన భాగస్వామ్యాలను నిర్మించడానికి Microsoft కట్టుబడి ఉంది. ఈ వనరులలో చాలా వరకు ఇక్కడ లభిస్తాయి [https://aka.ms/RAI](https://aka.ms/RAI).
బాధ్యతాయుతమైన AI పట్ల Microsoft విధానం, న్యాయం, విశ్వసనీయత మరియు భద్రత, గోప్యత మరియు రక్షణ, సమ్మిళితత్వం, పారదర్శకత, జవాబుదారీతనం అనే మా AI సూత్రాలపై ఆధారపడి ఉంటుంది.

ఈ నమూనాలో ఉపయోగించిన వాటి వంటి పెద్ద స్థాయి సహజ భాష, చిత్రం, ప్రసంగ నమూనాలు అన్యాయంగా, అవిశ్వసనీయంగా లేదా అభ్యంతరకరంగా ప్రవర్తించే అవకాశం ఉంది; దాని ఫలితంగా హాని కలగవచ్చు. దయచేసి [Azure OpenAI సేవ పారదర్శకత గమనిక](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) ప్రమాదాలు మరియు పరిమితుల గురించి తెలుసుకోవడానికి చదవండి.

ఈ ప్రమాదాలను తగ్గించడానికి సిఫార్సు చేయబడిన విధానం, హానికరమైన ప్రవర్తనను గుర్తించి నిరోధించగల భద్రతా వ్యవస్థను మీ ఆర్కిటెక్చర్‌లో చేర్చడం. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) అప్లికేషన్‌లు, సేవల్లో వినియోగదారులు సృష్టించిన మరియు AI సృష్టించిన హానికరమైన కంటెంట్‌ను గుర్తించగల స్వతంత్ర రక్షణ పొరను అందిస్తుంది. Azure AI Content Safetyలో హానికరమైన విషయాలను గుర్తించేందుకు వీలుగా టెక్స్ట్ మరియు చిత్ర APIలు ఉన్నాయి. విభిన్న మాధ్యమాల్లో హానికరమైన కంటెంట్‌ను గుర్తించే నమూనా కోడ్‌ను వీక్షించడానికి, అన్వేషించడానికి, ప్రయత్నించడానికి వీలు కల్పించే ఇంటరాక్టివ్ Content Safety Studio కూడా మా వద్ద ఉంది. కింది [త్వరిత ప్రారంభ డాక్యుమెంటేషన్](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) సేవకు అభ్యర్థనలు ఎలా పంపాలో మీకు మార్గనిర్దేశం చేస్తుంది.

మొత్తం అప్లికేషన్ పనితీరును పరిగణనలోకి తీసుకోవడం కూడా మరో అంశం. బహుళ-మాధ్యమ, బహుళ-నమూనా అప్లికేషన్‌లలో, హానికరమైన అవుట్‌పుట్‌లను సృష్టించకపోవడం సహా, మీరూ మీ వినియోగదారులూ ఆశించినట్లుగా వ్యవస్థ పనిచేయడమే పనితీరుగా మేము భావిస్తాము. మీ మొత్తం అప్లికేషన్ పనితీరును అంచనా వేయడానికి వీటిని ఉపయోగించడం ముఖ్యం: [ఉత్పాదన నాణ్యత, ప్రమాదం మరియు భద్రతా కొలమానాలు](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

మీ అభివృద్ధి వాతావరణంలో మీ AI అప్లికేషన్‌ను ఈ కింది వాటిని ఉపయోగించి మూల్యాంకనం చేయవచ్చు: [prompt flow SDK](https://microsoft.github.io/promptflow/index.html)పరీక్షా డేటాసెట్ లేదా లక్ష్యాన్ని అందిస్తే, అంతర్నిర్మిత మూల్యాంకన సాధనాలతో లేదా మీకు నచ్చిన అనుకూల మూల్యాంకన సాధనాలతో మీ జనరేటివ్ AI అప్లికేషన్ ఉత్పాదనలను పరిమాణాత్మకంగా కొలుస్తారు. మీ వ్యవస్థను మూల్యాంకనం చేయడానికి prompt flow sdkతో ప్రారంభించేందుకు, ఈ క్రింది [త్వరిత ప్రారంభ మార్గదర్శిని](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk)అనుసరించండి. మూల్యాంకనాన్ని అమలు చేసిన తర్వాత, మీరు [Azure AI Studioలో ఫలితాలను దృశ్యరూపంలో చూడవచ్చు](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## ట్రేడ్‌మార్క్‌లు

ఈ ప్రాజెక్ట్‌లో ప్రాజెక్ట్‌లు, ఉత్పత్తులు లేదా సేవల ట్రేడ్‌మార్క్‌లు లేదా లోగోలు ఉండవచ్చు. Microsoft
ట్రేడ్‌మార్క్‌లు లేదా లోగోలను అధీకృతంగా ఉపయోగించడం కింది వాటికి లోబడి ఉంటుంది మరియు తప్పనిసరిగా అనుసరించాలి
[Microsoft ట్రేడ్‌మార్క్ మరియు బ్రాండ్ మార్గదర్శకాలు](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
ఈ ప్రాజెక్ట్ యొక్క సవరించిన సంస్కరణల్లో Microsoft ట్రేడ్‌మార్క్‌లు లేదా లోగోలను ఉపయోగించడం వల్ల గందరగోళం కలగకూడదు లేదా Microsoft స్పాన్సర్‌షిప్ ఉందనే భావన కలగకూడదు.
మూడవ పక్షాల ట్రేడ్‌మార్క్‌లు లేదా లోగోల వినియోగం ఆ మూడవ పక్షాల విధానాలకు లోబడి ఉంటుంది.

## సహాయం పొందడం

ప్రాజెక్ట్ సమస్యల కోసం, ఒక [GitHub సమస్యను](https://github.com/Azure/co-op-translator/issues)తెరవండి. AI అప్లికేషన్‌లను రూపొందించడం గురించి ప్రశ్నల కోసం, Microsoft Foundry కమ్యూనిటీ ఛానెల్‌లను ఉపయోగించండి:

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Microsoft Foundry డెవలపర్ ఫోరం](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)
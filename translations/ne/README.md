# Co-op Translator

तपाईंको स्रोत परिवर्तन हुँदै जाँदा बहुभाषिक GitHub कागजातहरू अद्यावधिक राख्नुहोस्।

Co-op Translator ले स्रोत सामग्रीमा भएका परिवर्तनहरू पत्ता लगाउँछ, पुराना अनुवादहरू अद्यावधिक गर्छ, र Markdown, Jupyter नोटबुक तथा छविहरूको लिङ्क र संरचना जोगाउँछ।

**AI एजेन्ट प्रयोग गर्दै?** इन्स्टल गर्नुहोस् [Co-op Translator सीप](./docs/agents.md) रिपोजिटरीका कागजात अनुवाद गर्न, परिवर्तन भएका फाइलहरू सिङ्क गर्न र नतिजाहरू समीक्षा गर्न। धेरै भाषाहरू, लिङ्क गरिएका कागजातहरू वा बारम्बार हुने अद्यावधिकहरूका लागि दोहोर्‍याउन मिल्ने कार्यप्रवाह आवश्यक हुँदा यसको प्रयोग गर्नुहोस्।

यसबाट Markdown र नोटबुकहरू अनुवाद गर्नुहोस् **Azure OpenAI, OpenAI वा Anthropic**. छवि अनुवादको पूर्वनिर्धारित सेटिङ **Azure OpenAI मा GPT-6.1 Terra**. यसले एउटै अनुरोधमा पाठ पढेर अनुवाद गर्छ, त्यसपछि विद्यमान रेन्डररले त्यसलाई मूल छविमा राख्छ। [Terra कन्फिगर गर्नुहोस् वा Document Intelligence Read छान्नुहोस्](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Document Intelligence का प्रमाणपत्रहरू कन्फिगर गरिएको अवस्थामा, अमान्य Azure OpenAI छवि प्रतिक्रियालाई छुट्टै OCR र पाठ अनुवाद प्रयोग गरी उक्त छवि र भाषाका लागि पुनः प्रयास गरिन्छ।

> [!WARNING]
> **0.24.x बाट अपग्रेड गर्दै** — छवि प्रदायक चयन नगरिएको अवस्थामा, छवि अनुवादले अब पूरा छवि Azure OpenAI मा पठाउँछ। अपग्रेड गर्नुअघि आफ्नो Terra डिप्लोयमेन्ट कन्फिगर गर्नुहोस्, वा सेट गर्नुहोस् `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` छुट्टै OCR का लागि। अघिल्लो प्रदायकलाई अस्थायी रूपमा कायम राख्न, स्पष्ट रूपमा सेट गर्नुहोस् `azure_computer_vision` । Microsoft ले [Image Analysis 4.0 लाई 25 सेप्टेम्बर 2028 मा सेवा बन्द गर्नेछ](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options)। पाठ-मात्र चलाइने प्रक्रियाहरूमा कुनै असर पर्दैन।

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Python प्याकेज](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![कन्टेनर: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![इजाजतपत्र: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![मासिक डाउनलोडहरू](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[सुरु गर्नुहोस्](#get-started)** · **[वास्तविक रिपोजिटरीहरू हेर्नुहोस्](#see-co-op-translator-in-real-repositories)** · **[कागजात पढ्नुहोस्](https://azure.github.io/co-op-translator/)**

## नतिजा हेर्नुहोस्, त्यसपछि प्रयास गर्नुहोस्

Co-op Translator प्रयोग भएको हेर्नुहोस् **AI Agents for Beginners**: एउटै README खण्ड अङ्ग्रेजी र कोरियाली भाषामा।

| अङ्ग्रेजी | कोरियाली |
| --- | --- |
| [![अङ्ग्रेजी README: सुरु गर्ने तरिका](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![कोरियाली README: सुरु गर्ने तरिका](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[अङ्ग्रेजी स्रोत](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [कोरियाली अनुवाद](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[सानो अनुवाद उदाहरण प्रयास गर्नुहोस्](./docs/first-translation.md)**: प्रमाणपत्रहरूबिना दुईवटा Markdown फाइलको पूर्वावलोकन गर्नुहोस्, तिनलाई अनुवाद गर्नुहोस्, स्रोत सम्पादन गर्नुहोस्, र अनुवादको भिन्नता तथा समीक्षा नतिजा हेर्नुहोस्।

CLI ले परिवर्तन भएका फाइलहरू अद्यावधिक गर्छ र अपरिवर्तित अनुवादहरू छोड्छ।

**अनुवादहरू हातैले सम्पादन गर्दै?** स्रोत परिवर्तन हुँदा, पूर्वनिर्धारित CLI र Actions कार्यप्रवाहले प्रभावित फाइललाई पूरै पुनः अनुवाद गर्छ र तपाईंको शब्दावलीलाई अधिलेखन गर्न सक्छ। मर्ज गर्नुअघि प्रत्येक अद्यावधिक समीक्षा गर्नुहोस्। Markdown ब्लक तहमा स्वीकृत मानव सम्पादनहरू जोगाउन वैकल्पिक [Python API अनुवाद अवस्था प्रदायक](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Python एकीकरणहरूले छुट्टै विकल्प रोज्न सक्छन् [Markdown पुनःप्राप्तिका लागि Azure डिप्लोयमेन्ट](./docs/api.md#configure-markdown-recovery-models).

## Co-op Translator किन?

मोडेलले पाठ फर्काएपछि अनुवाद पूरा हुँदैन। रिपोजिटरी-स्तरका कागजातहरू हरेक स्रोत परिवर्तनपछि पूर्ण, सहज रूपमा नेभिगेट गर्न सकिने र सिङ्कमा रहनुपर्छ।

| समस्या | Co-op Translator ले गर्ने सहयोग |
| --- | --- |
| स्रोत सामग्री निरन्तर परिवर्तन भइरहन्छ | स्रोत ह्यास र भाषा-विशिष्ट मेटाडेटाले पुराना फाइलहरू पहिचान गर्छन् र अपरिवर्तित अनुवादहरू छोड्छन्। |
| लामा कागजातहरू एउटा भरपर्दो मोडेल प्रतिक्रियामा अटाउँदैनन् | Markdown लाई व्यवस्थापनयोग्य भागमा विभाजन गरिन्छ; असफल खण्डहरूका लागि पुनः प्रयास र पुनः खण्डीकरण गरिन्छ। |
| मोडेलहरूले Markdown संरचना वा गन्तव्यहरू बदल्न सक्छन् | संरचना जाँच र पार्सरमा आधारित सुरक्षाले Markdown URL, कोड र Markdown संरचना जोगाउँछ। |
| लिङ्कहरूले अनुवाद गरिएको रिपोजिटरी ट्रीलाई पछ्याउनुपर्छ | Markdown, नोटबुक, छवि र README फाइलका सापेक्ष लिङ्कहरू यसअनुसार पुनर्लेखन गरिन्छ `translations/<lang>/...`. |
| रिपोजिटरीमा गद्य मात्र हुँदैन | एउटै कार्यप्रवाहले Markdown, Jupyter नोटबुक, छविको पाठ र रिपोजिटरी-स्तरको समीक्षा सम्हाल्न सक्छ। |

## वास्तविक रिपोजिटरीहरूमा Co-op Translator प्रयोग भएको हेर्नुहोस्

Co-op Translator Microsoft का खुला-स्रोत सिकाइ रिपोजिटरीहरूमा प्रयोग गरिएको छ, जहाँ पाठ, कोड नमुना, लिङ्क, नोटबुक र सहयोगी सम्पत्तिहरू समावेश छन्।

| रिपोजिटरी | अनुवादहरू |
| --- | --- |
| [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | [अनुवादहरू ब्राउज गर्नुहोस्](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | [अनुवादहरू ब्राउज गर्नुहोस्](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) | [अनुवादहरू ब्राउज गर्नुहोस्](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>थप बहुभाषिक Microsoft सिकाइ रिपोजिटरीहरू अन्वेषण गर्नुहोस्</summary>

- [LangChain4j for Beginners](https://github.com/microsoft/LangChain4j-for-Beginners)
- [AZD for Beginners](https://github.com/microsoft/AZD-for-beginners)
- [Edge AI for Beginners](https://github.com/microsoft/edgeai-for-beginners)
- [Building AI Agents from Zero to Production](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [MCP Server and PostgreSQL Sample - Retail Sales Analysis](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [Generative AI for Beginners using .NET](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [Generative AI for Beginners using Java](https://github.com/microsoft/generative-ai-for-beginners-java)
- [ML for Beginners](https://aka.ms/ml-beginners)
- [Data Science for Beginners](https://aka.ms/datascience-beginners)
- [AI for Beginners](https://aka.ms/ai-beginners)
- [Cybersecurity for Beginners](https://github.com/microsoft/Security-101)
- [Web Dev for Beginners](https://aka.ms/webdev-beginners)
- [IoT for Beginners](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## सुरु गर्नुहोस्

Co-op Translator इन्स्टल गर्नुहोस् र प्रदायकका प्रमाणपत्रहरू कन्फिगर नगरी कामको पूर्वावलोकन गर्नुहोस्:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

कन्फिगर गर्नुहोस् [Azure OpenAI, OpenAI वा Anthropic का प्रमाणपत्रहरू](./docs/configuration.md)त्यसपछि अनुवाद र नियतात्मक समीक्षा चलाउनुहोस्:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

पहिलो पटक चलाउँदा, सुरु गर्नुहोस् [आफ्नो कार्यप्रवाह छान्नुहोस्](./docs/workflows.md)। यसले स्थानीय अनुवाद, Python स्वचालन, GitHub Actions, कन्टेनर, र एजेन्ट वा सम्पादक एकीकरणको तुलना गर्छ।

अनुकूलित अनुवाद फोल्डर भएका कागजात साइटहरूका लागि, यसलाई प्रयोग गर्नुहोस्
`translate -r docs --translations-dir i18n -l "ko" -md` लेख्न
`docs/i18n/ko/`। हेर्नुहोस् [CLI सन्दर्भ](./docs/cli.md#common-examples) पथसम्बन्धी नियमहरूका लागि।

ठूला पाठ समूहहरूका लागि, यसलाई प्रयोग गर्नुहोस् `translate -l "ko ja" -md --concurrency 4` एकैपटक चारवटासम्म फाइल/भाषा अनुवाद प्रक्रिया गर्न। पूर्वनिर्धारित मान एक हो। हेर्नुहोस् [पाठ समवर्तीता](./docs/cli.md#text-concurrency) दायरा र प्रयोगका लागि।

पहिले अनुवाद पुल अनुरोध चाहनुहुन्छ? पालना गर्नुहोस् [तपाईंको पहिलो README अनुवाद PR](./docs/github-actions.md#your-first-readme-translation-pr): एउटा भाषा छान्नुहोस्, कामको पूर्वावलोकन गर्नुहोस्, त्यसपछि मर्ज गर्नुअघि README अनुवाद तयार पारेर समीक्षा गर्नुहोस्। छवि सेवा सेटअप आवश्यक छैन।

## यसले कसरी काम गर्छ

1. **योजना बनाउनुहोस्:** रिपोजिटरी स्क्यान गर्नुहोस्, भाषा कोडहरू सामान्यीकरण गर्नुहोस्, र नयाँ वा पुरानो स्रोत सामग्री पहिचान गर्नुहोस्।
2. **अनुवाद गर्नुहोस्:** कन्फिगर गरिएका प्रदायकहरू प्रयोग गरी Markdown, नोटबुक सेल र छविको पाठ प्रक्रिया गर्नुहोस्। MCP होस्ट एजेन्टहरूले Markdown र नोटबुकका खण्डहरू अनुवाद गर्न सक्छन्।
3. **संरचना जोगाउनुहोस्:** कोड र URL गन्तव्यहरू सुरक्षित गर्नुहोस्, त्यसपछि अनुवाद गरिएको रिपोजिटरी ट्रीका लागि सापेक्ष पथहरू पुनर्लेखन गर्नुहोस्।
4. **ट्र्याक र समीक्षा गर्नुहोस्:** भाषा-विशिष्ट मेटाडेटा सुरक्षित गर्नुहोस्, ताकि पछिल्ला पटक चलाउँदा अपरिवर्तित फाइलहरू छोड्न र हराएका, पुराना वा संरचनात्मक रूपमा अपूर्ण अनुवादहरू देखाउन सकियोस्।

अनुवाद गरिएको सामग्री रिपोजिटरीमै रहन्छ, जहाँ यसको समीक्षा, संस्करण व्यवस्थापन र स्रोतसँगै अद्यावधिक गर्न सकिन्छ।

स्रोत फाइल र नोटबुक सेलहरूले अब SHA-256 प्रयोग गर्छन्। अपग्रेड गर्दा, पुरानो MD5 मेटाडेटाले एकपटकका लागि अनुवादहरूलाई पुरानो ठहराउँछ। प्रभावित फाइलहरूको पूर्वावलोकन गर्नुहोस् `translate -l "ko" -md --dry-run` शुल्क लाग्ने अनुवादको समूह चलाउनुअघि।

भाषा-विशिष्ट मेटाडेटाले अनुवादको ताजापन ट्र्याक गर्छ; यसबारे थप पढ्नुहोस् [संस्करणित सफ्टवेयर सम्पत्तिका रूपमा अनुवाद व्यवस्थापन गर्ने](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## आफ्नो इन्टरफेस छान्नुहोस्

| इन्टरफेस | कसका लागि उपयुक्त | मार्गदर्शिका |
| --- | --- | --- |
| CLI | स्थानीय रिपोजिटरी कार्य र स्क्रिप्टहरू | [CLI सन्दर्भ](./docs/cli.md) |
| Python API | एप्लिकेसन र अनुकूलित स्वचालन | [Python API](./docs/api.md) |
| MCP सर्भर | एजेन्ट र सम्पादकका कार्यप्रवाह, जसमा होस्ट-एजेन्टबाट Markdown र नोटबुकका खण्डहरू अनुवाद गर्ने कामसमेत समावेश छ | [MCP सर्भर](./docs/mcp.md) |
| GitHub Actions | CI मा रिपोजिटरी अनुवाद | [GitHub Actions](./docs/github-actions.md) |
| कन्टेनर | अलग्गै वा दोहोर्‍याउन मिल्ने CLI सञ्चालन | [छिटो सञ्चालन](#container) |

### कन्टेनर

Bash वा Zsh प्रयोग गरी कन्टेनर छिटो चलाउनुहोस्:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

PowerShell प्रयोग गरी कन्टेनर छिटो चलाउनुहोस्:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Microsoft द्वारा विशेष रूपमा प्रस्तुत

- **Microsoft को The Future of AI शृङ्खला:** [Co-op Translator मार्फत विश्वव्यापी सहकार्य सम्भव बनाउनुहोस्: Azure AI Foundry प्रयोग गरी Markdown र छवि अनुवाद स्वचालित गर्नुहोस्](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Microsoft मा हेर्नुहोस्:** [Co-op Translator मार्फत बहुभाषिक पहुँच विस्तार: Phi-3 Cookbook सम्बन्धी केस स्टडी](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [बहुभाषिक अनुवादमा दक्षता हासिल गर्नुहोस्: Azure सहित Co-op Translator अन्वेषण गर्नुहोस्](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Microsoft मा हेर्नुहोस्: Co-op Translator र Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## केस स्टडी र इन्जिनियरिङका गहन विश्लेषण

### केस स्टडीहरू

- [Co-op Translator प्रयोग गरी Markdown र छवि अनुवाद स्वचालित गर्नुहोस्: Phi-3 Cookbook केस स्टडी](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [AI र ML for Beginners का पाठ्यक्रम एक दिनभन्दा कम समयमा अनुवाद गर्दै](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### इन्जिनियरिङका गहन विश्लेषण

- [कागजात अनुवादबारे नयाँ सोच: अनुवादहरूलाई संस्करणित सफ्टवेयर सम्पत्तिका रूपमा लिनु](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [AI अनुवादमा बिग्रिएको Markdown सुधार: उत्पादन पाइपलाइनलाई अझ बलियो बनाउनु](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## कागजात

- [कागजात साइट](https://azure.github.io/co-op-translator/)
- [आफ्नो कार्यप्रवाह छान्नुहोस्](./docs/workflows.md)
- [कन्फिगरेसन](./docs/configuration.md)
- [Azure AI सेटअप](./docs/azure-ai-setup.md)
- [CLI सन्दर्भ](./docs/cli.md)
- [Python API](./docs/api.md)
- [MCP सर्भर](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [README भाषा टेम्प्लेट](./docs/readme-languages-template.md)
- [समर्थित भाषाहरू](./docs/supported-languages.md)
- [समस्या निवारण](./docs/troubleshooting.md)

### Microsoft-विशिष्ट मार्गदर्शिका

> [!NOTE]
> Microsoft का “For Beginners” रिपोजिटरीका अनुरक्षकहरूका लागि मात्र।

- [“अन्य पाठ्यक्रमहरू” सूची अद्यावधिक गर्दै](./docs/microsoft-beginners.md)

## समर्थित भाषाहरू र क्लोन गर्ने तरिका

Co-op Translator ले ५० भन्दा बढी भाषा र लोकेल कोडहरू समर्थन गर्छ। अनुवाद गरिएका README फाइलहरू हेर्न र अनुवाद सम्पत्ति बिना रिपोजिटरी कसरी क्लोन गर्ने भन्ने जान्न यो खण्ड विस्तार गर्नुहोस्।

<details>
<summary>समर्थित भाषाहरू र sparse-checkout निर्देशनहरू हेर्नुहोस्</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[अरबी](../ar/README.md) | [बङ्गाली](../bn/README.md) | [बुल्गेरियाली](../bg/README.md) | [बर्मी (म्यानमार)](../my/README.md) | [चिनियाँ (सरलीकृत)](../zh-CN/README.md) | [चिनियाँ (परम्परागत, हङकङ)](../zh-HK/README.md) | [चिनियाँ (परम्परागत, मकाउ)](../zh-MO/README.md) | [चिनियाँ (परम्परागत, ताइवान)](../zh-TW/README.md) | [क्रोएसियाली](../hr/README.md) | [चेक](../cs/README.md) | [डेनिस](../da/README.md) | [डच](../nl/README.md) | [इस्टोनियाली](../et/README.md) | [फिनिस](../fi/README.md) | [फ्रान्सेली](../fr/README.md) | [जर्मन](../de/README.md) | [ग्रीक](../el/README.md) | [हिब्रु](../he/README.md) | [हिन्दी](../hi/README.md) | [हङ्गेरियाली](../hu/README.md) | [इन्डोनेसियाली](../id/README.md) | [इटालेली](../it/README.md) | [जापानी](../ja/README.md) | [कन्नड](../kn/README.md) | [खमेर](../km/README.md) | [कोरियाली](../ko/README.md) | [लिथुआनियाली](../lt/README.md) | [मलाय](../ms/README.md) | [मलयालम](../ml/README.md) | [मराठी](../mr/README.md) | [नेपाली](./README.md) | [नाइजेरियाली पिड्जिन](../pcm/README.md) | [नर्वेजियाली](../no/README.md) | [फारसी (फारसी)](../fa/README.md) | [पोलिस](../pl/README.md) | [पोर्चुगाली (ब्राजिल)](../pt-BR/README.md) | [पोर्चुगाली (पोर्चुगल)](../pt-PT/README.md) | [पञ्जाबी (गुरुमुखी)](../pa/README.md) | [रोमानियाली](../ro/README.md) | [रुसी](../ru/README.md) | [सर्बियाली (सिरिलिक)](../sr/README.md) | [स्लोभाक](../sk/README.md) | [स्लोभेनियाली](../sl/README.md) | [स्पेनी](../es/README.md) | [स्वाहिली](../sw/README.md) | [स्विडिस](../sv/README.md) | [टागालोग (फिलिपिनो)](../tl/README.md) | [तमिल](../ta/README.md) | [तेलुगु](../te/README.md) | [थाई](../th/README.md) | [टर्किश](../tr/README.md) | [युक्रेनी](../uk/README.md) | [उर्दू](../ur/README.md) | [भियतनामी](../vi/README.md)

> **स्थानीय रूपमा क्लोन गर्न चाहनुहुन्छ??**
>
> यस रिपोजिटरीमा ५० भन्दा बढी भाषाका अनुवादहरू छन्, जसले डाउनलोडको आकार उल्लेखनीय रूपमा बढाउँछ। अनुवादहरूबिना क्लोन गर्न, sparse checkout प्रयोग गर्नुहोस्:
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
> यसले तपाईंलाई पाठ्यक्रम पूरा गर्न आवश्यक सबै सामग्री धेरै छिटो डाउनलोड गरेर उपलब्ध गराउँछ।
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## योगदान

कुनै भाषा जान्नुहुन्छ र अनुवादमा समस्या देख्नुभयो? [कोडिङ नगरी आफ्नो पहिलो योगदान गर्नुहोस्](./CONTRIBUTING.md#your-first-contribution-no-coding-required) उदाहरण साझा गरेर वा सुझाइएको सुधारको समीक्षा गरेर।

हेर्नुहोस् [CONTRIBUTING.md](./CONTRIBUTING.md) विकास वातावरण सेटअप, कोडिङका नियमहरू, र पुल अनुरोधसम्बन्धी मार्गदर्शनका लागि।

[![co-op-translator का योगदानकर्ताहरू](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## आचारसंहिता

यस परियोजनाले अपनाएको छ [Microsoft को खुला स्रोत आचारसंहिता](https://opensource.microsoft.com/codeofconduct/).
थप जानकारीका लागि हेर्नुहोस् [आचारसंहितासम्बन्धी बारम्बार सोधिने प्रश्नहरू](https://opensource.microsoft.com/codeofconduct/faq/) वा सम्पर्क गर्नुहोस् [opencode@microsoft.com](mailto:opencode@microsoft.com) थप प्रश्न वा टिप्पणीहरूका लागि।

## जिम्मेवार एआई

Microsoft आफ्ना ग्राहकहरूलाई आफ्ना एआई उत्पादनहरू जिम्मेवारीपूर्वक प्रयोग गर्न मद्दत गर्न, आफूले सिकेका कुरा साझा गर्न, र पारदर्शिता नोट तथा प्रभाव मूल्याङ्कनजस्ता उपकरणमार्फत विश्वासमा आधारित साझेदारी निर्माण गर्न प्रतिबद्ध छ। यीमध्ये धेरै स्रोतहरू यहाँ उपलब्ध छन् [https://aka.ms/RAI](https://aka.ms/RAI).
जिम्मेवार एआईप्रति Microsoft को दृष्टिकोण निष्पक्षता, विश्वसनीयता र सुरक्षा, गोपनीयता र सुरक्षा, समावेशिता, पारदर्शिता तथा जवाफदेहितासम्बन्धी हाम्रा एआई सिद्धान्तमा आधारित छ।

यस नमुनामा प्रयोग गरिएका जस्ता ठूला स्तरका प्राकृतिक भाषा, छवि र वाणी मोडेलहरू अनुचित, अविश्वसनीय वा आपत्तिजनक तरिकाले व्यवहार गर्न सक्छन्, जसले हानि निम्त्याउन सक्छ। कृपया परामर्श गर्नुहोस् [Azure OpenAI सेवाको पारदर्शिता टिप्पणी](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) जोखिम र सीमितताहरूबारे जानकारी प्राप्त गर्न।

यी जोखिमहरू न्यूनीकरण गर्ने सिफारिस गरिएको तरिका भनेको हानिकारक व्यवहार पत्ता लगाउन र रोक्न सक्ने सुरक्षा प्रणालीलाई आफ्नो आर्किटेक्चरमा समावेश गर्नु हो। [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) अनुप्रयोग र सेवाहरूमा प्रयोगकर्ताद्वारा सिर्जना गरिएको र एआईद्वारा सिर्जना गरिएको हानिकारक सामग्री पत्ता लगाउन सक्ने स्वतन्त्र सुरक्षा तह उपलब्ध गराउँछ। Azure AI Content Safety मा हानिकारक सामग्री पत्ता लगाउन दिने पाठ र छवि API हरू समावेश छन्। विभिन्न माध्यममा हानिकारक सामग्री पत्ता लगाउनका लागि नमुना कोड हेर्न, अन्वेषण गर्न र चलाएर हेर्न सकिने अन्तरक्रियात्मक Content Safety Studio पनि उपलब्ध छ। निम्न [द्रुत सुरुआतसम्बन्धी कागजातले](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) सेवामा अनुरोधहरू पठाउने प्रक्रियामा मार्गदर्शन गर्छ।

विचार गर्नुपर्ने अर्को पक्ष समग्र अनुप्रयोगको कार्यसम्पादन हो। बहु-मोडल र बहु-मोडेल अनुप्रयोगहरूमा, प्रणालीले तपाईं र तपाईंका प्रयोगकर्ताहरूको अपेक्षाअनुसार काम गर्नु—हानिकारक आउटपुट नबनाउनुसमेत—लाई हामी कार्यसम्पादन मान्छौँ। आफ्नो समग्र अनुप्रयोगको कार्यसम्पादन मूल्याङ्कन गर्न महत्त्वपूर्ण हुन्छ, जसका लागि प्रयोग गर्नुहोस् [उत्पादनको गुणस्तर र जोखिम तथा सुरक्षा मापनहरू](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

तपाईं आफ्नो विकास वातावरणमा आफ्नो एआई अनुप्रयोगको मूल्याङ्कन गर्न सक्नुहुन्छ [prompt flow SDK](https://microsoft.github.io/promptflow/index.html). परीक्षण डेटासेट वा लक्ष्य दिएपछि, तपाईंको जनरेटिभ एआई अनुप्रयोगले सिर्जना गरेका परिणामहरूलाई अन्तर्निर्मित मूल्याङ्कनकर्ता वा तपाईंले रोजेका आफू अनुकूल मूल्याङ्कनकर्ताहरू प्रयोग गरेर परिमाणात्मक रूपमा मापन गरिन्छ। prompt flow sdk प्रयोग गरी आफ्नो प्रणालीको मूल्याङ्कन सुरु गर्न, तपाईंले पालना गर्न सक्नुहुन्छ [द्रुत सुरुआत मार्गदर्शिका](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). मूल्याङ्कन चलाइसकेपछि, तपाईं [Azure AI Studio मा नतिजाहरू दृश्यात्मक रूपमा हेर्न सक्नुहुन्छ](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## ट्रेडमार्कहरू

यस परियोजनामा परियोजना, उत्पादन वा सेवाहरूका ट्रेडमार्क वा लोगोहरू हुन सक्छन्। Microsoft का
ट्रेडमार्क वा लोगोहरूको अधिकृत प्रयोग Microsoft का
[ट्रेडमार्क तथा ब्रान्डसम्बन्धी दिशानिर्देशहरू](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
अनुसार हुनुपर्छ। यस परियोजनाका परिमार्जित संस्करणहरूमा Microsoft का ट्रेडमार्क वा लोगोहरू प्रयोग गर्दा भ्रम सिर्जना हुनु वा Microsoft ले समर्थन गरेको भन्ने सङ्केत हुनु हुँदैन।
तेस्रो पक्षका ट्रेडमार्क वा लोगोहरूको कुनै पनि प्रयोग ती तेस्रो पक्षका नीतिहरूको अधीनमा हुन्छ।

## मद्दत प्राप्त गर्नुहोस्

परियोजनासम्बन्धी समस्याका लागि [GitHub issue खोल्नुहोस्](https://github.com/Azure/co-op-translator/issues)। एआई अनुप्रयोगहरू निर्माण गर्नेबारे प्रश्नहरूका लागि Microsoft Foundry का सामुदायिक च्यानलहरू प्रयोग गर्नुहोस्:

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Microsoft Foundry Developer Forum](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)
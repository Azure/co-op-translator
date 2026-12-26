# Co-op Translator

आपके स्रोत में बदलाव होने पर बहुभाषी GitHub दस्तावेज़ों को अद्यतन रखें।

Co-op Translator स्रोत सामग्री में हुए बदलावों का पता लगाता है, पुरानी अनुवादित सामग्री को अद्यतन करता है, और Markdown, Jupyter नोटबुक तथा छवियों के लिंक और संरचना को सुरक्षित रखता है।

**AI एजेंट का उपयोग करना?** इंस्टॉल करें [Co-op Translator skill](./docs/agents.md) रिपॉज़िटरी दस्तावेज़ों का अनुवाद करने, बदली हुई फ़ाइलों को सिंक करने और परिणामों की समीक्षा करने के लिए। जब कई भाषाओं, लिंक किए गए दस्तावेज़ों या बार-बार होने वाले अपडेट के लिए दोहराई जा सकने वाली कार्यप्रणाली की ज़रूरत हो, तो इसका उपयोग करें।

इनके साथ Markdown और नोटबुक का अनुवाद करें **Azure OpenAI, OpenAI या Anthropic**. छवि अनुवाद के लिए डिफ़ॉल्ट रूप से उपयोग होता है **Azure OpenAI पर GPT-6.1 Terra**. यह एक ही अनुरोध में पाठ को पढ़ता और अनुवाद करता है, फिर मौजूदा रेंडरर उसे मूल छवि पर रखता है। [Terra कॉन्फ़िगर करें या Document Intelligence Read चुनें](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Document Intelligence क्रेडेंशियल कॉन्फ़िगर होने पर, अमान्य Azure OpenAI छवि प्रतिक्रिया के मामले में उस छवि और भाषा के लिए अलग-अलग OCR और पाठ अनुवाद का उपयोग करके फिर से प्रयास किया जाता है।

> [!WARNING]
> **0.24.x से अपग्रेड करना** — कोई छवि प्रदाता न चुने जाने पर, छवि रन अब पूरी छवि Azure OpenAI को भेजते हैं। अपग्रेड करने से पहले अपना Terra डिप्लॉयमेंट कॉन्फ़िगर करें, या अलग-अलग OCR के लिए सेट करें `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` । पिछले प्रदाता को अस्थायी रूप से बनाए रखने के लिए, स्पष्ट रूप से सेट करें `azure_computer_vision` । Microsoft [25 सितंबर, 2028 को Image Analysis 4.0 को सेवा से हटाएगा](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options)केवल-पाठ वाले रन प्रभावित नहीं होते।

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Python पैकेज](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![कंटेनर: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![लाइसेंस: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![मासिक डाउनलोड](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[शुरू करें](#get-started)** · **[वास्तविक रिपॉज़िटरी देखें](#see-co-op-translator-in-real-repositories)** · **[दस्तावेज़ पढ़ें](https://azure.github.io/co-op-translator/)**

## परिणाम देखें, फिर आज़माएँ

Co-op Translator को यहाँ उपयोग में देखें **शुरुआती लोगों के लिए AI एजेंट**: अंग्रेज़ी और कोरियाई में एक ही README अनुभाग।

| अंग्रेज़ी | कोरियाई |
| --- | --- |
| [![अंग्रेज़ी README: शुरुआत करना](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![कोरियाई README: शुरुआत करना](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[अंग्रेज़ी स्रोत](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [कोरियाई अनुवाद](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[अनुवाद का छोटा उदाहरण आज़माएँ](./docs/first-translation.md)**: क्रेडेंशियल के बिना दो Markdown फ़ाइलों का पूर्वावलोकन करें, उनका अनुवाद करें, स्रोत संपादित करें और अनुवाद में हुए बदलावों तथा समीक्षा परिणामों को देखें।

CLI बदली हुई फ़ाइलों को अपडेट करता है और अपरिवर्तित अनुवादों को छोड़ देता है।

**अनुवादों को हाथ से संपादित करना?** स्रोत में बदलाव होने पर, डिफ़ॉल्ट CLI और Actions वर्कफ़्लो प्रभावित पूरी फ़ाइल का फिर से अनुवाद करते हैं और आपके लिखे पाठ को बदल सकते हैं। मर्ज करने से पहले हर अपडेट की समीक्षा करें। Markdown ब्लॉक स्तर पर स्वीकृत मानवीय संपादनों को बनाए रखने के लिए एक वैकल्पिक [Python API अनुवाद स्थिति प्रदाता](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Python इंटीग्रेशन अलग से चुन सकते हैं [Markdown रिकवरी के लिए Azure डिप्लॉयमेंट](./docs/api.md#configure-markdown-recovery-models).

## Co-op Translator क्यों?

मॉडल द्वारा पाठ लौटाने पर अनुवाद पूरा नहीं होता। रिपॉज़िटरी-स्तर के दस्तावेज़ों को हर स्रोत बदलाव के बाद पूर्ण, आसानी से नेविगेट करने योग्य और सिंक्रनाइज़ रहना चाहिए।

| समस्या | Co-op Translator किस तरह मदद करता है |
| --- | --- |
| स्रोत सामग्री में लगातार बदलाव होते रहते हैं | स्रोत हैश और भाषा-विशिष्ट मेटाडेटा पुरानी फ़ाइलों की पहचान करते हैं और अपरिवर्तित अनुवादों को छोड़ देते हैं। |
| लंबे दस्तावेज़ एक भरोसेमंद मॉडल प्रतिक्रिया में समा नहीं पाते | Markdown को संभालने योग्य हिस्सों में बाँटा जाता है; विफल अनुभागों के लिए फिर से प्रयास और दोबारा हिस्सों में बाँटने की सुविधा है। |
| मॉडल Markdown की संरचना या लिंक के गंतव्य बदल सकते हैं | संरचना जाँच और पार्सर-आधारित सुरक्षा Markdown URL, कोड और संरचना को सुरक्षित रखती है। |
| लिंक को अनुवादित रिपॉज़िटरी ट्री के अनुरूप होना चाहिए | Markdown, नोटबुक, छवियों और README फ़ाइलों के सापेक्ष लिंक फिर से लिखे जाते हैं ताकि वे इसके लिए सही हों `translations/<lang>/...`. |
| रिपॉज़िटरी में केवल गद्य ही नहीं होता | एक ही वर्कफ़्लो Markdown, Jupyter नोटबुक, छवियों के पाठ और रिपॉज़िटरी-स्तर की समीक्षा संभाल सकता है। |

## वास्तविक रिपॉज़िटरी में Co-op Translator देखें

Co-op Translator का उपयोग Microsoft के उन ओपन-सोर्स शिक्षण रिपॉज़िटरी में किया गया है जिनमें पाठ, कोड नमूने, लिंक, नोटबुक और सहायक सामग्री शामिल हैं।

| रिपॉज़िटरी | अनुवाद |
| --- | --- |
| [शुरुआती लोगों के लिए AI एजेंट](https://github.com/microsoft/ai-agents-for-beginners) | [अनुवाद ब्राउज़ करें](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [शुरुआती लोगों के लिए जनरेटिव AI](https://github.com/microsoft/generative-ai-for-beginners) | [अनुवाद ब्राउज़ करें](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [शुरुआती लोगों के लिए MCP](https://github.com/microsoft/mcp-for-beginners) | [अनुवाद ब्राउज़ करें](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Microsoft के और बहुभाषी शिक्षण रिपॉज़िटरी देखें</summary>

- [शुरुआती लोगों के लिए LangChain4j](https://github.com/microsoft/LangChain4j-for-Beginners)
- [शुरुआती लोगों के लिए AZD](https://github.com/microsoft/AZD-for-beginners)
- [शुरुआती लोगों के लिए Edge AI](https://github.com/microsoft/edgeai-for-beginners)
- [शुरुआत से प्रोडक्शन तक AI एजेंट बनाना](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [MCP सर्वर और PostgreSQL नमूना - खुदरा बिक्री विश्लेषण](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [.NET के साथ शुरुआती लोगों के लिए जनरेटिव AI](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [Java के साथ शुरुआती लोगों के लिए जनरेटिव AI](https://github.com/microsoft/generative-ai-for-beginners-java)
- [शुरुआती लोगों के लिए ML](https://aka.ms/ml-beginners)
- [शुरुआती लोगों के लिए डेटा साइंस](https://aka.ms/datascience-beginners)
- [शुरुआती लोगों के लिए AI](https://aka.ms/ai-beginners)
- [शुरुआती लोगों के लिए साइबर सुरक्षा](https://github.com/microsoft/Security-101)
- [शुरुआती लोगों के लिए वेब डेवलपमेंट](https://aka.ms/webdev-beginners)
- [शुरुआती लोगों के लिए IoT](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## शुरू करें

Co-op Translator इंस्टॉल करें और प्रदाता क्रेडेंशियल कॉन्फ़िगर किए बिना काम का पूर्वावलोकन करें:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

कॉन्फ़िगर करें [Azure OpenAI, OpenAI या Anthropic क्रेडेंशियल](./docs/configuration.md)फिर अनुवाद और नियतात्मक समीक्षा चलाएँ:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

पहली बार चलाने के लिए, शुरुआत करें [अपना वर्कफ़्लो चुनें](./docs/workflows.md)। यह स्थानीय अनुवाद, Python स्वचालन, GitHub Actions, कंटेनर और एजेंट या एडिटर इंटीग्रेशन की तुलना करता है।

कस्टम अनुवाद फ़ोल्डर वाली दस्तावेज़ीकरण साइटों के लिए, उपयोग करें
`translate -r docs --translations-dir i18n -l "ko" -md` में लिखने के लिए
`docs/i18n/ko/`। देखें [CLI संदर्भ](./docs/cli.md#common-examples) पाथ संबंधी नियमों के लिए।

पाठ के बड़े बैच के लिए उपयोग करें `translate -l "ko ja" -md --concurrency 4` एक बार में अधिकतम चार फ़ाइल/भाषा अनुवादों को संसाधित करने के लिए। डिफ़ॉल्ट संख्या एक है। देखें [पाठ समवर्तीता](./docs/cli.md#text-concurrency) दायरे और उपयोग के बारे में जानकारी के लिए।

क्या आप पहले अनुवाद का pull request चाहते हैं? यह प्रक्रिया अपनाएँ [आपका पहला README अनुवाद PR](./docs/github-actions.md#your-first-readme-translation-pr): एक भाषा चुनें, काम का पूर्वावलोकन करें, फिर मर्ज करने से पहले README का अनुवाद तैयार करें और उसकी समीक्षा करें। छवि सेवा सेटअप की ज़रूरत नहीं है।

## यह कैसे काम करता है

1. **योजना बनाएँ:** रिपॉज़िटरी स्कैन करें, भाषा कोड सामान्यीकृत करें और नई या पुरानी स्रोत सामग्री की पहचान करें।
2. **अनुवाद करें:** कॉन्फ़िगर किए गए प्रदाताओं की मदद से Markdown, नोटबुक सेल और छवि पाठ संसाधित करें। MCP होस्ट एजेंट Markdown और नोटबुक के हिस्सों का अनुवाद कर सकते हैं।
3. **संरचना सुरक्षित रखें:** कोड और URL के गंतव्यों की सुरक्षा करें, फिर अनुवादित रिपॉज़िटरी ट्री के लिए सापेक्ष पाथ फिर से लिखें।
4. **ट्रैक करें और समीक्षा करें:** भाषा-विशिष्ट मेटाडेटा सहेजें ताकि बाद के रन अपरिवर्तित फ़ाइलों को छोड़ सकें और अनुपलब्ध, पुरानी या संरचनात्मक रूप से अधूरी अनुवादित सामग्री की रिपोर्ट दे सकें।

अनुवादित सामग्री रिपॉज़िटरी में रहती है, जहाँ उसकी समीक्षा की जा सकती है, उसे संस्करणबद्ध किया जा सकता है और स्रोत के साथ अपडेट किया जा सकता है।

स्रोत फ़ाइलों और नोटबुक सेल के लिए अब SHA-256 का उपयोग होता है। अपग्रेड करने पर, पुराना MD5 मेटाडेटा एक बार के लिए अनुवादों को पुराना चिह्नित करता है। भुगतान वाले अनुवाद बैच को चलाने से पहले प्रभावित फ़ाइलों का पूर्वावलोकन करें `translate -l "ko" -md --dry-run` ।

भाषा-विशिष्ट मेटाडेटा अनुवाद की नवीनता को ट्रैक करता है; इसके बारे में और पढ़ें [अनुवादों को संस्करणबद्ध सॉफ़्टवेयर आर्टिफ़ैक्ट के रूप में प्रबंधित करना](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## अपना इंटरफ़ेस चुनें

| इंटरफ़ेस | इनके लिए सबसे उपयुक्त | मार्गदर्शिका |
| --- | --- | --- |
| CLI | स्थानीय रिपॉज़िटरी का काम और स्क्रिप्ट | [CLI संदर्भ](./docs/cli.md) |
| Python API | एप्लिकेशन और कस्टम स्वचालन | [Python API](./docs/api.md) |
| MCP सर्वर | एजेंट और एडिटर वर्कफ़्लो, जिसमें होस्ट-एजेंट द्वारा Markdown और नोटबुक के हिस्सों का अनुवाद भी शामिल है | [MCP सर्वर](./docs/mcp.md) |
| GitHub Actions | CI में रिपॉज़िटरी अनुवाद | [GitHub Actions](./docs/github-actions.md) |
| कंटेनर | अलग-थलग या दोहराए जा सकने वाले CLI रन | [त्वरित रन](#container) |

### कंटेनर

Bash या Zsh के साथ कंटेनर का त्वरित रन:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

PowerShell के साथ कंटेनर का त्वरित रन:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Microsoft द्वारा विशेष रूप से प्रस्तुत

- **Microsoft की The Future of AI शृंखला:** [Co-op Translator के साथ वैश्विक सहयोग सक्षम करें: Azure AI Foundry का उपयोग करके Markdown और छवि अनुवाद स्वचालित करें](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Microsoft पर खोलें:** [Co-op Translator के साथ बहुभाषी पहुँच को साकार करना: Phi-3 Cookbook पर एक केस स्टडी](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [बहुभाषी दक्षता हासिल करें: Azure के साथ Co-op Translator को जानें](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Microsoft पर खोलें: Co-op Translator और Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## केस स्टडी और इंजीनियरिंग की गहन जानकारी

### केस स्टडी

- [Co-op Translator का उपयोग करके Markdown और छवि अनुवाद स्वचालित करें: Phi-3 Cookbook केस स्टडी](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [शुरुआती लोगों के लिए AI और ML पाठ्यक्रमों का एक दिन से भी कम समय में अनुवाद](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### इंजीनियरिंग की गहन जानकारी

- [दस्तावेज़ अनुवाद पर पुनर्विचार: अनुवादों को संस्करणबद्ध सॉफ़्टवेयर संपत्ति मानना](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [AI अनुवाद में टूटे हुए Markdown को ठीक करना: प्रोडक्शन पाइपलाइन को अधिक मज़बूत बनाना](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## दस्तावेज़ीकरण

- [दस्तावेज़ीकरण साइट](https://azure.github.io/co-op-translator/)
- [अपना वर्कफ़्लो चुनें](./docs/workflows.md)
- [कॉन्फ़िगरेशन](./docs/configuration.md)
- [Azure AI सेटअप](./docs/azure-ai-setup.md)
- [CLI संदर्भ](./docs/cli.md)
- [Python API](./docs/api.md)
- [MCP सर्वर](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [README भाषा टेम्पलेट](./docs/readme-languages-template.md)
- [समर्थित भाषाएँ](./docs/supported-languages.md)
- [समस्या निवारण](./docs/troubleshooting.md)

### Microsoft-विशिष्ट मार्गदर्शिका

> [!NOTE]
> केवल Microsoft के “शुरुआती लोगों के लिए” रिपॉज़िटरी के अनुरक्षकों के लिए।

- [“अन्य पाठ्यक्रम” सूची को अपडेट करना](./docs/microsoft-beginners.md)

## समर्थित भाषाएँ और क्लोनिंग

Co-op Translator 50 से अधिक भाषा और लोकेल कोड का समर्थन करता है। अनुवादित README फ़ाइलें देखने और यह जानने के लिए कि अनुवाद सामग्री के बिना रिपॉज़िटरी को कैसे क्लोन करें, इस अनुभाग को खोलें।

<details>
<summary>समर्थित भाषाएँ और sparse-checkout निर्देश देखें</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[अरबी](../ar/README.md) | [बंगाली](../bn/README.md) | [बल्गेरियाई](../bg/README.md) | [बर्मी (म्यांमार)](../my/README.md) | [चीनी (सरलीकृत)](../zh-CN/README.md) | [चीनी (पारंपरिक, हांगकांग)](../zh-HK/README.md) | [चीनी (पारंपरिक, मकाऊ)](../zh-MO/README.md) | [चीनी (पारंपरिक, ताइवान)](../zh-TW/README.md) | [क्रोएशियाई](../hr/README.md) | [चेक](../cs/README.md) | [डेनिश](../da/README.md) | [डच](../nl/README.md) | [एस्टोनियाई](../et/README.md) | [फ़िनिश](../fi/README.md) | [फ़्रेंच](../fr/README.md) | [जर्मन](../de/README.md) | [यूनानी](../el/README.md) | [हिब्रू](../he/README.md) | [हिंदी](./README.md) | [हंगेरियाई](../hu/README.md) | [इंडोनेशियाई](../id/README.md) | [इतालवी](../it/README.md) | [जापानी](../ja/README.md) | [कन्नड़](../kn/README.md) | [खमेर](../km/README.md) | [कोरियाई](../ko/README.md) | [लिथुआनियाई](../lt/README.md) | [मलय](../ms/README.md) | [मलयालम](../ml/README.md) | [मराठी](../mr/README.md) | [नेपाली](../ne/README.md) | [नाइजीरियाई पिजिन](../pcm/README.md) | [नॉर्वेजियन](../no/README.md) | [फ़ारसी (फ़ारसी)](../fa/README.md) | [पोलिश](../pl/README.md) | [पुर्तगाली (ब्राज़ील)](../pt-BR/README.md) | [पुर्तगाली (पुर्तगाल)](../pt-PT/README.md) | [पंजाबी (गुरमुखी)](../pa/README.md) | [रोमानियाई](../ro/README.md) | [रूसी](../ru/README.md) | [सर्बियाई (सिरिलिक)](../sr/README.md) | [स्लोवाक](../sk/README.md) | [स्लोवेनियाई](../sl/README.md) | [स्पैनिश](../es/README.md) | [स्वाहिली](../sw/README.md) | [स्वीडिश](../sv/README.md) | [टागालोग (फ़िलिपीनो)](../tl/README.md) | [तमिल](../ta/README.md) | [तेलुगु](../te/README.md) | [थाई](../th/README.md) | [तुर्की](../tr/README.md) | [यूक्रेनी](../uk/README.md) | [उर्दू](../ur/README.md) | [वियतनामी](../vi/README.md)

> **स्थानीय रूप से क्लोन करना पसंद है?**
>
> इस रिपॉज़िटरी में 50 से अधिक भाषाओं के अनुवाद शामिल हैं, जिससे डाउनलोड का आकार काफ़ी बढ़ जाता है। अनुवादों के बिना क्लोन करने के लिए, sparse checkout का उपयोग करें:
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
> इससे आपको कोर्स पूरा करने के लिए ज़रूरी सब कुछ, बहुत तेज़ डाउनलोड के साथ मिल जाता है।
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## योगदान

क्या आप कोई भाषा जानते हैं और आपने अनुवाद में कोई समस्या देखी है? [कोडिंग किए बिना अपना पहला योगदान दें](./CONTRIBUTING.md#your-first-contribution-no-coding-required) उदाहरण साझा करके या सुझाए गए सुधार की समीक्षा करके।

विकास सेटअप, कोडिंग परंपराओं और पुल अनुरोध संबंधी मार्गदर्शन के लिए [CONTRIBUTING.md](./CONTRIBUTING.md) देखें।

[![co-op-translator के योगदानकर्ता](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## आचार संहिता

इस परियोजना ने [Microsoft ओपन सोर्स आचार संहिता](https://opensource.microsoft.com/codeofconduct/).
अपनाई है। अधिक जानकारी के लिए देखें [आचार संहिता संबंधी अक्सर पूछे जाने वाले प्रश्न](https://opensource.microsoft.com/codeofconduct/faq/) या अतिरिक्त प्रश्नों अथवा टिप्पणियों के लिए [opencode@microsoft.com](mailto:opencode@microsoft.com) पर संपर्क करें।

## ज़िम्मेदार AI

Microsoft हमारे ग्राहकों को अपने AI उत्पादों का ज़िम्मेदारी से उपयोग करने में मदद करने, अपनी सीख साझा करने और Transparency Notes तथा Impact Assessments जैसे टूल के माध्यम से भरोसे पर आधारित साझेदारियाँ बनाने के लिए प्रतिबद्ध है। इनमें से कई संसाधन यहाँ उपलब्ध हैं [https://aka.ms/RAI](https://aka.ms/RAI).
ज़िम्मेदार AI के प्रति Microsoft का दृष्टिकोण निष्पक्षता, विश्वसनीयता और सुरक्षा, गोपनीयता और सुरक्षा, समावेशिता, पारदर्शिता और जवाबदेही के हमारे AI सिद्धांतों पर आधारित है।

इस नमूने में उपयोग किए गए बड़े पैमाने के प्राकृतिक भाषा, छवि और वाक् मॉडल संभावित रूप से अनुचित, अविश्वसनीय या आपत्तिजनक तरीकों से व्यवहार कर सकते हैं, जिससे नुकसान हो सकता है। कृपया जोखिमों और सीमाओं के बारे में जानकारी पाने के लिए [Azure OpenAI सेवा का पारदर्शिता नोट](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) देखें।

इन जोखिमों को कम करने के लिए अनुशंसित तरीका यह है कि अपने आर्किटेक्चर में एक सुरक्षा प्रणाली शामिल करें, जो हानिकारक व्यवहार का पता लगा सके और उसे रोक सके। [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) सुरक्षा की एक स्वतंत्र परत प्रदान करता है, जो एप्लिकेशन और सेवाओं में उपयोगकर्ताओं तथा AI द्वारा जनरेट की गई हानिकारक सामग्री का पता लगा सकती है। Azure AI Content Safety में टेक्स्ट और छवि API शामिल हैं, जिनकी मदद से आप हानिकारक सामग्री का पता लगा सकते हैं। हमारे पास एक इंटरैक्टिव Content Safety Studio भी है, जहाँ आप विभिन्न माध्यमों में हानिकारक सामग्री का पता लगाने के लिए नमूना कोड देख सकते हैं, उसे एक्सप्लोर कर सकते हैं और आज़मा सकते हैं। निम्नलिखित [त्वरित प्रारंभ दस्तावेज़](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) आपको सेवा से अनुरोध करने की प्रक्रिया बताते हैं।

ध्यान में रखने योग्य एक अन्य पहलू समग्र एप्लिकेशन प्रदर्शन है। मल्टीमॉडल और मल्टी-मॉडल एप्लिकेशन में, प्रदर्शन का अर्थ है कि सिस्टम आपकी और आपके उपयोगकर्ताओं की अपेक्षा के अनुसार काम करे, जिसमें हानिकारक आउटपुट जनरेट न करना भी शामिल है। अपने समग्र एप्लिकेशन के प्रदर्शन का आकलन इनके उपयोग से करना महत्वपूर्ण है: [जनरेशन की गुणवत्ता, जोखिम और सुरक्षा के मेट्रिक्स](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

आप अपने विकास परिवेश में अपने AI एप्लिकेशन का मूल्यांकन इसके उपयोग से कर सकते हैं: [prompt flow SDK](https://microsoft.github.io/promptflow/index.html). परीक्षण डेटासेट या लक्ष्य के आधार पर, आपके जनरेटिव AI एप्लिकेशन के आउटपुट को अंतर्निहित मूल्यांकनकर्ताओं या आपके चुने हुए कस्टम मूल्यांकनकर्ताओं से मात्रात्मक रूप से मापा जाता है। prompt flow SDK के साथ अपने सिस्टम का मूल्यांकन शुरू करने के लिए, आप यह तरीका अपना सकते हैं: [त्वरित प्रारंभ मार्गदर्शिका](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). मूल्यांकन चलाने के बाद, आप [Azure AI Studio में परिणामों को विज़ुअलाइज़ कर सकते हैं](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## ट्रेडमार्क

इस परियोजना में परियोजनाओं, उत्पादों या सेवाओं के ट्रेडमार्क या लोगो हो सकते हैं। Microsoft के ट्रेडमार्क या लोगो का अधिकृत उपयोग
के अधीन है और उसका पालन करना आवश्यक है
[Microsoft के ट्रेडमार्क और ब्रांड दिशानिर्देशों](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
इस परियोजना के संशोधित संस्करणों में Microsoft के ट्रेडमार्क या लोगो का उपयोग इस तरह नहीं होना चाहिए जिससे भ्रम पैदा हो या Microsoft के प्रायोजन का संकेत मिले।
तृतीय-पक्ष के ट्रेडमार्क या लोगो का कोई भी उपयोग उन तृतीय पक्षों की नीतियों के अधीन है।

## सहायता प्राप्त करना

परियोजना से जुड़ी समस्याओं के लिए, एक [GitHub इश्यू](https://github.com/Azure/co-op-translator/issues)खोलें। AI एप्लिकेशन बनाने से जुड़े प्रश्नों के लिए, Microsoft Foundry के समुदाय चैनलों का उपयोग करें:

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Microsoft Foundry Developer Forum](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)
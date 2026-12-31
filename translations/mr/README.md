# Co-op Translator

तुमचा स्रोत विकसित होत असताना GitHub वरील बहुभाषिक दस्तऐवज अद्ययावत ठेवा.

Co-op Translator स्रोतामधील बदल ओळखतो, कालबाह्य अनुवाद अद्ययावत करतो आणि Markdown, Jupyter नोटबुक व प्रतिमांची दुवे आणि रचना जतन करतो.

**AI एजंट वापरणे?** इन्स्टॉल करा [Co-op Translator कौशल्य](./docs/agents.md) भांडारातील दस्तऐवजांचे अनुवाद करण्यासाठी, बदललेल्या फाइल्स समक्रमित करण्यासाठी आणि परिणामांचे पुनरावलोकन करण्यासाठी. अनेक भाषा, परस्पर-जोडलेली कागदपत्रे किंवा वारंवार होणाऱ्या अद्यतनांसाठी पुनर्वापरयोग्य कार्यपद्धतीची गरज असताना याचा वापर करा.

यांच्या साहाय्याने Markdown आणि नोटबुकचे अनुवाद करा **Azure OpenAI, OpenAI किंवा Anthropic**. प्रतिमा अनुवादासाठी डीफॉल्ट सेवा **Azure OpenAI वरील GPT-6.1 Terra**. ते एकाच विनंतीत मजकूर वाचून त्याचा अनुवाद करते, त्यानंतर विद्यमान रेंडरर तो मूळ प्रतिमेवर ठेवतो. [Terra कॉन्फिगर करा किंवा Document Intelligence Read निवडा](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Document Intelligence क्रेडेन्शियल्स कॉन्फिगर केलेले असल्यास, अवैध Azure OpenAI प्रतिमा प्रतिसादासाठी त्या प्रतिमा आणि भाषेचा OCR व मजकूर अनुवाद वेगवेगळे करून पुन्हा प्रयत्न केला जातो.

> [!WARNING]
> **0.24.x वरून अपग्रेड करताना** — प्रतिमा प्रदाता निवडलेला नसल्यास, प्रतिमेच्या कामांमध्ये आता संपूर्ण प्रतिमा Azure OpenAI कडे पाठवली जाते. अपग्रेड करण्यापूर्वी तुमची Terra डिप्लॉयमेंट कॉन्फिगर करा किंवा स्वतंत्र OCR साठी `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` सेट करा. पूर्वीचा प्रदाता तात्पुरता वापरणे सुरू ठेवण्यासाठी, स्पष्टपणे `azure_computer_vision` सेट करा. Microsoft [25 सप्टेंबर 2028 रोजी Image Analysis 4.0 सेवा बंद करेल](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). केवळ मजकूराच्या कामांवर याचा परिणाम होत नाही.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Python पॅकेज](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![कंटेनर: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![परवाना: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![मासिक डाउनलोड](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[सुरुवात करा](#get-started)** · **[वास्तविक भांडारे पहा](#see-co-op-translator-in-real-repositories)** · **[दस्तऐवज वाचा](https://azure.github.io/co-op-translator/)**

## परिणाम पहा, मग वापरून पाहा

Co-op Translator चा वापर येथे पहा **नवशिक्यांसाठी AI एजंट्स**: एकच README विभाग इंग्रजी आणि कोरियन भाषांत.

| इंग्रजी | कोरियन |
| --- | --- |
| [![इंग्रजी README: सुरुवात करणे](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![कोरियन README: सुरुवात करणे](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[इंग्रजी स्रोत](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [कोरियन अनुवाद](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[अनुवादाचे छोटे उदाहरण वापरून पाहा](./docs/first-translation.md)**: क्रेडेन्शियल्सशिवाय दोन Markdown फाइल्सचे पूर्वावलोकन करा, त्यांचे अनुवाद करा, स्रोत संपादित करा आणि अनुवादातील फरक व पुनरावलोकनाचे परिणाम तपासा.

CLI बदललेल्या फाइल्स अद्ययावत करते आणि न बदललेले अनुवाद वगळते.

**अनुवाद स्वतः संपादित करणे?** स्रोत बदलल्यावर, डीफॉल्ट CLI आणि Actions कार्यपद्धती संपूर्ण प्रभावित फाइलचा पुन्हा अनुवाद करतात आणि तुमचा मजकूर बदलू शकतात. विलीन करण्यापूर्वी प्रत्येक अद्यतनाचे पुनरावलोकन करा. Markdown ब्लॉकच्या पातळीवर स्वीकारलेले मानवी संपादन जतन करण्यासाठी पर्यायी [Python API अनुवाद स्थिती प्रदाता](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Python एकत्रीकरणे स्वतंत्र [Markdown पुनर्प्राप्तीसाठी Azure डिप्लॉयमेंट](./docs/api.md#configure-markdown-recovery-models).

## Co-op Translator का?

मॉडेलने मजकूर दिल्यावर अनुवादाचे काम संपत नाही. भांडार-पातळीवरील दस्तऐवज स्रोतामध्ये प्रत्येक बदलानंतर पूर्ण, सहज नेव्हिगेट करता येण्याजोगे आणि समक्रमित राहणे आवश्यक आहे.

| समस्या | Co-op Translator कशी मदत करते |
| --- | --- |
| स्रोतामधील मजकूर सतत बदलतो | स्रोत हॅश आणि भाषा-विशिष्ट मेटाडेटा कालबाह्य फाइल्स ओळखतात आणि न बदललेले अनुवाद वगळतात. |
| मोठे दस्तऐवज एका विश्वासार्ह मॉडेल प्रतिसादात मावत नाहीत | Markdown चे व्यवस्थापनीय भाग केले जातात आणि अयशस्वी विभागांसाठी पुन्हा प्रयत्न व नव्याने भाग पाडले जातात. |
| मॉडेल Markdown ची रचना किंवा दुव्यांची गंतव्यस्थाने बदलू शकतात | रचना तपासण्या आणि पार्सर-आधारित संरक्षण Markdown URL, कोड आणि रचना जतन करतात. |
| दुव्यांनी अनुवादित भांडाराच्या वृक्षरचनेचे अनुसरण केले पाहिजे | Markdown, नोटबुक, प्रतिमा आणि README फाइल्ससाठीचे सापेक्ष दुवे यांच्यासाठी पुन्हा लिहिले जातात `translations/<lang>/...`. |
| भांडारात केवळ गद्य मजकूर नसतो | एका कार्यपद्धतीत Markdown, Jupyter नोटबुक, प्रतिमांमधील मजकूर आणि भांडार-पातळीवरील पुनरावलोकन हाताळता येते. |

## वास्तविक भांडारांमध्ये Co-op Translator चा वापर पहा

धडे, कोड नमुने, दुवे, नोटबुक आणि पूरक मालमत्ता असलेल्या Microsoft च्या मुक्त-स्रोत शिक्षण भांडारांमध्ये Co-op Translator वापरले गेले आहे.

| भांडार | अनुवाद |
| --- | --- |
| [नवशिक्यांसाठी AI एजंट्स](https://github.com/microsoft/ai-agents-for-beginners) | [अनुवाद पाहा](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [नवशिक्यांसाठी जनरेटिव्ह AI](https://github.com/microsoft/generative-ai-for-beginners) | [अनुवाद पाहा](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [नवशिक्यांसाठी MCP](https://github.com/microsoft/mcp-for-beginners) | [अनुवाद पाहा](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>बहुभाषिक Microsoft शिक्षण भांडारांची आणखी माहिती घ्या</summary>

- [नवशिक्यांसाठी LangChain4j](https://github.com/microsoft/LangChain4j-for-Beginners)
- [नवशिक्यांसाठी AZD](https://github.com/microsoft/AZD-for-beginners)
- [नवशिक्यांसाठी Edge AI](https://github.com/microsoft/edgeai-for-beginners)
- [शून्यापासून उत्पादनापर्यंत AI एजंट्स तयार करणे](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [MCP सर्व्हर आणि PostgreSQL नमुना - किरकोळ विक्री विश्लेषण](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [.NET वापरून नवशिक्यांसाठी जनरेटिव्ह AI](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [Java वापरून नवशिक्यांसाठी जनरेटिव्ह AI](https://github.com/microsoft/generative-ai-for-beginners-java)
- [नवशिक्यांसाठी ML](https://aka.ms/ml-beginners)
- [नवशिक्यांसाठी डेटा सायन्स](https://aka.ms/datascience-beginners)
- [नवशिक्यांसाठी AI](https://aka.ms/ai-beginners)
- [नवशिक्यांसाठी सायबरसुरक्षा](https://github.com/microsoft/Security-101)
- [नवशिक्यांसाठी वेब विकास](https://aka.ms/webdev-beginners)
- [नवशिक्यांसाठी IoT](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## सुरुवात करा

Co-op Translator इन्स्टॉल करा आणि प्रदाता क्रेडेन्शियल्स कॉन्फिगर न करता कामाचे पूर्वावलोकन करा:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

कॉन्फिगर करा [Azure OpenAI, OpenAI किंवा Anthropic क्रेडेन्शियल्स](./docs/configuration.md)त्यानंतर अनुवाद आणि निर्धारक पुनरावलोकन चालवा:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

पहिल्या वेळी सुरुवात करण्यासाठी, वापरा [तुमची कार्यपद्धती निवडा](./docs/workflows.md). यात स्थानिक अनुवाद, Python स्वयंचलन, GitHub Actions, कंटेनर आणि एजंट किंवा एडिटर एकत्रीकरणांची तुलना केली आहे.

सानुकूल अनुवाद फोल्डर असलेल्या दस्तऐवज साइटसाठी, वापरा
`translate -r docs --translations-dir i18n -l "ko" -md` यामध्ये लिहिण्यासाठी
`docs/i18n/ko/`. मार्ग नियमांसाठी पहा [CLI संदर्भ](./docs/cli.md#common-examples) .

मोठ्या मजकूर संचांसाठी, वापरा `translate -l "ko ja" -md --concurrency 4` एकावेळी जास्तीत जास्त चार फाइल/भाषा अनुवादांवर प्रक्रिया करण्यासाठी. डीफॉल्ट एक आहे. पहा [मजकूर समांतरता](./docs/cli.md#text-concurrency) व्याप्ती आणि वापरासाठी.

आधी अनुवादासाठी पुल रिक्वेस्ट हवी आहे? अनुसरण करा [तुमची पहिली README अनुवाद PR](./docs/github-actions.md#your-first-readme-translation-pr): एक भाषा निवडा, कामाचे पूर्वावलोकन करा, त्यानंतर विलीन करण्यापूर्वी README चा अनुवाद तयार करून त्याचे पुनरावलोकन करा. प्रतिमा सेवेसाठी सेटअपची गरज नाही.

## हे कसे कार्य करते

1. **योजना करा:** भांडार स्कॅन करा, भाषा कोड प्रमाणित करा आणि नवीन किंवा कालबाह्य स्रोत मजकूर ओळखा.
2. **अनुवाद करा:** कॉन्फिगर केलेल्या प्रदात्यांच्या साहाय्याने Markdown, नोटबुक सेल आणि प्रतिमांमधील मजकूरावर प्रक्रिया करा. MCP होस्ट एजंट Markdown आणि नोटबुकच्या भागांचे अनुवाद करू शकतात.
3. **रचना जतन करा:** कोड आणि URL गंतव्यस्थाने सुरक्षित ठेवा, त्यानंतर अनुवादित भांडाराच्या वृक्षरचनेसाठी सापेक्ष मार्ग पुन्हा लिहा.
4. **नोंद ठेवा आणि पुनरावलोकन करा:** भाषा-विशिष्ट मेटाडेटा जतन करा, जेणेकरून पुढील वेळी न बदललेल्या फाइल्स वगळता येतील आणि गहाळ, कालबाह्य किंवा रचनेच्या दृष्टीने अपूर्ण अनुवाद कळवता येतील.

अनुवादित मजकूर भांडारातच राहतो, जिथे त्याचे पुनरावलोकन, आवृत्ती-नियंत्रण आणि स्रोतासोबत अद्यतन करता येते.

स्रोत फाइल्स आणि नोटबुक सेल आता SHA-256 वापरतात. अपग्रेड केल्यावर, जुन्या MD5 मेटाडेटामुळे अनुवाद एकदाच कालबाह्य ठरवले जातात. सशुल्क अनुवाद संच चालवण्यापूर्वी प्रभावित फाइल्सचे पूर्वावलोकन करा `translate -l "ko" -md --dry-run` .

भाषा-विशिष्ट मेटाडेटा अनुवाद किती अद्ययावत आहेत याची नोंद ठेवतो; याबद्दल अधिक वाचा [आवृत्ती-नियंत्रित सॉफ्टवेअर कलाकृती म्हणून अनुवाद व्यवस्थापित करणे](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## तुमचा इंटरफेस निवडा

| इंटरफेस | यासाठी सर्वोत्तम | मार्गदर्शक |
| --- | --- | --- |
| CLI | स्थानिक भांडारातील काम आणि स्क्रिप्ट्स | [CLI संदर्भ](./docs/cli.md) |
| Python API | अनुप्रयोग आणि सानुकूल स्वयंचलन | [Python API](./docs/api.md) |
| MCP सर्व्हर | एजंट आणि एडिटर कार्यपद्धती; यात Markdown आणि नोटबुकच्या भागांचे होस्ट-एजंटद्वारे अनुवाद समाविष्ट आहेत | [MCP सर्व्हर](./docs/mcp.md) |
| GitHub Actions | CI मधील भांडार अनुवाद | [GitHub Actions](./docs/github-actions.md) |
| कंटेनर | वेगळे ठेवलेले किंवा पुनरावृत्तीयोग्य CLI रन | [जलद चालवा](#container) |

### कंटेनर

Bash किंवा Zsh वापरून कंटेनर झटपट चालवा:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

PowerShell वापरून कंटेनर झटपट चालवा:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Microsoft कडून वैशिष्ट्यीकृत

- **Microsoft ची The Future of AI मालिका:** [Co-op Translator सह जागतिक सहयोगाची क्षमता उघडा: Azure AI Foundry वापरून Markdown आणि प्रतिमांचे अनुवाद स्वयंचलित करा](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Microsoft येथे उघडा:** [Co-op Translator सह बहुभाषिक सुलभता साध्य करा: Phi-3 Cookbook वरील एक केस स्टडी](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [बहुभाषिक कौशल्य आत्मसात करा: Azure सह Co-op Translator जाणून घ्या](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Microsoft येथे उघडा: Co-op Translator आणि Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## केस स्टडी आणि अभियांत्रिकीविषयक सखोल लेख

### केस स्टडी

- [Co-op Translator वापरून Markdown आणि प्रतिमांचे अनुवाद स्वयंचलित करा: Phi-3 Cookbook केस स्टडी](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [AI आणि ML for Beginners अभ्यासक्रम एका दिवसापेक्षा कमी वेळेत अनुवादित करणे](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### अभियांत्रिकीविषयक सखोल लेख

- [दस्तऐवज अनुवादाचा नव्याने विचार: अनुवादांना आवृत्ती-नियंत्रित सॉफ्टवेअर मालमत्ता मानणे](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [AI अनुवादातील बिघडलेले Markdown दुरुस्त करणे: उत्पादन पाइपलाइन अधिक मजबूत करणे](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## दस्तऐवजीकरण

- [दस्तऐवजीकरण साइट](https://azure.github.io/co-op-translator/)
- [तुमची कार्यपद्धती निवडा](./docs/workflows.md)
- [कॉन्फिगरेशन](./docs/configuration.md)
- [Azure AI सेटअप](./docs/azure-ai-setup.md)
- [CLI संदर्भ](./docs/cli.md)
- [Python API](./docs/api.md)
- [MCP सर्व्हर](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [README भाषा टेम्पलेट](./docs/readme-languages-template.md)
- [समर्थित भाषा](./docs/supported-languages.md)
- [समस्या निवारण](./docs/troubleshooting.md)

### Microsoft-विशिष्ट मार्गदर्शक

> [!NOTE]
> फक्त Microsoft च्या “For Beginners” भांडारांच्या देखभालकर्त्यांसाठी.

- [“इतर अभ्यासक्रम” यादी अद्ययावत करणे](./docs/microsoft-beginners.md)

## समर्थित भाषा आणि क्लोनिंग

Co-op Translator 50 हून अधिक भाषा आणि स्थानिक रूपांच्या कोडना समर्थन देतो. अनुवादित README फाइल्स पाहण्यासाठी आणि अनुवाद मालमत्तांशिवाय भांडार कसे क्लोन करायचे हे जाणून घेण्यासाठी हा विभाग विस्तृत करा.

<details>
<summary>समर्थित भाषा आणि sparse-checkout सूचना पहा</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[अरबी](../ar/README.md) | [बंगाली](../bn/README.md) | [बल्गेरियन](../bg/README.md) | [बर्मी (म्यानमार)](../my/README.md) | [चिनी (सरलीकृत)](../zh-CN/README.md) | [चिनी (पारंपरिक, हाँगकाँग)](../zh-HK/README.md) | [चिनी (पारंपरिक, मकाऊ)](../zh-MO/README.md) | [चिनी (पारंपरिक, तैवान)](../zh-TW/README.md) | [क्रोएशियन](../hr/README.md) | [चेक](../cs/README.md) | [डॅनिश](../da/README.md) | [डच](../nl/README.md) | [एस्टोनियन](../et/README.md) | [फिनिश](../fi/README.md) | [फ्रेंच](../fr/README.md) | [जर्मन](../de/README.md) | [ग्रीक](../el/README.md) | [हिब्रू](../he/README.md) | [हिंदी](../hi/README.md) | [हंगेरियन](../hu/README.md) | [इंडोनेशियन](../id/README.md) | [इटालियन](../it/README.md) | [जपानी](../ja/README.md) | [कन्नड](../kn/README.md) | [ख्मेर](../km/README.md) | [कोरियन](../ko/README.md) | [लिथुआनियन](../lt/README.md) | [मलय](../ms/README.md) | [मल्याळम](../ml/README.md) | [मराठी](./README.md) | [नेपाळी](../ne/README.md) | [नायजेरियन पिजिन](../pcm/README.md) | [नॉर्वेजियन](../no/README.md) | [पर्शियन (फारसी)](../fa/README.md) | [पोलिश](../pl/README.md) | [पोर्तुगीज (ब्राझील)](../pt-BR/README.md) | [पोर्तुगीज (पोर्तुगाल)](../pt-PT/README.md) | [पंजाबी (गुरुमुखी)](../pa/README.md) | [रोमानियन](../ro/README.md) | [रशियन](../ru/README.md) | [सर्बियन (सिरिलिक)](../sr/README.md) | [स्लोव्हाक](../sk/README.md) | [स्लोव्हेनियन](../sl/README.md) | [स्पॅनिश](../es/README.md) | [स्वाहिली](../sw/README.md) | [स्वीडिश](../sv/README.md) | [टागालॉग (फिलिपिनो)](../tl/README.md) | [तमिळ](../ta/README.md) | [तेलुगू](../te/README.md) | [थाई](../th/README.md) | [तुर्की](../tr/README.md) | [युक्रेनियन](../uk/README.md) | [उर्दू](../ur/README.md) | [व्हिएतनामी](../vi/README.md)

> **स्थानिक पातळीवर क्लोन करण्यास प्राधान्य द्या?**
>
> या रेपॉझिटरीमध्ये ५० हून अधिक भाषांमधील भाषांतरे आहेत, ज्यामुळे डाउनलोडचा आकार लक्षणीयरीत्या वाढतो. भाषांतरांशिवाय क्लोन करण्यासाठी sparse checkout वापरा:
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
> यामुळे अभ्यासक्रम पूर्ण करण्यासाठी आवश्यक असलेली सर्व सामग्री अधिक जलद डाउनलोडसह मिळेल.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## योगदान

तुम्हाला एखादी भाषा येते आणि भाषांतरातील समस्या लक्षात आली आहे का? [कोडिंग न करता तुमचे पहिले योगदान द्या](./CONTRIBUTING.md#your-first-contribution-no-coding-required) एखादे उदाहरण शेअर करून किंवा सुचवलेल्या दुरुस्तीचे पुनरावलोकन करून.

पहा [CONTRIBUTING.md](./CONTRIBUTING.md) विकासासाठी आवश्यक सेटअप, कोडिंगची मार्गदर्शक तत्त्वे आणि pull request विषयी मार्गदर्शन.

[![co-op-translator चे योगदानकर्ते](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## आचारसंहिता

या प्रकल्पाने स्वीकारली आहे [Microsoft मुक्त स्रोत आचारसंहिता](https://opensource.microsoft.com/codeofconduct/).
अधिक माहितीसाठी, पहा [आचारसंहितेवरील वारंवार विचारले जाणारे प्रश्न](https://opensource.microsoft.com/codeofconduct/faq/) किंवा संपर्क साधा [opencode@microsoft.com](mailto:opencode@microsoft.com) अतिरिक्त प्रश्न किंवा टिप्पण्यांसाठी.

## जबाबदार AI

Microsoft आपल्या ग्राहकांना आपली AI उत्पादने जबाबदारीने वापरण्यास मदत करण्यासाठी, आपले अनुभव सामायिक करण्यासाठी आणि Transparency Notes व Impact Assessments यांसारख्या साधनांद्वारे विश्वासावर आधारित भागीदारी निर्माण करण्यासाठी वचनबद्ध आहे. यांपैकी अनेक संसाधने येथे उपलब्ध आहेत [https://aka.ms/RAI](https://aka.ms/RAI).
जबाबदार AI बद्दलचा Microsoft चा दृष्टिकोन निष्पक्षता, विश्वासार्हता आणि सुरक्षितता, गोपनीयता आणि सुरक्षा, सर्वसमावेशकता, पारदर्शकता आणि उत्तरदायित्व या AI तत्त्वांवर आधारित आहे.

या नमुन्यात वापरलेल्या मॉडेल्सप्रमाणे मोठ्या प्रमाणावरील नैसर्गिक भाषा, प्रतिमा आणि वाणीची मॉडेल्स संभाव्यतः अन्यायकारक, अविश्वसनीय किंवा आक्षेपार्ह पद्धतीने वागू शकतात आणि त्यामुळे हानी होऊ शकते. कृपया जोखीम आणि मर्यादांची माहिती करून घेण्यासाठी [Azure OpenAI सेवेची पारदर्शकता नोंद](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) पहा.

या जोखमी कमी करण्यासाठी शिफारस केलेला मार्ग म्हणजे तुमच्या आर्किटेक्चरमध्ये हानीकारक वर्तन ओळखू आणि रोखू शकणारी सुरक्षा प्रणाली समाविष्ट करणे. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) अनुप्रयोग आणि सेवांमध्ये वापरकर्त्यांनी तयार केलेली तसेच AI ने तयार केलेली हानीकारक सामग्री ओळखण्यासाठी संरक्षणाचा स्वतंत्र स्तर प्रदान करते. Azure AI Content Safety मध्ये मजकूर आणि प्रतिमांसाठी APIs समाविष्ट आहेत, ज्यांद्वारे हानीकारक सामग्री ओळखता येते. आमच्याकडे एक परस्परसंवादी Content Safety Studio देखील आहे, ज्यामध्ये विविध माध्यमांतील हानीकारक सामग्री शोधण्यासाठीचा नमुना कोड पाहता, तपासता आणि वापरून पाहता येतो. पुढील [द्रुत प्रारंभासाठीचे दस्तऐवजीकरण](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) सेवेला विनंत्या कशा पाठवायच्या याबद्दल मार्गदर्शन करते.

एकूण अनुप्रयोगाची कार्यक्षमता हा विचारात घेण्याचा आणखी एक पैलू आहे. बहुविध माध्यमे आणि मॉडेल्स असलेल्या अनुप्रयोगांमध्ये, प्रणालीने तुमच्या आणि वापरकर्त्यांच्या अपेक्षेप्रमाणे काम करणे—हानीकारक आउटपुट तयार न करणे यासह—म्हणजे कार्यक्षमता असे आम्ही मानतो. तुमच्या संपूर्ण अनुप्रयोगाच्या कार्यक्षमतेचे मूल्यमापन करताना हे वापरणे महत्त्वाचे आहे [निर्मितीची गुणवत्ता आणि जोखीम व सुरक्षिततेची मेट्रिक्स](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

तुमच्या विकास वातावरणात तुम्ही तुमच्या AI अनुप्रयोगाचे मूल्यमापन करू शकता [prompt flow SDK](https://microsoft.github.io/promptflow/index.html)याद्वारे. चाचणी डेटासेट किंवा लक्ष्य दिल्यास, तुमच्या जनरेटिव्ह AI अनुप्रयोगाने तयार केलेल्या सामग्रीचे तुमच्या पसंतीच्या अंगभूत किंवा सानुकूल मूल्यांकनकर्त्यांद्वारे संख्यात्मक मोजमाप केले जाते. तुमच्या प्रणालीचे मूल्यमापन करण्यासाठी prompt flow sdk वापरण्यास सुरुवात करण्यासाठी, तुम्ही पुढील मार्गदर्शक पाहू शकता [द्रुत प्रारंभ मार्गदर्शक](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk)मूल्यमापन प्रक्रिया पूर्ण केल्यानंतर, तुम्ही [Azure AI Studio मध्ये परिणाम दृश्य स्वरूपात पाहू शकता](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## व्यापारचिन्हे

या प्रकल्पात प्रकल्प, उत्पादने किंवा सेवांची व्यापारचिन्हे किंवा लोगो असू शकतात. Microsoft ची अधिकृतपणे वापरली जाणारी
व्यापारचिन्हे किंवा लोगो यांचा वापर
[Microsoft च्या व्यापारचिन्ह आणि ब्रँडविषयक मार्गदर्शक तत्त्वांनुसार](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
असणे आवश्यक आहे. या प्रकल्पाच्या सुधारित आवृत्त्यांमध्ये Microsoft ची व्यापारचिन्हे किंवा लोगो वापरल्याने गोंधळ निर्माण होता कामा नये किंवा Microsoft चे प्रायोजकत्व असल्याचा आभास होता कामा नये.
तृतीय पक्षांच्या व्यापारचिन्हांचा किंवा लोगोचा कोणताही वापर त्यांच्या संबंधित धोरणांच्या अधीन आहे.

## मदत मिळवा

प्रकल्पातील समस्यांसाठी, पुढील ठिकाणी [GitHub issue](https://github.com/Azure/co-op-translator/issues)उघडा. AI अनुप्रयोग तयार करण्याबद्दलच्या प्रश्नांसाठी, Microsoft Foundry समुदायाच्या माध्यमांचा वापर करा:

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Microsoft Foundry Developer Forum](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)
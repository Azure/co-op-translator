# कन्फिगरेसन

Co-op Translator लाई एउटा भाषा मोडेल प्रदायक आवश्यक हुन्छ। छवि अनुवादका लागि एउटा [छवि प्रदायक](#azure-ai-vision).

कन्फिगरेसन वातावरणीय चरहरूबाट पढिन्छ। स्थानीय परियोजनाहरूका लागि, तिनलाई `.env` परियोजनाको मूल डाइरेक्टरीमा रहेको फाइलमा राख्नुहोस्।

Azure स्रोत सेटअपका लागि हेर्नुहोस् [Azure AI सेटअप](azure-ai-setup.md).

## स्थानीय रनटाइम सेटअप

CLI स्थानीय रूपमा चलाउनुअघि भर्चुअल वातावरण प्रयोग गर्नुहोस्। Co-op Translator ले Python 3.11 देखि 3.14 सम्म समर्थन गर्छ।

सामान्य CLI प्रयोगका लागि, भर्चुअल वातावरणभित्र प्रकाशित प्याकेज स्थापना गर्नुहोस्:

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

### रिपोजिटरी विकास

रिपोजिटरीमा विकास गर्न, यसको सट्टा परियोजनाको मूल डाइरेक्टरीबाट निर्भरताहरू स्थापना गर्नुहोस्:

```bash
poetry install
poetry run translate --help
```

CLI उपलब्ध भएपछि, यहाँ एउटा भाषा मोडेल प्रदायक कन्फिगर गर्नुहोस् `.env`.

## प्रदायक छनोट

उपकरणले प्रदायकहरूलाई यो क्रममा स्वतः पत्ता लगाउँछ:

1. Azure OpenAI
2. OpenAI
3. Anthropic

पूर्वावलोकनजस्ता कार्यहरूबाहेक, अनुवादका लागि प्रदायकका प्रमाणहरू आवश्यक हुन्छन्, जस्तै `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`, र `run_review` निश्चित मर्मतसम्भार कार्यहरू हुन् र तिनका लागि प्रदायकका प्रमाणहरू आवश्यक पर्दैन।

## मोडेल क्लाइन्ट ब्याकएन्ड

Co-op Translator 0.22.0 देखि Azure OpenAI, OpenAI र Anthropic ले पूर्वनिर्धारित रूपमा Microsoft Agent Framework प्रयोग गर्छन्। सामान्य प्रयोगका लागि ब्याकएन्ड सेटिङ आवश्यक पर्दैन।

अनुकूलताका लागि Semantic Kernel अस्थायी रूपमा उपलब्ध छ। यसलाई स्पष्ट रूपमा छनोट गर्न, यो सेट गर्नुहोस्:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Semantic Kernel प्रयोग गर्दा अप्रचलनसम्बन्धी चेतावनी आउँछ। अनुकूलता परीक्षणका नतिजा र प्रयोगकर्ताको प्रतिक्रियामा निर्भर गर्दै, प्याकेजले 0.23.0 मा Semantic Kernel लाई वैकल्पिक निर्भरता बनाउने र 0.24.0 मा एकीकरण हटाउने योजना बनाएको छ। Anthropic का लागि `agent-framework`आवश्यक हुन्छ; Anthropic सँग `semantic-kernel` स्पष्ट रूपमा छनोट गर्दा कन्फिगरेसन त्रुटि आउँछ। अमान्य मानहरूले चुपचाप अर्को विकल्प अपनाउनुको सट्टा प्रदायकमा आधारित अनुवादक सुरु गर्दा त्रुटि दिन्छन्। कार्यान्वयनको प्रगति हेर्नुहोस् र अवरोधहरू यहाँ रिपोर्ट गर्नुहोस् [GitHub इश्यू #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

तपाईंको मोडेल Azure AI Foundry वा Azure OpenAI Service मा डिप्लोय गरिएको छ भने Azure OpenAI प्रयोग गर्नुहोस्।

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

अनुवाद सुरु हुनुअघि जडान जाँचले endpoint, API key, API version र deployment name प्रयोग गर्छ।

## OpenAI

OpenAI API लाई सिधै कल गर्दा OpenAI प्रयोग गर्नुहोस्।

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` यो आवश्यक छ, किनभने अनुवादकलाई API कलका लागि स्पष्ट रूपमा तोकिएको chat model चाहिन्छ।

छोड्नुहोस् `OPENAI_ORG_ID` र `OPENAI_BASE_URL` पूर्वनिर्धारित सेटअपका लागि खाली राख्नुहोस्। तपाईंको खातालाई आवश्यक परेमा मात्र organization ID थप्नुहोस्, वा आफू अनुकूल endpoint प्रयोग गर्दा मात्र base URL थप्नुहोस्। वैकल्पिक सेटिङका लागि नमुना मानहरू नक्कल नगर्नुहोस्।

## Anthropic Claude

Claude API लाई सिधै कल गर्दा Anthropic प्रयोग गर्नुहोस्। एउटा [Anthropic API key](https://platform.claude.com/docs/en/get-started) र समर्थित [Claude model ID](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` र `ANTHROPIC_MODEL` आवश्यक हुन्छन्। तपाईंले `CO_OP_TRANSLATOR_MODEL_CLIENT`सेट गर्नुपर्दैन; Agent Framework पूर्वनिर्धारित ब्याकएन्ड हो।

छोड्नुहोस् `ANTHROPIC_BASE_URL` Anthropic API का लागि खाली राख्नुहोस्। आफू अनुकूल endpoint प्रयोग गर्दा मात्र यसलाई सेट गर्नुहोस्।

`ANTHROPIC_MAX_TOKENS` पूर्वनिर्धारित रूपमा `8192`हुन्छ, जसले Meitei Mayek जस्ता धेरै टोकन प्रयोग गर्ने स्क्रिप्टहरूका लागि ठाउँ छोड्छ। तपाईंको मोडेल वा Anthropic-संगत endpoint ले यसभन्दा कम आउटपुट सीमा तोकेको छ भने यसलाई घटाउनुहोस्।

## Azure AI Vision

छवि अनुवादका लागि पूर्वनिर्धारित रूपमा [Azure OpenAI मा GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)प्रयोग हुन्छ। यसले Terra chat deployment प्रयोग गर्छ वा, फरक पाठ मोडेलका लागि, नामको deployment प्रयोग गर्छ `gpt-6.1-terra`सेट गर्नुहोस् `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` आफू अनुकूल deployment का लागि। छुट्टै OCR key ले पूर्वनिर्धारित सेटिङ परिवर्तन गर्दैन।

छुट्टै OCR का लागि, आफ्नो विद्यमान पाठ प्रदायकसँगै Document Intelligence Read कन्फिगर गर्नुहोस् (Azure OpenAI, OpenAI वा Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

पुरानो प्रदायकका लागि `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`आवश्यक हुन्छ। Microsoft ले Image Analysis 4.0 सेवा बन्द गर्नेछ **सेप्टेम्बर २५, २०२८**. [स्थानान्तरणका चरणहरू हेर्नुहोस्](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

यदि छवि अनुवाद छनोट गर्दा `-img`, `images=True`वा कुनै सामग्री-प्रकार फिल्टर नहुँदा, अनुवाद सुरु हुनुअघि उपकरणले Vision कन्फिगरेसन जाँच्छ।

## धेरै प्रमाणपत्र सेटहरू

कन्फिगरेसन तहले चरहरूमा एउटै अनुक्रमणिका प्रत्यय थपेर धेरै प्रमाणपत्र सेटहरू समर्थन गर्छ:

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

प्रत्येक सेट पूरा हुनुपर्छ। अनुवाद अघि बढ्नुअघि स्वास्थ्य जाँचले काम गर्ने सेट छनोट गर्छ।

OpenAI र Anthropic ले पनि यही प्रत्यय परम्परा समर्थन गर्छन्। वैकल्पिक मानहरू समेत, प्रमाणपत्र सेटका प्रत्येक चरमा एउटै प्रत्यय राख्नुहोस्, जस्तै `OPENAI_BASE_URL_1` वा `ANTHROPIC_BASE_URL_1`.

## आदेशका आवश्यकताहरू

| आदेश वा API | LLM आवश्यक | Vision आवश्यक | टिप्पणीहरू |
| --- | --- | --- | --- |
| `translate -md` | हो | होइन | Markdown मात्र अनुवाद गर्छ। |
| `translate -nb` | हो | होइन | Notebook मात्र अनुवाद गर्छ। |
| `translate -img` | हो | हो | छविहरू मात्र अनुवाद गर्छ। |
| `translate` कुनै प्रकारका फ्ल्यागबिना | हो | हो | पूर्वनिर्धारित मोडमा Markdown, notebook र छविहरू समावेश हुन्छन्। |
| `evaluate` | हो | होइन | LLM मूल्याङ्कन प्रयोग गर्छ, जबसम्म `--fast` छनोट गरिएको हुँदैन। |
| `migrate-links` | होइन | होइन | प्रदायकलाई कल नगरी स्थानीय लिङ्क स्थानान्तरण गर्छ। |
| `co-op-review` | होइन | होइन | निश्चित अनुवाद संरचना, अद्यावधिकता, Markdown, notebook र स्थानीय लिङ्क जाँचहरू चलाउँछ। |
| `run_translation(markdown=True)` | हो | होइन | प्रोग्राममार्फत Markdown अनुवाद। |
| `run_translation(images=True)` | हो | हो | प्रोग्राममार्फत छवि अनुवाद। |
| `run_review(...)` | होइन | होइन | प्रोग्राममार्फत निश्चित समीक्षा। |

## आउटपुट डाइरेक्टरीहरू

पाठ अनुवादको पूर्वनिर्धारित आउटपुट:

```text
translations/<language-code>/<source-relative-path>
```

अनुवादित छविको पूर्वनिर्धारित आउटपुट:

```text
translated_images/<language-code>/<source-relative-path>
```

Python API ले यी डाइरेक्टरीहरूलाई `translations_dir` र `image_dir`.
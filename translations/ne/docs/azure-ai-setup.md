# Azure AI सेटअप

पाठ र छवि अनुवादका लागि Azure OpenAI कन्फिगर गर्न वा छुट्टै OCR सेवा थप्न यो मार्गदर्शिका प्रयोग गर्नुहोस्।

## Azure Vision Image Analysis बाट माइग्रेट गर्नुहोस्

!!! warning "Azure Vision Image Analysis 4.0 को सेवा 25 सेप्टेम्बर, 2028 मा बन्द हुँदैछ"
    Microsoft ले [Image Analysis 4.0 लाई अप्रचलित घोषित गरेको छ](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis)। सेवा बन्द भएपछि अनुरोधहरू असफल हुनेछन्। यो प्रदायकलाई अस्थायी रूपमा कायम राख्न, स्पष्ट रूपमा सेट गर्नुहोस् `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` र Azure AI Service का प्रमाणहरू कायम राख्नुहोस्।

0.25.0 देखि, प्रदायक सेट नगरिएको वा खाली भएमा **Azure OpenAI मा GPT-6.1 Terra**. चयन हुन्छ। यसले छुट्टै OCR का कुञ्जीहरू भए पनि, कन्फिगर गरिएको Azure OpenAI स्रोतमा पूरा छवि पठाउँछ। अपग्रेड गर्नुअघि आफ्नो डेटा व्यवस्थापनसम्बन्धी आवश्यकताहरू र डिप्लोयमेन्ट जाँच गर्नुहोस्। यसले `translate -img`लाई, सामग्री-प्रकारका कुनै फ्ल्याग नभएका रनहरूलाई र छविहरू अनुवाद गर्ने API कार्यप्रवाहहरूलाई असर गर्छ। पाठ-मात्र रनहरूमा असर पर्दैन।

आफ्नो परियोजनाको `.env` फाइल वा अनुवाद चरणको `env` GitHub Actions मा यीमध्ये एउटा विकल्प छान्नुहोस्।

| प्रदायक | सेट गर्नुहोस् `CO_OP_TRANSLATOR_VISION_PROVIDER` लाई | जाँच गर्नुपर्ने कुरा |
| --- | --- | --- |
| [Azure OpenAI मा GPT-6.1 Terra](#translate-images-with-azure-openai) | `azure_openai` (पूर्वनिर्धारित) | आफ्नो Terra डिप्लोयमेन्ट कन्फिगर गर्नुहोस्। छुट्टै OCR कुञ्जी वा endpoint आवश्यक पर्दैन। |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | आफ्नो पाठ मोडेल कायम राख्नुहोस्। पछाडिको स्रोतले `AZURE_AI_SERVICE_ENDPOINT` Read समर्थन गर्छ र कुञ्जी त्यही स्रोतको हो भन्ने कुरा जाँच गर्नुहोस्। |


Microsoft को [OCR माइग्रेसन मार्गदर्शिकाले](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) Document Intelligence लाई विकल्पका रूपमा सूचीबद्ध गरेको छ। पूरा कार्यप्रवाह बदल्नुअघि नयाँ छविबाट नयाँ प्रदायक परीक्षण गर्नुहोस्। क्यासबाट विद्यमान अनुवादहरू पुनःप्रयोग गर्न सकिन्छ।

## पूर्वापेक्षाहरू

- Azure सदस्यता।
- Azure AI स्रोतहरू र मोडेल डिप्लोयमेन्टहरू सिर्जना गर्ने वा प्रयोग गर्ने अनुमति।
- तपाईंले छानेको प्रदायकका लागि आवश्यक Azure स्रोतहरूमा पहुँच।

## Azure AI Project सिर्जना गर्नुहोस्

1. खोल्नुहोस् [Azure AI Foundry](https://ai.azure.com).
2. परियोजना सिर्जना गर्नुहोस् वा छान्नुहोस्।
3. परियोजनाका लागि AI hub सिर्जना गर्नुहोस् वा छान्नुहोस्।
4. सिर्जना भएपछि परियोजनाको अवलोकन खोल्नुहोस्।

## Azure OpenAI मोडेल डिप्लोय गर्नुहोस्

1. परियोजनामा, खोल्नुहोस् **Models + endpoints**.
2. छान्नुहोस् **Deploy model**.
3. पूर्वनिर्धारित छवि कार्यप्रवाहका लागि `gpt-6.1-terra` छान्नुहोस्, वा पाठका लागि आफूलाई मनपर्ने मोडेल छान्नुहोस्।
4. मोडेल डिप्लोय गर्नुहोस्।
5. endpoint, डिप्लोयमेन्टको नाम, मोडेलको नाम, API कुञ्जी र API संस्करण टिपोट गर्नुहोस्।

!!! note
    Azure OpenAI API संस्करण, Azure AI Foundry मा देखाइएको मोडेल संस्करणभन्दा फरक हुन्छ। आफ्नो डिप्लोयमेन्टका लागि समर्थित API संस्करण छान्नुहोस्।

## Azure OpenAI बाट छविहरू अनुवाद गर्नुहोस्

जब `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`हो, छविहरूले तपाईंको chat डिप्लोयमेन्ट प्रयोग गर्छन्। अर्को पाठ मोडेल प्रयोग गर्दा, छविहरू पूर्वनिर्धारित रूपमा त्यही Azure स्रोतमा नाम दिइएको डिप्लोयमेन्ट प्रयोग गर्छन् `gpt-6.1-terra` । तीमध्ये कुनै पनि नाम बदल्न, सेट गर्नुहोस् `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` । क्रमाङ्कित प्रमाण-पत्र सेटहरूका लागि मिल्दो प्रत्यय प्रयोग गर्नुहोस्, जस्तै `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`। यो सेटिङले पाठ अनुवादलाई कहिल्यै बदल्दैन। Co-op Translator ले डिप्लोयमेन्टहरू उपलब्ध गराउँदैन वा प्रदायकहरू स्वतः बदल्दैन।

Azure OpenAI v1 Chat Completions endpoint मा छवि इनपुट, JSON object प्रतिक्रिया र न्यून reasoning effort समर्थन गर्ने डिप्लोयमेन्ट प्रयोग गर्नुहोस्। तलको उदाहरणमा GPT-6.1 Terra प्रयोग गरिएको छ। डिप्लोयमेन्टको नामलाई Foundry मा तपाईंले छानेको नामले बदल्नुहोस्।

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

चलाउनुहोस् `translate -l ko -img --root-dir ./sample-images --concurrency 1` ताजा छविहरू भएको सानो फोल्डरमा। स्रोतअनुसार विद्यमान अनुवादहरू क्यास गरिन्छन्, त्यसैले प्रदायक मात्र बदल्दा तिनलाई पुनःताजा गरिँदैन।

- यो मोडले कन्फिगर गरिएको Azure OpenAI डिप्लोयमेन्टमा पहिलो फ्रेमको पूरा सामग्री पठाउँछ। छुट्टै OCR सेटअप छोड्न र `AZURE_AI_SERVICE_*`हटाउन सक्नुहुन्छ। मानक Azure OpenAI कन्फिगरेसन र स्वास्थ्य जाँचका लागि API संस्करण कायम राख्नुहोस्।
- सानो छवि परीक्षणसमेत समावेश हुने स्टार्टअप जाँचहरूपछि, प्रत्येक छवि र लक्ष्य भाषाका लागि एउटा अनुरोधले स्रोत पाठ, अनुवाद र आयतहरू फर्काउँछ। क्रमाङ्कित प्रमाण-पत्र सेटमा fallback हुँदा थप अनुरोधहरू हुन सक्छन्। प्रत्येक डिप्लोयमेन्टले उही क्षमताहरू समर्थन गर्नुपर्छ।
- रेन्डररले नबदलिएको पाठलाई जस्ताको तस्तै राख्छ। आयतहरू हराएका, अमान्य वा एकै ठाउँमा खुम्चिएका भएमा, वा प्रतिक्रिया अपूर्ण भएमा, छवि सुरक्षित गर्नुअघि नै असफल हुन्छ। स्पष्ट रूपमा खाली सूची दिइएमा मूल सामग्री कायम रहन्छ।
- प्रकाशित गर्नुअघि नतिजाहरू जाँच गर्नुहोस्। शब्दहरू सही भए पनि साना लेबल, घुमाइएको पाठ, लाइनमा बेरिएका वाक्य र नजिकैका आइकनहरू गलत ठाउँमा पर्न सक्छन्।

## छविका लागि छुट्टै OCR कन्फिगर गर्नुहोस्

छवि अनुवाद गर्दा पाठ र पिक्सेल बहुभुजहरू निकालिन्छ, पाठ अनुवाद गरिन्छ, अनि अनुवादित लाइनहरूलाई स्रोत छविमा पुनःरेन्डर गरिन्छ। यसले पूरै छवि फेरि सिर्जना गर्दैन।

वैकल्पिक छुट्टै OCR का लागि प्रयोग गर्नुहोस् **Document Intelligence Read** API संस्करण `2024-11-30`प्रयोग गर्नुहोस्। Document Intelligence स्रोत वा Foundry/यो API समर्थन गर्ने Azure AI Services स्रोत प्रयोग गर्नुहोस्। यसलाई चयन गर्न `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`प्रयोग गर्नुहोस्। OCR प्रमाण-पत्रहरूमा तलका उही `AZURE_AI_SERVICE_*` चरहरू प्रयोग हुन्छन्, क्रमाङ्कित fallback सेटहरू पनि समावेश छन्।

स्रोत PNG, JPEG र WebP छविहरूलाई रेन्डररको पिक्सेल ग्रिड नबदली OCR का लागि PNG मा रूपान्तरण गरिन्छ। विद्यमान रेन्डररमा जस्तै, एनिमेटेड छविको पहिलो फ्रेम मात्र अनुवाद गरिन्छ।

Document Intelligence चयन गर्दा Read सँगको जडान प्रत्यक्ष रूपमा जाँचिन्छ।

आफ्नो Azure AI परियोजनामा Azure AI Services कुञ्जी र endpoint खोज्नुहोस्।

![Azure AI सेवासम्बन्धी जानकारी खोज्नुहोस्](../../../docs/assets/find-azure-ai-info.png)

टिपोट गर्नुहोस्:

- Azure AI Service endpoint
- Azure AI Service API कुञ्जी

## वातावरणीय चरहरू

प्रमाण-पत्रहरू आफ्नो `.env` फाइल वा CI secrets मा थप्नुहोस्।

```bash
# Separate OCR with Document Intelligence Read
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"

# Example text provider for translating extracted lines
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

पाठ मोडेल कन्फिगर गर्न मिल्छ: Terra एउटा उदाहरण हो, अनिवार्य रूपमा प्रयोग गर्नुपर्ने मोडेल होइन। Luna प्रयोग गर्न, मोडेल र डिप्लोयमेन्ट चरहरू आफ्नो उपलब्ध Luna डिप्लोयमेन्टअनुसार सेट गर्नुहोस्। चयन गरिएको डिप्लोयमेन्टले संरचित अनुवाद आउटपुट समर्थन गर्नुपर्छ र प्रत्येक OCR लाइनका लागि एउटा आउटपुट कायम राख्नुपर्छ।

तपाईं `azure_openai` चयनित राखेर उही `AZURE_AI_SERVICE_*` प्रमाण-पत्रहरूलाई fallback का रूपमा पनि कन्फिगर गर्न सक्नुहुन्छ। Azure OpenAI ले अमान्य वा काटिएको छवि प्रतिक्रिया दिएमा, Co-op Translator ले त्यस छवि र भाषाका लागि मात्र पुनःप्रयास गरी Document Intelligence Read प्रयोग गर्छ र निकालिएका लाइनहरूलाई साना समूहमा अनुवाद गर्छ। OCR प्रमाण-पत्र नभएमा, मूल प्रतिक्रिया त्रुटि देखाइन्छ।

पहिले छवि-मात्र अनुवादको सानो परीक्षण चलाउनुहोस्:

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

असफल छविहरूलाई गैर-शून्य आंशिक-असफलता CLI exit सहित असफलताका रूपमा रिपोर्ट गरिन्छ। तिनको ठाउँमा मूल छविका सफल देखिने प्रतिलिपिहरू राखिँदैन, र अर्को रनमा पुनःप्रयास गरिन्छ। पाठ नचिनिएका सफल छविहरूले भने मूल छवि कायम राख्न सक्छन्। सफलता स्थिति स्पष्ट रूपमा रेकर्ड हुनुअघि सिर्जना गरिएको छवि मेटाडेटा एकपटक पुनःप्रक्रिया गरिन्छ, किनकि पुरानो मेटाडेटाले मूल छविमा फर्किएको असफलता जनाउन सक्छ।

Co-op Translator ले वैकल्पिक fallback प्रमाण-पत्र सेटहरूलाई पनि समर्थन गर्छ। जस्ता प्रत्यय प्रयोग गरेर प्रदायकको पूरा सेट प्रतिलिपि गर्नुहोस् `_1` वा `_2`; fallback सेटका सबै चरमा एउटै प्रत्यय हुनुपर्छ।

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## अर्का चरणहरू

- फर्कनुहोस् [कन्फिगरेसनमा](configuration.md) स्थानीय वा CI वातावरणीय चरहरू सेटअप गर्न।
- अनुवाद आदेशहरूका लागि [CLI सन्दर्भ](cli.md) प्रयोग गर्नुहोस्।
- स्वचालित अनुवाद pull request हरूका लागि [GitHub Actions](github-actions.md) प्रयोग गर्नुहोस्।
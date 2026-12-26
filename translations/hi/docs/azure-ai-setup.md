# Azure AI सेटअप

Azure OpenAI को टेक्स्ट और छवियों के अनुवाद के लिए कॉन्फ़िगर करने या अलग OCR सेवा जोड़ने के लिए इस गाइड का उपयोग करें।

## Azure Vision Image Analysis से माइग्रेट करें

!!! warning "Azure Vision Image Analysis 4.0, 25 सितंबर 2028 को सेवा से हट जाएगा"
    Microsoft ने [Image Analysis 4.0 को अप्रचलित घोषित कर दिया है](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis). सेवा हटने के बाद अनुरोध विफल हो जाएंगे। इस प्रोवाइडर का अस्थायी रूप से उपयोग जारी रखने के लिए, स्पष्ट रूप से सेट करें `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` और Azure AI Service के क्रेडेंशियल बनाए रखें।

0.25.0 से, यदि प्रोवाइडर सेट नहीं है या खाली है, तो **Azure OpenAI पर GPT-6.1 Terra**. चुना जाता है। इससे पूरी छवि आपके कॉन्फ़िगर किए गए Azure OpenAI संसाधन पर भेजी जाती है, भले ही अलग OCR कुंजियाँ मौजूद हों। अपग्रेड करने से पहले अपनी डेटा प्रबंधन आवश्यकताओं और डिप्लॉयमेंट की जाँच करें। इसका असर `translate -img`पर पड़ता है—ऐसे रन जिनमें कोई content-type फ़्लैग नहीं होता, और वे API वर्कफ़्लो जो छवियों का अनुवाद करते हैं। केवल टेक्स्ट वाले रन प्रभावित नहीं होते।

अपने प्रोजेक्ट की `.env` फ़ाइल या अनुवाद चरण के `env` को GitHub Actions में इन विकल्पों में से किसी एक पर सेट करें।

| प्रोवाइडर | सेट करें `CO_OP_TRANSLATOR_VISION_PROVIDER` को | जाँचने योग्य बातें |
| --- | --- | --- |
| [Azure OpenAI पर GPT-6.1 Terra](#translate-images-with-azure-openai) | `azure_openai` (डिफ़ॉल्ट) | अपना Terra डिप्लॉयमेंट कॉन्फ़िगर करें। अलग OCR कुंजी या एंडपॉइंट की आवश्यकता नहीं है। |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | अपना टेक्स्ट मॉडल बनाए रखें। जाँचें कि `AZURE_AI_SERVICE_ENDPOINT` के पीछे का संसाधन Read का समर्थन करता है और कुंजी उसी संसाधन की है। |


Microsoft की [OCR माइग्रेशन गाइड](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) में Document Intelligence को एक विकल्प के रूप में सूचीबद्ध किया गया है। पूरा वर्कफ़्लो बदलने से पहले नए प्रोवाइडर को एक नई छवि के साथ जाँचें। मौजूदा अनुवाद कैश से फिर इस्तेमाल किए जा सकते हैं।

## आवश्यकताएँ

- Azure सदस्यता।
- Azure AI संसाधन और मॉडल डिप्लॉयमेंट बनाने या उनका उपयोग करने की अनुमति।
- आपके चुने हुए प्रोवाइडर के लिए आवश्यक Azure संसाधनों तक पहुँच।

## Azure AI प्रोजेक्ट बनाएँ

1. खोलें [Azure AI Foundry](https://ai.azure.com).
2. प्रोजेक्ट बनाएँ या चुनें।
3. प्रोजेक्ट के लिए AI हब बनाएँ या चुनें।
4. बन जाने के बाद प्रोजेक्ट का ओवरव्यू खोलें।

## Azure OpenAI मॉडल डिप्लॉय करें

1. प्रोजेक्ट में **Models + endpoints**.
2. चुनें **Deploy model**.
3. डिफ़ॉल्ट छवि वर्कफ़्लो के लिए `gpt-6.1-terra` चुनें, या टेक्स्ट के लिए अपना पसंदीदा मॉडल चुनें।
4. मॉडल डिप्लॉय करें।
5. एंडपॉइंट, डिप्लॉयमेंट का नाम, मॉडल का नाम, API कुंजी और API संस्करण लिख लें।

!!! note
    Azure OpenAI API संस्करण, Azure AI Foundry में दिखाए गए मॉडल संस्करण से अलग होता है। अपने डिप्लॉयमेंट के लिए समर्थित API संस्करण चुनें।

## Azure OpenAI से छवियों का अनुवाद करें

जब `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`का उपयोग किया जाता है, तो छवियों के लिए आपका चैट डिप्लॉयमेंट इस्तेमाल होता है। किसी अन्य टेक्स्ट मॉडल के साथ, छवियों के लिए डिफ़ॉल्ट रूप से उसी Azure संसाधन पर नाम वाला डिप्लॉयमेंट इस्तेमाल होता है `gpt-6.1-terra` को इनमें से किसी भी नाम को बदलने के लिए सेट करें। क्रमांकित क्रेडेंशियल सेट के लिए, मेल खाता प्रत्यय इस्तेमाल करें, जैसे `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` । यह सेटिंग टेक्स्ट अनुवाद को कभी नहीं बदलती। Co-op Translator डिप्लॉयमेंट उपलब्ध नहीं कराता और न ही प्रोवाइडर अपने-आप बदलता है। `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`।

ऐसा डिप्लॉयमेंट इस्तेमाल करें जो Azure OpenAI v1 Chat Completions एंडपॉइंट पर छवि इनपुट, JSON ऑब्जेक्ट प्रतिक्रियाओं और कम रीजनिंग प्रयास का समर्थन करता हो। नीचे दिए गए उदाहरण में GPT-6.1 Terra का उपयोग है। डिप्लॉयमेंट के नाम को Foundry में आपके चुने हुए नाम से बदलें।

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

चलाएँ `translate -l ko -img --root-dir ./sample-images --concurrency 1` नई छवियों वाले किसी छोटे फ़ोल्डर पर। मौजूदा अनुवाद स्रोत के आधार पर कैश किए जाते हैं, इसलिए केवल प्रोवाइडर बदलने से उनका नवीनीकरण नहीं होता।

- यह मोड पहला पूरा फ़्रेम आपके कॉन्फ़िगर किए गए Azure OpenAI डिप्लॉयमेंट पर भेजता है। आप अलग OCR सेटअप छोड़ सकते हैं और `AZURE_AI_SERVICE_*`को छोड़ सकते हैं। मानक Azure OpenAI कॉन्फ़िगरेशन और हेल्थ चेक के लिए API संस्करण बनाए रखें।
- स्टार्टअप जाँचों के बाद—जिनमें एक छोटी छवि की जाँच भी शामिल है—हर छवि और लक्ष्य भाषा के लिए एक अनुरोध स्रोत टेक्स्ट, अनुवाद और आयत लौटाता है। क्रमांकित क्रेडेंशियल सेट पर फ़ॉलबैक से अतिरिक्त अनुरोध हो सकते हैं। हर डिप्लॉयमेंट में समान क्षमताएँ होनी चाहिए।
- रेंडरर अपरिवर्तित टेक्स्ट को उसकी जगह पर रहने देता है। अनुपलब्ध, अमान्य या सिकुड़े हुए आयत, और अधूरी प्रतिक्रियाएँ, छवि को सहेजने से पहले विफल कर देती हैं। स्पष्ट रूप से दी गई खाली सूची मूल छवि को बनाए रखती है।
- प्रकाशित करने से पहले परिणामों की जाँच करें। शब्द सही होने पर भी छोटे लेबल, घुमाया हुआ टेक्स्ट, लपेटे गए वाक्य और पास के आइकन गलत जगह पर हो सकते हैं।

## अलग छवि OCR कॉन्फ़िगर करें

छवि अनुवाद में टेक्स्ट और पिक्सेल बहुभुज निकाले जाते हैं, टेक्स्ट का अनुवाद किया जाता है, और फिर अनुवादित पंक्तियों को स्रोत छवि पर रेंडर किया जाता है। पूरी छवि दोबारा नहीं बनाई जाती।

वैकल्पिक अलग OCR के लिए, **Document Intelligence Read** का API संस्करण `2024-11-30`इस्तेमाल करें। Document Intelligence संसाधन या Foundry के ऐसे/Azure AI Services संसाधन का उपयोग करें जो इस API का समर्थन करता हो। इसे `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`से चुनें। OCR क्रेडेंशियल नीचे दिए गए समान `AZURE_AI_SERVICE_*` वेरिएबल का उपयोग करते हैं, जिनमें क्रमांकित फ़ॉलबैक सेट भी शामिल हैं।

स्रोत PNG, JPEG और WebP छवियों को OCR के लिए PNG में सामान्यीकृत किया जाता है, लेकिन रेंडरर का पिक्सेल ग्रिड नहीं बदलता। मौजूदा रेंडरर की तरह, ऐनिमेटेड छवि के केवल पहले फ़्रेम का अनुवाद किया जाता है।

Document Intelligence चुनने पर सीधे Read से कनेक्टिविटी की जाँच होती है।

अपने Azure AI प्रोजेक्ट में Azure AI Services कुंजी और एंडपॉइंट ढूँढ़ें।

![Azure AI सेवा की जानकारी ढूँढ़ें](../../../docs/assets/find-azure-ai-info.png)

लिख लें:

- Azure AI Service एंडपॉइंट
- Azure AI Service API कुंजी

## पर्यावरण वेरिएबल

क्रेडेंशियल अपनी `.env` फ़ाइल या CI सीक्रेट्स में जोड़ें।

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

टेक्स्ट मॉडल कॉन्फ़िगर किया जा सकता है: Terra एक उदाहरण है, कोई हार्डकोड की गई अनिवार्यता नहीं। Luna का उपयोग करने के लिए, मॉडल और डिप्लॉयमेंट वेरिएबल को अपने उपलब्ध Luna डिप्लॉयमेंट पर सेट करें। चुने गए डिप्लॉयमेंट को संरचित अनुवाद आउटपुट का समर्थन करना चाहिए और OCR की हर पंक्ति के लिए एक आउटपुट बनाए रखना चाहिए।

आप `azure_openai` को चुना हुआ रख सकते हैं और समान `AZURE_AI_SERVICE_*` क्रेडेंशियल को फ़ॉलबैक के रूप में कॉन्फ़िगर कर सकते हैं। यदि Azure OpenAI छवि की अमान्य या अधूरी प्रतिक्रिया देता है, तो Co-op Translator केवल उसी छवि और भाषा के लिए Document Intelligence Read के साथ फिर से प्रयास करता है और निकाली गई पंक्तियों का छोटे बैच में अनुवाद करता है। OCR क्रेडेंशियल न होने पर, मूल प्रतिक्रिया की त्रुटि बताई जाती है।

पहले केवल छवियों का छोटा अनुवाद चलाएँ:

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

विफल छवियों को विफलता के रूप में रिपोर्ट किया जाता है और CLI आंशिक विफलता के गैर-शून्य एक्ज़िट कोड के साथ समाप्त होता है। उनकी जगह मूल छवि की ऐसी प्रतियाँ नहीं दी जातीं जो सफल दिखें, और अगले रन में फिर प्रयास किया जाता है। सफल छवियों में पहचाना गया कोई टेक्स्ट न होने पर भी मूल छवि रखी जा सकती है। स्पष्ट सफलता स्थिति दर्ज किए जाने से पहले बनाया गया छवि मेटाडेटा एक बार फिर प्रोसेस किया जाता है, क्योंकि पुराना मेटाडेटा मूल छवि पर फ़ॉलबैक की विफलता दर्शा सकता है।

Co-op Translator वैकल्पिक फ़ॉलबैक क्रेडेंशियल सेटों का भी समर्थन करता है। पूरे प्रोवाइडर सेट की प्रतिलिपि बनाकर ऐसे प्रत्यय जोड़ें `_1` या `_2`; फ़ॉलबैक सेट के सभी वेरिएबल का प्रत्यय एक जैसा होना चाहिए।

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## अगले चरण

- वापस जाएँ [कॉन्फ़िगरेशन](configuration.md) पर, ताकि स्थानीय या CI पर्यावरण वेरिएबल सेट किए जा सकें।
- अनुवाद कमांड के लिए [CLI संदर्भ](cli.md) का उपयोग करें।
- अनुवाद पुल रिक्वेस्ट स्वचालित करने के लिए [GitHub Actions](github-actions.md) का उपयोग करें।
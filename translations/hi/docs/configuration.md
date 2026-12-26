# कॉन्फ़िगरेशन

Co-op Translator को एक भाषा मॉडल प्रदाता की आवश्यकता है। छवि अनुवाद के लिए एक [छवि प्रदाता](#azure-ai-vision).

कॉन्फ़िगरेशन पर्यावरण चरों से पढ़ा जाता है। स्थानीय परियोजनाओं के लिए, उन्हें `.env` परियोजना की रूट डायरेक्टरी की फ़ाइल में रखें।

Azure संसाधन सेटअप के लिए, देखें [Azure AI सेटअप](azure-ai-setup.md).

## स्थानीय रनटाइम सेटअप

स्थानीय रूप से CLI चलाने से पहले वर्चुअल एन्वायरनमेंट का उपयोग करें। Co-op Translator Python 3.11 से 3.14 तक का समर्थन करता है।

सामान्य CLI उपयोग के लिए, प्रकाशित पैकेज को वर्चुअल एन्वायरनमेंट में इंस्टॉल करें:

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

### रिपॉज़िटरी डेवलपमेंट

रिपॉज़िटरी डेवलपमेंट के लिए, इसके बजाय परियोजना की रूट डायरेक्टरी से निर्भरताएँ इंस्टॉल करें:

```bash
poetry install
poetry run translate --help
```

CLI उपलब्ध होने के बाद, इसमें एक भाषा मॉडल प्रदाता कॉन्फ़िगर करें `.env`.

## प्रदाता चयन

टूल इस क्रम में प्रदाताओं का अपने-आप पता लगाता है:

1. Azure OpenAI
2. OpenAI
3. Anthropic

अनुवाद के लिए प्रदाता क्रेडेंशियल आवश्यक हैं, उन पूर्वावलोकनों को छोड़कर जैसे `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`और `run_review` नियतात्मक रखरखाव कार्रवाइयाँ हैं और इनके लिए प्रदाता क्रेडेंशियल आवश्यक नहीं हैं।

## मॉडल क्लाइंट बैकएंड

Co-op Translator 0.22.0 से, Azure OpenAI, OpenAI और Anthropic डिफ़ॉल्ट रूप से Microsoft Agent Framework का उपयोग करते हैं। सामान्य उपयोग के लिए बैकएंड सेटिंग की आवश्यकता नहीं है।

संगतता के लिए Semantic Kernel अस्थायी रूप से उपलब्ध है। इसे स्पष्ट रूप से चुनने के लिए, यह सेट करें:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Semantic Kernel का उपयोग करने पर, बहिष्करण की चेतावनी मिलती है। पैकेज को 0.23.0 में Semantic Kernel को वैकल्पिक निर्भरता बनाने और 0.24.0 में इंटीग्रेशन हटाने की योजना है, जो संगतता परिणामों और उपयोगकर्ता प्रतिक्रिया पर निर्भर है। Anthropic के लिए आवश्यक है `agent-framework`; स्पष्ट रूप से चयन करने पर `semantic-kernel` Anthropic के साथ उपयोग करने पर कॉन्फ़िगरेशन त्रुटि आती है। अमान्य मान चुपचाप किसी अन्य विकल्प पर जाने के बजाय, प्रदाता-आधारित अनुवादक के आरंभीकरण के दौरान त्रुटि देते हैं। परिनियोजन की प्रगति देखें और समस्याओं की सूचना यहाँ दें [GitHub इश्यू #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

Azure OpenAI का उपयोग तब करें, जब आपका मॉडल Azure AI Foundry या Azure OpenAI Service में डिप्लॉय किया गया हो।

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

अनुवाद शुरू होने से पहले कनेक्टिविटी जाँच एंडपॉइंट, API कुंजी, API संस्करण और डिप्लॉयमेंट नाम का उपयोग करती है।

## OpenAI

OpenAI API को सीधे कॉल करते समय OpenAI का उपयोग करें।

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` आवश्यक है, क्योंकि अनुवादक को API कॉल के लिए एक स्पष्ट चैट मॉडल चाहिए।

इसे `OPENAI_ORG_ID` और `OPENAI_BASE_URL` डिफ़ॉल्ट सेटअप के लिए अनसेट छोड़ें। संगठन ID केवल तभी जोड़ें, जब आपके खाते को इसकी आवश्यकता हो; और बेस URL केवल कस्टम एंडपॉइंट का उपयोग करते समय जोड़ें। वैकल्पिक सेटिंग के लिए प्लेसहोल्डर मान कॉपी न करें।

## Anthropic Claude

Claude API को सीधे कॉल करते समय Anthropic का उपयोग करें। एक [Anthropic API कुंजी](https://platform.claude.com/docs/en/get-started) बनाएँ और कोई समर्थित [Claude मॉडल ID](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` और `ANTHROPIC_MODEL` आवश्यक हैं। आपको इसे सेट करने की आवश्यकता नहीं है `CO_OP_TRANSLATOR_MODEL_CLIENT`; Agent Framework डिफ़ॉल्ट बैकएंड है।

इसे `ANTHROPIC_BASE_URL` Anthropic API के लिए अनसेट छोड़ें। इसे केवल तभी सेट करें, जब आप कस्टम एंडपॉइंट का उपयोग कर रहे हों।

`ANTHROPIC_MAX_TOKENS` का डिफ़ॉल्ट मान है `8192`, जिससे Meitei Mayek जैसी टोकन-सघन स्क्रिप्ट के लिए जगह बचती है। यदि आपका मॉडल या Anthropic-संगत एंडपॉइंट इससे कम आउटपुट की सीमा तय करता है, तो इसे घटाएँ।

## Azure AI Vision

छवि अनुवाद के लिए डिफ़ॉल्ट है [Azure OpenAI पर GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)। यह Terra चैट डिप्लॉयमेंट का उपयोग करता है या, किसी अन्य टेक्स्ट मॉडल के लिए, उस डिप्लॉयमेंट का जिसका नाम है `gpt-6.1-terra`सेट करें `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` कस्टम डिप्लॉयमेंट के लिए। अलग OCR कुंजियाँ डिफ़ॉल्ट को नहीं बदलतीं।

अलग OCR के लिए, अपने मौजूदा टेक्स्ट प्रदाता के साथ Document Intelligence Read कॉन्फ़िगर करें (Azure OpenAI, OpenAI या Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

लेगेसी प्रदाता के लिए आवश्यक है `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`। Microsoft Image Analysis 4.0 को इस तारीख़ को बंद कर देगा: **25 सितंबर, 2028**. [माइग्रेशन के चरण देखें](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

यदि छवि अनुवाद चुना गया है और `-img`, `images=True`या कोई कंटेंट-टाइप फ़िल्टर नहीं है, तो टूल अनुवाद शुरू होने से पहले Vision कॉन्फ़िगरेशन की पुष्टि करता है।

## एकाधिक क्रेडेंशियल सेट

कॉन्फ़िगरेशन लेयर, चरों के नाम के अंत में एक ही इंडेक्स जोड़कर कई क्रेडेंशियल सेट का समर्थन करती है:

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

हर सेट पूरा होना चाहिए। अनुवाद आगे बढ़ने से पहले हेल्थ चेक एक काम करने वाला सेट चुनता है।

OpenAI और Anthropic भी इसी सफ़िक्स परंपरा का समर्थन करते हैं। क्रेडेंशियल सेट के हर चर में एक ही सफ़िक्स रखें, वैकल्पिक मानों सहित, जैसे `OPENAI_BASE_URL_1` या `ANTHROPIC_BASE_URL_1`.

## कमांड आवश्यकताएँ

| कमांड या API | LLM आवश्यक | Vision आवश्यक | टिप्पणियाँ |
| --- | --- | --- | --- |
| `translate -md` | हाँ | नहीं | केवल Markdown का अनुवाद करता है। |
| `translate -nb` | हाँ | नहीं | केवल नोटबुक का अनुवाद करता है। |
| `translate -img` | हाँ | हाँ | केवल छवियों का अनुवाद करता है। |
| `translate` बिना किसी प्रकार फ़्लैग के | हाँ | हाँ | डिफ़ॉल्ट मोड में Markdown, नोटबुक और छवियाँ शामिल हैं। |
| `evaluate` | हाँ | नहीं | LLM मूल्यांकन का उपयोग करता है, जब तक कि `--fast` चुना न गया हो। |
| `migrate-links` | नहीं | नहीं | प्रदाता कॉल के बिना स्थानीय लिंक माइग्रेशन करता है। |
| `co-op-review` | नहीं | नहीं | नियतात्मक अनुवाद संरचना, नवीनता, Markdown, नोटबुक और स्थानीय लिंक की जाँच करता है। |
| `run_translation(markdown=True)` | हाँ | नहीं | प्रोग्रामेटिक Markdown अनुवाद। |
| `run_translation(images=True)` | हाँ | हाँ | प्रोग्रामेटिक छवि अनुवाद। |
| `run_review(...)` | नहीं | नहीं | प्रोग्रामेटिक नियतात्मक समीक्षा। |

## आउटपुट डायरेक्टरी

डिफ़ॉल्ट टेक्स्ट अनुवाद आउटपुट:

```text
translations/<language-code>/<source-relative-path>
```

डिफ़ॉल्ट अनुवादित छवि आउटपुट:

```text
translated_images/<language-code>/<source-relative-path>
```

Python API इन डायरेक्टरियों को ओवरराइड कर सकता है `translations_dir` और `image_dir`.
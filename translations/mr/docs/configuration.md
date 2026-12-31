# कॉन्फिगरेशन

Co-op Translator ला एका भाषा मॉडेल प्रदात्याची आवश्यकता आहे. प्रतिमा अनुवादासाठी [प्रतिमा प्रदात्याची](#azure-ai-vision).

कॉन्फिगरेशन पर्यावरणीय चलांमधून वाचले जाते. स्थानिक प्रकल्पांसाठी, ती `.env` प्रकल्पाच्या मूळ निर्देशिकेतील फाइलमध्ये ठेवा.

Azure संसाधन सेटअपसाठी, पाहा [Azure AI सेटअप](azure-ai-setup.md).

## स्थानिक रनटाइम सेटअप

CLI स्थानिक पातळीवर चालवण्यापूर्वी आभासी वातावरण वापरा. Co-op Translator Python 3.11 ते 3.14 पर्यंतच्या आवृत्त्यांना समर्थन देतो.

सामान्य CLI वापरासाठी, प्रकाशित पॅकेज आभासी वातावरणात स्थापित करा:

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

### रेपॉझिटरी विकास

रेपॉझिटरी विकासासाठी, त्याऐवजी प्रकल्पाच्या मूळ निर्देशिकेतून अवलंबित्वे स्थापित करा:

```bash
poetry install
poetry run translate --help
```

CLI उपलब्ध झाल्यानंतर, येथे एका भाषा मॉडेल प्रदात्याचे कॉन्फिगरेशन करा `.env`.

## प्रदाता निवड

हे साधन खालील क्रमाने प्रदाते आपोआप शोधते:

1. Azure OpenAI
2. OpenAI
3. Anthropic

यासारख्या पूर्वावलोकनांव्यतिरिक्त अनुवादासाठी प्रदात्याची क्रेडेन्शियल्स आवश्यक आहेत `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`आणि `run_review` या निर्धारक देखभाल क्रिया आहेत आणि त्यांना प्रदात्याची क्रेडेन्शियल्स आवश्यक नाहीत.

## मॉडेल क्लायंट बॅकएंड

Co-op Translator 0.22.0 पासून, Azure OpenAI, OpenAI आणि Anthropic हे डीफॉल्टनुसार Microsoft Agent Framework वापरतात. सामान्य वापरासाठी बॅकएंड सेटिंगची आवश्यकता नाही.

सुसंगततेसाठी Semantic Kernel तात्पुरते उपलब्ध आहे. ते स्पष्टपणे निवडण्यासाठी, हे सेट करा:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Semantic Kernel वापरल्यास अवमूल्यनाची चेतावणी दिसते. सुसंगततेचे निकाल आणि वापरकर्त्यांच्या अभिप्रायाच्या अधीन राहून, 0.23.0 मध्ये Semantic Kernel ला पर्यायी अवलंबित्व बनवण्याची आणि 0.24.0 मध्ये एकत्रीकरण काढून टाकण्याची योजना आहे. Anthropic साठी आवश्यक आहे `agent-framework`; Anthropic सह स्पष्टपणे निवडल्यास `semantic-kernel` कॉन्फिगरेशन त्रुटी येते. अवैध मूल्यांमुळे प्रदात्यावर आधारित अनुवादक सुरू करताना त्रुटी येते; त्याऐवजी ते शांतपणे पर्यायी पर्याय निवडत नाही. रोलआउटवर लक्ष ठेवा आणि अडथळ्यांची नोंद येथे करा [GitHub समस्या #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

तुमचे मॉडेल Azure AI Foundry किंवा Azure OpenAI Service मध्ये तैनात केले असल्यास Azure OpenAI वापरा.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

अनुवाद सुरू होण्यापूर्वी कनेक्टिव्हिटी तपासणी एंडपॉइंट, API की, API आवृत्ती आणि तैनातीचे नाव वापरते.

## OpenAI

OpenAI API ला थेट कॉल करताना OpenAI वापरा.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` हे आवश्यक आहे, कारण API कॉलसाठी अनुवादकाला स्पष्टपणे निर्दिष्ट केलेले चॅट मॉडेल लागते.

रिक्त ठेवा `OPENAI_ORG_ID` आणि `OPENAI_BASE_URL` डीफॉल्ट सेटअपसाठी रिक्त ठेवा. तुमच्या खात्याला आवश्यक असल्यासच संस्थेचा ID जोडा; आणि सानुकूल एंडपॉइंट वापरत असल्यासच बेस URL जोडा. पर्यायी सेटिंग्जसाठी प्लेसहोल्डर मूल्ये कॉपी करू नका.

## Anthropic Claude

Claude API ला थेट कॉल करताना Anthropic वापरा. तयार करा [Anthropic API की](https://platform.claude.com/docs/en/get-started) आणि समर्थित निवडा [Claude मॉडेल ID](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` आणि `ANTHROPIC_MODEL` आवश्यक आहेत. तुम्हाला सेट करण्याची गरज नाही `CO_OP_TRANSLATOR_MODEL_CLIENT`; Agent Framework हे डीफॉल्ट बॅकएंड आहे.

रिक्त ठेवा `ANTHROPIC_BASE_URL` Anthropic API साठी रिक्त ठेवा. सानुकूल एंडपॉइंट वापरत असाल तेव्हाच हे सेट करा.

`ANTHROPIC_MAX_TOKENS` डीफॉल्ट मूल्य आहे `8192`, ज्यामुळे Meitei Mayek सारख्या टोकन-दाट स्क्रिप्टसाठी पुरेशी जागा राहते. तुमचे मॉडेल किंवा Anthropic-सुसंगत एंडपॉइंट यापेक्षा कमी आउटपुट मर्यादा घालत असल्यास हे मूल्य कमी करा.

## Azure AI Vision

प्रतिमा अनुवादासाठी डीफॉल्ट मॉडेल [Azure OpenAI वरील GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)आहे. हे Terra चॅट तैनाती वापरते किंवा वेगळ्या मजकूर मॉडेलसाठी, असे नाव असलेली तैनाती वापरते `gpt-6.1-terra`सेट करा `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` सानुकूल तैनातीसाठी. स्वतंत्र OCR की डीफॉल्ट बदलत नाहीत.

स्वतंत्र OCR साठी, तुमच्या विद्यमान मजकूर प्रदात्यासोबत Document Intelligence Read कॉन्फिगर करा (Azure OpenAI, OpenAI किंवा Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

जुन्या प्रदात्यासाठी आवश्यक आहे `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. Microsoft Image Analysis 4.0 सेवा बंद करेल **25 सप्टेंबर 2028**. [स्थलांतराच्या पायऱ्या पाहा](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

प्रतिमा अनुवाद निवडल्यास `-img`, `images=True`, किंवा सामग्री-प्रकार फिल्टर नसल्यास, अनुवाद सुरू होण्यापूर्वी हे साधन Vision कॉन्फिगरेशनची पडताळणी करते.

## अनेक क्रेडेन्शियल संच

कॉन्फिगरेशन स्तर समान निर्देशांक वापरून चलांना प्रत्यय जोडून अनेक क्रेडेन्शियल संचांना समर्थन देतो:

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

प्रत्येक संच पूर्ण असणे आवश्यक आहे. अनुवाद पुढे जाण्यापूर्वी आरोग्य तपासणी कार्यरत संच निवडते.

OpenAI आणि Anthropic समान प्रत्यय पद्धतीला समर्थन देतात. पर्यायी मूल्यांसह क्रेडेन्शियल संचातील प्रत्येक चलाला समान प्रत्यय द्या, जसे की `OPENAI_BASE_URL_1` किंवा `ANTHROPIC_BASE_URL_1`.

## कमांड आवश्यकता

| कमांड किंवा API | LLM आवश्यक | Vision आवश्यक | नोंदी |
| --- | --- | --- | --- |
| `translate -md` | होय | नाही | फक्त Markdown चे अनुवाद करते. |
| `translate -nb` | होय | नाही | फक्त नोटबुक्सचे अनुवाद करते. |
| `translate -img` | होय | होय | फक्त प्रतिमांचे अनुवाद करते. |
| `translate` प्रकाराचे फ्लॅग नसताना | होय | होय | डीफॉल्ट मोडमध्ये Markdown, नोटबुक्स आणि प्रतिमा समाविष्ट असतात. |
| `evaluate` | होय | नाही | निवडले नसल्यास LLM मूल्यमापन वापरते `--fast` निवडले आहे. |
| `migrate-links` | नाही | नाही | प्रदाता कॉल न करता स्थानिक लिंक स्थलांतर करते. |
| `co-op-review` | नाही | नाही | अनुवादाची रचना, अद्ययावतपणा, Markdown, नोटबुक आणि स्थानिक लिंक तपासण्या निर्धारक पद्धतीने चालवते. |
| `run_translation(markdown=True)` | होय | नाही | प्रोग्रॅमॅटिक Markdown अनुवाद. |
| `run_translation(images=True)` | होय | होय | प्रोग्रॅमॅटिक प्रतिमा अनुवाद. |
| `run_review(...)` | नाही | नाही | प्रोग्रॅमॅटिक निर्धारक पुनरावलोकन. |

## आउटपुट निर्देशिका

डीफॉल्ट मजकूर अनुवाद आउटपुट:

```text
translations/<language-code>/<source-relative-path>
```

डीफॉल्ट अनुवादित प्रतिमा आउटपुट:

```text
translated_images/<language-code>/<source-relative-path>
```

Python API या निर्देशिकांना बदलू शकते; त्यासाठी वापरा `translations_dir` आणि `image_dir`.
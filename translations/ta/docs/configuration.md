# உள்ளமைவு

Co-op Translator-க்கு ஒரு மொழி மாதிரி வழங்குநர் தேவை. பட மொழிபெயர்ப்புக்கு ஒரு [பட வழங்குநரும்](#azure-ai-vision).

உள்ளமைவு சூழல் மாறிகளில் இருந்து வாசிக்கப்படுகிறது. உள்ளூர் திட்டங்களுக்கு, அவற்றை `.env` திட்டத்தின் மூலக் கோப்பகத்தில் உள்ள கோப்பில் வைக்கவும்.

Azure வள அமைப்பைப் பற்றி அறிய, [Azure AI அமைவு](azure-ai-setup.md).

## உள்ளூர் இயக்கநேர அமைவு

CLI-ஐ உள்ளூரில் இயக்குவதற்கு முன் மெய்நிகர் சூழலைப் பயன்படுத்தவும். Co-op Translator Python 3.11 முதல் 3.14 வரையிலான பதிப்புகளை ஆதரிக்கிறது.

வழக்கமான CLI பயன்பாட்டிற்கு, வெளியிடப்பட்ட தொகுப்பை மெய்நிகர் சூழலுக்குள் நிறுவவும்:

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

### களஞ்சிய மேம்பாடு

களஞ்சிய மேம்பாட்டிற்கு, அதற்குப் பதிலாக திட்டத்தின் மூலக் கோப்பகத்திலிருந்து சார்புகளை நிறுவவும்:

```bash
poetry install
poetry run translate --help
```

CLI கிடைத்ததும், ஒரு மொழி மாதிரி வழங்குநரை உள்ளமைக்கவும் `.env`.

## வழங்குநர் தேர்வு

கருவி வழங்குநர்களை இந்த வரிசையில் தானாகக் கண்டறியும்:

1. Azure OpenAI
2. OpenAI
3. Anthropic

முன்னோட்டங்கள் போன்றவற்றைத் தவிர, மொழிபெயர்ப்புக்கு வழங்குநரின் அங்கீகாரச் சான்றுகள் தேவை `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`மற்றும் `run_review` நிர்ணயிக்கப்பட்ட பராமரிப்புச் செயல்பாடுகள் என்பதால், அவற்றுக்கு வழங்குநரின் அங்கீகாரச் சான்றுகள் தேவையில்லை.

## மாதிரி கிளையன்ட் பின்தளம்

Co-op Translator 0.22.0 முதல், Azure OpenAI, OpenAI மற்றும் Anthropic ஆகியவை இயல்பாக Microsoft Agent Framework-ஐப் பயன்படுத்துகின்றன. வழக்கமான பயன்பாட்டிற்கு பின்தள அமைப்பு எதுவும் தேவையில்லை.

இணக்கத்தன்மைக்காக Semantic Kernel தற்காலிகமாகக் கிடைக்கிறது. அதை வெளிப்படையாகத் தேர்ந்தெடுக்க, இதை அமைக்கவும்:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Semantic Kernel-ஐப் பயன்படுத்தினால், அது நீக்கப்படவுள்ளதாக எச்சரிக்கை வெளியிடப்படும். இணக்கத்தன்மை முடிவுகள் மற்றும் பயனர் கருத்துகளுக்கு உட்பட்டு, 0.23.0 பதிப்பில் Semantic Kernel-ஐ விருப்பச் சார்பாக மாற்றவும், 0.24.0 பதிப்பில் ஒருங்கிணைப்பை அகற்றவும் திட்டமிடப்பட்டுள்ளது. Anthropic-க்கு இது தேவை `agent-framework`; Anthropic உடன் இதை வெளிப்படையாகத் தேர்ந்தெடுத்தால் `semantic-kernel` உள்ளமைவுப் பிழை ஏற்படும். தவறான மதிப்புகள் அமைதியாக மாற்றுப் பின்தளத்திற்குச் செல்வதற்குப் பதிலாக, வழங்குநரைப் பயன்படுத்தும் மொழிபெயர்ப்பி தொடக்கத்தின்போது தோல்வியடையும். வெளியீட்டைக் கண்காணித்து, தடைகளை இங்கே தெரிவிக்கவும்: [GitHub சிக்கல் #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

உங்கள் மாதிரி Azure AI Foundry அல்லது Azure OpenAI Service-இல் பயன்படுத்தப்பட்டிருந்தால் Azure OpenAI-ஐப் பயன்படுத்தவும்.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

மொழிபெயர்ப்பு தொடங்குவதற்கு முன், இணைப்புச் சோதனை முனைப்புள்ளி, API விசை, API பதிப்பு மற்றும் பயன்பாட்டுப் பெயரைப் பயன்படுத்துகிறது.

## OpenAI

OpenAI API-ஐ நேரடியாக அழைக்கும்போது OpenAI-ஐப் பயன்படுத்தவும்.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` API அழைப்புகளுக்கு மொழிபெயர்ப்பிக்குத் தெளிவாகக் குறிப்பிடப்பட்ட அரட்டை மாதிரி தேவைப்படுவதால் இது அவசியம்.

விடவும் `OPENAI_ORG_ID` மற்றும் `OPENAI_BASE_URL` இயல்புநிலை அமைப்பிற்கு அமைக்காமல் விடவும். உங்கள் கணக்கிற்கு அமைப்பு ID தேவைப்பட்டால் மட்டுமே அதைச் சேர்க்கவும்; தனிப்பயன் முனைப்புள்ளியைப் பயன்படுத்தும்போது மட்டுமே அடிப்படை URL-ஐச் சேர்க்கவும். விருப்ப அமைப்புகளுக்கான மாதிரி மதிப்புகளை நகலெடுக்க வேண்டாம்.

## Anthropic Claude

Claude API-ஐ நேரடியாக அழைக்கும்போது Anthropic-ஐப் பயன்படுத்தவும். உருவாக்கவும் [Anthropic API விசை](https://platform.claude.com/docs/en/get-started) மேலும் ஆதரிக்கப்படும் ஒன்றைத் தேர்ந்தெடுக்கவும் [Claude மாதிரி ID](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` மற்றும் `ANTHROPIC_MODEL` தேவை. இதை அமைக்க வேண்டியதில்லை `CO_OP_TRANSLATOR_MODEL_CLIENT`; Agent Framework இயல்புநிலை பின்தளமாகும்.

விடவும் `ANTHROPIC_BASE_URL` Anthropic API-க்கு அமைக்காமல் விடவும். தனிப்பயன் முனைப்புள்ளியைப் பயன்படுத்தும்போது மட்டுமே இதை அமைக்கவும்.

`ANTHROPIC_MAX_TOKENS` இயல்புநிலையாக `8192`ஆக இருக்கும்; இது Meitei Mayek போன்ற டோக்கன் அடர்த்தி அதிகமுள்ள ஸ்கிரிப்ட்களுக்கு இடமளிக்கிறது. உங்கள் மாதிரி அல்லது Anthropic-இணக்கமான முனைப்புள்ளி இதைவிடக் குறைவான வெளியீட்டையே அனுமதித்தால், இதைக் குறைக்கவும்.

## Azure AI Vision

பட மொழிபெயர்ப்பில் இயல்பாகப் பயன்படுத்தப்படுவது [Azure OpenAI-இல் GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)ஆகும். இது Terra அரட்டை deployment-ஐப் பயன்படுத்தும்; அல்லது வேறொரு உரை மாதிரிக்கு, பெயரிடப்பட்ட deployment-ஐப் பயன்படுத்தும் `gpt-6.1-terra`அமைக்கவும் `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` தனிப்பயன் deployment-க்கு. தனி OCR விசைகள் இயல்புநிலையை மாற்றாது.

தனி OCR-க்கு, ஏற்கெனவே உள்ள உங்கள் உரை வழங்குநருடன் Document Intelligence Read-ஐ உள்ளமைக்கவும் (Azure OpenAI, OpenAI அல்லது Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

பழைய வழங்குநருக்கு இது தேவை `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`Microsoft, Image Analysis 4.0-ஐ ஓய்வுபெறச் செய்யும் தேதி **செப்டம்பர் 25, 2028**. [இடம்பெயர்வு படிகளைப் பார்க்கவும்](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

இதனுடன் பட மொழிபெயர்ப்பு தேர்ந்தெடுக்கப்பட்டால் `-img`, `images=True`அல்லது உள்ளடக்க வகை வடிகட்டி இல்லாவிட்டால், மொழிபெயர்ப்பு தொடங்குவதற்கு முன் கருவி Vision உள்ளமைவைச் சரிபார்க்கும்.

## பல அங்கீகாரச் சான்றுத் தொகுப்புகள்

மாறிகளுக்கு ஒரே குறியீட்டைச் சேர்ப்பதன் மூலம், பல அங்கீகாரச் சான்றுத் தொகுப்புகளை உள்ளமைவு அடுக்கு ஆதரிக்கிறது:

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

ஒவ்வொரு தொகுப்பும் முழுமையாக இருக்க வேண்டும். மொழிபெயர்ப்பு தொடர்வதற்கு முன், செயல்நிலைச் சோதனை பயன்படுத்தக்கூடிய தொகுப்பைத் தேர்ந்தெடுக்கும்.

OpenAI மற்றும் Anthropic ஆகியவையும் இதே குறியீட்டு மரபை ஆதரிக்கின்றன. விருப்ப மதிப்புகள் உட்பட, அங்கீகாரச் சான்றுத் தொகுப்பிலுள்ள ஒவ்வொரு மாறியையும் ஒரே குறியீட்டில் வைத்திருக்கவும்; எடுத்துக்காட்டாக `OPENAI_BASE_URL_1` அல்லது `ANTHROPIC_BASE_URL_1`.

## கட்டளைத் தேவைகள்

| கட்டளை அல்லது API | LLM தேவை | Vision தேவை | குறிப்புகள் |
| --- | --- | --- | --- |
| `translate -md` | ஆம் | இல்லை | Markdown-ஐ மட்டும் மொழிபெயர்க்கும். |
| `translate -nb` | ஆம் | இல்லை | நோட்புக்குகளை மட்டும் மொழிபெயர்க்கும். |
| `translate -img` | ஆம் | ஆம் | படங்களை மட்டும் மொழிபெயர்க்கும். |
| `translate` வகைக் கொடிகள் இல்லாமல் | ஆம் | ஆம் | இயல்புநிலை பயன்முறையில் Markdown, நோட்புக்குகள் மற்றும் படங்கள் அடங்கும். |
| `evaluate` | ஆம் | இல்லை | இது LLM மதிப்பீட்டைப் பயன்படுத்தும்; தவிர `--fast` தேர்ந்தெடுக்கப்பட்டால். |
| `migrate-links` | இல்லை | இல்லை | வழங்குநர் அழைப்புகள் இன்றி, இணைப்புகளை உள்ளூரில் இடம்பெயர்க்கும். |
| `co-op-review` | இல்லை | இல்லை | நிர்ணயிக்கப்பட்ட மொழிபெயர்ப்பு அமைப்பு, புதுப்பித்த நிலை, Markdown, நோட்புக் மற்றும் உள்ளூர் இணைப்புச் சரிபார்ப்புகளை இயக்கும். |
| `run_translation(markdown=True)` | ஆம் | இல்லை | நிரல்முறை Markdown மொழிபெயர்ப்பு. |
| `run_translation(images=True)` | ஆம் | ஆம் | நிரல்முறை பட மொழிபெயர்ப்பு. |
| `run_review(...)` | இல்லை | இல்லை | நிரல்முறை நிர்ணயிக்கப்பட்ட மதிப்பாய்வு. |

## வெளியீட்டு கோப்பகங்கள்

இயல்புநிலை உரை மொழிபெயர்ப்பு வெளியீடு:

```text
translations/<language-code>/<source-relative-path>
```

இயல்புநிலை மொழிபெயர்க்கப்பட்ட பட வெளியீடு:

```text
translated_images/<language-code>/<source-relative-path>
```

Python API இந்தக் கோப்பகங்களை மாற்றியமைக்கலாம் `translations_dir` மற்றும் `image_dir`.
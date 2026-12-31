# Co-op Translator

உங்கள் மூல உள்ளடக்கம் மாறும்போது, பலமொழி GitHub ஆவணங்களைப் புதுப்பித்த நிலையில் வைத்திருங்கள்.

மூல உள்ளடக்கத்தில் ஏற்பட்ட மாற்றங்களை Co-op Translator கண்டறிந்து, காலாவதியான மொழிபெயர்ப்புகளைப் புதுப்பித்து, Markdown, Jupyter நோட்புக்குகள் மற்றும் படங்களின் இணைப்புகளையும் அமைப்பையும் பாதுகாக்கிறது.

**AI முகவரைப் பயன்படுத்துதல்?** நிறுவவும் [Co-op Translator திறன்](./docs/agents.md) களஞ்சிய ஆவணங்களை மொழிபெயர்க்கவும், மாறிய கோப்புகளை ஒத்திசைக்கவும், முடிவுகளை மதிப்பாய்வு செய்யவும். பல மொழிகள், இணைக்கப்பட்ட ஆவணங்கள் அல்லது மீண்டும் மீண்டும் நிகழும் புதுப்பிப்புகளுக்கு ஒரே மாதிரியான பணிமுறை தேவைப்படும்போது இதைப் பயன்படுத்தவும்.

இதன் மூலம் Markdown மற்றும் நோட்புக்குகளை மொழிபெயர்க்கவும் **Azure OpenAI, OpenAI அல்லது Anthropic**. பட மொழிபெயர்ப்பிற்கான இயல்புநிலை **Azure OpenAI-இல் GPT-6.1 Terra**. இது ஒரே கோரிக்கையில் உரையை வாசித்து மொழிபெயர்க்கும்; பின்னர் ஏற்கெனவே உள்ள ரெண்டரர் அதை அசல் படத்தில் வைக்கும். [Terra-ஐ உள்ளமைக்கவும் அல்லது Document Intelligence Read-ஐத் தேர்ந்தெடுக்கவும்](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Document Intelligence சான்றுகள் உள்ளமைக்கப்பட்டிருந்தால், தவறான Azure OpenAI படப் பதிலை அந்தப் படம் மற்றும் மொழிக்காகத் தனித்த OCR மற்றும் உரை மொழிபெயர்ப்பைப் பயன்படுத்தி மீண்டும் முயற்சிக்கும்.

> [!WARNING]
> **0.24.x இலிருந்து மேம்படுத்துதல்** — பட வழங்குநர் எதுவும் தேர்ந்தெடுக்கப்படாதபோது, படச் செயலாக்கங்கள் இப்போது முழுப் படத்தையும் Azure OpenAI-க்கு அனுப்பும். மேம்படுத்துவதற்கு முன் உங்கள் Terra deployment-ஐ உள்ளமைக்கவும் அல்லது தனி OCR-க்கு `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` என அமைக்கவும். முந்தைய வழங்குநரைத் தற்காலிகமாகத் தொடர, `azure_computer_vision` என வெளிப்படையாக அமைக்கவும். Microsoft [Image Analysis 4.0-ஐ செப்டம்பர் 25, 2028 அன்று நிறுத்தும்](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). உரை மட்டும் கொண்ட செயலாக்கங்கள் பாதிக்கப்படாது.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Python தொகுப்பு](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![கன்டெய்னர்: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![உரிமம்: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![மாதாந்திரப் பதிவிறக்கங்கள்](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[தொடங்குங்கள்](#get-started)** · **[உண்மையான களஞ்சியங்களைப் பாருங்கள்](#see-co-op-translator-in-real-repositories)** · **[ஆவணங்களைப் படியுங்கள்](https://azure.github.io/co-op-translator/)**

## முடிவைப் பார்த்துவிட்டு முயற்சிக்கவும்

Co-op Translator பயன்பாட்டில் இருப்பதைப் பாருங்கள்: **AI Agents for Beginners**: ஆங்கிலம் மற்றும் கொரிய மொழிகளில் உள்ள அதே README பகுதி.

| ஆங்கிலம் | கொரிய மொழி |
| --- | --- |
| [![ஆங்கில README: தொடங்குதல்](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![கொரிய README: தொடங்குதல்](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[ஆங்கில மூல உரை](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [கொரிய மொழிபெயர்ப்பு](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[சிறிய மொழிபெயர்ப்பு எடுத்துக்காட்டை முயற்சிக்கவும்](./docs/first-translation.md)**: சான்றுகள் இல்லாமலேயே இரண்டு Markdown கோப்புகளை முன்னோட்டமிட்டு, அவற்றை மொழிபெயர்த்து, மூல உரையைத் திருத்தி, மொழிபெயர்ப்பு வேறுபாட்டையும் மதிப்பாய்வு முடிவுகளையும் பாருங்கள்.

CLI மாறிய கோப்புகளைப் புதுப்பித்து, மாறாத மொழிபெயர்ப்புகளைத் தவிர்க்கிறது.

**மொழிபெயர்ப்புகளை கையால் திருத்துதல்?** மூல உரை மாறும்போது, இயல்புநிலை CLI மற்றும் Actions பணிமுறைகள் பாதிக்கப்பட்ட முழுக் கோப்பையும் மீண்டும் மொழிபெயர்க்கும்; உங்கள் சொற்களையும் மேலெழுதக்கூடும். ஒவ்வொரு புதுப்பிப்பையும் இணைப்பதற்கு முன் மதிப்பாய்வு செய்யுங்கள். Markdown தொகுதி மட்டத்தில் ஏற்றுக்கொள்ளப்பட்ட மனிதத் திருத்தங்களைப் பாதுகாக்க, விருப்பத்தேர்வான [Python API மொழிபெயர்ப்பு நிலை வழங்குநர்](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Python ஒருங்கிணைப்புகள் தனியான ஒன்றைத் தேர்ந்தெடுக்கலாம் [Markdown மீட்புக்கான Azure deployment](./docs/api.md#configure-markdown-recovery-models).

## ஏன் Co-op Translator?

மாதிரி உரையை வழங்கியதும் மொழிபெயர்ப்பு முடிந்துவிடாது. களஞ்சிய அளவிலான ஆவணங்கள் ஒவ்வொரு மூல மாற்றத்திற்குப் பிறகும் முழுமையாகவும், எளிதில் வழிசெலுத்தக்கூடியதாகவும், ஒத்திசைந்ததாகவும் இருக்க வேண்டும்.

| சிக்கல் | Co-op Translator உதவும் விதம் |
| --- | --- |
| மூல உள்ளடக்கம் தொடர்ந்து மாறுகிறது | மூலத்தின் ஹாஷ்களும் மொழிக்கெனத் தனித்த மெட்டாதரவும் காலாவதியான கோப்புகளைக் கண்டறிந்து, மாறாத மொழிபெயர்ப்புகளைத் தவிர்க்கின்றன. |
| நீண்ட ஆவணங்களை நம்பகமான ஒரே மாதிரிப் பதிலில் கையாள முடியாது | தோல்வியடைந்த பகுதிகளுக்கான மறுமுயற்சி மற்றும் மறுதொகுப்புடன், Markdown கையாளக்கூடிய துண்டுகளாகப் பிரிக்கப்படுகிறது. |
| மாதிரிகள் Markdown அமைப்பையோ இலக்கிடங்களையோ மாற்றக்கூடும் | அமைப்புச் சரிபார்ப்புகளும் பாகுபடுத்தியை அடிப்படையாகக் கொண்ட பாதுகாப்பும் Markdown URL-கள், குறியீடு மற்றும் Markdown அமைப்பைப் பாதுகாக்கின்றன. |
| இணைப்புகள் மொழிபெயர்க்கப்பட்ட களஞ்சிய மரத்தைப் பின்பற்ற வேண்டும் | Markdown, நோட்புக்குகள், படங்கள் மற்றும் README கோப்புகளுக்கான சார்பு இணைப்புகள் இதற்கேற்ப மாற்றப்படுகின்றன `translations/<lang>/...`. |
| களஞ்சியத்தில் உரை மட்டுமல்ல; பலவும் உள்ளன | ஒரே பணிமுறை Markdown, Jupyter நோட்புக்குகள், பட உரை மற்றும் களஞ்சிய அளவிலான மதிப்பாய்வைக் கையாளும். |

## உண்மையான களஞ்சியங்களில் Co-op Translator-ஐப் பாருங்கள்

பாடங்கள், குறியீட்டு மாதிரிகள், இணைப்புகள், நோட்புக்குகள் மற்றும் ஆதரவு வளங்களை உள்ளடக்கிய Microsoft-இன் திறந்த மூலக் கற்றல் களஞ்சியங்களில் Co-op Translator பயன்படுத்தப்பட்டுள்ளது.

| களஞ்சியம் | மொழிபெயர்ப்புகள் |
| --- | --- |
| [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | [மொழிபெயர்ப்புகளைப் பாருங்கள்](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | [மொழிபெயர்ப்புகளைப் பாருங்கள்](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) | [மொழிபெயர்ப்புகளைப் பாருங்கள்](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Microsoft-இன் மேலும் பல பலமொழிக் கற்றல் களஞ்சியங்களை ஆராயுங்கள்</summary>

- [LangChain4j for Beginners](https://github.com/microsoft/LangChain4j-for-Beginners)
- [AZD for Beginners](https://github.com/microsoft/AZD-for-beginners)
- [Edge AI for Beginners](https://github.com/microsoft/edgeai-for-beginners)
- [Building AI Agents from Zero to Production](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [MCP Server and PostgreSQL Sample - Retail Sales Analysis](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [.NET மூலம் Generative AI for Beginners](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [Java மூலம் Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners-java)
- [ML for Beginners](https://aka.ms/ml-beginners)
- [Data Science for Beginners](https://aka.ms/datascience-beginners)
- [AI for Beginners](https://aka.ms/ai-beginners)
- [Cybersecurity for Beginners](https://github.com/microsoft/Security-101)
- [Web Dev for Beginners](https://aka.ms/webdev-beginners)
- [IoT for Beginners](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## தொடங்குங்கள்

வழங்குநர் சான்றுகளை உள்ளமைக்காமல் Co-op Translator-ஐ நிறுவி, பணியை முன்னோட்டமிடுங்கள்:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

உள்ளமைக்கவும் [Azure OpenAI, OpenAI அல்லது Anthropic சான்றுகள்](./docs/configuration.md); பின்னர் மொழிபெயர்ப்பையும் நிர்ணயிக்கப்பட்ட மதிப்பாய்வையும் இயக்குங்கள்:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

முதல் முறை இயக்கும்போது, இதிலிருந்து தொடங்குங்கள் [உங்கள் பணிமுறையைத் தேர்வுசெய்யவும்](./docs/workflows.md). இது உள்ளூர் மொழிபெயர்ப்பு, Python தானியக்கம், GitHub Actions, கன்டெய்னர்கள் மற்றும் முகவர் அல்லது திருத்தி ஒருங்கிணைப்பை ஒப்பிடுகிறது.

தனிப்பயன் மொழிபெயர்ப்பு கோப்புறையைக் கொண்ட ஆவணத் தளங்களுக்கு, இதைப் பயன்படுத்தவும்
`translate -r docs --translations-dir i18n -l "ko" -md` எழுதுவதற்கு
`docs/i18n/ko/`. பாதை விதிகளுக்கு [CLI குறிப்பைப்](./docs/cli.md#common-examples) பார்க்கவும்.

பெரிய உரைத் தொகுதிகளுக்கு, இதைப் பயன்படுத்தவும் `translate -l "ko ja" -md --concurrency 4` ஒரே நேரத்தில் நான்கு கோப்பு/மொழிபெயர்ப்புகள் வரை செயலாக்க. இயல்புநிலை ஒன்று. இதைப் பார்க்கவும் [உரை ஒரேநேரச் செயலாக்கம்](./docs/cli.md#text-concurrency) அதன் வரம்பு மற்றும் பயன்பாட்டிற்கு.

முதலில் மொழிபெயர்ப்புக்கான pull request வேண்டுமா? இதைப் பின்பற்றுங்கள் [உங்கள் முதல் README மொழிபெயர்ப்பு PR](./docs/github-actions.md#your-first-readme-translation-pr): ஒரு மொழியைத் தேர்ந்தெடுத்து, பணியை முன்னோட்டமிட்டு, பின்னர் இணைப்பதற்கு முன் README மொழிபெயர்ப்பை உருவாக்கி மதிப்பாய்வு செய்யுங்கள். படச் சேவை அமைப்பு தேவையில்லை.

## இது எவ்வாறு செயல்படுகிறது

1. **திட்டமிடு:** களஞ்சியத்தை ஸ்கேன் செய்து, மொழிக் குறியீடுகளை இயல்பாக்கி, புதிய அல்லது காலாவதியான மூல உள்ளடக்கத்தைக் கண்டறியவும்.
2. **மொழிபெயர்:** உள்ளமைக்கப்பட்ட வழங்குநர்களைக் கொண்டு Markdown, நோட்புக் கலங்கள் மற்றும் பட உரையைச் செயலாக்கவும். MCP host முகவர்கள் Markdown மற்றும் நோட்புக் துண்டுகளை மொழிபெயர்க்கலாம்.
3. **அமைப்பைப் பாதுகாத்தல்:** குறியீடு மற்றும் URL இலக்கிடங்களைப் பாதுகாத்து, பின்னர் மொழிபெயர்க்கப்பட்ட களஞ்சிய மரத்திற்கான சார்பு பாதைகளை மாற்றவும்.
4. **கண்காணித்து மதிப்பாய்வு செய்:** மொழிக்கெனத் தனித்த மெட்டாதரவைச் சேமிப்பதன் மூலம், பின்னர் இயக்கும்போது மாறாத கோப்புகளைத் தவிர்த்து, காணாமல் போன, காலாவதியான அல்லது அமைப்பு முழுமையற்ற மொழிபெயர்ப்புகளை அறிக்கையிடவும்.

மொழிபெயர்க்கப்பட்ட உள்ளடக்கம் களஞ்சியத்திலேயே இருக்கும்; அங்கே அதை மதிப்பாய்வு செய்யவும், பதிப்புகளைக் கண்காணிக்கவும், மூலத்துடன் சேர்த்துப் புதுப்பிக்கவும் முடியும்.

மூலக் கோப்புகளும் நோட்புக் கலங்களும் இப்போது SHA-256-ஐப் பயன்படுத்துகின்றன. மேம்படுத்தியதும், பழைய MD5 மெட்டாதரவு மொழிபெயர்ப்புகளை ஒருமுறை காலாவதியானதாகக் குறிக்கும். கட்டண மொழிபெயர்ப்புத் தொகுதியை இயக்குவதற்கு முன் பாதிக்கப்படும் கோப்புகளை இதன் மூலம் முன்னோட்டமிடுங்கள் `translate -l "ko" -md --dry-run` கட்டண மொழிபெயர்ப்புத் தொகுதியை இயக்குவதற்கு முன்.

மொழிக்கெனத் தனித்த மெட்டாதரவு மொழிபெயர்ப்பின் புதுப்புநிலையைக் கண்காணிக்கிறது; இதைப் பற்றி மேலும் படிக்கவும்: [மொழிபெயர்ப்புகளைப் பதிப்புக் கண்காணிப்புள்ள மென்பொருள் வளங்களாக நிர்வகித்தல்](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## உங்கள் இடைமுகத்தைத் தேர்ந்தெடுக்கவும்

| இடைமுகம் | மிகவும் ஏற்றது | வழிகாட்டி |
| --- | --- | --- |
| CLI | உள்ளூர் களஞ்சியப் பணிகள் மற்றும் ஸ்கிரிப்டுகள் | [CLI குறிப்பு](./docs/cli.md) |
| Python API | பயன்பாடுகள் மற்றும் தனிப்பயன் தானியக்கம் | [Python API](./docs/api.md) |
| MCP சேவையகம் | Markdown மற்றும் நோட்புக் துண்டுகளை host முகவர் மொழிபெயர்ப்பது உள்ளிட்ட, முகவர் மற்றும் திருத்திப் பணிமுறைகள் | [MCP சேவையகம்](./docs/mcp.md) |
| GitHub Actions | CI-இல் களஞ்சிய மொழிபெயர்ப்பு | [GitHub Actions](./docs/github-actions.md) |
| கன்டெய்னர் | தனிமைப்படுத்தப்பட்ட அல்லது மீண்டும் இயக்கக்கூடிய CLI செயலாக்கங்கள் | [விரைவு இயக்கம்](#container) |

### கன்டெய்னர்

Bash அல்லது Zsh மூலம் கன்டெய்னரை விரைவாக இயக்குதல்:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

PowerShell மூலம் கன்டெய்னரை விரைவாக இயக்குதல்:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Microsoft வழங்கும் சிறப்புக் குறிப்புகள்

- **Microsoft-இன் The Future of AI தொடர்:** [Co-op Translator மூலம் உலகளாவிய ஒத்துழைப்பைத் திறக்கவும்: Azure AI Foundry-ஐப் பயன்படுத்தி Markdown மற்றும் பட மொழிபெயர்ப்புகளைத் தானியக்கமாக்கவும்](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Microsoft-இல் பார்க்கவும்:** [Co-op Translator மூலம் பலமொழி அணுகல்தன்மையை மேம்படுத்துதல்: Phi-3 Cookbook பற்றிய வழக்குக் கள ஆய்வு](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [பலமொழித் திறனை வெளிக்கொணர்தல்: Azure மூலம் Co-op Translator-ஐ ஆராயுங்கள்](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Microsoft-இல் பார்க்கவும்: Co-op Translator மற்றும் Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## வழக்குக் கள ஆய்வுகள் மற்றும் பொறியியல் ஆழாய்வுகள்

### வழக்குக் கள ஆய்வுகள்

- [Co-op Translator மூலம் Markdown மற்றும் பட மொழிபெயர்ப்புகளைத் தானியக்கமாக்குதல்: Phi-3 Cookbook வழக்குக் கள ஆய்வு](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [AI மற்றும் ML for Beginners பாடத்திட்டங்களை ஒரே நாளுக்குள் மொழிபெயர்த்தல்](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### பொறியியல் ஆழாய்வுகள்

- [ஆவண மொழிபெயர்ப்பை மறுபரிசீலனை செய்தல்: மொழிபெயர்ப்புகளைப் பதிப்புக் கண்காணிப்புள்ள மென்பொருள் வளங்களாகக் கருதுதல்](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [AI மொழிபெயர்ப்பில் சிதைந்த Markdown-ஐச் சரிசெய்தல்: தயாரிப்பு நிலை பணிச்சூழலை வலுப்படுத்துதல்](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## ஆவணங்கள்

- [ஆவணத் தளம்](https://azure.github.io/co-op-translator/)
- [உங்கள் பணிமுறையைத் தேர்ந்தெடுக்கவும்](./docs/workflows.md)
- [உள்ளமைவு](./docs/configuration.md)
- [Azure AI அமைப்பு](./docs/azure-ai-setup.md)
- [CLI குறிப்பு](./docs/cli.md)
- [Python API](./docs/api.md)
- [MCP சேவையகம்](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [README மொழிகளுக்கான வார்ப்புரு](./docs/readme-languages-template.md)
- [ஆதரிக்கப்படும் மொழிகள்](./docs/supported-languages.md)
- [சிக்கல் தீர்த்தல்](./docs/troubleshooting.md)

### Microsoft-க்கான குறிப்பிட்ட வழிகாட்டி

> [!NOTE]
> Microsoft “For Beginners” களஞ்சியங்களின் பராமரிப்பாளர்களுக்கு மட்டுமே.

- [“பிற பாடநெறிகள்” பட்டியலைப் புதுப்பித்தல்](./docs/microsoft-beginners.md)

## ஆதரிக்கப்படும் மொழிகளும் cloning-உம்

Co-op Translator 50-க்கும் மேற்பட்ட மொழி மற்றும் பிராந்தியக் குறியீடுகளை ஆதரிக்கிறது. மொழிபெயர்க்கப்பட்ட README கோப்புகளைப் பார்க்கவும், மொழிபெயர்ப்பு வளங்கள் இல்லாமல் களஞ்சியத்தை clone செய்வது எப்படி என அறியவும் இந்தப் பகுதியை விரிக்கவும்.

<details>
<summary>ஆதரிக்கப்படும் மொழிகளையும் sparse-checkout வழிமுறைகளையும் காண்க</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[அரபு](../ar/README.md) | [வங்காளம்](../bn/README.md) | [பல்கேரியன்](../bg/README.md) | [பர்மியம் (மியான்மர்)](../my/README.md) | [சீனம் (எளிமைப்படுத்தப்பட்ட)](../zh-CN/README.md) | [சீனம் (பாரம்பரிய, ஹாங்காங்)](../zh-HK/README.md) | [சீனம் (பாரம்பரிய, மக்காவ்)](../zh-MO/README.md) | [சீனம் (பாரம்பரிய, தைவான்)](../zh-TW/README.md) | [குரோஷியன்](../hr/README.md) | [செக்](../cs/README.md) | [டேனிஷ்](../da/README.md) | [டச்சு](../nl/README.md) | [எஸ்டோனியன்](../et/README.md) | [ஃபின்னிஷ்](../fi/README.md) | [பிரெஞ்சு](../fr/README.md) | [ஜெர்மன்](../de/README.md) | [கிரேக்கம்](../el/README.md) | [ஹீப்ரு](../he/README.md) | [இந்தி](../hi/README.md) | [ஹங்கேரியன்](../hu/README.md) | [இந்தோனேசியன்](../id/README.md) | [இத்தாலியன்](../it/README.md) | [ஜப்பானியம்](../ja/README.md) | [கன்னடம்](../kn/README.md) | [கெமர்](../km/README.md) | [கொரியன்](../ko/README.md) | [லிதுவேனியன்](../lt/README.md) | [மலாய்](../ms/README.md) | [மலையாளம்](../ml/README.md) | [மராத்தி](../mr/README.md) | [நேபாளி](../ne/README.md) | [நைஜீரியன் பிட்ஜின்](../pcm/README.md) | [நார்வேஜியன்](../no/README.md) | [பாரசீகம் (ஃபார்ஸி)](../fa/README.md) | [போலிஷ்](../pl/README.md) | [போர்த்துகீசியம் (பிரேசில்)](../pt-BR/README.md) | [போர்த்துகீசியம் (போர்ச்சுகல்)](../pt-PT/README.md) | [பஞ்சாபி (குர்முகி)](../pa/README.md) | [ருமேனியன்](../ro/README.md) | [ரஷ்யன்](../ru/README.md) | [செர்பியன் (சிரிலிக்)](../sr/README.md) | [ஸ்லோவாக்](../sk/README.md) | [ஸ்லோவேனியன்](../sl/README.md) | [ஸ்பானிஷ்](../es/README.md) | [சுவாஹிலி](../sw/README.md) | [ஸ்வீடிஷ்](../sv/README.md) | [டகாலோக் (ஃபிலிப்பினோ)](../tl/README.md) | [தமிழ்](./README.md) | [தெலுங்கு](../te/README.md) | [தாய்](../th/README.md) | [துருக்கியம்](../tr/README.md) | [உக்ரைனியன்](../uk/README.md) | [உருது](../ur/README.md) | [வியட்நாமியம்](../vi/README.md)

> **உள்ளூரில் குளோன் செய்ய விரும்புகிறீர்களா??**
>
> இந்தக் களஞ்சியத்தில் 50-க்கும் மேற்பட்ட மொழிபெயர்ப்புகள் உள்ளன; இதனால் பதிவிறக்கத்தின் அளவு கணிசமாக அதிகரிக்கிறது. மொழிபெயர்ப்புகள் இல்லாமல் குளோன் செய்ய, sparse checkout-ஐப் பயன்படுத்தவும்:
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
> இதன் மூலம், மிக விரைவாகப் பதிவிறக்கம் செய்து, பாடத்திட்டத்தை முடிக்கத் தேவையான அனைத்தையும் பெறலாம்.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## பங்களிப்பு

உங்களுக்கு ஏதேனும் மொழி தெரியுமா, மேலும் மொழிபெயர்ப்பில் சிக்கலைக் கவனித்தீர்களா? [குறியீடு எழுதாமல் உங்கள் முதல் பங்களிப்பைச் செய்யுங்கள்](./CONTRIBUTING.md#your-first-contribution-no-coding-required) ஒரு எடுத்துக்காட்டைப் பகிர்வதன் மூலம் அல்லது பரிந்துரைக்கப்பட்ட திருத்தத்தை மதிப்பாய்வு செய்வதன் மூலம்.

மேம்பாட்டு அமைப்பு, குறியீட்டு மரபுகள், புல் கோரிக்கைக்கான வழிகாட்டுதல் ஆகியவற்றுக்கு [CONTRIBUTING.md](./CONTRIBUTING.md) ஐப் பார்க்கவும்.

[![co-op-translator பங்களிப்பாளர்கள்](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## நடத்தை விதிமுறை

இந்தத் திட்டம் பின்வரும் விதிமுறையை ஏற்றுக்கொண்டுள்ளது: [Microsoft திறந்த மூல நடத்தை விதிமுறை](https://opensource.microsoft.com/codeofconduct/).
மேலும் தகவலுக்கு, பார்க்கவும்: [நடத்தை விதிமுறை தொடர்பான அடிக்கடி கேட்கப்படும் கேள்விகள்](https://opensource.microsoft.com/codeofconduct/faq/) அல்லது தொடர்புகொள்ளவும்: [opencode@microsoft.com](mailto:opencode@microsoft.com) கூடுதல் கேள்விகள் அல்லது கருத்துகளுடன்.

## பொறுப்பான AI

எங்கள் AI தயாரிப்புகளை வாடிக்கையாளர்கள் பொறுப்புடன் பயன்படுத்த உதவவும், எங்கள் கற்றல்களைப் பகிரவும், Transparency Notes மற்றும் Impact Assessments போன்ற கருவிகள் மூலம் நம்பிக்கை சார்ந்த கூட்டாண்மைகளை உருவாக்கவும் Microsoft உறுதிபூண்டுள்ளது. இந்த ஆதாரங்களில் பலவற்றை இங்கு காணலாம் [https://aka.ms/RAI](https://aka.ms/RAI).
பொறுப்பான AI குறித்த Microsoft-இன் அணுகுமுறை, நியாயம், நம்பகத்தன்மை மற்றும் பாதுகாப்பு, தனியுரிமை மற்றும் பாதுகாப்பு, உள்ளடக்கத்தன்மை, வெளிப்படைத்தன்மை, பொறுப்புணர்வு ஆகிய AI கொள்கைகளை அடிப்படையாகக் கொண்டது.

இந்த எடுத்துக்காட்டில் பயன்படுத்தப்பட்டுள்ளவை போன்ற பெரிய அளவிலான இயற்கை மொழி, பட மற்றும் பேச்சு மாதிரிகள், நியாயமற்ற, நம்பகமற்ற அல்லது புண்படுத்தும் விதங்களில் நடந்துகொள்ளக்கூடும்; இதனால் தீங்குகள் ஏற்படலாம். அபாயங்கள் மற்றும் வரம்புகள் குறித்து அறிய, இதைப் பார்க்கவும்: [Azure OpenAI சேவை வெளிப்படைத்தன்மைக் குறிப்பு](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) தெரிந்துகொள்ளவும்.

இந்த அபாயங்களைக் குறைப்பதற்குப் பரிந்துரைக்கப்படும் அணுகுமுறை, தீங்கு விளைவிக்கும் நடத்தையைக் கண்டறிந்து தடுக்கக்கூடிய பாதுகாப்பு அமைப்பை உங்கள் கட்டமைப்பில் சேர்ப்பதாகும். [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) பயன்பாடுகள் மற்றும் சேவைகளில் பயனர்கள் உருவாக்கும், AI உருவாக்கும் தீங்கு விளைவிக்கும் உள்ளடக்கத்தைக் கண்டறியக்கூடிய, சுயாதீனமான பாதுகாப்பு அடுக்கை வழங்குகிறது. தீங்கு விளைவிக்கும் உள்ளடக்கத்தைக் கண்டறிய உதவும் உரை மற்றும் பட API-களை Azure AI Content Safety கொண்டுள்ளது. பல்வேறு முறைகளில் தீங்கு விளைவிக்கும் உள்ளடக்கத்தைக் கண்டறிவதற்கான மாதிரிக் குறியீட்டைப் பார்க்கவும், ஆராயவும், முயற்சிக்கவும் உதவும் ஊடாடும் Content Safety Studio-வும் எங்களிடம் உள்ளது. பின்வரும் [விரைவு தொடக்க ஆவணம்](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) சேவைக்கு எவ்வாறு கோரிக்கைகளை அனுப்புவது என்பதை விளக்குகிறது.

கருத்தில் கொள்ள வேண்டிய மற்றொரு அம்சம், ஒட்டுமொத்த பயன்பாட்டின் செயல்திறன். பல்முறை மற்றும் பல மாதிரிகள் கொண்ட பயன்பாடுகளில், அமைப்பு நீங்கள் மற்றும் உங்கள் பயனர்கள் எதிர்பார்ப்பது போல் செயல்படுவதையே செயல்திறன் எனக் கருதுகிறோம்; இதில் தீங்கு விளைவிக்கும் வெளியீடுகளை உருவாக்காமல் இருப்பதும் அடங்கும். உங்கள் ஒட்டுமொத்த பயன்பாட்டின் செயல்திறனை மதிப்பிடுவதற்கு, பின்வருவனவற்றைப் பயன்படுத்துவது முக்கியம்: [உருவாக்கத் தரம், அபாயம் மற்றும் பாதுகாப்பு அளவுகோல்கள்](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

உங்கள் AI பயன்பாட்டை மேம்பாட்டு சூழலில் மதிப்பிடுவதற்கு, பின்வருவனவற்றைப் பயன்படுத்தலாம்: [prompt flow SDK](https://microsoft.github.io/promptflow/index.html). சோதனைத் தரவுத்தொகுப்பு அல்லது இலக்கைக் கொண்டு, உள்ளமைக்கப்பட்ட மதிப்பீட்டாளர்கள் அல்லது நீங்கள் தேர்ந்தெடுக்கும் தனிப்பயன் மதிப்பீட்டாளர்கள் மூலம், உங்கள் உருவாக்கும் AI பயன்பாட்டின் வெளியீடுகளை அளவுரீதியாக அளவிடலாம். உங்கள் அமைப்பை மதிப்பிட prompt flow SDK-ஐப் பயன்படுத்தத் தொடங்க, பின்வருவனவற்றைப் பின்பற்றலாம்: [விரைவு தொடக்க வழிகாட்டி](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). மதிப்பீட்டை இயக்கிய பிறகு, [முடிவுகளை Azure AI Studio-வில் காட்சிப்படுத்தலாம்](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## வர்த்தக முத்திரைகள்

இந்தத் திட்டத்தில் திட்டங்கள், தயாரிப்புகள் அல்லது சேவைகளுக்கான வர்த்தக முத்திரைகள் அல்லது லோகோக்கள் இருக்கலாம். Microsoft-இன் அங்கீகரிக்கப்பட்ட பயன்பாடு
வர்த்தக முத்திரைகள் அல்லது லோகோக்கள், பின்வருவனவற்றுக்கு உட்பட்டவை; அவற்றைப் பின்பற்ற வேண்டும்:
[Microsoft வர்த்தக முத்திரை மற்றும் பிராண்ட் வழிகாட்டுதல்கள்](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
இந்தத் திட்டத்தின் மாற்றியமைக்கப்பட்ட பதிப்புகளில் Microsoft வர்த்தக முத்திரைகள் அல்லது லோகோக்களைப் பயன்படுத்துவது குழப்பத்தை ஏற்படுத்தவோ, Microsoft ஆதரவு அளிப்பதாகக் காட்டவோ கூடாது.
மூன்றாம் தரப்பினரின் வர்த்தக முத்திரைகள் அல்லது லோகோக்களின் எந்தவொரு பயன்பாடும் அந்தந்த மூன்றாம் தரப்பினரின் கொள்கைகளுக்கு உட்பட்டது.

## உதவி பெறுதல்

திட்டச் சிக்கல்களுக்கு, ஒரு [GitHub சிக்கலை](https://github.com/Azure/co-op-translator/issues)த் திறக்கவும். AI பயன்பாடுகளை உருவாக்குவது குறித்த கேள்விகளுக்கு, Microsoft Foundry சமூகச் சேனல்களைப் பயன்படுத்தவும்:

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Microsoft Foundry Developer Forum](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)
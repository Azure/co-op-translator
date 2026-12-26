# Usanidi

Co-op Translator inahitaji mtoa huduma mmoja wa modeli ya lugha. Tafsiri ya picha pia inahitaji mtoa huduma wa [picha](#azure-ai-vision).

Usanidi husomwa kutoka kwa vigeu vya mazingira. Kwa miradi ya ndani, viweke kwenye `.env` faili katika mzizi wa mradi.

Kwa maelezo kuhusu usanidi wa rasilimali za Azure, angalia [Usanidi wa Azure AI](azure-ai-setup.md).

## Usanidi wa mazingira ya ndani

Tumia mazingira pepe kabla ya kuendesha CLI ndani ya kompyuta yako. Co-op Translator inasaidia Python 3.11 hadi 3.14.

Kwa matumizi ya kawaida ya CLI, sakinisha kifurushi kilichochapishwa ndani ya mazingira pepe:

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

### Utengenezaji wa hazina

Kwa utengenezaji wa hazina, sakinisha vitegemezi kutoka kwenye mzizi wa mradi badala yake:

```bash
poetry install
poetry run translate --help
```

Baada ya CLI kupatikana, sanidi mtoa huduma mmoja wa modeli ya lugha katika `.env`.

## Uteuzi wa mtoa huduma

Zana hutambua watoa huduma kiotomatiki kwa mpangilio huu:

1. Azure OpenAI
2. OpenAI
3. Anthropic

Tafsiri inahitaji vitambulisho vya mtoa huduma, isipokuwa kwa hakikisho kama vile `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`, na `run_review` ni shughuli za urekebishaji zinazotabirika na hazihitaji vitambulisho vya mtoa huduma.

## Sehemu ya nyuma ya mteja wa modeli

Kuanzia Co-op Translator 0.22.0, Azure OpenAI, OpenAI na Anthropic hutumia Microsoft Agent Framework kwa chaguomsingi. Hakuna mpangilio wa sehemu ya nyuma unaohitajika kwa matumizi ya kawaida.

Semantic Kernel bado inapatikana kwa muda ili kuhakikisha uoanifu. Ili kuichagua waziwazi, weka:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Kutumia Semantic Kernel hutoa onyo la kuacha kutumika. Kifurushi kinapangwa kuhamisha Semantic Kernel kuwa kitegemezi cha hiari katika 0.23.0 na kuondoa muunganisho huo katika 0.24.0, kutegemea matokeo ya uoanifu na maoni ya watumiaji. Anthropic inahitaji `agent-framework`; kuchagua waziwazi `semantic-kernel` na Anthropic husababisha hitilafu ya usanidi. Thamani zisizo sahihi husababisha hitilafu wakati wa uanzishaji wa kitafsiri kinachotumia mtoa huduma badala ya kurejea kimyakimya kwenye chaguomsingi. Fuata hatua za utoaji na uripoti vizuizi katika [tatizo la GitHub #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

Tumia Azure OpenAI wakati modeli yako imetumwa kwenye Azure AI Foundry au Azure OpenAI Service.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Ukaguzi wa muunganisho hutumia sehemu ya mwisho, ufunguo wa API, toleo la API na jina la utumaji kabla ya tafsiri kuanza.

## OpenAI

Tumia OpenAI unapopiga simu kwa API ya OpenAI moja kwa moja.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` inahitajika kwa sababu kitafsiri kinahitaji modeli ya gumzo iliyoainishwa wazi kwa simu za API.

Acha `OPENAI_ORG_ID` na `OPENAI_BASE_URL` zikiwa hazijawekwa kwa usanidi wa chaguomsingi. Ongeza kitambulisho cha shirika tu ikiwa akaunti yako inakihitaji, au URL ya msingi tu unapotumia sehemu ya mwisho maalum. Usinakili thamani za kishikilia nafasi kwa mipangilio ya hiari.

## Anthropic Claude

Tumia Anthropic unapopiga simu kwa API ya Claude moja kwa moja. Unda [ufunguo wa API wa Anthropic](https://platform.claude.com/docs/en/get-started) na uchague [kitambulisho cha modeli ya Claude](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` na `ANTHROPIC_MODEL` zinahitajika. Huhitaji kuweka `CO_OP_TRANSLATOR_MODEL_CLIENT`; Agent Framework ndiyo sehemu ya nyuma ya chaguomsingi.

Acha `ANTHROPIC_BASE_URL` ikiwa haijawekwa kwa API ya Anthropic. Iweke tu unapotumia sehemu ya mwisho maalum.

`ANTHROPIC_MAX_TOKENS` kwa chaguomsingi ni `8192`, jambo linaloacha nafasi kwa hati zenye tokeni nyingi kama vile Meitei Mayek. Punguza thamani hiyo ikiwa modeli yako au sehemu ya mwisho inayooana na Anthropic ina kikomo cha matokeo kilicho chini yake.

## Azure AI Vision

Tafsiri ya picha hutumia kwa chaguomsingi [GPT-6.1 Terra kwenye Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Hutumia utumaji wa gumzo wa Terra au, kwa modeli tofauti ya maandishi, utumaji unaoitwa `gpt-6.1-terra`. Weka `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` kwa utumaji maalum. Funguo tofauti za OCR hazibadilishi chaguomsingi.

Kwa OCR tofauti, sanidi Document Intelligence Read pamoja na mtoa huduma wako wa maandishi aliyepo (Azure OpenAI, OpenAI au Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

Mtoa huduma wa zamani anahitaji `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. Microsoft itasitisha Image Analysis 4.0 tarehe **25 Septemba 2028**. [Kagua hatua za uhamishaji](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Ikiwa tafsiri ya picha imechaguliwa pamoja na `-img`, `images=True`, au bila kichujio cha aina ya maudhui, zana hukagua usanidi wa Vision kabla ya tafsiri kuanza.

## Seti nyingi za vitambulisho

Tabaka la usanidi linasaidia seti nyingi za vitambulisho kwa kuongeza kiambishi tamati chenye faharasa ileile kwenye vigeu:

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

Kila seti lazima iwe kamili. Ukaguzi wa hali huchagua seti inayofanya kazi kabla tafsiri haijaendelea.

OpenAI na Anthropic zinaunga mkono kanuni hiyo hiyo ya viambishi tamati. Weka kila kigeu katika seti ya vitambulisho kwenye kiambishi tamati kilekile, ikijumuisha thamani za hiari kama vile `OPENAI_BASE_URL_1` au `ANTHROPIC_BASE_URL_1`.

## Mahitaji ya amri

| Amri au API | LLM inahitajika | Vision inahitajika | Maelezo |
| --- | --- | --- | --- |
| `translate -md` | Ndiyo | Hapana | Hutafsiri Markdown pekee. |
| `translate -nb` | Ndiyo | Hapana | Hutafsiri daftari pekee. |
| `translate -img` | Ndiyo | Ndiyo | Hutafsiri picha pekee. |
| `translate` bila alama za aina | Ndiyo | Ndiyo | Hali chaguomsingi inajumuisha Markdown, daftari na picha. |
| `evaluate` | Ndiyo | Hapana | Hutumia tathmini ya LLM isipokuwa `--fast` imechaguliwa. |
| `migrate-links` | Hapana | Hapana | Hufanya uhamishaji wa viungo vya ndani bila kuita watoa huduma. |
| `co-op-review` | Hapana | Hapana | Hutekeleza ukaguzi unaotabirika wa muundo wa tafsiri, uhalisia, Markdown, daftari na viungo vya ndani. |
| `run_translation(markdown=True)` | Ndiyo | Hapana | Tafsiri ya Markdown kwa njia ya programu. |
| `run_translation(images=True)` | Ndiyo | Ndiyo | Tafsiri ya picha kwa njia ya programu. |
| `run_review(...)` | Hapana | Hapana | Ukaguzi unaotabirika kwa njia ya programu. |

## Saraka za matokeo

Matokeo ya chaguomsingi ya tafsiri ya maandishi:

```text
translations/<language-code>/<source-relative-path>
```

Matokeo ya chaguomsingi ya picha zilizotafsiriwa:

```text
translated_images/<language-code>/<source-relative-path>
```

API ya Python inaweza kubatilisha saraka hizi kwa kutumia `translations_dir` na `image_dir`.
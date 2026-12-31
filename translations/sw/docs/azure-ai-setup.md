# Usanidi wa Azure AI

Tumia mwongozo huu kusanidi Azure OpenAI kwa ajili ya kutafsiri maandishi na picha, au kuongeza huduma tofauti ya OCR.

## Hamisha kutoka Azure Vision Image Analysis

!!! warning "Azure Vision Image Analysis 4.0 itasitishwa tarehe 25 Septemba 2028"
    Microsoft [imeacha kutumia Image Analysis 4.0](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis). Maombi yatashindwa baada ya kusitishwa. Ili kuendelea kutumia mtoa huduma huyu kwa muda, weka wazi `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` na uendelee kutumia kitambulisho cha Azure AI Service.

Kuanzia toleo la 0.25.0, mtoa huduma asipowekwa au akiachwa tupu, huchaguliwa **GPT-6.1 Terra kwenye Azure OpenAI**. Hii hutuma picha nzima kwenye rasilimali yako ya Azure OpenAI uliyosanidi, hata kama kuna funguo tofauti za OCR. Kagua mahitaji yako ya utunzaji wa data na usanidi kabla ya kusasisha. Hili huathiri `translate -img`, utekelezaji usio na alama za aina ya maudhui na mtiririko wa kazi wa API unaotafsiri picha. Utekelezaji wa maandishi pekee hauathiriwi.

Chagua mojawapo ya chaguo hizi katika faili ya `.env` ya mradi wako au hatua ya tafsiri ya `env` katika GitHub Actions.

| Mtoa huduma | Weka `CO_OP_TRANSLATOR_VISION_PROVIDER` kuwa | Mambo ya kukagua |
| --- | --- | --- |
| [GPT-6.1 Terra kwenye Azure OpenAI](#translate-images-with-azure-openai) | `azure_openai` (chaguomsingi) | Sanidi deployment yako ya Terra. Hakuna ufunguo au endpoint tofauti ya OCR inayohitajika. |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | Endelea kutumia modeli yako ya maandishi. Thibitisha kuwa rasilimali iliyo nyuma ya `AZURE_AI_SERVICE_ENDPOINT` inaunga mkono Read na kwamba ufunguo ni wa rasilimali hiyo. |


Mwongozo wa Microsoft wa [kuhamisha OCR](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) unaorodhesha Document Intelligence kama mbadala. Jaribu mtoa huduma mpya kwa kutumia picha mpya kabla ya kubadilisha mtiririko mzima wa kazi. Tafsiri zilizopo zinaweza kutumiwa tena kutoka kwenye akiba.

## Masharti ya awali

- Usajili wa Azure.
- Ruhusa ya kuunda au kutumia rasilimali za Azure AI na deployments za modeli.
- Ufikiaji wa rasilimali za Azure zinazohitajika na mtoa huduma uliouchagua.

## Unda Mradi wa Azure AI

1. Fungua [Azure AI Foundry](https://ai.azure.com).
2. Unda au chagua mradi.
3. Unda au chagua kitovu cha AI cha mradi.
4. Baada ya kuunda, fungua muhtasari wa mradi.

## Deploy Modeli ya Azure OpenAI

1. Katika mradi, fungua **Modeli + endpoints**.
2. Chagua **Deploy modeli**.
3. Chagua `gpt-6.1-terra` kwa mtiririko chaguomsingi wa picha, au modeli unayopendelea kwa maandishi.
4. Deploy modeli.
5. Andika endpoint, jina la deployment, jina la modeli, ufunguo wa API na toleo la API.

!!! note
    Toleo la API la Azure OpenAI ni tofauti na toleo la modeli linaloonyeshwa katika Azure AI Foundry. Chagua toleo la API linalotumika kwa deployment yako.

## Tafsiri picha kwa kutumia Azure OpenAI

Wakati `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`, picha hutumia deployment yako ya chat. Ukiwa na modeli nyingine ya maandishi, picha hutumia kwa chaguomsingi deployment inayoitwa `gpt-6.1-terra` kwenye rasilimali hiyo hiyo ya Azure. Weka `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` ili kubatilisha mojawapo ya majina hayo. Kwa seti za vitambulisho zilizo na nambari, tumia kiambishi tamati kinacholingana, kama vile `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`. Mpangilio huu haubadilishi kamwe tafsiri ya maandishi. Co-op Translator haitoi deployments wala kubadilisha watoa huduma kiotomatiki.

Tumia deployment inayotumia uingizaji wa picha, majibu ya JSON object na juhudi ndogo za uchanganuzi kwenye endpoint ya Azure OpenAI v1 Chat Completions. Mfano ufuatao unatumia GPT-6.1 Terra. Badilisha jina la deployment kwa jina ulilochagua katika Foundry.

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Tekeleza `translate -l ko -img --root-dir ./sample-images --concurrency 1` kwenye folda ndogo yenye picha mpya. Tafsiri zilizopo huwekwa kwenye akiba kulingana na chanzo, kwa hiyo kubadilisha watoa huduma pekee hakuzifanyi ziburudishwe.

- Hali hii hutuma fremu ya kwanza nzima kwenye deployment yako ya Azure OpenAI uliyosanidi. Unaweza kuruka usanidi tofauti wa OCR na kuacha `AZURE_AI_SERVICE_*`. Tumia toleo la API kwa usanidi wa kawaida wa Azure OpenAI na ukaguzi wa hali.
- Baada ya ukaguzi wa uanzishaji, ikiwemo jaribio dogo la picha, ombi moja kwa kila picha na lugha lengwa hurejesha maandishi chanzo, tafsiri na mistatili. Kurudi kwenye seti ya vitambulisho iliyo na nambari kunaweza kuongeza maombi. Kila deployment lazima iunge mkono uwezo uleule.
- Kionyeshi huacha maandishi yasiyobadilika mahali pake. Mistatili inayokosekana, batili au iliyobanwa, pamoja na majibu yasiyokamilika, husababisha picha kushindwa kabla ya kuhifadhiwa. Orodha tupu iliyoainishwa huweka ya awali.
- Kagua matokeo kabla ya kuyachapisha. Lebo ndogo, maandishi yaliyozungushwa, sentensi zilizovunjwa kwenye mistari na aikoni zilizo karibu zinaweza kuwekwa mahali pasipo sahihi hata kama maneno ni sahihi.

## Sanidi OCR tofauti ya picha

Tafsiri ya picha hutoa maandishi na poligoni za pikseli, hutafsiri maandishi, kisha huchora mistari iliyotafsiriwa upya kwenye picha chanzo. Haizalishi upya picha nzima.

Kwa OCR tofauti ya hiari, tumia **Document Intelligence Read** yenye toleo la API `2024-11-30`. Tumia rasilimali ya Document Intelligence au rasilimali ya Foundry/ya Azure AI Services inayotumia API hii. Ichague kwa kutumia `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`. Vitambulisho vya OCR hutumia `AZURE_AI_SERVICE_*` vigeu vilivyo hapa chini, ikiwemo seti za akiba zilizo na nambari.

Picha chanzo za PNG, JPEG na WebP hubadilishwa kuwa PNG kwa OCR bila kubadilisha gridi ya pikseli ya kionyeshi. Kama ilivyo kwa kionyeshi kilichopo, hutafsiriwa fremu ya kwanza tu ya picha iliyohuishwa.

Kuchagua Document Intelligence hukagua muunganisho wa Read moja kwa moja.

Katika mradi wako wa Azure AI, tafuta ufunguo na endpoint ya Azure AI Services.

![Tafuta maelezo ya huduma ya Azure AI](../../../docs/assets/find-azure-ai-info.png)

Andika:

- Endpoint ya Azure AI Service
- Ufunguo wa API wa Azure AI Service

## Vigeu vya Mazingira

Ongeza vitambulisho kwenye faili yako ya `.env` au siri za CI.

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

Modeli ya maandishi bado inaweza kusanidiwa: Terra ni mfano tu, si sharti lililowekwa ndani ya programu. Ili kutumia Luna, weka vigeu vya modeli na deployment viwe vya deployment yako ya Luna inayopatikana. Deployment iliyochaguliwa lazima iunge mkono matokeo ya tafsiri yaliyopangwa na ihifadhi matokeo moja kwa kila mstari wa OCR.

Unaweza pia kuacha `azure_openai` ikiwa imechaguliwa na kusanidi vitambulisho vilevile vya `AZURE_AI_SERVICE_*` kama akiba. Ikiwa Azure OpenAI itarejesha jibu batili au lililokatika la picha, Co-op Translator hujaribu tena picha na lugha hiyo pekee kwa kutumia Document Intelligence Read na kutafsiri mistari iliyotolewa katika makundi madogo. Bila vitambulisho vya OCR, hitilafu ya jibu la awali huripotiwa.

Anza kwa kutafsiri picha chache pekee:

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

Picha zilizoshindwa huripotiwa kuwa zimeshindwa na CLI hutoka kwa msimbo usio sifuri unaoashiria kushindwa kwa sehemu. Hazibadilishwi na nakala za picha asili zinazoonekana kuwa zimefaulu, na hujaribiwa tena katika utekelezaji unaofuata. Picha zilizofaulu bila maandishi yaliyotambuliwa bado zinaweza kuhifadhiwa kama zilivyo awali. Metadata ya picha iliyoundwa kabla ya kurekodiwa kwa hali dhahiri ya mafanikio huchakatwa tena mara moja, kwa kuwa metadata ya zamani inaweza kueleza hali ya kushindwa kwa kutumia picha asili kama mbadala.

Co-op Translator pia hutumia kwa hiari seti za akiba za vitambulisho. Nakili seti kamili ya mtoa huduma na uongeze viambishi tamati kama vile `_1` au `_2`; vigeu vyote katika seti ya akiba lazima viwe na kiambishi tamati kilekile.

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## Hatua Zinazofuata

- Rudi kwenye [Usanidi](configuration.md) ili kusanidi vigeu vya mazingira vya ndani au vya CI.
- Tumia [Marejeleo ya CLI](cli.md) kwa amri za tafsiri.
- Tumia [GitHub Actions](github-actions.md) ili kuotomatisha maombi ya kuvuta ya tafsiri.
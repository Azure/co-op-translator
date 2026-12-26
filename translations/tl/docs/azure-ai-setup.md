# Pag-setup ng Azure AI

Gamitin ang gabay na ito para i-configure ang Azure OpenAI para sa pagsasalin ng teksto at larawan, o magdagdag ng hiwalay na serbisyo ng OCR.

## Lumipat mula sa Azure Vision Image Analysis

!!! babala "Magtatapos ang Azure Vision Image Analysis 4.0 sa Setyembre 25, 2028"
    Inalis na ng Microsoft sa suporta ang [Image Analysis 4.0](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis). Mabibigo ang mga request pagkatapos nitong magtapos. Para pansamantalang mapanatili ang provider na ito, tahasang itakda ang `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` at panatilihin ang mga kredensyal ng Azure AI Service.

Simula sa 0.25.0, kapag walang nakatakda o walang laman ang provider, pipiliin ang **GPT-6.1 Terra sa Azure OpenAI**. Ipapadala nito ang buong larawan sa iyong naka-configure na Azure OpenAI resource, kahit may hiwalay na mga OCR key. Suriin ang iyong mga kinakailangan sa paghawak ng data at deployment bago mag-upgrade. Nakaaapekto ito sa `translate -img`, mga run na walang content-type flag, at mga API workflow na nagsasalin ng mga larawan. Hindi naaapektuhan ang mga run na teksto lamang ang nilalaman.

Pumili ng isa sa mga opsyong ito sa `.env` file ng iyong proyekto o sa hakbang ng pagsasalin `env` sa GitHub Actions.

| Provider | Itakda ang `CO_OP_TRANSLATOR_VISION_PROVIDER` sa | Mga dapat tingnan |
| --- | --- | --- |
| [GPT-6.1 Terra sa Azure OpenAI](#translate-images-with-azure-openai) | `azure_openai` (default) | I-configure ang iyong Terra deployment. Hindi kailangan ng hiwalay na OCR key o endpoint. |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | Panatilihin ang iyong text model. Tiyaking sinusuportahan ng resource na nasa likod ng `AZURE_AI_SERVICE_ENDPOINT` ang Read at pag-aari ng resource na iyon ang key. |


Inililista ng [gabay sa paglipat ng OCR](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) ng Microsoft ang Document Intelligence bilang alternatibo. Subukan ang bagong provider gamit ang bagong larawan bago ilipat ang buong workflow. Magagamit muli sa cache ang mga kasalukuyang salin.

## Mga kinakailangan

- Isang Azure subscription.
- Pahintulot na gumawa o gumamit ng mga Azure AI resource at model deployment.
- Access sa mga Azure resource na kailangan ng pinili mong provider.

## Gumawa ng Azure AI Project

1. Buksan ang [Azure AI Foundry](https://ai.azure.com).
2. Gumawa o pumili ng proyekto.
3. Gumawa o pumili ng AI hub para sa proyekto.
4. Pagkatapos gawin ang proyekto, buksan ang pangkalahatang-ideya nito.

## Mag-deploy ng Azure OpenAI Model

1. Sa proyekto, buksan ang **Models + endpoints**.
2. Piliin ang **Deploy model**.
3. Piliin ang `gpt-6.1-terra` para sa default na workflow ng larawan, o ang gusto mong modelo para sa teksto.
4. I-deploy ang modelo.
5. Itala ang endpoint, pangalan ng deployment, pangalan ng modelo, API key, at bersyon ng API.

!!! tandaan
    Hiwalay ang bersyon ng Azure OpenAI API sa bersyon ng modelong ipinapakita sa Azure AI Foundry. Pumili ng sinusuportahang bersyon ng API para sa iyong deployment.

## Magsalin ng mga larawan gamit ang Azure OpenAI

Kapag `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`, ginagamit ng mga larawan ang iyong chat deployment. Kung ibang text model ang gamit, bilang default ay ginagamit ng mga larawan ang deployment na pinangalanang `gpt-6.1-terra` sa parehong Azure resource. Itakda ang `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` para i-override ang alinman sa mga pangalan. Para sa mga may numerong hanay ng kredensyal, gamitin ang katugmang suffix, gaya ng `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`. Hindi kailanman binabago ng setting na ito ang pagsasalin ng teksto. Hindi naglalaan ng mga deployment o awtomatikong nagpapalit ng provider ang Co-op Translator.

Gumamit ng deployment na sumusuporta sa input ng larawan, mga tugon na JSON object, at mababang antas ng reasoning effort sa Azure OpenAI v1 Chat Completions endpoint. GPT-6.1 Terra ang ginagamit sa sumusunod na halimbawa. Palitan ang pangalan ng deployment ng pinili mo sa Foundry.

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Patakbuhin ang `translate -l ko -img --root-dir ./sample-images --concurrency 1` sa maliit na folder na may mga bagong larawan. Naka-cache ang mga kasalukuyang salin batay sa pinagmulan, kaya hindi mare-refresh ang mga ito sa pagpapalit lang ng provider.

- Ipinapadala ng mode na ito ang buong unang frame sa iyong naka-configure na Azure OpenAI deployment. Maaari mong laktawan ang hiwalay na pag-setup ng OCR at huwag isama ang `AZURE_AI_SERVICE_*`. Panatilihin ang bersyon ng API para sa karaniwang Azure OpenAI configuration at pagsusuri sa kalusugan.
- Pagkatapos ng mga pagsusuri sa startup, kabilang ang maliit na pagsusuri sa larawan, isang request para sa bawat larawan at target na wika ang nagbabalik ng teksto mula sa pinagmulan, salin, at mga parihaba. Maaaring magdagdag ng mga request ang paglipat sa may numerong hanay ng kredensyal. Dapat suportahan ng bawat deployment ang parehong mga kakayahan.
- Hindi binabago ng renderer ang tekstong hindi nagbago. Kapag nawawala, hindi wasto, o pinagsama-sama ang mga parihaba, o hindi kumpleto ang mga tugon, mabibigo ang pagproseso ng larawan bago ito i-save. Pinananatili ng tahasang walang-lamang listahan ang orihinal.
- Suriin ang mga resulta bago ilathala. Maaaring mailagay sa maling puwesto ang maliliit na label, pinaikot na teksto, mga pangungusap na nakabalot sa maraming linya, at mga icon na magkakalapit kahit tama ang mga salita.

## I-configure ang hiwalay na OCR ng larawan

Kinukuha ng pagsasalin ng larawan ang teksto at mga polygon ng pixel, isinasalin ang teksto, at pagkatapos ay muling iginuguhit sa orihinal na larawan ang mga isinaling linya. Hindi nito muling binubuo ang buong larawan.

Para sa opsyonal na hiwalay na OCR, gamitin ang **Document Intelligence Read** na may bersyon ng API na `2024-11-30`. Gumamit ng Document Intelligence resource o Foundry/Azure AI Services resource na sumusuporta sa API na ito. Piliin ito gamit ang `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`. Pareho ang mga variable sa ibaba para sa mga kredensyal ng OCR, `AZURE_AI_SERVICE_*` kasama ang mga may numerong fallback set.

Ginagawang PNG ang mga orihinal na PNG, JPEG, at WebP na larawan para sa OCR nang hindi binabago ang pixel grid ng renderer. Gaya ng kasalukuyang renderer, unang frame lang ng animated na larawan ang isinasalin.

Direktang sinusuri ng pagpili sa Document Intelligence ang koneksyon sa Read.

Hanapin sa iyong Azure AI project ang key at endpoint ng Azure AI Services.

![Hanapin ang impormasyon ng Azure AI service](../../../docs/assets/find-azure-ai-info.png)

Itala ang:

- Endpoint ng Azure AI Service
- API key ng Azure AI Service

## Mga Variable ng Environment

Idagdag ang mga kredensyal sa iyong `.env` file o mga CI secret.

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

Nako-configure pa rin ang text model: halimbawa lamang ang Terra, hindi ito mahigpit na kinakailangan. Para gamitin ang Luna, itakda ang mga variable ng modelo at deployment sa available mong Luna deployment. Dapat suportahan ng piniling deployment ang nakaayos na output ng pagsasalin at magpanatili ng isang output para sa bawat linya ng OCR.

Maaari mo ring panatilihing napili ang `azure_openai` at i-configure ang parehong `AZURE_AI_SERVICE_*` mga kredensyal bilang fallback. Kung magbalik ang Azure OpenAI ng hindi wasto o naputol na tugon ng larawan, muling susubukan ng Co-op Translator ang larawang iyon at wikang iyon lamang gamit ang Document Intelligence Read, at isasalin ang mga nakuha nitong linya nang paisa-isang maliit na batch. Kung walang mga kredensyal ng OCR, iuulat ang orihinal na error ng tugon.

Subukan muna ang pagsasalin ng maliliit na larawang lamang:

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

Uulat ang mga nabigong larawan bilang mga kabiguan na may nonzero na CLI exit para sa bahagyang kabiguan. Hindi papalitan ang mga ito ng mga kopya ng orihinal na mukhang matagumpay, at susubukan muli ang mga ito sa susunod na run. Maaari pa ring panatilihin ang orihinal para sa matagumpay na mga larawang walang nakilalang teksto. Muling ipoproseso nang isang beses ang metadata ng larawan na ginawa bago maitala ang tahasang katayuan ng tagumpay, dahil maaaring tumukoy ang mas lumang metadata sa nabigong fallback sa orihinal na larawan.

Sinusuportahan din ng Co-op Translator ang mga opsyonal na hanay ng fallback na kredensyal. Kopyahin ang kumpletong hanay ng provider at lagyan ng mga suffix gaya ng `_1` o `_2`; dapat pare-pareho ang suffix ng lahat ng variable sa isang fallback set.

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## Mga Susunod na Hakbang

- Bumalik sa [Configuration](configuration.md) para mag-set up ng mga variable ng environment para sa lokal na paggamit o CI.
- Gamitin ang [CLI Reference](cli.md) para sa mga command ng pagsasalin.
- Gamitin ang [GitHub Actions](github-actions.md) para i-automate ang mga pull request para sa pagsasalin.
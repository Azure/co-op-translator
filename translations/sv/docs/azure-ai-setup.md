# Konfigurera Azure AI

Använd den här guiden för att konfigurera Azure OpenAI för översättning av text och bilder eller lägga till en separat OCR-tjänst.

## Migrera från Azure Vision Image Analysis

!!! warning "Azure Vision Image Analysis 4.0 upphör den 25 september 2028"
    Microsoft har [fasat ut Image Analysis 4.0](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis). Förfrågningar misslyckas efter att tjänsten har upphört. Om du tillfälligt vill behålla den här leverantören anger du uttryckligen `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` och behåller autentiseringsuppgifterna för Azure AI Service.

Från och med version 0.25.0 väljs **GPT-6.1 Terra på Azure OpenAI**. Detta skickar hela bilden till din konfigurerade Azure OpenAI-resurs, även om separata OCR-nycklar finns. Kontrollera dina krav för datahantering och distributionen innan du uppgraderar. Detta påverkar `translate -img`, körningar utan innehållstypsflaggor och API-arbetsflöden som översätter bilder. Körningar som endast innehåller text påverkas inte.

Välj ett av följande alternativ i projektets `.env` fil eller i översättningsstegets `env` i GitHub Actions.

| Leverantör | Ange `CO_OP_TRANSLATOR_VISION_PROVIDER` till | Vad du bör kontrollera |
| --- | --- | --- |
| [GPT-6.1 Terra på Azure OpenAI](#translate-images-with-azure-openai) | `azure_openai` (standard) | Konfigurera din Terra-distribution. Ingen separat OCR-nyckel eller slutpunkt behövs. |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | Behåll din textmodell. Kontrollera att resursen bakom `AZURE_AI_SERVICE_ENDPOINT` stöder Read och att nyckeln hör till den resursen. |


Microsofts [OCR-migreringsguide](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) anger Document Intelligence som ett alternativ. Testa den nya leverantören med en ny bild innan du byter hela arbetsflödet. Befintliga översättningar kan återanvändas från cachen.

## Förutsättningar

- En Azure-prenumeration.
- Behörighet att skapa eller använda Azure AI-resurser och modelldistributioner.
- Åtkomst till de Azure-resurser som krävs av den leverantör du väljer.

## Skapa ett Azure AI-projekt

1. Öppna [Azure AI Foundry](https://ai.azure.com).
2. Skapa eller välj ett projekt.
3. Skapa eller välj en AI-hubb för projektet.
4. Öppna projektöversikten när det har skapats.

## Distribuera en Azure OpenAI-modell

1. Öppna i projektet **Models + endpoints**.
2. Välj **Deploy model**.
3. Välj `gpt-6.1-terra` för standardarbetsflödet för bilder, eller den modell du föredrar för text.
4. Distribuera modellen.
5. Anteckna slutpunkten, distributionsnamnet, modellnamnet, API-nyckeln och API-versionen.

!!! note
    Azure OpenAI API-versionen är separat från modellversionen som visas i Azure AI Foundry. Välj en API-version som stöds för din distribution.

## Översätt bilder med Azure OpenAI

När `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`översätts bilder med din chattdistribution. Med en annan textmodell används som standard distributionen med namnet `gpt-6.1-terra` på samma Azure-resurs. Ange `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` för att åsidosätta något av namnen. För numrerade uppsättningar med autentiseringsuppgifter använder du motsvarande suffix, till exempel `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`. Den här inställningen ändrar aldrig textöversättningen. Co-op Translator skapar inte distributioner och byter inte leverantör automatiskt.

Använd en distribution som stöder bildinmatning, JSON-objektsvar och låg resonemangsnivå på Azure OpenAI v1 Chat Completions-slutpunkten. Exemplet nedan använder GPT-6.1 Terra. Ersätt distributionsnamnet med namnet du valde i Foundry.

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Kör `translate -l ko -img --root-dir ./sample-images --concurrency 1` på en liten mapp med nya bilder. Befintliga översättningar cachelagras efter källa, så att byta leverantör uppdaterar dem inte i sig.

- Det här läget skickar den första bildrutan i sin helhet till din konfigurerade Azure OpenAI-distribution. Du kan hoppa över den separata OCR-konfigurationen och utelämna `AZURE_AI_SERVICE_*`. Behåll API-versionen för standardkonfigurationen och hälsokontrollen för Azure OpenAI.
- Efter startkontrollerna, inklusive ett litet bildtest, returnerar en begäran per bild och målspråk källtexten, översättningen och rektanglarna. En reservlösning med en numrerad uppsättning autentiseringsuppgifter kan medföra fler begäranden. Varje distribution måste ha stöd för samma funktioner.
- Återgivaren lämnar oförändrad text på plats. Saknade, ogiltiga eller kollapsade rektanglar och ofullständiga svar gör att bilden misslyckas innan den sparas. En uttryckligen tom lista behåller originalet.
- Granska resultaten innan du publicerar. Små etiketter, roterad text, radbrutna meningar och ikoner i närheten kan hamna fel även om orden är korrekta.

## Konfigurera separat bild-OCR

Bildöversättning extraherar text och pixelpolygoner, översätter texten och återger sedan de översatta raderna i källbilden. Hela bilden återskapas inte.

Om du vill använda separat OCR väljer du **Document Intelligence Read** med API-version `2024-11-30`. Använd en Document Intelligence-resurs eller en Foundry/Azure AI Services-resurs som stöder detta API. Välj den med `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`. OCR-autentiseringsuppgifterna använder samma `AZURE_AI_SERVICE_*` variabler nedan, inklusive numrerade reservuppsättningar.

PNG-, JPEG- och WebP-källbilder normaliseras till PNG för OCR utan att återgivarens pixelrutnät ändras. Precis som med den befintliga återgivaren översätts endast den första bildrutan i en animerad bild.

När du väljer Document Intelligence kontrolleras anslutningen direkt till Read.

Leta reda på Azure AI Services-nyckeln och slutpunkten i Azure AI-projektet.

![Hitta information om Azure AI-tjänsten](../../../docs/assets/find-azure-ai-info.png)

Anteckna:

- Azure AI Service-slutpunkt
- Azure AI Service API-nyckel

## Miljövariabler

Lägg till autentiseringsuppgifterna i din `.env` fil eller i CI-hemligheter.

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

Textmodellen kan fortfarande konfigureras: Terra är ett exempel, inte ett hårdkodat krav. Om du vill använda Luna anger du modell- och distributionsvariablerna till din tillgängliga Luna-distribution. Den valda distributionen måste stödja strukturerad översättningsutdata och bevara en utdata per OCR-rad.

Du kan också behålla `azure_openai` valt och konfigurera samma `AZURE_AI_SERVICE_*` autentiseringsuppgifter som reserv. Om Azure OpenAI returnerar ett ogiltigt eller trunkerat bildsvar försöker Co-op Translator igen endast med den bilden och det språket, med Document Intelligence Read, och översätter de extraherade raderna i små grupper. Om OCR-autentiseringsuppgifter saknas rapporteras det ursprungliga svarfelet.

Kör först en liten översättning som endast innehåller bilder:

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

Bilder som misslyckas rapporteras som misslyckade, och CLI avslutas med en avslutningskod som anger partiellt fel. De ersätts inte med kopior av originalet som ser ut att ha lyckats, utan försöks igen vid nästa körning. Bilder som översatts utan att någon text identifierats kan fortfarande behålla originalet. Bildmetadata som skapades innan status för uttrycklig framgång registrerades bearbetas en gång till, eftersom äldre metadata kan beskriva en misslyckad återgång till originalbilden.

Co-op Translator stöder även valfria reservuppsättningar med autentiseringsuppgifter. Duplicera en komplett uppsättning för en leverantör med suffix, till exempel `_1` eller `_2`; alla variabler i en reservuppsättning måste ha samma suffix.

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## Nästa steg

- Gå tillbaka till [Konfiguration](configuration.md) för att konfigurera lokala miljövariabler eller miljövariabler för CI.
- Använd [CLI-referens](cli.md) för översättningskommandon.
- Använd [GitHub Actions](github-actions.md) för att automatisera pull-förfrågningar för översättningar.
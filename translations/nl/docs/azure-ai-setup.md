# Azure AI configureren

Gebruik deze handleiding om Azure OpenAI te configureren voor het vertalen van tekst en afbeeldingen, of om een afzonderlijke OCR-service toe te voegen.

## Migreren van Azure Vision Image Analysis

!!! warning "Azure Vision Image Analysis 4.0 wordt op 25 september 2028 buiten gebruik gesteld"
    Microsoft heeft [Image Analysis 4.0 afgeschaft](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis). Aanvragen mislukken nadat de service buiten gebruik is gesteld. Als u deze provider tijdelijk wilt blijven gebruiken, stelt u expliciet `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` in en behoudt u de Azure AI Service-referenties.

Vanaf versie 0.25.0 wordt bij een niet-ingestelde of lege provider **GPT-6.1 Terra op Azure OpenAI**. Hierdoor wordt de volledige afbeelding naar uw geconfigureerde Azure OpenAI-resource verzonden, zelfs als er afzonderlijke OCR-sleutels aanwezig zijn. Controleer vóór de upgrade uw vereisten voor gegevensverwerking en uw implementatie. Dit is van invloed op `translate -img`, uitvoeringen zonder contenttypevlaggen en API-workflows die afbeeldingen vertalen. Uitvoeringen met alleen tekst worden niet beïnvloed.

Kies een van deze opties in het `.env` bestand van uw project of de vertaalstap `env` in GitHub Actions.

| Provider | Instellen `CO_OP_TRANSLATOR_VISION_PROVIDER` op | Wat u moet controleren |
| --- | --- | --- |
| [GPT-6.1 Terra op Azure OpenAI](#translate-images-with-azure-openai) | `azure_openai` (standaard) | Configureer uw Terra-implementatie. Een afzonderlijke OCR-sleutel of -eindpunt is niet nodig. |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | Behoud uw tekstmodel. Controleer of de resource achter `AZURE_AI_SERVICE_ENDPOINT` Read ondersteunt en of de sleutel bij die resource hoort. |


In Microsoft's [OCR-migratiehandleiding](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) wordt Document Intelligence genoemd als alternatief. Test de nieuwe provider met een nieuwe afbeelding voordat u een volledige workflow overschakelt. Bestaande vertalingen kunnen opnieuw uit de cache worden gebruikt.

## Vereisten

- Een Azure-abonnement.
- Machtiging om Azure AI-resources en modelimplementaties te maken of te gebruiken.
- Toegang tot de Azure-resources die vereist zijn voor de door u gekozen provider.

## Een Azure AI-project maken

1. Open [Azure AI Foundry](https://ai.azure.com).
2. Maak een project of selecteer er een.
3. Maak een AI-hub voor het project of selecteer er een.
4. Open na het maken het projectoverzicht.

## Een Azure OpenAI-model implementeren

1. Open in het project **Modellen + eindpunten**.
2. Selecteer **Model implementeren**.
3. Kies `gpt-6.1-terra` voor de standaard afbeeldingsworkflow, of het model van uw voorkeur voor tekst.
4. Implementeer het model.
5. Noteer het eindpunt, de implementatienaam, de modelnaam, de API-sleutel en de API-versie.

!!! note
    De Azure OpenAI API-versie staat los van de modelversie die in Azure AI Foundry wordt weergegeven. Kies een ondersteunde API-versie voor uw implementatie.

## Afbeeldingen vertalen met Azure OpenAI

Wanneer `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`, worden afbeeldingen verwerkt met uw chatimplementatie. Bij een ander tekstmodel worden afbeeldingen standaard verwerkt met de implementatie met de naam `gpt-6.1-terra` op dezelfde Azure-resource. Stel `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` in om een van beide namen te overschrijven. Gebruik voor genummerde referentiesets het overeenkomstige achtervoegsel, zoals `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`. Deze instelling verandert nooit de vertaling van tekst. Co-op Translator maakt geen implementaties aan en schakelt niet automatisch tussen providers.

Gebruik een implementatie die afbeeldingsinvoer, JSON-objectantwoorden en een lage redeneringsinspanning ondersteunt op het Azure OpenAI v1 Chat Completions-eindpunt. In het volgende voorbeeld wordt GPT-6.1 Terra gebruikt. Vervang de implementatienaam door de naam die u in Foundry hebt gekozen.

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Voer `translate -l ko -img --root-dir ./sample-images --concurrency 1` uit op een kleine map met nieuwe afbeeldingen. Bestaande vertalingen worden in de cache opgeslagen op basis van de bron, dus alleen van provider wisselen vernieuwt ze niet.

- In deze modus wordt het volledige eerste frame naar uw geconfigureerde Azure OpenAI-implementatie verzonden. U kunt de afzonderlijke OCR-configuratie overslaan en `AZURE_AI_SERVICE_*`weglaten. Behoud de API-versie voor de standaard Azure OpenAI-configuratie en de statuscontrole.
- Na de opstartcontroles, waaronder een kleine afbeeldingstest, retourneert één aanvraag per afbeelding en doeltaal de brontekst, vertaling en rechthoeken. Terugvallen op een genummerde referentieset kan extra aanvragen veroorzaken. Elke implementatie moet dezelfde mogelijkheden ondersteunen.
- De renderer laat ongewijzigde tekst staan. Ontbrekende, ongeldige of samengevoegde rechthoeken en onvolledige antwoorden zorgen ervoor dat de afbeelding mislukt voordat deze wordt opgeslagen. Een expliciete lege lijst behoudt het origineel.
- Controleer de resultaten voordat u ze publiceert. Kleine labels, gedraaide tekst, afgebroken zinnen en pictogrammen in de buurt kunnen verkeerd worden geplaatst, zelfs als de woorden correct zijn.

## Afzonderlijke OCR voor afbeeldingen configureren

Bij het vertalen van afbeeldingen worden tekst en pixelpolygonen geëxtraheerd, wordt de tekst vertaald en worden de vertaalde regels vervolgens teruggeplaatst in de bronafbeelding. De volledige afbeelding wordt niet opnieuw gegenereerd.

Gebruik voor optionele afzonderlijke OCR **Document Intelligence Read** met API-versie `2024-11-30`. Gebruik een Document Intelligence-resource of een Foundry-resource van het type/Azure AI Services die deze API ondersteunt. Selecteer deze met `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`. OCR-referenties gebruiken dezelfde `AZURE_AI_SERVICE_*` variabelen hieronder, inclusief genummerde reservesets.

Bronafbeeldingen in PNG-, JPEG- en WebP-indeling worden voor OCR genormaliseerd naar PNG, zonder het pixelraster van de renderer te wijzigen. Net als bij de bestaande renderer wordt alleen het eerste frame van een geanimeerde afbeelding vertaald.

Als u Document Intelligence selecteert, wordt de verbinding met Read rechtstreeks gecontroleerd.

Zoek in uw Azure AI-project de Azure AI Services-sleutel en het eindpunt.

![Informatie over Azure AI-services zoeken](../../../docs/assets/find-azure-ai-info.png)

Noteer:

- Azure AI Service-eindpunt
- Azure AI Service API-sleutel

## Omgevingsvariabelen

Voeg de referenties toe aan uw `.env` bestand of CI-geheimen.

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

Het tekstmodel blijft configureerbaar: Terra is een voorbeeld en geen vaste vereiste. Stel de model- en implementatievariabelen in op uw beschikbare Luna-implementatie als u Luna wilt gebruiken. De geselecteerde implementatie moet gestructureerde vertaaluitvoer ondersteunen en één uitvoer per OCR-regel behouden.

U kunt ook `azure_openai` geselecteerd laten en dezelfde `AZURE_AI_SERVICE_*` referenties als reserve configureren. Als Azure OpenAI een ongeldig of afgekapt afbeeldingsantwoord retourneert, probeert Co-op Translator alleen die afbeelding en taal opnieuw met Document Intelligence Read en vertaalt het de geëxtraheerde regels in kleine batches. Zonder OCR-referenties wordt de oorspronkelijke antwoordfout gemeld.

Voer eerst een kleine vertaling uit met alleen afbeeldingen:

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

Mislukte afbeeldingen worden als mislukt gemeld, met een niet-nul afsluitcode voor gedeeltelijke fouten van de CLI. Ze worden niet vervangen door exemplaren van het origineel die eruitzien alsof ze zijn geslaagd, en worden bij de volgende uitvoering opnieuw geprobeerd. Bij geslaagde afbeeldingen zonder herkende tekst kan het origineel behouden blijven. Afbeeldingsmetadata die is aangemaakt voordat de expliciete successtatus werd vastgelegd, wordt één keer opnieuw verwerkt, omdat oudere metadata mogelijk een mislukte terugval op de oorspronkelijke afbeelding beschrijft.

Co-op Translator ondersteunt ook optionele reeksen met reservegegevens. Dupliceer een volledige providerset met achtervoegsels zoals `_1` of `_2`; alle variabelen in een reserveset moeten hetzelfde achtervoegsel hebben.

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## Volgende stappen

- Ga terug naar [Configuratie](configuration.md) om lokale omgevingsvariabelen of CI-omgevingsvariabelen in te stellen.
- Gebruik de [CLI-referentie](cli.md) voor vertaalopdrachten.
- Gebruik [GitHub Actions](github-actions.md) om pull-aanvragen voor vertalingen te automatiseren.
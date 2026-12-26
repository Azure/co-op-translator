# Azure AI-opsætning

Brug denne vejledning til at konfigurere Azure OpenAI til oversættelse af tekst og billeder eller tilføje en separat OCR-tjeneste.

## Migrér fra Azure Vision Image Analysis

!!! warning "Azure Vision Image Analysis 4.0 udfases den 25. september 2028"
    Microsoft har [udfaset Image Analysis 4.0](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis). Anmodninger vil mislykkes efter udfasningen. Hvis du midlertidigt vil beholde denne udbyder, skal du udtrykkeligt angive `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` og beholde legitimationsoplysningerne til Azure AI Service.

Fra og med 0.25.0 vælger en ikke-angivet eller tom udbyder **GPT-6.1 Terra på Azure OpenAI**. Dette sender hele billedet til din konfigurerede Azure OpenAI-ressource, selv hvis der er angivet separate OCR-nøgler. Kontrollér dine krav til datahåndtering og udrulning, før du opgraderer. Dette påvirker `translate -img`, kørsler uden indholdstypeflag og API-arbejdsgange, der oversætter billeder. Tekstkørsler påvirkes ikke.

Vælg en af disse muligheder i projektets `.env` fil eller oversættelsestrinnets `env` i GitHub Actions.

| Udbyder | Angiv `CO_OP_TRANSLATOR_VISION_PROVIDER` til | Hvad du skal kontrollere |
| --- | --- | --- |
| [GPT-6.1 Terra på Azure OpenAI](#translate-images-with-azure-openai) | `azure_openai` (standard) | Konfigurer din Terra-udrulning. Der kræves ingen separat OCR-nøgle eller slutpunkt. |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | Behold din tekstmodel. Kontrollér, at ressourcen bag `AZURE_AI_SERVICE_ENDPOINT` understøtter Read, og at nøglen tilhører den pågældende ressource. |


Microsofts [OCR-migrationsvejledning](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) angiver Document Intelligence som et alternativ. Test den nye udbyder med et nyt billede, før du skifter en hel arbejdsgang. Eksisterende oversættelser kan genbruges fra cachen.

## Forudsætninger

- Et Azure-abonnement.
- Tilladelse til at oprette eller bruge Azure AI-ressourcer og modeludrulninger.
- Adgang til de Azure-ressourcer, der kræves af den valgte udbyder.

## Opret et Azure AI-projekt

1. Åbn [Azure AI Foundry](https://ai.azure.com).
2. Opret eller vælg et projekt.
3. Opret eller vælg en AI-hub til projektet.
4. Åbn projektoversigten, når det er oprettet.

## Udrul en Azure OpenAI-model

1. Åbn **Models + endpoints**.
2. Vælg **Udrul model**.
3. Vælg `gpt-6.1-terra` til standardarbejdsgangen for billeder eller din foretrukne model til tekst.
4. Udrul modellen.
5. Notér slutpunktet, udrulningsnavnet, modelnavnet, API-nøglen og API-versionen.

!!! note
    Azure OpenAI API-versionen er adskilt fra modelversionen, der vises i Azure AI Foundry. Vælg en understøttet API-version til din udrulning.

## Oversæt billeder med Azure OpenAI

Når `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`, bruger billeder din chat-udrulning. Med en anden tekstmodel bruger billeder som standard udrulningen med navnet `gpt-6.1-terra` på den samme Azure-ressource. Angiv `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` for at tilsidesætte et af navnene. For nummererede sæt legitimationsoplysninger skal du bruge det tilsvarende suffiks, f.eks. `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`. Denne indstilling ændrer aldrig tekstoversættelsen. Co-op Translator klargør ikke udrulninger eller skifter automatisk udbyder.

Brug en udrulning, der understøtter billedinput, JSON-objektsvar og lav ræsonneringsindsats på Azure OpenAI v1 Chat Completions-slutpunktet. Følgende eksempel bruger GPT-6.1 Terra. Erstat udrulningsnavnet med det navn, du valgte i Foundry.

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Kør `translate -l ko -img --root-dir ./sample-images --concurrency 1` på en lille mappe med nye billeder. Eksisterende oversættelser caches efter kilde, så det opdaterer dem ikke blot at skifte udbyder.

- Denne tilstand sender hele det første billede til din konfigurerede Azure OpenAI-udrulning. Du kan springe den separate OCR-konfiguration over og udelade `AZURE_AI_SERVICE_*`. Behold API-versionen til standardkonfigurationen af Azure OpenAI og tilstandskontrollen.
- Efter opstartskontroller, herunder en lille billedtest, returnerer én anmodning pr. billede og målsprog kildeteksten, oversættelsen og rektanglerne. Tilbagefald til et nummereret sæt legitimationsoplysninger kan medføre yderligere anmodninger. Hver udrulning skal understøtte de samme funktioner.
- Rendereren lader uændret tekst stå. Manglende, ugyldige eller sammenfaldne rektangler og ufuldstændige svar medfører, at billedet afvises, før det gemmes. En udtrykkeligt tom liste bevarer originalen.
- Gennemgå resultaterne før publicering. Små etiketter, roteret tekst, ombrudte sætninger og nærliggende ikoner kan være placeret forkert, selv når ordene er korrekte.

## Konfigurer separat billed-OCR

Billedoversættelse udtrækker tekst og pixelpolygoner, oversætter teksten og renderer derefter de oversatte linjer tilbage i kildebilledet. Hele billedet genskabes ikke.

Til valgfri separat OCR skal du bruge **Document Intelligence Read** med API-version `2024-11-30`. Brug en Document Intelligence-ressource eller en Foundry-/Azure AI Services-ressource, der understøtter denne API. Vælg den med `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`. OCR-legitimationsoplysninger bruger de samme `AZURE_AI_SERVICE_*` miljøvariabler nedenfor, herunder nummererede reservesæt.

Kildebilleder i PNG-, JPEG- og WebP-format normaliseres til PNG til OCR uden at ændre rendererens pixelgitter. Som med den eksisterende renderer oversættes kun det første billede i en animeret billedfil.

Valg af Document Intelligence kontrollerer forbindelsen direkte til Read.

Find Azure AI Services-nøglen og slutpunktet i dit Azure AI-projekt.

![Find oplysninger om Azure AI-tjenesten](../../../docs/assets/find-azure-ai-info.png)

Notér:

- Azure AI Service-slutpunkt
- Azure AI Service API-nøgle

## Miljøvariabler

Føj legitimationsoplysningerne til din `.env` fil eller CI-hemmeligheder.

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

Tekstmodellen kan stadig konfigureres: Terra er et eksempel, ikke et fastkodet krav. Hvis du vil bruge Luna, skal du indstille model- og udrulningsvariablerne til den Luna-udrulning, du har adgang til. Den valgte udrulning skal understøtte struktureret oversættelsesoutput og bevare ét output pr. OCR-linje.

Du kan også beholde `azure_openai` valgt og konfigurere de samme `AZURE_AI_SERVICE_*` legitimationsoplysninger som reserve. Hvis Azure OpenAI returnerer et ugyldigt eller afkortet billedsvar, prøver Co-op Translator igen kun for det pågældende billede og sprog med Document Intelligence Read og oversætter de udtrukne linjer i små batches. Uden OCR-legitimationsoplysninger rapporteres den oprindelige svarfejl.

Kør først en lille oversættelse med kun billeder:

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

Mislykkede billeder rapporteres som fejl med en CLI-afslutningskode, der ikke er nul, ved delvise fejl. De erstattes ikke af kopier af originalen, der ser vellykkede ud, og forsøges igen ved næste kørsel. Vellykkede billeder uden genkendt tekst kan stadig bevare originalen. Billedmetadata, der blev oprettet, før en udtrykkelig successtatus blev registreret, behandles igen én gang, da ældre metadata kan beskrive et mislykket tilbagefald til originalbilledet.

Co-op Translator understøtter også valgfrie reservesæt af legitimationsoplysninger. Dupliker et komplet udbydersæt med suffikser som `_1` eller `_2`; alle variabler i et reservesæt skal have samme suffiks.

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## Næste trin

- Gå tilbage til [Konfiguration](configuration.md) for at konfigurere lokale miljøvariabler eller CI-miljøvariabler.
- Brug [CLI-reference](cli.md) til oversættelseskommandoer.
- Brug [GitHub Actions](github-actions.md) til at automatisere pull-anmodninger om oversættelser.
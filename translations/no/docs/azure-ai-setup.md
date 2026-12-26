# Oppsett av Azure AI

Bruk denne veiledningen til å konfigurere Azure OpenAI for oversettelse av tekst og bilder, eller til å legge til en separat OCR-tjeneste.

## Migrer fra Azure Vision Image Analysis

!!! warning "Azure Vision Image Analysis 4.0 avvikles 25. september 2028"
    Microsoft har [avviklet Image Analysis 4.0](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis). Forespørsler vil mislykkes etter avviklingen. Hvis du vil beholde denne leverandøren midlertidig, angir du eksplisitt `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` og beholder legitimasjonen for Azure AI Service.

Fra og med 0.25.0 velger en leverandør som ikke er angitt eller er tom, **GPT-6.1 Terra på Azure OpenAI**. Dette sender hele bildet til den konfigurerte Azure OpenAI-ressursen, selv om separate OCR-nøkler er angitt. Kontroller kravene til datahåndtering og distribusjonen før du oppgraderer. Dette påvirker `translate -img`, kjøringer uten innholdsflagg og API-arbeidsflyter som oversetter bilder. Kjøringer med bare tekst påvirkes ikke.

Velg ett av disse alternativene i prosjektets `.env` fil eller i oversettelsestrinnets `env` i GitHub Actions.

| Leverandør | Angi `CO_OP_TRANSLATOR_VISION_PROVIDER` til | Dette må du kontrollere |
| --- | --- | --- |
| [GPT-6.1 Terra på Azure OpenAI](#translate-images-with-azure-openai) | `azure_openai` ((standard)) | Konfigurer Terra-distribusjonen. Det kreves ingen separat OCR-nøkkel eller endepunkt. |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | Behold tekstmodellen. Kontroller at ressursen som `AZURE_AI_SERVICE_ENDPOINT` støtter Read, og at nøkkelen tilhører den ressursen. |


Microsofts [OCR-migreringsveiledning](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) nevner Document Intelligence som et alternativ. Test den nye leverandøren med et nytt bilde før du bytter hele arbeidsflyten. Eksisterende oversettelser kan brukes på nytt fra hurtigbufferen.

## Forutsetninger

- Et Azure-abonnement.
- Tillatelse til å opprette eller bruke Azure AI-ressurser og modelldistribusjoner.
- Tilgang til Azure-ressursene som kreves av leverandøren du velger.

## Opprett et Azure AI-prosjekt

1. Åpne [Azure AI Foundry](https://ai.azure.com).
2. Opprett eller velg et prosjekt.
3. Opprett eller velg en AI-hub for prosjektet.
4. Åpne prosjektoversikten etter opprettelsen.

## Distribuer en Azure OpenAI-modell

1. Åpne **Models + endpoints**.
2. Velg **Deploy model**.
3. Velg `gpt-6.1-terra` for standardarbeidsflyten for bilder, eller modellen du foretrekker for tekst.
4. Distribuer modellen.
5. Noter endepunktet, distribusjonsnavnet, modellnavnet, API-nøkkelen og API-versjonen.

!!! note
    Azure OpenAI API-versjonen er en annen enn modellversjonen som vises i Azure AI Foundry. Velg en støttet API-versjon for distribusjonen.

## Oversett bilder med Azure OpenAI

Når `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`, bruker bilder chat-distribusjonen din. Med en annen tekstmodell brukes som standard distribusjonen med navnet `gpt-6.1-terra` på den samme Azure-ressursen. Angi `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` for å overstyre ett av navnene. For nummererte sett med legitimasjon bruker du det tilsvarende suffikset, for eksempel `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`. Denne innstillingen endrer aldri tekstoversettelse. Co-op Translator oppretter ikke distribusjoner eller bytter automatisk leverandør.

Bruk en distribusjon som støtter bildeinndata, JSON-objektsvar og lav resonneringsinnsats på Azure OpenAI v1 Chat Completions-endepunktet. Eksemplet nedenfor bruker GPT-6.1 Terra. Erstatt distribusjonsnavnet med navnet du valgte i Foundry.

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Kjør `translate -l ko -img --root-dir ./sample-images --concurrency 1` på en liten mappe med nye bilder. Eksisterende oversettelser mellomlagres etter kilde, så det å bytte leverandør alene oppdaterer dem ikke.

- Denne modusen sender hele det første bildet til den konfigurerte Azure OpenAI-distribusjonen. Du kan hoppe over det separate OCR-oppsettet og utelate `AZURE_AI_SERVICE_*`. Behold API-versjonen for standardkonfigurasjonen av Azure OpenAI og helsekontrollen.
- Etter oppstartskontroller, inkludert en liten bildetest, returnerer én forespørsel per bilde og målspråk kildeteksten, oversettelsen og rektanglene. Reservebruk av et nummerert sett med legitimasjon kan legge til forespørsler. Hver distribusjon må støtte de samme funksjonene.
- Gjengiveren lar uendret tekst stå som den er. Manglende, ugyldige eller sammenfalte rektangler og ufullstendige svar fører til at bildet avvises før det lagres. En eksplisitt tom liste beholder originalen.
- Kontroller resultatene før publisering. Små etiketter, rotert tekst, linjebrudd i setninger og ikoner i nærheten kan bli feilplassert selv om ordene er riktige.

## Konfigurer separat OCR for bilder

Bildeoversettelse trekker ut tekst og pikselpolygoner, oversetter teksten og gjengir deretter de oversatte linjene tilbake i kildebildet. Hele bildet genereres ikke på nytt.

Hvis du vil bruke separat OCR, kan du bruke **Document Intelligence Read** med API-versjon `2024-11-30`. Bruk en Document Intelligence-ressurs eller en Foundry/Azure AI Services-ressurs som støtter dette API-et. Velg den med `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`. OCR-legitimasjon bruker de samme `AZURE_AI_SERVICE_*` variablene nedenfor, inkludert nummererte reservesett.

Kildebilder i PNG-, JPEG- og WebP-format normaliseres til PNG for OCR uten at gjengiverens pikselrutenett endres. Som med den eksisterende gjengiveren oversettes bare det første bildet i en animert fil.

Når du velger Document Intelligence, kontrolleres tilkoblingen direkte til Read.

Finn Azure AI Services-nøkkelen og endepunktet i Azure AI-prosjektet ditt.

![Finn informasjon om Azure AI-tjenesten](../../../docs/assets/find-azure-ai-info.png)

Noter:

- Azure AI Service-endepunkt
- API-nøkkel for Azure AI Service

## Miljøvariabler

Legg til legitimasjonen i `.env` filen eller CI-hemmelighetene.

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

Tekstmodellen kan fortsatt konfigureres: Terra er et eksempel, ikke et hardkodet krav. Hvis du vil bruke Luna, angir du modell- og distribusjonsvariablene til en tilgjengelig Luna-distribusjon. Den valgte distribusjonen må støtte strukturert oversettelsesutdata og bevare én utdata per OCR-linje.

Du kan også beholde `azure_openai` valgt og konfigurere de samme `AZURE_AI_SERVICE_*` legitimasjonene som reserve. Hvis Azure OpenAI returnerer et ugyldig eller avkortet bildesvar, prøver Co-op Translator bare det aktuelle bildet og språket på nytt med Document Intelligence Read og oversetter de uttrukne linjene i små grupper. Hvis OCR-legitimasjon mangler, rapporteres den opprinnelige svarfeilen.

Kjør først en oversettelse med bare et lite bilde:

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

Mislykkede bilder rapporteres som feil med en CLI-avslutningskode som indikerer delvis feil. De erstattes ikke med kopier av originalen som ser ut til å være vellykkede, og forsøkes på nytt ved neste kjøring. Vellykkede bilder uten gjenkjent tekst kan fortsatt beholde originalen. Bildemetadata som ble opprettet før eksplisitt status for vellykket behandling ble registrert, behandles på nytt én gang, siden eldre metadata kan beskrive en mislykket reservefunksjon som brukte originalbildet.

Co-op Translator støtter også valgfrie reservesett med legitimasjon. Dupliser et komplett sett med leverandørlegitimasjon med suffikser som `_1` eller `_2`; alle variablene i et reservesett må ha samme suffiks.

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## Neste steg

- Gå tilbake til [Konfigurasjon](configuration.md) for å konfigurere lokale miljøvariabler eller miljøvariabler for CI.
- Bruk [CLI-referansen](cli.md) for oversettelseskommandoer.
- Bruk [GitHub Actions](github-actions.md) for å automatisere pull-forespørsler for oversettelser.
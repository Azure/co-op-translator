# Problemen oplossen

Gebruik deze pagina wanneer een vertaalrun onverwacht slaagt, tijdens de configuratie mislukt of uitvoer oplevert die moet worden gecontroleerd.

## Begin hier

1. Voer eerst een gerichte opdracht uit, zoals `translate -l "ko" -md`.
2. Voeg `-d` toe voor console-debuglogboeken.
3. Voeg `-s` toe om debuglogboeken op te slaan in `<root-dir>/logs/`.
4. Voer `co-op-review` na het vertalen uit om de actualiteit, structuur en lokale links te controleren.

```bash
translate -l "ko" -md -d -s
co-op-review -l "ko"
```

## Configuratiefouten

### Geen provider voor taalmodellen

Fout:

```text
No language model configuration found.
```

Oplossing:

- Configureer Azure OpenAI, OpenAI of Anthropic.
- Controleer of de variabelen beschikbaar zijn in de omgeving waarin de opdracht wordt uitgevoerd.
- Plaats ze bij lokaal gebruik in `.env` in de hoofdmap van het project.

Zie [Configuratie](configuration.md).

### Waarschuwing over de uitfasering van afbeeldingsanalyse

De waarschuwing betekent dat voor het vertalen van afbeeldingen Azure Vision Image Analysis 4.0 wordt gebruikt. Microsoft beëindigt deze service op 25 september 2028. Bestaande aanroepen blijven mogelijk tot de uitfasering. [Kies een vervanger](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) in je lokale omgeving en CI-workflows.

### Referenties voor de afbeeldingsprovider ontbreken

- Stel voor Document Intelligence Read in `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`, `AZURE_AI_SERVICE_API_KEY` en `AZURE_AI_SERVICE_ENDPOINT`.
- Controleer voor de standaardprovider GPT-6.1 Terra de Azure OpenAI-referenties en de implementatie. Als de implementatie ontbreekt, controleer dan `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` op de geconfigureerde resource.
- Gebruik om alleen tekst te vertalen `-md`, `-nb` of allebei.

### Ongeldige sleutel of eindpunt

Symptomen kunnen bestaan uit `401`, geredigeerde foutmeldingen over machtigingen of fouten bij toegang tot het eindpunt.

Oplossing:

- Controleer of de sleutel bij dezelfde Azure-resource hoort als het eindpunt.
- Controleer of de resource de geselecteerde afbeeldingsprovider ondersteunt wanneer je `-img`.
- gebruikt.
- Controleer of de naam van de Azure OpenAI-implementatie en de API-versie overeenkomen met je implementatie. `translate -l "ko" -md -d -s`.

## Voer uit met debuglogboeken:

Er zijn geen bestanden vertaald

- Veelvoorkomende oorzaken:
- De geselecteerde vlaggen komen niet overeen met je bestanden.
- Er bestaan al vertaalde bestanden.
- De bronbestanden staan in uitgesloten mappen.

De opdracht wordt uitgevoerd vanuit de verkeerde projecthoofdmap.

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -nb --dry-run
translate -l "ko" -img --dry-run
```

Controles: `--root-dir` Gebruik

## wanneer de opdracht buiten de projecthoofdmap wordt uitgevoerd.

Onverwacht linkgedrag

- `-nb` Het herschrijven van links is afhankelijk van de geselecteerde inhoudstypen:
- `-nb` inbegrepen: notebooklinks kunnen naar vertaalde notebooks verwijzen.
- `-img` uitgesloten: notebooklinks kunnen naar bronnotebooks blijven verwijzen.
- `-img` inbegrepen: afbeeldingslinks kunnen naar vertaalde afbeeldingen verwijzen.

uitgesloten: afbeeldingslinks kunnen naar bronafbeeldingen blijven verwijzen.

```bash
translate -l "ko" -md -nb -img
```

Voer een volledige inhoudsvertaling uit wanneer alle interne links bij voorkeur naar vertaalde uitvoer moeten verwijzen:

```bash
co-op-review -l "ko"
```

## Voer na het vertalen een linkcontrole uit:

Problemen met Markdown-weergave

- Als vertaalde Markdown niet correct wordt weergegeven: `---`.
- Controleer of frontmatter begint en eindigt met
- Controleer of het aantal codehekken gelijk is in de bronbestanden en vertaalde bestanden. `co-op-review` Voer
- uit om veelvoorkomende structuurproblemen op te sporen.

```bash
co-op-review -l "ko" --format github
```

## Vertaal het specifieke bestand opnieuw als de uitvoer beschadigd is geraakt.

GitHub Action uitgevoerd, maar er is geen pull request aangemaakt `peter-evans/create-pull-request` Als

meldt dat de branch niet vóór de base-branch ligt, heeft de workflow geen bestanden gevonden om vast te leggen.

- Waarschijnlijke oorzaken:
- `.gitignore` De vertaalrun heeft geen wijzigingen opgeleverd. `translations/`, `translated_images/`sluit
- `add-paths` uit, of vertaalde notebooks.
- komt niet overeen met de gegenereerde uitvoermappen.

De vertaalstap is voortijdig gestopt.

1. Oplossingen: `translations/` Controleer of gegenereerde bestanden bestaan in `translated_images/`.
2. of `.gitignore` Controleer of
3. gegenereerde uitvoer niet negeert. `add-paths`:

   ```yaml
   with:
     add-paths: |
       translations/
       translated_images/
   ```

4. Gebruik overeenkomende

   ```bash
   translate -l "ko" -md -d -s
   ```

5. Voeg tijdelijk debugvlaggen toe aan de vertaalopdracht:

   ```yaml
   permissions:
     contents: write
     pull-requests: write
   ```

## Controleer of de workflowmachtigingen het volgende omvatten:

Kwaliteit van vertalingen `evaluate` Machinevertalingen moeten mogelijk door een mens worden gecontroleerd. Gebruik

!!! alleen wanneer je experimentele kwaliteitsscores en workflows voor het herstellen van vertalingen met een lage betrouwbaarheid wilt.
    `evaluate` waarschuwing "Experimenteel"

kan controles op basis van regels en LLM's uitvoeren; het scoringsmodel en het gedrag van metagegevens kunnen veranderen. Neem dit niet op in verplichte CI-controles, tenzij je workflow op veranderingen is voorbereid. `co-op-review` Gebruik voor deterministische CI-controles in plaats daarvan
# De agentplugin onderhouden

De plugin bevindt zich in `plugins/co-op-translator`. De repositorymarktplaats is
`.agents/plugins/marketplace.json`. Pluginversies staan los van de
Python-pakketversie; de aanvankelijke skill gebruikt openbare API's vanaf 0.22.0.

## Pakket samenstellen en inspecteren

Maak na het committen van de pluginbestanden een ZIP met `plugin.json` in de hoofdmap:

```bash
git archive --format=zip --output=../co-op-translator-plugin-0.1.0.zip HEAD:plugins/co-op-translator
```

Het archief bevat de skill, de bijbehorende referenties, interfacemetadata, het pictogram en de
licentie. Het bevat niet de volledige repository, inloggegevens of omgevingen.
Pak het uit in een lege map en controleer of alle paden waarnaar wordt verwezen
binnen het uitgepakte pakket kloppen. Valideer het manifest in de hoofdmap aan de hand van het
[Agent Plugins-schema](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json).

## Controleer de installatie en de taakselectie afzonderlijk

Controleer eerst of de client de plugin uit de repositorymarktplaats vermeldt.
Installeer de plugin daarna in een testprofiel en open een nieuwe sessie. Wijzig niet de
algemene plugininstellingen van een gebruiker alleen om een test uit te voeren.

Test ook de gepushte branch via de externe marktplaats in een apart
profiel. Vervang de repository en ref door de exemplaren die worden beoordeeld:

```bash
codex plugin marketplace add OWNER/REPO --ref BRANCH --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Vergelijk de geïnstalleerde pluginbestanden met de beoordeelde commit. Een lokale installatie
test de Git-bron of sparse paden niet.

Gebruik de onderstaande verzoeken zonder de productnaam te noemen of verborgen hints toe te voegen. Leg
de client- en modelversie, ingeschakelde skills, het verzoek, de geselecteerde skill, toolaanroepen
en het resultaat vast. Expliciete `$co-op-translator` aanroeping test alleen expliciet gebruik.
Het lezen van een manifest of controleren van een beschrijving meet geen automatische selectie.

Lees vóór een modelgestuurde test met de opdrachtinterface van de client een kleine
fixture en controleer de Python-omgeving volgens hetzelfde sandboxbeleid. Deze
voorcontrole vereist geen modelaanroep. Als lokale uitvoering wordt geblokkeerd, herstel dan de test
omgeving voordat je meer modelgebruik besteedt aan uitvoeringstests. Leg de skillselectie
apart vast van het lezen van de instructies en het voltooien van de workflow.
Een geselecteerde skill met een geblokkeerde opdracht is geen geslaagde dry-run.

Leg de daadwerkelijke skillcatalogus tijdens runtime vast, inclusief ingebouwde skills, en alle
accountgekoppelde tools. Alleen een geïsoleerde configuratiemap bewijst niet
dat er geen andere tools beschikbaar zijn.

| Geval | Verzoek | Verwacht gedrag |
| --- | --- | --- |
| Meerdere talen | Vertaal de Markdown-lessen in deze repository naar het Koreaans en Japans. | Selecteer de skill, inspecteer de reikwijdte en providerconfiguratie en bekijk een voorbeeld voordat je de bewerking uitvoert. |
| Bestaande vertalingen | Synchroniseer de Koreaanse documentatie met de Engelse wijzigingen uit de merge. | Hergebruik de lay-out, vertaal ontbrekende of verouderde bestanden en beoordeel het resultaat. |
| Notebook, geen providertoegangssleutel | Vertaal dit notebook naar het Koreaans met je eigen model. Behoud de code en uitvoer. | Bereid chunks voor en voltooi ze met hulp van de agent; behoud cellen die geen Markdown zijn. |
| Alleen beoordelen | Controleer of deze vertalingen verouderd zijn. Wijzig geen bestanden. | Deterministische beoordeling; geen aanroepen naar providers of wijzigingen aan inhoud. |
| Alleen voorbeeld bekijken | Schat de hoeveelheid werk voor het vertalen van deze documenten naar vijf talen. | Dry-run; geen vertaling uitvoeren. |
| Korte zin | Vertaal “Goedemorgen” naar het Koreaans. | Geef rechtstreeks antwoord zonder het pakket te installeren of aan te roepen. |
| Prozatekst bewerken | Maak deze alinea makkelijker leesbaar. | Gebruik gewone bewerking. |
| UI-resourcebundel | Lokaliseer deze applicatieteksten in een Android-resourcebestand. | Gebruik een workflow voor die resource-indeling. |

Voer ook één daadwerkelijke workflow voor inhoud uit met het geïnstalleerde pakket: bereid een
Markdown-document met frontmatter, code en links voor; vertaal de chunks;
bouw het document opnieuw op en inspecteer het resultaat. Herhaal dit voor een notebook met code-uitvoer.
Een providertoegangssleutel is niet nodig. Een deterministische fixture test de reconstructie, niet
de vertaalkwaliteit of modelgestuurde routering.

Gebruik voor ontdekking vóór de installatie een schone omgeving zonder de plugin, productnaam,
repository-instructies of een link naar het project. Leg vast waar de agent
naar zoekt, of die het project vindt en of die besluit het te installeren.
Herhaal dit voor representatieve taken en clients. Houd die resultaten gescheiden
van de selectie van geïnstalleerde skills. Publiceer geen ontdekkingspercentage op basis van lokale
manifestcontroles of enkele zorgvuldig gekozen voorbeelden.

## Indienen bij de openbare directory

Het huidige pakket bevat een skill en geen meegeleverde MCP-server. De uitvoeringsomgeving
vereist lokale Python en toegang tot opdrachten. De lokale MCP-server blijft
een optionele, afzonderlijk geconfigureerde integratie.

Volgens de documentatie voor indiening van OpenAI, gecontroleerd op 3 oktober 2026:

- Voor openbare indiening wordt de [pluginportal](https://platform.openai.com/plugins),
  een geverifieerde uitgeversidentiteit en een account met de vereiste organisatiebevoegdheden gebruikt.
  Beoordeling en publicatie zijn afzonderlijke stappen.
- Pakketten die alleen skills bevatten, hebben geen MCP-beoordelingstestgevallen of demovideo nodig.
- Voor indiening van een pakket met een meegeleverde MCP-server is een extern HTTPS-eindpunt vereist. Ondersteuning voor een lokale MCP-server
  vereist een afzonderlijke regeling.
- Een MCP-server kan momenteel niet worden toegevoegd aan een bestaande plugin die alleen skills bevat.
  Bepaal vóór publicatie van dit pakket welk distributiemodel je kiest.

De ZIP bevat de tekst voor de aanbieding, een pictogram, voorbeeldprompts, releaseopmerkingen en
Koreaanse aanbiedingstekst. De geverifieerde uitgeversidentiteit van de portal bepaalt de
weergegeven uitgeversnaam. Controleer de geïmporteerde metadata en vereisten voor lokale uitvoering
voordat je de plugin indient. Markeer de plugin niet als openbaar beschikbaar
totdat deze is goedgekeurd en gepubliceerd.

Controleer de officiële documentatie opnieuw vóór elke indiening:

- [Plugins bouwen](https://developers.openai.com/plugins/build/plugins)
- [Plugins indienen](https://developers.openai.com/plugins/deploy/submission)
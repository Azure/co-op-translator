# Gebruik Co-op Translator met een AI-agent

Vertaal documentatie in je repository en houd die actueel wanneer de bron verandert.
De Co-op Translator-skill geeft een agent de stappen om de omvang te onderzoeken, een voorbeeld te bekijken,
het werk te vertalen en het resultaat te controleren.

## Wanneer gebruik je deze?

| Verzoek | Co-op Translator gebruiken? |
| --- | --- |
| Gekoppelde Markdown-lessen naar meerdere talen vertalen | Ja: behoud de indeling van de repository en controleer de uitvoer. |
| Bestaande vertalingen vernieuwen na een merge | Ja: ontbrekende of verouderde bestanden opsporen en ongewijzigde vertalingen overslaan. |
| Een notebook vertalen met behoud van codecellen en uitvoer | Ja: gebruik de API voor agent-ondersteunde inhoud of een geconfigureerde provider. |
| Controleren of vertalingen actueel zijn zonder modelaanroepen te doen | Ja: voer een deterministische controle uit. |
| Eén korte zin vertalen in een chat | Meestal is er geen tool nodig. |
| Gebruikersinterface-strings van een applicatie lokaliseren in resourcebundels | Gebruik daarvoor een workflow voor dat resourceformaat. |

Er is geen vaste drempel voor de documentgrootte. Relevante aanwijzingen zijn meerdere
bestanden of talen, links en code die tijdens het vertalen behouden moeten blijven, en herhaalde
updates. Ook een kleine repository kan baat hebben bij synchronisatie.

## De skill installeren

Het pakket staat in
[`plugins/co-op-translator`](https://github.com/Azure/co-op-translator/tree/main/plugins/co-op-translator).
Het bevat een draagbaar pluginmanifest en één skill. Er is een agent voor nodig met
toegang tot lokale bestanden en opdrachten. Python, modelreferenties en een
MCP-server zijn niet inbegrepen.

### Codex-plugin

Registreer vanuit een checkout met de plugin de marketplace en installeer de plugin:

```bash
codex plugin marketplace add .
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Zodra het pakket beschikbaar is op de standaardbranch van de upstreamrepository, kun je het op afstand installeren
met:

```bash
codex plugin marketplace add Azure/co-op-translator --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
```

De sparse paden beperken de checkout tot de marketplace- en pluginbestanden. Voeg
`--ref <branch-or-tag>` toe wanneer je een pakket test voordat het de standaard
branch bereikt.

Open na de installatie een nieuwe agentsessie. In een ondersteunde desktopclient
is de plugin ook te vinden in de pluginbrowser van de marketplace van de repository.
Als wijzigingen niet zichtbaar zijn, laad de client dan opnieuw zoals beschreven in de plugindocumentatie.

### Andere clients die Agent Skills ondersteunen

Kopieer de volledige `plugins/co-op-translator/skills/co-op-translator` map
naar een skilllocatie die door je client wordt ondersteund. Bewaar `references/` samen met
`SKILL.md`. Volg de installatie-instructies van de client; als je een skill
ergens in een repository plaatst, betekent dat niet automatisch dat de client deze laadt.

Voor clients die MCP gebruiken, biedt de bestaande [MCP-server](mcp.md) dezelfde
vertaal-API's. Configureer deze afzonderlijk als je toolaanroepen wilt gebruiken in plaats van
lokale Python-opdrachten.

## Vraag de agent om te vertalen

Voor een expliciet eerste gebruik met de Codex-plugin:

```text
Use $co-op-translator:co-op-translator to translate this repository's Markdown
docs into Korean and Japanese. Preview the work, run the translation, and check
the results.
```

Codex geeft pluginskills de naam `plugin-name:skill-name`. Als je in plaats daarvan de
zelfstandige skill hebt gekopieerd, heet deze `co-op-translator`. Gebruik de naam die wordt weergegeven in de skillkiezer van
je client.

Probeer daarna een verzoek zonder de productnaam:

```text
The English docs changed after the merge. Sync the existing Korean and Japanese
translations and show any remaining issues.
```

De skill kan impliciet worden aangeroepen. Of deze wordt geselecteerd, hangt af van de
host, het verzoek en de andere beschikbare skills. Door de installatie wordt de skill
beschikbaar, maar deze wordt niet gegarandeerd bij elk vertaalverzoek geselecteerd.

## Kies wie de modelaanroepen doet

| Modus | Wat gebeurt er | Referenties |
| --- | --- | --- |
| Batchverwerking van repository | Co-op Translator spoort bestanden op, roept een provider aan en schrijft vertalingen en actualiteitsmetadata. | [Azure OpenAI, OpenAI of Anthropic](configuration.md) |
| Agent-ondersteunde inhoud | De hostagent vertaalt voorbereide Markdown- of notebookfragmenten; Co-op Translator reconstrueert de inhoud. | Geen afzonderlijke Co-op Translator-LLM-sleutel |
| Controle of dry run | Co-op Translator controleert lokale bestanden of schat de hoeveelheid werk in. | Geen providerreferenties |

Een agentabonnement levert geen providerreferenties voor batchverwerking van
repositories. Agent-ondersteunde inhoud maakt geen metagegevens voor repositoriesynchronisatie aan.
Vertalen met ondersteuning van een agent verbruikt nog steeds modelgebruik van de hostagent.
Voor batchverwerking van repositories worden de facturering en het quotum van de geconfigureerde provider gebruikt. Controles en
dry runs doen geen modelaanroepen voor vertalingen, maar als je een agent vraagt ze uit te voeren,
wordt nog steeds het gebruiksbudget van die agent aangesproken.
Voor het vertalen van tekst in afbeeldingen wordt de [geconfigureerde afbeeldingsprovider](configuration.md#azure-ai-vision)gebruikt. Zie de [API-](api.md) en [MCP-voorbeelden](mcp.md) voor de exacte contracten.

Bij normale synchronisatie worden verouderde bestanden opnieuw vertaald en kan eerder goedgekeurde
menselijke formulering worden overschreven. Controleer de diff. Integraties die goedgekeurde wijzigingen behouden, kunnen gebruikmaken van de optionele
provider voor de [vertaalstatus](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Maak de workflow zichtbaar in een repository die deze gebruikt

Als je repository Co-op Translator al gebruikt, voeg dan een korte instructie toe aan
de agentrichtlijnen die je client daadwerkelijk leest. Bijvoorbeeld:

```text
For repository documentation translation or synchronization, use the
co-op-translator skill when available. Keep our existing source root, language
selection, and output layout. Preview the work, run the authorized translation,
then review freshness and run our documentation checks.
```

Dit is een doorverwijzing voor die repository. Hiermee wordt het pakket niet geïnstalleerd en
wordt de skill niet globaal geregistreerd.

## Ontdekken voordat je installeert

Dit zijn afzonderlijke stappen:

1. **Het project vinden.** Doorzoekbare documentatie, pakketmetadata, links vanuit
   repositories die het gebruiken en een gepubliceerde directoryvermelding bieden agents manieren
   om Co-op Translator tegen te komen.
2. **De integratie installeren of inschakelen.** Een gebruiker of agent laadt de skill via
   een ondersteunde installatiemethode.
3. **De skill voor een taak selecteren.** De host ziet de beschrijving en kan de skill kiezen voor
   een passend verzoek.

Een wijziging in een README zorgt er op zichzelf niet voor dat elke agent een tool ontdekt en installeert. De
repository-marketplace is een distributiekanaal, geen openbare directoryvermelding.
Publicatie in een openbare directory vereist een afzonderlijke indiening en beoordeling. Zie
[onderhoud van de plugin](agent-plugin-maintenance.md) voor het verpakken en valideren.
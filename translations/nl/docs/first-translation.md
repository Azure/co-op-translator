# Een klein project vertalen, bewerken en beoordelen

Begin met twee korte Markdown-bestanden en één doeltaal. Je ziet waar vertalingen worden opgeslagen, wat er gebeurt als de brontekst verandert en hoe je het resultaat controleert.

## Vastgelegde resultaten

Het voorbeeld is uitgevoerd op 19 september 2026 met Co-op Translator 0.21.0 en Azure OpenAI (`gpt-5-mini`). De ongewijzigde CLI-opdrachten zijn aangeroepen via Click's `CliRunner` met behulp van het gebouwde wheel en de bestaande Python-afhankelijkheden.

| Stap | Resultaat |
| --- | --- |
| Voorbeeld | Afsluitcode 0; geen modelvertaling aangevraagd |
| Eerste vertaling | Afsluitcode 0; 27,36 seconden |
| Eerste beoordeling | Afsluitcode 0 |
| README bewerken en beoordelen | Afsluitcode 1; verouderde vertaling gedetecteerd |
| Vertaling bijwerken | Afsluitcode 0; 22,17 seconden |
| Beoordeling na bijwerken | Afsluitcode 0; geen fouten of waarschuwingen |
| Ongewijzigde handleiding | Identieke bytes vóór en na de README-update |
| Opnieuw uitvoeren | Afsluitcode 0; identieke hashes voor alle vertaalbestanden |

Dit zijn metingen van afzonderlijke uitvoeringen, geen prestatiegaranties. De installatietijd is niet meegerekend; kosten bij de provider zijn niet gemeten. Een ongewijzigde uitvoering kan nog steeds een gezondheidscontrole van de provider uitvoeren.

Bekijk de [eerste vertaling](../../../docs/assets/demo/before.txt), [bijgewerkte vertaling](../../../docs/assets/demo/after.txt), [volledige vertaalverschillen](../../../docs/assets/demo/update.diff), [verouderde beoordeling](../../../docs/assets/demo/review-stale.txt), [definitieve beoordeling](../../../docs/assets/demo/review-after.txt), en [uitvoeringsdetails](../../../docs/assets/demo/results.json). Een vertaling van het volledige bestand kan andere formuleringen wijzigen, zoals de vastgelegde verschillen laten zien. Beide tekstartefacten behouden de gegenereerde disclaimer.

Menselijke beoordeling blijft belangrijk: in de vastgelegde update wordt `[사용 가이드](guide.md)을`; het Koreaanse partikel zou moeten zijn `[사용 가이드](guide.md)를`. De tekstartefacten behouden deze uitvoer intact, in plaats van een bewerkte vertaling als modeluitvoer te presenteren. De structurele controle slaagt ondanks dit formuleringprobleem.

## 1. Een kleine map voorbereiden

Gebruik Python 3.11–3.14 en de [installatie van de virtuele omgeving](configuration.md#local-runtime-setup). De onderstaande vastgelegde versie reproduceert het voorbeeld met 0.21.0; dit is niet de aanbevolen versie voor een nieuw project. Volg voor een nieuwe installatie de configuratiehandleiding. [Agentworkflows](agents.md) vereisen versie 0.22.0 of hoger.

Installeer de vastgelegde versie om dit voorbeeld te reproduceren:

```bash
python -m pip install co-op-translator==0.21.0
mkdir translation-demo
cd translation-demo
git init
```

Download [README.txt](../../../docs/assets/demo/README.txt) en [guide.txt](../../../docs/assets/demo/guide.txt) naar deze map en sla ze op als `README.md` README.txt `guide.md`guide.txt

De README bevat een codeblok en een link naar `guide.md`. De laatste zin luidt:

```text
Notes are saved locally.
```

Bewaar alleen deze twee brondocumenten in deze map. Voer alle volgende opdrachten uit binnen `translation-demo` en gebruik Bash of PowerShell.

## 2. Voorbeeld bekijken zonder inloggegevens

```bash
translate -l "ko" -md --dry-run
```

De voorbeeldweergave schat de vertaalinspanning zonder een model aan te roepen of vertalingen op te slaan. Schattingen van tokens zijn geen offerte voor de kosten. Bij de eerste uitvoering moeten beide Markdown-bestanden als nieuw werk worden aangemerkt.

## 3. Een provider kiezen en vertalen

Configureer één provider met behulp van de [configuratiehandleiding](configuration.md): Azure OpenAI, OpenAI of Anthropic. Voor tekstvertalingen met OpenAI en Anthropic is geen Azure-account nodig. Voor dit voorbeeld zijn geen afbeeldingsservices nodig.

Als je een lokaal `.env` bestand gebruikt, voeg het dan toe aan deze map `.env` in de map `.gitignore`. Voor vertaalverzoeken gebruik je je provideraccount; hieraan kunnen kosten verbonden zijn.

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Open `translations/ko/README.md` en `translations/ko/guide.md`. Controleer de Koreaanse formulering, het codeblok en de link vanuit de vertaalde README naar de vertaalde handleiding. De formulering van de uitvoer verschilt per model.

`co-op-review` controleert de actualiteit, structuur en lokale links. Een geslaagde controle garandeert geen taalkundige nauwkeurigheid. Los eventuele gemelde fouten op voordat je verdergaat.

Leg de geslaagde uitgangssituatie vast met Git (configureer zo nodig eerst je Git-identiteit):

```bash
git add README.md guide.md translations
git commit -m "Record initial Korean translation"
```

## 4. De brontekst wijzigen

Vervang in `README.md`de tekst `Notes are saved locally.` door:

```text
Notes are saved locally as Markdown files.
```

Laat `guide.md` ongewijzigd. Voer daarna uit:

```bash
co-op-review -l "ko"
translate -l "ko" -md --dry-run
```

De beoordeling hoort te melden dat de README-vertaling verouderd is en niet succesvol af te sluiten. Dit is de verwachte tussenstatus. De voorbeeldweergave hoort werk voor de gewijzigde README aan te geven.

## 5. Bijwerken en de verschillen bekijken

```bash
translate -l "ko" -md
git diff -- README.md translations/ko/README.md
git diff -- translations/ko/guide.md
co-op-review -l "ko"
```

Bekijk de werkelijke verschillen: de standaard-CLI vertaalt het gewijzigde bestand opnieuw, dus het model kan ook andere formuleringen in dat bestand aanpassen. Voor de ongewijzigde handleiding mogen er geen verschillen zijn. De beoordeling hoort niet langer te melden dat de README verouderd is; onderzoek eventuele andere bevindingen in plaats van ze te negeren.

Behoud van menselijke Markdown-bewerkingen op blokniveau vereist een optionele provider voor de vertaalstatus in de [Python-API](api.md). Deze is niet ingeschakeld bij deze CLI-opdrachten.

## 6. Opnieuw uitvoeren zonder wijzigingen

Leg de bijgewerkte bron en vertaling vast:

```bash
git add README.md translations
git commit -m "Update Korean translation after source edit"
translate -l "ko" -md
git diff --exit-code -- translations
```

Wanneer vertalingen actueel zijn en de configuratie ongewijzigd is, slaat de vertaler de bestanden over. De laatste Git-opdracht hoort geen verschillen op te leveren en succesvol af te sluiten.

## Volgende stappen

- [Vertaal alleen een README en open een pullrequest](github-actions.md#your-first-readme-translation-pr).
- [Kies de CLI, Python-API of MCP](workflows.md).
- [Meld een vertaalprobleem zonder te programmeren](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml).
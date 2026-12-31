# Workflowopdrachten

Voer opdrachten uit met de Python-omgeving van het project en vanuit de bronhoofdmap,
tenzij expliciet een hoofdmap wordt opgegeven. Vervang de voorbeeldtalen door de
keuze van de gebruiker.

## Vertaling en synchronisatie van de repository

Voor Markdown en notebooks in de standaard `translations/<lang>/` indeling:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

Gebruik alleen `-md` wanneer notebooks buiten scope vallen. Zonder een vlag voor het inhoudstype
omvat de vertaling ook afbeeldingen en is Vision-configuratie vereist.
De review-CLI controleert Markdown en notebooks samen; gebruik `run_review` met
expliciete typen wanneer een beperktere review nodig is. Review retourneert een niet-nul
statuscode, of werpt `RuntimeError` via Python, wanneer er fouten worden gevonden. Bekijk
de gemelde problemen voordat je dit als een uitvoeringsfout beschouwt.

De tweede opdracht maakt provider-aanroepen en schrijft bestanden. De normale orkestratie
kan ook README-taaltabellen bijwerken, verouderde taalmappen migreren en
verweesde vertalingen opschonen. Bekijk de uiteindelijke diff. `-y` verwijdert interactieve
prompts; het verruimt de autorisatie van de gebruiker niet.

Gestructureerde voortgang gebruikt `co-op.translation.event.v1`. Lees `type`, `stage_key`,
`language`, `current_path`, `completed`, en `total` indien aanwezig. Aantallen zijn
fasespecifiek. Bekijk fouten en de uiteindelijke review, niet alleen de laatste gebeurtenis.
`--dry-run` schrijft geen gebeurtenisbestand.

Gebruik voor aangepaste indelingen de openbare API. Dit werkt zonder afhankelijk te zijn van nieuwere
CLI-vlaggen voor de uitvoermap:

```python
from co_op_translator.api import run_review, run_translation

settings = dict(
    language_codes="ko ja",
    root_dir="./docs",
    translations_dir="i18n",
    markdown=True,
)
run_translation(**settings, dry_run=True)
# After checking the preview, run these in the same environment:
run_translation(**settings, json_events_path="translation-events.ndjson")
run_translation(**settings, dry_run=True)
run_review(**settings)
```

Controleer aangepaste indelingen zorgvuldig: als een diagnose gegenereerde vertalingen
als bronbestanden behandelt, controleer dan ontdekking en uitsluitingen voordat je het aantal interpreteert.
Verwijder geen vertalingen en onderdruk geen volledige waarschuwingsklasse om de review te laten slagen.

Roep voor bestaande MCP `run_translation` aan met dezelfde instellingen en
`dry_run=true`. Stel voor de uitvoering van reeds geautoriseerd werk `dry_run=false` en
`confirm_write=true`in. Bekijk `ok`, `error`, en `events`. Gebruik `run_review`
daarna. Toolnamen kunnen een hostspecifieke namespace hebben.

## Door agents ondersteunde Markdown

De openbare Python-API en MCP gebruiken hetzelfde prepare-/finish-contract. Gebruik je Python,
sla de taak en vertaalde chunks dan op als UTF-8 JSON buiten de bron-scan als
afzonderlijke opdrachten de status moeten delen. Bewaar de taakstatus niet alleen in het geheugen
tussen shellprocessen.

```python
from co_op_translator.api import (
    start_markdown_agent_translation,
    finish_markdown_agent_translation,
)

job = start_markdown_agent_translation(
    document=source_text,
    language_code="ko",
    source_path="docs/guide.md",
)
# Read job["chunks"]. Translate each chunk["source"] using chunk["prompt"].
# Keep every placeholder exactly as returned. Use chunk["id"] as chunk_id.
translated_chunks = [
    {"chunk_id": chunk_id, "translated_text": translated_text}
    for chunk_id, translated_text in completed_translations
]
result = finish_markdown_agent_translation(job, translated_chunks)
# Inspect result["warnings"], then use result["content"].
```

`source_text` en `completed_translations` hierboven zijn de bron en de daadwerkelijke
vertalingen die door de hostagent zijn aangeleverd. Ze vormen geen automatische provider-
lus. Als de bestemming relatieve paden wijzigt, roep je `rewrite_markdown_paths`
aan voordat je opslaat en bekijk je de herschreven codevoorbeelden:

```python
from co_op_translator.api import rewrite_markdown_paths

content = rewrite_markdown_paths(
    result["content"],
    source_path="docs/guide.md",
    target_path="translations/ko/docs/guide.md",
    policy={
        "language_code": "ko",
        "root_dir": ".",
        "translations_dir": "translations",
        "translation_types": ["markdown"],
    },
)
```

Stuur met MCP het volledige origineel `job` en de vertaalde chunks naar
`finish_markdown_agent_translation`, en schrijf vervolgens de geretourneerde `content`.

## Door agents ondersteunde notebooks

Gebruik `start_notebook_agent_translation(notebook, language_code, source_path)` en
`finish_notebook_agent_translation(job, translated_chunks)` in plaats daarvan. Vertaal
de geretourneerde Markdown-celchunks. Behoud cel-ID's, code, uitvoer, uitvoeringstellingen
voor gewijzigde paden. `rewrite_notebook_paths` voor gewijzigde paden.
Het finish-resultaat slaat de JSON-tekenreeks op in `result["notebook"]`; Markdown
gebruikt `result["content"]`. Bekijk `result["warnings"]`, parse de notebook-
JSON en vergelijk niet-Markdown-cellen met de bron.

## Configuratie en actuele referentie

Gebruik de bestaande configuratie. Voor repository-batches zijn Azure OpenAI-, OpenAI- of
Anthropic-inloggegevens nodig; voor tekst in afbeeldingen is daarnaast Azure AI Vision vereist. De
agentmodus van de host hierboven gebruikt deze provider-inloggegevens niet.

- [Providerconfiguratie](https://azure.github.io/co-op-translator/configuration/)
- [Python-API](https://azure.github.io/co-op-translator/api/)
- [MCP-installatie en -tools](https://azure.github.io/co-op-translator/mcp/)
- [CLI-referentie](https://azure.github.io/co-op-translator/cli/)

Raadpleeg de helpfunctie van de geïnstalleerde versie en deze referenties wanneer het gedrag afwijkt.
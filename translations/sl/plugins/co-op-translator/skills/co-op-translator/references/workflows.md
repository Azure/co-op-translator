# Ukazi za potek dela

Ukaze zaženite z okoljem Python v projektu in iz korenske mape izvorne kode,
razen če je izrecno podana druga korenska mapa. Primerne jezike zamenjajte z
izborom uporabnika.

## Prevajanje in sinhronizacija repozitorija

Za Markdown in zvezke v privzeti `translations/<lang>/` postavitvi:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

Uporabite samo `-md` če zvezki niso vključeni v obseg. Brez zastavice za vrsto vsebine
prevajanje vključuje slike in zahteva konfiguracijo Vision.
Orodje CLI za pregled skupaj preveri Markdown in zvezke; uporabite `run_review` z
izhodnim stanjem, ki ni nič, ali v Pythonu sproži
ob `RuntimeError` najdbi napak. Preden to obravnavate kot napako pri izvajanju, preglejte
prijavljene težave.

Drugi ukaz kliče ponudnika in zapisuje datoteke. Običajno izvajanje
lahko posodobi tudi jezikovne tabele v README, preseli stare jezikovne mape in
počisti osirotele prevode. Preglejte končni diff. `-y` odstrani interaktivne
pozive; ne razširi pa uporabnikovega pooblastila.

Strukturirano poročanje o napredku uporablja `co-op.translation.event.v1`. Preberite `type`, `stage_key`,
`language`, `current_path`, `completed`, in `total` če so na voljo. Števila veljajo za posamezne
faze. Preglejte napake in končni pregled, ne le zadnjega dogodka.
`--dry-run` ne zapiše datoteke z dogodki.

Za postavitve po meri uporabite javni API. To deluje brez odvisnosti od novejših
zastavic CLI za izhodni imenik:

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

Postavitve po meri natančno preglejte: če diagnostika obravnava ustvarjene prevode
kot izvorne datoteke, pred razlago števila preverite odkrivanje in izključitve.
Ne brišite prevodov in ne utišajte celotnega razreda opozoril, da bi pregled uspel.

Za obstoječi MCP pokličite `run_translation` z enakimi nastavitvami ter
`dry_run=true`Če želite izvesti že odobreno delo, nastavite `dry_run=false` in
`confirm_write=true`Preglejte `ok`, `error`, ter `events`. Nato uporabite `run_review`
. Imena orodij imajo lahko imenski prostor, specifičen za gostitelja.

## Markdown s pomočjo agenta

Javni API za Python in MCP uporabljata enak postopek priprave/zaključka. S Pythonom
shranite opravilo in prevedene odseke kot JSON v kodiranju UTF-8 zunaj pregledovanja izvornih datotek, če
morajo ločeni ukazi deliti stanje. Stanja opravila ne hranite samo v pomnilniku
med različnimi procesi lupine.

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

`source_text` in `completed_translations` zgoraj sta izvorno besedilo in dejanski
prevodi, ki jih je posredoval gostiteljski agent. Ne gre za samodejno zanko
klicev ponudnika. Če se zaradi ciljne lokacije spremenijo relativne poti, pokličite `rewrite_markdown_paths`
pred shranjevanjem in preglejte prepisane primere kode:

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

Z MCP pošljite celotno izvirno `job` besedilo in prevedene odseke v
`finish_markdown_agent_translation`, nato zapišite vrnjeni `content`.

## Zvezki s pomočjo agenta

Uporabite `start_notebook_agent_translation(notebook, language_code, source_path)` ter
`finish_notebook_agent_translation(job, translated_chunks)` namesto tega. Prevedite
vrnjene odseke celic Markdown. Ohranite ID-je celic, kodo, izhode, število izvedb
in metapodatke zvezka. Za spremenjene poti uporabite `rewrite_notebook_paths` .
Rezultat zaključka shrani niz JSON v `result["notebook"]`; Markdown
uporablja `result["content"]`. Preglejte `result["warnings"]`, razčlenite JSON
zvezka in primerjajte celice, ki niso Markdown, z izvirnikom.

## Konfiguracija in aktualna dokumentacija

Uporabite obstoječo konfiguracijo. Za pakete prevodov repozitorija so potrebni poverilnice za Azure OpenAI, OpenAI ali
Anthropic; za besedilo na slikah je potrebna tudi storitev Azure AI Vision. Zgornji
način agenta gostitelja teh poverilnic ponudnika ne uporablja.

- [Konfiguracija ponudnika](https://azure.github.io/co-op-translator/configuration/)
- [API za Python](https://azure.github.io/co-op-translator/api/)
- [Nastavitev MCP in orodja](https://azure.github.io/co-op-translator/mcp/)
- [Referenca CLI](https://azure.github.io/co-op-translator/cli/)

Če se vedenje razlikuje, preverite pomoč nameščene različice in te reference.
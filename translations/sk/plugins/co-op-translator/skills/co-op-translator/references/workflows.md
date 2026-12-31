# Príkazy pracovného postupu

Spúšťajte príkazy v prostredí Pythonu projektu a z koreňového adresára zdrojových súborov,
pokiaľ nie je zadaný explicitný koreňový adresár. Nahraďte ukážkové jazyky
výberom používateľa.

## Preklad a synchronizácia repozitára

Pre súbory Markdown a zápisníky v predvolenom `translations/<lang>/` rozložení:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

Používajte iba `-md` ak zápisníky nie sú zahrnuté. Bez príznaku typu obsahu
preklad zahŕňa obrázky a vyžaduje konfiguráciu Vision.
Kontrolný CLI nástroj kontroluje súbory Markdown a zápisníky spoločne; použite `run_review` s
explicitne zadanými typmi, keď je potrebná užšia kontrola. Kontrola vráti nenulový
stav ukončenia alebo vyvolá `RuntimeError` v Pythone, keď nájde chyby. Skontrolujte
nahlásené problémy predtým, ako to budete považovať za zlyhanie vykonania.

Druhý príkaz volá poskytovateľa a zapisuje súbory. Bežná orchestrácia
môže tiež aktualizovať jazykové tabuľky README, migrovať staršie jazykové priečinky a
odstrániť osirelé preklady. Skontrolujte konečný diff. `-y` odstraňuje interaktívne
výzvy; nerozširuje oprávnenia používateľa.

Štruktúrovaný priebeh používa `co-op.translation.event.v1`. Prečítajte si `type`, `stage_key`,
`language`, `current_path`, `completed`a `total` , ak sú k dispozícii. Počty sú
špecifické pre jednotlivé fázy. Skontrolujte chyby a záverečnú kontrolu, nielen poslednú udalosť.
`--dry-run` nevytvára súbor udalostí.

Pri vlastných rozloženiach používajte verejné API. Funguje to bez závislosti od novších
príznakov CLI pre výstupný adresár:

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

Starostlivo kontrolujte vlastné rozloženia: ak diagnostika považuje vygenerované preklady
za zdrojové súbory, pred interpretáciou počtu skontrolujte zisťovanie súborov a výnimky.
Nemažte preklady ani nepotláčajte celú triedu upozornení, aby kontrola prešla.

V prípade existujúceho MCP zavolajte `run_translation` s rovnakými nastaveniami a
`dry_run=true`. Ak chcete vykonať už autorizovanú prácu, nastavte `dry_run=false` a
`confirm_write=true`. Skontrolujte `ok`, `error`a `events`. Potom použite `run_review`
. Názvy nástrojov môžu mať vlastný priestor názvov podľa hostiteľského prostredia.

## Markdown s pomocou agenta

Verejné Python API a MCP používajú rovnakú prípravu/dokončenie. V Pythone
uložte úlohu a preložené časti ako JSON v kódovaní UTF-8 mimo skenovania zdrojových súborov, ak
potrebujú samostatné príkazy zdieľať stav. Neukladajte stav úlohy iba do pamäte
medzi procesmi shellu.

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

`source_text` a `completed_translations` vyššie sú zdrojové a skutočné
preklady dodané hostiteľským agentom. Nejde o automatickú slučku volaní poskytovateľa
. Ak cieľová cesta zmení relatívne cesty, pred uložením zavolajte `rewrite_markdown_paths`
a skontrolujte prepísané príklady kódu:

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

V MCP odošlite celý pôvodný text `job` a preložené časti do
`finish_markdown_agent_translation`, potom zapíšte vrátený `content`.

## Zápisníky s pomocou agenta

Použite `start_notebook_agent_translation(notebook, language_code, source_path)` a
`finish_notebook_agent_translation(job, translated_chunks)` namiesto toho. Preložte
vrátené časti buniek Markdownu. Zachovajte ID buniek, kód, výstupy, počty vykonaní
a metadáta zápisníka. Pri zmenených cestách použite `rewrite_notebook_paths` .
Výsledok dokončenia ukladá reťazec JSON do `result["notebook"]`; Markdown
používa `result["content"]`. Skontrolujte `result["warnings"]`, analyzujte JSON zápisníka
a porovnajte bunky, ktoré nie sú v Markdown, so zdrojom.

## Konfigurácia a aktuálne referenčné informácie

Používajte existujúcu konfiguráciu. Dávkové spracovanie repozitára vyžaduje poverenia pre Azure OpenAI, OpenAI alebo
Anthropic; text v obrázkoch navyše vyžaduje Azure AI Vision. Režim hostiteľského agenta
uvedený vyššie tieto poverenia poskytovateľa nepoužíva.

- [Konfigurácia poskytovateľa](https://azure.github.io/co-op-translator/configuration/)
- [Python API](https://azure.github.io/co-op-translator/api/)
- [Nastavenie MCP a nástroje](https://azure.github.io/co-op-translator/mcp/)
- [Referenčná príručka CLI](https://azure.github.io/co-op-translator/cli/)

Ak sa správanie líši, pozrite si pomocníka nainštalovanej verzie a tieto referenčné materiály.
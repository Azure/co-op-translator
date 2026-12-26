# Příkazy workflow

Spouštějte příkazy v prostředí Pythonu daného projektu a z kořene zdrojového kódu,
pokud není výslovně zadán jiný kořen. Nahraďte ukázkové jazyky
výběrem uživatele.

## Překlady a synchronizace repozitáře

Pro Markdown a notebooky ve výchozím `translations/<lang>/` rozložení:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

Použijte pouze `-md` pokud notebooky nespadají do rozsahu. Bez příznaku typu obsahu zahrnuje překlad také obrázky a vyžaduje konfiguraci Vision.
Překlad zahrnuje obrázky a vyžaduje konfiguraci Vision.
Příkaz review CLI kontroluje Markdown a notebooky společně; použijte `run_review` spolu s
výslovně uvedenými typy, pokud je potřeba užší kontrola. Pokud nalezne chyby, review skončí s nenulovým návratovým kódem
nebo vyvolá `RuntimeError` v Pythonu. Než to budete považovat za selhání spuštění, prohlédněte si
nahlášené problémy.

Druhý příkaz volá poskytovatele a zapisuje soubory. Běžná orchestrace
může také aktualizovat jazykové tabulky README, migrovat starší jazykové složky a
odstraňovat osiřelé překlady. Zkontrolujte konečný rozdíl. `-y` odstraňuje interaktivní
výzvy; nerozšiřuje oprávnění uživatele.

Strukturovaný průběh používá `co-op.translation.event.v1`. Čtěte `type`, `stage_key`,
`language`, `current_path`, `completed`, a také `total` pokud jsou k dispozici. Počty se vztahují ke konkrétním fázím. Prohlédněte si chyby a závěrečnou kontrolu, nejen poslední událost.
Počty se vztahují ke konkrétním fázím. Prohlédněte si chyby a závěrečnou kontrolu, nejen poslední událost.
`--dry-run` nevytváří soubor událostí.

Pro vlastní rozvržení použijte veřejné API. Funguje bez závislosti na novějších
příznacích CLI pro výstupní adresář:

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

Vlastní rozvržení pečlivě zkontrolujte: pokud diagnostika považuje vygenerované překlady
za zdrojové soubory, zkontrolujte zjišťování souborů a jejich vyloučení, než budete interpretovat počet.
Nemažte překlady ani nepotlačujte celou kategorii varování, abyste kontrolou prošli.

U stávajícího MCP zavolejte `run_translation` se stejným nastavením a
`dry_run=true`. Chcete-li spustit již schválenou práci, nastavte `dry_run=false` a
`confirm_write=true`. Prohlédněte si `ok`, `error`, a také `events`. Poté použijte `run_review`
. Názvy nástrojů mohou mít jmenný prostor specifický pro hostitele.

## Markdown s pomocí agenta

Veřejné Python API a MCP používají stejný kontrakt prepare/finish. V Pythonu
uložte úlohu a přeložené části jako JSON v kódování UTF-8 mimo prohledávané zdroje, pokud
je potřeba sdílet stav mezi samostatnými příkazy. Neuchovávejte stav úlohy pouze v paměti
mezi procesy shellu.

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

`source_text` a `completed_translations` výše uvedené jsou zdrojové a skutečné
překlady dodané hostitelským agentem. Nejde o automatickou smyčku poskytovatele.
Pokud se změní cílové umístění relativních cest, zavolejte `rewrite_markdown_paths`
před uložením a zkontrolujte přepsané ukázky kódu:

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

V MCP odešlete úplný originál `job` a přeložené části do
`finish_markdown_agent_translation`, poté zapište vrácené `content`.

## Notebooky s pomocí agenta

Použijte `start_notebook_agent_translation(notebook, language_code, source_path)` a
`finish_notebook_agent_translation(job, translated_chunks)` místo toho. Přeložte
vrácené části buněk Markdown. Zachovejte ID buněk, kód, výstupy, počty spuštění a metadata notebooku. Pro změněné cesty použijte
Pro změněné cesty použijte `rewrite_notebook_paths` .
Výsledek finish uloží řetězec JSON do `result["notebook"]`; Markdown
používá `result["content"]`. Prohlédněte si `result["warnings"]`, analyzujte JSON notebooku
a porovnejte buňky, které nejsou Markdown, se zdrojem.

## Konfigurace a aktuální reference

Použijte stávající konfiguraci. Dávkové zpracování repozitáře vyžaduje přihlašovací údaje Azure OpenAI, OpenAI nebo
Anthropic; text v obrázcích navíc vyžaduje Azure AI Vision. Režim agenta hostitele
uvedený výše tyto přihlašovací údaje poskytovatele nepoužívá.

- [Konfigurace poskytovatele](https://azure.github.io/co-op-translator/configuration/)
- [Python API](https://azure.github.io/co-op-translator/api/)
- [Nastavení MCP a nástroje](https://azure.github.io/co-op-translator/mcp/)
- [Reference CLI](https://azure.github.io/co-op-translator/cli/)

Pokud se chování liší, podívejte se do nápovědy nainstalované verze a do těchto referencí.
# Munkafolyamat-parancsok

A parancsokat a projekt Python-környezetével és a forrásgyökérből futtassa,
hacsak nincs megadva explicit gyökérkönyvtár. Cserélje le a példában szereplő nyelveket a
felhasználó által választottakra.

## Adattár fordítása és szinkronizálása

Markdownhoz és notebookokhoz az alapértelmezett `translations/<lang>/` elrendezésben:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

Csak `-md` akkor használja, ha a notebookok nem tartoznak a hatókörbe. Tartalomtípus-jelző nélkül
a fordítás a képeket is tartalmazza, és Vision-konfigurációt igényel.
A felülvizsgálati CLI együtt ellenőrzi a Markdownot és a notebookokat; használja a `run_review` jelzőkkel
megadott típusokat, ha szűkebb körű felülvizsgálatra van szükség. A felülvizsgálat nem nulla kilépési
állapotot ad, vagy Pythonon keresztül `RuntimeError` kivételt dob, ha hibákat talál. Vizsgálja meg
a jelentett problémákat, mielőtt végrehajtási hibának tekintené őket.

A második parancs szolgáltatói hívásokat kezdeményez és fájlokat ír. A szokásos vezénylés
a README nyelvi táblázatait is frissítheti, áttelepítheti a régi nyelvi mappákat, és
megtisztíthatja az árva fordításokat. Vizsgálja meg a végső diffet. `-y` eltávolítja az interaktív
kérdéseket; nem bővíti a felhasználó engedélyét.

A strukturált előrehaladás a `co-op.translation.event.v1`. Olvassa be a `type`, `stage_key`,
`language`, `current_path`, `completed`elemet, valamint a `total` értéket, ha van. A darabszámok
szakaszonként értendők. Vizsgálja meg a hibákat és a végső felülvizsgálatot, ne csak az utolsó eseményt.
`--dry-run` nem ír eseményfájlt.

Egyéni elrendezésekhez használja a nyilvános API-t. Ez anélkül is működik, hogy újabb
CLI-kimeneti könyvtárjelzőktől függne:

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

Gondosan vizsgálja meg az egyéni elrendezéseket: ha egy diagnosztika a létrehozott fordításokat
forrásfájlként kezeli, a darabszám értelmezése előtt vizsgálja meg a fájlok felderítését és a kizárásokat.
Ne töröljön fordításokat, és ne nyomjon el egy teljes figyelmeztetési osztályt azért, hogy átmenjen a felülvizsgálaton.

Meglévő MCP esetén hívja meg a `run_translation` ugyanazokkal a beállításokkal, valamint a
`dry_run=true`. A már engedélyezett munka végrehajtásához állítsa be a `dry_run=false` és a
`confirm_write=true`. Vizsgálja meg a `ok`, `error`elemet, valamint a `events`értéket. Utána használja a `run_review`
parancsot. Az eszköznevek a gazdakörnyezettől függő névteret használhatnak.

## Markdown ügynöki segítséggel

A nyilvános Python API és az MCP ugyanazt az előkészítési//befejezési szerződést használja. Python esetén
mentse el a feladatot és a lefordított szövegrészeket UTF-8 JSON-ként a forrásvizsgálaton kívülre, ha
külön parancsoknak kell megosztaniuk az állapotot. Ne tartsa a feladat állapotát kizárólag memóriában
a shell-folyamatok között.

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

`source_text` és `completed_translations` fent a gazdaügynök által megadott forrás- és tényleges
fordítások. Ezek nem jelentenek automatikus szolgáltatói ciklust. Ha a célútvonal megváltoztatja a relatív útvonalakat, mentés előtt hívja meg a
függvényt, és vizsgálja meg az átírt kódpéldákat: `rewrite_markdown_paths`
Az MCP használatakor küldje el a teljes eredeti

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

és lefordított szövegrészeket a `job` függvénynek, majd írja ki a visszaadott
`finish_markdown_agent_translation`Ügynöki segítségű notebookok `content`.

## Használja a

és a `start_notebook_agent_translation(notebook, language_code, source_path)` helyett. Fordítsa le
`finish_notebook_agent_translation(job, translated_chunks)` a visszaadott Markdown-cellák szövegrészeit. Őrizze meg a cellaazonosítókat, a kódot, a kimeneteket, a végrehajtások
számát és a notebook metaadatait. Módosított útvonalakhoz használja a
függvényt. `rewrite_notebook_paths` A finish eredmény a JSON-karakterláncot a
mezőben tárolja; a Markdown `result["notebook"]`a
mezőt használja. Vizsgálja meg a `result["content"]`értéket, elemezze a notebook `result["warnings"]`JSON-ját, és hasonlítsa össze a nem Markdown-cellákat a forrással.
Konfiguráció és aktuális referencia

## Használja a meglévő konfigurációt. Az adattárkötegekhez Azure OpenAI-, OpenAI- vagy

Anthropic-hitelesítő adatok szükségesek; a képszöveghez ezenfelül Azure AI Vision is kell. A fent ismertetett gazda
ügynökmód nem használja ezeket a szolgáltatói hitelesítő adatokat.
Szolgáltatói konfiguráció

- [Python API](https://azure.github.io/co-op-translator/configuration/)
- [MCP beállítása és eszközei](https://azure.github.io/co-op-translator/api/)
- [CLI-referencia](https://azure.github.io/co-op-translator/mcp/)
- [Ha a viselkedés eltér, tekintse meg a telepített verzió súgóját és ezeket a referenciákat.](https://azure.github.io/co-op-translator/cli/)

Olvassa el a telepített verzió súgóját és ezeket a referenciákat, ha a viselkedés eltér.
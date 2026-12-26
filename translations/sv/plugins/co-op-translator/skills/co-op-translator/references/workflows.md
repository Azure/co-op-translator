# Arbetsflödeskommandon

Kör kommandon med projektets Python-miljö och från källroten,
om inte en uttrycklig rot anges. Ersätt exempelspråken med
användarens val.

## Översättning och synkronisering av arkiv

För Markdown och notebook-dokument i standard `translations/<lang>/` layout:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

Använd endast `-md` när notebook-dokument inte ingår. Utan en flagga för innehållstyp
omfattar översättningen bilder och kräver Vision-konfiguration.
Gransknings-CLI:t kontrollerar Markdown och notebook-dokument tillsammans; använd `run_review` med
uttryckliga typer när en mer avgränsad granskning behövs. Granskningen ger en utgångsstatus som inte är noll,
eller utlöser `RuntimeError` via Python, när den hittar fel. Granska
de rapporterade problemen innan du betraktar detta som ett körningsfel.

Det andra kommandot anropar leverantören och skriver filer. Vanlig orkestrering
kan också uppdatera språk­tabeller i README, migrera äldre språkmappar och
rensa föräldralösa översättningar. Granska den slutliga diffen. `-y` tar bort interaktiva
frågor; det utökar inte användarens behörighet.

Strukturerade förlopp använder `co-op.translation.event.v1`. Läs `type`, `stage_key`,
`language`, `current_path`, `completed`, och `total` om de finns. Antalen är
specifika för varje steg. Granska fel och den slutliga kontrollen, inte bara den senaste händelsen.
`--dry-run` skriver ingen händelsefil.

För anpassade layouter använder du det offentliga API:t. Detta fungerar utan att vara beroende av nyare
CLI-flaggor för utdatakataloger:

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

Granska anpassade layouter noga: om en diagnostik behandlar genererade översättningar
som källfiler bör du granska identifiering och undantag innan du tolkar antalet.
Ta inte bort översättningar och undertryck inte en hel varningsklass för att få granskningen att godkännas.

För befintlig MCP använder du `run_translation` med samma inställningar och
`dry_run=true`. Om du vill köra redan godkänt arbete anger du `dry_run=false` och
`confirm_write=true`. Granska `ok`, `error`, och `events`. Använd `run_review`
efteråt. Verktygsnamn kan ha ett värdsspecifikt namnområde.

## Agentstödd Markdown

Det offentliga Python-API:t och MCP använder samma prepare/finish-kontrakt. Med Python
sparar du jobbet och de översatta textdelarna som UTF-8-JSON utanför källsökningen om
separata kommandon behöver dela tillstånd. Behåll inte jobbtillstånd enbart i minnet
mellan skalsessioner.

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

`source_text` och `completed_translations` ovan är källan och de faktiska
översättningarna som värdagenten tillhandahåller. De utgör ingen automatisk leverantörs
loop. Om målet ändrar relativa sökvägar anropar du `rewrite_markdown_paths`
innan du sparar och granskar de omskrivna kodexemplen:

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

Med MCP skickar du hela originalet `job` och de översatta textdelarna till
`finish_markdown_agent_translation`, och skriver sedan det returnerade `content`.

## Agentstödda notebook-dokument

Använd `start_notebook_agent_translation(notebook, language_code, source_path)` och
`finish_notebook_agent_translation(job, translated_chunks)` i stället. Översätt
de returnerade textdelarna från Markdown-cellerna. Bevara cell-ID:n, kod, utdata, antal körningar
och metadata för notebook-dokumentet. Använd `rewrite_notebook_paths` för ändrade sökvägar.
Resultatet från finish lagrar JSON-strängen i `result["notebook"]`; Markdown
använder `result["content"]`. Granska `result["warnings"]`, tolka notebook-dokumentets
JSON och jämför celler som inte är Markdown med källan.

## Konfiguration och aktuell referens

Använd befintlig konfiguration. Arkivkörningar kräver autentiseringsuppgifter för Azure OpenAI, OpenAI eller
Anthropic; text i bilder kräver dessutom Azure AI Vision. Värdagentläget
ovan använder inte dessa autentiseringsuppgifter för leverantörer.

- [Konfiguration av leverantörer](https://azure.github.io/co-op-translator/configuration/)
- [Python-API](https://azure.github.io/co-op-translator/api/)
- [MCP-installation och verktyg](https://azure.github.io/co-op-translator/mcp/)
- [CLI-referens](https://azure.github.io/co-op-translator/cli/)

Se hjälpen för den installerade versionen och dessa referenser om beteendet skiljer sig.
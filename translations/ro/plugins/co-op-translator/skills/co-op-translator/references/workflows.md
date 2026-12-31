# Comenzi pentru fluxul de lucru

Rulați comenzile cu mediul Python al proiectului și din rădăcina sursei,
cu excepția cazului în care este specificată explicit o altă rădăcină. Înlocuiți limbile din exemplu cu
selecția utilizatorului.

## Traducerea și sincronizarea depozitului

Pentru Markdown și notebookuri în aspectul `translations/<lang>/` layout:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

Utilizați doar `-md` când notebookurile nu sunt incluse în domeniul de lucru. Fără un indicator de tip de conținut,
traducerea include imagini și necesită configurarea Vision.
CLI-ul de revizuire verifică împreună fișierele Markdown și notebookurile; utilizați `run_review` cu
tipuri explicite atunci când este necesară o revizuire mai restrânsă. Revizuirea raportează un cod de ieșire diferit de zero
sau generează `RuntimeError` prin Python, când găsește erori. Examinați
problemele raportate înainte de a considera acest lucru un eșec al execuției.

A doua comandă apelează furnizorul și scrie fișiere. Orchestrarea normală
poate, de asemenea, să actualizeze tabelele de limbi din README, să migreze directoarele vechi de limbi și
să curețe traducerile orfane. Examinați diferențele finale. `-y` elimină solicitările interactive;
nu extinde autorizarea utilizatorului.

Progresul structurat folosește `co-op.translation.event.v1`. Citiți `type`, `stage_key`,
`language`, `current_path`, `completed`, și `total` atunci când sunt prezente. Numărătorile sunt
specifice etapei. Examinați erorile și revizuirea finală, nu doar ultimul eveniment.
`--dry-run` nu scrie un fișier de evenimente.

Pentru layouturi personalizate, utilizați API-ul public. Acest lucru funcționează fără a depinde de opțiunile CLI mai noi pentru directoarele de ieșire:
Revizuiți cu atenție layouturile personalizate: dacă un diagnostic tratează traducerile generate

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

ca fișiere sursă, verificați descoperirea și excluderile înainte de a interpreta numărul.
Nu ștergeți traduceri și nu suprimați o întreagă categorie de avertismente pentru a trece revizuirea.
Pentru MCP existent, apelați

cu aceleași setări și `run_translation` . Pentru a executa lucrări deja autorizate, setați
`dry_run=true`și `dry_run=false` . Examinați
`confirm_write=true`, și `ok`, `error`. Utilizați `events`ulterior. Numele instrumentelor pot avea un spațiu de nume specific gazdei. `run_review`
Markdown asistat de agent

## API-ul public Python și MCP folosesc același contract prepare

finish. Cu Python,/salvați jobul și fragmentele traduse ca JSON UTF-8 în afara scanării sursei dacă
comenzile separate trebuie să partajeze starea. Nu păstrați starea jobului doar în memorie
între procesele shell.
și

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

`source_text` de mai sus sunt sursa și traducerile efective `completed_translations` furnizate de agentul gazdă. Ele nu reprezintă o buclă automată
a furnizorului. Dacă destinația modifică căile relative, apelați
înainte de salvare și examinați exemplele de cod rescrise: `rewrite_markdown_paths`
Cu MCP, trimiteți originalul complet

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

și fragmentele traduse către `job` , apoi scrieți rezultatul returnat
`finish_markdown_agent_translation`Notebookuri asistate de agent `content`.

## Utilizați

și `start_notebook_agent_translation(notebook, language_code, source_path)` în schimb. Traduceți
`finish_notebook_agent_translation(job, translated_chunks)` fragmentele de celule Markdown returnate. Păstrați ID-urile celulelor, codul, rezultatele, numărul
de execuții și metadatele notebookului. Utilizați
pentru căile modificate. `rewrite_notebook_paths` Rezultatul finish stochează șirul JSON în
; Markdown `result["notebook"]`folosește
. Examinați `result["content"]`, analizați JSON-ul notebookului `result["warnings"]`și comparați celulele non-Markdown cu sursa.
Configurare și referință actuală

## Utilizați configurația existentă. Loturile pentru depozit necesită acreditări Azure OpenAI, OpenAI sau

Anthropic; textul din imagini necesită, în plus, Azure AI Vision. Modul agent gazdă
de mai sus nu utilizează acele acreditări de furnizor.
Configurarea furnizorului

- [API Python](https://azure.github.io/co-op-translator/configuration/)
- [Configurarea MCP și instrumentele](https://azure.github.io/co-op-translator/api/)
- [Referință CLI](https://azure.github.io/co-op-translator/mcp/)
- [Consultați ajutorul versiunii instalate și aceste referințe atunci când comportamentul diferă.](https://azure.github.io/co-op-translator/cli/)

Consultați ajutorul versiunii instalate și aceste referințe atunci când comportamentul diferă.
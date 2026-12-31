# Mga command sa workflow

Patakbuhin ang mga command gamit ang Python environment ng proyekto at mula sa root ng source,
maliban kung tahasang tinukoy ang isang root. Palitan ang mga halimbawang wika ng
pinili ng user.

## Pagsasalin at pag-synchronize ng repository

Para sa Markdown at mga notebook sa default `translations/<lang>/` layout:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

Gamitin lamang `-md` kapag hindi saklaw ang mga notebook. Kung walang flag ng uri ng nilalaman,
kasama sa pagsasalin ang mga larawan at kailangan ang configuration ng Vision.
Sinusuri ng review CLI ang Markdown at mga notebook nang magkasama; gamitin ang `run_review` kasama ang
mga tahasang uri kapag kailangan ng mas makitid na pagsusuri. Nag-uulat ang review ng nonzero na exit
status, o nagtataas ng `RuntimeError` sa pamamagitan ng Python kapag may makita itong mga error. Suriin
ang mga iniulat na isyu bago ituring itong pagkabigo sa execution.

Gumagawa ng mga tawag sa provider at nagsusulat ng mga file ang ikalawang command. Maaari ring i-update ng karaniwang orchestration
ang mga talahanayan ng wika sa README, ilipat ang mga legacy na folder ng wika, at
linisin ang mga naulilang pagsasalin. Suriin ang huling diff. `-y` ay nag-aalis ng mga interactive
prompt; hindi nito pinalalawak ang awtorisasyon ng user.

Gumagamit ang structured progress ng `co-op.translation.event.v1`. Basahin ang `type`, `stage_key`,
`language`, `current_path`, `completed`, at `total` kung mayroon. Tukoy sa bawat yugto ang mga bilang. Suriin ang mga error at ang huling review, hindi lang ang pinakahuling event.
Tukoy sa bawat yugto ang mga bilang. Suriin ang mga error at ang huling review, hindi lang ang pinakahuling event.
`--dry-run` hindi nagsusulat ng event file.

Para sa mga custom na layout, gamitin ang pampublikong API. Gumagana ito nang hindi umaasa sa mas bagong
mga flag ng output-directory ng CLI:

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

Maingat na suriin ang mga custom na layout: kung itinuturing ng diagnostic na mga source file ang mga nabuong pagsasalin,
suriin ang discovery at mga exclusion bago bigyang-kahulugan ang bilang.
Huwag magtanggal ng mga pagsasalin o supilin ang buong klase ng babala para pumasa ang review.

Para sa kasalukuyang MCP, tawagan ang `run_translation` na may parehong mga setting at
`dry_run=true`. Para isagawa ang gawaing awtorisado na, itakda ang `dry_run=false` at
`confirm_write=true`. Suriin ang `ok`, `error`, at `events`. Gamitin ang `run_review`
pagkatapos. Maaaring may namespace na partikular sa host ang mga pangalan ng tool.

## Markdown na tinutulungan ng agent

Gumagamit ang pampublikong Python API at MCP ng iisang prepare/finish contract. Sa Python,
i-save ang job at mga isinaling chunk bilang UTF-8 JSON sa labas ng source scan kung
kailangang magbahagi ng estado ang magkakahiwalay na command. Huwag itago ang estado ng job sa memorya lamang
sa pagitan ng mga proseso ng shell.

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

`source_text` at `completed_translations` sa itaas ay ang source at aktuwal na
mga pagsasaling ibinigay ng host agent. Hindi ito awtomatikong loop ng provider.
Kung binabago ng destination ang mga relative path, tawagan ang `rewrite_markdown_paths`
bago mag-save at suriin ang muling isinulat na mga halimbawa ng code:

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

Sa MCP, ipadala ang kumpletong orihinal na `job` at mga isinaling chunk sa
`finish_markdown_agent_translation`, pagkatapos ay isulat ang ibinalik na `content`.

## Mga notebook na tinutulungan ng agent

Gamitin ang `start_notebook_agent_translation(notebook, language_code, source_path)` at
`finish_notebook_agent_translation(job, translated_chunks)` sa halip. Isalin ang
mga ibinalik na chunk ng Markdown-cell. Panatilihin ang mga cell ID, code, output, bilang ng execution,
at metadata ng notebook. Gamitin ang `rewrite_notebook_paths` para sa binagong mga path.
Iniimbak ng resulta ng finish ang JSON string sa `result["notebook"]`; gumagamit ang Markdown ng
. Suriin ang `result["content"]`, i-parse ang JSON ng notebook, `result["warnings"]`at ihambing ang mga cell na hindi Markdown sa source.
at ihambing ang mga cell na hindi Markdown sa source.

## Configuration at kasalukuyang sanggunian

Gamitin ang umiiral na configuration. Kailangan ng mga batch ng repository ang mga credential ng Azure OpenAI, OpenAI, o
Anthropic; kailangan din ng Azure AI Vision para sa text sa mga larawan. Hindi ginagamit ng mode ng host
agent sa itaas ang mga credential ng provider na iyon.

- [Configuration ng provider](https://azure.github.io/co-op-translator/configuration/)
- [Python API](https://azure.github.io/co-op-translator/api/)
- [Setup at mga tool ng MCP](https://azure.github.io/co-op-translator/mcp/)
- [Sanggunian ng CLI](https://azure.github.io/co-op-translator/cli/)

Sumangguni sa tulong ng naka-install na bersyon at sa mga sangguniang ito kapag nagkakaiba ang gawi.
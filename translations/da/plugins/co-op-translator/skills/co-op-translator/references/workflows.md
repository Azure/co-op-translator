# Arbejdsgangskommandoer

Kør kommandoer med projektets Python-miljø og fra kilderoden,
medmindre der angives en eksplicit rod. Erstat eksempelsprogene med
brugerens valg.

## Oversættelse og synkronisering af repository

For Markdown og notebooks i standard `translations/<lang>/` layout:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

Brug kun `-md` når notebooks er uden for omfanget. Uden et flag for indholdstype
omfatter oversættelsen billeder og kræver Vision-konfiguration.
Review-CLI'en kontrollerer Markdown og notebooks samlet; brug `run_review` med
eksplicitte typer, når der er behov for en mere afgrænset gennemgang. Gennemgangen giver en afslutningsstatus, der ikke er nul,
eller udløser `RuntimeError` via Python, når den finder fejl. Undersøg
de rapporterede problemer, før du betragter dette som en kørselsfejl.

Den anden kommando foretager kald til udbyderen og skriver filer. Normal orkestrering
kan også opdatere sprogtabeller i README, migrere ældre sprogmappestrukturer og
rydde op i forældreløse oversættelser. Gennemgå den endelige diff. `-y` fjerner interaktive
prompter; det udvider ikke brugerens autorisation.

Struktureret status bruger `co-op.translation.event.v1`. Læs `type`, `stage_key`,
`language`, `current_path`, `completed`, og `total` når de findes. Antallene er
specifikke for hvert trin. Undersøg fejlene og den endelige gennemgang, ikke kun den seneste hændelse.
`--dry-run` skriver ikke en hændelsesfil.

Brug det offentlige API til brugerdefinerede layouts. Det fungerer uden at være afhængigt af nyere
CLI-flag for outputmapper:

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

Gennemgå brugerdefinerede layouts omhyggeligt: Hvis en diagnosticering behandler genererede oversættelser
som kildefiler, skal du undersøge registreringen og udelukkelserne, før du fortolker antallet.
Slet ikke oversættelser, og undertryk ikke en hel advarselsklasse for at få gennemgangen til at bestå.

For eksisterende MCP skal du kalde `run_translation` med de samme indstillinger og
`dry_run=true`for at udføre allerede autoriseret arbejde skal du angive `dry_run=false` og
`confirm_write=true`Undersøg `ok`, `error`, og `events`. Brug `run_review`
bagefter. Værktøjsnavne kan have et værtspecifikt navnerum.

## Agentassisteret Markdown

Det offentlige Python-API og MCP bruger samme forberedelses-/og afslutningskontrakt. Med Python skal du
gemme jobbet og de oversatte tekststykker som UTF-8-JSON uden for kildescanningen, hvis
separate kommandoer skal dele tilstand. Gem ikke jobtilstanden kun i hukommelsen
på tværs af shell-processer.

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

`source_text` og `completed_translations` ovenfor er kilden og de faktiske
oversættelser, som værtsagenten har leveret. De udgør ikke en automatisk løkke for
udbyderen. Hvis destinationsstien ændrer relative stier, skal du kalde `rewrite_markdown_paths`
før du gemmer, og undersøge de omskrevne kodeeksempler:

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

Med MCP skal du sende hele originalen `job` og de oversatte tekststykker til
`finish_markdown_agent_translation`og derefter skrive det returnerede `content`.

## Agentassisterede notebooks

Brug `start_notebook_agent_translation(notebook, language_code, source_path)` og
`finish_notebook_agent_translation(job, translated_chunks)` i stedet. Oversæt
de returnerede tekststykker fra Markdown-celler. Bevar celle-id'er, kode, output, antal kørsler
og notebookens metadata. Brug `rewrite_notebook_paths` til ændrede stier.
Afslutningsresultatet gemmer JSON-strengen i `result["notebook"]`; Markdown
bruger `result["content"]`. Undersøg `result["warnings"]`, fortolk notebookens
JSON, og sammenlign celler, der ikke er Markdown, med kilden.

## Konfiguration og aktuel reference

Brug den eksisterende konfiguration. Repository-batchjob kræver legitimationsoplysninger til Azure OpenAI, OpenAI eller
Anthropic; tekst i billeder kræver desuden Azure AI Vision. Værts
agenttilstanden ovenfor bruger ikke disse legitimationsoplysninger til udbydere.

- [Konfiguration af udbydere](https://azure.github.io/co-op-translator/configuration/)
- [Python-API](https://azure.github.io/co-op-translator/api/)
- [MCP-opsætning og værktøjer](https://azure.github.io/co-op-translator/mcp/)
- [CLI-reference](https://azure.github.io/co-op-translator/cli/)

Se hjælpen for den installerede version og disse referencer, hvis adfærden afviger.
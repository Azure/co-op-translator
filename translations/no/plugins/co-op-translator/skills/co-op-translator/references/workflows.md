# Arbeidsflytkommandoer

Kjør kommandoer med prosjektets Python-miljø og fra kilderoten,
med mindre en eksplisitt rotmappe er angitt. Erstatt eksempelspråkene med
brukerens valg.

## Oversettelse og synkronisering av depot

For Markdown og notatbøker i standard `translations/<lang>/` oppsett:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

Bruk bare `-md` når notatbøker er utenfor omfanget. Uten et flagg for innholdstype inkluderer
oversettelsen bilder og krever Vision-konfigurasjon.
Gjennomgangs-CLI-et sjekker Markdown og notatbøker samlet; bruk `run_review` med
eksplisitte typer når en smalere gjennomgang er nødvendig. Gjennomgangen gir en
avslutningsstatus som ikke er null, eller utløser `RuntimeError` via Python når den finner feil. Undersøk
de rapporterte problemene før du behandler dette som en kjøringsfeil.

Den andre kommandoen foretar kall til leverandøren og skriver filer. Vanlig orkestrering
kan også oppdatere språktabeller i README, migrere eldre språkmapper og
rydde opp foreldreløse oversettelser. Undersøk den endelige diffen. `-y` fjerner interaktive
spørsmål; det utvider ikke brukerens autorisasjon.

Strukturert fremdrift bruker `co-op.translation.event.v1`. Les `type`, `stage_key`,
`language`, `current_path`, `completed`, og `total` når de finnes. Antall er
spesifikke for hvert trinn. Undersøk feilene og den endelige gjennomgangen, ikke bare den siste hendelsen.
`--dry-run` skriver ikke en hendelsesfil.

Bruk det offentlige API-et for egendefinerte oppsett. Dette fungerer uten å være avhengig av nyere
CLI-flagg for utdata:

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

Gå nøye gjennom egendefinerte oppsett: Hvis en diagnose behandler genererte oversettelser
som kildefiler, må du undersøke oppdagelse og utelukkelser før du tolker antallet.
Ikke slett oversettelser eller undertrykk en hel advarselsklasse for å få gjennomgangen til å bestå.

For eksisterende MCP, kall `run_translation` med de samme innstillingene og
`dry_run=true`. For å utføre allerede autorisert arbeid, angi `dry_run=false` og
`confirm_write=true`. Undersøk `ok`, `error`, og `events`. Bruk `run_review`
etterpå. Verktøynavn kan ha et vertsspesifikt navneområde.

## Agentassistert Markdown

Det offentlige Python-API-et og MCP bruker samme forberedelses-/fullføringskontrakt. Med Python,
lagrer du jobben og de oversatte delene som UTF-8 JSON utenfor kildeskanningen hvis
separate kommandoer må dele tilstand. Ikke oppbevar jobbtilstanden bare i minnet
mellom skallprosesser.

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

`source_text` og `completed_translations` ovenfor er kilden og de faktiske oversettelsene som leveres av vertsagenten. De utgjør ikke en automatisk leverandørløkke.
Hvis målet endrer relative baner, kall
før lagring, og undersøk de omskrevne kodeeksemplene: `rewrite_markdown_paths`
Med MCP sender du hele originalen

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

og de oversatte delene til `job` , og skriver deretter de returnerte
`finish_markdown_agent_translation`Agentassisterte notatbøker `content`.

## Bruk

og `start_notebook_agent_translation(notebook, language_code, source_path)` i stedet. Oversett
`finish_notebook_agent_translation(job, translated_chunks)` de returnerte Markdown-celledelene. Bevar celle-ID-er, kode, utdata, kjøringsantall og metadata for notatboken. Bruk
for endrede baner.
Resultatet fra finish lagrer JSON-strengen i `rewrite_notebook_paths` ; Markdown
bruker `result["notebook"]`. Undersøk
, analyser JSON-en for notatboken `result["content"]`og sammenlign celler som ikke er Markdown, med kilden. `result["warnings"]`Konfigurasjon og gjeldende referanse
Bruk eksisterende konfigurasjon. Depotbatcher krever Azure OpenAI-, OpenAI- eller

## Anthropic-legitimasjon; tekst i bilder krever i tillegg Azure AI Vision. Vertsagentmodusen

ovenfor bruker ikke denne leverandørlegitimasjonen.
Konfigurasjon av leverandører
Python-API

- [MCP-oppsett og verktøy](https://azure.github.io/co-op-translator/configuration/)
- [CLI-referanse](https://azure.github.io/co-op-translator/api/)
- [Se hjelpen for den installerte versjonen og disse referansene hvis virkemåten avviker.](https://azure.github.io/co-op-translator/mcp/)
- [Se hjelpen for den installerte versjonen og disse referansene hvis virkemåten avviker.](https://azure.github.io/co-op-translator/cli/)

Se hjelpen for den installerte versjonen og disse referansene hvis virkemåten avviker.
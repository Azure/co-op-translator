# Töövoo käsud

Käivita käsud projekti Pythoni keskkonnas ja lähtekataloogist,
välja arvatud juhul, kui juurkataloog on sõnaselgelt määratud. Asenda näitekeeled
kasutaja valikuga.

## Hoidla tõlkimine ja sünkroonimine

Markdowni ja märkmike puhul vaikimisi kasutatavas `translations/<lang>/` paigutuses:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

Kasuta üksnes `-md` siis, kui märkmikud ei kuulu töö ulatusse. Ilma sisutüübi liputa
hõlmab tõlge ka pilte ja nõuab Visioni seadistamist.
Ülevaatuse CLI kontrollib Markdowni ja märkmikke koos; kasuta `run_review` koos
selgesõnaliste tüüpidega, kui on vaja kitsamat ülevaatust. Vigade leidmisel tagastab ülevaatus nullist erineva väljumis-
oleku või tõstatab `RuntimeError` Pythoni kaudu. Vaata
teatatud probleemid üle, enne kui käsitled seda käivitustõrkena.

Teine käsk teeb teenusepakkuja päringuid ja kirjutab faile. Tavaline orkestreerimine
võib samuti uuendada README keele tabeleid, migreerida pärandkeelte kaustu ning
eemaldada orvuks jäänud tõlked. Vaata lõplikku diffi. `-y` eemaldab interaktiivsed
viibad; see ei laienda kasutajale antud volitusi.

Struktureeritud edenemine kasutab `co-op.translation.event.v1`. Loe `type`, `stage_key`,
`language`, `current_path`, `completed`ja `total` kui need on olemas. Loendused on
etapipõhised. Kontrolli vigu ja lõplikku ülevaatust, mitte ainult viimast sündmust.
`--dry-run` ei kirjuta sündmuste faili.

Kohandatud paigutuste korral kasuta avalikku API-t. See toimib ilma uuematele
CLI väljundkataloogi lippudele tuginemata:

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

Vaata kohandatud paigutused hoolikalt üle: kui diagnostika käsitleb loodud tõlkeid
lähtefailidena, kontrolli enne loenduse tõlgendamist failide leidmist ja välistusi.
Ära kustuta tõlkeid ega vaigista ülevaatuse läbimiseks tervet hoiatuste klassi.

Olemasoleva MCP puhul kutsu `run_translation` samade seadetega ja
`dry_run=true`. Juba volitatud töö käivitamiseks määra `dry_run=false` ja
`confirm_write=true`. Vaata üle `ok`, `error`ja `events`. Kasuta `run_review`
pärast seda. Tööriistade nimedel võib hostis olla konkreetne nimeruum.

## Agendiga abistatud Markdown

ettevalmistamise/lõpetamise lepingut. Pythoni puhul,
salvesta töö ja tõlgitud tükid UTF-8 JSON-ina lähtefailide skannimisalast väljapoole, kui
eri käsud peavad olekut jagama. Ära hoia töö olekut ainult mälus
shelli protsesside vahel.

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

`source_text` ja `completed_translations` ülal on hosti agendi edastatud allikas ja tegelikud
tõlked. Need ei ole automaatne teenusepakkuja
tsükkel. Kui sihtkoht muudab suhtelisi teid, kutsu `rewrite_markdown_paths`
enne salvestamist ja vaata ümberkirjutatud koodinäited üle:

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

MCP-ga saada täielik algne `job` ja tõlgitud tükid aadressile
`finish_markdown_agent_translation`, seejärel kirjuta tagastatud `content`.

## Agendiga abistatud märkmikud

Kasuta `start_notebook_agent_translation(notebook, language_code, source_path)` ja
`finish_notebook_agent_translation(job, translated_chunks)` selle asemel. Tõlgi
tagastatud Markdowni lahtrite tükid. Säilita lahtrite ID-d, kood, väljundid, käivituste
arvud ja märkmiku metaandmed. Kasuta `rewrite_notebook_paths` muudetud teede korral.
Lõpetamise tulemus salvestab JSON-stringi väljale `result["notebook"]`; Markdown kasutab
. Vaata üle `result["content"]`, parsige märkmiku `result["warnings"]`JSON ja võrdle mitte-Markdowni lahtreid lähtega.
Hosti agendirežiim ülal ei kasuta neid teenusepakkuja mandaate.

## Konfiguratsioon ja kehtiv viide

Kasuta olemasolevat konfiguratsiooni. Hoidla partiitöötlus vajab Azure OpenAI, OpenAI või
Anthropicu mandaate; piltidel oleva teksti jaoks on lisaks vaja Azure AI Visionit. Hosti
agendirežiim ülal ei kasuta neid teenusepakkuja mandaate.

- [Teenusepakkuja konfiguratsioon](https://azure.github.io/co-op-translator/configuration/)
- [Pythoni API](https://azure.github.io/co-op-translator/api/)
- [MCP seadistamine ja tööriistad](https://azure.github.io/co-op-translator/mcp/)
- [CLI viide](https://azure.github.io/co-op-translator/cli/)

Kui käitumine erineb, tutvu installitud versiooni abiinfo ja nende viidetega.
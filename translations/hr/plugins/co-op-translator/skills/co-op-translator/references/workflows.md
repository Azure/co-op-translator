# Naredbe tijeka rada

Pokrećite naredbe s Python okruženjem projekta i iz korijena izvornog koda,
osim ako nije izričito naveden korijenski direktorij. Zamijenite ogledne jezike odabranima
korisnika.

## Prevođenje i sinkronizacija repozitorija

Za Markdown i bilježnice u zadanom `translations/<lang>/` rasporedu:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

Koristite samo `-md` kada bilježnice nisu obuhvaćene. Bez zastavice vrste sadržaja,
prijevod uključuje slike i zahtijeva konfiguraciju Vision.
CLI za pregled provjerava Markdown i bilježnice zajedno; koristite `run_review` s
izričitim vrstama kada je potreban uži pregled. Pregled prijavljuje izlazni status različit od nule
ili podiže `RuntimeError` putem Pythona kada pronađe pogreške. Pregledajte
prijavljene probleme prije nego što to proglasite neuspjehom izvršavanja.

Druga naredba poziva pružatelja usluge i zapisuje datoteke. Uobičajena orkestracija
može ažurirati i jezične tablice u README-u, migrirati naslijeđene jezične mape te
očistiti napuštene prijevode. Pregledajte konačni diff. `-y` uklanja interaktivne
upite; ne proširuje korisnikovo ovlaštenje.

Strukturirani tijek napretka koristi `co-op.translation.event.v1`. Pročitajte `type`, `stage_key`,
`language`, `current_path`, `completed`, i `total` kada su prisutni. Brojke su
specifične za fazu. Pregledajte pogreške i završnu provjeru, a ne samo posljednji događaj.
`--dry-run` ne zapisuje datoteku događaja.

Za prilagođene rasporede koristite javni API. Ovo funkcionira bez oslanjanja na novije
CLI zastavice izlaznog direktorija:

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

Pažljivo pregledajte prilagođene rasporede: ako dijagnostika tretira generirane prijevode
kao izvorne datoteke, prije tumačenja broja pregledajte otkrivanje i izuzeća.
Nemojte brisati prijevode ni potiskivati cijelu kategoriju upozorenja kako bi pregled prošao.

Za postojeći MCP pozovite `run_translation` s istim postavkama i
`dry_run=true`. Za izvršavanje već odobrenog zadatka postavite `dry_run=false` i
`confirm_write=true`. Pregledajte `ok`, `error`, i `events`. Koristite `run_review`
nakon toga. Nazivi alata mogu imati prostor imena specifičan za okruženje glavnog računala.

## Markdown uz pomoć agenta

Javni Python API i MCP koriste isti ugovor za pripremu/i dovršetak. U Pythonu
spremite zadatak i prevedene dijelove kao JSON kodiran UTF-8 izvan direktorija koji se pretražuje po izvornim datotekama ako
zasebne naredbe trebaju dijeliti stanje. Nemojte zadržavati stanje zadatka samo u memoriji
između procesa ljuske.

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

`source_text` i `completed_translations` iznad predstavljaju izvorni tekst i stvarne
prijevode koje je dostavio agent glavnog računala. To nije automatska petlja pozivanja pružatelja usluge.
Ako odredište mijenja relativne putanje, pozovite `rewrite_markdown_paths`
prije spremanja i pregledajte prepisane primjere koda:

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

U MCP-u pošaljite cijeli izvorni tekst `job` i prevedene dijelove u
`finish_markdown_agent_translation`, a zatim zapišite vraćeni `content`.

## Bilježnice uz pomoć agenta

Umjesto toga upotrijebite `start_notebook_agent_translation(notebook, language_code, source_path)` i
`finish_notebook_agent_translation(job, translated_chunks)` . Prevedite
vraćene dijelove Markdown ćelija. Sačuvajte ID-jeve ćelija, kod, izlaze, broj izvršavanja
i metapodatke bilježnice. Za promijenjene putanje upotrijebite `rewrite_notebook_paths` .
Rezultat dovršetka pohranjuje JSON niz u `result["notebook"]`; Markdown
koristi `result["content"]`. Pregledajte `result["warnings"]`, raščlanite JSON
bilježnice i usporedite ćelije koje nisu u Markdownu s izvornikom.

## Konfiguracija i aktualna dokumentacija

Koristite postojeću konfiguraciju. Za skupna prevođenja repozitorija potrebne su vjerodajnice za Azure OpenAI, OpenAI ili
Anthropic; za tekst na slikama potreban je i Azure AI Vision. Način rada agenta glavnog računala
opisan iznad ne koristi te vjerodajnice pružatelja usluge.

- [Konfiguracija pružatelja usluge](https://azure.github.io/co-op-translator/configuration/)
- [Python API](https://azure.github.io/co-op-translator/api/)
- [Postavljanje i alati MCP-a](https://azure.github.io/co-op-translator/mcp/)
- [Referenca CLI-ja](https://azure.github.io/co-op-translator/cli/)

Ako se ponašanje razlikuje, provjerite pomoć instalirane verzije i ove reference.
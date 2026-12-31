# Odaberite tijek rada

Co-op Translator može se koristiti na tri načina: putem CLI-ja, Python API-ja i MCP poslužitelja. Dijele iste mogućnosti prevođenja, ali svaki odgovara drukčijem tijeku rada.

Ovu stranicu koristite kada odlučujete odakle početi.

**Ako ručno uređujete prijevode:** zadani tijekovi rada CLI-ja i Actionsa ponovno prevode cijele izmijenjene izvorne datoteke, pa se vaše formulacije u tim datotekama mogu prebrisati. Pregledajte razlike prije prihvaćanja ažuriranja. Za očuvanje prihvaćenih izmjena na razini Markdown blokova koristite neobavezni [pružatelj stanja prijevoda Python API-ja](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Brza odluka

| Ako želite... | Upotrijebite | Započnite ovdje |
| --- | --- | --- |
| Prevesti ili pregledati repozitorij putem terminala | CLI | [Referenca za CLI](cli.md) |
| Dodati prijevod Python skripti, servisu, bilježnici ili CI zadatku | Python API | [Python API](api.md) |
| Omogućiti AI agentu prevođenje ili sinkronizaciju dokumentacije repozitorija | Vještina agenta | [Tijek rada AI agenta](agents.md) |
| Omogućiti uređivaču ili klijentu kompatibilnom s MCP-om pozivanje alata za prevođenje | MCP poslužitelj | [MCP poslužitelj](mcp.md) |
| Prevesti jedan Markdown dokument, bilježnicu ili sliku koju je vaša aplikacija već učitala | Python API ili MCP poslužitelj | [Python API](api.md) ili [MCP poslužitelj](mcp.md) |
| Prevesti cijeli repozitorij sa standardnim izlaznim mapama i metapodacima | CLI ili `run_translation` | [Referenca za CLI](cli.md) ili [Python API](api.md) |

## Koristite CLI kada

Odaberite CLI kada osoba ili CI zadatak iz ljuske pokreće prevođenje repozitorija.

CLI je najizravniji put kada želite da Co-op Translator pronađe projektne datoteke, izradi prevedene izlaze, sačuva strukturu projekta, ažurira metapodatke i pokrene naredbe za pregled.

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

Ovaj primjer prevodi Markdown i bilježnice. Dodajte `-img` tek nakon konfiguriranja [pružatelja usluga za slike](configuration.md#azure-ai-vision). Za prvo pokretanje samo s Markdownom slijedite [Vaš prvi prijevod](first-translation.md).

Prikladno je ako:

- Prevodi se repozitorij putem terminala.
- Želite ponovljivu naredbu za CI ili tijekove rada izdanja.
- Želite ugrađeno otkrivanje projekata, izlazne putanje, metapodatke, čišćenje i pregled.
- Više vam odgovara sučelje naredbenog retka nego pisanje Python koda.

## Koristite Python API kada

Odaberite Python API kada želite da vaš vlastiti kod upravlja tijekom rada.

API je koristan za aplikacije, skripte za automatizaciju, bilježnice, servise i prilagođene cjevovode. Omogućuje pozivanje API-ja niske razine za prevođenje sadržaja pojedinačnih datoteka ili pokretanje iste orkestracije na razini repozitorija koju koristi CLI.

Prevedite jedan Markdown dokument i odaberite gdje ćete ga spremiti:

```python
import asyncio
from pathlib import Path

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


async def main() -> None:
    source_path = Path("docs/guide.md")
    target_path = Path("translations/ko/docs/guide.md")

    translated = await translate_markdown_content(
        source_path.read_text(encoding="utf-8"),
        "ko",
        {"source_path": source_path},
    )

    rewritten = rewrite_markdown_paths(
        translated,
        source_path=source_path,
        target_path=target_path,
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

Pokrenite prevođenje repozitorija iz Pythona:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    notebook=True,
    images=False,
    dry_run=True,
)
```

Prikladno je ako:

- Vaša aplikacija već čita datoteke, međuspremnike, bilježnice ili bajtove slika.
- Potrebne su vam prilagođene validacije, pohrana, zapisivanje u dnevnik, ponovni pokušaji ili tijekovi odobravanja.
- Želite prevesti jedan dokument, bilježnicu ili sliku bez obrade cijelog repozitorija.
- Želite prevesti repozitorij, ali putem automatizacije u Pythonu, a ne naredbe ljuske.

## Koristite MCP poslužitelj kada

Odaberite MCP poslužitelj kada agent, uređivač ili klijent kompatibilan s MCP-om treba pozivati alate Co-op Translatora.

U uobičajenom lokalnom postavljanju korisnik ne mora ručno održavati poslužitelj pokrenutim. MCP klijent pokreće `co-op-translator-mcp` putem `stdio` kada su mu potrebni alati.

Primjeri zahtjeva korisnika koje bi agent mogao obraditi:

- „Prevedi ovu Markdown datoteku na korejski i sačuvaj ispravnost poveznica.”
- „Prevedi ovu Markdown datoteku na korejski tijekom rada MCP-a uz pomoć agenta, koristeći vlastiti model za prevedene dijelove.”
- „Prevedi ovu bilježnicu na korejski, sačuvaj ćelije koda i upotrijebi Co-op Translator MCP za rekonstrukciju bilježnice.”
- „Prevedi tekst na ovoj slici na japanski i spremi rezultat.”
- „Pokreni probno prevođenje repozitorija na španjolski i reci mi što bi se promijenilo.”
- „Provjeri jesu li rezultati korejskog prijevoda ažurni.”

Za Markdown i bilježnice MCP može raditi u dva načina:

| Način rada | Koristite kada | Glavni alati |
| --- | --- | --- |
| Uz pomoć agenta | Agent glavnog MCP računala treba prevesti dijelove vlastitim modelom, bez vjerodajnica pružatelja LLM usluga Co-op Translatora. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Uz podršku pružatelja usluga | Co-op Translator treba izravno pozivati Azure OpenAI, OpenAI ili Anthropic. | `translate_markdown_content`, `translate_notebook_content` |

Oblik poziva Markdown alata MCP-a uz podršku pružatelja usluga:

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Setup\n\nInstall Co-op Translator first.",
    "language_code": "ko",
    "options": {
      "source_path": "docs/setup.md"
    }
  }
}
```

Oblik poziva slikovnog alata MCP-a:

```json
{
  "tool": "translate_image_content",
  "arguments": {
    "image_path": "assets/architecture.png",
    "language_code": "ko",
    "output_path": "translated_images/ko/assets/architecture.png"
  }
}
```

Prevođenje repozitorija putem MCP-a prema zadanim postavkama izvodi se probno:

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": ["ko"],
    "translate_markdown": true,
    "translate_notebooks": true,
    "translate_images": false,
    "dry_run": true
  }
}
```

Prikladno je ako:

- Želite tijekove rada za prevođenje prirodnim jezikom unutar agenta ili uređivača.
- Želite prevoditi Markdown ili bilježnice tako da model agenta glavnog računala prevodi pripremljene dijelove.
- Želite da agent prevede odabrani sadržaj, a ne cijeli repozitorij.
- Želite korak odobrenja prije izmjena na razini cijelog repozitorija.
- Želite jedno sučelje koje nudi alate za Markdown, bilježnice, slike, pregled i prepisivanje putanja.

## Kako se uklapaju

CLI je najbolji zadani izbor za ljude koji prevode repozitorije. Python API najbolji je kada vaš kod upravlja tijekom rada. MCP poslužitelj najbolji je kada tijekom rada upravlja agent ili uređivač.

Sva tri načina koriste isti javni API Co-op Translatora, pa možete početi s CLI-jem, kasnije automatizirati pomoću Pythona te omogućiti MCP klijentima pristup istim mogućnostima kada vam zatrebaju tijekovi rada kojima upravlja agent.
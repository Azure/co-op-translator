# Izberite svoj potek dela

Co-op Translator lahko uporabljate na tri načine: prek CLI-ja, API-ja Python in strežnika MCP. Vsi omogočajo enake zmožnosti prevajanja, vendar je vsak primeren za drugačen potek dela.

To stran uporabite, ko se odločate, kje začeti.

**Če prevode urejate ročno:** privzeta poteka dela CLI-ja in Actions v celoti znova prevedeta spremenjene izvorne datoteke, zato se lahko vaše besedilo v teh datotekah prepiše. Preden sprejmete posodobitev, preglejte razlike. Če želite ohraniti sprejete spremembe na ravni blokov Markdown, uporabite izbirnega [ponudnika stanja prevodov API-ja Python](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Hitra odločitev

| Če želite ... | Uporabite | Začnite tukaj |
| --- | --- | --- |
| Prevesti ali pregledati repozitorij v terminalu | CLI | [Referenca za CLI](cli.md) |
| Dodati prevajanje v skript Python, storitev, zvezek ali opravilo CI | API Python | [API Python](api.md) |
| Prepustiti agentu UI prevajanje ali sinhronizacijo dokumentacije repozitorija | veščina agenta | [Potek dela agenta UI](agents.md) |
| Omogočiti urejevalniku ali odjemalcu, združljivemu z MCP, klicanje orodij za prevajanje | strežnik MCP | [strežnik MCP](mcp.md) |
| Prevesti en dokument Markdown, zvezek ali sliko, ki jo je vaša aplikacija že naložila | API Python ali strežnik MCP | [API Python](api.md) ali [strežnik MCP](mcp.md) |
| Prevesti celoten repozitorij s standardnimi izhodnimi mapami in metapodatki | CLI ali `run_translation` | [Referenca za CLI](cli.md) ali [API Python](api.md) |

## Uporabite CLI, kadar

Izberite CLI, kadar prevajanje repozitorija iz lupine upravlja oseba ali opravilo CI.

CLI je najneposrednejša možnost, kadar želite, da Co-op Translator poišče projektne datoteke, ustvari prevedene izhode, ohrani postavitev projekta, posodobi metapodatke in zažene ukaze za pregled.

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

Ta primer prevede Markdown in zvezke. Dodajte `-img` šele po konfiguraciji [ponudnika za slike](configuration.md#azure-ai-vision). Za prvi zagon, ki vključuje samo Markdown, upoštevajte navodila za [Prvi prevod](first-translation.md).

Primerna izbira, če:

- Prevajate repozitorij iz terminala.
- Želite ponovljiv ukaz za poteke dela CI ali izdaje.
- Želite vgrajeno iskanje projektnih datotek, izhodne poti, metapodatke, čiščenje in pregled.
- Raje uporabljate ukazni vmesnik kot pišete kodo Python.

## Uporabite API Python, kadar

Izberite API Python, kadar želite, da potek dela upravlja vaša lastna koda.

API je uporaben za aplikacije, skripte za avtomatizacijo, zvezke, storitve in prilagojene cevovode. Omogoča vam klicanje nizkonivojskih API-jev za prevajanje vsebine posameznih datotek ali izvajanje enake orkestracije na ravni repozitorija kot pri CLI-ju.

Prevedite en dokument Markdown in določite, kam ga shraniti:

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

Zaženite prevajanje repozitorija iz Pythona:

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

Primerna izbira, če:

- Vaša aplikacija že bere datoteke, medpomnilnike, zvezke ali bajte slik.
- Potrebujete lastno preverjanje, shranjevanje, beleženje, ponovne poskuse ali postopke odobritve.
- Želite prevesti en dokument, zvezek ali sliko, ne da bi obdelali celoten repozitorij.
- Želite prevajanje repozitorija, vendar z avtomatizacijo v Pythonu namesto z ukazom v lupini.

## Uporabite strežnik MCP, kadar

Izberite strežnik MCP, kadar želite, da agent, urejevalnik ali odjemalec, združljiv z MCP, kliče orodja Co-op Translator.

Pri običajni lokalni namestitvi uporabniku ni treba ročno vzdrževati delujočega strežnika. Odjemalec MCP ga zažene `co-op-translator-mcp` prek `stdio` ko potrebuje orodja.

Primeri uporabniških zahtev, ki bi jih agent lahko obravnaval:

- »Prevedi to datoteko Markdown v korejščino in ohrani pravilnost povezav.«
- »Prevedi to datoteko Markdown v korejščino s potekom dela MCP s pomočjo agenta in za prevedene odseke uporabi svoj model.«
- »Prevedi ta zvezek v korejščino, ohrani celice s kodo in uporabi MCP Co-op Translator za ponovno sestavo zvezka.«
- »Prevedi besedilo na tej sliki v japonščino in shrani rezultat.«
- »Poskusno zaženi prevajanje repozitorija v španščino in mi povej, kaj bi se spremenilo.«
- »Preveri, ali je korejski prevod posodobljen.«

Za Markdown in zvezke lahko MCP deluje v dveh načinih:

| Način | Uporabite, kadar | Glavna orodja |
| --- | --- | --- |
| S pomočjo agenta | Gostiteljski agent MCP naj prevede odseke z lastnim modelom, brez poverilnic ponudnika LLM za Co-op Translator. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| S ponudnikom | Co-op Translator naj neposredno kliče Azure OpenAI, OpenAI ali Anthropic. | `translate_markdown_content`, `translate_notebook_content` |

Oblika klica orodja MCP za Markdown s ponudnikom:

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

Oblika klica orodja MCP za slike:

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

Prevajanje repozitorija je prek MCP privzeto poskusno:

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

Primerna izbira, če:

- Želite poteke dela za prevajanje z naravnim jezikom v agentu ali urejevalniku.
- Želite prevajanje Markdowna ali zvezkov, pri katerem model gostiteljskega agenta prevede pripravljene odseke.
- Želite, da agent prevede izbrano vsebino namesto celotnega repozitorija.
- Želite korak odobritve pred spremembami v celotnem repozitoriju.
- Želite en vmesnik, ki ponuja orodja za Markdown, zvezke, slike, pregled in prepisovanje poti.

## Kako se dopolnjujejo

CLI je najboljša privzeta izbira za ljudi, ki prevajajo repozitorije. API Python je najboljša izbira, kadar potek dela upravlja vaša koda. Strežnik MCP je najboljša izbira, kadar potek dela upravlja agent ali urejevalnik.

Vse tri možnosti uporabljajo isti javni API Co-op Translator, zato lahko začnete s CLI-jem, pozneje avtomatizirate s Pythonom in po potrebi iste zmožnosti ponudite odjemalcem MCP za poteke dela, ki jih upravlja agent.
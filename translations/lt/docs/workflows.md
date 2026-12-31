# Pasirinkite darbo eigą

Co-op Translator galima naudoti trimis būdais: per CLI, Python API ir MCP serverį. Jų vertimo galimybės vienodos, tačiau kiekvienas būdas tinka kitai darbo eigai.

Naudokite šį puslapį spręsdami, nuo ko pradėti.

**Jei vertimus redaguojate rankiniu būdu:** numatytosios CLI ir Actions darbo eigos iš naujo išverčia visus pakeistus šaltinio failus, todėl jūsų formuluotės šiuose failuose gali būti perrašytos. Prieš priimdami naujinimą peržiūrėkite skirtumus. Jei norite išsaugoti priimtus pakeitimus Markdown blokų lygmeniu, naudokite pasirenkamą [Python API vertimo būsenos teikėją](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Greitas pasirinkimas

| Jei norite... | Naudokite | Pradėkite čia |
| --- | --- | --- |
| Išversti arba peržiūrėti saugyklą terminale | CLI | [CLI nuoroda](cli.md) |
| Pridėti vertimą prie Python scenarijaus, paslaugos, bloknoto ar CI užduoties | Python API | [Python API](api.md) |
| Leisti DI agentui versti arba sinchronizuoti saugyklos dokumentaciją | Agento įgūdis | [DI agento darbo eiga](agents.md) |
| Leisti redaktoriui arba su MCP suderinamam klientui iškviesti vertimo įrankius | MCP serveris | [MCP serveris](mcp.md) |
| Išversti vieną Markdown dokumentą, bloknotą ar vaizdą, kurį programa jau įkėlė | Python API arba MCP serveris | [Python API](api.md) arba [MCP serveris](mcp.md) |
| Išversti visą saugyklą naudojant standartinius išvesties aplankus ir metaduomenis | CLI arba `run_translation` | [CLI nuoroda](cli.md) arba [Python API](api.md) |

## Naudokite CLI, kai

Pasirinkite CLI, kai žmogus arba CI užduotis vykdo saugyklos vertimą iš komandinės eilutės.

CLI yra tiesiausias kelias, kai norite, kad Co-op Translator aptiktų projekto failus, sukurtų išverstus rezultatus, išsaugotų projekto struktūrą, atnaujintų metaduomenis ir vykdytų peržiūros komandas.

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

Šis pavyzdys verčia Markdown ir bloknotus. Pridėkite `-img` tik sukonfigūravę [vaizdų teikėją](configuration.md#azure-ai-vision). Jei pirmą kartą verčiate tik Markdown, vadovaukitės [Pirmasis vertimas](first-translation.md).

Tinka, jei:

- Verčiate saugyklą iš terminalo.
- Norite pasikartojančios komandos CI arba leidimo darbo eigoms.
- Norite integruoto projekto aptikimo, išvesties kelių, metaduomenų, išvalymo ir peržiūros.
- Pirmenybę teikiate komandų sąsajai, o ne Python kodo rašymui.

## Naudokite Python API, kai

Pasirinkite Python API, kai jūsų kodas turi valdyti darbo eigą.

API naudinga programoms, automatizavimo scenarijams, bloknotams, paslaugoms ir tinkintiems konvejeriams. Ji leidžia iškviesti žemo lygio turinio vertimo API atskiriems failams arba vykdyti tą patį saugyklos lygmens koordinavimą, kurį naudoja CLI.

Išverskite vieną Markdown dokumentą ir nuspręskite, kur jį išsaugoti:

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

Vykdykite saugyklos vertimą iš Python:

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

Tinka, jei:

- Programa jau nuskaito failus, buferius, bloknotus ar vaizdų baitus.
- Reikia tinkinto tikrinimo, saugojimo, registravimo, pakartotinių bandymų arba patvirtinimo eigų.
- Norite išversti vieną dokumentą, bloknotą ar vaizdą neapdorodami visos saugyklos.
- Norite versti saugyklą, bet naudodami Python automatizavimą, o ne apvalkalo komandą.

## Naudokite MCP serverį, kai

Pasirinkite MCP serverį, kai agentas, redaktorius arba su MCP suderinamas klientas turi iškviesti Co-op Translator įrankius.

Įprastoje vietinėje sąrankoje naudotojui nereikia rankiniu būdu nuolat veikiančio serverio. MCP klientas paleidžia `co-op-translator-mcp` per `stdio` kai jam prireikia įrankių.

Pavyzdinės naudotojo užklausos, kurias agentas galėtų apdoroti:

- „Išversk šį Markdown failą į korėjiečių kalbą ir išsaugok nuorodas.“
- „Išversk šį Markdown failą į korėjiečių kalbą naudodamas agento padedamą MCP darbo eigą; išverstoms dalims naudok savo modelį.“
- „Išversk šį bloknotą į korėjiečių kalbą, išsaugok kodo langelius ir naudok Co-op Translator MCP bloknotui atkurti.“
- „Išversk šiame vaizde esantį tekstą į japonų kalbą ir išsaugok rezultatą.“
- „Atlik bandomąjį saugyklos vertimą į ispanų kalbą ir pasakyk, kas pasikeistų.“
- „Patikrink, ar korėjiečių kalbos vertimo rezultatas yra atnaujintas.“

Markdown ir bloknotams MCP gali veikti dviem režimais:

| Režimas | Naudokite, kai | Pagrindiniai įrankiai |
| --- | --- | --- |
| Padedamas agento | MCP pagrindinis agentas turi versti dalis naudodamas savo modelį, be Co-op Translator LLM teikėjo kredencialų. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Naudojantis teikėju | Co-op Translator turi tiesiogiai iškviesti Azure OpenAI, OpenAI arba Anthropic. | `translate_markdown_content`, `translate_notebook_content` |

MCP teikėju paremto Markdown įrankio iškvietimo forma:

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

MCP vaizdo įrankio iškvietimo forma:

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

Per MCP saugyklos vertimas pagal numatytuosius nustatymus vykdomas bandomuoju režimu:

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

Tinka, jei:

- Norite natūralios kalbos vertimo darbo eigų agento arba redaktoriaus aplinkoje.
- Norite versti Markdown arba bloknotus, o pagrindinio kompiuterio agento modelis verčia paruoštas dalis.
- Norite, kad agentas verstų pasirinktą turinį, o ne visą saugyklą.
- Norite patvirtinimo žingsnio prieš rašant pakeitimus visoje saugykloje.
- Norite vienos sąsajos, kurioje būtų Markdown, bloknotų, vaizdų, peržiūros ir kelių perrašymo įrankiai.

## Kaip jie dera tarpusavyje

CLI yra geriausias numatytasis pasirinkimas žmonėms, verčiantiems saugyklas. Python API geriausia, kai darbo eigą valdo jūsų kodas. MCP serveris geriausias, kai darbo eigą valdo agentas arba redaktorius.

Visi trys būdai naudoja tą pačią viešąją Co-op Translator API, todėl galite pradėti nuo CLI, vėliau automatizuoti naudodami Python ir prireikus suteikti MCP klientams tas pačias galimybes agento valdomoms darbo eigoms.
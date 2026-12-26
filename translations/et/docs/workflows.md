# Vali oma töövoog

Co-op Translatorit saab kasutada kolmel viisil: CLI, Python API ja MCP-serveri kaudu. Neil on samad tõlkevõimalused, kuid igaüks sobib erineva töövooga.

Kasuta seda lehte, kui otsustad, kust alustada.

**Kui muudad tõlkeid käsitsi:** tõlgivad CLI ja Actionsi töövood vaikimisi muudetud lähtefailid tervikuna uuesti, mistõttu võidakse sinu sõnastus nendes failides üle kirjutada. Vaata muudatused enne uuenduse vastuvõtmist üle. Markdowni plokitaseme säilitamiseks pärast muudatuste heakskiitmist kasuta valikulist [Python API tõlkeoleku pakkujat](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Kiire valik

| Kui soovid... | Kasuta | Alusta siit |
| --- | --- | --- |
| tõlkida või üle vaadata hoidlat terminalist | CLI-t | [CLI viide](cli.md) |
| lisada tõlkimine Pythoni skripti, teenusesse, märkmikku või CI-töösse | Python API-t | [Python API](api.md) |
| lasta tehisintellekti agendil hoidla dokumentatsiooni tõlkida või sünkroonida | agendi oskus | [tehisintellekti agendi töövoog](agents.md) |
| lasta redaktoril või MCP-ga ühilduval kliendil kutsuda tõlketööriistu | MCP-serverit | [MCP-server](mcp.md) |
| tõlkida üks Markdowni dokument, märkmik või pilt, mille sinu rakendus on juba laadinud | Python API-t või MCP-serverit | [Python API](api.md) või [MCP-server](mcp.md) |
| tõlkida terve hoidla standardsete väljundkaustade ja metaandmetega | CLI-t või `run_translation` | [CLI viide](cli.md) või [Python API-t](api.md) |

## Kasuta CLI-t, kui

Vali CLI, kui inimene või CI-töö juhib hoidla tõlkimist käsurealt.

CLI on kõige otsesem viis, kui soovid, et Co-op Translator leiaks projektifailid, looks tõlgitud väljundid, säilitaks projekti paigutuse, uuendaks metaandmeid ja käivitaks ülevaatuskäske.

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

See näide tõlgib Markdowni ja märkmikke. Lisa `-img` alles pärast seadistamist [pildipakkuja](configuration.md#azure-ai-vision). Ainult Markdowni hõlmava esimese käivituse jaoks järgi juhiseid [Esimene tõlge](first-translation.md).

Sobib hästi, kui:

- tõlgid hoidlat terminalist.
- soovid CI- või väljalasketöövoogude jaoks korratavat käsku.
- soovid sisseehitatud projektifailide tuvastamist, väljundteid, metaandmeid, puhastamist ja ülevaatust.
- eelistad käskude liidest Pythoni koodi kirjutamisele.

## Kasuta Python API-t, kui

Vali Python API, kui soovid, et sinu enda kood juhiks töövoogu.

API sobib rakenduste, automatiseerimisskriptide, märkmike, teenuste ja kohandatud töövoogude jaoks. Selle abil saad kutsuda üksikute failide sisu tõlkimiseks madala taseme API-sid või käivitada sama hoidla tasemel orkestreerimise, mida kasutab CLI.

Tõlgi üks Markdowni dokument ja otsusta, kuhu see salvestada:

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

Käivita hoidla tõlkimine Pythonist:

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

Sobib hästi, kui:

- sinu rakendus loeb juba faile, puhvreid, märkmikke või pildi baite.
- vajad kohandatud valideerimist, salvestamist, logimist, uuesti proovimist või heakskiidutöövooge.
- soovid tõlkida ühe dokumendi, märkmiku või pildi tervet hoidlat töötlemata.
- soovid hoidlat tõlkida Pythoni automatiseerimise kaudu, mitte shell-käsuga.

## Kasuta MCP-serverit, kui

Vali MCP-server, kui agent, redaktor või MCP-ga ühilduv klient peaks kutsuma Co-op Translatori tööriistu.

Tavalise kohaliku seadistuse korral ei pea kasutaja serverit käsitsi töös hoidma. MCP-klient käivitab selle `co-op-translator-mcp` siis, `stdio` kui tal tööriistu vaja läheb.

Näited päringutest, mida agent saaks täita:

- „Tõlgi see Markdowni fail korea keelde ja säilita lingid korrektsena.”
- „Tõlgi see Markdowni fail korea keelde agendi abiga MCP-töövoogu kasutades ja kasuta tõlgitud osade jaoks enda mudelit.”
- „Tõlgi see märkmik korea keelde, säilita koodilahtrid ja kasuta märkmiku taastamiseks Co-op Translator MCP-d.”
- „Tõlgi selle pildi tekst jaapani keelde ning salvesta tulemus.”
- „Tee hispaania keelde tõlkimisest hoidla kuivkäivitus ja ütle, mis muutuks.”
- „Kontrolli, kas korea tõlke väljund on ajakohane.”

Markdowni ja märkmike puhul saab MCP-d kasutada kahes režiimis:

| Režiim | Kasuta, kui | Peamised tööriistad |
| --- | --- | --- |
| Agendi abiga | MCP hosti agent peaks tõlkima osad oma mudeliga, ilma Co-op Translatori LLM-pakkuja mandaatandmeteta. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Pakkujapõhine | Co-op Translator peaks kutsuma otse Azure OpenAI-d, OpenAI-d või Anthropic-ut. | `translate_markdown_content`, `translate_notebook_content` |

MCP pakkujapõhise Markdowni tööriistakutse kuju:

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

MCP pilditööriista kutse kuju:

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

MCP kaudu on hoidla tõlkimine vaikimisi kuivkäivitus:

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

Sobib hästi, kui:

- soovid loomulikus keeles tõlkimise töövooge agendi või redaktori sees.
- soovid Markdowni või märkmiku tõlkimist, kus hosti agendi mudel tõlgib ettevalmistatud osi.
- soovid, et agent tõlgiks valitud sisu, mitte tervet hoidlat.
- soovid enne kogu hoidlat hõlmavate muudatuste kirjutamist heakskiidutoimingut.
- soovid üht liidest, mis pakub Markdowni, märkmiku, pildi, ülevaatuse ja teede ümberkirjutamise tööriistu.

## Kuidas need koos toimivad

CLI on inimeste jaoks parim vaikevalik hoidlate tõlkimisel. Python API sobib kõige paremini siis, kui töövoogu juhib sinu kood. MCP-server sobib kõige paremini siis, kui töövoogu juhib agent või redaktor.

Kõik kolm võimalust kasutavad sama avalikku Co-op Translator API-t, seega saad alustada CLI-ga, automatiseerida hiljem Pythoniga ja vajaduse korral pakkuda samu võimalusi MCP klientidele agendipõhiste töövoogude jaoks.
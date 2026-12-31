# Chagua Mtiririko Wako wa Kazi

Co-op Translator inaweza kutumika kwa njia tatu: CLI, Python API na seva ya MCP. Zinashiriki uwezo uleule wa kutafsiri, lakini kila moja inafaa kwa mtiririko tofauti wa kazi.

Tumia ukurasa huu unapoamua pa kuanzia.

**Ukihariri tafsiri mwenyewe:** mtiririko chaguomsingi wa CLI na Actions hutafsiri upya faili za chanzo zilizobadilishwa kwa ukamilifu, kwa hivyo maneno yako katika faili hizo yanaweza kubatilishwa. Kagua tofauti kabla ya kukubali sasisho. Ili kuhifadhi mabadiliko yaliyokubaliwa katika kiwango cha vizuizi vya Markdown, tumia hiari ya [mtoa huduma wa hali ya tafsiri wa Python API](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Uamuzi wa Haraka

| Ikiwa unataka... | Tumia | Anza hapa |
| --- | --- | --- |
| Kutafsiri au kukagua hazina kutoka kwenye terminal | CLI | [Marejeleo ya CLI](cli.md) |
| Kuongeza tafsiri kwenye hati ya Python, huduma, daftari au kazi ya CI | Python API | [Python API](api.md) |
| Kuruhusu wakala wa AI kutafsiri au kusawazisha nyaraka za hazina | Ujuzi wa wakala | [Mtiririko wa kazi wa wakala wa AI](agents.md) |
| Kuruhusu kihariri au mteja unaooana na MCP kuita zana za tafsiri | Seva ya MCP | [Seva ya MCP](mcp.md) |
| Kutafsiri hati moja ya Markdown, daftari au picha ambayo programu yako tayari imepakia | Python API au Seva ya MCP | [Python API](api.md) au [Seva ya MCP](mcp.md) |
| Kutafsiri hazina nzima kwa kutumia folda za kawaida za matokeo na metadata | CLI au `run_translation` | [Marejeleo ya CLI](cli.md) au [Python API](api.md) |

## Tumia CLI wakati

Chagua CLI wakati mtu au kazi ya CI inaendesha tafsiri ya hazina kutoka kwenye shell.

CLI ndiyo njia ya moja kwa moja zaidi unapotaka Co-op Translator itambue faili za mradi, itengeneze matokeo yaliyotafsiriwa, ihifadhi mpangilio wa mradi, isasishe metadata na iendeshe amri za ukaguzi.

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

Mfano huu hutafsiri Markdown na daftari. Ongeza `-img` tu baada ya kusanidi [mtoa huduma wa picha](configuration.md#azure-ai-vision). Kwa jaribio la kwanza la Markdown pekee, fuata [Tafsiri yako ya kwanza](first-translation.md).

Inafaa kwa:

- Unatafsiri hazina kutoka kwenye terminal yako.
- Unataka amri inayoweza kurudiwa kwa CI au mitiririko ya kazi ya utoaji.
- Unataka utambuzi wa miradi uliojengewa ndani, njia za matokeo, metadata, usafishaji na ukaguzi.
- Unapendelea kiolesura cha amri badala ya kuandika msimbo wa Python.

## Tumia Python API wakati

Chagua Python API wakati msimbo wako mwenyewe unapaswa kudhibiti mtiririko wa kazi.

API hii ni muhimu kwa programu, hati za uendeshaji otomatiki, daftari, huduma na mabomba maalum ya uchakataji. Inakuwezesha kuita API za kiwango cha chini za kutafsiri maudhui kwa faili mahususi, au kuendesha uratibu uleule wa kiwango cha hazina unaotumiwa na CLI.

Tafsiri hati moja ya Markdown na uamue mahali pa kuihifadhi:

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

Endesha tafsiri ya hazina kutoka Python:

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

Inafaa kwa:

- Programu yako tayari inasoma faili, vihifadhi, daftari au baiti za picha.
- Unahitaji uthibitishaji maalum, uhifadhi, uwekaji kumbukumbu, majaribio ya kurudia au mitiririko ya idhini.
- Unataka kutafsiri hati moja, daftari au picha bila kuchakata hazina nzima.
- Unataka tafsiri ya hazina, lakini kutoka kwenye uendeshaji otomatiki wa Python badala ya amri ya shell.

## Tumia Seva ya MCP wakati

Chagua seva ya MCP wakati wakala, kihariri au mteja unaooana na MCP unapaswa kuita zana za Co-op Translator.

Katika usanidi wa kawaida wa ndani, mtumiaji hahitaji kuendesha seva mwenyewe kila wakati. Mteja wa MCP huiwasha `co-op-translator-mcp` kupitia `stdio` inapohitaji zana hizo.

Mifano ya maombi ya mtumiaji ambayo wakala anaweza kushughulikia:

- "Tafsiri faili hii ya Markdown kwa Kikorea na uhakikishe viungo vinabaki sahihi."
- "Tafsiri faili hii ya Markdown kwa Kikorea kwa kutumia mtiririko wa kazi wa MCP unaosaidiwa na wakala, ukitumia modeli yako mwenyewe kutafsiri vipande."
- "Tafsiri daftari hili kwa Kikorea, hifadhi seli za msimbo, na utumie Co-op Translator MCP kuunda upya daftari."
- "Tafsiri maandishi katika picha hii kwa Kijapani na uhifadhi matokeo."
- "Fanya jaribio bila kutekeleza mabadiliko la tafsiri ya hazina kwa Kihispania na uniambie kitakachobadilika."
- "Kagua kama matokeo ya tafsiri ya Kikorea yamesasishwa."

Kwa Markdown na daftari, MCP inaweza kufanya kazi kwa njia mbili:

| Hali | Tumia wakati | Zana kuu |
| --- | --- | --- |
| Inayosaidiwa na wakala | Wakala mwenyeji wa MCP anapaswa kutafsiri vipande kwa kutumia modeli yake mwenyewe, bila kutumia hati tambulishi za mtoa huduma wa LLM wa Co-op Translator. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Inayotumia mtoa huduma | Co-op Translator inapaswa kuita Azure OpenAI, OpenAI au Anthropic moja kwa moja. | `translate_markdown_content`, `translate_notebook_content` |

Muundo wa mwito wa zana ya Markdown ya MCP inayotumia mtoa huduma:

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

Muundo wa mwito wa zana ya picha ya MCP:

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

Kwa chaguomsingi, tafsiri ya hazina kupitia MCP hufanywa kama jaribio bila kutekeleza mabadiliko:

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

Inafaa kwa:

- Unataka mitiririko ya kazi ya tafsiri kwa lugha ya kawaida ndani ya wakala au kihariri.
- Unataka tafsiri ya Markdown au daftari ambapo modeli ya wakala mwenyeji hutafsiri vipande vilivyotayarishwa.
- Unataka wakala atafsiri maudhui uliyochagua badala ya hazina nzima.
- Unataka hatua ya idhini kabla ya kuandika kwenye hazina nzima.
- Unataka kiolesura kimoja kinachotoa zana za Markdown, daftari, picha, ukaguzi na uandikaji upya wa njia.

## Jinsi Zinavyokamilishana

CLI ndiyo chaguo bora la kawaida kwa watu wanaotafsiri hazina. Python API ndiyo bora wakati msimbo wako unadhibiti mtiririko wa kazi. Seva ya MCP ndiyo bora wakati wakala au kihariri kinadhibiti mtiririko wa kazi.

Njia zote tatu hutumia API ileile ya umma ya Co-op Translator, kwa hivyo unaweza kuanza na CLI, baadaye kufanya kazi zako ziendeshwe kiotomatiki kwa Python, na kufichua uwezo huohuo kwa wateja wa MCP unapohitaji mitiririko ya kazi inayoendeshwa na wakala.
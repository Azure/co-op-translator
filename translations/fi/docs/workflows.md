# Valitse työnkulkusi

Co-op Translatoria voi käyttää kolmella tavalla: CLI:n, Python API:n ja MCP-palvelimen kautta. Niissä on samat käännösominaisuudet, mutta kukin sopii erilaiseen työnkulkuun.

Käytä tätä sivua, kun päätät, mistä aloittaa.

**Jos muokkaat käännöksiä käsin:** CLI:n ja Actions-työnkulkujen oletusasetukset kääntävät muuttuneet lähdetiedostot kokonaan uudelleen, joten tiedostoissa tekemäsi sanamuotomuutokset voivat ylikirjoittua. Tarkista muutokset ennen päivityksen hyväksymistä. Jos haluat säilyttää hyväksytyt muokkaukset Markdown-lohkotasolla, käytä valinnaista [Python API:n käännöstilan tarjoajaa](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Nopea päätöksenteko

| Jos haluat... | Käytä | Aloita tästä |
| --- | --- | --- |
| Kääntää tai tarkistaa repositorion päätteen kautta | CLI:tä | [CLI-opas](cli.md) |
| Lisätä käännöksen Python-komentosarjaan, palveluun, muistikirjaan tai CI-työhön | Python API:a | [Python API](api.md) |
| Antaa tekoälyagentin kääntää tai synkronoida repositorion dokumentaatiota | Agenttitaitoa | [Tekoälyagentin työnkulku](agents.md) |
| Antaa editorin tai MCP-yhteensopivan asiakkaan kutsua käännöstyökaluja | MCP-palvelinta | [MCP-palvelin](mcp.md) |
| Kääntää yhden Markdown-asiakirjan, muistikirjan tai kuvan, jonka sovelluksesi on jo ladannut | Python API:a tai MCP-palvelinta | [Python API](api.md) tai [MCP-palvelin](mcp.md) |
| Kääntää koko repositorion vakiomuotoisiin tulostekansioihin ja metatietoineen | CLI:tä tai `run_translation` | [CLI-opas](cli.md) tai [Python API:a](api.md) |

## Käytä CLI:tä, kun

Valitse CLI, kun henkilö tai CI-työ ohjaa repositorion kääntämistä komentotulkista.

CLI on suoraviivaisin vaihtoehto, kun haluat Co-op Translatorin löytävän projektitiedostot, luovan käännetyt tulosteet, säilyttävän projektin rakenteen, päivittävän metatiedot ja suorittavan tarkistuskomentoja.

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

Tämä esimerkki kääntää Markdown-tiedostoja ja muistikirjoja. Lisää `-img` vasta, kun olet määrittänyt [kuvapalveluntarjoajan](configuration.md#azure-ai-vision). Jos haluat ensimmäisellä kerralla kääntää vain Markdownia, noudata ohjetta [Ensimmäinen käännöksesi](first-translation.md).

Sopii hyvin, jos:

- Käännät repositoriota päätteestäsi.
- Haluat toistettavan komennon CI- tai julkaisutyönkulkuihin.
- Haluat sisäänrakennetut projektin löytämisen, tulostepolut, metatiedot, siivouksen ja tarkistuksen.
- Suosit komentokäyttöliittymää Python-koodin kirjoittamisen sijaan.

## Käytä Python API:a, kun

Valitse Python API, kun haluat oman koodisi ohjaavan työnkulkua.

API sopii sovelluksiin, automaatiokomentosarjoihin, muistikirjoihin, palveluihin ja mukautettuihin putkiin. Sen avulla voit kutsua alemman tason sisällönkäännös-API:a yksittäisille tiedostoille tai suorittaa saman repositoriotason työnkulun kuin CLI:llä.

Käännä yksi Markdown-asiakirja ja päätä, minne tallennat sen:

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

Suorita repositorion käännös Pythonista:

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

Sopii hyvin, jos:

- Sovelluksesi lukee jo tiedostoja, puskureita, muistikirjoja tai kuvatavuja.
- Tarvitset mukautettua validointia, tallennusta, lokitusta, uudelleenyrityksiä tai hyväksyntätyönkulkuja.
- Haluat kääntää yhden asiakirjan, muistikirjan tai kuvan käsittelemättä koko repositoriota.
- Haluat kääntää repositorion Python-automaatiolla komentotulkin sijaan.

## Käytä MCP-palvelinta, kun

Valitse MCP-palvelin, kun agentin, editorin tai MCP-yhteensopivan asiakkaan pitäisi kutsua Co-op Translatorin työkaluja.

Tavallisessa paikallisessa kokoonpanossa käyttäjän ei tarvitse pitää palvelinta manuaalisesti käynnissä. MCP-asiakas käynnistää `co-op-translator-mcp` käyttäen `stdio` tarvittaessa, kun se tarvitsee työkaluja.

Esimerkkejä käyttäjän pyynnöistä, joihin agentti voisi vastata:

- ”Käännä tämä Markdown-tiedosto koreaksi ja säilytä linkit oikein.”
- ”Käännä tämä Markdown-tiedosto koreaksi agentin avustamalla MCP-työnkululla ja käytä käännetyissä osissa omaa malliasi.”
- ”Käännä tämä muistikirja koreaksi, säilytä koodisolut ja käytä Co-op Translator MCP:tä muistikirjan kokoamiseen uudelleen.”
- ”Käännä tämän kuvan teksti japaniksi ja tallenna tulos.”
- ”Suorita repositorion käännöksen testiajo espanjaksi ja kerro, mitä muuttuisi.”
- ”Tarkista, ovatko koreankieliset käännöstulokset ajan tasalla.”

Markdownin ja muistikirjojen kanssa MCP toimii kahdessa tilassa:

| Tila | Käyttötarkoitus | Tärkeimmät työkalut |
| --- | --- | --- |
| Agentin avustama | MCP-isännän agentin pitäisi kääntää osat omalla mallillaan ilman Co-op Translatorin LLM-palveluntarjoajan tunnistetietoja. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Palveluntarjoajan kautta | Co-op Translatorin pitäisi kutsua suoraan Azure OpenAI:a, OpenAI:a tai Anthropiccia. | `translate_markdown_content`, `translate_notebook_content` |

MCP:n palveluntarjoajan kautta toimivan Markdown-työkalun kutsurakenne:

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

MCP:n kuvatyökalun kutsurakenne:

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

Repositorion käännöksen oletustoiminto MCP:n kautta on testiajo:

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

Sopii hyvin, jos:

- Haluat luonnollisen kielen käännöstyönkulkuja agentissa tai editorissa.
- Haluat kääntää Markdownia tai muistikirjoja niin, että isäntäagentin malli kääntää valmistellut osat.
- Haluat agentin kääntävän valittua sisältöä koko repositorion sijaan.
- Haluat hyväksyntävaiheen ennen koko repositorion kattavia muutoksia.
- Haluat yhden käyttöliittymän, joka tarjoaa Markdown-, muistikirja-, kuva-, tarkistus- ja polkujen uudelleenkirjoitustyökalut.

## Miten ne toimivat yhdessä

CLI on ihmisille paras oletusvaihtoehto repositorioiden kääntämiseen. Python API sopii parhaiten, kun oma koodisi ohjaa työnkulkua. MCP-palvelin sopii parhaiten, kun agentti tai editori ohjaa työnkulkua.

Kaikki kolme vaihtoehtoa käyttävät samaa julkista Co-op Translator API:a, joten voit aloittaa CLI:llä, automatisoida myöhemmin Pythonilla ja tarjota samat ominaisuudet MCP-asiakkaille, kun tarvitset agenttiohjattuja työnkulkuja.
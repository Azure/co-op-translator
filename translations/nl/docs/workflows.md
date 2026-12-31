# Kies je workflow

Co-op Translator kan op drie manieren worden gebruikt: via de CLI, de Python API en de MCP-server. Ze bieden dezelfde vertaalmogelijkheden, maar elk past bij een andere workflow.

Gebruik deze pagina om te bepalen waar je wilt beginnen.

**Als je vertalingen handmatig bewerkt:** vertalen de standaardworkflows van de CLI en Actions gewijzigde bronbestanden opnieuw volledig, waardoor je formuleringen in die bestanden kunnen worden overschreven. Controleer het verschil voordat je een update accepteert. Gebruik voor behoud van geaccepteerde bewerkingen op Markdown-blokniveau de optionele [provider voor de vertaalstatus van de Python API](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Snelle keuzehulp

| Als je wilt... | Gebruik | Begin hier |
| --- | --- | --- |
| Een repository vertalen of beoordelen via een terminal | CLI | [CLI-referentie](cli.md) |
| Vertalingen toevoegen aan een Python-script, service, notebook of CI-taak | Python API | [Python API](api.md) |
| Een AI-agent de documentatie van een repository laten vertalen of synchroniseren | Agentvaardigheid | [Workflow voor AI-agents](agents.md) |
| Een editor of MCP-compatibele client vertaaltools laten aanroepen | MCP-server | [MCP-server](mcp.md) |
| Eén Markdown-document, notebook of afbeelding vertalen die je app al heeft geladen | Python API of MCP-server | [Python API](api.md) of [MCP-server](mcp.md) |
| Een volledige repository vertalen met standaard uitvoermappen en metadata | CLI of `run_translation` | [CLI-referentie](cli.md) of [Python API](api.md) |

## Gebruik de CLI wanneer

Kies de CLI wanneer een persoon of CI-taak de vertaling van een repository vanuit een shell aanstuurt.

De CLI is de meest directe optie wanneer je wilt dat Co-op Translator projectbestanden opspoort, vertaalde uitvoerbestanden maakt, de projectindeling behoudt, metadata bijwerkt en beoordelingsopdrachten uitvoert.

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

Dit voorbeeld vertaalt Markdown en notebooks. Voeg `-img` pas toe nadat je [een afbeeldingsprovider](configuration.md#azure-ai-vision)hebt geconfigureerd. Volg voor een eerste uitvoering met alleen Markdown [Je eerste vertaling](first-translation.md).

Geschikt als:

- Je een repository vertaalt vanuit je terminal.
- Je een herhaalbare opdracht wilt voor CI- of releaseworkflows.
- Je ingebouwde projectdetectie, uitvoerpaden, metadata, opschoning en beoordeling wilt.
- Je de voorkeur geeft aan een opdrachtinterface boven het schrijven van Python-code.

## Gebruik de Python API wanneer

Kies de Python API wanneer je eigen code de workflow moet aansturen.

De API is handig voor applicaties, automatiseringsscripts, notebooks, services en aangepaste pipelines. Je kunt ermee low-level API's voor inhoudsvertaling aanroepen voor afzonderlijke bestanden, of dezelfde orkestratie op repositoryniveau uitvoeren als de CLI.

Vertaal één Markdown-document en bepaal waar je het wilt opslaan:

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

Voer een vertaling van een repository uit vanuit Python:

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

Geschikt als:

- Je applicatie al bestanden, buffers, notebooks of afbeeldingsbytes leest.
- Je aangepaste validatie, opslag, logging, nieuwe pogingen of goedkeuringsworkflows nodig hebt.
- Je één document, notebook of afbeelding wilt vertalen zonder een volledige repository te verwerken.
- Je een repository wilt vertalen, maar vanuit Python-automatisering in plaats van met een shell-opdracht.

## Gebruik de MCP-server wanneer

Kies de MCP-server wanneer een agent, editor of MCP-compatibele client Co-op Translator-tools moet aanroepen.

In de normale lokale configuratie houdt de gebruiker een server niet handmatig draaiende. De MCP-client start `co-op-translator-mcp` de server `stdio` wanneer de tools nodig zijn.

Voorbeelden van gebruikersverzoeken die een agent kan afhandelen:

- "Vertaal dit Markdown-bestand naar het Koreaans en behoud de links."
- "Vertaal dit Markdown-bestand naar het Koreaans met de MCP-workflow met ondersteuning van een agent, en gebruik je eigen model voor de vertaalde delen."
- "Vertaal dit notebook naar het Koreaans, behoud de codecellen en gebruik Co-op Translator MCP om het notebook opnieuw samen te stellen."
- "Vertaal de tekst in deze afbeelding naar het Japans en sla het resultaat op."
- "Voer een proefvertaling van een repository naar het Spaans uit en vertel me wat er zou veranderen."
- "Controleer of de Koreaanse vertaling actueel is."

Voor Markdown en notebooks kan MCP in twee modi werken:

| Modus | Gebruiken wanneer | Belangrijkste tools |
| --- | --- | --- |
| Met ondersteuning van een agent | De MCP-hostagent de delen met zijn eigen model moet vertalen, zonder inloggegevens voor een Co-op Translator LLM-provider. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Met provider | Co-op Translator Azure OpenAI, OpenAI of Anthropic rechtstreeks moet aanroepen. | `translate_markdown_content`, `translate_notebook_content` |

Structuur van een MCP-toolaanroep voor Markdown met provider:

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

Structuur van een MCP-toolaanroep voor afbeeldingen:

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

Vertaling van een repository wordt via MCP standaard als proef uitgevoerd:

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

Geschikt als:

- Je workflows voor vertaling in natuurlijke taal binnen een agent of editor wilt.
- Je Markdown of notebooks wilt vertalen waarbij het model van de hostagent voorbereide delen vertaalt.
- Je wilt dat de agent geselecteerde inhoud vertaalt in plaats van een volledige repository.
- Je een goedkeuringsstap wilt voordat wijzigingen in de hele repository worden weggeschreven.
- Je één interface wilt met tools voor Markdown, notebooks, afbeeldingen, beoordeling en het herschrijven van paden.

## Hoe ze samenwerken

De CLI is de beste standaardkeuze voor mensen die repositories vertalen. De Python API is het meest geschikt wanneer je code de workflow beheert. De MCP-server is het meest geschikt wanneer een agent of editor de workflow beheert.

Alle drie de opties gebruiken dezelfde openbare Co-op Translator API. Je kunt dus beginnen met de CLI, later automatiseren met Python en dezelfde mogelijkheden beschikbaar maken voor MCP-clients wanneer je workflows onder aansturing van een agent nodig hebt.
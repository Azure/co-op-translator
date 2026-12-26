# Vælg din arbejdsgang

Co-op Translator kan bruges på tre måder: CLI'en, Python API'et og MCP-serveren. De har de samme oversættelsesfunktioner, men hver især passer til en forskellig arbejdsgang.

Brug denne side, når du skal beslutte, hvor du vil starte.

**Hvis du redigerer oversættelser manuelt:** oversætter standardarbejdsgangene for CLI og Actions ændrede kildefiler i deres helhed igen, så din formulering i disse filer kan blive overskrevet. Gennemse ændringerne, før du accepterer en opdatering. Hvis du vil bevare accepterede ændringer på Markdown-blokniveau, skal du bruge den valgfrie [udbyder af oversættelsestilstand i Python API'et](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Hurtig beslutning

| Hvis du vil... | Brug | Start her |
| --- | --- | --- |
| Oversætte eller gennemgå et repository fra en terminal | CLI | [CLI-reference](cli.md) |
| Tilføje oversættelse til et Python-script, en tjeneste, en notebook eller et CI-job | Python API | [Python API](api.md) |
| Lade en AI-agent oversætte eller synkronisere dokumentationen i et repository | Agentfærdighed | [Arbejdsgang for AI-agent](agents.md) |
| Lade en editor eller MCP-kompatibel klient kalde oversættelsesværktøjer | MCP-server | [MCP-server](mcp.md) |
| Oversætte et enkelt Markdown-dokument, en notebook eller et billede, som din app allerede har indlæst | Python API eller MCP-server | [Python API](api.md) eller [MCP-server](mcp.md) |
| Oversætte et helt repository med standardmapper til output og metadata | CLI eller `run_translation` | [CLI-reference](cli.md) eller [Python API](api.md) |

## Brug CLI'en, når

Vælg CLI'en, når en person eller et CI-job styrer oversættelsen af et repository fra en shell.

CLI'en er den mest direkte løsning, når du vil have Co-op Translator til at finde projektfiler, oprette oversatte outputfiler, bevare projektets struktur, opdatere metadata og køre gennemgangskommandoer.

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

Dette eksempel oversætter Markdown-filer og notebooks. Tilføj `-img` kun efter konfiguration af [en billedudbyder](configuration.md#azure-ai-vision). Følg vejledningen i [Din første oversættelse](first-translation.md).

Velegnet, når:

- Du oversætter et repository fra din terminal.
- Du ønsker en gentagelig kommando til CI- eller release-arbejdsgange.
- Du ønsker indbygget projektsøgning, outputstier, metadata, oprydning og gennemgang.
- Du foretrækker en kommandogrænseflade frem for at skrive Python-kode.

## Brug Python API'et, når

Vælg Python API'et, når din egen kode skal styre arbejdsgangen.

API'et er nyttigt til applikationer, automatiseringsscripts, notebooks, tjenester og brugerdefinerede pipelines. Det lader dig kalde API'er på lavt niveau til oversættelse af indhold i individuelle filer eller køre den samme orkestrering på repository-niveau, som CLI'en bruger.

Oversæt et enkelt Markdown-dokument, og vælg, hvor det skal gemmes:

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

Kør en oversættelse af et repository fra Python:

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

Velegnet, når:

- Din applikation allerede læser filer, buffere, notebooks eller billedbytes.
- Du har brug for brugerdefineret validering, lagring, logning, nye forsøg eller godkendelsesforløb.
- Du vil oversætte et enkelt dokument, en notebook eller et billede uden at behandle et helt repository.
- Du vil oversætte et repository, men fra Python-automatisering i stedet for en shell-kommando.

## Brug MCP-serveren, når

Vælg MCP-serveren, når en agent, editor eller MCP-kompatibel klient skal kalde Co-op Translator-værktøjer.

I den almindelige lokale opsætning behøver brugeren ikke selv at holde en server kørende. MCP-klienten starter `co-op-translator-mcp` via `stdio` når den har brug for værktøjerne.

Eksempler på brugerforespørgsler, som en agent kunne håndtere:

- "Oversæt denne Markdown-fil til koreansk, og sørg for, at linkene stadig fungerer."
- "Oversæt denne Markdown-fil til koreansk med den agentunderstøttede MCP-arbejdsgang, og brug din egen model til de oversatte tekststykker."
- "Oversæt denne notebook til koreansk, bevar kodecellerne, og brug Co-op Translator MCP til at genskabe notebooken."
- "Oversæt teksten i dette billede til japansk, og gem resultatet."
- "Foretag en dry-run af oversættelsen af et repository til spansk, og fortæl mig, hvad der ville blive ændret."
- "Gennemgå, om det koreanske oversættelsesoutput er opdateret."

For Markdown og notebooks kan MCP fungere i to tilstande:

| Tilstand | Bruges når | Primære værktøjer |
| --- | --- | --- |
| Agentunderstøttet | MCP-værtens agent skal oversætte tekststykker med sin egen model uden legitimationsoplysninger til Co-op Translators LLM-udbyder. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Udbyderunderstøttet | Co-op Translator skal kalde Azure OpenAI, OpenAI eller Anthropic direkte. | `translate_markdown_content`, `translate_notebook_content` |

Format for MCP-værktøjskald med udbyderunderstøttelse for Markdown:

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

Format for MCP-værktøjskald til billeder:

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

Oversættelse af et repository udføres som dry-run som standard via MCP:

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

Velegnet, når:

- Du ønsker arbejdsgange til oversættelse med naturligt sprog i en agent eller editor.
- Du ønsker oversættelse af Markdown eller notebooks, hvor værtsagentens model oversætter de forberedte tekststykker.
- Du vil have agenten til at oversætte udvalgt indhold i stedet for et helt repository.
- Du ønsker et godkendelsestrin, før ændringer skrives til hele repository'et.
- Du ønsker én grænseflade, der giver adgang til værktøjer til Markdown, notebooks, billeder, gennemgang og omskrivning af stier.

## Sådan passer de sammen

CLI'en er det bedste standardvalg for folk, der oversætter repositories. Python API'et er bedst, når din kode styrer arbejdsgangen. MCP-serveren er bedst, når en agent eller editor styrer arbejdsgangen.

Alle tre muligheder bruger den samme offentlige Co-op Translator API, så du kan starte med CLI'en, automatisere med Python senere og give MCP-klienter adgang til de samme funktioner, når du får brug for agentstyrede arbejdsgange.
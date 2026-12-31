# Velg arbeidsflyten din

Co-op Translator kan brukes på tre måter: CLI, Python API og MCP-serveren. De har de samme oversettelsesfunksjonene, men passer til ulike arbeidsflyter.

Bruk denne siden når du skal bestemme hvor du vil begynne.

**Hvis du redigerer oversettelser manuelt:** oversetter standardarbeidsflytene for CLI og Actions endrede kildefiler på nytt i sin helhet, så formuleringene dine i disse filene kan bli overskrevet. Se gjennom diffen før du godtar en oppdatering. For å bevare godkjente endringer på Markdown-blokknivå kan du bruke den valgfrie [leverandøren for oversettelsestilstand i Python API](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Rask beslutningshjelp

| Hvis du vil … | Bruk | Begynn her |
| --- | --- | --- |
| Oversette eller gjennomgå et repositorium fra en terminal | CLI | [CLI-referanse](cli.md) |
| Legge til oversettelse i et Python-skript, en tjeneste, en notatblokk eller en CI-jobb | Python API | [Python API](api.md) |
| La en AI-agent oversette eller synkronisere dokumentasjon i et repositorium | Agentferdighet | [Arbeidsflyt for AI-agent](agents.md) |
| La en editor eller MCP-kompatibel klient bruke oversettelsesverktøy | MCP-server | [MCP-server](mcp.md) |
| Oversette ett Markdown-dokument, én notatblokk eller ett bilde som appen din allerede har lastet inn | Python API eller MCP-server | [Python API](api.md) eller [MCP-server](mcp.md) |
| Oversette et helt repositorium med standardmapper for utdata og metadata | CLI eller `run_translation` | [CLI-referanse](cli.md) eller [Python API](api.md) |

## Bruk CLI når

Velg CLI når en person eller CI-jobb styrer oversettelsen av et repositorium fra et skall.

CLI er den mest direkte løsningen når du vil at Co-op Translator skal finne prosjektfiler, opprette oversatte utdata, bevare prosjektstrukturen, oppdatere metadata og kjøre gjennomgangskommandoer.

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

Dette eksemplet oversetter Markdown og notatblokker. Legg til `-img` bare etter at du har konfigurert [en bildeleverandør](configuration.md#azure-ai-vision). Følg [Din første oversettelse](first-translation.md).

Passer godt når:

- Du oversetter et repositorium fra terminalen.
- Du vil ha en kommando som kan gjentas i CI- eller utgivelsesarbeidsflyter.
- Du vil ha innebygd prosjektoppdagelse, utdatabaner, metadata, opprydding og gjennomgang.
- Du foretrekker et kommandolinjegrensesnitt fremfor å skrive Python-kode.

## Bruk Python API når

Velg Python API når din egen kode skal styre arbeidsflyten.

API-et er nyttig for applikasjoner, automatiseringsskript, notatblokker, tjenester og tilpassede datapipelines. Det lar deg kalle API-er for oversettelse av innhold på lavt nivå for enkeltfiler, eller kjøre den samme orkestreringen på repositorienivå som CLI bruker.

Oversett ett Markdown-dokument og bestem hvor det skal lagres:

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

Kjør en oversettelse av et repositorium fra Python:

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

Passer godt når:

- Applikasjonen din leser allerede filer, buffere, notatblokker eller bildedata.
- Du trenger egendefinert validering, lagring, logging, nye forsøk eller godkjenningsflyter.
- Du vil oversette ett dokument, én notatblokk eller ett bilde uten å behandle et helt repositorium.
- Du vil oversette et repositorium, men bruke Python-automatisering i stedet for en skallkommando.

## Bruk MCP-serveren når

Velg MCP-serveren når en agent, editor eller MCP-kompatibel klient skal bruke Co-op Translator-verktøy.

I et vanlig lokalt oppsett trenger ikke brukeren å holde en server i gang manuelt. MCP-klienten starter `co-op-translator-mcp` over `stdio` når den trenger verktøyene.

Eksempler på forespørsler en agent kan håndtere:

- «Oversett denne Markdown-filen til koreansk, og sørg for at lenkene fortsatt er riktige.»
- «Oversett denne Markdown-filen til koreansk med den agentassisterte MCP-arbeidsflyten, og bruk din egen modell til å oversette tekstbitene.»
- «Oversett denne notatblokken til koreansk, bevar kodecellene, og bruk Co-op Translator MCP til å sette sammen notatblokken på nytt.»
- «Oversett teksten i dette bildet til japansk, og lagre resultatet.»
- «Kjør en prøveoversettelse av et repositorium til spansk, og fortell meg hva som ville blitt endret.»
- «Kontroller om den koreanske oversettelsen er oppdatert.»

For Markdown og notatblokker kan MCP brukes i to moduser:

| Modus | Bruk når | Viktigste verktøy |
| --- | --- | --- |
| Agentassistert | MCP-vertsagenten skal oversette tekstbiter med sin egen modell, uten påloggingsinformasjon for Co-op Translator LLM-leverandører. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Leverandørbasert | Co-op Translator skal kalle Azure OpenAI, OpenAI eller Anthropic direkte. | `translate_markdown_content`, `translate_notebook_content` |

Format for MCP-verktøykall med Markdown via leverandør:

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

Format for MCP-verktøykall med bilder:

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

Oversettelse av repositorier kjøres som standard som prøvekjøring gjennom MCP:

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

Passer godt når:

- Du vil ha oversettelsesarbeidsflyter med naturlig språk i en agent eller editor.
- Du vil oversette Markdown eller notatblokker der vertsagentens modell oversetter klargjorte tekstbiter.
- Du vil at agenten skal oversette valgt innhold i stedet for et helt repositorium.
- Du vil ha et godkjenningstrinn før endringer skrives på tvers av hele repositoriet.
- Du vil ha ett grensesnitt som gir tilgang til verktøy for Markdown, notatblokker, bilder, gjennomgang og omskriving av baner.

## Slik passer de sammen

CLI er det beste standardvalget for mennesker som oversetter repositorier. Python API passer best når koden din styrer arbeidsflyten. MCP-serveren passer best når en agent eller editor styrer arbeidsflyten.

Alle de tre metodene bruker det samme offentlige Co-op Translator API-et, så du kan begynne med CLI, automatisere med Python senere og gjøre de samme funksjonene tilgjengelige for MCP-klienter når du trenger agentstyrte arbeidsflyter.
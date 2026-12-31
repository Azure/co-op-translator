# Välj ditt arbetsflöde

Co-op Translator kan användas på tre sätt: CLI:t, Python API:t och MCP-servern. De har samma översättningsfunktioner, men passar för olika arbetsflöden.

Använd den här sidan när du ska bestämma var du ska börja.

**Om du redigerar översättningar manuellt:** översätter de vanliga CLI- och Actions-arbetsflödena som standard om ändrade källfiler i sin helhet, så dina formuleringar i dessa filer kan skrivas över. Granska diffen innan du godkänner en uppdatering. Om du vill bevara godkända ändringar på blocknivå i Markdown använder du den valfria [tillståndsleverantören för Python API-översättning](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Snabbval

| Om du vill... | Använd | Börja här |
| --- | --- | --- |
| Översätta eller granska ett arkiv från en terminal | CLI | [CLI-referens](cli.md) |
| Lägga till översättning i ett Python-skript, en tjänst, en notebook eller ett CI-jobb | Python API | [Python API](api.md) |
| Låta en AI-agent översätta eller synkronisera dokumentation i ett arkiv | Agentfärdighet | [AI-agentarbetsflöde](agents.md) |
| Låta en redigerare eller MCP-kompatibel klient anropa översättningsverktyg | MCP-server | [MCP-server](mcp.md) |
| Översätta ett enskilt Markdown-dokument, en notebook eller en bild som appen redan har läst in | Python API eller MCP-server | [Python API](api.md) eller [MCP-server](mcp.md) |
| Översätta ett helt arkiv med standardmappar för utdata och metadata | CLI eller `run_translation` | [CLI-referens](cli.md) eller [Python API](api.md) |

## Använd CLI:t när

Välj CLI:t när en person eller ett CI-jobb styr översättningen av arkivet från ett skal.

CLI:t är den enklaste vägen när du vill att Co-op Translator ska hitta projektfiler, skapa översatta utdata, bevara projektstrukturen, uppdatera metadata och köra granskningskommandon.

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

Det här exemplet översätter Markdown och notebooks. Lägg till `-img` först efter att du har konfigurerat [en bildleverantör](configuration.md#azure-ai-vision). Följ anvisningarna i [Din första översättning](first-translation.md).

Passar bra när:

- Du översätter ett arkiv från terminalen.
- Du vill ha ett repeterbart kommando för CI- eller release-arbetsflöden.
- Du vill ha inbyggd projektdetektering, utdatasökvägar, metadata, rensning och granskning.
- Du föredrar ett kommandogränssnitt framför att skriva Python-kod.

## Använd Python API:t när

Välj Python API:t när din egen kod ska styra arbetsflödet.

API:t är användbart för appar, automatiseringsskript, notebooks, tjänster och anpassade pipelines. Det låter dig anropa lågnivå-API:er för innehållsöversättning av enskilda filer eller köra samma orkestrering på arkivnivå som CLI:t använder.

Översätt ett enskilt Markdown-dokument och bestäm var det ska sparas:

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

Kör en översättning av ett arkiv från Python:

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

Passar bra när:

- Din app redan läser filer, buffertar, notebooks eller bilddata.
- Du behöver anpassad validering, lagring, loggning, omförsök eller godkännandeflöden.
- Du vill översätta ett enskilt dokument, en notebook eller en bild utan att bearbeta ett helt arkiv.
- Du vill översätta ett arkiv, men använda Python-automatisering i stället för ett skalkommando.

## Använd MCP-servern när

Välj MCP-servern när en agent, redigerare eller MCP-kompatibel klient ska anropa Co-op Translator-verktyg.

I den vanliga lokala konfigurationen behöver användaren inte hålla en server igång manuellt. MCP-klienten startar `co-op-translator-mcp` via `stdio` när den behöver verktygen.

Exempel på användarbegäranden som en agent kan hantera:

- ”Översätt den här Markdown-filen till koreanska och se till att länkarna förblir korrekta.”
- ”Översätt den här Markdown-filen till koreanska med MCP-arbetsflödet med agentstöd, och använd din egen modell för de översatta textavsnitten.”
- ”Översätt den här notebooken till koreanska, bevara kodcellerna och använd Co-op Translator MCP för att återskapa notebooken.”
- ”Översätt texten i den här bilden till japanska och spara resultatet.”
- ”Gör en torrkörning av en arkivöversättning till spanska och berätta vad som skulle ändras.”
- ”Kontrollera om den koreanska översättningen är uppdaterad.”

För Markdown och notebooks kan MCP användas i två lägen:

| Läge | Använd när | Huvudverktyg |
| --- | --- | --- |
| Med agentstöd | MCP-värdens agent ska översätta textavsnitt med sin egen modell, utan autentiseringsuppgifter för Co-op Translators LLM-leverantörer. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Med leverantör | Co-op Translator ska anropa Azure OpenAI, OpenAI eller Anthropic direkt. | `translate_markdown_content`, `translate_notebook_content` |

Format för anrop av MCP-verktyg för Markdown med leverantörsstöd:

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

Format för anrop av MCP-verktyg för bilder:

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

Översättning av arkiv körs som standard i torrkörningsläge via MCP:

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

Passar bra när:

- Du vill ha arbetsflöden för översättning med naturligt språk i en agent eller redigerare.
- Du vill översätta Markdown eller notebooks där värdagentens modell översätter förberedda textavsnitt.
- Du vill att agenten ska översätta utvalt innehåll i stället för ett helt arkiv.
- Du vill ha ett godkännandesteg innan ändringar skrivs till hela arkivet.
- Du vill ha ett enda gränssnitt med verktyg för Markdown, notebooks, bilder, granskning och omskrivning av sökvägar.

## Så hänger de ihop

CLI:t är det bästa standardvalet för människor som översätter arkiv. Python API:t passar bäst när din kod styr arbetsflödet. MCP-servern passar bäst när en agent eller redigerare styr arbetsflödet.

Alla tre vägarna använder samma publika Co-op Translator API, så du kan börja med CLI:t, automatisera med Python senare och göra samma funktioner tillgängliga för MCP-klienter när du behöver agentstyrda arbetsflöden.
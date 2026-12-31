# Vyberte si pracovní postup

Co-op Translator lze používat třemi způsoby: prostřednictvím CLI, Python API a serveru MCP. Všechny nabízejí stejné možnosti překladu, ale každý se hodí pro jiný pracovní postup.

Tuto stránku použijte, když se rozhodujete, kde začít.

**Pokud překlady upravujete ručně:** výchozí pracovní postupy CLI a Actions znovu překládají celé změněné zdrojové soubory, takže vaše formulace v těchto souborech mohou být přepsány. Před přijetím aktualizace zkontrolujte rozdíly. Chcete-li u Markdownu zachovat přijaté úpravy na úrovni bloků, použijte volitelný [poskytovatel stavu překladu Python API](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Rychlé rozhodnutí

| Pokud chcete… | Použijte | Začněte zde |
| --- | --- | --- |
| Překládat nebo kontrolovat repozitář z terminálu | CLI | [Referenční příručka CLI](cli.md) |
| Přidat překlad do skriptu Pythonu, služby, notebooku nebo úlohy CI | Python API | [Python API](api.md) |
| Nechat AI agenta překládat nebo synchronizovat dokumentaci repozitáře | Dovednost agenta | [Pracovní postup s AI agentem](agents.md) |
| Nechat editor nebo klienta kompatibilního s MCP volat překladové nástroje | Server MCP | [Server MCP](mcp.md) |
| Přeložit jeden dokument Markdown, notebook nebo obrázek, který už vaše aplikace načetla | Python API nebo server MCP | [Python API](api.md) nebo [Server MCP](mcp.md) |
| Přeložit celý repozitář se standardními výstupními složkami a metadaty | CLI nebo `run_translation` | [Referenční příručka CLI](cli.md) nebo [Python API](api.md) |

## Kdy použít CLI

CLI zvolte, když překlad repozitáře z prostředí shellu řídí člověk nebo úloha CI.

CLI je nejpřímější cesta, pokud chcete, aby Co-op Translator vyhledal soubory projektu, vytvořil přeložené výstupy, zachoval strukturu projektu, aktualizoval metadata a spouštěl kontrolní příkazy.

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

Tento příklad překládá Markdown a notebooky. Přidejte `-img` až po nakonfigurování [poskytovatele obrázků](configuration.md#azure-ai-vision). Při prvním překladu pouze Markdownu postupujte podle pokynů v části [Váš první překlad](first-translation.md).

Vhodné pro případy, kdy:

- Překládáte repozitář z terminálu.
- Chcete opakovatelný příkaz pro pracovní postupy CI nebo vydávání verzí.
- Chcete vestavěné vyhledávání souborů projektu, výstupní cesty, metadata, čištění a kontrolu.
- Dáváte přednost rozhraní příkazového řádku před psaním kódu v Pythonu.

## Kdy použít Python API

Python API zvolte, když má pracovní postup řídit váš vlastní kód.

API se hodí pro aplikace, automatizační skripty, notebooky, služby a vlastní kanály zpracování. Umožňuje volat nízkoúrovňová API pro překlad obsahu jednotlivých souborů nebo spustit stejnou orchestraci na úrovni repozitáře jako v CLI.

Přeložte jeden dokument Markdown a určete, kam ho uložit:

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

Spusťte překlad repozitáře z Pythonu:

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

Vhodné pro případy, kdy:

- Vaše aplikace už čte soubory, vyrovnávací paměti, notebooky nebo bajty obrázků.
- Potřebujete vlastní ověřování, ukládání, protokolování, opakování pokusů nebo schvalovací postupy.
- Chcete přeložit jeden dokument, notebook nebo obrázek, aniž byste zpracovávali celý repozitář.
- Chcete překládat repozitář, ale pomocí automatizace v Pythonu místo příkazu v shellu.

## Kdy použít server MCP

Server MCP zvolte, když mají nástroje Co-op Translator volat agent, editor nebo klient kompatibilní s MCP.

Při běžném místním nastavení uživatel nemusí server ručně udržovat spuštěný. Klient MCP jej spustí `co-op-translator-mcp` podle potřeby `stdio` při použití nástrojů.

Příklady požadavků uživatele, které by agent mohl zpracovat:

- „Přelož tento soubor Markdown do korejštiny a zachovej správnost odkazů.“
- „Přelož tento soubor Markdown do korejštiny pomocí pracovního postupu MCP s asistencí agenta a pro přeložené části použij vlastní model.“
- „Přelož tento notebook do korejštiny, zachovej buňky s kódem a k opětovnému sestavení notebooku použij Co-op Translator MCP.“
- „Přelož text na tomto obrázku do japonštiny a ulož výsledek.“
- „Proveď zkušební překlad repozitáře do španělštiny a řekni mi, co by se změnilo.“
- „Zkontroluj, zda je výstup korejského překladu aktuální.“

MCP může pro Markdown a notebooky pracovat ve dvou režimech:

| Režim | Použijte, když | Hlavní nástroje |
| --- | --- | --- |
| S asistencí agenta | Hostitelský agent MCP má překládat části pomocí vlastního modelu, bez přihlašovacích údajů k poskytovateli LLM Co-op Translator. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| S využitím poskytovatele | Co-op Translator má volat přímo Azure OpenAI, OpenAI nebo Anthropic. | `translate_markdown_content`, `translate_notebook_content` |

Struktura volání nástroje MCP pro Markdown s využitím poskytovatele:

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

Struktura volání obrazového nástroje MCP:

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

Překlad repozitáře prostřednictvím MCP se ve výchozím nastavení provádí nanečisto:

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

Vhodné pro případy, kdy:

- Chcete používat překladové pracovní postupy v přirozeném jazyce v agentovi nebo editoru.
- Chcete překládat Markdown nebo notebooky, přičemž připravené části přeloží model hostitelského agenta.
- Chcete, aby agent překládal vybraný obsah místo celého repozitáře.
- Chcete schvalovací krok před zápisy do celého repozitáře.
- Chcete jedno rozhraní zpřístupňující nástroje pro Markdown, notebooky, obrázky, kontrolu a přepisování cest.

## Jak spolu souvisejí

CLI je nejlepší výchozí volbou pro lidi, kteří překládají repozitáře. Python API je nejlepší, když pracovní postup řídí váš kód. Server MCP je nejlepší, když pracovní postup řídí agent nebo editor.

Všechny tři možnosti používají stejné veřejné API Co-op Translator, takže můžete začít s CLI, později automatizovat pomocí Pythonu a v případě potřeby zpřístupnit stejné možnosti klientům MCP pro pracovní postupy řízené agentem.
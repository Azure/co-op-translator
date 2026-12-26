# Vyberte si pracovný postup

Co-op Translator môžete používať tromi spôsobmi: cez CLI, Python API a server MCP. Všetky ponúkajú rovnaké možnosti prekladu, ale každý z nich sa hodí na iný pracovný postup.

Túto stránku použite pri rozhodovaní, kde začať.

**Ak ručne upravujete preklady:** predvolené pracovné postupy CLI a Actions pri zmene zdrojových súborov prekladajú celý súbor znova, takže vaše formulácie v týchto súboroch môžu byť prepísané. Pred prijatím aktualizácie skontrolujte rozdiely. Ak chcete v Markdown súboroch zachovať prijaté úpravy na úrovni blokov, použite voliteľného [poskytovateľa stavu prekladu v Python API](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Rýchle rozhodnutie

| Ak chcete... | Použite | Začnite tu |
| --- | --- | --- |
| Prekladať alebo kontrolovať repozitár z terminálu | CLI | [Referenčná príručka CLI](cli.md) |
| Pridať preklad do skriptu v Pythone, služby, zápisníka alebo úlohy CI | Python API | [Python API](api.md) |
| Umožniť agentovi AI prekladať dokumentáciu repozitára alebo synchronizovať jej preklady | Zručnosť agenta | [Pracovný postup s agentom AI](agents.md) |
| Umožniť editoru alebo klientovi kompatibilnému s MCP volať prekladateľské nástroje | Server MCP | [Server MCP](mcp.md) |
| Preložiť jeden dokument Markdown, zápisník alebo obrázok, ktorý už vaša aplikácia načítala | Python API alebo server MCP | [Python API](api.md) alebo [Server MCP](mcp.md) |
| Preložiť celý repozitár pomocou štandardných výstupných priečinkov a metadát | CLI alebo `run_translation` | [Referenčná príručka CLI](cli.md) alebo [Python API](api.md) |

## Kedy použiť CLI

CLI si vyberte, keď preklad repozitára zo shellu riadi človek alebo úloha CI.

CLI je najpriamejšia cesta, ak chcete, aby Co-op Translator našiel súbory projektu, vytvoril ich preložené verzie, zachoval štruktúru projektu, aktualizoval metadáta a spúšťal príkazy na kontrolu.

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

Tento príklad prekladá súbory Markdown a zápisníky. Pridajte `-img` až po nakonfigurovaní [poskytovateľa obrázkov](configuration.md#azure-ai-vision). Ak chcete pri prvom spustení prekladať iba Markdown, postupujte podľa návodu [Váš prvý preklad](first-translation.md).

Vhodné, ak:

- Prekladáte repozitár z terminálu.
- Chcete opakovateľný príkaz pre pracovné postupy CI alebo vydávania.
- Chcete vstavané vyhľadávanie súborov projektu, výstupné cesty, metadáta, čistenie a kontrolu.
- Uprednostňujete príkazové rozhranie pred písaním kódu v Pythone.

## Kedy použiť Python API

Python API si vyberte, keď má pracovný postup závisieť od vášho vlastného kódu.

API sa hodí pre aplikácie, automatizačné skripty, zápisníky, služby a vlastné kanály spracovania. Umožňuje vám volať nízkoúrovňové API na preklad obsahu jednotlivých súborov alebo spustiť orchestráciu na úrovni repozitára, ktorú používa aj CLI.

Preložte jeden dokument Markdown a určite, kam ho uložiť:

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

Spustite preklad repozitára z Pythonu:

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

Vhodné, ak:

- Vaša aplikácia už číta súbory, buffery, zápisníky alebo bajty obrázkov.
- Potrebujete vlastnú validáciu, úložisko, zaznamenávanie, opakovanie pokusov alebo schvaľovacie postupy.
- Chcete preložiť jeden dokument, zápisník alebo obrázok bez spracovania celého repozitára.
- Chcete prekladať repozitár, ale pomocou automatizácie v Pythone namiesto príkazu shellu.

## Kedy použiť server MCP

Server MCP si vyberte, keď majú nástroje Co-op Translator volať agent, editor alebo klient kompatibilný s MCP.

V bežnom lokálnom nastavení používateľ nemusí server spúšťať ručne. Klient MCP ho spustí `co-op-translator-mcp` cez `stdio` vždy, keď potrebuje tieto nástroje.

Príklady požiadaviek používateľa, ktoré by agent mohol spracovať:

- „Prelož tento súbor Markdown do kórejčiny a zachovaj správnosť odkazov.“
- „Prelož tento súbor Markdown do kórejčiny pomocou pracovného postupu MCP s podporou agenta a na preklad jednotlivých častí použi svoj vlastný model.“
- „Prelož tento zápisník do kórejčiny, zachovaj bunky s kódom a na opätovné zostavenie zápisníka použi MCP Co-op Translator.“
- „Prelož text na tomto obrázku do japončiny a ulož výsledok.“
- „Vykonaj skúšobný preklad repozitára do španielčiny a povedz mi, čo by sa zmenilo.“
- „Skontroluj, či je kórejský preklad aktuálny.“

Pri súboroch Markdown a zápisníkoch môže MCP pracovať v dvoch režimoch:

| Režim | Použiť, keď | Hlavné nástroje |
| --- | --- | --- |
| S podporou agenta | Agent hostiteľa MCP má prekladať jednotlivé časti pomocou vlastného modelu bez prihlasovacích údajov k poskytovateľovi LLM v Co-op Translator. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| S podporou poskytovateľa | Co-op Translator má priamo volať Azure OpenAI, OpenAI alebo Anthropic. | `translate_markdown_content`, `translate_notebook_content` |

Formát volania nástroja MCP na prácu so súbormi Markdown s podporou poskytovateľa:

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

Formát volania obrazového nástroja MCP:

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

Preklad repozitára cez MCP sa predvolene vykonáva v skúšobnom režime:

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

Vhodné, ak:

- Chcete používať prekladateľské pracovné postupy v prirodzenom jazyku priamo v agentovi alebo editore.
- Chcete prekladať súbory Markdown alebo zápisníky, pričom pripravené časti prekladá model agenta hostiteľa.
- Chcete, aby agent preložil vybraný obsah namiesto celého repozitára.
- Pred zápisom zmien do celého repozitára chcete krok schválenia.
- Chcete jedno rozhranie, ktoré poskytuje nástroje na prácu so súbormi Markdown, zápisníkmi a obrázkami, kontrolu a prepisovanie ciest.

## Ako do seba zapadajú

CLI je najlepšou predvolenou voľbou pre ľudí, ktorí prekladajú repozitáre. Python API je najvhodnejšie, keď pracovný postup riadi váš kód. Server MCP je najvhodnejší, keď pracovný postup riadi agent alebo editor.

Všetky tri možnosti používajú rovnaké verejné API Co-op Translator, takže môžete začať s CLI, neskôr automatizovať pomocou Pythonu a v prípade potreby sprístupniť rovnaké možnosti klientom MCP pre pracovné postupy riadené agentom.
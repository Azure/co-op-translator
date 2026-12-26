# Válassza ki a munkafolyamatát

A Co-op Translator háromféleképpen használható: CLI-vel, Python API-val és MCP-szerverként. Mindhárom ugyanazokat a fordítási képességeket kínálja, de más-más munkafolyamathoz illik.

Ezen az oldalon eldöntheti, hol érdemes kezdenie.

**Ha kézzel szerkeszti a fordításokat:** az alapértelmezett CLI- és Actions-munkafolyamatok a módosult forrásfájlokat teljes egészükben újrafordítják, így ezekben a fájlokban felülírhatják az Ön megfogalmazásait. A frissítés elfogadása előtt tekintse át a különbségeket. Az elfogadott módosítások Markdown-blokkszintű megőrzéséhez használja az opcionális [Python API-fordításiállapot-szolgáltatót](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Gyors döntés

| Ha ezt szeretné... | Használja ezt | Kezdje itt |
| --- | --- | --- |
| Fordítson le vagy nézzen át egy adattárat terminálból | CLI | [CLI-referencia](cli.md) |
| Adjon hozzá fordítást egy Python-szkripthez, szolgáltatáshoz, jegyzetfüzethez vagy CI-feladathoz | Python API | [Python API](api.md) |
| Bízza egy AI-ügynökre az adattár dokumentációjának fordítását vagy szinkronizálását | Ügynökkészség | [AI-ügynök munkafolyamata](agents.md) |
| Tegye lehetővé, hogy egy szerkesztő vagy MCP-kompatibilis kliens meghívja a fordítási eszközöket | MCP-szerver | [MCP-szerver](mcp.md) |
| Fordítson le egy, az alkalmazása által már betöltött Markdown-dokumentumot, jegyzetfüzetet vagy képet | Python API vagy MCP-szerver | [Python API](api.md) vagy [MCP-szerver](mcp.md) |
| Fordítson le egy teljes adattárat szabványos kimeneti mappákkal és metaadatokkal | CLI vagy `run_translation` | [CLI-referencia](cli.md) vagy [Python API](api.md) |

## Mikor használja a CLI-t?

A CLI-t akkor válassza, ha egy személy vagy CI-feladat parancsértelmezőből irányítja az adattár fordítását.

A CLI a legközvetlenebb megoldás, ha azt szeretné, hogy a Co-op Translator felderítse a projektfájlokat, létrehozza a lefordított kimeneteket, megőrizze a projekt elrendezését, frissítse a metaadatokat, és ellenőrzési parancsokat futtasson.

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

Ez a példa Markdown-fájlokat és jegyzetfüzeteket fordít. Adja hozzá a következőt: `-img` csak a beállítás után [egy képszolgáltatót](configuration.md#azure-ai-vision). Ha először csak Markdown-fájlokat szeretne fordítani, kövesse ezt az útmutatót: [Az első fordítás](first-translation.md).

Jól használható, ha:

- Adattárat fordít a terminálból.
- CI- vagy kiadási munkafolyamatokhoz ismételhető parancsra van szüksége.
- Beépített projektfelderítést, kimeneti útvonalakat, metaadatokat, tisztítást és ellenőrzést szeretne.
- A Python-kód írása helyett parancssori felületet részesít előnyben.

## Mikor használja a Python API-t?

A Python API-t akkor válassza, ha a munkafolyamatot a saját kódjával szeretné vezérelni.

Az API alkalmazásokhoz, automatizálási szkriptekhez, jegyzetfüzetekhez, szolgáltatásokhoz és egyéni adatfeldolgozási folyamatokhoz hasznos. Segítségével meghívhatja az egyes fájlok alacsony szintű tartalomfordítási API-jait, vagy futtathatja ugyanazt az adattárszintű vezérlést, mint amit a CLI használ.

Fordítson le egy Markdown-dokumentumot, és határozza meg, hová mentse:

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

Adattárfordítás futtatása Pythonból:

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

Jól használható, ha:

- Az alkalmazása már olvas fájlokat, puffereket, jegyzetfüzeteket vagy képadatokat.
- Egyéni érvényesítésre, tárolásra, naplózásra, újrapróbálkozásokra vagy jóváhagyási folyamatokra van szüksége.
- Egyetlen dokumentumot, jegyzetfüzetet vagy képet szeretne lefordítani teljes adattár feldolgozása nélkül.
- Adattárat szeretne fordítani, de parancsértelmező helyett Python-automatizálással.

## Mikor használja az MCP-szervert?

Az MCP-szervert akkor válassza, ha egy ügynöknek, szerkesztőnek vagy MCP-kompatibilis kliensnek kell meghívnia a Co-op Translator eszközeit.

A szokásos helyi beállításnál a felhasználónak nem kell kézzel folyamatosan futtatnia a szervert. Az MCP-kliens elindítja, `co-op-translator-mcp` amikor `stdio` szüksége van az eszközökre.

Példák azokra a felhasználói kérésekre, amelyeket egy ügynök kezelhet:

- „Fordítsd le ezt a Markdown-fájlt koreaira, és őrizd meg helyesen a hivatkozásokat.”
- „Fordítsd le ezt a Markdown-fájlt koreaira az ügynök által támogatott MCP-munkafolyamattal, a lefordítandó szövegrészekhez pedig használd a saját modelledet.”
- „Fordítsd le ezt a jegyzetfüzetet koreaira, őrizd meg a kódcellákat, és a jegyzetfüzet újbóli összeállításához használd a Co-op Translator MCP-t.”
- „Fordítsd le a képen látható szöveget japánra, és mentsd el az eredményt.”
- „Futtass próbaüzemet a spanyol adattárfordításhoz, és mondd el, mi változna.”
- „Ellenőrizd, hogy naprakész-e a koreai fordítás kimenete.”

Markdown-fájlok és jegyzetfüzetek esetén az MCP két módban működhet:

| Mód | Mikor használja | Fő eszközök |
| --- | --- | --- |
| Ügynök által támogatott | Az MCP-gazdagép ügynöke fordítsa le a szövegrészeket a saját modelljével, a Co-op Translator LLM-szolgáltatójának hitelesítő adatai nélkül. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Szolgáltató által biztosított | A Co-op Translator közvetlenül hívja meg az Azure OpenAI-t, az OpenAI-t vagy az Anthropicot. | `translate_markdown_content`, `translate_notebook_content` |

Az MCP szolgáltató által biztosított Markdown-eszközhívásának formátuma:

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

Az MCP képeszközhívásának formátuma:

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

Az MCP-n keresztüli adattárfordítás alapértelmezés szerint próbaüzemben fut:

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

Jól használható, ha:

- Természetes nyelvű fordítási munkafolyamatokat szeretne használni egy ügynökön vagy szerkesztőn belül.
- Markdown-fájlokat vagy jegyzetfüzeteket szeretne úgy fordítani, hogy az előkészített szövegrészeket a gazdagép ügynökének modellje fordítsa le.
- Azt szeretné, hogy az ügynök a teljes adattár helyett csak a kiválasztott tartalmat fordítsa le.
- Jóváhagyási lépést szeretne az adattár egészét érintő írási műveletek előtt.
- Egyetlen felületet szeretne, amely Markdown-, jegyzetfüzet- és képeszközöket, ellenőrzést és útvonal-átírást is kínál.

## Hogyan illeszkednek egymáshoz?

Az adattárakat fordító embereknek általában a CLI a legjobb választás. A Python API akkor a legjobb, ha a munkafolyamatot a saját kódja vezérli. Az MCP-szerver akkor a legjobb, ha a munkafolyamatot egy ügynök vagy szerkesztő vezérli.

Mindhárom megoldás ugyanazt a nyilvános Co-op Translator API-t használja, így kezdheti a CLI-vel, később automatizálhat Python segítségével, és amikor ügynök által vezérelt munkafolyamatokra van szüksége, ugyanazokat a képességeket MCP-kliensek számára is elérhetővé teheti.
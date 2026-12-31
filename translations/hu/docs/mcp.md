# MCP-kiszolgáló

A Co-op Translator Model Context Protocol-kiszolgálót biztosít az ügynökök, szerkesztők és MCP-kompatibilis kliensek számára.

Az alapértelmezett helyi beállításnál a felhasználóknak nem kell külön, kézzel futtatniuk a kiszolgálót. Beállítják az MCP-klienst, a kliens pedig elindítja `co-op-translator-mcp` automatikusan, ezen keresztül: `stdio` amikor szüksége van a Co-op Translator eszközeire.

Ha a CLI, a Python API és az MCP között választ, kezdje ezzel: [Válassza ki a munkafolyamatot](workflows.md).

Akkor használja az MCP-t, ha azt szeretné, hogy egy ügynök vagy szerkesztő közvetlenül hívja meg a Co-op Translator eszközeit:

| Felhasználói cél | MCP-eszközök |
| --- | --- |
| Egy Markdown-dokumentum, jegyzetfüzet vagy kép lefordítása | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| Markdown- vagy jegyzetfüzet-tartalom fordítása a gazdagép ügynökmodelljével | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| A lefordított Markdown- vagy jegyzetfüzet-hivatkozások átírása a kimeneti útvonal megadása után | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Teljes adattár lefordítása a CLI-hez hasonlóan | `run_translation`, `translate_project` |
| A lefordított kimenet áttekintése LLM-hitelesítő adatok nélkül | `run_review` |
| A képességek és a környezet állapotának ellenőrzése | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

Az MCP-kiszolgáló az itt dokumentált nyilvános Python API-t burkolja: [Python API](api.md). A szolgáltatókra támaszkodó eszközök ugyanazokat a beállított szolgáltatókat használják, mint a CLI és a Python API. Az ügynök által támogatott eszközök előkészítik a darabokat, amelyeket az MCP-gazdagép ügynöke lefordít, majd a Co-op Translator ezekből állítja össze a végleges Markdown- vagy jegyzetfüzet-tartalmat.

## 1. lépés: A Co-op Translator telepítése és konfigurálása

Telepítse a Co-op Translator programot abba a Python-környezetbe, amelyet az MCP-kliens használni fog:

```bash
pip install co-op-translator
```

Ha helyben, ebből az adattárból fejleszt, szerkesszthető módban telepítse a csomagot:

```bash
pip install -e .
```

Válassza ki az MCP-kliens által használandó fordítási módot:

| Mód | Erre használja | Hitelesítő adatok |
| --- | --- | --- |
| Szolgáltatókra támaszkodó | A Co-op Translator meghívja `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`vagy `run_translation`. | A fordításhoz Azure OpenAI-, OpenAI- vagy Anthropic-hozzáférés szükséges. A képek fordításához kép-szolgáltató is szükséges. |
| Ügynök által támogatott | Az MCP-gazdagép ügynöke lefordítja a következő által visszaadott szövegdarabokat: `start_markdown_agent_translation` vagy `start_notebook_agent_translation`. | A Markdown- és jegyzetfüzet-darabokhoz nincs szükség a Co-op Translator LLM-szolgáltatójának hitelesítő adataira. A képek fordítása egyelőre nem támogatott az ügynök által támogatott módban. |

Ha először Markdown- vagy jegyzetfüzet-tartalmat szeretne fordítani egy olyan ügynökön belül, mint a Codex vagy a Claude Code, kezdje az ügynök által támogatott móddal. A szolgáltatókra támaszkodó módot akkor használja, ha azt szeretné, hogy maga a Co-op Translator hívja meg a beállított szolgáltatókat, ha képeket fordít, vagy ha a CLI-hez hasonlóan adattárszintű fordítást végez.

A szolgáltatókra támaszkodó munkafolyamatokhoz konfiguráljon egy szolgáltatót:

```bash
# Azure OpenAI
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# Or OpenAI
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"

# Or Anthropic
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

A képek fordítása alapértelmezés szerint a következőt használja: [GPT-6.1 Terra az Azure OpenAI szolgáltatásban](azure-ai-setup.md#translate-images-with-azure-openai). Ha külön OCR-t szeretne használni, állítsa be a Document Intelligence Read szolgáltatást az alábbiak szerint.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! megjegyzés
    Az ügynök által támogatott mód jelenleg a Markdown- és jegyzetfüzet-Markdown-cellákat kezeli. A képek fordítása továbbra is a kiválasztott képszolgáltatóval működő, szolgáltatókra támaszkodó képfeldolgozási folyamatot használja.

## 2. lépés: Az MCP-kliens konfigurálása

A szokásos helyi `stdio` beállításhoz adja hozzá a Co-op Translator programot az MCP-kliens konfigurációjához. A kliens automatikusan elindítja és leállítja a folyamatot.

Telepített csomag konfigurációja:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "co-op-translator-mcp",
      "args": []
    }
  }
}
```

Forráskód-kivétel konfigurációja Windows rendszeren:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "C:\\Users\\you\\dev\\co-op-translator\\.venv\\Scripts\\python.exe",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "C:\\Users\\you\\dev\\co-op-translator"
    }
  }
}
```

Forráskód-kivétel konfigurációja macOS vagy Linux rendszeren:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "/Users/you/dev/co-op-translator/.venv/bin/python",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "/Users/you/dev/co-op-translator"
    }
  }
}
```

Az MCP-kliens konfigurációjának módosítása után indítsa újra vagy töltse be ismét a klienst, hogy észlelhesse az új kiszolgálót.

## 3. lépés: A kiszolgáló ellenőrzése a kliensben

Kérje meg az MCP-klienst, hogy sorolja fel az elérhető eszközöket, vagy először hívja meg az egyik csak olvasható segédeszközt:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

Hasznos első ellenőrzések:

| Eszköz | Ellenőrzés |
| --- | --- |
| `get_api_overview` | Megerősíti, hogy a kiszolgáló elérhető, és megjeleníti a rendelkezésre álló munkafolyamatokat. |
| `list_supported_languages` | Megerősíti, hogy a csomagolt nyelvi adatok betölthetők. |
| `get_configuration_status` | Ellenőrzi az LLM- és Vision-szolgáltatók elérhetőségét a titkos értékek felfedése nélkül. |

## 4. lépés: Munkafolyamat kiválasztása

### Egyedi fájlok vagy dokumentumok fordítása

Akkor használja a szolgáltatókra támaszkodó tartalmi eszközöket, ha az MCP-kliens már rendelkezik a dokumentum tartalmával vagy egy kép elérési útjával, és azt szeretné, hogy a Co-op Translator hívja meg a beállított fordítási szolgáltatókat.

Markdown esetén:

1. Hívja meg a következőt: `translate_markdown_content` a következővel: `document`, `language_code`, és opcionálisan a következővel: `source_path`.
2. Ha a lefordított eredmény egy Co-op Translator kimeneti elrendezésébe kerül, hívja meg a következőt: `rewrite_markdown_paths`.
3. Hagyja, hogy a kliens írja ki vagy adja vissza a végleges `content`.

Jegyzetfüzetek esetén:

1. Hívja meg a következőt: `translate_notebook_content` jegyzetfüzet-JSON-nal és a következővel: `language_code`.
2. Hívja meg a következőt: `rewrite_notebook_paths` ha a lefordított jegyzetfüzet hivatkozásait egy célútvonalhoz kell igazítani.
3. Írja ki vagy adja vissza a végleges jegyzetfüzet-JSON-t.

Képek esetén:

1. Hívja meg a következőt: `translate_image_content` a következővel: `image_path`, `language_code`, és opcionálisan a következővel: `root_dir` vagy `fast_mode`.
2. Olvassa be a visszaadott `data_base64` és `mime_type`.
3. Ha meg van adva a következő: `output_path` , akkor a lefordított kép is erre az útvonalra lesz mentve.

A tartalmi eszközök nem végeznek projektfelderítést, metaadat-frissítést, jogi nyilatkozatok hozzáadását vagy automatikus útvonal-átírást. Ha azt szeretné, hogy a gazdagép ügynöke a Co-op Translator LLM-szolgáltatójának hitelesítő adatai nélkül fordítsa le a Markdown- vagy jegyzetfüzet-darabokat, használja az alábbi, ügynök által támogatott munkafolyamatot.

### Fordítás a gazdagép ügynökmodelljével

Akkor használja az ügynök által támogatott eszközöket, ha azt szeretné, hogy az MCP-gazdagép ügynöke – például egy kódolási asszisztens – készítse el a fordítást, ahelyett, hogy LLM-szolgáltatót konfigurálna a Co-op Translator számára.

Csevegésalapú MCP-kliensben általában nem kell saját kezűleg megírnia az eszköz JSON-adatait. Kérje meg az ügynököt az ügynök által támogatott munkafolyamat használatára:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

Jegyzetfüzeteknél ugyanezt a mintát használja:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

Ha az MCP-kliens támogatja a kiszolgálói promptokat, használja a következőt: `agent_assisted_markdown_translation_prompt` hogy a kliens betöltse ugyanazokat a munkafolyamat-utasításokat.

Markdown esetén:

1. Hívja meg a következőt: `start_markdown_agent_translation` a következővel: `document`, `language_code`, és opcionálisan a következővel: `source_path`.
2. Fordítsa le az egyes visszaadott darabokat a gazdagép ügynökével, a darabhoz tartozó `prompt`.
3. Hívja meg a következőt: `finish_markdown_agent_translation` az eredeti `job` és a lefordított darabokkal, a következő használatával: `chunk_id` és `translated_text`.
4. Ha a tartalom egy lefordított célútvonalra kerül, hívja meg a következőt: `rewrite_markdown_paths`.

Jegyzetfüzetek esetén:

1. Hívja meg a következőt: `start_notebook_agent_translation` jegyzetfüzet-JSON-nal és a következővel: `language_code`.
2. Fordítsa le az egyes visszaadott darabokat a gazdagép ügynökével.
3. Hívja meg a következőt: `finish_notebook_agent_translation` az eredeti `job` és a lefordított darabokkal.
4. Hívja meg a következőt: `rewrite_notebook_paths` ha a lefordított jegyzetfüzet hivatkozásait a célútvonalhoz kell igazítani.

Az ügynök által támogatott eszközök nem hívják meg a Co-op Translatorban beállított LLM-szolgáltatót. A visszaadott darabok fordításáért a gazdagép ügynöke felel. A Co-op Translator végzi a Markdown-darabokra bontást, a helyőrzők megőrzését, a frontmatter újbóli összeállítását, a jegyzetfüzet-cellák cseréjét és a fordítás utáni normalizálást.

### Teljes adattár fordítása

A következőt használja: `run_translation` ha a felhasználó azt szeretné, hogy a Co-op Translator a következőhöz hasonlóan működjön: `translate` CLI.

Az adattár fordítása alapértelmezés szerint a következőre van beállítva: `dry_run=true` így az ügynök még a fájlok módosítása előtt áttekintheti a feladat hatókörét:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

A `run_translation` eredménye egy `events` tömböt tartalmaz verziózott
`co-op.translation.event.v1` folyamat-eseményekkel. Az MCP-klienseknek olyan mezőket kell használniuk, mint
a `type`, `stage_key`, `completed`, `total`és az `current_path` a rögzített konzolszöveg
feldolgozása helyett. A következő átadásával: `json_events_path` az események egy NDJSON-fájlba is kiírhatók.
oda is kiírja ezeket az eseményeket.

Az írás engedélyezéséhez a hívónak mindkettőt be kell állítania: `dry_run=false` és `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` kompatibilitási álnévként van kitéve a következőhöz: `run_translation`.

### A lefordított kimenet áttekintése

A következőt használja: `run_review` determinista ellenőrzésekhez, amelyekhez nincs szükség LLM- vagy Vision-hitelesítő adatokra:

!!! megjegyzés: „Beta”
    Az MCP elérhetővé teszi a béta `run_review` API-t. Csak olvasási áttekintési munkafolyamatokhoz biztonságosan használható, de az ellenőrzések és a hibák sémái változhatnak.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

Az eredmény tartalmazza a rögzített szöveges kimenetet és – ha rendelkezésre áll – a strukturált áttekintési összefoglalót.

## A kiszolgáló kézi indítása

A kézi indítás elsősorban hibakeresésre vagy a hosszan futó kiszolgálóként működő átviteli módokhoz való.

Az alapértelmezett stdio-kiszolgáló hibakeresése:

```bash
co-op-translator-mcp
```

Futtatás forráskód-kivételből:

```bash
python -m co_op_translator.mcp.server
```

Hosszan futó HTTP- vagy SSE-kiszolgáló indítása:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

Helyi szerkesztő- és ügynökintegrációkhoz inkább a kliens által kezelt `stdio` konfigurációt használja a 2. lépésben.

## Eszközök

| Eszköz | Rendeltetés | Fájlokat ír |
| --- | --- | --- |
| `translate_markdown_content` | Markdown-szöveg fordítása. | Nem |
| `translate_notebook_content` | Markdown-cellák fordítása jegyzetfüzet-JSON-ban. | Nem |
| `translate_image_content` | Szöveg fordítása egy képen, majd base64 képadatok visszaadása. | Nem kötelező, csak akkor, ha `output_path` meg van adva |
| `start_markdown_agent_translation` | Markdown-darabok előkészítése a gazdagép ügynöke általi fordításhoz, a Co-op Translator LLM-hitelesítő adatai nélkül. | Nem |
| `finish_markdown_agent_translation` | Markdown újbóli összeállítása a gazdagép ügynöke által lefordított darabokból. | Nem |
| `start_notebook_agent_translation` | Jegyzetfüzet Markdown-celláinak darabokra bontása a gazdagép ügynöke általi fordításhoz. | Nem |
| `finish_notebook_agent_translation` | Jegyzetfüzet-JSON újbóli összeállítása a gazdagép ügynöke által lefordított darabokból. | Nem |
| `rewrite_markdown_paths` | A Markdown törzsszövegében és frontmatter-részében szereplő útvonalak átírása a lefordított célhoz. | Nem |
| `rewrite_notebook_paths` | Útvonalak átírása a jegyzetfüzet Markdown-celláiban. | Nem |
| `run_translation` | Adattárszintű fordítás futtatása a CLI-hez hasonlóan. | Igen, ha `dry_run=false` és `confirm_write=true` |
| `translate_project` | Kompatibilitási álnév a következőhöz: `run_translation`. | Igen, ha `dry_run=false` és `confirm_write=true` |
| `run_review` | Determinista ellenőrzések futtatása. | Nem |
| `get_configuration_status` | A beállított LLM- és Vision-szolgáltatók jelentése a titkok felfedése nélkül. | Nem |
| `list_supported_languages` | A támogatott célnyelvi kódok felsorolása. | Nem |
| `get_api_overview` | Az elérhető MCP-munkafolyamatok és -eszközök ismertetése. | Nem |

## Erőforrások

| Erőforrás URI-ja | Rendeltetés |
| --- | --- |
| `co-op://api` | A munkafolyamatok és eszközök JSON-áttekintése. |
| `co-op://supported-languages` | A támogatott nyelvi kódok JSON-listája. |
| `co-op://configuration` | A szolgáltatók elérhetőségének titkokat nem tartalmazó JSON-összefoglalója. |

## Promptok

| Prompt | Rendeltetés |
| --- | --- |
| `translate_markdown_document_prompt` | MCP-kliens végigvezetése a tartalom fordításán és az opcionális útvonal-átíráson. |
| `agent_assisted_markdown_translation_prompt` | MCP-kliens végigvezetése a gazdagép ügynöke által végzett Markdown-fordításon, a Co-op Translator LLM-szolgáltatójának hitelesítő adatai nélkül. |
| `translate_repository_prompt` | MCP-kliens végigvezetése az adattár először próbaüzemben történő fordításán. |

## Példák másoláshoz és beillesztéshez

Markdown-tartalom fordítása:

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Hello\n\nWelcome to the course.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

Lefordított Markdown-hivatkozások átírása:

```json
{
  "tool": "rewrite_markdown_paths",
  "arguments": {
    "content": "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
    "source_path": "docs/guide.md",
    "target_path": "translations/ko/docs/guide.md",
    "policy": {
      "language_code": "ko",
      "root_dir": ".",
      "translations_dir": "translations",
      "translated_images_dir": "translated_images",
      "translation_types": ["markdown", "images"]
    }
  }
}
```

Markdown fordítása a gazdagép ügynökmodelljével:

```json
{
  "tool": "start_markdown_agent_translation",
  "arguments": {
    "document": "# Hello\n\nUse `pip install` to get started.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

Miután a gazdagép ügynöke lefordította az összes visszaadott darabot, fejezze be a feladatot a teljes `job` objektummal, amelyet a következő adott vissza: `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

Adattárfordítás előnézete:

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": "ko",
    "root_dir": ".",
    "markdown": true,
    "dry_run": true
  }
}
```

## Hibaelhárítás

| Probléma | Teendő |
| --- | --- |
| Az MCP-kliens nem találja a következőt: `co-op-translator-mcp`. | Használja az abszolút Python-végrehajthatófájl-útvonalat és a `["-m", "co_op_translator.mcp.server"]` forráskód-kivétel konfigurációját. |
| A kiszolgáló szerepel a listán, de a fordítás nem sikerül. | Hívja meg a következőt: `get_configuration_status` és ellenőrizze, hogy elérhető-e LLM-szolgáltató. |
| Markdown- vagy jegyzetfüzet-fordítást szeretne szolgáltatói hitelesítő adatok nélkül. | Használja a következőt: `start_markdown_agent_translation` / `finish_markdown_agent_translation` vagy a jegyzetfüzet megfelelő eszközeit, hogy a gazdagép ügynöke fordítsa le a darabokat. |
| A kép fordítása nem sikerül. | Ellenőrizze a kiválasztott képszolgáltató hitelesítő adatait, és hívja meg a következőt: `get_configuration_status`. |
| Az adattár fordítása nem írja ki a fájlokat. | Állítsa be a következőt: `dry_run=false` és `confirm_write=true` csak a felhasználó kifejezett jóváhagyása után. |
| A kliens konfigurációjának módosításai nem jelennek meg. | Indítsa újra vagy töltse be ismét az MCP-klienst. |

## Biztonsági megjegyzések

- Az MCP-eszközhívásokat a gazdaalkalmazás modellje vezérli, ezért az adattár fordítása alapértelmezés szerint próbaüzemben fut.
- A teljes tárház fordítása sok fájlt hozhat létre, frissíthet vagy távolíthat el. Kérjen kifejezett felhasználói jóváhagyást, mielőtt beállítaná `confirm_write=true`.
- A konfiguráció állapotát lekérdező eszköz soha nem ad vissza API-kulcsokat, végpontokat vagy más titkos értékeket.
- A képfordítás base64-es képadatokat ad vissza. A nagy képek nagy eszközválaszokat eredményezhetnek.
- Az ügynök által támogatott eszközök forráskódrészleteket és promptokat küldenek az MCP-gazdagépnek. Csak olyan tartalommal használja őket, amelynek elküldése a gazdagép ügynökmodelljének a felhasználó számára elfogadható.
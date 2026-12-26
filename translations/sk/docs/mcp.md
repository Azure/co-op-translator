# Server MCP

Co-op Translator obsahuje server Model Context Protocol pre agentov, editory a klientov kompatibilných s MCP.

Pri predvolenom lokálnom nastavení používatelia nemusia samostatný server spúšťať ručne. Nakonfigurujú svojho klienta MCP a klient spustí `co-op-translator-mcp` automaticky cez `stdio` keď potrebuje nástroje Co-op Translator.

Ak sa rozhodujete medzi CLI, Python API a MCP, začnite časťou [Výber pracovného postupu](workflows.md).

MCP použite, keď má agent alebo editor priamo volať Co-op Translator:

| Cieľ používateľa | Nástroje MCP |
| --- | --- |
| Preložiť jeden dokument Markdown, notebook alebo obrázok | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| Preložiť obsah Markdown alebo notebooku pomocou modelu hostiteľského agenta | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Po výbere výstupnej cesty prepísať odkazy v preloženom dokumente Markdown alebo notebooku | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Preložiť celý repozitár ako pomocou CLI | `run_translation`, `translate_project` |
| Skontrolovať preložený výstup bez prihlasovacích údajov k LLM | `run_review` |
| Preskúmať možnosti a stav prostredia | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

Server MCP sprístupňuje to isté verejné Python API, ktoré je zdokumentované v časti [Python API](api.md). Nástroje využívajúce poskytovateľov používajú tých istých nakonfigurovaných poskytovateľov ako CLI a Python API. Nástroje s podporou agenta pripravia časti na preklad hostiteľským agentom MCP a potom pomocou Co-op Translator zostavia výsledný dokument Markdown alebo notebook.

## Krok 1: Inštalácia a konfigurácia Co-op Translator

Nainštalujte Co-op Translator do prostredia Python, ktoré bude používať váš klient MCP:

```bash
pip install co-op-translator
```

Pri lokálnom vývoji z tohto repozitára nainštalujte balík v režime úprav:

```bash
pip install -e .
```

Vyberte režim prekladu, ktorý bude používať váš klient MCP:

| Režim | Použitie | Prihlasovacie údaje |
| --- | --- | --- |
| S poskytovateľom | Co-op Translator volá `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`alebo `run_translation`. | Preklad vyžaduje Azure OpenAI, OpenAI alebo Anthropic. Preklad obrázkov vyžaduje aj poskytovateľa pre obrázky. |
| S podporou agenta | Hostiteľský agent MCP prekladá časti vrátené nástrojom `start_markdown_agent_translation` alebo `start_notebook_agent_translation`. | Pre časti dokumentov Markdown alebo notebookov nie sú potrebné prihlasovacie údaje k poskytovateľovi LLM pre Co-op Translator. Režim s podporou agenta zatiaľ nepokrýva preklad obrázkov. |

Ak začínate s prekladom Markdown alebo notebookov v agentovi, ako je Codex alebo Claude Code, začnite režimom s podporou agenta. Režim s poskytovateľom použite, keď má samotný Co-op Translator volať vašich nakonfigurovaných poskytovateľov, keď prekladáte obrázky alebo keď spúšťate preklad celého repozitára ako pomocou CLI.

Pre pracovné postupy s poskytovateľom nakonfigurujte jedného poskytovateľa:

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

Pre obrázky sa predvolene používa [GPT-6.1 Terra v Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Ak chcete namiesto toho použiť samostatné OCR, nakonfigurujte Document Intelligence Read takto.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! note
    Režim s podporou agenta momentálne pokrýva dokumenty Markdown a bunky Markdown v notebookoch. Preklad obrázkov naďalej používa spracovanie s vybraným poskytovateľom pre obrázky.

## Krok 2: Konfigurácia klienta MCP

Pri bežnom lokálnom nastavení `stdio` pridajte Co-op Translator do konfigurácie klienta MCP. Klient bude proces automaticky spúšťať a zastavovať.

Konfigurácia nainštalovaného balíka:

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

Konfigurácia z lokálnej kópie zdrojového kódu v systéme Windows:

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

Konfigurácia z lokálnej kópie zdrojového kódu v systéme macOS alebo Linux:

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

Po zmene konfigurácie klienta MCP klienta reštartujte alebo znovu načítajte, aby mohol nájsť nový server.

## Krok 3: Overenie servera v klientovi

Požiadajte klienta MCP o zoznam dostupných nástrojov alebo najprv zavolajte jednu z pomocných funkcií iba na čítanie:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

Užitočné úvodné kontroly:

| Nástroj | Čo skontrolovať |
| --- | --- |
| `get_api_overview` | Potvrdzuje dostupnosť servera a zobrazuje dostupné pracovné postupy. |
| `list_supported_languages` | Potvrdzuje, že možno načítať jazykové údaje zahrnuté v balíku. |
| `get_configuration_status` | Potvrdzuje dostupnosť poskytovateľov LLM a Vision bez odhalenia tajných hodnôt. |

## Krok 4: Výber pracovného postupu

### Preklad jednotlivých súborov alebo dokumentov

Nástroje na preklad obsahu s poskytovateľom použite, keď klient MCP už má obsah dokumentu alebo cestu k obrázku a Co-op Translator má volať nakonfigurovaných poskytovateľov prekladu.

Pre Markdown:

1. Zavolajte `translate_markdown_content` s parametrami `document`, `language_code`a voliteľne `source_path`.
2. Ak sa preložený výsledok zapíše do výstupnej štruktúry Co-op Translator, zavolajte `rewrite_markdown_paths`.
3. Nechajte klienta zapísať alebo vrátiť výsledný `content`.

Pre notebooky:

1. Zavolajte `translate_notebook_content` s JSON notebooku a `language_code`.
2. Zavolajte `rewrite_notebook_paths` ak treba upraviť preložené odkazy v notebooku pre cieľovú cestu.
3. Zapíšte alebo vráťte výsledný JSON notebooku.

Pre obrázky:

1. Zavolajte `translate_image_content` s parametrami `image_path`, `language_code`a voliteľne `root_dir` alebo `fast_mode`.
2. Prečítajte vrátené hodnoty `data_base64` a `mime_type`.
3. Ak je zadaný `output_path` preložený obrázok sa uloží aj na túto cestu.

Nástroje na preklad obsahu nevykonávajú vyhľadávanie projektov, aktualizácie metadát, pridávanie vyhlásení o vylúčení zodpovednosti ani automatické prepisovanie ciest. Ak chcete, aby hostiteľský agent preložil časti dokumentov Markdown alebo notebookov bez prihlasovacích údajov k poskytovateľovi LLM pre Co-op Translator, použite nižšie uvedený pracovný postup s podporou agenta.

### Preklad pomocou modelu hostiteľského agenta

Nástroje s podporou agenta použite, keď chcete, aby preložený text vytvoril hostiteľský agent MCP, napríklad asistent na programovanie, namiesto konfigurácie poskytovateľa LLM pre Co-op Translator.

V klientovi MCP založenom na chate zvyčajne nemusíte sami písať JSON pre nástroje. Požiadajte agenta, aby použil pracovný postup s podporou agenta:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

Pre notebooky použite rovnaký postup:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

Ak váš klient MCP podporuje prompty servera, použite `agent_assisted_markdown_translation_prompt` aby klient načítal rovnaké pokyny pre pracovný postup.

Pre Markdown:

1. Zavolajte `start_markdown_agent_translation` s parametrami `document`, `language_code`a voliteľne `source_path`.
2. Preložte každú vrátenú časť v hostiteľskom agentovi podľa pokynov danej časti `prompt`.
3. Zavolajte `finish_markdown_agent_translation` s pôvodným `job` a preloženými časťami pomocou `chunk_id` a `translated_text`.
4. Ak sa obsah zapíše do cieľovej cesty prekladu, zavolajte `rewrite_markdown_paths`.

Pre notebooky:

1. Zavolajte `start_notebook_agent_translation` s JSON notebooku a `language_code`.
2. Preložte každú vrátenú časť v hostiteľskom agentovi.
3. Zavolajte `finish_notebook_agent_translation` s pôvodným `job` a preloženými časťami.
4. Zavolajte `rewrite_notebook_paths` ak treba upraviť preložené odkazy v notebooku pre cieľovú cestu.

Nástroje s podporou agenta nevolajú poskytovateľa LLM nakonfigurovaného v Co-op Translator. Za preklad vrátených častí zodpovedá hostiteľský agent. Co-op Translator zabezpečuje rozdelenie Markdown na časti, zachovanie zástupných symbolov, rekonštrukciu úvodných metadát, nahradenie buniek notebooku a normalizáciu po preklade.

### Preklad celého repozitára

Použite `run_translation` keď používateľ chce, aby sa Co-op Translator správal ako `translate` v CLI.

Preklad repozitára predvolene používa `dry_run=true` aby agent mohol pred zmenami súborov preskúmať rozsah:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

Výsledok `run_translation` obsahuje pole `events` s verziovanými udalosťami priebehu
`co-op.translation.event.v1` . Klienti MCP by mali používať polia
ako napríklad `type`, `stage_key`, `completed`, `total`a `current_path` namiesto
spracovania zachyteného textu konzoly. Odovzdajte `json_events_path` ak chcete tieto udalosti zapísať aj
do súboru NDJSON.

Na povolenie zápisu musí volajúci nastaviť obidve hodnoty `dry_run=false` a `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` je sprístupnený ako alias pre kompatibilitu k `run_translation`.

### Kontrola preloženého výstupu

Použite `run_review` na deterministické kontroly, ktoré nevyžadujú prihlasovacie údaje k LLM ani Vision:

!!! note "Beta"
    MCP sprístupňuje beta verziu `run_review` API. Je bezpečná pre pracovné postupy kontroly iba na čítanie, no kontrolné pravidlá a schémy problémov sa môžu vyvíjať.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

Výsledok obsahuje zachytený textový výstup a štruktúrovaný súhrn kontroly, ak je k dispozícii.

## Ručné spustenie servera

Ručné spustenie je určené najmä na ladenie alebo pre transporty, ktoré sa správajú ako dlhodobo bežiace servery.

Ladenie predvoleného servera stdio:

```bash
co-op-translator-mcp
```

Spustenie z lokálnej kópie zdrojového kódu:

```bash
python -m co_op_translator.mcp.server
```

Spustenie dlhodobo bežiaceho servera HTTP alebo SSE:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

Pre lokálne integrácie editorov a agentov uprednostnite konfiguráciu `stdio` spravovanú klientom v kroku 2.

## Nástroje

| Nástroj | Účel | Zapisuje súbory |
| --- | --- | --- |
| `translate_markdown_content` | Preloží reťazec Markdown. | Nie |
| `translate_notebook_content` | Preloží bunky Markdown v JSON notebooku. | Nie |
| `translate_image_content` | Preloží text v jednom obrázku a vráti obrazové údaje vo formáte base64. | Voliteľne, iba ak je zadaný `output_path` . |
| `start_markdown_agent_translation` | Pripraví časti Markdown na preklad hostiteľským agentom bez prihlasovacích údajov k LLM pre Co-op Translator. | Nie |
| `finish_markdown_agent_translation` | Zostaví Markdown z častí preložených hostiteľským agentom. | Nie |
| `start_notebook_agent_translation` | Pripraví časti buniek Markdown v notebooku na preklad hostiteľským agentom. | Nie |
| `finish_notebook_agent_translation` | Zostaví JSON notebooku z častí preložených hostiteľským agentom. | Nie |
| `rewrite_markdown_paths` | Prepíše cesty v tele dokumentu Markdown a úvodných metadátach pre cieľ prekladu. | Nie |
| `rewrite_notebook_paths` | Prepíše cesty v bunkách Markdown v notebooku. | Nie |
| `run_translation` | Spustí preklad na úrovni projektu ako pomocou CLI. | Áno, ak `dry_run=false` a `confirm_write=true` |
| `translate_project` | Alias pre kompatibilitu k `run_translation`. | Áno, ak `dry_run=false` a `confirm_write=true` |
| `run_review` | Spustí deterministické kontroly. | Nie |
| `get_configuration_status` | Zobrazí nakonfigurovaných poskytovateľov LLM a Vision bez odhalenia tajných údajov. | Nie |
| `list_supported_languages` | Vypíše podporované kódy cieľových jazykov. | Nie |
| `get_api_overview` | Opíše dostupné pracovné postupy a nástroje MCP. | Nie |

## Zdroje

| URI zdroja | Účel |
| --- | --- |
| `co-op://api` | Prehľad pracovných postupov a nástrojov vo formáte JSON. |
| `co-op://supported-languages` | Zoznam podporovaných jazykových kódov vo formáte JSON. |
| `co-op://configuration` | Súhrn dostupnosti poskytovateľov vo formáte JSON bez tajných údajov. |

## Prompty

| Prompt | Účel |
| --- | --- |
| `translate_markdown_document_prompt` | Prevedie klienta MCP prekladom obsahu a voliteľným prepísaním ciest. |
| `agent_assisted_markdown_translation_prompt` | Prevedie klienta MCP prekladom Markdown pomocou hostiteľského agenta bez prihlasovacích údajov k poskytovateľovi LLM pre Co-op Translator. |
| `translate_repository_prompt` | Prevedie klienta MCP prekladom repozitára, ktorému predchádza skúšobné spustenie. |

## Príklady na skopírovanie

Preklad obsahu Markdown:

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

Prepísanie preložených odkazov v Markdown:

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

Preklad Markdown pomocou modelu hostiteľského agenta:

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

Keď hostiteľský agent preloží každú vrátenú časť, dokončite úlohu pomocou úplného objektu `job` vráteného nástrojom `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

Ukážka prekladu repozitára:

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

## Riešenie problémov

| Problém | Čo vyskúšať |
| --- | --- |
| Klient MCP nedokáže nájsť `co-op-translator-mcp`. | Použite absolútnu cestu k spustiteľnému súboru Python a konfiguráciu `["-m", "co_op_translator.mcp.server"]` pre lokálnu kópiu zdrojového kódu. |
| Server je uvedený v zozname, ale preklad zlyhá. | Zavolajte `get_configuration_status` a overte, či je dostupný poskytovateľ LLM. |
| Chcete prekladať Markdown alebo notebooky bez prihlasovacích údajov k poskytovateľovi. | Použite `start_markdown_agent_translation` / `finish_markdown_agent_translation` alebo ekvivalentné nástroje pre notebooky, aby časti preložil hostiteľský agent. |
| Preklad obrázka zlyhá. | Skontrolujte prihlasovacie údaje vybraného poskytovateľa pre obrázky a zavolajte `get_configuration_status`. |
| Preklad repozitára nezapisuje súbory. | Nastavte `dry_run=false` a `confirm_write=true` až po výslovnom súhlase používateľa. |
| Zmeny konfigurácie klienta sa neprejavujú. | Reštartujte alebo znovu načítajte klienta MCP. |

## Bezpečnostné poznámky

- Volania nástrojov MCP riadi model prostredníctvom hostiteľskej aplikácie, preto je preklad repozitára predvolene skúšobným spustením.
- Úplný preklad repozitára môže vytvoriť, aktualizovať alebo odstrániť mnoho súborov. Pred nastavením `confirm_write=true`.
- Nástroj stavu konfigurácie nikdy nevracia kľúče API, koncové body ani iné tajné hodnoty.
- Preklad obrázkov vracia údaje obrázka vo formáte base64. Veľké obrázky môžu viesť k rozsiahlym odpovediam nástroja.
- Nástroje asistované agentom vracajú zdrojové úryvky a výzvy hostiteľovi MCP. Používajte ich iba s obsahom, ktorý je používateľ ochotný odoslať modelu agenta tohto hostiteľa.
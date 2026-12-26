# Server MCP

Co-op Translator obsahuje server Model Context Protocol pro agenty, editory a klienty kompatibilní s MCP.

Ve výchozím místním nastavení uživatelé nemusí ručně udržovat spuštěný samostatný server. Nakonfigurují svého klienta MCP a ten spustí `co-op-translator-mcp` automaticky přes `stdio` kdykoli potřebuje nástroje Co-op Translator.

Pokud se rozhodujete mezi CLI, Python API a MCP, začněte s [Volba pracovního postupu](workflows.md).

MCP použijte, když má agent nebo editor volat Co-op Translator přímo:

| Cíl uživatele | Nástroje MCP |
| --- | --- |
| Přeložit jeden dokument Markdown, notebook nebo obrázek | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| Přeložit obsah Markdownu nebo notebooku pomocí modelu hostitelského agenta | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Po výběru výstupní cesty přepsat odkazy v přeloženém Markdownu nebo notebooku | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Přeložit celé úložiště jako pomocí CLI | `run_translation`, `translate_project` |
| Zkontrolovat přeložený výstup bez přihlašovacích údajů LLM | `run_review` |
| Prohlédnout možnosti a stav prostředí | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

Server MCP obaluje stejné veřejné Python API, které je popsáno v [Python API](api.md). Nástroje využívající poskytovatele používají stejné nakonfigurované poskytovatele jako CLI a Python API. Nástroje s asistencí agenta připraví části k překladu hostitelským agentem MCP a potom pomocí Co-op Translator znovu sestaví výsledný Markdown nebo notebook.

## Krok 1: Instalace a konfigurace Co-op Translator

Nainstalujte Co-op Translator do prostředí Pythonu, které bude používat váš klient MCP:

```bash
pip install co-op-translator
```

Při místním vývoji z tohoto úložiště nainstalujte balíček v režimu editable:

```bash
pip install -e .
```

Zvolte režim, který bude váš klient MCP používat k překladu:

| Režim | Použijte pro | Přihlašovací údaje |
| --- | --- | --- |
| S využitím poskytovatele | Co-op Translator volá `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`nebo `run_translation`. | Překlad vyžaduje Azure OpenAI, OpenAI nebo Anthropic. Překlad obrázků vyžaduje také poskytovatele obrazových služeb. |
| S asistencí agenta | Hostitelský agent MCP překládá části vrácené nástrojem `start_markdown_agent_translation` nebo `start_notebook_agent_translation`. | Pro části Markdownu nebo notebooku nejsou vyžadovány přihlašovací údaje poskytovatele LLM pro Co-op Translator. Překlad obrázků zatím režim s asistencí agenta nepodporuje. |

Pokud začínáte s překladem Markdownu nebo notebooků v agentovi, jako je Codex nebo Claude Code, začněte režimem s asistencí agenta. Režim využívající poskytovatele použijte, když chcete, aby Co-op Translator sám volal nakonfigurované poskytovatele, když překládáte obrázky nebo když provádíte překlad na úrovni úložiště jako pomocí CLI.

Pro pracovní postupy využívající poskytovatele nakonfigurujte jednoho poskytovatele:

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

Obrázky se ve výchozím nastavení překládají pomocí [GPT-6.1 Terra v Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Chcete-li místo toho použít samostatné OCR, nakonfigurujte Document Intelligence Read takto.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! poznámka
    Režim s asistencí agenta aktuálně podporuje Markdown a buňky Markdownu v noteboocích. Překlad obrázků stále využívá obrazový kanál s využitím poskytovatele a zvoleného poskytovatele obrazových služeb.

## Krok 2: Konfigurace klienta MCP

Pro běžné místní `stdio` nastavení přidejte Co-op Translator do konfigurace klienta MCP. Klient proces automaticky spustí a ukončí.

Konfigurace nainstalovaného balíčku:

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

Konfigurace zdrojového úložiště ve Windows:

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

Konfigurace zdrojového úložiště v macOS nebo Linuxu:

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

Po změně konfigurace klienta MCP klienta restartujte nebo znovu načtěte, aby mohl najít nový server.

## Krok 3: Ověření serveru v klientovi

Požádejte klienta MCP o výpis dostupných nástrojů nebo nejprve zavolejte některou z pomocných funkcí jen pro čtení:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

Užitečné první kontroly:

| Nástroj | Co ověřit |
| --- | --- |
| `get_api_overview` | Potvrdí, že je server dostupný, a zobrazí dostupné pracovní postupy. |
| `list_supported_languages` | Potvrdí, že lze načíst zabalená jazyková data. |
| `get_configuration_status` | Potvrdí dostupnost poskytovatelů LLM a Vision, aniž by odhalil tajné hodnoty. |

## Krok 4: Výběr pracovního postupu

### Překlad jednotlivých souborů nebo dokumentů

Nástroje pro obsah využívající poskytovatele použijte, když klient MCP už má obsah dokumentu nebo cestu k obrázku a Co-op Translator má volat nakonfigurované poskytovatele překladů.

Pro Markdown:

1. Zavolejte `translate_markdown_content` s `document`, `language_code`a případně `source_path`.
2. Pokud se má přeložený výsledek zapsat do výstupního rozvržení Co-op Translator, zavolejte `rewrite_markdown_paths`.
3. Nechte klienta zapsat nebo vrátit výsledný soubor `content`.

Pro notebooky:

1. Zavolejte `translate_notebook_content` s JSON notebooku a `language_code`.
2. Zavolejte `rewrite_notebook_paths` pokud je třeba upravit odkazy v přeloženém notebooku pro cílovou cestu.
3. Zapište nebo vraťte výsledný JSON notebooku.

Pro obrázky:

1. Zavolejte `translate_image_content` s `image_path`, `language_code`a případně `root_dir` nebo `fast_mode`.
2. Přečtěte vrácený `data_base64` a `mime_type`.
3. Pokud je zadáno `output_path` přeložený obrázek se uloží také do této cesty.

Nástroje pro obsah neprovádějí vyhledávání projektu, aktualizaci metadat, přidávání upozornění ani automatické přepisování cest. Pokud chcete, aby hostitelský agent překládal části Markdownu nebo notebooku bez přihlašovacích údajů poskytovatele LLM pro Co-op Translator, použijte níže uvedený pracovní postup s asistencí agenta.

### Překlad pomocí modelu hostitelského agenta

Nástroje s asistencí agenta použijte, když chcete, aby text přeložil hostitelský agent MCP, například programovací asistent, místo abyste pro Co-op Translator konfigurovali poskytovatele LLM.

V chatovém klientovi MCP obvykle nemusíte nástrojům sami předávat JSON. Požádejte agenta, aby použil pracovní postup s asistencí agenta:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

Pro notebooky použijte stejný vzor:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

Pokud váš klient MCP podporuje prompty serveru, použijte `agent_assisted_markdown_translation_prompt` aby klient načetl stejné pokyny k pracovnímu postupu.

Pro Markdown:

1. Zavolejte `start_markdown_agent_translation` s `document`, `language_code`a případně `source_path`.
2. Přeložte každou vrácenou část v hostitelském agentovi podle pokynů k části `prompt`.
3. Zavolejte `finish_markdown_agent_translation` s původním `job` a přeloženými částmi pomocí `chunk_id` a `translated_text`.
4. Pokud se má obsah zapsat do cílové cesty překladu, zavolejte `rewrite_markdown_paths`.

Pro notebooky:

1. Zavolejte `start_notebook_agent_translation` s JSON notebooku a `language_code`.
2. Přeložte každou vrácenou část v hostitelském agentovi.
3. Zavolejte `finish_notebook_agent_translation` s původním `job` a přeloženými částmi.
4. Zavolejte `rewrite_notebook_paths` pokud je třeba upravit odkazy v přeloženém notebooku podle cílové cesty.

Nástroje s asistencí agenta nevolají nakonfigurovaného poskytovatele LLM z Co-op Translator. Za překlad vrácených částí odpovídá hostitelský agent. Co-op Translator zajišťuje dělení Markdownu na části, zachování zástupných symbolů, opětovné sestavení frontmatteru, nahrazení buněk notebooku a normalizaci po překladu.

### Překlad celého úložiště

Použijte `run_translation` když uživatel chce, aby se Co-op Translator choval jako `translate` CLI.

Překlad úložiště ve výchozím nastavení používá `dry_run=true` aby agent mohl před změnami souborů prohlédnout rozsah:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

Výsledek `run_translation` obsahuje pole `events` s verzovanými událostmi
`co-op.translation.event.v1` průběhu. Klienti MCP by měli používat pole jako
například `type`, `stage_key`, `completed`, `total`a `current_path` namísto
zpracovávání zachyceného textu konzole. Předejte `json_events_path` a tyto události se také zapíší
do souboru NDJSON.

Pokud chce volající povolit zápis, musí nastavit obě hodnoty `dry_run=false` a `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` je zpřístupněno jako alias pro zpětnou kompatibilitu pro `run_translation`.

### Kontrola přeloženého výstupu

Použijte `run_review` pro deterministické kontroly, které nevyžadují přihlašovací údaje LLM ani Vision:

!!! poznámka „Beta“
    MCP zpřístupňuje beta `run_review` API. Je bezpečné pro pracovní postupy kontroly jen pro čtení, ale kontroly a schémata problémů se mohou měnit.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

Výsledek obsahuje zachycený textový výstup a dostupný strukturovaný souhrn kontroly.

## Ruční spuštění serveru

Ruční spuštění slouží především k ladění nebo pro přenosy, které fungují jako dlouhotrvající servery.

Ladění výchozího serveru stdio:

```bash
co-op-translator-mcp
```

Spuštění ze zdrojového úložiště:

```bash
python -m co_op_translator.mcp.server
```

Spuštění dlouhotrvajícího serveru HTTP nebo SSE:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

Pro místní integrace s editory a agenty upřednostněte konfiguraci `stdio` spravovanou klientem z kroku 2.

## Nástroje

| Nástroj | Účel | Zapisuje soubory |
| --- | --- | --- |
| `translate_markdown_content` | Přeloží řetězec Markdownu. | Ne |
| `translate_notebook_content` | Přeloží buňky Markdownu v JSON notebooku. | Ne |
| `translate_image_content` | Přeloží text na jednom obrázku a vrátí obrazová data v base64. | Volitelně, pouze pokud je zadáno `output_path` je zadáno |
| `start_markdown_agent_translation` | Připraví části Markdownu k překladu hostitelským agentem bez přihlašovacích údajů LLM pro Co-op Translator. | Ne |
| `finish_markdown_agent_translation` | Znovu sestaví Markdown z částí přeložených hostitelským agentem. | Ne |
| `start_notebook_agent_translation` | Připraví části buněk Markdownu v notebooku k překladu hostitelským agentem. | Ne |
| `finish_notebook_agent_translation` | Znovu sestaví JSON notebooku z částí přeložených hostitelským agentem. | Ne |
| `rewrite_markdown_paths` | Přepíše cesty v těle Markdownu a frontmatteru podle cílové cesty překladu. | Ne |
| `rewrite_notebook_paths` | Přepíše cesty uvnitř buněk Markdownu v notebooku. | Ne |
| `run_translation` | Spustí překlad na úrovni projektu jako pomocí CLI. | Ano, pokud je nastaveno `dry_run=false` a `confirm_write=true` |
| `translate_project` | Alias pro zpětnou kompatibilitu pro `run_translation`. | Ano, pokud je nastaveno `dry_run=false` a `confirm_write=true` |
| `run_review` | Spustí deterministické kontroly. | Ne |
| `get_configuration_status` | Ohlásí nakonfigurované poskytovatele LLM a Vision, aniž by odhalil tajné údaje. | Ne |
| `list_supported_languages` | Vypíše podporované kódy cílových jazyků. | Ne |
| `get_api_overview` | Popíše dostupné pracovní postupy a nástroje MCP. | Ne |

## Zdroje

| URI zdroje | Účel |
| --- | --- |
| `co-op://api` | Přehled pracovních postupů a nástrojů ve formátu JSON. |
| `co-op://supported-languages` | Seznam podporovaných kódů jazyků ve formátu JSON. |
| `co-op://configuration` | Souhrn dostupnosti poskytovatelů ve formátu JSON bez tajných údajů. |

## Prompty

| Prompt | Účel |
| --- | --- |
| `translate_markdown_document_prompt` | Provede klienta MCP překladem obsahu a případným přepisem cest. |
| `agent_assisted_markdown_translation_prompt` | Provede klienta MCP překladem Markdownu hostitelským agentem bez přihlašovacích údajů poskytovatele LLM pro Co-op Translator. |
| `translate_repository_prompt` | Provede klienta MCP překladem úložiště nejprve v režimu nanečisto. |

## Příklady ke kopírování

Překlad obsahu Markdownu:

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

Přepis odkazů v přeloženém Markdownu:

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

Překlad Markdownu pomocí modelu hostitelského agenta:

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

Jakmile hostitelský agent přeloží každou vrácenou část, dokončete úlohu pomocí úplného objektu `job` vráceného nástrojem `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

Náhled překladu úložiště:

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

## Řešení potíží

| Problém | Co zkusit |
| --- | --- |
| Klient MCP nemůže najít `co-op-translator-mcp`. | Použijte absolutní cestu ke spustitelnému souboru Pythonu a `["-m", "co_op_translator.mcp.server"]` konfiguraci zdrojového úložiště. |
| Server je uveden, ale překlad selhává. | Zavolejte `get_configuration_status` a ověřte, že je dostupný poskytovatel LLM. |
| Chcete překládat Markdown nebo notebooky bez přihlašovacích údajů poskytovatele. | Použijte `start_markdown_agent_translation` / `finish_markdown_agent_translation` nebo odpovídající nástroje pro notebooky, aby části přeložil hostitelský agent. |
| Překlad obrázku selhává. | Zkontrolujte přihlašovací údaje vybraného poskytovatele obrazových služeb a zavolejte `get_configuration_status`. |
| Překlad úložiště nezapisuje soubory. | Nastavte `dry_run=false` a `confirm_write=true` teprve po výslovném souhlasu uživatele. |
| Změny konfigurace klienta se neprojevují. | Restartujte nebo znovu načtěte klienta MCP. |

## Bezpečnostní poznámky

- Volání nástrojů MCP řídí model hostitelské aplikace, proto je překlad úložiště ve výchozím nastavení v režimu nanečisto.
- Úplný překlad úložiště může vytvořit, aktualizovat nebo odstranit mnoho souborů. Před nastavením vyžadujte výslovné schválení uživatele `confirm_write=true`.
- Nástroj pro kontrolu stavu konfigurace nikdy nevrací klíče API, koncové body ani jiné tajné hodnoty.
- Překlad obrázků vrací obrazová data ve formátu base64. Velké obrázky mohou vést k rozsáhlým odpovědím nástroje.
- Nástroje s asistencí agentů vracejí zdrojové části a prompty hostiteli MCP. Používejte je pouze s obsahem, který je uživatel ochoten odeslat modelu agenta tohoto hostitele.
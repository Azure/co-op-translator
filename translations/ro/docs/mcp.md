# Server MCP

Co-op Translator include un server Model Context Protocol pentru agenți, editori și clienți compatibili cu MCP.

Pentru configurarea locală implicită, utilizatorii nu țin separat un server pornit manual. Își configurează clientul MCP, iar clientul pornește `co-op-translator-mcp` automat prin `stdio` atunci când are nevoie de instrumentele Co-op Translator.

Dacă alegeți între CLI, API-ul Python și MCP, începeți cu [Alegeți fluxul de lucru](workflows.md).

Folosiți MCP când un agent sau un editor trebuie să apeleze direct Co-op Translator:

| Obiectivul utilizatorului | Instrumente MCP |
| --- | --- |
| Traduceți un document Markdown, un notebook sau o imagine | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| Traduceți conținut Markdown sau dintr-un notebook cu modelul agentului gazdă | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Rescrieți linkurile din Markdown sau notebookul tradus după alegerea căii de ieșire | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Traduceți un întreg depozit, ca în CLI | `run_translation`, `translate_project` |
| Revizuiți rezultatul tradus fără acreditări LLM | `run_review` |
| Inspectați capabilitățile și starea mediului | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

Serverul MCP încapsulează același API public Python documentat în [API Python](api.md). Instrumentele care folosesc furnizori utilizează aceiași furnizori configurați ca în CLI și API-ul Python. Instrumentele asistate de agent pregătesc fragmente pe care agentul gazdă MCP le traduce, apoi folosesc Co-op Translator pentru a reconstrui documentul Markdown sau notebookul final.

## Pasul 1: Instalați și configurați Co-op Translator

Instalați Co-op Translator în mediul Python pe care îl va folosi clientul MCP:

```bash
pip install co-op-translator
```

Pentru dezvoltarea locală din acest depozit, instalați pachetul în modul editabil:

```bash
pip install -e .
```

Alegeți modul de traducere pe care îl va folosi clientul MCP:

| Mod | Utilizare | Acreditări |
| --- | --- | --- |
| Bazat pe furnizor | Co-op Translator apelează `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`sau `run_translation`. | Traducerea necesită Azure OpenAI, OpenAI sau Anthropic. Traducerea imaginilor necesită și un furnizor de imagini. |
| Asistat de agent | Agentul gazdă MCP traduce fragmentele returnate de `start_markdown_agent_translation` sau `start_notebook_agent_translation`. | Fragmentele Markdown sau din notebook nu necesită acreditări pentru furnizorii LLM ai Co-op Translator. Traducerea imaginilor nu este încă disponibilă în modul asistat de agent. |

Dacă începeți să traduceți Markdown sau notebookuri într-un agent precum Codex sau Claude Code, începeți cu modul asistat de agent. Folosiți modul bazat pe furnizor atunci când doriți ca Co-op Translator să apeleze furnizorii configurați, când traduceți imagini sau când traduceți la nivel de depozit, ca în CLI.

Configurați un furnizor pentru fluxurile de lucru bazate pe furnizori:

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

Imaginile folosesc implicit [GPT-6.1 Terra pe Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Pentru a folosi separat OCR, configurați Document Intelligence Read după cum urmează.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! notă
    Modul asistat de agent acoperă momentan Markdown și celulele Markdown din notebookuri. Traducerea imaginilor folosește în continuare fluxul de lucru bazat pe furnizor pentru imagini, cu furnizorul de imagini selectat.

## Pasul 2: Configurați clientul MCP

Pentru configurarea locală obișnuită `stdio` adăugați Co-op Translator la configurația clientului MCP. Clientul va porni și opri automat procesul.

Configurarea pachetului instalat:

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

Configurarea unei copii sursă pe Windows:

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

Configurarea unei copii sursă pe macOS sau Linux:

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

După modificarea configurației clientului MCP, reporniți sau reîncărcați clientul pentru ca acesta să detecteze noul server.

## Pasul 3: Verificați serverul în client

Cereți clientului MCP să listeze instrumentele disponibile sau apelați mai întâi unul dintre ajutoarele cu acces doar în citire:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

Verificări inițiale utile:

| Instrument | Ce se verifică |
| --- | --- |
| `get_api_overview` | Confirmă că serverul este accesibil și afișează fluxurile de lucru disponibile. |
| `list_supported_languages` | Confirmă că datele de limbă incluse în pachet pot fi încărcate. |
| `get_configuration_status` | Confirmă disponibilitatea furnizorilor LLM și Vision fără a dezvălui valorile secrete. |

## Pasul 4: Alegeți un flux de lucru

### Traduceți fișiere sau documente individuale

Folosiți instrumentele de conținut bazate pe furnizori când clientul MCP are deja conținutul documentului sau calea către o imagine, iar Co-op Translator trebuie să apeleze furnizorii de traducere configurați.

Pentru Markdown:

1. Apelați `translate_markdown_content` cu `document`, `language_code`, și, opțional, `source_path`.
2. Dacă rezultatul tradus va fi scris într-o structură de ieșire Co-op Translator, apelați `rewrite_markdown_paths`.
3. Lăsați clientul să scrie sau să returneze rezultatul final `content`.

Pentru notebookuri:

1. Apelați `translate_notebook_content` cu JSON-ul notebookului și `language_code`.
2. Apelați `rewrite_notebook_paths` dacă linkurile din notebookul tradus trebuie ajustate pentru o anumită cale de destinație.
3. Scrieți sau returnați JSON-ul final al notebookului.

Pentru imagini:

1. Apelați `translate_image_content` cu `image_path`, `language_code`, și, opțional, `root_dir` sau `fast_mode`.
2. Citiți valoarea returnată `data_base64` și `mime_type`.
3. Dacă `output_path` este furnizată, imaginea tradusă este salvată și la acea cale.

Instrumentele de conținut nu efectuează descoperirea proiectului, actualizări de metadate, adăugarea de avertismente sau rescrierea automată a căilor. Dacă doriți ca agentul gazdă să traducă fragmente Markdown sau din notebook fără acreditări pentru furnizorii LLM ai Co-op Translator, folosiți mai jos fluxul de lucru asistat de agent.

### Traduceți cu modelul agentului gazdă

Folosiți instrumentele asistate de agent când doriți ca agentul gazdă MCP, de exemplu un asistent de programare, să producă textul tradus, în loc să configurați un furnizor LLM pentru Co-op Translator.

Într-un client MCP bazat pe chat, de obicei nu trebuie să scrieți manual JSON-ul instrumentului. Cereți agentului să folosească fluxul de lucru asistat de agent:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

Pentru notebookuri, folosiți același model:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

Dacă clientul MCP acceptă prompturi de server, folosiți `agent_assisted_markdown_translation_prompt` pentru ca clientul să încarce aceleași instrucțiuni de flux de lucru.

Pentru Markdown:

1. Apelați `start_markdown_agent_translation` cu `document`, `language_code`, și, opțional, `source_path`.
2. Traduceți fiecare fragment returnat cu agentul gazdă, urmând instrucțiunile fragmentului `prompt`.
3. Apelați `finish_markdown_agent_translation` cu valoarea originală `job` și fragmentele traduse, folosind `chunk_id` și `translated_text`.
4. Dacă textul va fi scris într-o cale de destinație tradusă, apelați `rewrite_markdown_paths`.

Pentru notebookuri:

1. Apelați `start_notebook_agent_translation` cu JSON-ul notebookului și `language_code`.
2. Traduceți fiecare fragment returnat cu agentul gazdă.
3. Apelați `finish_notebook_agent_translation` cu valoarea originală `job` și fragmentele traduse.
4. Apelați `rewrite_notebook_paths` dacă linkurile notebookului tradus trebuie ajustate în funcție de calea de destinație.

Instrumentele asistate de agent nu apelează furnizorul LLM configurat prin Co-op Translator. Agentul gazdă este responsabil de traducerea fragmentelor returnate. Co-op Translator se ocupă de segmentarea Markdown, păstrarea substituenților, reconstruirea frontmatter-ului, înlocuirea celulelor notebookului și normalizarea de după traducere.

### Traduceți un depozit întreg

Folosiți `run_translation` când utilizatorul dorește ca Co-op Translator să funcționeze ca `translate` CLI-ul.

Traducerea depozitului folosește implicit `dry_run=true` astfel încât un agent să poată inspecta domeniul de aplicare înainte de modificarea fișierelor:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

Rezultatul `run_translation` include o matrice `events` cu evenimente de progres versionate. Clienții MCP ar trebui să folosească câmpuri precum
`co-op.translation.event.v1` precum
și `type`, `stage_key`, `completed`, `total`, în loc să `current_path` analizeze textul capturat din consolă. Transmiteți
pentru a scrie și aceste evenimente `json_events_path` într-un fișier NDJSON.
Pentru a permite scrierea, apelantul trebuie să seteze ambele valori

și `dry_run=false` este expus ca alias de compatibilitate pentru `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` este disponibil ca alias de compatibilitate pentru `run_translation`.

### Revizuiți rezultatul tradus

Folosiți `run_review` pentru verificări deterministe care nu necesită acreditări LLM sau Vision:

!!! notă „Beta”
    MCP expune API-ul beta `run_review` . Este sigur pentru fluxurile de lucru de revizuire cu acces doar în citire, însă verificările și schemele problemelor se pot schimba.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

Rezultatul include textul capturat și un rezumat structurat al revizuirii, dacă este disponibil.

## Pornirea manuală a serverului

Pornirile manuale sunt destinate în principal depanării sau transporturilor care funcționează ca servere de lungă durată.

Depanați serverul stdio implicit:

```bash
co-op-translator-mcp
```

Rulați dintr-o copie sursă:

```bash
python -m co_op_translator.mcp.server
```

Rulați un server HTTP sau SSE cu durată lungă:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

Pentru integrările locale cu editori și agenți, preferați configurația gestionată de client `stdio` din Pasul 2.

## Instrumente

| Instrument | Scop | Scrie fișiere |
| --- | --- | --- |
| `translate_markdown_content` | Traduce un șir Markdown. | Nu |
| `translate_notebook_content` | Traduce celulele Markdown din JSON-ul unui notebook. | Nu |
| `translate_image_content` | Traduce textul dintr-o singură imagine și returnează datele imaginii în format base64. | Opțional, numai dacă `output_path` este furnizat |
| `start_markdown_agent_translation` | Pregătește fragmente Markdown pe care agentul gazdă le poate traduce fără acreditări LLM pentru Co-op Translator. | Nu |
| `finish_markdown_agent_translation` | Reconstituie Markdown din fragmente traduse de agentul gazdă. | Nu |
| `start_notebook_agent_translation` | Pregătește fragmente din celulele Markdown ale unui notebook pentru traducerea de către agentul gazdă. | Nu |
| `finish_notebook_agent_translation` | Reconstituie JSON-ul notebookului din fragmente traduse de agentul gazdă. | Nu |
| `rewrite_markdown_paths` | Rescrie căile din corpul Markdown și din frontmatter pentru o destinație tradusă. | Nu |
| `rewrite_notebook_paths` | Rescrie căile din celulele Markdown ale unui notebook. | Nu |
| `run_translation` | Execută traducerea la nivel de proiect, ca în CLI. | Da, când `dry_run=false` și `confirm_write=true` |
| `translate_project` | Alias de compatibilitate pentru `run_translation`. | Da, când `dry_run=false` și `confirm_write=true` |
| `run_review` | Execută verificări deterministe de revizuire. | Nu |
| `get_configuration_status` | Raportează furnizorii LLM și Vision configurați, fără a dezvălui secrete. | Nu |
| `list_supported_languages` | Listează codurile de limbă țintă acceptate. | Nu |
| `get_api_overview` | Descrie fluxurile de lucru și instrumentele MCP disponibile. | Nu |

## Resurse

| URI-ul resursei | Scop |
| --- | --- |
| `co-op://api` | Prezentare generală JSON a fluxurilor de lucru și instrumentelor. |
| `co-op://supported-languages` | Listă JSON cu codurile de limbă acceptate. |
| `co-op://configuration` | Rezumat JSON al disponibilității furnizorilor, fără secrete. |

## Prompturi

| Prompt | Scop |
| --- | --- |
| `translate_markdown_document_prompt` | Ghidează un client MCP prin traducerea conținutului și rescrierea opțională a căilor. |
| `agent_assisted_markdown_translation_prompt` | Ghidează un client MCP prin traducerea Markdown de către agentul gazdă, fără acreditări pentru furnizorii LLM ai Co-op Translator. |
| `translate_repository_prompt` | Ghidează un client MCP prin traducerea unui depozit, cu simularea ca prim pas. |

## Exemple de copiat și lipit

Traduceți conținut Markdown:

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

Rescrieți linkurile din Markdown-ul tradus:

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

Traduceți Markdown cu modelul agentului gazdă:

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

După ce agentul gazdă traduce fiecare fragment returnat, încheiați operațiunea cu obiectul complet `job` returnat de `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

Previzualizați traducerea depozitului:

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

## Depanare

| Problemă | Ce puteți încerca |
| --- | --- |
| Clientul MCP nu găsește `co-op-translator-mcp`. | Folosiți calea absolută către executabilul Python și configurația `["-m", "co_op_translator.mcp.server"]` pentru copia sursă. |
| Serverul este listat, dar traducerea eșuează. | Apelați `get_configuration_status` și confirmați că este disponibil un furnizor LLM. |
| Doriți să traduceți Markdown sau notebookuri fără acreditări pentru furnizori. | Folosiți `start_markdown_agent_translation` / `finish_markdown_agent_translation` sau echivalentele pentru notebook, astfel încât agentul gazdă să traducă fragmentele. |
| Traducerea imaginii eșuează. | Verificați acreditările furnizorului de imagini selectat și apelați `get_configuration_status`. |
| Traducerea depozitului nu scrie fișiere. | Setați `dry_run=false` și `confirm_write=true` numai după aprobarea explicită a utilizatorului. |
| Modificările configurației clientului nu apar. | Reporniți sau reîncărcați clientul MCP. |

## Note de siguranță

- Apelurile instrumentelor MCP sunt controlate de modelul aplicației gazdă, așadar traducerea depozitului este simulată în mod implicit.
- Traducerea întregului depozit poate crea, actualiza sau elimina multe fișiere. Solicitați aprobarea explicită a utilizatorului înainte de a seta `confirm_write=true`.
- Instrumentul pentru starea configurației nu returnează chei API, endpointuri sau alte valori secrete.
- Traducerea imaginilor returnează date de imagine în base64. Imaginile mari pot genera răspunsuri voluminoase ale instrumentului.
- Instrumentele asistate de agenți trimit fragmentele sursă și prompturile către gazda MCP. Folosiți-le numai cu conținut pe care utilizatorul este de acord să îl trimită modelului agent al acelei gazde.
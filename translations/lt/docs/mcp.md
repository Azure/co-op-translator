# MCP serveris

„Co-op Translator“ apima „Model Context Protocol“ serverį agentams, redaktoriams ir su MCP suderinamiems klientams.

Įprastoje vietinėje sąrankoje naudotojams nereikia rankiniu būdu nuolat paleisti atskiro serverio. Jie sukonfigūruoja savo MCP klientą, o klientas jį paleidžia `co-op-translator-mcp` automatiškai per `stdio` kai prireikia „Co-op Translator“ įrankių.

Jei renkatės tarp CLI, Python API ir MCP, pradėkite nuo [Pasirinkite darbo eigą](workflows.md).

Naudokite MCP, kai agentas arba redaktorius turi tiesiogiai iškviesti „Co-op Translator“:

| Naudotojo tikslas | MCP įrankiai |
| --- | --- |
| Išversti vieną Markdown dokumentą, užrašinę arba vaizdą | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| Išversti Markdown arba užrašinės turinį naudojant pagrindinio agento modelį | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Pakeisti išversto Markdown arba užrašinės nuorodas pasirinkus išvesties kelią | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Išversti visą saugyklą kaip naudojant CLI | `run_translation`, `translate_project` |
| Peržiūrėti išverstą išvestį neturint LLM kredencialų | `run_review` |
| Peržiūrėti galimybes ir aplinkos būseną | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

MCP serveris apgaubia tą pačią viešą Python API, kuri aprašyta [Python API](api.md). Teikėjais pagrįsti įrankiai naudoja tuos pačius sukonfigūruotus teikėjus kaip CLI ir Python API. Agentu padedami įrankiai paruošia dalis, kurias išverčia MCP prieglobos agentas, o tada „Co-op Translator“ panaudoja jas galutiniam Markdown arba užrašinės turiniui atkurti.

## 1 žingsnis: įdiekite ir sukonfigūruokite „Co-op Translator“

Įdiekite „Co-op Translator“ Python aplinkoje, kurią naudos jūsų MCP klientas:

```bash
pip install co-op-translator
```

Jei vietoje dirbate su šia saugykla, įdiekite paketą redaguojamuoju režimu:

```bash
pip install -e .
```

Pasirinkite vertimo režimą, kurį naudos jūsų MCP klientas:

| Režimas | Kam naudoti | Kredencialai |
| --- | --- | --- |
| Pagrįstas teikėjais | „Co-op Translator“ iškviečia `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`arba `run_translation`. | Vertimui reikia Azure OpenAI, OpenAI arba Anthropic. Vaizdams versti taip pat reikalingas vaizdų teikėjas. |
| Padedamas agento | MCP prieglobos agentas verčia dalis, kurias grąžina `start_markdown_agent_translation` arba `start_notebook_agent_translation`. | Markdown arba užrašinės dalių vertimui „Co-op Translator“ LLM teikėjo kredencialų nereikia. Vaizdų vertimas agento padedamu režimu kol kas nepalaikomas. |

Jei pradedate versti Markdown arba užrašines agento, pavyzdžiui, „Codex“ ar „Claude Code“, aplinkoje, pradėkite nuo agento padedamo režimo. Naudokite teikėjais pagrįstą režimą, jei norite, kad „Co-op Translator“ pats iškviestų sukonfigūruotus teikėjus, verčiate vaizdus arba verčiate visą saugyklą kaip naudojant CLI.

Teikėjais pagrįstoms darbo eigoms sukonfigūruokite vieną teikėją:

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

Vaizdams pagal numatytuosius nustatymus naudojamas [GPT-6.1 Terra per Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Jei vietoj to norite naudoti atskirą OCR, sukonfigūruokite „Document Intelligence Read“ taip.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! pastaba
    Agentu padedamas režimas šiuo metu apima Markdown ir užrašinių Markdown langelius. Vaizdai vis tiek verčiami naudojant teikėjais pagrįstą vaizdų apdorojimo grandinę ir pasirinktą vaizdų teikėją.

## 2 žingsnis: sukonfigūruokite MCP klientą

Įprastoje vietinėje `stdio` sąrankoje pridėkite „Co-op Translator“ prie MCP kliento konfigūracijos. Klientas procesą paleis ir sustabdys automatiškai.

Įdiegto paketo konfigūracija:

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

Išeities kodo kopijos konfigūracija sistemoje „Windows“:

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

Išeities kodo kopijos konfigūracija sistemoje „macOS“ arba „Linux“:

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

Pakeitę MCP kliento konfigūraciją, paleiskite klientą iš naujo arba jį įkelkite iš naujo, kad jis aptiktų naują serverį.

## 3 žingsnis: patikrinkite serverį kliente

Paprašykite MCP kliento išvardyti galimus įrankius arba pirmiausia iškvieskite vieną iš tik skaitymui skirtų pagalbinių įrankių:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

Naudinga pirmiausia patikrinti:

| Įrankis | Ką patikrinti |
| --- | --- |
| `get_api_overview` | Patvirtina, kad serveris pasiekiamas, ir parodo galimas darbo eigas. |
| `list_supported_languages` | Patvirtina, kad galima įkelti supakuotus kalbos duomenis. |
| `get_configuration_status` | Patvirtina LLM ir vaizdų teikėjų pasiekiamumą neatskleidžiant slaptų reikšmių. |

## 4 žingsnis: pasirinkite darbo eigą

### Versti atskirus failus arba dokumentus

Naudokite teikėjais pagrįstus turinio įrankius, kai MCP klientas jau turi dokumento turinį arba vaizdo kelią, o „Co-op Translator“ turi iškviesti sukonfigūruotus vertimo teikėjus.

Markdown atveju:

1. Iškvieskite `translate_markdown_content` su `document`, `language_code`ir pasirinktinai `source_path`.
2. Jei išverstas rezultatas bus įrašytas į „Co-op Translator“ išvesties struktūrą, iškvieskite `rewrite_markdown_paths`.
3. Leiskite klientui įrašyti arba grąžinti galutinį `content`.

Užrašinių atveju:

1. Iškvieskite `translate_notebook_content` su užrašinės JSON ir `language_code`.
2. Iškvieskite `rewrite_notebook_paths` jei išverstos užrašinės nuorodas reikia pritaikyti tiksliniam keliui.
3. Įrašykite arba grąžinkite galutinį užrašinės JSON.

Vaizdų atveju:

1. Iškvieskite `translate_image_content` su `image_path`, `language_code`ir pasirinktinai `root_dir` arba `fast_mode`.
2. Perskaitykite grąžintą `data_base64` ir `mime_type`.
3. Jei pateiktas `output_path` išverstas vaizdas taip pat įrašomas į tą kelią.

Turinio įrankiai neatlieka projekto aptikimo, metaduomenų atnaujinimo, atsakomybės apribojimų pridėjimo ar automatinio kelių perrašymo. Jei norite, kad pagrindinis agentas verstų Markdown arba užrašinės dalis neturėdamas „Co-op Translator“ LLM teikėjo kredencialų, naudokite toliau aprašytą agento padedamą darbo eigą.

### Versti naudojant pagrindinio agento modelį

Naudokite agento padedamus įrankius, jei norite, kad MCP prieglobos agentas, pavyzdžiui, programavimo asistentas, parengtų išverstą tekstą, užuot konfigūravę „Co-op Translator“ LLM teikėją.

Pokalbių MCP kliente įprastai nereikia patiems rašyti įrankio JSON. Paprašykite agento naudoti agento padedamą darbo eigą:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

Užrašinėms naudokite tą patį šabloną:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

Jei MCP klientas palaiko serverio raginimus, naudokite `agent_assisted_markdown_translation_prompt` kad klientas įkeltų tas pačias darbo eigos instrukcijas.

Markdown atveju:

1. Iškvieskite `start_markdown_agent_translation` su `document`, `language_code`ir pasirinktinai `source_path`.
2. Išverskite kiekvieną grąžintą dalį pagrindiniame agente, vadovaudamiesi dalies `prompt`.
3. Iškvieskite `finish_markdown_agent_translation` su pradine `job` ir išverstomis dalimis, naudodami `chunk_id` ir `translated_text`.
4. Jei turinys bus įrašytas nurodytu išversto failo keliu, iškvieskite `rewrite_markdown_paths`.

Užrašinių atveju:

1. Iškvieskite `start_notebook_agent_translation` su užrašinės JSON ir `language_code`.
2. Išverskite kiekvieną grąžintą dalį pagrindiniame agente.
3. Iškvieskite `finish_notebook_agent_translation` su pradine `job` ir išverstomis dalimis.
4. Iškvieskite `rewrite_notebook_paths` jei išverstos užrašinės nuorodas reikia pritaikyti tiksliniam keliui.

Agentu padedami įrankiai neiškviečia sukonfigūruoto LLM teikėjo iš „Co-op Translator“. Už grąžintų dalių vertimą atsako pagrindinis agentas. „Co-op Translator“ pasirūpina Markdown skaidymu į dalis, vietaženklių išsaugojimu, frontmatter atkūrimu, užrašinės langelių pakeitimu ir normalizavimu po vertimo.

### Versti visą saugyklą

Naudokite `run_translation` kai naudotojas nori, kad „Co-op Translator“ veiktų kaip `translate` CLI.

Pagal numatytuosius nustatymus saugyklos vertimas vykdomas režimu `dry_run=true` kad agentas galėtų patikrinti apimtį prieš keičiant failus:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

Šio `run_translation` rezultate yra `events` masyvas su versijuotais
`co-op.translation.event.v1` eigos įvykiais. MCP klientai turėtų naudoti tokius laukus kaip
ir `type`, `stage_key`, `completed`, `total`, taip pat `current_path` vietoj to, kad
analizuotų užfiksuotą konsolės tekstą. Perduokite `json_events_path` kad šie įvykiai taip pat būtų įrašyti
į NDJSON failą.

Norėdamas leisti rašyti, iškvietėjas turi nustatyti abu `dry_run=false` ir `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` pateikiamas kaip suderinamumo slapyvardis, skirtas `run_translation`.

### Peržiūrėti išverstą išvestį

Naudokite `run_review` deterministinėms patikroms, kurioms nereikia LLM ar vaizdų kredencialų:

!!! pastaba „Beta“
    MCP pateikia beta versijos `run_review` API. Ji saugi naudoti tik skaitymui skirtose peržiūros darbo eigose, tačiau peržiūros patikros ir problemų schemos gali keistis.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

Rezultate pateikiamas užfiksuotas tekstas ir, jei įmanoma, struktūrizuota peržiūros suvestinė.

## Rankinis serverio paleidimas

Rankiniu būdu serveris paleidžiamas daugiausia derinant arba naudojant transportus, kurie veikia kaip ilgai veikiantys serveriai.

Derinti numatytąjį stdio serverį:

```bash
co-op-translator-mcp
```

Paleisti iš išeities kodo kopijos:

```bash
python -m co_op_translator.mcp.server
```

Paleisti ilgai veikiantį HTTP arba SSE serverį:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

Vietinėms redaktorių ir agentų integracijoms pirmenybę teikite kliento valdomai `stdio` konfigūracijai, aprašytai 2 žingsnyje.

## Įrankiai

| Įrankis | Paskirtis | Rašo failus |
| --- | --- | --- |
| `translate_markdown_content` | Išverčia Markdown eilutę. | Ne |
| `translate_notebook_content` | Išverčia Markdown langelius užrašinės JSON. | Ne |
| `translate_image_content` | Išverčia tekstą viename vaizde ir grąžina vaizdo duomenis base64 formatu. | Pasirinktinai, tik jei pateiktas `output_path` Ne |
| `start_markdown_agent_translation` | Paruošia Markdown dalis, kurias pagrindinis agentas gali išversti be „Co-op Translator“ LLM kredencialų. | Ne |
| `finish_markdown_agent_translation` | Atkuria Markdown iš pagrindinio agento išverstų dalių. | Ne |
| `start_notebook_agent_translation` | Paruošia užrašinės Markdown langelių dalis, kurias gali išversti pagrindinis agentas. | Ne |
| `finish_notebook_agent_translation` | Atkuria užrašinės JSON iš pagrindinio agento išverstų dalių. | Ne |
| `rewrite_markdown_paths` | Perrašo Markdown turinio ir frontmatter kelius, kad jie rodytų į išverstą tikslinį failą. | Ne |
| `rewrite_notebook_paths` | Perrašo kelius užrašinės Markdown langeliuose. | Ne |
| `run_translation` | Vykdo projekto lygmens vertimą kaip naudojant CLI. | Taip, kai nustatyta `dry_run=false` ir `confirm_write=true` |
| `translate_project` | Suderinamumo slapyvardis, skirtas `run_translation`. | Taip, kai nustatyta `dry_run=false` ir `confirm_write=true` |
| `run_review` | Vykdo deterministines peržiūros patikras. | Ne |
| `get_configuration_status` | Pateikia sukonfigūruotų LLM ir vaizdų teikėjų informaciją neatskleidžiant slaptų duomenų. | Ne |
| `list_supported_languages` | Išvardija palaikomus tikslinių kalbų kodus. | Ne |
| `get_api_overview` | Aprašo galimas MCP darbo eigas ir įrankius. | Ne |

## Ištekliai

| Ištekliaus URI | Paskirtis |
| --- | --- |
| `co-op://api` | Darbo eigų ir įrankių JSON apžvalga. |
| `co-op://supported-languages` | Palaikomų kalbų kodų JSON sąrašas. |
| `co-op://configuration` | Teikėjų pasiekiamumo suvestinė JSON formatu, neatskleidžiant slaptų duomenų. |

## Raginimai

| Raginimas | Paskirtis |
| --- | --- |
| `translate_markdown_document_prompt` | Nurodo MCP klientui, kaip išversti turinį ir, pasirinktinai, perrašyti kelius. |
| `agent_assisted_markdown_translation_prompt` | Nurodo MCP klientui, kaip versti Markdown naudojant pagrindinį agentą ir neturint „Co-op Translator“ LLM teikėjo kredencialų. |
| `translate_repository_prompt` | Nurodo MCP klientui, kaip pirmiausia atlikti bandomąjį visos saugyklos vertimą. |

## Pavyzdžiai, kuriuos galima kopijuoti ir įklijuoti

Išversti Markdown turinį:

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

Perrašyti išversto Markdown nuorodas:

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

Versti Markdown naudojant pagrindinio agento modelį:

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

Kai pagrindinis agentas išvers kiekvieną grąžintą dalį, užbaikite darbą pateikdami visą `job` objektą, grąžintą iškvietus `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

Peržiūrėti saugyklos vertimo pakeitimus:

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

## Trikčių šalinimas

| Problema | Ką išbandyti |
| --- | --- |
| MCP klientas neranda `co-op-translator-mcp`. | Nurodykite absoliutų Python vykdomojo failo kelią ir naudokite `["-m", "co_op_translator.mcp.server"]` išeities kodo kopijos konfigūraciją. |
| Serveris pateikiamas sąraše, tačiau versti nepavyksta. | Iškvieskite `get_configuration_status` ir patikrinkite, ar pasiekiamas LLM teikėjas. |
| Norite versti Markdown arba užrašines neturėdami teikėjo kredencialų. | Naudokite `start_markdown_agent_translation` / `finish_markdown_agent_translation` arba atitinkamus užrašinių įrankius, kad pagrindinis agentas išverstų dalis. |
| Nepavyksta išversti vaizdo. | Patikrinkite pasirinkto vaizdų teikėjo kredencialus ir iškvieskite `get_configuration_status`. |
| Verčiant saugyklą failai neįrašomi. | Nustatykite `dry_run=false` ir `confirm_write=true` tik gavę aiškų naudotojo patvirtinimą. |
| Kliento konfigūracijos pakeitimai neįsigalioja. | Paleiskite MCP klientą iš naujo arba įkelkite jį iš naujo. |

## Saugos pastabos

- MCP įrankių iškvietimus valdo pagrindinė programa, todėl saugyklos vertimas pagal numatytuosius nustatymus vykdomas bandomuoju režimu.
- Verčiant visą saugyklą galima sukurti, atnaujinti arba pašalinti daug failų. Prieš nustatant `confirm_write=true`.
- Konfigūracijos būsenos įrankis niekada negrąžina API raktų, galinių punktų ar kitų slaptų reikšmių.
- Verčiant vaizdus grąžinami vaizdo duomenys base64 formatu. Dideli vaizdai gali lemti didelius įrankio atsakymus.
- Agentų palaikomi įrankiai siunčia šaltinio fragmentus ir raginimus MCP pagrindinio kompiuterio agento modeliui. Naudokite juos tik su turiniu, kurį naudotojas sutinka siųsti tam pagrindinio kompiuterio agento modeliui.
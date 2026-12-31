# MCP-server

Co-op Translator sisaldab agentide, redaktorite ja MCP-ga ühilduvate klientide jaoks mõeldud Model Context Protocoli serverit.

Vaikimisi kohaliku seadistuse korral ei pea kasutajad eraldi serverit käsitsi käivitama. Nad seadistavad oma MCP-kliendi ning klient käivitab `co-op-translator-mcp` automaatselt `stdio` kui tal on vaja Co-op Translatori tööriistu.

Kui kaalute CLI, Python API ja MCP vahel, alustage juhendist [Töövoo valimine](workflows.md).

Kasutage MCP-d, kui agent või redaktor peaks Co-op Translatorit otse kutsuma:

| Kasutaja eesmärk | MCP tööriistad |
| --- | --- |
| Tõlkida üks Markdowni dokument, märkmik või pilt | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| Tõlkida Markdowni või märkmiku sisu hostagendi mudeli abil | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Kirjutada tõlgitud Markdowni või märkmiku lingid pärast väljundtee valimist ümber | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Tõlkida kogu hoidla nagu CLI-ga | `run_translation`, `translate_project` |
| Vaadata tõlgitud väljund üle ilma LLM-i mandaatandmeteta | `run_review` |
| Kontrollida võimalusi ja keskkonna olekut | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

MCP-server kasutab sama avalikku Python API-t, mida kirjeldatakse jaotises [Python API](api.md). Teenusepakkuja toega tööriistad kasutavad samu seadistatud teenusepakkujaid nagu CLI ja Python API. Agendi abil töötavad tööriistad valmistavad ette tükid, mida MCP hostagent tõlgib, ning seejärel koostab Co-op Translator nende põhjal lõpliku Markdowni või märkmiku.

## 1. samm: Co-op Translatori installimine ja seadistamine

Installige Co-op Translator Pythoni keskkonda, mida teie MCP-klient kasutab:

```bash
pip install co-op-translator
```

Selle hoidla kohaliku arenduse jaoks installige pakett redigeeritavas režiimis:

```bash
pip install -e .
```

Valige tõlkerežiim, mida teie MCP-klient kasutab:

| Režiim | Kasutusotstarve | Mandaadid |
| --- | --- | --- |
| Teenusepakkuja toega | Co-op Translator kutsub `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`või `run_translation`. | Tõlkimiseks on vaja Azure OpenAI, OpenAI või Anthropic teenust. Piltide tõlkimiseks on vaja ka pilditeenuse pakkujat. |
| Agendi abil | MCP hostagent tõlgib tagastatud tükid tööriistalt `start_markdown_agent_translation` või `start_notebook_agent_translation`. | Markdowni või märkmiku tükkide jaoks pole Co-op Translatori LLM-teenusepakkuja mandaate vaja. Piltide tõlkimist agendi abil töötav režiim veel ei toeta. |

Kui alustate Markdowni või märkmiku tõlkimisega agendis, näiteks Codexis või Claude Code'is, kasutage alguses agendi abil töötavat režiimi. Kasutage teenusepakkuja toega režiimi, kui soovite, et Co-op Translator kasutaks ise teie seadistatud teenusepakkujaid, kui tõlgite pilte või kui tõlgite kogu hoidlat nagu CLI-ga.

Seadistage teenusepakkuja toega töövoogude jaoks üks teenusepakkuja:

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

Piltide vaiketöötluseks kasutatakse [GPT-6.1 Terra teenuses Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Eraldi OCR-i kasutamiseks seadistage selle asemel Document Intelligence Read järgmiselt.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! märkus
    Agendi abil töötav režiim toetab praegu Markdowni ja märkmike Markdowni lahtreid. Piltide tõlkimisel kasutatakse endiselt valitud pilditeenuse pakkujaga teenusepakkuja toega pilditöötlust.

## 2. samm: MCP-kliendi seadistamine

Tavalise kohaliku `stdio` seadistuse korral lisage Co-op Translator oma MCP-kliendi konfiguratsiooni. Klient käivitab ja peatab protsessi automaatselt.

Installitud paketi konfiguratsioon:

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

Lähtekoodihoidla konfiguratsioon Windowsis:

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

Lähtekoodihoidla konfiguratsioon macOS-is või Linuxis:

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

Pärast MCP-kliendi konfiguratsiooni muutmist taaskäivitage või laadige klient uuesti, et see leiaks uue serveri.

## 3. samm: serveri kontrollimine kliendis

Paluge MCP-kliendil loetleda saadaolevad tööriistad või kutsuge esmalt mõni kirjutuskaitstud abifunktsioon:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

Kasulikud esmakontrollid:

| Tööriist | Mida kontrollida |
| --- | --- |
| `get_api_overview` | Kinnitab, et server on kättesaadav, ja näitab saadaolevaid töövooge. |
| `list_supported_languages` | Kinnitab, et pakitud keeleandmeid saab laadida. |
| `get_configuration_status` | Kinnitab LLM-i ja Visioni teenusepakkujate kättesaadavust salajasi väärtusi avaldamata. |

## 4. samm: töövoo valimine

### Üksikute failide või dokumentide tõlkimine

Kasutage teenusepakkuja toega sisutööriistu, kui MCP-kliendil on juba dokumendi sisu või pildi tee ning Co-op Translator peaks kasutama seadistatud tõlketeenuse pakkujaid.

Markdowni puhul:

1. Kutsuge `translate_markdown_content` koos `document`, `language_code`ja soovi korral `source_path`.
2. Kui tõlgitud tulemus kirjutatakse Co-op Translatori väljundipaigutusse, kutsuge `rewrite_markdown_paths`.
3. Laske kliendil lõplik `content`.

kirjutada või tagastada

1. Märkmike puhul: `translate_notebook_content` Kutsuge `language_code`.
2. märkmiku JSON-iga ja `rewrite_notebook_paths` kutsuge
3. kui tõlgitud märkmiku lingid tuleb sihttee jaoks kohandada.

Kirjutage või tagastage lõplik märkmiku JSON.

1. Piltide puhul: `translate_image_content` Kutsuge `image_path`, `language_code`koos `root_dir` ja soovi korral `fast_mode`.
2. või `data_base64` Lugege tagastatud `mime_type`.
3. ja `output_path` Kui on antud

, salvestatakse tõlgitud pilt ka sellele teele.

### Sisutööriistad ei tuvasta projekti, uuenda metaandmeid, lisa lahtiütlusi ega kirjuta teid automaatselt ümber. Kui soovite, et hostagent tõlgiks Markdowni või märkmiku tükke ilma Co-op Translatori LLM-teenusepakkuja mandaatandmeteta, kasutage allpool kirjeldatud agendi abil töötavat töövoogu.

Tõlkimine hostagendi mudeliga

Kasutage agendi abil töötavaid tööriistu, kui soovite, et MCP hostagent, näiteks programmeerimisabiline, koostaks tõlgitud teksti selle asemel, et seadistada Co-op Translatori jaoks LLM-teenuse pakkuja.

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

Vestluspõhises MCP-kliendis ei pea te tavaliselt ise tööriista JSON-i kirjutama. Paluge agendil kasutada agendi abil töötavat töövoogu:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

Märkmike puhul kasutage sama mustrit: `agent_assisted_markdown_translation_prompt` Kui teie MCP-klient toetab serveri viipasid, kasutage

et klient laadiks samad töövoojuhised.

1. Markdowni puhul: `start_markdown_agent_translation` Kutsuge `document`, `language_code`koos `source_path`.
2. ja soovi korral `prompt`.
3. Tõlkige iga tagastatud tükk hostagendis, järgides tüki `finish_markdown_agent_translation` Kutsuge `job` algse `chunk_id` ja tõlgitud tükkidega, kasutades `translated_text`.
4. ja `rewrite_markdown_paths`.

Kui sisu kirjutatakse tõlgitud sihtteele, kutsuge

1. Märkmike puhul: `start_notebook_agent_translation` Kutsuge `language_code`.
2. märkmiku JSON-iga ja
3. Tõlkige iga tagastatud tükk hostagendis. `finish_notebook_agent_translation` Kutsuge `job` algse
4. ja tõlgitud tükkidega. `rewrite_notebook_paths` Kutsuge

kui tõlgitud märkmiku lingid tuleb sihttee jaoks kohandada.

### Agendi abil töötavad tööriistad ei kutsu Co-op Translatorist seadistatud LLM-teenuse pakkujat. Tagastatud tükkide tõlkimise eest vastutab hostagent. Co-op Translator tegeleb Markdowni tükeldamise, kohatäidete säilitamise, esiosaandmete taastamise, märkmiku lahtrite asendamise ja tõlkejärgse normaliseerimisega.

Terve hoidla tõlkimine `run_translation` Kasutage `translate` kui kasutaja soovib, et Co-op Translator töötaks nagu

CLI. `dry_run=true` Hoidla tõlkimine töötab vaikimisi režiimis

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

et agent saaks enne failide muutmist ulatust kontrollida: `run_translation` Tulemus `events` sisaldab versioonitud
`co-op.translation.event.v1` massiivi koos edenemissündmustega. MCP-kliendid peaksid kasutama selliseid välju nagu
ja `type`, `stage_key`, `completed`, `total`, mitte `current_path` selle asemel
jäädvustatud konsooliteksti sõeluma. Edastage `json_events_path` et need sündmused kirjutataks samuti
NDJSON-faili.

Kirjutamise lubamiseks peab kutsuja määrama mõlemad `dry_run=false` ja `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` on avaldatud ühilduvusaliasena väärtusele `run_translation`.

### Tõlgitud väljundi ülevaatamine

Kasutage `run_review` deterministlikeks kontrollideks, milleks pole vaja LLM-i ega Visioni mandaate:

!!! märkus „beeta”
    MCP pakub beeta- `run_review` API-t. See sobib kirjutuskaitstud ülevaatustöövoogudeks, kuid kontrollid ja probleemide skeemid võivad muutuda.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

Tulemus sisaldab jäädvustatud tekstiväljundit ja võimaluse korral struktureeritud ülevaatekokkuvõtet.

## Serveri käsitsi käivitamine

Käsitsi käivitamine on mõeldud peamiselt silumiseks või transpordikihtide jaoks, mis toimivad pikaajaliste serveritena.

Vaikimisi stdio-serveri silumine:

```bash
co-op-translator-mcp
```

Käivitage lähtekoodihoidlast:

```bash
python -m co_op_translator.mcp.server
```

Pikaajaliselt töötava HTTP- või SSE-serveri käivitamine:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

Kohalike redaktori- ja agendiliidestuste puhul eelistage kliendi hallatavat `stdio` konfiguratsiooni 2. sammus.

## Tööriistad

| Tööriist | Otstarve | Kirjutab faile |
| --- | --- | --- |
| `translate_markdown_content` | Tõlgib Markdowni stringi. | Ei |
| `translate_notebook_content` | Tõlgib märkmiku JSON-is olevad Markdowni lahtrid. | Ei |
| `translate_image_content` | Tõlgib ühel pildil oleva teksti ja tagastab pildi andmed base64-vormingus. | Valikuline, ainult juhul kui `output_path` on antud |
| `start_markdown_agent_translation` | Valmistab ette Markdowni tükid, mida hostagent saab tõlkida ilma Co-op Translatori LLM-mandaatandmeteta. | Ei |
| `finish_markdown_agent_translation` | Koostab Markdowni uuesti hostagendi tõlgitud tükkidest. | Ei |
| `start_notebook_agent_translation` | Valmistab ette märkmiku Markdowni lahtrite tükid, mida hostagent saab tõlkida. | Ei |
| `finish_notebook_agent_translation` | Koostab märkmiku JSON-i uuesti hostagendi tõlgitud tükkidest. | Ei |
| `rewrite_markdown_paths` | Kirjutab Markdowni sisu ja esiosaandmete teed tõlgitud sihttee jaoks ümber. | Ei |
| `rewrite_notebook_paths` | Kirjutab märkmiku Markdowni lahtrites olevad teed ümber. | Ei |
| `run_translation` | Käivitab projektitaseme tõlke nagu CLI. | Jah, kui `dry_run=false` ja `confirm_write=true` |
| `translate_project` | Ühilduvusalias väärtusele `run_translation`. | Jah, kui `dry_run=false` ja `confirm_write=true` |
| `run_review` | Käivitab deterministlikud ülevaatuskontrollid. | Ei |
| `get_configuration_status` | Teatab seadistatud LLM- ja Visioni teenusepakkujadest saladusi avaldamata. | Ei |
| `list_supported_languages` | Loetleb toetatud sihtkeelte koodid. | Ei |
| `get_api_overview` | Kirjeldab saadaolevaid MCP töövooge ja tööriistu. | Ei |

## Ressursid

| Ressursi URI | Otstarve |
| --- | --- |
| `co-op://api` | Töövoogude ja tööriistade JSON-ülevaade. |
| `co-op://supported-languages` | Toetatud keelekoodide JSON-loend. |
| `co-op://configuration` | Teenusepakkujate saadavuse JSON-kokkuvõte ilma saladusteta. |

## Viibad

| Viip | Otstarve |
| --- | --- |
| `translate_markdown_document_prompt` | Juhendab MCP-klienti sisu tõlkimisel ja soovi korral teede ümberkirjutamisel. |
| `agent_assisted_markdown_translation_prompt` | Juhendab MCP-klienti hostagendi abil Markdowni tõlkimisel ilma Co-op Translatori LLM-teenusepakkuja mandaatandmeteta. |
| `translate_repository_prompt` | Juhendab MCP-klienti hoidla tõlkimisel, alustades kuivkäivitusest. |

## Kopeeritavad näited

Markdowni sisu tõlkimine:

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

Tõlgitud Markdowni linkide ümberkirjutamine:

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

Markdowni tõlkimine hostagendi mudeliga:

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

Pärast seda, kui hostagent on iga tagastatud tüki tõlkinud, lõpetage toiming tervikliku objektiga `job` mille tagastas `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

Hoidla tõlke eelvaade:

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

## Tõrkeotsing

| Probleem | Mida proovida |
| --- | --- |
| MCP-klient ei leia `co-op-translator-mcp`. | Kasutage Pythoni käivitatava faili absoluutset teed ja `["-m", "co_op_translator.mcp.server"]` lähtekoodihoidla konfiguratsiooni. |
| Server on loendis, kuid tõlkimine nurjub. | Kutsuge `get_configuration_status` ja veenduge, et LLM-teenuse pakkuja oleks saadaval. |
| Soovite tõlkida Markdowni või märkmikke ilma teenusepakkuja mandaatandmeteta. | Kasutage `start_markdown_agent_translation` / `finish_markdown_agent_translation` või märkmiku vastavaid tööriistu, et hostagent tõlgiks tükid. |
| Pildi tõlkimine nurjub. | Kontrollige valitud pilditeenuse pakkuja mandaate ja kutsuge `get_configuration_status`. |
| Hoidla tõlkimisel ei kirjutata faile. | Määrake `dry_run=false` ja `confirm_write=true` alles pärast kasutaja selgesõnalist heakskiitu. |
| Kliendi konfiguratsiooni muudatusi ei kuvata. | Taaskäivitage MCP-klient või laadige see uuesti. |

## Ohutusmärkused

- MCP-tööriistade väljakutseid juhib hostrakenduse mudel, seega toimub hoidla tõlkimine vaikimisi kuivkäivitusena.
- Kogu hoidla tõlkimine võib luua, värskendada või eemaldada palju faile. Nõua kasutajalt selgesõnalist heakskiitu enne, kui määrad `confirm_write=true`.
- Konfiguratsiooni oleku tööriist ei tagasta kunagi API-võtmeid, otspunktide aadresse ega muid salajasi väärtusi.
- Pilditõlge tagastab base64-vormingus pildiandmeid. Suured pildid võivad põhjustada suuri tööriistavastuseid.
- Agendi abil töötavad tööriistad edastavad lähteosad ja viibad MCP-hostile. Kasuta neid ainult sellise sisuga, mida kasutaja on nõus sellele hosti agendimudelile saatma.
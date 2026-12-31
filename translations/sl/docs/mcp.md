# Strežnik MCP

Co-op Translator vključuje strežnik protokola Model Context Protocol za agente, urejevalnike in odjemalce, združljive z MCP.

Pri privzeti lokalni nastavitvi uporabnikom ni treba ročno zaganjati ločenega strežnika. Konfigurirajo odjemalca MCP, ta pa zažene `co-op-translator-mcp` samodejno prek `stdio` ko potrebuje orodja Co-op Translator.

Če se odločate med CLI, API-jem Python in MCP, najprej preberite [Izbira delovnega postopka](workflows.md).

MCP uporabite, kadar naj agent ali urejevalnik neposredno kliče Co-op Translator:

| Cilj uporabnika | Orodja MCP |
| --- | --- |
| Prevesti en dokument Markdown, zvezek ali sliko | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| Prevesti vsebino Markdown ali zvezka z gostiteljskim modelom agenta | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Po izbiri izhodne poti prepisati povezave v prevedeni vsebini Markdown ali zvezku | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Prevesti celotno skladišče tako kot pri CLI-ju | `run_translation`, `translate_project` |
| Pregledati prevedeni izhod brez poverilnic LLM | `run_review` |
| Pregledati zmožnosti in stanje okolja | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

Strežnik MCP ovija isti javni API Python, opisan v dokumentaciji [API Python](api.md). Orodja, ki uporabljajo ponudnike, uporabljajo iste konfigurirane ponudnike kot CLI in API Python. Orodja s pomočjo agenta pripravijo odseke, ki jih gostiteljski agent MCP prevede, nato pa Co-op Translator iz njih znova sestavi končni Markdown ali zvezek.

## 1. korak: namestitev in konfiguracija Co-op Translator

Namestite Co-op Translator v okolje Python, ki ga bo uporabljal vaš odjemalec MCP:

```bash
pip install co-op-translator
```

Za lokalni razvoj iz tega skladišča namestite paket v načinu za urejanje:

```bash
pip install -e .
```

Izberite način prevajanja, ki ga bo uporabljal vaš odjemalec MCP:

| Način | Uporaba | Poverilnice |
| --- | --- | --- |
| Na podlagi ponudnika | Co-op Translator kliče `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, ali `run_translation`. | Za prevajanje potrebujete Azure OpenAI, OpenAI ali Anthropic. Za prevajanje slik potrebujete tudi ponudnika slikovnih storitev. |
| S pomočjo agenta | Gostiteljski agent MCP prevaja odseke, ki jih vrne `start_markdown_agent_translation` ali `start_notebook_agent_translation`. | Za odseke Markdown ali zvezkov ne potrebujete poverilnic ponudnika LLM za Co-op Translator. Prevajanje slik še ni podprto v načinu s pomočjo agenta. |

Če začenjate s prevajanjem Markdowna ali zvezkov v agentu, kot sta Codex ali Claude Code, začnite z načinom s pomočjo agenta. Način na podlagi ponudnika uporabite, kadar želite, da Co-op Translator sam kliče konfigurirane ponudnike, kadar prevajate slike ali kadar izvajate prevajanje na ravni skladišča, kot pri CLI-ju.

Za poteke dela na podlagi ponudnika konfigurirajte enega ponudnika:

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

Za slike je privzeto nastavljen [GPT-6.1 Terra v Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Če želite namesto tega uporabiti ločen OCR, konfigurirajte Document Intelligence Read, kot sledi.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! opomba
    Način s pomočjo agenta trenutno podpira Markdown in celice Markdown v zvezkih. Prevajanje slik še vedno uporablja slikovni cevovod na podlagi ponudnika z izbranim ponudnikom slikovnih storitev.

## 2. korak: konfiguracija odjemalca MCP

Pri običajni lokalni `stdio` nastavitvi dodajte Co-op Translator v konfiguracijo odjemalca MCP. Odjemalec bo postopek samodejno zagnal in ustavil.

Konfiguracija nameščenega paketa:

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

Konfiguracija izvornega odjema v sistemu Windows:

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

Konfiguracija izvornega odjema v sistemu macOS ali Linux:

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

Po spremembi konfiguracije odjemalca MCP ga znova zaženite ali naložite, da bo zaznal novi strežnik.

## 3. korak: preverjanje strežnika v odjemalcu

Od odjemalca MCP zahtevajte seznam razpoložljivih orodij ali najprej pokličite enega od pomočnikov, ki omogočajo samo branje:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

Priporočena prva preverjanja:

| Orodje | Kaj preveriti |
| --- | --- |
| `get_api_overview` | Potrdi, da je strežnik dosegljiv, in prikaže razpoložljive poteke dela. |
| `list_supported_languages` | Potrdi, da je mogoče naložiti jezikovne podatke paketa. |
| `get_configuration_status` | Potrdi razpoložljivost ponudnikov LLM in Vision, ne da bi razkrilo skrivne vrednosti. |

## 4. korak: izbira poteka dela

### Prevajanje posameznih datotek ali dokumentov

Orodja za vsebino na podlagi ponudnika uporabite, kadar odjemalec MCP že ima vsebino dokumenta ali pot do slike, Co-op Translator pa naj pokliče konfigurirane ponudnike prevajanja.

Za Markdown:

1. Pokličite `translate_markdown_content` z `document`, `language_code`in po želji `source_path`.
2. Če bo prevedeni rezultat zapisan v izhodno postavitev Co-op Translator, pokličite `rewrite_markdown_paths`.
3. Odjemalec naj zapiše ali vrne končni `content`.

Za zvezke:

1. Pokličite `translate_notebook_content` z JSON-om zvezka in `language_code`.
2. Pokličite `rewrite_notebook_paths` če je treba povezave v prevedenem zvezku prilagoditi ciljni poti.
3. Zapišite ali vrnite končni JSON zvezka.

Za slike:

1. Pokličite `translate_image_content` z `image_path`, `language_code`in neobveznim `root_dir` ali `fast_mode`.
2. Preberite vrnjeni `data_base64` in `mime_type`.
3. Če `output_path` je navedeno, se prevedena slika shrani tudi na to pot.

Orodja za vsebino ne izvajajo odkrivanja projektov, posodabljanja metapodatkov, dodajanja izjav o omejitvi odgovornosti ali samodejnega prepisovanja poti. Če želite, da gostiteljski agent prevaja odseke Markdowna ali zvezkov brez poverilnic ponudnika LLM za Co-op Translator, uporabite spodnji potek dela s pomočjo agenta.

### Prevajanje z gostiteljskim modelom agenta

Orodja s pomočjo agenta uporabite, kadar želite, da gostiteljski agent MCP, na primer pomočnik za kodiranje, ustvari prevedeno besedilo, namesto da konfigurirate ponudnika LLM za Co-op Translator.

V odjemalcu MCP, ki temelji na klepetu, vam običajno ni treba sami pisati JSON-a za orodja. Agenta prosite, naj uporabi potek dela s pomočjo agenta:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

Za zvezke uporabite enak vzorec:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

Če vaš odjemalec MCP podpira pozive strežnika, uporabite `agent_assisted_markdown_translation_prompt` da odjemalec naloži enaka navodila za potek dela.

Za Markdown:

1. Pokličite `start_markdown_agent_translation` z `document`, `language_code`in po želji `source_path`.
2. Vsak vrnjeni odsek prevedite v gostiteljskem agentu, pri tem pa upoštevajte odsek `prompt`.
3. Pokličite `finish_markdown_agent_translation` z izvirnim `job` in prevedenimi odseki z uporabo `chunk_id` in `translated_text`.
4. Če bo vsebina zapisana na ciljno pot za prevod, pokličite `rewrite_markdown_paths`.

Za zvezke:

1. Pokličite `start_notebook_agent_translation` z JSON-om zvezka in `language_code`.
2. Vsak vrnjeni odsek prevedite v gostiteljskem agentu.
3. Pokličite `finish_notebook_agent_translation` z izvirnim `job` in prevedenimi odseki.
4. Pokličite `rewrite_notebook_paths` če je treba povezave v prevedenem zvezku prilagoditi ciljni poti.

Orodja s pomočjo agenta ne kličejo konfiguriranega ponudnika LLM iz Co-op Translator. Za prevajanje vrnjenih odsekov je odgovoren gostiteljski agent. Co-op Translator poskrbi za razdelitev Markdowna na odseke, ohranjanje nadomestnih oznak, ponovno sestavljanje glave frontmatter, zamenjavo celic zvezka in normalizacijo po prevodu.

### Prevajanje celotnega skladišča

Uporabite `run_translation` kadar želi uporabnik, da se Co-op Translator obnaša kot `translate` CLI.

Prevajanje skladišča je privzeto nastavljeno na `dry_run=true` da lahko agent pregleda obseg, preden se datoteke spremenijo:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

Rezultat `run_translation` vključuje polje `events` z dogodki napredka, označenimi z različicami. Odjemalci MCP naj uporabljajo polja, kot sta
`co-op.translation.event.v1` na primer
in `type`, `stage_key`, `completed`, `total`, namesto da `current_path` razčlenjujejo zajeto besedilo konzole. Podajte
da te dogodke zapišete tudi `json_events_path` v datoteko NDJSON.
v datoteko NDJSON.

Za omogočanje zapisovanja mora klicatelj nastaviti oboje: `dry_run=false` in `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` je na voljo kot vzdevek za združljivost z `run_translation`.

### Pregled prevedenega izhoda

Uporabite `run_review` za deterministična preverjanja, ki ne zahtevajo poverilnic LLM ali Vision:

!!! opomba »Beta«
    MCP izpostavlja beta `run_review` API. Primeren je za poteke pregleda, ki omogočajo samo branje, vendar se lahko preverjanja pregleda in sheme težav spreminjajo.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

Rezultat vključuje zajeto besedilno vsebino in strukturiran povzetek pregleda, kadar je na voljo.

## Ročni zagoni strežnika

Ročni zagoni so namenjeni predvsem odpravljanju napak ali prenosom, ki delujejo kot dolgotrajni strežniki.

Odpravljanje napak v privzetem strežniku stdio:

```bash
co-op-translator-mcp
```

Zaženite iz izvornega odjema:

```bash
python -m co_op_translator.mcp.server
```

Zaženite dolgotrajni strežnik HTTP ali SSE:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

Za lokalne integracije urejevalnikov in agentov dajte prednost konfiguraciji `stdio` ki jo upravlja odjemalec, opisani v 2. koraku.

## Orodja

| Orodje | Namen | Zapisuje datoteke |
| --- | --- | --- |
| `translate_markdown_content` | Prevede niz Markdown. | Ne |
| `translate_notebook_content` | Prevede celice Markdown v JSON-u zvezka. | Ne |
| `translate_image_content` | Prevede besedilo na eni sliki in vrne podatke slike v obliki base64. | Neobvezno, samo če je podan `output_path` je podan |
| `start_markdown_agent_translation` | Pripravi odseke Markdowna, ki jih gostiteljski agent prevede brez poverilnic ponudnika LLM za Co-op Translator. | Ne |
| `finish_markdown_agent_translation` | Znova sestavi Markdown iz odsekov, ki jih je prevedel gostiteljski agent. | Ne |
| `start_notebook_agent_translation` | Pripravi odseke celic Markdown v zvezku, ki jih prevede gostiteljski agent. | Ne |
| `finish_notebook_agent_translation` | Znova sestavi JSON zvezka iz odsekov, ki jih je prevedel gostiteljski agent. | Ne |
| `rewrite_markdown_paths` | Prepiše poti v telesu Markdowna in glavi frontmatter za ciljno pot prevoda. | Ne |
| `rewrite_notebook_paths` | Prepiše poti v celicah Markdown zvezka. | Ne |
| `run_translation` | Izvede prevajanje na ravni projekta, kot pri CLI-ju. | Da, kadar sta `dry_run=false` in `confirm_write=true` |
| `translate_project` | Vzdevek za združljivost z `run_translation`. | Da, kadar sta `dry_run=false` in `confirm_write=true` |
| `run_review` | Izvede deterministična preverjanja pregleda. | Ne |
| `get_configuration_status` | Prikaže konfigurirane ponudnike LLM in Vision, ne da bi razkrilo skrivnosti. | Ne |
| `list_supported_languages` | Navede podprte kode ciljnih jezikov. | Ne |
| `get_api_overview` | Opiše razpoložljive poteke dela in orodja MCP. | Ne |

## Viri

| URI vira | Namen |
| --- | --- |
| `co-op://api` | Pregled potekov dela in orodij v obliki JSON. |
| `co-op://supported-languages` | Seznam podprtih kod jezikov v obliki JSON. |
| `co-op://configuration` | Povzetek razpoložljivosti ponudnikov v obliki JSON, brez skrivnosti. |

## Pozivi

| Poziv | Namen |
| --- | --- |
| `translate_markdown_document_prompt` | Vodi odjemalca MCP skozi prevajanje vsebine in neobvezno prepisovanje poti. |
| `agent_assisted_markdown_translation_prompt` | Vodi odjemalca MCP skozi prevajanje Markdowna z gostiteljskim agentom brez poverilnic ponudnika LLM za Co-op Translator. |
| `translate_repository_prompt` | Vodi odjemalca MCP skozi prevajanje skladišča, ki se najprej izvede v načinu suhega zagona. |

## Primeri za kopiranje in lepljenje

Prevedite vsebino Markdown:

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

Prepišite povezave v prevedenem Markdownu:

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

Prevedite Markdown z gostiteljskim modelom agenta:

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

Ko gostiteljski agent prevede vsak vrnjeni odsek, dokončajte opravilo s celotnim objektom `job` ki ga vrne `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

Predogled prevajanja skladišča:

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

## Odpravljanje težav

| Težava | Kaj poskusiti |
| --- | --- |
| Odjemalec MCP ne najde `co-op-translator-mcp`. | Uporabite absolutno pot do izvršne datoteke Python in `["-m", "co_op_translator.mcp.server"]` konfiguracijo izvornega odjema. |
| Strežnik je prikazan na seznamu, vendar prevajanje ne uspe. | Pokličite `get_configuration_status` in preverite, ali je ponudnik LLM na voljo. |
| Želite prevesti Markdown ali zvezek brez poverilnic ponudnika. | Uporabite `start_markdown_agent_translation` / `finish_markdown_agent_translation` ali ustrezna orodja za zvezke, da gostiteljski agent prevede odseke. |
| Prevajanje slike ne uspe. | Preverite poverilnice izbranega ponudnika slikovnih storitev in pokličite `get_configuration_status`. |
| Prevajanje skladišča ne zapisuje datotek. | Nastavite `dry_run=false` in `confirm_write=true` šele po izrecni odobritvi uporabnika. |
| Spremembe konfiguracije odjemalca niso vidne. | Znova zaženite ali naložite odjemalca MCP. |

## Varnostne opombe

- Klice orodij MCP nadzoruje model gostiteljske aplikacije, zato je prevajanje skladišča privzeto v načinu suhega zagona.
- Prevod celotnega repozitorija lahko ustvari, posodobi ali odstrani številne datoteke. Preden nastavite `confirm_write=true`.
- Orodje za preverjanje stanja konfiguracije nikoli ne vrne ključev API, končnih točk ali drugih skrivnih vrednosti.
- Prevajanje slik vrne slikovne podatke v formatu base64. Velike slike lahko povzročijo obsežne odzive orodja.
- Orodja s pomočjo agenta vrnejo izvorne odseke in pozive gostitelju MCP. Uporabljajte jih samo z vsebino, ki jo je uporabnik pripravljen poslati agentskemu modelu gostitelja.
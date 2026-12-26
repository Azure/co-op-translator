# MCP poslužitelj

Co-op Translator uključuje poslužitelj Model Context Protocol za agente, uređivače i klijente kompatibilne s MCP-om.

Za zadanu lokalnu postavku korisnici ne moraju ručno održavati zaseban poslužitelj. Konfiguriraju svoj MCP klijent, a klijent pokreće `co-op-translator-mcp` automatski putem `stdio` kada su mu potrebni alati Co-op Translatora.

Ako birate između CLI-ja, Python API-ja i MCP-a, počnite s odabirom [tijeka rada](workflows.md).

Upotrijebite MCP kada bi agent ili uređivač trebao izravno pozivati Co-op Translator:

| Cilj korisnika | MCP alati |
| --- | --- |
| Prevesti jedan Markdown dokument, bilježnicu ili sliku | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| Prevesti Markdown ili sadržaj bilježnice pomoću modela glavnog agenta | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Prepisati poveznice u prevedenom Markdownu ili bilježnici nakon odabira izlazne putanje | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Prevesti cijelo spremište kao pomoću CLI-ja | `run_translation`, `translate_project` |
| Pregledati prevedeni izlaz bez vjerodajnica za LLM | `run_review` |
| Pregledati mogućnosti i stanje okruženja | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

MCP poslužitelj obuhvaća isti javni Python API dokumentiran u [Python API-ju](api.md). Alati koji koriste pružatelje usluga koriste iste konfigurirane pružatelje kao CLI i Python API. Alati uz pomoć agenta pripremaju dijelove koje MCP glavni agent prevodi, a zatim Co-op Translator sastavlja završni Markdown ili bilježnicu.

## 1. korak: instalirajte i konfigurirajte Co-op Translator

Instalirajte Co-op Translator u Python okruženje koje će upotrebljavati vaš MCP klijent:

```bash
pip install co-op-translator
```

Za lokalni razvoj iz ovog spremišta instalirajte paket u načinu rada koji omogućuje uređivanje:

```bash
pip install -e .
```

Odaberite način prevođenja koji će upotrebljavati vaš MCP klijent:

| Način rada | Upotrijebite za | Vjerodajnice |
| --- | --- | --- |
| Uz podršku pružatelja usluga | Co-op Translator poziva `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`ili `run_translation`. | Za prevođenje je potreban Azure OpenAI, OpenAI ili Anthropic. Za prevođenje slika potreban je i pružatelj usluga za slike. |
| Uz pomoć agenta | MCP glavni agent prevodi dijelove koje vraća `start_markdown_agent_translation` ili `start_notebook_agent_translation`. | Za Markdown ili dijelove bilježnice nisu potrebne vjerodajnice za LLM pružatelje usluga Co-op Translatora. Prevođenje slika još nije obuhvaćeno načinom rada uz pomoć agenta. |

Ako počinjete s prevođenjem Markdowna ili bilježnice u agentu kao što su Codex ili Claude Code, počnite s načinom rada uz pomoć agenta. Upotrijebite način rada uz podršku pružatelja usluga kada želite da Co-op Translator poziva vaše konfigurirane pružatelje, kada prevodite slike ili kada izvodite prevođenje na razini spremišta kao pomoću CLI-ja.

Konfigurirajte jednog pružatelja za tijekove rada uz podršku pružatelja usluga:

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

Za slike je zadano [GPT-6.1 Terra na Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Da biste umjesto toga upotrebljavali zaseban OCR, konfigurirajte Document Intelligence Read na sljedeći način.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! napomena
    Način rada uz pomoć agenta trenutačno obuhvaća Markdown i Markdown ćelije bilježnica. Prevođenje slika i dalje upotrebljava cjevovod za slike uz podršku pružatelja usluga s odabranim pružateljem usluga za slike.

## 2. korak: konfigurirajte MCP klijent

Za uobičajenu lokalnu `stdio` postavku dodajte Co-op Translator u konfiguraciju MCP klijenta. Klijent će automatski pokretati i zaustavljati proces.

Konfiguracija instaliranog paketa:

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

Konfiguracija izvornog stabla na Windowsu:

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

Konfiguracija izvornog stabla na macOS-u ili Linuxu:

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

Nakon promjene konfiguracije MCP klijenta ponovno pokrenite ili učitajte klijent kako bi mogao otkriti novi poslužitelj.

## 3. korak: provjerite poslužitelj u klijentu

Zatražite od MCP klijenta popis dostupnih alata ili najprije pozovite jedan od pomoćnih alata samo za čitanje:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

Korisne početne provjere:

| Alat | Što provjeriti |
| --- | --- |
| `get_api_overview` | Potvrđuje da je poslužitelj dostupan i prikazuje dostupne tijekove rada. |
| `list_supported_languages` | Potvrđuje da se mogu učitati podaci o jezicima u paketu. |
| `get_configuration_status` | Potvrđuje dostupnost LLM-a i pružatelja usluga za Vision bez otkrivanja vrijednosti tajni. |

## 4. korak: odaberite tijek rada

### Prevođenje pojedinačnih datoteka ili dokumenata

Upotrijebite alate za sadržaj uz podršku pružatelja usluga kada MCP klijent već ima sadržaj dokumenta ili putanju slike, a Co-op Translator treba pozivati konfigurirane pružatelje usluga prevođenja.

Za Markdown:

1. Pozovite `translate_markdown_content` s `document`, `language_code`i, po želji, `source_path`.
2. Ako će se prevedeni rezultat zapisati u izlazni raspored Co-op Translatora, pozovite `rewrite_markdown_paths`.
3. Neka klijent zapiše ili vrati završni `content`.

Za bilježnice:

1. Pozovite `translate_notebook_content` s JSON-om bilježnice i `language_code`.
2. Pozovite `rewrite_notebook_paths` ako je potrebno prilagoditi poveznice u prevedenoj bilježnici ciljnoj putanji.
3. Zapišite ili vratite završni JSON bilježnice.

Za slike:

1. Pozovite `translate_image_content` s `image_path`, `language_code`i, po želji, `root_dir` ili `fast_mode`.
2. Pročitajte vraćeni `data_base64` i `mime_type`.
3. Ako je naveden `output_path` , prevedena se slika sprema i na tu putanju.

Alati za sadržaj ne otkrivaju projekte, ne ažuriraju metapodatke, ne dodaju izjave o odricanju odgovornosti i ne prepisuju putanje automatski. Ako želite da glavni agent prevodi dijelove Markdowna ili bilježnice bez vjerodajnica za LLM pružatelje usluga Co-op Translatora, upotrijebite tijek rada uz pomoć agenta u nastavku.

### Prevođenje pomoću modela glavnog agenta

Upotrijebite alate uz pomoć agenta kada želite da MCP glavni agent, primjerice pomoćnik za programiranje, izradi prevedeni tekst umjesto da konfigurirate LLM pružatelja usluga za Co-op Translator.

U MCP klijentu koji se temelji na chatu obično ne morate sami pisati JSON za alate. Zatražite od agenta da upotrijebi tijek rada uz pomoć agenta:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

Za bilježnice upotrijebite isti obrazac:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

Ako vaš MCP klijent podržava upite poslužitelja, upotrijebite `agent_assisted_markdown_translation_prompt` kako bi klijent učitao iste upute za tijek rada.

Za Markdown:

1. Pozovite `start_markdown_agent_translation` s `document`, `language_code`i, po želji, `source_path`.
2. Prevedite svaki vraćeni dio u glavnom agentu slijedeći upute za dio `prompt`.
3. Pozovite `finish_markdown_agent_translation` s izvornim `job` i prevedenim dijelovima pomoću `chunk_id` i `translated_text`.
4. Ako će se sadržaj zapisati na ciljnu putanju za prijevod, pozovite `rewrite_markdown_paths`.

Za bilježnice:

1. Pozovite `start_notebook_agent_translation` s JSON-om bilježnice i `language_code`.
2. Prevedite svaki vraćeni dio u glavnom agentu.
3. Pozovite `finish_notebook_agent_translation` s izvornim `job` i prevedenim dijelovima.
4. Pozovite `rewrite_notebook_paths` ako je potrebno prilagoditi poveznice u prevedenoj bilježnici ciljnoj putanji.

Alati uz pomoć agenta ne pozivaju konfiguriranog LLM pružatelja usluga iz Co-op Translatora. Za prevođenje vraćenih dijelova odgovoran je glavni agent. Co-op Translator obrađuje dijeljenje Markdow­na na dijelove, očuvanje rezerviranih mjesta, ponovno sastavljanje frontmattera, zamjenu ćelija bilježnice i normalizaciju nakon prevođenja.

### Prevođenje cijelog spremišta

Upotrijebite `run_translation` kada korisnik želi da se Co-op Translator ponaša kao `translate` CLI.

Prevođenje spremišta prema zadanim postavkama koristi `dry_run=true` kako bi agent mogao pregledati opseg prije promjena datoteka:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

Rezultat `run_translation` uključuje polje `events` s događajima napretka označenima verzijom. MCP klijenti trebali bi upotrebljavati polja kao što su
`co-op.translation.event.v1` i
te `type`, `stage_key`, `completed`, `total`, umjesto `current_path` raščlanjivanja snimljenog teksta konzole. Dodajte
kako biste te događaje zapisali i `json_events_path` u NDJSON datoteku.
Za dopuštanje zapisivanja pozivatelj mora postaviti oboje:

i `dry_run=false` izložen je kao pseudonim radi kompatibilnosti za `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` Pregled prevedenog izlaza `run_translation`.

### Upotrijebite

za determinističke provjere koje ne zahtijevaju vjerodajnice za LLM ili Vision: `run_review` napomena „Beta”

!!! MCP izlaže beta-verziju
    API-ja. Siguran je za tijekove rada pregleda samo za čitanje, no provjere pregleda i sheme problema mogu se mijenjati. `run_review` Rezultat uključuje snimljeni tekstualni izlaz i strukturirani sažetak pregleda kada je dostupan.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

Ručno pokretanje poslužitelja

## Ručno pokretanje uglavnom je namijenjeno otklanjanju poteškoća ili prijenosima koji se ponašaju kao dugotrajni poslužitelji.

Otklonite poteškoće sa zadanim poslužiteljem stdio:

Pokretanje iz izvornog stabla:

```bash
co-op-translator-mcp
```

Pokretanje dugotrajnog HTTP ili SSE poslužitelja:

```bash
python -m co_op_translator.mcp.server
```

Za lokalne integracije uređivača i agenata prednost dajte konfiguraciji kojom upravlja klijent

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

iz 2. koraka. `stdio` Alati

## Alat

| Svrha | Zapisuje datoteke | Prevedite Markdown niz. |
| --- | --- | --- |
| `translate_markdown_content` | Ne | Prevedite Markdown ćelije u JSON-u bilježnice. |
| `translate_notebook_content` | Ne | Prevedite tekst na jednoj slici i vratite podatke slike u base64 formatu. |
| `translate_image_content` | Neobavezno, samo ako je navedeno | Prevedite Markdown u dijelove za glavnog agenta bez vjerodajnica za LLM Co-op Translatora. `output_path` Ne |
| `start_markdown_agent_translation` | Ponovno sastavite Markdown iz dijelova koje je preveo glavni agent. | Ne |
| `finish_markdown_agent_translation` | Pripremite dijelove Markdown ćelija bilježnice za prijevod u glavnom agentu. | Ne |
| `start_notebook_agent_translation` | Ponovno sastavite JSON bilježnice iz dijelova koje je preveo glavni agent. | Ne |
| `finish_notebook_agent_translation` | Prepišite putanje u tijelu Markdowna i frontmatteru za ciljnu putanju prijevoda. | Ne |
| `rewrite_markdown_paths` | Prepišite putanje unutar Markdown ćelija bilježnice. | Ne |
| `rewrite_notebook_paths` | Pokrenite prevođenje na razini projekta kao pomoću CLI-ja. | Da, kada su |
| `run_translation` | i | Pseudonim radi kompatibilnosti za `dry_run=false` Da, kada su `confirm_write=true` |
| `translate_project` | i `run_translation`. | Pokrenite determinističke provjere pregleda. `dry_run=false` Ne `confirm_write=true` |
| `run_review` | Prikažite konfigurirane LLM i Vision pružatelje usluga bez otkrivanja tajni. | Ne |
| `get_configuration_status` | Navedite podržane kodove ciljnih jezika. | Ne |
| `list_supported_languages` | Opišite dostupne MCP tijekove rada i alate. | Ne |
| `get_api_overview` | Resursi | URI resursa |

## Svrha

| JSON pregled tijekova rada i alata. | JSON popis podržanih kodova jezika. |
| --- | --- |
| `co-op://api` | JSON sažetak dostupnosti pružatelja usluga bez tajni. |
| `co-op://supported-languages` | Upiti |
| `co-op://configuration` | Upit |

## Svrha

| Vodi MCP klijent kroz prevođenje sadržaja i neobavezno prepisivanje putanja. | Vodi MCP klijent kroz prevođenje Markdowna u glavnom agentu bez vjerodajnica za LLM pružatelje usluga Co-op Translatora. |
| --- | --- |
| `translate_markdown_document_prompt` | Vodi MCP klijent kroz prevođenje spremišta najprije u probnom načinu rada. |
| `agent_assisted_markdown_translation_prompt` | Primjeri za kopiranje i lijepljenje |
| `translate_repository_prompt` | Prevedite Markdown sadržaj: |

## Prepišite poveznice u prevedenom Markdownu:

Prevedite Markdown pomoću modela glavnog agenta:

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

Nakon što glavni agent prevede svaki vraćeni dio, dovršite posao cijelim objektom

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

koji vraća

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

Pregledajte prijevod spremišta: `job` Otklanjanje poteškoća `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

Problem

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

## Što pokušati

| MCP klijent ne može pronaći | Upotrijebite apsolutnu putanju do izvršne datoteke Pythona i |
| --- | --- |
| konfiguraciju izvornog stabla. `co-op-translator-mcp`. | Poslužitelj je na popisu, ali prijevod ne uspijeva. `["-m", "co_op_translator.mcp.server"]` Pozovite |
| i potvrdite da je dostupan LLM pružatelj usluga. | Želite prevoditi Markdown ili bilježnicu bez vjerodajnica pružatelja usluga. `get_configuration_status` Upotrijebite |
| ili odgovarajuće alate za bilježnice kako bi glavni agent preveo dijelove. | Prevođenje slike ne uspijeva. `start_markdown_agent_translation` / `finish_markdown_agent_translation` Provjerite vjerodajnice odabranog pružatelja usluga za slike i pozovite |
| Prevođenje spremišta ne zapisuje datoteke. | Postavite `get_configuration_status`. |
| i | samo nakon izričitog odobrenja korisnika. `dry_run=false` Promjene konfiguracije klijenta nisu vidljive. `confirm_write=true` Ponovno pokrenite ili učitajte MCP klijent. |
| Sigurnosne napomene | Pozivima MCP alata upravlja model glavne aplikacije, stoga je prevođenje spremišta prema zadanim postavkama u probnom načinu rada. |

## Sigurnosne napomene

- Pozivima MCP alata upravlja model glavne aplikacije, stoga je prevođenje spremišta prema zadanim postavkama u probnom načinu rada.
- Prijevod cijelog repozitorija može stvoriti, ažurirati ili ukloniti mnogo datoteka. Zatražite izričito odobrenje korisnika prije postavljanja `confirm_write=true`.
- Alat za status konfiguracije nikad ne vraća API ključeve, krajnje točke ni druge tajne vrijednosti.
- Prijevod slika vraća podatke slike u base64 kodiranju. Velike slike mogu proizvesti opsežne odgovore alata.
- Alati potpomognuti agentom vraćaju izvorne dijelove i upite MCP hostu. Koristite ih samo sa sadržajem koji je korisniku prihvatljivo poslati agentskom modelu tog hosta.
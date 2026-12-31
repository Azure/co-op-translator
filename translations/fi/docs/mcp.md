# MCP-palvelin

Co-op Translator sisältää Model Context Protocol -palvelimen agenteille, editoreille ja MCP-yhteensopiville asiakasohjelmille.

Oletusarvoisessa paikallisessa kokoonpanossa käyttäjien ei tarvitse pitää erillistä palvelinta käynnissä käsin. He määrittävät MCP-asiakasohjelmansa, joka käynnistää `co-op-translator-mcp` automaattisesti `stdio` Co-op Translatorin työkalut tarpeen mukaan.

Jos pohdit, valitsetko CLI:n, Python API:n vai MCP:n, aloita sivulta [Valitse työnkulku](workflows.md).

Käytä MCP:tä, kun agentin tai editorin tulee kutsua Co-op Translatoria suoraan:

| Käyttäjän tavoite | MCP-työkalut |
| --- | --- |
| Käännä yksi Markdown-dokumentti, muistikirja tai kuva | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| Käännä Markdown- tai muistikirjasisältöä isäntäagentin mallilla | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Muokkaa käännetyn Markdownin tai muistikirjan linkkejä tulostuspolun valinnan jälkeen | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Käännä koko repositorio CLI:n tavoin | `run_translation`, `translate_project` |
| Tarkista käännetty tuloste ilman LLM-tunnistetietoja | `run_review` |
| Tarkastele ominaisuuksia ja ympäristön tilaa | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

MCP-palvelin käärii saman julkisen Python API:n, joka on dokumentoitu sivulla [Python API](api.md). Palveluntarjoajaa käyttävät työkalut hyödyntävät samoja määritettyjä palveluntarjoajia kuin CLI ja Python API. Agenttiavusteiset työkalut valmistelevat lohkoja MCP-isäntäagentin käännettäväksi ja käyttävät sitten Co-op Translatoria lopullisen Markdownin tai muistikirjan muodostamiseen.

## Vaihe 1: Asenna ja määritä Co-op Translator

Asenna Co-op Translator siihen Python-ympäristöön, jota MCP-asiakasohjelmasi käyttää:

```bash
pip install co-op-translator
```

Jos kehität paikallisesti tästä repositoriosta, asenna paketti muokattavassa tilassa:

```bash
pip install -e .
```

Valitse MCP-asiakasohjelmasi käyttämä käännöstila:

| Tila | Käyttötarkoitus | Tunnistetiedot |
| --- | --- | --- |
| Palveluntarjoajapohjainen | Co-op Translator kutsuu `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, tai `run_translation`. | Kääntäminen edellyttää Azure OpenAI-, OpenAI- tai Anthropic-palvelua. Kuvien kääntäminen edellyttää lisäksi kuvapalveluntarjoajaa. |
| Agenttiavusteinen | MCP-isäntäagentti kääntää kohdan palauttamat lohkot `start_markdown_agent_translation` tai `start_notebook_agent_translation`. | Markdown- tai muistikirjalohkojen kääntämiseen ei tarvita Co-op Translatorin LLM-palveluntarjoajan tunnistetietoja. Agenttiavusteinen tila ei vielä tue kuvien kääntämistä. |

Jos aloitat Markdownin tai muistikirjan kääntämisellä Codexin tai Claude Coden kaltaisessa agentissa, aloita agenttiavusteisella tilalla. Käytä palveluntarjoajapohjaista tilaa, kun haluat Co-op Translatorin kutsuvan määrittämiäsi palveluntarjoajia, kun käännät kuvia tai kun käännät koko repositorion CLI:n tavoin.

Määritä palveluntarjoajapohjaisia työnkulkuja varten yksi palveluntarjoaja:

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

Kuvissa käytetään oletusarvoisesti palvelua [GPT-6.1 Terra Azure OpenAIssa](azure-ai-setup.md#translate-images-with-azure-openai). Jos haluat käyttää erillistä OCR-palvelua, määritä Document Intelligence Read seuraavasti.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! huomautus
    Agenttiavusteinen tila kattaa tällä hetkellä Markdownin ja muistikirjojen Markdown-solut. Kuvien kääntämisessä käytetään yhä palveluntarjoajapohjaista kuvaputkea ja valittua kuvapalveluntarjoajaa.

## Vaihe 2: Määritä MCP-asiakasohjelma

Tavallista paikallista `stdio` kokoonpanoa varten lisää Co-op Translator MCP-asiakasohjelmasi määritykseen. Asiakasohjelma käynnistää ja pysäyttää prosessin automaattisesti.

Asennetun paketin kokoonpano:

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

Lähdekoodin kopion kokoonpano Windowsissa:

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

Lähdekoodin kopion kokoonpano macOS:ssä tai Linuxissa:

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

Kun olet muuttanut MCP-asiakasohjelman kokoonpanoa, käynnistä asiakasohjelma uudelleen tai lataa se uudelleen, jotta se löytää uuden palvelimen.

## Vaihe 3: Varmista palvelimen toiminta asiakasohjelmassa

Pyydä MCP-asiakasohjelmaa luettelemaan käytettävissä olevat työkalut tai kutsu ensin jotakin vain luku -toimintoa:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

Hyödyllisiä alkutarkistuksia:

| Työkalu | Tarkistettava asia |
| --- | --- |
| `get_api_overview` | Varmistaa, että palvelimeen saa yhteyden, ja näyttää käytettävissä olevat työnkulut. |
| `list_supported_languages` | Varmistaa, että paketin kielitiedot voidaan ladata. |
| `get_configuration_status` | Varmistaa LLM- ja Vision-palveluntarjoajien saatavuuden paljastamatta salaisia arvoja. |

## Vaihe 4: Valitse työnkulku

### Käännä yksittäisiä tiedostoja tai dokumentteja

Käytä palveluntarjoajapohjaisia sisältötyökaluja, kun MCP-asiakasohjelmalla on jo dokumentin sisältö tai kuvan polku ja Co-op Translatorin halutaan kutsuvan määritettyjä käännöspalveluntarjoajia.

Markdownin kääntäminen:

1. Kutsu `translate_markdown_content` arvolla `document`, `language_code`, ja halutessasi myös `source_path`.
2. Jos käännetty tulos kirjoitetaan Co-op Translatorin tulostusasetteluun, kutsu `rewrite_markdown_paths`.
3. Anna asiakasohjelman kirjoittaa tai palauttaa lopullinen `content`.

Muistikirjojen kääntäminen:

1. Kutsu `translate_notebook_content` muistikirjan JSON-tiedoilla ja `language_code`.
2. Kutsu `rewrite_notebook_paths` jos käännetyn muistikirjan linkkejä on muokattava kohdepolkua varten.
3. Kirjoita tai palauta lopullinen muistikirjan JSON.

Kuvien kääntäminen:

1. Kutsu `translate_image_content` arvolla `image_path`, `language_code`, ja valinnaisesti `root_dir` tai `fast_mode`.
2. Lue palautettu `data_base64` ja `mime_type`.
3. Jos `output_path` on annettu, käännetty kuva tallennetaan myös kyseiseen polkuun.

Sisältötyökalut eivät etsi projektia, päivitä metatietoja, lisää vastuuvapauslausekkeita tai muokkaa polkuja automaattisesti. Jos haluat isäntäagentin kääntävän Markdown- tai muistikirjalohkoja ilman Co-op Translatorin LLM-palveluntarjoajan tunnistetietoja, käytä alla kuvattua agenttiavusteista työnkulkua.

### Käännä isäntäagentin mallilla

Käytä agenttiavusteisia työkaluja, kun haluat MCP-isäntäagentin, kuten koodausavustajan, tuottavan käännetyn tekstin sen sijaan, että määrittäisit Co-op Translatorille LLM-palveluntarjoajan.

Keskustelupohjaisessa MCP-asiakasohjelmassa työkalujen JSON-tietoja ei yleensä tarvitse kirjoittaa itse. Pyydä agenttia käyttämään agenttiavusteista työnkulkua:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

Muistikirjojen kohdalla käytä samaa tapaa:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

Jos MCP-asiakasohjelmasi tukee palvelinkehotteita, käytä komentoa `agent_assisted_markdown_translation_prompt` jotta asiakasohjelma lataa samat työnkulun ohjeet.

Markdownin kääntäminen:

1. Kutsu `start_markdown_agent_translation` arvolla `document`, `language_code`, ja halutessasi myös `source_path`.
2. Käännä kukin palautettu lohko isäntäagentissa noudattamalla lohkon `prompt`.
3. Kutsu `finish_markdown_agent_translation` alkuperäisellä `job` ja käännetyillä lohkoilla käyttäen `chunk_id` ja `translated_text`.
4. Jos sisältö kirjoitetaan käännettyyn kohdepolkuun, kutsu `rewrite_markdown_paths`.

Muistikirjojen kääntäminen:

1. Kutsu `start_notebook_agent_translation` muistikirjan JSON-tiedoilla ja `language_code`.
2. Käännä kukin palautettu lohko isäntäagentissa.
3. Kutsu `finish_notebook_agent_translation` alkuperäisellä `job` ja käännetyillä lohkoilla.
4. Kutsu `rewrite_notebook_paths` jos käännetyn muistikirjan linkit on mukautettava kohdepolkuun.

Agenttiavusteiset työkalut eivät kutsu Co-op Translatorin kautta määritettyä LLM-palveluntarjoajaa. Isäntäagentti vastaa palautettujen lohkojen kääntämisestä. Co-op Translator huolehtii Markdownin lohkoihin jakamisesta, paikkamerkkien säilyttämisestä, etumetadatan uudelleenmuodostamisesta, muistikirjan solujen korvaamisesta ja käännöksen jälkeisestä normalisoinnista.

### Käännä koko repositorio

Käytä työkalua `run_translation` kun käyttäjä haluaa Co-op Translatorin toimivan kuten `translate` CLI.

Repositorion käännöksessä käytetään oletusarvoisesti tilaa `dry_run=true` jotta agentti voi tarkastella laajuutta ennen tiedostojen muuttamista:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

Kohdan `run_translation` tulos sisältää `events` taulukon, jossa on versioituja
`co-op.translation.event.v1` edistymistapahtumia. MCP-asiakasohjelmien tulee käyttää kenttiä, kuten
ja `type`, `stage_key`, `completed`, `total`, sekä `current_path` sen sijaan, että ne
jäsentäisivät kaapattua konsolitekstiä. Välitä `json_events_path` myös näiden tapahtumien kirjoittamiseksi
NDJSON-tiedostoon.

Kirjoittamisen sallimiseksi kutsujan on asetettava sekä `dry_run=false` että `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` on määritetty yhteensopivuusaliakseksi kohteelle `run_translation`.

### Tarkista käännetty tuloste

Käytä työkalua `run_review` deterministisiin tarkistuksiin, jotka eivät edellytä LLM- tai Vision-tunnistetietoja:

!!! huomautus ”Beta”
    MCP tarjoaa beetaversion `run_review` API:sta. Se soveltuu vain luku -tarkistustyönkulkuihin, mutta tarkistukset ja ongelmien skeemat voivat muuttua.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

Tulos sisältää kaapatun tekstimuotoisen tulosteen ja saatavilla olevan jäsennellyn tarkistusyhteenvedon.

## Palvelimen manuaalinen käynnistäminen

Manuaalinen käynnistys on tarkoitettu lähinnä virheenkorjaukseen tai siirtoihin, jotka toimivat pitkäikäisinä palvelimina.

Virheenjäljitä oletusarvoista stdio-palvelinta:

```bash
co-op-translator-mcp
```

Suorita lähdekoodin kopiosta:

```bash
python -m co_op_translator.mcp.server
```

Käynnistä pitkäikäinen HTTP- tai SSE-palvelin:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

Suosi paikallisissa editori- ja agenttiintegraatioissa asiakasohjelman hallitsemaa `stdio` vaiheen 2 kokoonpanoa.

## Työkalut

| Työkalu | Käyttötarkoitus | Kirjoittaa tiedostoja |
| --- | --- | --- |
| `translate_markdown_content` | Kääntää Markdown-merkkijonon. | Ei |
| `translate_notebook_content` | Kääntää muistikirjan JSON-tietojen Markdown-solut. | Ei |
| `translate_image_content` | Kääntää yhden kuvan tekstin ja palauttaa kuvan base64-muodossa. | Valinnainen, vain jos `output_path` on annettu |
| `start_markdown_agent_translation` | Valmistelee Markdown-lohkot isäntäagentin käännettäviksi ilman Co-op Translatorin LLM-tunnistetietoja. | Ei |
| `finish_markdown_agent_translation` | Muodostaa Markdownin uudelleen isäntäagentin kääntämistä lohkoista. | Ei |
| `start_notebook_agent_translation` | Valmistelee muistikirjan Markdown-solujen lohkot isäntäagentin käännettäviksi. | Ei |
| `finish_notebook_agent_translation` | Muodostaa muistikirjan JSON-tiedot uudelleen isäntäagentin kääntämistä lohkoista. | Ei |
| `rewrite_markdown_paths` | Muokkaa Markdown-rungon ja etumetadatan polkuja käännettyä kohdetta varten. | Ei |
| `rewrite_notebook_paths` | Muokkaa muistikirjan Markdown-solujen sisäisiä polkuja. | Ei |
| `run_translation` | Suorittaa projektitason käännöksen CLI:n tavoin. | Kyllä, kun `dry_run=false` ja `confirm_write=true` |
| `translate_project` | Yhteensopivuusalias kohteelle `run_translation`. | Kyllä, kun `dry_run=false` ja `confirm_write=true` |
| `run_review` | Suorittaa deterministiset tarkistukset. | Ei |
| `get_configuration_status` | Ilmoittaa määritetyt LLM- ja Vision-palveluntarjoajat paljastamatta salaisuuksia. | Ei |
| `list_supported_languages` | Luettelee tuetut kohdekielten koodit. | Ei |
| `get_api_overview` | Kuvailee käytettävissä olevat MCP-työnkulut ja työkalut. | Ei |

## Resurssit

| Resurssin URI | Käyttötarkoitus |
| --- | --- |
| `co-op://api` | JSON-yhteenveto työnkuluista ja työkaluista. |
| `co-op://supported-languages` | JSON-luettelo tuetuista kielikoodeista. |
| `co-op://configuration` | JSON-yhteenveto palveluntarjoajien saatavuudesta ilman salaisuuksia. |

## Kehotteet

| Kehote | Käyttötarkoitus |
| --- | --- |
| `translate_markdown_document_prompt` | Ohjaa MCP-asiakasohjelmaa sisällön kääntämisessä ja polkujen valinnaisessa muokkaamisessa. |
| `agent_assisted_markdown_translation_prompt` | Ohjaa MCP-asiakasohjelmaa Markdownin kääntämisessä isäntäagentilla ilman Co-op Translatorin LLM-palveluntarjoajan tunnistetietoja. |
| `translate_repository_prompt` | Ohjaa MCP-asiakasohjelmaa repositorion kääntämisessä niin, että ensin tehdään kuivaharjoitus. |

## Kopioi ja liitä -esimerkkejä

Käännä Markdown-sisältöä:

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

Muokkaa käännetyn Markdownin linkkejä:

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

Käännä Markdown isäntäagentin mallilla:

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

Kun isäntäagentti on kääntänyt kaikki palautetut lohkot, viimeistele työ koko `job` objektilla, jonka palautti `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

Esikatsele repositorion käännös:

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

## Vianmääritys

| Ongelma | Kokeile tätä |
| --- | --- |
| MCP-asiakasohjelma ei löydä kohdetta `co-op-translator-mcp`. | Käytä Python-suoritustiedoston absoluuttista polkua ja `["-m", "co_op_translator.mcp.server"]` lähdekoodin kopion kokoonpanoa. |
| Palvelin näkyy luettelossa, mutta kääntäminen epäonnistuu. | Kutsu `get_configuration_status` ja varmista, että LLM-palveluntarjoaja on käytettävissä. |
| Haluat kääntää Markdownia tai muistikirjaa ilman palveluntarjoajan tunnistetietoja. | Käytä työkalua `start_markdown_agent_translation` / `finish_markdown_agent_translation` tai vastaavia muistikirjatyökaluja, jotta isäntäagentti kääntää lohkot. |
| Kuvien kääntäminen epäonnistuu. | Tarkista valitun kuvapalveluntarjoajan tunnistetiedot ja kutsu `get_configuration_status`. |
| Repositorion käännös ei kirjoita tiedostoja. | Aseta `dry_run=false` ja `confirm_write=true` vasta käyttäjän nimenomaisen hyväksynnän jälkeen. |
| Asiakasohjelman kokoonpanon muutokset eivät näy. | Käynnistä MCP-asiakasohjelma uudelleen tai lataa se uudelleen. |

## Turvallisuushuomautukset

- Isäntäsovellus ohjaa MCP-työkalukutsuja mallin avulla, joten repositorion käännöksessä käytetään oletusarvoisesti kuivaharjoitustilaa.
- Koko tietovaraston käännös voi luoda, päivittää tai poistaa useita tiedostoja. Vaadi käyttäjän nimenomainen hyväksyntä ennen kuin asetat `confirm_write=true`.
- Määritysten tilatyökalu ei koskaan palauta API-avaimia, päätepisteitä tai muita salaisia arvoja.
- Kuvien käännös palauttaa base64-muotoista kuvadataa. Suuret kuvat voivat tuottaa suuria työkaluvastauksia.
- Agenttiavusteiset työkalut palauttavat lähdekatkelmia ja kehotteita MCP-isännälle. Käytä niitä vain sellaisen sisällön kanssa, jonka käyttäjä voi huoletta lähettää kyseisen isännän agenttimallille.
# Työnkulun komennot

Suorita komennot projektin Python-ympäristössä ja lähdehakemistosta,
ellei juurihakemistoa anneta erikseen. Korvaa esimerkkikielet
käyttäjän valitsemilla kielillä.

## Tietovaraston kääntäminen ja synkronointi

Markdownin ja muistikirjojen oletusarvoisessa `translations/<lang>/` asettelussa:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

Käytä vain `-md` kun muistikirjat eivät kuulu laajuuteen. Ilman sisältötyypin valitsinta
käännös sisältää kuvat ja edellyttää Vision-määrityksiä.
Tarkistuksen CLI tarkistaa Markdownin ja muistikirjat yhdessä; käytä `run_review` komentoa
nimenomaisten tyyppien kanssa, kun tarvitaan suppeampi tarkistus. Tarkistus palauttaa muun kuin nollan
paluuarvon tai nostaa `RuntimeError` Pythonin kautta, jos se löytää virheitä. Tarkastele
ilmoitettuja ongelmia, ennen kuin tulkitset tilanteen suoritusvirheeksi.

Toinen komento tekee kutsuja palveluntarjoajalle ja kirjoittaa tiedostoja. Tavallinen orkestrointi
voi myös päivittää README-kielitaulukoita, siirtää vanhoja kielikansioita ja
siivota orpoja käännöksiä. Tarkastele lopullista diffiä. `-y` poistaa vuorovaikutteiset
kehotteet; se ei laajenna käyttäjän valtuutusta.

Rakenteinen edistyminen käyttää `co-op.translation.event.v1`. Lue `type`, `stage_key`,
`language`, `current_path`, `completed`sekä `total` , jos ne ovat saatavilla. Määrät ovat
vaihekohtaisia. Tarkastele virheitä ja lopullista tarkistusta, älä vain viimeistä tapahtumaa.
`--dry-run` ei kirjoita tapahtumatiedostoa.

Mukautetuissa asetteluissa käytä julkista APIa. Tämä toimii ilman riippuvuutta uudemmista
CLI:n tuloshakemistovalitsimista:

```python
from co_op_translator.api import run_review, run_translation

settings = dict(
    language_codes="ko ja",
    root_dir="./docs",
    translations_dir="i18n",
    markdown=True,
)
run_translation(**settings, dry_run=True)
# After checking the preview, run these in the same environment:
run_translation(**settings, json_events_path="translation-events.ndjson")
run_translation(**settings, dry_run=True)
run_review(**settings)
```

Tarkista mukautetut asettelut huolellisesti: jos diagnostiikka tulkitsee luodut käännökset
lähdetiedostoiksi, tarkastele tiedostojen etsintää ja poissulkemisia ennen määrän tulkintaa.
Älä poista käännöksiä tai vaienna kokonaista varoitusluokkaa saadaksesi tarkistuksen läpi.

Olemassa olevaa MCP:tä varten kutsu `run_translation` samoilla asetuksilla ja
`dry_run=true`. Jo valtuutetun työn suorittamiseksi aseta `dry_run=false` ja
`confirm_write=true`. Tarkastele `ok`, `error`sekä `events`. Käytä `run_review`
sen jälkeen. Työkalujen nimissä voi olla isäntäkohtainen nimiavaruus.

## Markdown agentin avustamana

Julkinen Python-API ja MCP käyttävät samaa prepare/finish-sopimusta. Pythonilla
tallenna työ ja käännetyt osat UTF-8-JSONina lähdetiedostohaun ulkopuolelle, jos
erillisten komentojen on jaettava tila. Älä säilytä työn tilaa vain muistissa
komentotulkkiprosessien välillä.

```python
from co_op_translator.api import (
    start_markdown_agent_translation,
    finish_markdown_agent_translation,
)

job = start_markdown_agent_translation(
    document=source_text,
    language_code="ko",
    source_path="docs/guide.md",
)
# Read job["chunks"]. Translate each chunk["source"] using chunk["prompt"].
# Keep every placeholder exactly as returned. Use chunk["id"] as chunk_id.
translated_chunks = [
    {"chunk_id": chunk_id, "translated_text": translated_text}
    for chunk_id, translated_text in completed_translations
]
result = finish_markdown_agent_translation(job, translated_chunks)
# Inspect result["warnings"], then use result["content"].
```

`source_text` ja `completed_translations` yllä ovat isäntäagentin toimittamia lähdeteksti ja varsinaiset
käännökset. Ne eivät ole automaattinen palveluntarjoajan
silmukka. Jos kohde muuttaa suhteellisia polkuja, kutsu `rewrite_markdown_paths`
ennen tallennusta ja tarkista uudelleenkirjoitetut koodiesimerkit:

```python
from co_op_translator.api import rewrite_markdown_paths

content = rewrite_markdown_paths(
    result["content"],
    source_path="docs/guide.md",
    target_path="translations/ko/docs/guide.md",
    policy={
        "language_code": "ko",
        "root_dir": ".",
        "translations_dir": "translations",
        "translation_types": ["markdown"],
    },
)
```

MCP:tä käytettäessä lähetä koko alkuperäinen `job` ja käännetyt osat kohteeseen
`finish_markdown_agent_translation`, ja kirjoita sitten palautettu `content`.

## Agentin avustamat muistikirjat

Käytä `start_notebook_agent_translation(notebook, language_code, source_path)` ja
`finish_notebook_agent_translation(job, translated_chunks)` sen sijaan. Käännä
palautetut Markdown-solujen osat. Säilytä solujen tunnukset, koodi, tulosteet, suorituskerrat
ja muistikirjan metatiedot. Käytä `rewrite_notebook_paths` muutetuissa poluissa.
finish-tulos tallentaa JSON-merkkijonon kohteeseen `result["notebook"]`; Markdown
käyttää `result["content"]`. Tarkastele `result["warnings"]`, jäsennä muistikirjan
JSON ja vertaa muita kuin Markdown-soluja lähteeseen.

## Määritys ja ajantasainen viite

Käytä olemassa olevaa määritystä. Tietovaraston erät edellyttävät Azure OpenAI-, OpenAI- tai
Anthropic-tunnistetietoja; kuvien teksti edellyttää lisäksi Azure AI Visionia. Yllä kuvattu
isäntäagenttitila ei käytä näitä palveluntarjoajien tunnistetietoja.

- [Palveluntarjoajan määritys](https://azure.github.io/co-op-translator/configuration/)
- [Python-API](https://azure.github.io/co-op-translator/api/)
- [MCP:n määritys ja työkalut](https://azure.github.io/co-op-translator/mcp/)
- [CLI-viite](https://azure.github.io/co-op-translator/cli/)

Tutustu asennetun version ohjeeseen ja näihin viitteisiin, jos toiminta poikkeaa.
# CLI-viiteopas

Co-op Translator asentaa seuraavat komentorivin käynnistyspisteet:

- `translate`
- `evaluate`
- `migrate-links`
- `co-op-review`
- `co-op-translator-mcp`

Komennot `translate`, `evaluate`, `migrate-links`, ja `co-op-review` komennot ohjautuvat `co_op_translator.__main__`, joka valitsee komennon toteutuksen käynnistetyn komentosarjan nimen perusteella. MCP-palvelin käyttää suoraan komentoa `co_op_translator.mcp.server` suoraan.

Jos pohdit CLI:n, Python-rajapinnan ja MCP:n välillä, aloita kohdasta [Valitse työnkulkusi](workflows.md).

## Konsolituloste

Vuorovaikutteiset päätteet käyttävät Rich-muotoilua komennon otsakkeessa, edistymistiedoissa ja yhteenvedoissa. CI-ympäristössä ja ei-vuorovaikutteisessa tulosteessa siirrytään automaattisesti pelkkään tekstiin.

Aseta `CO_OP_TRANSLATOR_OUTPUT_STYLE=plain` pakottaaksesi pelkän tekstin tulostuksen tai `CO_OP_TRANSLATOR_OUTPUT_STYLE=rich` pakottaaksesi Rich-tulostuksen. Aseta `CO_OP_TRANSLATOR_NO_PROGRESS=1` säilyttääksesi yhteenvedot mutta piilottaaksesi reaaliaikaiset edistymispalkit.

Käytä asetusta `translate --json-events progress.ndjson` kun toinen järjestelmä tarvitsee
koneellisesti luettavaa edistymistietoa. CLI näyttää edelleen ihmisille tarkoitettua tulostetta, kun taas
NDJSON-tiedostoon tallentuvat versioidut `co-op.translation.event.v1` tapahtumat, joissa on
vakaita kenttiä, kuten `type`, `stage_key`, `completed`, `total`ja
`current_path`.

## CLI:n käytön aloitus

Aloita tästä, jos käytät Co-op Translatoria päätteestä:

1. Määritä LLM-palveluntarjoaja kohdassa [Määritys](configuration.md).
2. Valitse käännettävän sisällön tyyppi.
3. Suorita ensin rajattu komento, kuten pelkkien Markdown-tiedostojen käännös.
4. Käytä komentoa `--dry-run` ennen suuria muutoksia arkistoon.
5. Käytä komentoa `co-op-review` käännöksen jälkeen rakenteen ja ajantasaisuuden tarkistamiseen.

| Tavoite | Aloituskomento |
| --- | --- |
| Käännä Markdown-asiakirjoja | `translate -l "ko" -md` |
| Käännä muistikirjoja | `translate -l "ko" -nb` |
| Käännä kuvien tekstiä | `translate -l "ko" -img` |
| Esikatsele muutoksia kirjoittamatta tiedostoja | `translate -l "ko" -md --dry-run` |
| Tarkista olemassa olevat käännökset | `co-op-review -l "ko"` |
| Päivitä muistikirjojen ja Markdown-tiedostojen linkit | `migrate-links -l "ko" --dry-run` |
| Tarjoa työkaluja MCP-asiakasohjelmalle | Määritä [MCP-palvelin](mcp.md) sen sijaan, että suorittaisit CLI-komentoja suoraan. |

## translate

Käännä Markdown-tiedostot, muistikirjat ja kuvien teksti yhteen tai useampaan kohdekieleen.

```bash
translate -l "ko ja fr"
```

### Yleisiä esimerkkejä

Käännä vain Markdown-tiedostot:

```bash
translate -l "de" -md
```

Käännä vain muistikirjat:

```bash
translate -l "zh-CN" -nb
```

Kirjoita dokumentaation käännökset kohteeseen `docs/i18n/<lang>/`:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md
```

`--source` on aliaksena komennolle `--root-dir`ja `--output` on aliaksena komennolle
`--translations-dir`. Lähteen alla jo oleva tulostepolku, kuten
`--source docs --output docs/i18n`ratkaistaan oikein, ja se jätetään automaattisesti
pois lähteiden hausta. Sama polkumalli koskee kääntämistä,
tarkistusta ja linkkien siirtoa. Kuvien tulosteet säilyvät kohteessa
`<source>/translated_images/`. Ilman asetusta `--output`tekstin tuloste tallennetaan oletusarvoisesti kohteeseen
`<source>/translations/`.

Rajaa hakua ja anna projektin termistö UTF-8-kontekstitiedostosta:

```bash
translate --source docs --output docs/i18n -l "ko" -md \
  --include "guides/**/*.md" --exclude "archive/**" \
  --context-file translation-context.md --non-interactive
```

Konteksti lisätään Co-op Translatorin pakollisten Markdown-suojaussääntöjen jälkeen,
joten se ei voi poistaa koodin tai linkkien kohteiden säilytystä käytöstä.

Käännä Markdown-tiedostot ja kuvat:

```bash
translate -l "pt-BR" -md -img
```

Päivitä olemassa olevat käännökset poistamalla ne ja luomalla uudelleen:

```bash
translate -l "ko" -u
```

Suorita ilman vuorovaikutteisia kehotteita:

```bash
translate -l "ko ja" -md -y
```

Tallenna lokit:

```bash
translate -l "ko" -s
```

Kirjoita jäsenneltyjä edistymistapahtumia:

```bash
translate -l "ko ja" -md --json-events progress.ndjson
```

Luo suunnitelma ennen suurta ajoa:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md \
  --include "**/*.md" --dry-run --plan-json plan.json
```

Komennon `--dry-run`, `--plan-json` pyydetty tulostetiedosto on ainoa, joka
kirjoitetaan. Palveluntarjoajan tunnistetietoja ei tarvita.

### Tekstin rinnakkaisuus

Käytä asetusta `--concurrency` useiden tekstitiedostojen/kieliparien käsittelyyn samanaikaisesti:

```bash
translate -l "ko ja fr" -md -nb --concurrency 4
```

Oletusarvo on `1`, jolloin suoritus säilyy peräkkäisenä. Arvon on oltava positiivinen
kokonaisluku. Raja koskee kunkin tekstivaiheen uusia ja vanhentuneita Markdown- ja muistikirjakäännöksiä, muotoilun uudelleenyrityksiä,
sekä vain README-tiedostoa koskevia kieliä. `--fix`Tiedoston sisäisten osien ja muistikirjasolujen käsittelyjärjestys säilyy ennallaan.
Kuvien käännöksen rinnakkaisuuteen ei tule muutoksia.
—

Valitse arvo, joka sopii palveluntarjoajasi pyyntö- ja tokenkiintiöihin; pienennä sitä, jos
palveluntarjoaja rajoittaa pyyntöjä. Tämä asetus rajoittaa aktiivisten tiedosto-/kielitehtävien määrää,
ei pyyntöjä minuutissa. `--dry-run` on edelleen paikallinen arvio, eikä käynnistä
käännöstyöntekijöitä.

### Valinnat

| Valinta | Pakollinen | Kuvaus |
| --- | --- | --- |
| `-l`, `--language-codes` | Kyllä | Välilyönneillä erotetut kielikoodit, kuten `"es fr de"`tai `"all"`. |
| `-r`, `--root-dir`, `--source` | Ei | Lähdehakemisto. Oletusarvo on nykyinen hakemisto. |
| `--translations-dir`, `--output` | Ei | Markdown- ja muistikirjatulosteiden hakemisto. Suhteelliset polut ratkaistaan lähteen alla, elleivät ne jo sisällä lähde-etuliitettä; oletusarvo on `translations`. |
| `--include` | Ei | Sisällytä lähdepolut, jotka vastaavat tätä glob-kuviota. Toista useille kuvioille. |
| `--exclude` | Ei | Jätä pois lähdepolut, jotka vastaavat tätä glob-kuviota. Toista useille kuvioille. |
| `--context-file` | Ei | UTF-8-muotoinen termistö ja tyyliohjeet, joita sovelletaan pakollisten syntaksin säilytyssääntöjen jälkeen. |
| `--concurrency` | Ei | Tekstitiedostojen samanaikaisten/käännösten enimmäismäärä. Positiivinen kokonaisluku; oletusarvo on `1`. |
| `-u`, `--update` | Ei | Poista valittujen kielten olemassa olevat käännökset ja luo ne uudelleen. |
| `-img`, `--images` | Ei | Käännä vain kuvatiedostoja. |
| `-md`, `--markdown` | Ei | Käännä vain Markdown-tiedostoja. |
| `-nb`, `--notebook` | Ei | Käännä vain Jupyter-muistikirjatiedostoja. |
| `-d`, `--debug` | Ei | Ota käyttöön virheenkorjauslokitus konsolissa. |
| `-s`, `--save-logs` | Ei | Tallenna DEBUG-tason lokit kohteeseen `<root-dir>/logs/`. |
| `--json-events` | Ei | Kirjoita koneellisesti luettavat käännöksen edistymistapahtumat NDJSON-muodossa. |
| `--plan-json` | Ei | Kirjoita versioitu JSON-käännössuunnitelma. Tämä pysyy käytössä myös komennon `--dry-run`. |
| `-x`, `--fix` | Ei | Käännä uudelleen heikon luottamustason Markdown-tiedostot aiempien arviointitulosten perusteella. |
| `-c`, `--min-confidence` | Ei | Luottamuskynnys asetukselle `--fix`. Oletusarvo on `0.7`. |
| `--add-disclaimer`, `--no-disclaimer` | Ei | Lisää konekäännöstä koskevat vastuuvapauslausekkeet tai poista ne käytöstä. Oletusarvoisesti käytössä CLI:ssä. |
| `-f`, `--fast` | Ei | Vanhentunut nopea kuvatila. |
| `-y`, `--yes`, `--non-interactive` | Ei | Vahvista kehotteet automaattisesti; hyödyllinen CI- ja agenttiajoissa. |
| `--repo-url` | Ei | Arkiston URL-osoite, jota käytetään README-kielen taulukon sparse-checkout-ohjeessa. |
| `--migrate-language-folders` | Ei | Nimeä uudelleen vanhat alias-kansiot, kuten `cn` tai `tw`, vastaamaan kanonisia BCP 47 -kansioita. |
| `--dry-run` | Ei | Esikatsele kielikansioiden siirtoa ja käännösarvioita kirjoittamatta tiedostoja. |

Jos tyyppilippua ei anneta, komento `translate` käsittelee Markdown-tiedostot, muistikirjat ja kuvat. Kuvien käännöksissä käytetään oletusarvoisesti GPT-6.1 Terraa Azure OpenAIssa. [Määritä Terra tai valitse erillinen OCR](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

## evaluate

Arvioi yhdellä kielellä käännetyn Markdownin laatua.

!!! varoitus "Kokeellinen"
    `evaluate` on kokeellinen. Se voi käyttää sääntöpohjaisia ja LLM-pohjaisia laatutarkistuksia, kirjoittaa arviointitulokset käännöksen metatietoihin, ja sen pisteytysmalli sekä metatietojen käsittely voivat muuttua.

```bash
evaluate -l "ko"
```

### Yleisiä esimerkkejä

Käytä tiukempaa heikon luottamustason kynnystä:

```bash
evaluate -l "es" -c 0.8
```

Suorita vain sääntöpohjaiset tarkistukset:

```bash
evaluate -l "fr" -f
```

Suorita vain LLM-pohjaiset tarkistukset:

```bash
evaluate -l "ja" -D
```

### Valinnat

| Valinta | Pakollinen | Kuvaus |
| --- | --- | --- |
| `-l`, `--language-code` | Kyllä | Arvioitavan kielen koodi. Aliaskoodit normalisoidaan. |
| `-r`, `--root-dir` | Ei | Projektin juurihakemisto. Oletusarvo on nykyinen hakemisto. |
| `-c`, `--min-confidence` | Ei | Kynnys, jota käytetään heikon luottamustason käännösten luetteloinnissa. Oletusarvo on `0.7`. |
| `-d`, `--debug` | Ei | Ota käyttöön virheenkorjauslokitus. |
| `-s`, `--save-logs` | Ei | Tallenna DEBUG-tason lokit kohteeseen `<root-dir>/logs/`. |
| `-f`, `--fast` | Ei | Vain sääntöpohjainen arviointi. |
| `-D`, `--deep` | Ei | Vain LLM-pohjainen arviointi. |

Oletusarvoisesti komento `evaluate` käyttää sekä sääntöpohjaista että LLM-pohjaista arviointia. Tulokset kirjoitetaan käännöksen metatietoihin ja niistä tehdään yhteenveto konsolissa.

## co-op-review

Suorita deterministiset käännösten ylläpitotarkistukset ilman API-tunnistetietoja.

!!! huomautus "Beta"
    `co-op-review` on beetavaiheessa oleva deterministinen tarkistuskomento. Se ei kutsu mallipalveluntarjoajia eikä kirjoita tiedostoja, mutta sen tarkistukset ja ongelmien tulosteen skeema voivat muuttua.

```bash
co-op-review -l "ko"
```

### Yleisiä esimerkkejä

Tarkista korean- ja japaninkieliset käännökset nykyisestä hakemistosta:

```bash
co-op-review -l "ko ja"
```

Tarkista tietyn projektin juurihakemisto:

```bash
co-op-review -l "fr" -r ./my-course
```

Tarkista vain README tiedoston README-käännöksen jälkeen:

```bash
translate -l "ko" --readme-only -y
co-op-review -l "ko" --readme-only --format github
```

`--readme-only` ohittaa muut asiakirjat ja sisäkkäiset README-tiedostot. Komento epäonnistuu, jos juurihakemistosta
`README.md` puuttuu. Yhdessä asetuksen `--changed-from`kanssa se tarkistaa vain README-tiedoston
silloin, kun kyseinen lähdetiedosto on muuttunut. Vain README-tiedoston kääntäminen jättää lähteen README-tiedoston
ennalleen, myös mahdolliset jaetun osion merkit.

Tarkista vain lähdetiedostot, jotka ovat muuttuneet perusviitteeseen nähden:

```bash
co-op-review -l "ko" --changed-from origin/main
```

Tulosta GitHub-flavored Markdown -muotoinen tuloste CI-yhteenvetoja varten:

```bash
co-op-review -l "ko ja" --changed-from origin/main --format github
```

Tuota versioitu JSON-muotoinen varmennusraportti:

```bash
co-op-review --source docs --output docs/i18n -l "ko" --format json
```

### Valinnat

| Valinta | Pakollinen | Kuvaus |
| --- | --- | --- |
| `-l`, `--language-code` | Ei | Tarkistettava kielikoodi. Voidaan antaa useita kertoja tai välilyönneillä erotettuna arvona. Oletusarvoisesti tarkistetaan kaikki löydetyt käännöskielet. |
| `-r`, `--root-dir`, `--source` | Ei | Lähdehakemisto. Oletusarvo on nykyinen hakemisto. |
| `--translations-dir`, `--output` | Ei | Käännösten tulostehakemisto. Oletusarvo on `translations` lähdehakemiston alla. |
| `--include` | Ei | Sisällytä lähdepolut, jotka vastaavat tätä glob-kuviota. Toista useille kuvioille. |
| `--exclude` | Ei | Jätä pois lähdepolut, jotka vastaavat tätä glob-kuviota. Toista useille kuvioille. |
| `--changed-from` | Ei | Git-viite, jonka avulla tarkistus rajataan muuttuneisiin lähdetiedostoihin. |
| `--readme-only` | Ei | Tarkista vain juuren `README.md` käännös. |
| `--format` | Ei | Tulostemuoto: `text`, `github`, tai `json`. Oletusarvo on `text`. |

`co-op-review` tarkistaa puuttuvat tai vanhentuneet käännökset, Markdown- ja muistikirjarakenteen,
suojatut koodiliteraalit, paikalliset linkit, puuttuvat tai kahdentuneet proosajaksot
sekä epäilyttävän ennallaan pysyneen englanninkielisen proosan. Täydellisyyden ja kääntämättömän
proosan tarkistukset ovat deterministisiä heuristiikkoja; ne tunnistavat epäilyttävän tulosteen, mutta
eivät todista kielellistä laatua. Puuttuvat linkit ja epäilyttävä proosa ovat oletusarvoisesti varoituksia;
rakenne-, ajantasaisuus-, puuttuvan tekstijakson ja suojatun literaalin ongelmat
aiheuttavat komennon epäonnistumisen.

## co-op-translator-mcp

Suorita Co-op Translatorin MCP-palvelin agenteille, editoreille ja MCP-yhteensopiville asiakasohjelmille.

```bash
co-op-translator-mcp
```

Oletuskuljetus on `stdio`. Katso [MCP-palvelin](mcp.md) oppaasta asiakasohjelman määritykset, työkalut, resurssit ja turvallisuusohjeet.

### Valinnat

| Valinta | Pakollinen | Kuvaus |
| --- | --- | --- |
| `--transport` | Ei | MCP-siirtoyhteys: `stdio`, `streamable-http`, tai `sse`. Oletusarvo on `stdio`. |

## migrate-links

Käsittele käännetyt Markdown-tiedostot uudelleen ja päivitä muistikirjojen linkit niin, että ne osoittavat käännettyihin muistikirjoihin, jos sellaisia on saatavilla.

```bash
migrate-links -l "ko ja"
```

### Yleisiä esimerkkejä

Esikatsele linkkipäivityksiä:

```bash
migrate-links -l "ko" --dry-run
```

Käsittele kaikki tuetut kielet ilman vahvistusta:

```bash
migrate-links -l "all" -y
```

Kirjoita linkit uudelleen vain, jos käännettyjä muistikirjoja on olemassa:

```bash
migrate-links -l "ko" --no-fallback-to-original
```

### Valitsimet

| Valitsin | Pakollinen | Kuvaus |
| --- | --- | --- |
| `-l`, `--language-codes` | Kyllä | Välilyönneillä erotetut kielikoodit tai `"all"`. |
| `-r`, `--root-dir`, `--source` | Ei | Lähdejuuri. Oletusarvo on nykyinen hakemisto. |
| `--translations-dir`, `--output` | Ei | Käännösten tuloshakemisto. Oletusarvo on `translations` lähdehakemiston alla. |
| `--include` | Ei | Sisällytä lähdepolut, jotka vastaavat tätä glob-kuviota. Toista useille kuvioille. |
| `--exclude` | Ei | Jätä pois lähdepolut, jotka vastaavat tätä glob-kuviota. Toista useille kuvioille. |
| `--image-dir` | Ei | Käännettyjen kuvien hakemisto suhteessa juureen. Oletusarvo on `translated_images`. |
| `--dry-run` | Ei | Näytä muutettavat tiedostot tekemättä päivityksiä. |
| `--fallback-to-original`, `--no-fallback-to-original` | Ei | Käytä alkuperäisiä muistikirjalinkkejä, jos käännettyjä muistikirjoja ei löydy. Käytössä oletusarvoisesti. |
| `-d`, `--debug` | Ei | Ota virheenkorjauslokitus käyttöön. |
| `-s`, `--save-logs` | Ei | Tallenna DEBUG-tason lokit hakemistoon `<root-dir>/logs/`. |
| `-y`, `--yes`, `--non-interactive` | Ei | Vahvista kehotteet automaattisesti, kun kaikkia kieliä käsitellään. |

## Koneellisesti luettavat skeemat

Kaikkien skeemojen nimet ovat versioituja. Versioon voidaan lisätä kenttiä
, ja kuluttajien tulee ohittaa kentät, joita ne eivät tunnista.

- `co-op.translation.plan.v1` sisältää `source`, `output`, `include`,
  `exclude`, `languages`, `new_files`, `outdated_files`, `current_files`,
  `estimated_words`, `estimated_tokens`, ja `api_required`. Kukin tiedostokohde
  sisältää `file` ja `language`. Usean juuren API-suunnitelmat käärivät yksittäiset suunnitelmat rakenteeseen
  `plans`.
- `co-op.translation.event.v1` on yksi JSON-objekti kullakin NDJSON-rivillä. Jokainen tapahtuma
  sisältää `schema`, `type`, `run_id`, ja `timestamp`. Riippuen `type`, se
  voi sisältää `file`, `language`, `block`, `attempt`, vaiheen edistymisen, tokenien
  ja sanamääräarviot tai lopulliset `translated` ja `failed` määrät. Tapahtumat eivät koskaan
  sisällä tunnistetietoja, palveluntarjoajan salaisuuksia, kehotteita tai käännetyn asiakirjan
  sisältöä.
- `co-op.translation.verification.v1` sisältää ratkaistun juuren, lähdetiedostot,
  kielet, tilan, ongelmien määrät, vahvistuksen totuusarvot ja ongelmatietueet.
  Vahvistuksen totuusarvot kattavat lähteen ajantasaisuuden, Markdown-rakenteen,
  täydellisyyden heuristiikat, suojatut literaalit ja linkit.

## Palautuskoodit

Automaatioon tarkoitetut komennot käyttävät seuraavia prosessin palautuskoodeja:

| Koodi | Merkitys |
| ---: | --- |
| `0` | Onnistui. |
| `1` | Validointihavainnot, mukaan lukien epäonnistunut vahvistusraportti. |
| `2` | Osittainen käännösvirhe sen jälkeen, kun muut tiedostot on käsitelty. |
| `3` | Virheellinen määritys tai polku, tai vaadittu palveluntarjoajan määritys puuttuu. |
| `4` | Vakava suorituksen aikainen virhe. |

Onnistuneet, muuttumattomat tiedostot ohitetaan niiden lähdehajautusarvojen avulla, joten
keskeytynyt suoritus jatkuu tiedostokohtaisesti. Epäonnistuneet tiedostot yritetään uudelleen
seuraavalla suorituskerralla. Lohkokohtaisen jatkamistilan tallennus ei ole tällä hetkellä käytettävissä.

Markdown-käännös suojaa aidatut, sisennetyt ja tekstinsisäiset koodiosuudet ennen mallikutsuja. Se suojaa myös HTTP
-(S) -URL-osoitteet, GitHubin fragmenttikohteet, Markdownin
linkkien ja kuvien kohdeosoitteet sekä `href`/`src` HTML-attribuutit. Ihmisluettavat
nimikkeet ja proosa voidaan edelleen kääntää. Säilytä ympäristömuuttujien
nimet, komennot, polut, tuotenimet ja ohjelmointitunnisteet koodiosuuksissa
tai lisää nimenomaiset säilytyssäännöt komennolla `--context-file`.

## Ympäristö

Kun komento vaatii palveluntarjoajan tunnistetietoja, määritä jokin näistä palveluntarjoajaryhmistä. `translate --dry-run` ja `co-op-review` eivät vaadi palveluntarjoajan tunnistetietoja:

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

Kuvissa käytetään oletusarvoisesti palvelua [GPT-6.1 Terra Azure OpenAIssa](azure-ai-setup.md#translate-images-with-azure-openai). Jos haluat käyttää erillistä OCR:ää, määritä Document Intelligence Read seuraavasti.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

## Tulosteen rakenne

Tekstikäännökset kirjoitetaan hakemistoon:

```text
translations/<language-code>/<original-path>
```

Käännetyt kuvat kirjoitetaan hakemistoon:

```text
translated_images/<language-code>/<original-path>
```

Esimerkiksi käännettäessä `README.md` ja `docs/setup.md` koreaksi tuloksena on:

```text
translations/ko/README.md
translations/ko/docs/setup.md
```

## CLI-komentojen kopioi ja liitä -esimerkit

Käännä Markdown kolmelle kielelle:

```bash
translate -l "ko ja fr" -md
```

Käännä vain muistikirjat:

```bash
translate -l "zh-CN" -nb
```

Käännä vain kuvat:

```bash
translate -l "pt-BR" -img
```

Esikatsele Markdown-käännös kirjoittamatta tiedostoja:

```bash
translate -l "de es" -md --dry-run
```

Korjaa heikon luottamuksen Markdown-käännökset:

```bash
evaluate -l "ko" -c 0.8
translate -l "ko" --fix -c 0.8 -md
```

Suorita CI-ystävällinen Markdown-käännös:

```bash
translate -l "ko ja" -md -y -s
```

Tarkastele käännettyä tulostetta:

```bash
co-op-review -l "ko ja"
```

Esikatsele linkkien siirtoa:

```bash
migrate-links -l "ko" --dry-run
```
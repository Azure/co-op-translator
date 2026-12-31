# Vianmääritys

Käytä tätä sivua, kun käännösajo onnistuu odottamatta, epäonnistuu määrityksen aikana tai tuottaa tarkistettavaa tulostetta.

## Aloita tästä

1. Suorita ensin kohdennettu komento, kuten `translate -l "ko" -md`.
2. Lisää `-d` konsolin virheenjäljityslokeja varten.
3. Lisää `-s` tallentaaksesi virheenjäljityslokit hakemistoon `<root-dir>/logs/`.
4. Suorita `co-op-review` käännöksen jälkeen tarkistaaksesi ajantasaisuuden, rakenteen ja paikalliset linkit.

```bash
translate -l "ko" -md -d -s
co-op-review -l "ko"
```

## Määritysvirheet

### Kielimallin tarjoajaa ei ole määritetty

Virhe:

```text
No language model configuration found.
```

Korjaus:

- Määritä Azure OpenAI, OpenAI tai Anthropic.
- Varmista, että muuttujat ovat sen ympäristön käytettävissä, jossa komento suoritetaan.
- Paikallista käyttöä varten lisää ne tiedostoon `.env` projektin juuressa.

Katso [Määritys](configuration.md).

### Kuvien analysointipalvelun käytöstäpoistovaroitus

Varoitus tarkoittaa, että kuvien kääntämisessä käytetään Azure Vision Image Analysis 4.0:aa. Microsoft poistaa sen käytöstä 25. syyskuuta 2028. Olemassa olevia kutsuja voi käyttää käytöstäpoistoon asti. [Valitse korvaava palvelu](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) paikallisessa ympäristössäsi ja CI-työnkuluissasi.

### Kuvapalvelun tunnistetiedot puuttuvat

- Aseta Document Intelligence Read -palvelua varten `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`, `AZURE_AI_SERVICE_API_KEY` ja `AZURE_AI_SERVICE_ENDPOINT`.
- Tarkista oletusarvoisen GPT-6.1 Terra -palveluntarjoajan osalta Azure OpenAI -tunnistetiedot ja käyttöönotto. Jos käyttöönotto puuttuu, varmista `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` määritetyssä resurssissa.
- Jos haluat kääntää vain tekstiä, käytä `-md`, `-nb` tai molempia.

### Virheellinen avain tai päätepiste

Oireita voivat olla `401`, peitetyt käyttöoikeusvirheet tai päätepisteen käyttövirheet.

Korjaus:

- Varmista, että avain kuuluu samaan Azure-resurssiin kuin päätepiste.
- Varmista, että resurssi tukee valittua kuvapalvelua, kun käytät asetusta `-img`.
- Varmista, että Azure OpenAI -käyttöönoton nimi ja API-versio vastaavat käyttöönottoasi.
- Suorita komento virheenjäljityslokeilla: `translate -l "ko" -md -d -s`.

## Yhtään tiedostoa ei käännetty

Yleisiä syitä:

- Valitut valitsimet eivät vastaa tiedostojasi.
- Käännetyt tiedostot ovat jo olemassa.
- Lähdetiedostot ovat ohitettavissa hakemistoissa.
- Komento suoritetaan väärästä projektin juurihakemistosta.

Tarkistukset:

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -nb --dry-run
translate -l "ko" -img --dry-run
```

Käytä asetusta `--root-dir` kun komento suoritetaan projektin juurihakemiston ulkopuolelta.

## Odottamaton linkkien toiminta

Linkkien uudelleenkirjoitus riippuu valituista sisältötyypeistä:

- `-nb` mukana: muistikirjalinkit voivat osoittaa käännettyihin muistikirjoihin.
- `-nb` ei mukana: muistikirjalinkit voivat jäädä osoittamaan lähdemuistikirjoihin.
- `-img` mukana: kuvalinkit voivat osoittaa käännettyihin kuviin.
- `-img` ei mukana: kuvalinkit voivat jäädä osoittamaan lähdekuviin.

Suorita koko sisällön käännös, kun kaikkien sisäisten linkkien tulee ensisijaisesti osoittaa käännettyihin tulosteisiin:

```bash
translate -l "ko" -md -nb -img
```

Tarkista linkit käännöksen jälkeen:

```bash
co-op-review -l "ko"
```

## Markdownin renderöintiongelmat

Jos käännetty Markdown renderöityy virheellisesti:

- Tarkista, että etuosa alkaa ja päättyy merkillä `---`.
- Tarkista, että koodilohkojen aitausmerkkien määrät ovat samat lähde- ja käännetyissä tiedostoissa.
- Suorita `co-op-review` tavallisten rakenneongelmien havaitsemiseksi.
- Käännä kyseinen tiedosto uudelleen, jos tuloste on vioittunut.

```bash
co-op-review -l "ko" --format github
```

## GitHub Action suoritettiin, mutta pull requestia ei luotu

Jos `peter-evans/create-pull-request` ilmoittaa, ettei haara ole base-haaraa edellä, työnkulku ei löytänyt tiedostoja commitoitavaksi.

Todennäköisiä syitä:

- Käännösajo ei tuottanut muutoksia.
- `.gitignore` ohittaa `translations/`, `translated_images/`tai käännetyt muistikirjat.
- `add-paths` ei vastaa luotuja tuloshakemistoja.
- Käännösvaihe päättyi ennenaikaisesti.

Korjaukset:

1. Varmista, että luodut tiedostot ovat hakemistossa `translations/` tai `translated_images/`.
2. Varmista, ettei `.gitignore` ohita luotuja tulosteita.
3. Käytä vastaavia asetuksia `add-paths`:

   ```yaml
   with:
     add-paths: |
       translations/
       translated_images/
   ```

4. Lisää väliaikaisesti virheenjäljitysvalitsimia käännöskomennolle:

   ```bash
   translate -l "ko" -md -d -s
   ```

5. Varmista, että työnkulun käyttöoikeuksiin kuuluvat:

   ```yaml
   permissions:
     contents: write
     pull-requests: write
   ```

## Käännöksen laatu

Konekäännökset saattavat vaatia ihmisen tarkistusta. Käytä asetusta `evaluate` vain, jos haluat kokeellisen laadun pisteytyksen ja työnkulkuja, jotka korjaavat heikkolaatuisia tuloksia.

!!! varoitus "Kokeellinen"
    `evaluate` voi käyttää sääntöpohjaisia ja kielimallipohjaisia tarkistuksia, ja sen pisteytysmalli sekä metatietojen käsittely voivat muuttua. Älä sisällytä sitä pakollisiin CI-tarkistuksiin, ellei työnkulkusi ole valmis muutoksiin.

Käytä deterministisiin CI-tarkistuksiin sen sijaan asetusta `co-op-review` .
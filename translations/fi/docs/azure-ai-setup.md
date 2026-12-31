# Azure AI:n määritys

Tämän oppaan avulla voit määrittää Azure OpenAI -palvelun tekstin ja kuvien kääntämiseen tai lisätä erillisen OCR-palvelun.

## Siirtyminen Azure Vision Image Analysisista

!!! warning "Azure Vision Image Analysis 4.0 poistuu käytöstä 25. syyskuuta 2028"
    Microsoft on [poistanut Image Analysis 4.0:n käytöstä](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis). Pyynnöt epäonnistuvat käytöstäpoiston jälkeen. Voit säilyttää tämän palveluntarjoajan tilapäisesti määrittämällä nimenomaisesti `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` ja säilyttämällä Azure AI Service -tunnistetiedot.

Versiosta 0.25.0 alkaen määrittämätön tai tyhjä palveluntarjoaja valitsee **Azure OpenAI -palvelun GPT-6.1 Terran**. Tämä lähettää koko kuvan määrittämääsi Azure OpenAI -resurssiin, vaikka erilliset OCR-avaimet olisivat käytössä. Tarkista tietojenkäsittelyvaatimukset ja käyttöönotto ennen päivittämistä. Tämä vaikuttaa `translate -img`ajoihin, joissa sisältötyyppilippuja ei ole määritetty, sekä kuvia kääntäviin API-työnkulkuihin. Vain tekstiä sisältävät ajot eivät muutu.

Valitse jokin seuraavista projektisi `.env` tiedostossa tai käännösvaiheen `env` GitHub Actionsissa.

| Palveluntarjoaja | Aseta `CO_OP_TRANSLATOR_VISION_PROVIDER` arvoksi | Tarkistettavaa |
| --- | --- | --- |
| [Azure OpenAI -palvelun GPT-6.1 Terra](#translate-images-with-azure-openai) | `azure_openai` (oletus) | Määritä Terra-käyttöönotto. Erillistä OCR-avainta tai päätepistettä ei tarvita. |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | Säilytä tekstimallisi. Varmista, että `AZURE_AI_SERVICE_ENDPOINT` taustalla oleva resurssi tukee Read-toimintoa ja että avain kuuluu kyseiseen resurssiin. |


Microsoftin [OCR-siirtymisoppaassa](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) mainitaan Document Intelligence vaihtoehtona. Testaa uutta palveluntarjoajaa uudella kuvalla ennen koko työnkulun vaihtamista. Aiemmat käännökset voidaan käyttää uudelleen välimuistista.

## Edellytykset

- Azure-tilaus.
- Käyttöoikeus Azure AI -resurssien ja mallien käyttöönottojen luomiseen tai käyttöön.
- Valitsemasi palveluntarjoajan edellyttämien Azure-resurssien käyttöoikeus.

## Azure AI -projektin luominen

1. Avaa [Azure AI Foundry](https://ai.azure.com).
2. Luo projekti tai valitse projekti.
3. Luo projektille AI-keskus tai valitse sellainen.
4. Avaa projektin yleiskatsaus luomisen jälkeen.

## Azure OpenAI -mallin käyttöönotto

1. Avaa projektissa **Mallit + päätepisteet**.
2. Valitse **Ota malli käyttöön**.
3. Valitse `gpt-6.1-terra` oletusarvoista kuv työnkulkua varten tai haluamasi tekstimalli.
4. Ota malli käyttöön.
5. Kirjaa muistiin päätepiste, käyttöönoton nimi, mallin nimi, API-avain ja API-versio.

!!! note
    Azure OpenAI -palvelun API-versio on eri asia kuin Azure AI Foundryssa näkyvä malliversio. Valitse käyttöönottoasi tukeva API-versio.

## Kuvien kääntäminen Azure OpenAIlla

Kun `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`, kuvissa käytetään chat-käyttöönottoasi. Jos käytössä on jokin muu tekstimalli, kuvissa käytetään oletusarvoisesti käyttöönottoa, jonka nimi on `gpt-6.1-terra` samassa Azure-resurssissa. Voit ohittaa kumman tahansa nimen asettamalla `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` . Numeroiduissa tunnistetietojoukoissa käytä vastaavaa päätettä, kuten `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`. Tämä asetus ei koskaan muuta tekstin kääntämistä. Co-op Translator ei luo käyttöönottoja eikä vaihda palveluntarjoajia automaattisesti.

Käytä käyttöönottoa, joka tukee kuvasisältöä, JSON-objektivastauksia ja vähäistä päättelytehoa Azure OpenAI v1 Chat Completions -päätepisteessä. Seuraavassa esimerkissä käytetään GPT-6.1 Terraa. Korvaa käyttöönoton nimi Foundryssa valitsemallasi nimellä.

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Suorita `translate -l ko -img --root-dir ./sample-images --concurrency 1` pienelle kansiolle, jossa on uusia kuvia. Aiemmat käännökset tallennetaan välimuistiin lähteen mukaan, joten pelkkä palveluntarjoajan vaihtaminen ei päivitä niitä.

- Tässä tilassa koko ensimmäinen ruutu lähetetään määrittämääsi Azure OpenAI -käyttöönottoon. Voit ohittaa erillisen OCR-määrityksen ja jättää pois `AZURE_AI_SERVICE_*`. Säilytä API-versio Azure OpenAI -vakiomääritystä ja kuntotarkistusta varten.
- Käynnistystarkistusten, myös pienen kuvatestin, jälkeen yksi pyyntö kuvaa ja kohdekieltä kohti palauttaa lähdetekstin, käännöksen ja suorakulmiot. Numeroituun tunnistetietojoukkoon siirtyminen voi lisätä pyyntöjä. Kunkin käyttöönoton on tuettava samoja ominaisuuksia.
- Hahmontaja jättää muuttumattoman tekstin paikoilleen. Puuttuvat, virheelliset tai litistyneet suorakulmiot ja puutteelliset vastaukset aiheuttavat kuvan käsittelyn epäonnistumisen ennen tallennusta. Nimenomaisesti määritetty tyhjä luettelo säilyttää alkuperäisen.
- Tarkista tulokset ennen julkaisemista. Pienet tekstit, käännetty teksti, rivittyneet virkkeet ja lähellä olevat kuvakkeet voivat sijoittua väärin, vaikka sanat olisivat oikein.

## Erillisen kuvien OCR:n määrittäminen

Kuvien kääntämisessä teksti ja pikselimonikulmiot poimitaan, teksti käännetään ja käännetyt rivit hahmonnetaan takaisin lähdekuvaan. Koko kuvaa ei luoda uudelleen.

Jos haluat käyttää erillistä OCR:ää, valitse **Document Intelligence Read** ja API-versioksi `2024-11-30`. Käytä Document Intelligence -resurssia tai Foundry-/Azure AI Services -resurssia, joka tukee tätä APIa. Valitse se asetuksella `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`. OCR-tunnistetiedoissa käytetään samoja `AZURE_AI_SERVICE_*` alla olevia muuttujia, myös numeroituja varatunnistetietojoukkoja.

Lähteen PNG-, JPEG- ja WebP-kuvat muunnetaan OCR:ää varten PNG-muotoon muuttamatta hahmontajan pikseliruudukkoa. Nykyisen hahmontajan tapaan animoidusta kuvasta käännetään vain ensimmäinen ruutu.

Document Intelligencen valitseminen tarkistaa yhteyden suoraan Read-palveluun.

Etsi Azure AI -projektistasi Azure AI Services -avain ja päätepiste.

![Azure AI -palvelun tietojen etsiminen](../../../docs/assets/find-azure-ai-info.png)

Kirjaa muistiin:

- Azure AI Service -päätepiste
- Azure AI Service -API-avain

## Ympäristömuuttujat

Lisää tunnistetiedot `.env` tiedostoon tai CI-salaisuuksiin.

```bash
# Separate OCR with Document Intelligence Read
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"

# Example text provider for translating extracted lines
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Tekstimalli on edelleen määritettävissä: Terra on esimerkki, ei kiinteä vaatimus. Jos haluat käyttää Lunaa, aseta malli- ja käyttöönottomuuttujat käytettävissä olevaan Luna-käyttöönottoosi. Valitun käyttöönoton on tuettava jäsenneltyä käännöstulostetta ja säilytettävä yksi tuloste kutakin OCR-riviä kohti.

Voit myös jättää `azure_openai` valituksi ja määrittää samat `AZURE_AI_SERVICE_*` tunnistetiedot varatunnistetiedoiksi. Jos Azure OpenAI palauttaa virheellisen tai katkenneen kuvavastauksen, Co-op Translator yrittää uudelleen vain kyseisen kuvan ja kielen kohdalla Document Intelligence Readillä ja kääntää poimitut rivit pienissä erissä. Jos OCR-tunnistetietoja ei ole, alkuperäinen vastausvirhe ilmoitetaan.

Suorita ensin pieni, vain kuvia sisältävä käännös:

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

Epäonnistuneet kuvat ilmoitetaan epäonnistumisina, ja komentorivikäyttöliittymä palauttaa nollasta poikkeavan osittaisen epäonnistumisen poistumiskoodin. Niitä ei korvata alkuperäisen näköisillä kopioilla, jotka vaikuttaisivat onnistuneilta, ja ne yritetään uudelleen seuraavalla suorituskerralla. Onnistuneissa kuvissa, joista ei tunnisteta tekstiä, voidaan silti säilyttää alkuperäinen. Ennen onnistumistilan nimenomaista tallentamista luodut kuvien metatiedot käsitellään kerran uudelleen, koska vanhemmat metatiedot voivat kuvata epäonnistunutta varatoimintoa, jossa käytettiin alkuperäistä kuvaa.

Co-op Translator tukee myös valinnaisia varatunnistetietojoukkoja. Kopioi täydellinen palveluntarjoajan tunnistetietojoukko päätteellä, kuten `_1` tai `_2`; varatunnistetietojoukon kaikissa muuttujissa on käytettävä samaa päätettä.

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## Seuraavat vaiheet

- Palaa kohtaan [Määritys](configuration.md) paikallisten tai CI-ympäristömuuttujien määrittämiseksi.
- Katso [CLI-viite](cli.md) käännöskomentojen käyttöohjeet.
- Käytä [GitHub Actionsia](github-actions.md) käännösten pull requestien automatisointiin.
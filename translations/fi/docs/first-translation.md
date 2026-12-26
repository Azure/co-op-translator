# Käännä, muokkaa ja tarkista pieni projekti

Aloita kahdesta lyhyestä Markdown-tiedostosta ja yhdestä kohdekielestä. Näet, mihin käännökset kirjoitetaan, mitä tapahtuu lähdetiedoston muuttuessa ja miten tulos tarkistetaan.

## Kirjatut tulokset

Esimerkki suoritettiin 19. syyskuuta 2026 Co-op Translatorin versiolla 0.21.0 ja Azure OpenAIlla (`gpt-5-mini`). Muuttamattomia CLI-komentoja kutsuttiin Clickin `CliRunner` avulla käyttäen rakennettua wheel-pakettia ja olemassa olevia Python-riippuvuuksia.

| Vaihe | Tulos |
| --- | --- |
| Esikatselu | Poistumiskoodi 0; mallikäännöstä ei pyydetty |
| Alkukäännös | Poistumiskoodi 0; 27,36 sekuntia |
| Alkutarkistus | Poistumiskoodi 0 |
| Muokkaa README-tiedostoa ja tarkista | Poistumiskoodi 1; vanhentunut käännös havaittiin |
| Päivitä käännös | Poistumiskoodi 0; 22,17 sekuntia |
| Tarkistus päivityksen jälkeen | Poistumiskoodi 0; ei virheitä eikä varoituksia |
| Muuttumaton opas | Tavut ennen README-päivitystä ja sen jälkeen olivat identtiset |
| Suorita uudelleen | Kaikkien käännöstiedostojen tiivisteet olivat identtiset; poistumiskoodi 0 |

Nämä ovat yksittäisten suorituskertojen mittauksia, eivät suorituskykytakuita. Asennusaika ei sisälly lukuihin; palveluntarjoajan laskutusta ei mitattu. Muuttumattomalla suorituskerralla voidaan silti tehdä palveluntarjoajan toimintatarkistus.

Tutustu [alkukäännökseen](../../../docs/assets/demo/before.txt), [päivitettyyn käännökseen](../../../docs/assets/demo/after.txt), [käännösten koko diffiin](../../../docs/assets/demo/update.diff), [vanhentuneen käännöksen tarkistukseen](../../../docs/assets/demo/review-stale.txt), [lopputarkistukseen](../../../docs/assets/demo/review-after.txt)sekä [suorituksen tietoihin](../../../docs/assets/demo/results.json). Koko tiedoston kääntäminen voi muuttaa myös muita sanamuotoja, kuten tallennettu diff osoittaa. Molemmissa tekstiaineistoissa säilyy luotu vastuuvapauslauseke.

Ihmisen tekemä tarkistus on silti tärkeä: tallennetussa päivityksessä käytetään muotoa `[사용 가이드](guide.md)을`; korealaisen partikkelin pitäisi olla `[사용 가이드](guide.md)를`. Tekstiaineistot säilyttävät tämän tulosteen sellaisenaan sen sijaan, että muokattu käännös esitettäisiin mallin tulosteena. Rakenteellinen tarkistus menee läpi tästä sanamuoto-ongelmasta huolimatta.

## 1. Valmistele pieni kansio

Käytä Python-versiota 3.11–3.14 ja [virtuaaliympäristön määritysohjeita](configuration.md#local-runtime-setup). Alla oleva versiorajaus toistaa tallennetun 0.21.0-esimerkin; se ei ole uudelle projektille suositeltu versio. Uutta asennusta varten noudata määritysopasta. [Agenttityönkulut](agents.md) edellyttävät versiota 0.22.0 tai uudempaa.

Asenna esimerkin toistamista varten siinä käytetty versio:

```bash
python -m pip install co-op-translator==0.21.0
mkdir translation-demo
cd translation-demo
git init
```

Lataa [README.txt](../../../docs/assets/demo/README.txt) ja [guide.txt](../../../docs/assets/demo/guide.txt) tähän kansioon ja tallenna ne nimillä `README.md` ja `guide.md`. Ne ovat pieniä kuvitteellisia projektidokumentteja; sovellusta ei tarvitse asentaa.

README sisältää koodilohkon ja linkin tiedostoon `guide.md`. Sen viimeinen virke kuuluu:

```text
Notes are saved locally.
```

Pidä tässä kansiossa vain nämä kaksi lähdeasiakirjaa. Suorita kaikki seuraavat komennot hakemistossa `translation-demo` ; ne toimivat Bashissa ja PowerShellissä.

## 2. Esikatsele ilman tunnistetietoja

```bash
translate -l "ko" -md --dry-run
```

Esikatselu arvioi käännöstyön määrän kutsumatta mallia tai kirjoittamatta käännöksiä. Tunnusmääräarviot eivät ole laskutusarvioita. Ensimmäisellä suorituskerralla molemmat Markdown-tiedostot pitäisi tunnistaa uudeksi työksi.

## 3. Valitse palveluntarjoaja ja käännä

Määritä yksi palveluntarjoaja käyttämällä [määritysopasta](configuration.md): Azure OpenAI, OpenAI tai Anthropic. OpenAI- ja Anthropic-tekstikäännökset eivät edellytä Azure-tiliä. Tässä esimerkissä ei tarvita kuvapalveluja.

Jos käytät paikallista `.env` tiedostoa, lisää `.env` tähän kansioon tiedoston `.gitignore`-kohtaan. Käännöskutsut käyttävät palveluntarjoajasi tiliä, ja niistä voi aiheutua kuluja.

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Avaa `translations/ko/README.md` ja `translations/ko/guide.md`. Tarkista koreankielinen sanamuoto, koodilohko ja käännetystä README-tiedostosta käännettyyn oppaaseen johtava linkki. Tulosteen sanamuoto vaihtelee mallin mukaan.

`co-op-review` tarkistaa ajantasaisuuden, rakenteen ja paikalliset linkit. Hyväksytty tulos ei takaa kielellistä oikeellisuutta. Selvitä ilmoitetut virheet ennen jatkamista.

Tallenna onnistunut lähtötilanne Gitillä (määritä ensin Git-käyttäjätietosi tarvittaessa):

```bash
git add README.md guide.md translations
git commit -m "Record initial Korean translation"
```

## 4. Muuta lähdetiedostoa

Muuta tiedostossa `README.md`, korvaa `Notes are saved locally.` seuraavalla:

```text
Notes are saved locally as Markdown files.
```

Jätä `guide.md` muuttumattomaksi. Suorita sitten:

```bash
co-op-review -l "ko"
translate -l "ko" -md --dry-run
```

Tarkistuksen pitäisi ilmoittaa README-käännös vanhentuneeksi ja päättyä epäonnistuneena. Tämä on odotettu välivaihe. Esikatselun pitäisi tunnistaa muutetun README-tiedoston työksi.

## 5. Päivitä ja tarkastele diffiä

```bash
translate -l "ko" -md
git diff -- README.md translations/ko/README.md
git diff -- translations/ko/guide.md
co-op-review -l "ko"
```

Tarkastele varsinaista diffiä: oletusarvoisesti CLI kääntää muuttuneen tiedoston uudelleen, joten malli voi muuttaa myös tiedoston muita sanamuotoja. Muuttumattomasta oppaasta ei pitäisi syntyä diffiä. Tarkistuksen ei pitäisi enää ilmoittaa README-tiedostoa vanhentuneeksi; selvitä muut mahdolliset havainnot sen sijaan, että sivuuttaisit ne.

Ihmisen tekemien Markdown-muutosten säilyttäminen lohkotasolla edellyttää valinnaista käännöstilan tarjoajaa [Python-rajapinnassa](api.md). Näissä CLI-komennoissa sitä ei ole otettu käyttöön.

## 6. Suorita uudelleen ilman muutoksia

Tee päivitetystä lähdetiedostosta ja käännöksestä commit:

```bash
git add README.md translations
git commit -m "Update Korean translation after source edit"
translate -l "ko" -md
git diff --exit-code -- translations
```

Kun käännökset ovat ajan tasalla eikä määrityksiä ole muutettu, kääntäjä ohittaa tiedostot. Viimeisen Git-komennon pitäisi tuottaa tyhjä diffi ja päättyä onnistuneesti.

## Seuraavat vaiheet

- [Käännä vain README-tiedosto ja avaa pull request](github-actions.md#your-first-readme-translation-pr).
- [Valitse CLI, Python-rajapinta tai MCP](workflows.md).
- [Ilmoita käännösongelmasta koodaamatta](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml).
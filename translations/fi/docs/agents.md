# Käytä Co-op Translatoria tekoälyagentin kanssa

Käännä repositorion dokumentaatio ja pidä se ajan tasalla lähteen muuttuessa.
Co-op Translator -taito antaa agentille ohjeet laajuuden tarkasteluun ja esikatseluun,
työn kääntämiseen ja tuloksen tarkistamiseen.

## Milloin sitä kannattaa käyttää

| Pyyntö | Käytetäänkö Co-op Translatoria? |
| --- | --- |
| Käännä linkitetyt Markdown-oppitunnit useille kielille | Kyllä: säilytä repositorion rakenne ja tarkista tuloste. |
| Päivitä olemassa olevat käännökset yhdistämisen jälkeen | Kyllä: etsi puuttuvat tai vanhentuneet tiedostot ja ohita muuttumattomat käännökset. |
| Käännä muistikirja säilyttäen koodisolut ja tulosteet | Kyllä: käytä agenttiavusteista sisältö-APIa tai määritettyä palveluntarjoajaa. |
| Tarkista käännösten ajantasaisuus ilman mallikutsuja | Kyllä: suorita deterministinen tarkistus. |
| Käännä yksi lyhyt lause keskustelussa | Yleensä työkalua ei tarvita. |
| Lokalisoi sovelluksen käyttöliittymän merkkijonot resurssipaketeissa | Käytä kyseiselle resurssimuodolle sopivaa työnkulkua. |

Asiakirjan koolle ei ole kiinteää kynnysarvoa. Hyödyllisiä merkkejä ovat useat
tiedostot tai kielet, käännöksen aikana säilytettävät linkit ja koodi sekä toistuvat
päivitykset. Pienikin repositorio voi hyötyä synkronoinnista.

## Asenna taito

Paketti sijaitsee kohteessa
[`plugins/co-op-translator`](https://github.com/Azure/co-op-translator/tree/main/plugins/co-op-translator).
Se sisältää siirrettävän liitännäisen manifestin ja yhden taidon. Se edellyttää agenttia, jolla on
pääsy paikallisiin tiedostoihin ja komentoihin. Se ei sisällä Pythonia, mallin tunnistetietoja eikä
MCP-palvelinta.

### Codex-liitännäinen

Rekisteröi sen markkinapaikka ja asenna liitännäinen kassauksesta, joka sisältää liitännäisen:

```bash
codex plugin marketplace add .
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Kun paketti on saatavilla ylävirran oletushaarassa, etäasennuksessa
voi käyttää seuraavaa:

```bash
codex plugin marketplace add Azure/co-op-translator --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
```

Harvat polut rajaavat kassauksen markkinapaikka- ja liitännäistiedostoihin. Lisää
`--ref <branch-or-tag>` testatessasi pakettia ennen kuin se päätyy oletus-
haaraan.

Avaa asennuksen jälkeen uusi agentti-istunto. Tuetuissa työpöytäasiakasohjelmissa
repositorion markkinapaikka näyttää liitännäisen myös liitännäisselaimessa.
Jos muutokset eivät näy, lataa asiakasohjelma uudelleen sen liitännäisohjeiden mukaisesti.

### Muut Agent Skills -taitoja tukevat asiakasohjelmat

Kopioi koko `plugins/co-op-translator/skills/co-op-translator` hakemisto
asiakasohjelmasi tukemaan taitojen sijaintiin. Säilytä `references/` tiedostoineen
`SKILL.md`. Noudata asiakasohjelman asennusohjeita; taidon sijoittaminen
jonnekin repositorioon ei takaa, että asiakasohjelma lataa sen.

Asiakasohjelmissa, jotka käyttävät MCP:tä, olemassa oleva [MCP-palvelin](mcp.md) tarjoaa samat
käännös-API:t. Määritä se erikseen, jos haluat työkalukutsuja
paikallisten Python-komentojen sijaan.

## Pyydä agenttia kääntämään

Ensimmäiseen käyttökertaan Codex-liitännäisen kanssa sopii suora pyyntö:

```text
Use $co-op-translator:co-op-translator to translate this repository's Markdown
docs into Korean and Japanese. Preview the work, run the translation, and check
the results.
```

Codex käyttää liitännäistaitojen nimessä etuliitettä `plugin-name:skill-name`. Jos kopioit
itsenäisen taidon, sen nimi on `co-op-translator`. Käytä nimeä, jonka
asiakasohjelmasi taitovalitsin näyttää.

Kokeile sitten pyyntöä ilman tuotteen nimeä:

```text
The English docs changed after the merge. Sync the existing Korean and Japanese
translations and show any remaining issues.
```

Taito tukee epäsuoraa käyttöönottoa. Sen valinta riippuu
isännästä, pyynnöstä ja muista käytettävissä olevista taidoista. Asennus tuo taidon
saataville, mutta se ei takaa, että taito valitaan jokaisessa käännöspyynnössä.

## Valitse mallikutsujen tekijä

| Tila | Mitä tapahtuu | Tunnistetiedot |
| --- | --- | --- |
| Repositorion eräajo | Co-op Translator etsii tiedostot, kutsuu palveluntarjoajaa, kirjoittaa käännökset ja ajantasaisuuden metatiedot. | [Azure OpenAI, OpenAI tai Anthropic](configuration.md) |
| Agenttiavusteinen sisältö | Isäntäagentti kääntää valmistellut Markdown- tai muistikirjalohkot; Co-op Translator kokoaa sisällön uudelleen. | Co-op Translatorille ei tarvita erillistä LLM-avainta |
| Tarkistus tai kuiva-ajo | Co-op Translator tarkistaa paikalliset tiedostot tai arvioi työn määrän. | Palveluntarjoajan tunnistetietoja ei tarvita |

Agenttitilaus ei tarjoa tunnistetietoja repositorion
eräajoihin. Agenttiavusteinen sisältö ei luo repositorion synkronoinnin metatietoja.
Agenttiavusteinen kääntäminen kuluttaa silti isäntäagentin mallikäyttökiintiötä.
Repositorion eräajot käyttävät määritetyn palveluntarjoajan laskutusta ja kiintiötä. Tarkistukset ja
kuiva-ajot eivät tee käännösmallikutsuja, mutta agentin pyytäminen suorittamaan ne
kuluttaa silti kyseisen agentin käyttökiintiötä.
Kuvien tekstin kääntämisessä käytetään [määritettyä kuvapalveluntarjoajaa](configuration.md#azure-ai-vision). Katso [API](api.md) ja [MCP-esimerkit](mcp.md) tarkkojen sopimusten osalta.

Tavallinen synkronointi kääntää vanhentuneet tiedostot uudelleen ja voi korvata hyväksytyn
ihmisen kirjoittaman sanamuodon. Tarkista muutokset. Integraatiot, jotka säilyttävät hyväksytyt muokkaukset, voivat
käyttää valinnaista [käännöstilan tarjoajaa](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Tee työnkulku näkyväksi repositoriossa, jossa sitä käytetään

Jos repositoriossasi käytetään jo Co-op Translatoria, lisää lyhyt ohje
agentin ohjeistukseen, jota asiakasohjelmasi todella lukee. Esimerkiksi:

```text
For repository documentation translation or synchronization, use the
co-op-translator skill when available. Keep our existing source root, language
selection, and output layout. Preview the work, run the authorized translation,
then review freshness and run our documentation checks.
```

Tämä on kyseisen repositorion reititysvihje. Se ei asenna pakettia eikä
rekisteröi taitoa yleisesti.

## Löytäminen ennen asennusta

Nämä ovat erillisiä vaiheita:

1. **Löydä projekti.** Haettava dokumentaatio, paketin metatiedot, linkit
   käyttäviin repositorioihin ja julkaistu hakemistolistaus antavat agenteille mahdollisuuksia
   löytää Co-op Translator.
2. **Asenna tai ota integraatio käyttöön.** Käyttäjä tai agentti lataa taidon
   tuetun asennustavan kautta.
3. **Valitse se tehtävää varten.** Isäntä näkee sen kuvauksen ja voi valita sen
   sopivaan pyyntöön.

Pelkkä README-muutos ei saa jokaista agenttia löytämään ja asentamaan työkalua. Repositorion
markkinapaikka on jakelukanava, ei julkinen hakemistolistaus.
Julkisen hakemiston julkaiseminen edellyttää erillistä ehdotusta ja tarkistusta. Katso
[liitännäisen ylläpito](agent-plugin-maintenance.md) paketointia ja validointia varten.
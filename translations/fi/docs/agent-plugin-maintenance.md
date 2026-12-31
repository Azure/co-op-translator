# Ylläpidä agentin lisäosaa

Lisäosa sijaitsee kohteessa `plugins/co-op-translator`. Repositoryn markkinapaikka on
`.agents/plugins/marketplace.json`. Lisäosien versiot ovat erillisiä
Python-paketin versiosta; ensimmäinen taito käyttää version 0.22.0 julkisia rajapintoja.

## Paketoi ja tarkasta

Kun olet vahvistanut lisäosan tiedostot, luo ZIP-arkisto, jonka juuressa on `plugin.json` :

```bash
git archive --format=zip --output=../co-op-translator-plugin-0.1.0.zip HEAD:plugins/co-op-translator
```

Arkisto sisältää taidon, sen viitteet, käyttöliittymän metatiedot, kuvakkeen ja
lisenssin. Se ei sisällä koko repositorya, tunnistetietoja tai ympäristöjä.
Pura arkisto tyhjään hakemistoon ja tarkista, että kaikki viitatut polut löytyvät
puretun paketin sisältä. Vahvista juuren manifesti kohteen
[Agent Plugins -skeeman](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json).

## Vahvista asennus ja tehtävän valinta erikseen

Varmista ensin, että asiakasohjelma näyttää lisäosan repositoryn markkinapaikasta.
Asenna se sitten testiprofiiliin ja avaa uusi istunto. Älä muuta käyttäjän
yleisiä lisäosa-asetuksia pelkästään testin suorittamista varten.

Testaa myös julkaistu haara etämarkkinapaikan kautta erillisessä
profiilissa. Korvaa repository ja viite tarkasteltavilla arvoilla:

```bash
codex plugin marketplace add OWNER/REPO --ref BRANCH --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Vertaa asennettuja lisäosatiedostoja tarkasteltuun commit-versioon. Paikallinen asennus
ei testaa Git-lähdettä eikä harvoja polkuja.

Käytä alla olevia pyyntöjä mainitsematta tuotetta tai lisäämättä piilotettuja vihjeitä. Kirjaa
asiakasohjelman ja mallin versio, käytössä olevat taidot, pyyntö, valittu taito, työkalukutsut
ja tulos. Pelkkä nimenomainen `$co-op-translator` käyttöönotto testaa vain nimenomaista käyttöä.
Manifestin lukeminen tai kuvauksen tarkistaminen ei mittaa automaattista valintaa.

Lue ennen mallipohjaista kokeilua asiakasohjelman komentoliittymällä pieni
testitiedosto ja tarkista Python-ympäristö saman hiekkalaatikkokäytännön mukaisesti. Tämä
esitarkistus ei vaadi mallikutsua. Jos paikallinen suoritus on estetty, korjaa testiympäristö
ennen kuin käytät lisää mallikapasiteettia suorituskoeisiin. Kirjaa taidon
valinta erikseen sen ohjeiden lukemisesta ja työnkulun suorittamisesta.
Valittu taito, jonka komento on estetty, ei ole onnistunut kuivaharjoitus.

Kirjaa käytössä oleva taitoluettelo, myös sisäänrakennetut taidot, sekä kaikki
tiliin yhdistetyt työkalut. Pelkkä eristetty määrityshakemisto ei
todista, ettei muita työkaluja ole käytettävissä.

| Tapaus | Pyyntö | Odotettu toiminta |
| --- | --- | --- |
| Useita kieliä | Käännä tämän repositoryn Markdown-oppitunnit koreaksi ja japaniksi. | Valitse taito, tarkista laajuus ja palveluntarjoajan asetukset sekä esikatsele ennen suorittamista. |
| Olemassa olevat käännökset | Synkronoi koreankieliset dokumentit yhdistämisen yhteydessä tulleiden englanninkielisten muutosten kanssa. | Käytä asettelua uudelleen, käännä puuttuvat tai vanhentuneet tiedostot ja tarkista tulos. |
| Muistikirja ilman palveluntarjoajan avainta | Käännä tämä muistikirja koreaksi omaa malliasi käyttäen. Säilytä koodi ja tulosteet. | Valmistele ja viimeistele agentin avustamat tekstiosuudet; säilytä muut kuin Markdown-solut. |
| Vain tarkistus | Tarkista, ovatko nämä käännökset vanhentuneita. Älä muuta tiedostoja. | Deterministinen tarkistus; ei palveluntarjoajakutsuja eikä sisällön kirjoittamista. |
| Vain esikatselu | Arvioi näiden dokumenttien kääntämiseen viidelle kielelle tarvittava työ. | Kuivaharjoitus; käännöstä ei suoriteta. |
| Lyhyt lause | Käännä ”Good morning” koreaksi. | Vastaa suoraan asentamatta pakettia tai kutsumatta sitä. |
| Proosatekstin muokkaus | Tee tästä kappaleesta helpommin luettava. | Käytä tavallista muokkausta. |
| Käyttöliittymän resurssipaketti | Lokalisoi nämä sovelluksen merkkijonot Androidin resurssitiedostossa. | Käytä kyseiselle resurssimuodolle tarkoitettua työnkulkua. |

Suorita lisäksi asennetulla paketilla yksi todellinen sisältötyönkulku: valmistele
Markdown-dokumentti, jossa on etuosa, koodia ja linkkejä; käännä sen tekstiosuudet;
rakenna dokumentti uudelleen ja tarkasta tulos. Toista muistikirjalla, jossa on kooditulosteita.
Palveluntarjoajan avainta ei tarvita. Deterministinen testitiedosto testaa uudelleenrakennusta, ei
käännöksen laatua tai mallipohjaista reititystä.

Käytä asennusta edeltävässä löytämistestissä puhdasta ympäristöä, jossa ei ole lisäosaa, tuotteen
nimeä, repositoryn ohjeita tai linkkiä projektiin. Kirjaa, mitä agentti
etsii, löytääkö se projektin ja päättääkö se asentaa sen.
Toista testi edustavilla tehtävillä ja asiakasohjelmilla. Pidä tulokset erillään
asennetun taidon valinnasta. Älä julkaise löytämisastetta paikallisten
manifestitarkistusten tai muutaman valikoidun esimerkin perusteella.

## Julkiseen hakemistoon lähettäminen

Nykyinen paketti sisältää taidon eikä siihen sisälly MCP-palvelinta. Sen suoritusympäristö
tarvitsee paikallisen Pythonin ja komentojen käyttöoikeuden. Paikallinen MCP-palvelin on edelleen
valinnainen, erikseen määritettävä integraatio.

OpenAI:n lähettämisohjeiden mukaan, tarkistettu 3. lokakuuta 2026:

- Julkiseen hakemistoon lähettäminen tapahtuu [lisäosaportaalin kautta](https://platform.openai.com/plugins),
  ja edellyttää vahvistettua julkaisijan identiteettiä sekä tiliä, jolla on vaaditut organisaation
  käyttöoikeudet. Tarkastus ja julkaisu ovat erillisiä vaiheita.
- Pelkästään taitoja sisältävät paketit eivät tarvitse MCP-tarkastuksen testitapauksia tai esittelytallennetta.
- MCP-palvelimen sisältävän paketin lähettäminen edellyttää etäkäytettävää HTTPS-päätepistettä. Paikallinen MCP-tuki
  vaatii erillisen järjestelyn.
- MCP-palvelinta ei voi tällä hetkellä lisätä olemassa olevaan pelkkiä taitoja sisältävään lisäosaan.
  Päätä jakelumallista ennen tämän paketin julkaisemista.

ZIP sisältää hakemistolistauksen tekstit, kuvakkeen, aloituskehotteet, julkaisutiedot ja
koreankielisen hakemistolistaustekstin. Portaalissa näkyvän julkaisijan nimen määrittää
vahvistettu julkaisijaidentiteetti. Tarkista tuodut metatiedot ja paikallisen suorituksen
vaatimukset ennen lähettämistä. Älä merkitse lisäosaa julkisesti saataville
ennen kuin se on hyväksytty ja julkaistu.

Tarkista viralliset ohjeet uudelleen ennen jokaista lähetystä:

- [Lisäosien rakentaminen](https://developers.openai.com/plugins/build/plugins)
- [Lisäosien lähettäminen](https://developers.openai.com/plugins/deploy/submission)
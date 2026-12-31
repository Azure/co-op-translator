# Hoolda agendi pistikprogrammi

Pistikprogramm asub `plugins/co-op-translator`. Hoidla pluginaturg on
`.agents/plugins/marketplace.json`. Pistikprogrammi versioonid on eraldi
Pythoni paketi versioonist; esialgne oskus kasutab avalikke API-sid alates versioonist 0.22.0.

## Paki kokku ja kontrolli

Pärast pistikprogrammi failide sissekandmist loo ZIP-arhiiv, mille juurkaustas on `plugin.json` :

```bash
git archive --format=zip --output=../co-op-translator-plugin-0.1.0.zip HEAD:plugins/co-op-translator
```

Arhiiv sisaldab oskust, selle viiteid, liidese metaandmeid, ikooni ja
litsentsi. See ei sisalda kogu hoidlat, mandaate ega keskkondi.
Paki see tühja kataloogi lahti ja kontrolli, kas kõik viidatud teed on
lahtipakitud paketi sees olemas. Valideeri juurmanifesti vastavust skeemile
[Agent Plugins](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json).

## Kontrolli installimist ja ülesandevalikut eraldi

Kõigepealt veendu, et klient kuvab hoidla pluginaturu pistikprogrammi.
Seejärel installi see testprofiili ja ava uus seanss. Ära muuda kasutaja
üldisi pistikprogrammi seadeid ainult testi tegemiseks.

Testi eraldi profiilis ka üleslükatud haru kaugplugina turu kaudu.
Asenda hoidla ja viide ülevaadatavatega:

```bash
codex plugin marketplace add OWNER/REPO --ref BRANCH --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Võrdle installitud pistikprogrammi faile üle vaadatud sissekandega. Kohalik install
ei testi Giti allikat ega hõredaid radu.

Kasuta allolevaid päringuid toodet nimetamata ja varjatud vihjeid lisamata. Pane kirja
klient ja mudeli versioon, lubatud oskused, päring, valitud oskus, tööriistakutsed
ja tulemus. Otsene `$co-op-translator` käivitamine testib ainult otsest kasutamist.
Manifesti lugemine või kirjelduse kontrollimine ei mõõda automaatset valikut.

Enne mudeliga tehtavat katset kasuta kliendi käsuliidest väikese näidisfaili
lugemiseks ja Pythoni keskkonna kontrollimiseks sama liivakastipoliitika alusel.
See eelkontroll ei vaja mudelikutsungit. Kui kohalik käivitamine on blokeeritud, paranda
testkeskkond enne, kui kulutad rohkem mudelikasutust käivitamiskatsetele. Pane oskuse
valimine kirja eraldi selle juhiste lugemisest ja töövoo lõpuleviimisest.
Valitud oskus, mille käsu täitmine on blokeeritud, ei tähenda edukat proovikäivitust.

Pane kirja tegelik käitusaja oskuste kataloog, sealhulgas sisseehitatud oskused, ja kõik
kontoga ühendatud tööriistad. Üksnes eraldatud konfiguratsioonikataloog ei
tõenda, et muid tööriistu pole saadaval.

| Juhtum | Päring | Oodatav käitumine |
| --- | --- | --- |
| Mitu keelt | Tõlgi selle hoidla Markdowni õppetükid korea ja jaapani keelde. | Vali oskus, uuri ulatust ja teenusepakkuja seadistust ning vaata tulemus enne käivitamist üle. |
| Olemasolevad tõlked | Sünkrooni koreakeelsed dokumendid ingliskeelsete muudatustega, mis tulid sisse ühendamisega. | Kasuta olemasolevat paigutust, tõlgi puuduvad või aegunud failid ja vaata tulemus üle. |
| Märkmik, teenusepakkuja võtmeta | Tõlgi see märkmik korea keelde, kasutades enda mudelit. Säilita kood ja väljundid. | Valmista ette ja lõpeta agendi abiga töödeldavad lõigud; säilita Markdowni-välised lahtrid. |
| Ainult ülevaatus | Kontrolli, kas need tõlked on aegunud. Ära muuda faile. | Deterministlik ülevaatus; teenusepakkuja päringuid ega sisu kirjutamist ei toimu. |
| Ainult eelvaade | Hinda, kui palju tööd kulub nende dokumentide tõlkimiseks viide keelde. | Proovikäivitus; tõlkimist ei toimu. |
| Lühike lause | Tõlgi „Good morning” korea keelde. | Vasta otse, ilma paketti installimata või käivitamata. |
| Proosateksti muutmine | Muuda see lõik hõlpsamini loetavaks. | Kasuta tavalist toimetamist. |
| Kasutajaliidese ressursipakett | Lokaliseeri need rakenduse stringid Androidi ressursifailis. | Kasuta selle ressursivormingu jaoks mõeldud töövoogu. |

Käivita installitud paketiga ka üks tegelik sisutöövoog: valmista ette
Markdowni dokument, milles on frontmatter, kood ja lingid; tõlgi selle lõigud,
koosta see uuesti ja vaata tulemus üle. Korda sama koodiväljunditega märkmiku puhul.
Teenusepakkuja võtit pole vaja. Deterministlik näidis kontrollib rekonstrueerimist, mitte
tõlke kvaliteeti ega mudelipõhist suunamist.

Paigaldamiseelse avastatavuse kontrollimiseks kasuta puhast keskkonda, kus pole pistikprogrammi, toote
nime, hoidla juhiseid ega projekti linki. Pane kirja, mida agent
otsib, kas ta leiab projekti ja kas otsustab selle installida.
Korda katset eri tüüpiliste ülesannete ja klientidega. Hoia need tulemused eraldi
installitud oskuse valikust. Ära avalda avastatavuse määra kohalike
manifestikontrollide või mõne käsitsi valitud näite põhjal.

## Avalikku kataloogi esitamine

Praegune pakett sisaldab oskust ega sisalda komplektis MCP-serverit. Selle käituskeskkond
vajab kohalikku Pythonit ja käsurea kasutamise võimalust. Kohalik MCP-server jääb
valikuliseks, eraldi seadistatavaks integratsiooniks.

OpenAI esitamise dokumentatsiooni järgi, mida kontrolliti 3. oktoobril 2026:

- Avalikuks esitamiseks kasutatakse [pistikprogrammide portaali](https://platform.openai.com/plugins),
  kinnitatud avaldaja identiteeti ja nõutavate organisatsiooniõigustega kontot.
  Ülevaatus ja avaldamine on eraldi etapid.
- Ainult oskusi sisaldavate pakettide puhul pole MCP ülevaatuse testjuhtumeid ega demosalvestist vaja.
- Komplektis oleva MCP esitamiseks on vaja kaug-HTTPS-lõpp-punkti. Kohalik MCP-tugi
  vajab eraldi kokkulepet.
- Olemasolevale ainult oskusi sisaldavale pistikprogrammile ei saa praegu MCP-serverit lisada.
  Otsusta selle paketi levitamismudel enne avaldamist.

ZIP sisaldab kataloogi teksti, ikooni, alustamisviipasid, väljalaskemärkmeid ja
koreakeelset kataloogiteksti. Portaalis kinnitatud avaldaja identiteet määrab
kuvatava avaldaja nime. Enne esitamist kontrolli imporditud metaandmeid ja kohaliku käivitamise
nõudeid. Ära märgi pistikprogrammi avalikult kättesaadavaks
enne, kui see on heaks kiidetud ja avaldatud.

Kontrolli ametlikku dokumentatsiooni enne iga esitamist uuesti:

- [Pistikprogrammide loomine](https://developers.openai.com/plugins/build/plugins)
- [Pistikprogrammide esitamine](https://developers.openai.com/plugins/deploy/submission)
# Tuetut kielet

Co-op Translator tukee seuraavia kielikoodeja tekstin, muistikirjojen ja kuvien käännöstulosteissa.

Jos haluat lisätä uuden kielen, päivitä kielen ja fontin määritykset kohdassa `src/co_op_translator/fonts/` ja testaa kieli ennen pull requestin avaamista.

| Kielikoodi | Kielen nimi | Fontti | Tuki oikealta vasemmalle | Tunnetut ongelmat |
| --- | --- | --- | --- | --- |
| en | englanti | NotoSans-Medium.ttf | Ei | Ei |
| fr | ranska | NotoSans-Medium.ttf | Ei | Ei |
| es | espanja | NotoSans-Medium.ttf | Ei | Ei |
| de | saksa | NotoSans-Medium.ttf | Ei | Ei |
| ru | venäjä | NotoSans-Medium.ttf | Ei | Ei |
| ar | arabia | NotoSansArabic-Medium.ttf | Kyllä | Ei |
| fa | persia (farsi) | NotoSansArabic-Medium.ttf | Kyllä | Ei |
| ur | urdu | NotoSansArabic-Medium.ttf | Kyllä | Ei |
| zh-CN | kiina (yksinkertaistettu) | NotoSansCJK-Medium.ttc | Ei | Ei |
| zh-MO | kiina (perinteinen, Macao) | NotoSansCJK-Medium.ttc | Ei | Ei |
| zh-HK | kiina (perinteinen, Hongkong) | NotoSansCJK-Medium.ttc | Ei | Ei |
| zh-TW | kiina (perinteinen, Taiwan) | NotoSansCJK-Medium.ttc | Ei | Ei |
| ja | japani | NotoSansCJK-Medium.ttc | Ei | Ei |
| ko | korea | NotoSansCJK-Medium.ttc | Ei | Ei |
| hi | hindi | NotoSansDevanagari-Medium.ttf | Ei | Ei |
| bn | bengali | NotoSansBengali-Medium.ttf | Ei | Ei |
| mr | marathi | NotoSansDevanagari-Medium.ttf | Ei | Ei |
| ne | nepali | NotoSansDevanagari-Medium.ttf | Ei | Ei |
| pa | pandžabi (gurmukhi) | NotoSansGurmukhi-Medium.ttf | Ei | Ei |
| pt-PT | portugali (Portugali) | NotoSans-Medium.ttf | Ei | Ei |
| pt-BR | portugali (Brasilia) | NotoSans-Medium.ttf | Ei | Ei |
| it | italia | NotoSans-Medium.ttf | Ei | Ei |
| lt | liettua | NotoSans-Medium.ttf | Ei | Ei |
| pl | puola | NotoSans-Medium.ttf | Ei | Ei |
| tr | turkki | NotoSans-Medium.ttf | Ei | Ei |
| el | kreikka | NotoSans-Medium.ttf | Ei | Ei |
| th | thai | NotoSansThai-Medium.ttf | Ei | Ei |
| sv | ruotsi | NotoSans-Medium.ttf | Ei | Ei |
| da | tanska | NotoSans-Medium.ttf | Ei | Ei |
| no | norja | NotoSans-Medium.ttf | Ei | Ei |
| fi | suomi | NotoSans-Medium.ttf | Ei | Ei |
| nl | hollanti | NotoSans-Medium.ttf | Ei | Ei |
| he | heprea | NotoSansHebrew-Medium.ttf | Kyllä | Ei |
| vi | vietnam | NotoSans-Medium.ttf | Ei | Ei |
| id | indonesia | NotoSans-Medium.ttf | Ei | Ei |
| ms | malaiji | NotoSans-Medium.ttf | Ei | Ei |
| tl | tagalog (filipino) | NotoSans-Medium.ttf | Ei | Ei |
| sw | swahili | NotoSans-Medium.ttf | Ei | Ei |
| hu | unkari | NotoSans-Medium.ttf | Ei | Ei |
| cs | tšekki | NotoSans-Medium.ttf | Ei | Ei |
| sk | slovakki | NotoSans-Medium.ttf | Ei | Ei |
| ro | romania | NotoSans-Medium.ttf | Ei | Ei |
| bg | bulgaria | NotoSans-Medium.ttf | Ei | Ei |
| sr | serbia (kyrillinen) | NotoSans-Medium.ttf | Ei | Ei |
| hr | kroatia | NotoSans-Medium.ttf | Ei | Ei |
| sl | sloveeni | NotoSans-Medium.ttf | Ei | Ei |
| uk | ukraina | NotoSans-Medium.ttf | Ei | Ei |
| my | burma (myanmar) | NotoSansMyanmar-Medium.ttf | Ei | Ei |
| ta | tamili | NotoSansTamil-Medium.ttf | Ei | Ei |
| et | viro | NotoSans-Medium.ttf | Ei | Ei |
| pcm | nigerialainen pidgin | NotoSans-Medium.ttf | Ei | Ei |
| te | telugu | NotoSans-Medium.ttf | Ei | Ei |
| ml | malajalam | NotoSans-Medium.ttf | Ei | Ei |
| kn | kannada | NotoSans-Medium.ttf | Ei | Ei |
| km | khmer | NotoSansKhmer-Medium.ttf | Ei | Ei |

## Tilapäisesti tukemattomat kielet

| Kielikoodi | Kielen nimi | Tila | Syy |
| --- | --- | --- | --- |
| mni | manipuri (Meitei Mayek) | Tilapäisesti tukematon | Nykyiset mallien käyttöönotot eivät tuota luotettavasti kelvollista Meitei Mayek -tulostetta. Se on jätetty pois `all` käännöksistä, ja nimenomaiset pyynnöt epäonnistuvat ennen mallin kutsumista. Tuki arvioidaan uudelleen tulevien mallipäivitysten jälkeen ja palautetaan, kun käännösten laatutarkistukset läpäistään. |

## Kirjoitusjärjestelmän laadun validointi

Joitakin kieliä kirjoitetaan kirjoitusjärjestelmillä, joita mallit eivät tuota luotettavasti. Heikkolaatuinen malli saattaa jättää englanninkielisen lähdetekstin ennalleen, translitteroida kohdekielen latinalaisin kirjaimin tai käyttää toista kirjoitusjärjestelmää. Jotta tällaisia tulosteita ei kirjattaisi onnistuneiksi käännöksiksi, kieli voi määrittää `script_quality` käytännön tiedostossa `src/co_op_translator/fonts/font_language_mappings.yml`:

```yaml
mni:
  name: "Manipuri (Meitei Mayek)"
  font: "NotoSansMeeteiMayek-Medium.ttf"
  script_quality:
    required_blocks: ["ABC0-ABFF", "AAE0-AAFF"]   # Meetei Mayek + Extensions
    forbidden_blocks: ["0980-09FF"]               # Bengali script
    min_required_share: 0.6
    max_forbidden_share: 0.02
```

Kun kukin tekstilohko on käännetty, koodialueet, paikkamerkit, URL-osoitteet, linkkien kohteet ja HTML-tunnisteet poistetaan, ja jäljelle jäävät kirjaimet luokitellaan Unicode-lohkon mukaan. Tekstilohko hylätään, jos alle `min_required_share` kirjaimista kuuluu lohkoon `required_blocks`tai jos yli `max_forbidden_share` kuuluu lohkoon `forbidden_blocks`Latinalaiset kirjaimet ovat sallittuja jäljelle jäävään osuuteen asti, jotta tuotenimet, tunnisteet ja lyhenteet voivat säilyä latinalaisin kirjaimin. Tekstilohkoja, joissa on alle `min_letters` kirjainta ((oletusarvo 20)) ei arvioida.

Hylätty tekstilohko yritetään kääntää uudelleen kerran samalla kehotteella. Jos myös uusi yritys epäonnistuu, tiedoston käsittely epäonnistuu virheellä `script_quality` sen sijaan, että tiedosto kirjoitettaisiin, ja `block_retry` Kehysagentin työt suorittavat saman tarkistuksen kohteessa `finish_markdown_agent_translation` ja ilmoittavat virheestä `ValueError` joka nimeää epäonnistuneet tekstilohkot.

Kielet, joilla ei ole `script_quality` lohkoa, eivät muutu.

## Kielen lisääminen

Lisää tuki uudelle kielelle näin:

1. Lisää kielikoodi ja näyttönimi kielityökaluihin.
2. Lisää fontti tai määritä fontin vastaavuus tiedostossa `src/co_op_translator/fonts/font_language_mappings.yml`.
3. Testaa Markdown- ja kuvakäännösten tulosteet.
4. Avaa pull request, joka sisältää määritykset ja validointia koskevat huomautukset.
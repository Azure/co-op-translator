# Co-op Translator

Pidä GitHubin monikielinen dokumentaatio ajan tasalla lähdesisällön muuttuessa.

Co-op Translator tunnistaa lähdesisällön muutokset, päivittää vanhentuneet käännökset ja säilyttää Markdown-tiedostojen, Jupyter-muistikirjojen ja kuvien linkit ja rakenteen.

**Tekoälyagentin käyttäminen?** Asenna [Co-op Translator -taito](./docs/agents.md) kääntääksesi repositorion dokumentaatiota, synkronoidaksesi muuttuneet tiedostot ja tarkistaaksesi tulokset. Käytä sitä, kun useat kielet, linkitetyt dokumentit tai toistuvat päivitykset edellyttävät toistettavaa työnkulkua.

Käännä Markdown-tiedostoja ja muistikirjoja palveluilla **Azure OpenAI, OpenAI tai Anthropic**. Kuvien käännöksessä käytetään oletuksena palvelua **GPT-6.1 Terra Azure OpenAI -palvelussa**. Se lukee ja kääntää tekstin yhdellä pyynnöllä, minkä jälkeen olemassa oleva renderöijä sijoittaa sen alkuperäiseen kuvaan. [Määritä Terra tai valitse Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Kun Document Intelligence -tunnistetiedot on määritetty, virheellinen Azure OpenAI -kuvavastaus yritetään uudelleen kyseiselle kuvalle ja kielelle erillisillä OCR- ja tekstinkäännösvaiheilla.

> [!WARNING]
> **Päivitys versiosta 0.24.x** — Kun kuvapalveluntarjoajaa ei ole valittu, kuvien käsittely lähettää nyt koko kuvan Azure OpenAI -palveluun. Määritä Terra-käyttöönotto ennen päivittämistä tai aseta `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` käyttöön erillinen OCR. Voit tilapäisesti käyttää aiempaa palveluntarjoajaa asettamalla `azure_computer_vision` nimenomaisesti. Microsoft [poistaa Image Analysis 4.0:n käytöstä 25. syyskuuta 2028](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). Vain tekstiä käsitteleviin ajoihin tämä ei vaikuta.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Python-paketti](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![Kontti: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![Lisenssi: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![Latauksia kuukaudessa](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[Aloita](#get-started)** · **[Tutustu oikeisiin repositorioihin](#see-co-op-translator-in-real-repositories)** · **[Lue dokumentaatio](https://azure.github.io/co-op-translator/)**

## Katso tulos ja kokeile sitten itse

Katso, miten Co-op Translatoria käytetään repositoriossa **AI Agents for Beginners**: sama README-osio englanniksi ja koreaksi.

| Englanti | Korea |
| --- | --- |
| [![Englanninkielinen README: Aloittaminen](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![Koreankielinen README: Aloittaminen](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[Englanninkielinen lähde](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [Koreankielinen käännös](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[Kokeile pientä käännösesimerkkiä](./docs/first-translation.md)**: esikatsele kahta Markdown-tiedostoa ilman tunnistetietoja, käännä ne, muokkaa lähdettä ja tarkastele käännöksen eroja ja tarkistustuloksia.

CLI päivittää muuttuneet tiedostot ja ohittaa käännökset, joita ei ole muutettu.

**Käännösten muokkaaminen käsin?** Kun lähde muuttuu, CLI:n ja Actionsin oletustyönkulut kääntävät koko kyseisen tiedoston uudelleen ja saattavat korvata sanamuotosi. Tarkista jokainen päivitys ennen yhdistämistä. Hyväksyttyjen ihmisen tekemien muokkausten säilyttäminen Markdown-lohkotasolla edellyttää valinnaista [Python API -käännöstilan tarjoajaa](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Python-integraatioissa voi valita erillisen [Azure-käyttöönoton Markdown-palautusta varten](./docs/api.md#configure-markdown-recovery-models).

## Miksi Co-op Translator?

Käännös ei ole valmis, kun malli palauttaa tekstin. Repositorioiden laajuisen dokumentaation on pysyttävä täydellisenä, navigoitavana ja synkronoituna jokaisen lähdemuutoksen jälkeen.

| Ongelma | Näin Co-op Translator auttaa |
| --- | --- |
| Lähdesisältö muuttuu jatkuvasti | Lähdesisällön tiivisteet ja kielikohtaiset metatiedot tunnistavat vanhentuneet tiedostot ja ohittavat muuttumattomat käännökset. |
| Pitkät dokumentit eivät mahdu luotettavasti yhteen mallin vastaukseen | Markdown jaetaan hallittavankokoisiin osiin, ja epäonnistuneita osioita yritetään uudelleen ja ositetaan tarvittaessa uudestaan. |
| Mallit voivat muuttaa Markdownin rakennetta tai linkkien kohteita | Rakennetarkistukset ja jäsentimeen perustuva suojaus säilyttävät Markdown-URL-osoitteet, koodin ja rakenteen. |
| Linkkien on seurattava käännetyn repositorion hakemistorakennetta | Markdown-tiedostojen, muistikirjojen, kuvien ja README-tiedostojen suhteelliset linkit kirjoitetaan uudelleen käännettyä repositoriopuuta varten `translations/<lang>/...`. |
| Repositoriossa on muutakin kuin proosaa | Yksi työnkulku voi käsitellä Markdown-tiedostoja, Jupyter-muistikirjoja ja kuvatekstejä sekä tehdä repositoriotason tarkistuksen. |

## Tutustu Co-op Translatoriin oikeissa repositorioissa

Co-op Translatoria on käytetty Microsoftin avoimen lähdekoodin oppimisrepoissa, joissa yhdistyvät oppitunnit, koodiesimerkit, linkit, muistikirjat ja tukimateriaalit.

| Repositorio | Käännökset |
| --- | --- |
| [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | [Selaa käännöksiä](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | [Selaa käännöksiä](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) | [Selaa käännöksiä](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Tutustu muihin Microsoftin monikielisiin oppimisrepoihin</summary>

- [LangChain4j for Beginners](https://github.com/microsoft/LangChain4j-for-Beginners)
- [AZD for Beginners](https://github.com/microsoft/AZD-for-beginners)
- [Edge AI for Beginners](https://github.com/microsoft/edgeai-for-beginners)
- [Building AI Agents from Zero to Production](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [MCP Server and PostgreSQL Sample - Retail Sales Analysis](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [Generative AI for Beginners using .NET](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [Generative AI for Beginners using Java](https://github.com/microsoft/generative-ai-for-beginners-java)
- [ML for Beginners](https://aka.ms/ml-beginners)
- [Data Science for Beginners](https://aka.ms/datascience-beginners)
- [AI for Beginners](https://aka.ms/ai-beginners)
- [Cybersecurity for Beginners](https://github.com/microsoft/Security-101)
- [Web Dev for Beginners](https://aka.ms/webdev-beginners)
- [IoT for Beginners](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## Aloita

Asenna Co-op Translator ja esikatsele työn tulos määrittämättä palveluntarjoajien tunnistetietoja:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

Määritä [Azure OpenAI-, OpenAI- tai Anthropic-tunnistetiedot](./docs/configuration.md)ja suorita sitten käännös ja deterministinen tarkistus:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Aloita ensimmäinen ajo [valitsemalla työnkulku](./docs/workflows.md). Vertailussa ovat paikallinen kääntäminen, Python-automaatio, GitHub Actions, kontit sekä agentti- ja editori-integraatiot.

Jos dokumentaatiosivustossa on mukautettu käännöskansio, käytä toimintoa
`translate -r docs --translations-dir i18n -l "ko" -md` kirjoittaaksesi kohteeseen
`docs/i18n/ko/`. Katso [CLI-ohjeesta](./docs/cli.md#common-examples) polkusäännöt.

Jos käsittelet suurempia tekstieriä, käytä toimintoa `translate -l "ko ja" -md --concurrency 4` käsittelemään kerralla enintään neljän tiedoston/kielikäännökset. Oletusarvo on yksi. Katso [tekstin rinnakkaisuudesta](./docs/cli.md#text-concurrency) sen soveltamisala ja käyttö.

Haluatko ensin käännöksen sisältävän pull requestin? Seuraa ohjetta [Ensimmäisen README-käännöksen pull request](./docs/github-actions.md#your-first-readme-translation-pr): valitse yksi kieli, esikatsele työ ja luo sitten README-käännös tarkistettavaksi ennen yhdistämistä. Kuvapalvelua ei tarvitse määrittää.

## Näin se toimii

1. **Suunnittele:** skannaamalla repositorio, yhdenmukaistamalla kielikoodit ja tunnistamalla uusi tai vanhentunut lähdesisältö.
2. **Käännä:** käsittelemällä Markdownin, muistikirjojen solut ja kuvatekstit määritettyjen palveluntarjoajien avulla. MCP-isäntäagentit voivat kääntää Markdown- ja muistikirjaosia.
3. **Säilytä rakenne:** suojaamalla koodi ja URL-osoitteiden kohteet ja kirjoittamalla sitten suhteelliset polut uudelleen käännettyä repositoriopuuta varten.
4. **Seuraa ja tarkista:** tallentamalla kielikohtaiset metatiedot, jotta myöhemmillä ajoilla voidaan ohittaa muuttumattomat tiedostot ja ilmoittaa puuttuvista, vanhentuneista tai rakenteeltaan puutteellisista käännöksistä.

Käännetty sisältö pysyy repositoriossa, jossa sitä voidaan tarkistaa, versioida ja päivittää lähteen mukana.

Lähdetiedostot ja muistikirjojen solut käyttävät nyt SHA-256-tiivisteitä. Päivityksen jälkeen vanhemmat MD5-metatiedot merkitsevät käännökset vanhentuneiksi kerran. Esikatsele vaikutuksen alaiset tiedostot komennolla `translate -l "ko" -md --dry-run` ennen maksullisen käännöserän suorittamista.

Kielikohtaiset metatiedot seuraavat käännösten ajantasaisuutta; lue lisää aiheesta [käännösten hallinta versioituina ohjelmistotuotoksina](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## Valitse käyttöliittymä

| Käyttöliittymä | Sopii parhaiten | Opas |
| --- | --- | --- |
| CLI | Paikalliseen repositoriotyöhön ja skripteihin | [CLI-ohje](./docs/cli.md) |
| Python API | Sovelluksiin ja mukautettuun automaatioon | [Python API](./docs/api.md) |
| MCP-palvelin | Agentti- ja editorityönkulkuihin, mukaan lukien Markdown- ja muistikirjaosien kääntäminen isäntäagentilla | [MCP-palvelin](./docs/mcp.md) |
| GitHub Actions | Repositorion kääntämiseen CI:ssä | [GitHub Actions](./docs/github-actions.md) |
| Kontti | Eristettyihin tai toistettaviin CLI-ajoihin | [Pika-ajo](#container) |

### Kontti

Kontin pika-ajo Bashilla tai Zsh:lla:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

Kontin pika-ajo PowerShellillä:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Microsoft on nostanut esiin

- **Microsoftin The Future of AI -sarja:** [Avaa maailmanlaajuinen yhteistyö Co-op Translatorilla: automatisoi Markdown- ja kuvakäännökset Azure AI Foundryn avulla](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Avaa Microsoftin sivustolla:** [Monikielisen saavutettavuuden edistäminen Co-op Translatorilla: tapaustutkimus Phi-3 Cookbookista](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [Monikielisen osaamisen avaaminen: tutustu Co-op Translatoriin Azuressa](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Avaa Microsoftin sivustolla: Co-op Translator ja Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## Tapaustutkimuksia ja syvällisiä teknisiä katsauksia

### Tapaustutkimukset

- [Markdown- ja kuvakäännösten automatisointi Co-op Translatorilla: Phi-3 Cookbook -tapaustutkimus](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [AI- ja ML for Beginners -opetussuunnitelmien kääntäminen alle päivässä](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### Syvällisiä teknisiä katsauksia

- [Dokumentaatiokäännöksen uudelleenarviointi: käännösten käsittely versioituina ohjelmistoresursseina](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [Rikkinäisen Markdownin korjaaminen tekoälykäännöksissä: tuotantoputken vahvistaminen](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## Dokumentaatio

- [Dokumentaatiosivusto](https://azure.github.io/co-op-translator/)
- [Valitse työnkulku](./docs/workflows.md)
- [Määritykset](./docs/configuration.md)
- [Azure AI:n käyttöönotto](./docs/azure-ai-setup.md)
- [CLI-ohje](./docs/cli.md)
- [Python API](./docs/api.md)
- [MCP-palvelin](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [README-kielten mallipohja](./docs/readme-languages-template.md)
- [Tuetut kielet](./docs/supported-languages.md)
- [Vianmääritys](./docs/troubleshooting.md)

### Microsoft-kohtainen opas

> [!NOTE]
> Vain Microsoftin “For Beginners” -repositorioiden ylläpitäjille.

- [Muun kurssivalikoiman päivittäminen](./docs/microsoft-beginners.md)

## Tuetut kielet ja kloonaaminen

Co-op Translator tukee yli 50 kieli- ja aluekoodia. Avaa tämä osio, niin voit selata käännettyjä README-tiedostoja ja katsoa, miten repositorio kloonataan ilman käännöstiedostoja.

<details>
<summary>Näytä tuetut kielet ja sparse-checkout-ohjeet</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[arabia](../ar/README.md) | [bengali](../bn/README.md) | [bulgaria](../bg/README.md) | [burma (Myanmar)](../my/README.md) | [kiina (yksinkertaistettu)](../zh-CN/README.md) | [kiina (perinteinen, Hongkong)](../zh-HK/README.md) | [kiina (perinteinen, Macao)](../zh-MO/README.md) | [kiina (perinteinen, Taiwan)](../zh-TW/README.md) | [kroatia](../hr/README.md) | [tšekki](../cs/README.md) | [tanska](../da/README.md) | [hollanti](../nl/README.md) | [viro](../et/README.md) | [suomi](./README.md) | [ranska](../fr/README.md) | [saksa](../de/README.md) | [kreikka](../el/README.md) | [heprea](../he/README.md) | [hindi](../hi/README.md) | [unkari](../hu/README.md) | [indonesia](../id/README.md) | [italia](../it/README.md) | [japani](../ja/README.md) | [kannada](../kn/README.md) | [khmer](../km/README.md) | [korea](../ko/README.md) | [liettua](../lt/README.md) | [malaiji](../ms/README.md) | [malajalam](../ml/README.md) | [marathi](../mr/README.md) | [nepali](../ne/README.md) | [nigerialainen pidgin](../pcm/README.md) | [norja](../no/README.md) | [persia (farsi)](../fa/README.md) | [puola](../pl/README.md) | [portugali (Brasilia)](../pt-BR/README.md) | [portugali (Portugali)](../pt-PT/README.md) | [pandžabi (gurmukhi)](../pa/README.md) | [romania](../ro/README.md) | [venäjä](../ru/README.md) | [serbia (kyrillinen)](../sr/README.md) | [slovakki](../sk/README.md) | [sloveeni](../sl/README.md) | [espanja](../es/README.md) | [swahili](../sw/README.md) | [ruotsi](../sv/README.md) | [tagalog (filipino)](../tl/README.md) | [tamili](../ta/README.md) | [telugu](../te/README.md) | [thai](../th/README.md) | [turkki](../tr/README.md) | [ukraina](../uk/README.md) | [urdu](../ur/README.md) | [vietnam](../vi/README.md)

> **Kloonaa mieluummin paikallisesti?**
>
> Tämä tietovarasto sisältää yli 50 käännöstä, mikä kasvattaa latauskokoa huomattavasti. Jos haluat kloonata tietovaraston ilman käännöksiä, käytä harvaa uloskirjausta:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Näin saat kaiken, mitä tarvitset kurssin suorittamiseen, huomattavasti nopeammalla latauksella.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## Osallistuminen

Osaatko jotakin kieltä ja huomasitko käännösongelman? [Tee ensimmäinen kontribuutiosi ilman koodaamista](./CONTRIBUTING.md#your-first-contribution-no-coding-required) jakamalla esimerkki tai tarkistamalla ehdotetun korjauksen.

Katso [CONTRIBUTING.md](./CONTRIBUTING.md) ohjeet kehitysympäristön käyttöönottoon, koodauskäytäntöihin ja pull request -pyyntöihin.

[![co-op-translatorin avustajat](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## Toimintaohjeet

Tämä projekti on ottanut käyttöön [Microsoftin avoimen lähdekoodin toimintaohjeet](https://opensource.microsoft.com/codeofconduct/).
Lisätietoja saat lukemalla [toimintaohjeiden usein kysytyt kysymykset](https://opensource.microsoft.com/codeofconduct/faq/) tai ottamalla yhteyttä osoitteeseen [opencode@microsoft.com](mailto:opencode@microsoft.com) jos sinulla on muita kysymyksiä tai kommentteja.

## Vastuullinen tekoäly

Microsoft on sitoutunut auttamaan asiakkaitaan käyttämään tekoälytuotteitaan vastuullisesti, jakamaan oppimaansa ja rakentamaan luottamukseen perustuvia kumppanuuksia esimerkiksi läpinäkyvyysmuistioiden ja vaikutustenarviointien avulla. Monet näistä resursseista löytyvät osoitteesta [https://aka.ms/RAI](https://aka.ms/RAI).
Microsoftin lähestymistapa vastuulliseen tekoälyyn perustuu tekoälyperiaatteisiimme: oikeudenmukaisuuteen, luotettavuuteen ja turvallisuuteen, yksityisyyteen ja tietoturvaan, inklusiivisuuteen, läpinäkyvyyteen ja vastuullisuuteen.

Laajamittaiset luonnollisen kielen, kuva- ja puhemallit – kuten tässä esimerkissä käytetyt – voivat käyttäytyä epäoikeudenmukaisesti, epäluotettavasti tai loukkaavasti ja aiheuttaa siten haittaa. Tutustu [Azure OpenAI -palvelun läpinäkyvyysmuistioon](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) saadaksesi tietoa riskeistä ja rajoituksista.

Suositeltu tapa näiden riskien vähentämiseen on sisällyttää arkkitehtuuriin turvajärjestelmä, joka pystyy havaitsemaan ja estämään haitallisen toiminnan. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) tarjoaa riippumattoman suojakerroksen, joka pystyy havaitsemaan haitallista käyttäjien luomaa ja tekoälyn tuottamaa sisältöä sovelluksissa ja palveluissa. Azure AI Content Safety sisältää teksti- ja kuva-API-rajapinnat haitallisen aineiston havaitsemiseen. Käytettävissä on myös vuorovaikutteinen Content Safety Studio, jossa voit tarkastella, tutkia ja kokeilla esimerkkikoodia eri sisältömuotojen haitallisen sisällön havaitsemiseen. Seuraava [pika-aloitusopas](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) opastaa tekemään pyyntöjä palveluun.

Toinen huomioon otettava tekijä on sovelluksen yleinen suorituskyky. Monimuotoisissa ja useita malleja käyttävissä sovelluksissa suorituskyvyllä tarkoitetaan sitä, että järjestelmä toimii odotetusti sekä sinun että käyttäjiesi näkökulmasta, myös niin, ettei se tuota haitallisia tuloksia. On tärkeää arvioida koko sovelluksesi suorituskykyä käyttämällä [generoinnin laatua sekä riski- ja turvallisuusmittareita](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

Voit arvioida tekoälysovellustasi kehitysympäristössäsi käyttämällä [prompt flow SDK:ta](https://microsoft.github.io/promptflow/index.html). Testitietojoukon tai kohteen perusteella generatiivisen tekoälysovelluksesi tuotoksia mitataan määrällisesti sisäänrakennetuilla arvioijilla tai valitsemillasi mukautetuilla arvioijilla. Aloita järjestelmän arviointi prompt flow SDK:lla noudattamalla [pika-aloitusopasta](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). Kun olet suorittanut arvioinnin, voit [visualisoida tulokset Azure AI Studiossa](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## Tavaramerkit

Tämä projekti saattaa sisältää projekteihin, tuotteisiin tai palveluihin liittyviä tavaramerkkejä tai logoja. Microsoftin tavaramerkkien
tai logojen valtuutettuun käyttöön sovelletaan
[Microsoftin tavaramerkki- ja brändiohjeita](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
Microsoftin tavaramerkkien tai logojen käyttö tämän projektin muokatuissa versioissa ei saa aiheuttaa sekaannusta tai antaa ymmärtää, että Microsoft tukee projektia.
Kolmansien osapuolten tavaramerkkien ja logojen käyttöön sovelletaan kyseisten kolmansien osapuolten käytäntöjä.

## Ohjeiden saaminen

Jos projektissa ilmenee ongelmia, avaa [GitHub-ongelma](https://github.com/Azure/co-op-translator/issues). Jos sinulla on kysyttävää tekoälysovellusten rakentamisesta, käytä Microsoft Foundryn yhteisökanavia:

[![Microsoft Foundryn Discord-palvelin](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Microsoft Foundryn kehittäjäfoorumi](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)
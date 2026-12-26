# Co-op Translator

Održavajte višejezičnu dokumentaciju na GitHubu ažurnom kako se mijenja njezin izvorni sadržaj.

Co-op Translator otkriva promjene u izvornom sadržaju, ažurira zastarjele prijevode i čuva poveznice i strukturu Markdowna, Jupyterovih bilježnica i slika.

**Korištenje AI agenta?** Instalirajte [vještinu Co-op Translator](./docs/agents.md) za prevođenje dokumentacije repozitorija, sinkronizaciju izmijenjenih datoteka i pregled rezultata. Koristite je kad je potreban ponovljiv tijek rada za više jezika, povezane dokumente ili redovita ažuriranja.

Prevodite Markdown i bilježnice pomoću **Azure OpenAI, OpenAI ili Anthropic**. Prijevod slika prema zadanim postavkama koristi **GPT-6.1 Terra na Azure OpenAI**. Tekst se čita i prevodi u jednom zahtjevu, a zatim ga postojeći renderer postavlja na izvornu sliku. [Konfigurirajte Terra ili odaberite Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Kad su konfigurirani vjerodajnice za Document Intelligence, nevaljan odgovor Azure OpenAI-ja za sliku ponovno se obrađuje za tu sliku i jezik, uz zasebno OCR prepoznavanje i prevođenje teksta.

> [!WARNING]
> **Nadogradnja s verzije 0.24.x** — Ako nije odabran davatelj usluge slika, obrada slika sada šalje cijelu sliku usluzi Azure OpenAI. Prije nadogradnje konfigurirajte svoju implementaciju Terre ili postavite `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` za zasebno OCR prepoznavanje. Da biste privremeno zadržali prethodnog davatelja usluge, izričito postavite `azure_computer_vision` Microsoft će [ukinuti Image Analysis 4.0 25. rujna 2028.](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options)Obrada samo teksta nije zahvaćena.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Pythonov paket](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![Spremnik: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![Licenca: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![Mjesečna preuzimanja](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[Započnite](#get-started)** · **[Pogledajte stvarne repozitorije](#see-co-op-translator-in-real-repositories)** · **[Pročitajte dokumentaciju](https://azure.github.io/co-op-translator/)**

## Pogledajte rezultat, a zatim isprobajte sami

Pogledajte Co-op Translator u upotrebi u repozitoriju **AI Agents for Beginners**: isti odjeljak datoteke README na engleskom i korejskom jeziku.

| Engleski | Korejski |
| --- | --- |
| [![Engleska datoteka README: Početak rada](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![Korejska datoteka README: Početak rada](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[Izvorni tekst na engleskom](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [Prijevod na korejski](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[Isprobajte jednostavan primjer prevođenja](./docs/first-translation.md)**: pregledajte dvije Markdown datoteke bez vjerodajnica, prevedite ih, uredite izvorni tekst i pregledajte razlike u prijevodu i rezultate pregleda.

CLI ažurira izmijenjene datoteke i preskače neizmijenjene prijevode.

**Ručno uređivanje prijevoda?** Kad se izvorni tekst promijeni, zadani tijekovi rada CLI-ja i Actions ponovno prevode cijelu zahvaćenu datoteku i mogu prebrisati vaš tekst. Pregledajte svako ažuriranje prije spajanja. Za očuvanje prihvaćenih ljudskih izmjena na razini Markdown blokova potreban je neobavezni [davatelj stanja prijevoda za Python API](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Integracije s Pythonom mogu odabrati zasebnu [implementaciju usluge Azure za oporavak Markdowna](./docs/api.md#configure-markdown-recovery-models).

## Zašto Co-op Translator?

Prevođenje nije dovršeno kad model vrati tekst. Dokumentacija na razini repozitorija mora ostati potpuna, jednostavna za snalaženje i sinkronizirana nakon svake promjene izvornog sadržaja.

| Problem | Kako Co-op Translator pomaže |
| --- | --- |
| Izvorni se sadržaj stalno mijenja | Sažeci izvornog sadržaja i metapodaci vezani uz jezik prepoznaju zastarjele datoteke i preskaču neizmijenjene prijevode. |
| Dugi dokumenti ne stanu u jedan pouzdan odgovor modela | Markdown se dijeli na dijelove kojima je lakše upravljati, a neuspjeli se odjeljci ponovno pokušavaju obraditi i podijeliti. |
| Modeli mogu izmijeniti strukturu Markdowna ili odredišta poveznica | Provjere strukture i zaštita temeljena na parseru čuvaju URL-ove, kod i strukturu Markdowna. |
| Poveznice moraju pratiti stablo prevedenog repozitorija | Relativne poveznice za Markdown, bilježnice, slike i datoteke README preusmjeravaju se u skladu s `translations/<lang>/...`. |
| Repozitorij sadrži više od običnog teksta | Jedan tijek rada može obuhvatiti Markdown, Jupyterove bilježnice, tekst na slikama i pregled na razini repozitorija. |

## Pogledajte Co-op Translator u stvarnim repozitorijima

Co-op Translator upotrebljava se u Microsoftovim repozitorijima za učenje otvorenog koda koji sadrže lekcije, primjere koda, poveznice, bilježnice i prateće resurse.

| Repozitorij | Prijevodi |
| --- | --- |
| [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | [Pregledajte prijevode](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | [Pregledajte prijevode](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) | [Pregledajte prijevode](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Istražite druge Microsoftove višejezične repozitorije za učenje</summary>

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

## Započnite

Instalirajte Co-op Translator i pregledajte rad bez konfiguriranja vjerodajnica davatelja usluge:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

Konfigurirajte [vjerodajnice za Azure OpenAI, OpenAI ili Anthropic](./docs/configuration.md), a zatim pokrenite prijevod i deterministički pregled:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Za prvo pokretanje počnite s [Odaberite tijek rada](./docs/workflows.md). Uspoređuju se lokalno prevođenje, automatizacija Pythonom, GitHub Actions, spremnici te integracija s agentima ili uređivačima.

Za web-mjesta s dokumentacijom koja koriste prilagođenu mapu za prijevode upotrijebite
`translate -r docs --translations-dir i18n -l "ko" -md` za zapis u
`docs/i18n/ko/`. Pogledajte [referencu za CLI](./docs/cli.md#common-examples) za pravila o putanjama.

Za veće skupove teksta upotrijebite `translate -l "ko ja" -md --concurrency 4` prijevoda datoteka/po jeziku istodobno. Zadana je vrijednost jedan. Pogledajte [istodobnost obrade teksta](./docs/cli.md#text-concurrency) za opseg i upotrebu.

Želite li najprije zahtjev za povlačenjem s prijevodom? Slijedite upute u vodiču [Vaš prvi zahtjev za povlačenjem prijevoda datoteke README](./docs/github-actions.md#your-first-readme-translation-pr): odaberite jedan jezik, pregledajte rad, a zatim izradite i pregledajte prijevod datoteke README prije spajanja. Nije potrebno postavljati uslugu za slike.

## Kako funkcionira

1. **Planiranje:** skenirajte repozitorij, standardizirajte jezične kodove i prepoznajte novi ili zastarjeli izvorni sadržaj.
2. **Prevođenje:** obradite Markdown, ćelije bilježnica i tekst na slikama pomoću konfiguriranih davatelja usluge. Agenti glavnog računala MCP mogu prevoditi Markdown i dijelove bilježnica.
3. **Očuvanje strukture:** zaštitite odredišta koda i URL-ova, a zatim preusmjerite relativne putanje u skladu sa stablom prevedenog repozitorija.
4. **Praćenje i pregled:** spremite metapodatke vezane uz jezik kako bi buduća pokretanja mogla preskočiti neizmijenjene datoteke i prijaviti prijevode koji nedostaju, zastarjele su ili nisu strukturno potpuni.

Prevedeni sadržaj ostaje u repozitoriju, gdje se može pregledavati, verzionirati i ažurirati zajedno s izvornim sadržajem.

Izvorne datoteke i ćelije bilježnica sada koriste SHA-256. Nakon nadogradnje stariji metapodaci MD5 jednom označavaju prijevode kao zastarjele. Pregledajte zahvaćene datoteke pomoću `translate -l "ko" -md --dry-run` prije pokretanja plaćenog skupnog prevođenja.

Metapodaci vezani uz jezik prate ažurnost prijevoda; saznajte više o [upravljanju prijevodima kao verzioniranim softverskim artefaktima](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## Odaberite sučelje

| Sučelje | Najprikladnije za | Vodič |
| --- | --- | --- |
| CLI | Lokalni rad s repozitorijima i skripte | [Referenca za CLI](./docs/cli.md) |
| Python API | Aplikacije i prilagođena automatizacija | [Python API](./docs/api.md) |
| MCP poslužitelj | Tijekovi rada s agentima i uređivačima, uključujući prevođenje Markdowna i dijelova bilježnica pomoću agenata glavnog računala | [MCP poslužitelj](./docs/mcp.md) |
| GitHub Actions | Prevođenje repozitorija u CI-ju | [GitHub Actions](./docs/github-actions.md) |
| Spremnik | Izolirana ili ponovljiva pokretanja CLI-ja | [Brzo pokretanje](#container) |

### Spremnik

Brzo pokretanje spremnika u Bashu ili Zshu:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

Brzo pokretanje spremnika u PowerShellu:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Istaknuto u Microsoftu

- **Microsoftova serija The Future of AI:** [Otključajte globalnu suradnju uz Co-op Translator: automatizirajte prevođenje Markdowna i slika pomoću Azure AI Foundryja](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Otvorite na Microsoftovu web-mjestu:** [Omogućavanje višejezične pristupačnosti uz Co-op Translator: studija slučaja o Phi-3 Cookbooku](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [Ovladavanje višejezičnošću: upoznajte Co-op Translator uz Azure](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Otvorite na Microsoftovu web-mjestu: Co-op Translator i Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## Studije slučaja i detaljne analize inženjerskih rješenja

### Studije slučaja

- [Automatizacija prevođenja Markdowna i slika pomoću Co-op Translatora: studija slučaja Phi-3 Cookbook](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [Prevođenje nastavnih programa AI i ML for Beginners u manje od jednog dana](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### Detaljne analize inženjerskih rješenja

- [Novi pristup prevođenju dokumentacije: prijevodi kao verzionirani softverski resursi](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [Ispravljanje neispravnog Markdowna u prijevodima pomoću umjetne inteligencije: učvršćivanje produkcijskog tijeka rada](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## Dokumentacija

- [Web-mjesto s dokumentacijom](https://azure.github.io/co-op-translator/)
- [Odabir tijeka rada](./docs/workflows.md)
- [Konfiguracija](./docs/configuration.md)
- [Postavljanje Azure AI-ja](./docs/azure-ai-setup.md)
- [Referenca za CLI](./docs/cli.md)
- [Python API](./docs/api.md)
- [MCP poslužitelj](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [Predložak jezika za README](./docs/readme-languages-template.md)
- [Podržani jezici](./docs/supported-languages.md)
- [Otklanjanje poteškoća](./docs/troubleshooting.md)

### Vodič specifičan za Microsoft

> [!NOTE]
> Samo za održavatelje Microsoftovih repozitorija „For Beginners”.

- [Ažuriranje popisa „ostali tečajevi”](./docs/microsoft-beginners.md)

## Podržani jezici i kloniranje

Co-op Translator podržava više od 50 jezičnih kodova i kodova regionalnih varijanti. Proširite ovaj odjeljak da biste pregledali prevedene datoteke README i saznali kako klonirati repozitorij bez resursa za prevođenje.

<details>
<summary>Prikaži podržane jezike i upute za rijetku provjeru datoteka</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arapski](../ar/README.md) | [Bengalski](../bn/README.md) | [Bugarski](../bg/README.md) | [Burmanski (Mjanmar)](../my/README.md) | [Kineski (Pojednostavljeni)](../zh-CN/README.md) | [Kineski (Tradicionalni, Hong Kong)](../zh-HK/README.md) | [Kineski (Tradicionalni, Makao)](../zh-MO/README.md) | [Kineski (Tradicionalni, Tajvan)](../zh-TW/README.md) | [Hrvatski](./README.md) | [Češki](../cs/README.md) | [Danski](../da/README.md) | [Nizozemski](../nl/README.md) | [Estonski](../et/README.md) | [Finski](../fi/README.md) | [Francuski](../fr/README.md) | [Njemački](../de/README.md) | [Grčki](../el/README.md) | [Hebrejski](../he/README.md) | [Hindski](../hi/README.md) | [Mađarski](../hu/README.md) | [Indonezijski](../id/README.md) | [Talijanski](../it/README.md) | [Japanski](../ja/README.md) | [Kannada](../kn/README.md) | [Kmerski](../km/README.md) | [Korejski](../ko/README.md) | [Litavski](../lt/README.md) | [Malajski](../ms/README.md) | [Malajalamski](../ml/README.md) | [Marathi](../mr/README.md) | [Nepalski](../ne/README.md) | [Nigerijski pidžin](../pcm/README.md) | [Norveški](../no/README.md) | [Perzijski (Farsi)](../fa/README.md) | [Poljski](../pl/README.md) | [Portugalski (Brazil)](../pt-BR/README.md) | [Portugalski (Portugal)](../pt-PT/README.md) | [Pandžapski (Gurmukhi)](../pa/README.md) | [Rumunjski](../ro/README.md) | [Ruski](../ru/README.md) | [Srpski (Ćirilica)](../sr/README.md) | [Slovački](../sk/README.md) | [Slovenski](../sl/README.md) | [Španjolski](../es/README.md) | [Svahili](../sw/README.md) | [Švedski](../sv/README.md) | [Tagalog (Filipinski)](../tl/README.md) | [Tamilski](../ta/README.md) | [Telugu](../te/README.md) | [Tajlandski](../th/README.md) | [Turski](../tr/README.md) | [Ukrajinski](../uk/README.md) | [Urdu](../ur/README.md) | [Vijetnamski](../vi/README.md)

> **Radije klonirate lokalno??**
>
> Ovo spremište sadrži prijevode na više od 50 jezika, što znatno povećava veličinu preuzimanja. Za kloniranje bez prijevoda upotrijebite djelomičnu naplatu:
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
> Tako ćete dobiti sve što vam je potrebno za završetak tečaja, uz znatno brže preuzimanje.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## Doprinos

Znate neki jezik i primijetili ste problem s prijevodom? [Dajte svoj prvi doprinos bez programiranja](./CONTRIBUTING.md#your-first-contribution-no-coding-required) dijeljenjem primjera ili pregledom predloženog ispravka.

Pogledajte [CONTRIBUTING.md](./CONTRIBUTING.md) za upute za postavljanje razvojnog okruženja, konvencije kodiranja i smjernice za zahtjeve za povlačenje.

[![suradnici na projektu co-op-translator](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## Kodeks ponašanja

Ovaj je projekt prihvatio [Microsoftov kodeks ponašanja za otvoreni kod](https://opensource.microsoft.com/codeofconduct/).
Dodatne informacije potražite u [čestim pitanjima o Kodeksu ponašanja](https://opensource.microsoft.com/codeofconduct/faq/) ili se obratite na adresu [opencode@microsoft.com](mailto:opencode@microsoft.com) ako imate dodatnih pitanja ili komentara.

## Odgovorna umjetna inteligencija

Microsoft je predan pomaganju korisnicima da odgovorno upotrebljavaju naše proizvode umjetne inteligencije, dijeljenju stečenih znanja i izgradnji partnerstava utemeljenih na povjerenju putem alata kao što su bilješke o transparentnosti i procjene učinka. Mnogi od tih resursa dostupni su na [https://aka.ms/RAI](https://aka.ms/RAI).
Microsoftov pristup odgovornoj umjetnoj inteligenciji temelji se na našim načelima umjetne inteligencije: pravednosti, pouzdanosti i sigurnosti, privatnosti i zaštiti, uključivosti, transparentnosti i odgovornosti.

Modeli za obradu prirodnog jezika, slika i govora velikih razmjera — poput onih upotrijebljenih u ovom primjeru — mogu se ponašati nepravedno, nepouzdano ili uvredljivo te pritom uzrokovati štetu. Pogledajte [bilješku o transparentnosti usluge Azure OpenAI](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) kako biste se upoznali s rizicima i ograničenjima.

Preporučeni način ublažavanja tih rizika jest uključiti sigurnosni sustav u svoju arhitekturu kako bi mogao otkrivati i sprječavati štetno ponašanje. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) pruža neovisni sloj zaštite koji u aplikacijama i uslugama može otkrivati štetan sadržaj koji su generirali korisnici ili umjetna inteligencija. Azure AI Content Safety obuhvaća API-je za tekst i slike koji omogućuju otkrivanje štetnog sadržaja. Dostupan je i interaktivni Content Safety Studio u kojem možete pregledavati, istraživati i isprobavati ogledni kod za otkrivanje štetnog sadržaja u različitim modalitetima. Sljedeća [dokumentacija za brzi početak](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) vodi vas kroz slanje zahtjeva usluzi.

Još jedan čimbenik koji treba uzeti u obzir jest ukupna izvedba aplikacije. Kod aplikacija s više modaliteta i modela, izvedba sustava podrazumijeva da on radi onako kako vi i vaši korisnici očekujete, uključujući i to da ne generira štetne rezultate. Važno je procijeniti izvedbu cjelokupne aplikacije pomoću [metrika kvalitete generiranja te rizika i sigurnosti](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

Aplikaciju umjetne inteligencije možete procijeniti u razvojnom okruženju pomoću [prompt flow SDK-a](https://microsoft.github.io/promptflow/index.html). Bez obzira na to upotrebljavate li testni skup podataka ili cilj, generirane rezultate vaše aplikacije generativne umjetne inteligencije možete kvantitativno mjeriti ugrađenim evaluatorima ili evaluatorima po vlastitom izboru. Da biste počeli procjenjivati sustav pomoću prompt flow SDK-a, slijedite [vodič za brzi početak](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). Nakon pokretanja procjene možete [vizualizirati rezultate u Azure AI Studio](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## Zaštitni znakovi

Ovaj projekt može sadržavati zaštitne znakove ili logotipe projekata, proizvoda ili usluga. Ovlaštena upotreba Microsoftovih
zaštitnih znakova ili logotipa podliježe pravilima navedenima u
[Microsoftovim smjernicama za zaštitne znakove i robnu marku](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
Upotreba Microsoftovih zaštitnih znakova ili logotipa u izmijenjenim verzijama ovog projekta ne smije dovoditi do zabune niti stvarati dojam da Microsoft podržava projekt.
Svaka upotreba zaštitnih znakova ili logotipa trećih strana podliježe pravilima tih trećih strana.

## Zatražite pomoć

Ako naiđete na problem s projektom, otvorite [zahtjev na GitHubu](https://github.com/Azure/co-op-translator/issues). Za pitanja o izradi aplikacija umjetne inteligencije upotrijebite kanale zajednice Microsoft Foundry:

[![Discord poslužitelj Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Forum za razvojne inženjere Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)
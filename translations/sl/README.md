# Co-op Translator

Poskrbite, da bo večjezična dokumentacija v GitHubu vedno posodobljena, ko se spremeni izvorna vsebina.

Co-op Translator zazna spremembe v izvorni vsebini, posodobi zastarele prevode ter ohrani povezave in strukturo datotek Markdown, zvezkov Jupyter in slik.

**Uporaba agenta AI?** Namestite [veščino Co-op Translator](./docs/agents.md) za prevajanje dokumentacije v repozitoriju, sinhronizacijo spremenjenih datotek in pregled rezultatov. Uporabite jo, kadar več jezikov, povezani dokumenti ali redne posodobitve zahtevajo ponovljiv potek dela.

Prevajajte Markdown in zvezke z uporabo **Azure OpenAI, OpenAI ali Anthropic**. Prevajanje slik privzeto uporablja **GPT-6.1 Terra v Azure OpenAI**. Besedilo prebere in prevede v eni zahtevi, nato pa ga obstoječi upodabljalnik umesti na izvirno sliko. [Konfigurirajte Terra ali izberite Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Če so poverilnice za Document Intelligence konfigurirane, se neveljaven odgovor Azure OpenAI za sliko znova obdela za to sliko in jezik z ločenima korakoma OCR in prevajanja besedila.

> [!WARNING]
> **Nadgradnja z različice 0.24.x** — Če ni izbran ponudnik slik, se pri obdelavi slik zdaj pošlje celotna slika v Azure OpenAI. Pred nadgradnjo konfigurirajte uvedbo Terra ali nastavite `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` za ločen OCR. Če želite začasno ohraniti prejšnjega ponudnika, izrecno nastavite `azure_computer_vision` izrecno. Microsoft bo storitev [Image Analysis 4.0 ukinil 25. septembra 2028](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). To ne vpliva na izvajanja samo z besedilom.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Paket Python](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![Vsebnik: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![Licenca: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![Mesečni prenosi](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[Začnite](#get-started)** · **[Oglejte si resnične repozitorije](#see-co-op-translator-in-real-repositories)** · **[Preberite dokumentacijo](https://azure.github.io/co-op-translator/)**

## Oglejte si rezultat in ga nato preizkusite

Oglejte si Co-op Translator v uporabi v repozitoriju **AI Agents for Beginners**: isti razdelek datoteke README v angleščini in korejščini.

| Angleščina | Korejščina |
| --- | --- |
| [![Angleška datoteka README: Uvod](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![Korejska datoteka README: Uvod](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[Angleški izvirnik](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [Korejski prevod](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[Preizkusite majhen primer prevajanja](./docs/first-translation.md)**: predoglejte si dve datoteki Markdown brez poverilnic, ju prevedite, uredite izvorno datoteko ter preglejte razlike v prevodu in rezultate pregleda.

CLI posodobi spremenjene datoteke in preskoči nespremenjene prevode.

**Ročno urejanje prevodov?** Ko se izvorna vsebina spremeni, privzeti poteki dela CLI in Actions znova prevedeta celotno prizadeto datoteko in lahko prepišeta vaše besedilo. Vsako posodobitev preglejte, preden jo združite. Ohranjanje potrjenih človeških popravkov na ravni blokov Markdown zahteva izbirnega ponudnika [stanja prevodov za Python API](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Integracije Python lahko izberejo ločeno uvedbo [Azure za obnovitev Markdowna](./docs/api.md#configure-markdown-recovery-models).

## Zakaj Co-op Translator?

Prevajanje ni končano, ko model vrne besedilo. Dokumentacija na ravni repozitorija mora po vsaki spremembi izvorne vsebine ostati popolna, pregledna in sinhronizirana.

| Težava | Kako pomaga Co-op Translator |
| --- | --- |
| Izvorna vsebina se nenehno spreminja | Zgoščene vrednosti vira in metapodatki za posamezne jezike prepoznajo zastarele datoteke in preskočijo nespremenjene prevode. |
| Predolgih dokumentov ni mogoče zanesljivo obdelati v enem samem odgovoru modela | Markdown je razdeljen na obvladljive odseke, za neuspešne odseke pa sta na voljo ponovni poskus in ponovna razdelitev. |
| Modeli lahko spremenijo strukturo Markdowna ali cilje povezav | Preverjanja strukture in zaščita na podlagi razčlenjevalnika ohranijo URL-je, kodo in strukturo Markdowna. |
| Povezave morajo slediti prevedeni strukturi repozitorija | Relativne povezave do datotek Markdown, zvezkov, slik in datotek README so prepisane za `translations/<lang>/...`. |
| Repozitorij vsebuje več kot le besedilo | En potek dela lahko obravnava Markdown, zvezke Jupyter, besedilo na slikah in pregled na ravni repozitorija. |

## Oglejte si Co-op Translator v resničnih repozitorijih

Co-op Translator je bil uporabljen v Microsoftovih odprtokodnih izobraževalnih repozitorijih, ki združujejo učne vsebine, vzorce kode, povezave, zvezke in podporna sredstva.

| Repozitorij | Prevodi |
| --- | --- |
| [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | [Brskanje po prevodih](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | [Brskanje po prevodih](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) | [Brskanje po prevodih](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Raziščite še več večjezičnih Microsoftovih izobraževalnih repozitorijev</summary>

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

## Začnite

Namestite Co-op Translator in si predoglejte delo brez konfiguriranja poverilnic ponudnika:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

Konfigurirajte [poverilnice za Azure OpenAI, OpenAI ali Anthropic](./docs/configuration.md), nato zaženite prevajanje in deterministični pregled:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Pri prvem zagonu začnite z možnostjo [Izberite potek dela](./docs/workflows.md). Primerja lokalno prevajanje, avtomatizacijo Python, GitHub Actions, vsebnike ter integracijo z agenti ali urejevalniki.

Za dokumentacijska spletna mesta z mapo prevodov po meri uporabite
`translate -r docs --translations-dir i18n -l "ko" -md` za zapisovanje v
`docs/i18n/ko/`. Oglejte si [referenco CLI](./docs/cli.md#common-examples) za pravila poti.

Za večje pakete besedila uporabite `translate -l "ko ja" -md --concurrency 4` za hkratno obdelavo prevodov za največ štiri datoteke/in jezike. Privzeta vrednost je ena. Oglejte si [sočasnost obdelave besedila](./docs/cli.md#text-concurrency) za obseg in uporabo.

Želite najprej zahtevo za vključitev prevoda? Upoštevajte navodila v [Prva zahteva za vključitev prevoda datoteke README](./docs/github-actions.md#your-first-readme-translation-pr): izberite en jezik, si oglejte predogled dela, nato ustvarite in preglejte prevod datoteke README, preden ga združite. Nastavitev slikovne storitve ni potrebna.

## Kako deluje

1. **Načrtovanje:** preglejte repozitorij, poenotite jezikovne kode ter prepoznajte novo ali zastarelo izvorno vsebino.
2. **Prevajanje:** obdelajte Markdown, celice zvezkov in besedilo na slikah s konfiguriranimi ponudniki. Gostiteljski agenti MCP lahko prevajajo odseke Markdowna in zvezkov.
3. **Ohranjanje strukture:** zaščitite kodo in cilje URL-jev, nato pa prepišite relativne poti za prevedeno strukturo repozitorija.
4. **Sledenje in pregled:** shranite metapodatke za posamezne jezike, da bodo poznejša izvajanja lahko preskočila nespremenjene datoteke ter poročala o manjkajočih, zastarelih ali strukturno nepopolnih prevodih.

Prevedena vsebina ostane v repozitoriju, kjer jo je mogoče pregledati, različiciti in posodabljati skupaj z izvorno vsebino.

Izvorne datoteke in celice zvezkov zdaj uporabljajo SHA-256. Pri nadgradnji starejši metapodatki MD5 enkrat označijo prevode kot zastarele. Pred zagonom plačljivega prevajanja si predoglejte prizadete datoteke z ukazom `translate -l "ko" -md --dry-run` pred zagonom plačljivega prevajanja.

Metapodatki za posamezne jezike spremljajo ažurnost prevodov; več o tem preberite v članku [Upravljanje prevodov kot različiciranih programskih artefaktov](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## Izberite vmesnik

| Vmesnik | Najprimernejše za | Vodnik |
| --- | --- | --- |
| CLI | Delo z lokalnim repozitorijem in skripti | [Referenca CLI](./docs/cli.md) |
| Python API | Aplikacije in avtomatizacija po meri | [Python API](./docs/api.md) |
| Strežnik MCP | Poteki dela z agenti in urejevalniki, vključno s prevajanjem odsekov Markdowna in zvezkov prek gostiteljskega agenta | [Strežnik MCP](./docs/mcp.md) |
| GitHub Actions | Prevajanje repozitorijev v CI | [GitHub Actions](./docs/github-actions.md) |
| Vsebnik | Izolirani ali ponovljivi zagoni CLI | [Hitri zagon](#container) |

### Vsebnik

Hitri zagon vsebnika z Bash ali Zsh:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

Hitri zagon vsebnika s PowerShell:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Predstavljen pri Microsoftu

- **Microsoftova serija The Future of AI:** [Omogočite globalno sodelovanje s Co-op Translator: avtomatizirajte prevajanje Markdowna in slik z Azure AI Foundry](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Oglejte si pri Microsoftu:** [Odpravljanje jezikovnih ovir s Co-op Translator: študija primera Phi-3 Cookbook](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [Obvladajte večjezičnost: spoznajte Co-op Translator z Azure](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Oglejte si pri Microsoftu: Co-op Translator in Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## Študije primerov in poglobljeni tehnični članki

### Študije primerov

- [Avtomatizirajte prevajanje Markdowna in slik s Co-op Translator: študija primera Phi-3 Cookbook](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [Prevajanje učnih načrtov AI in ML for Beginners v manj kot enem dnevu](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### Poglobljeni tehnični članki

- [Nov pogled na prevajanje dokumentacije: prevode obravnavajte kot različicena programska sredstva](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [Odpravljanje pokvarjenega Markdowna pri prevajanju z umetno inteligenco: utrjevanje produkcijskega cevovoda](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## Dokumentacija

- [Spletno mesto z dokumentacijo](https://azure.github.io/co-op-translator/)
- [Izberite potek dela](./docs/workflows.md)
- [Konfiguracija](./docs/configuration.md)
- [Nastavitev Azure AI](./docs/azure-ai-setup.md)
- [Referenca CLI](./docs/cli.md)
- [Python API](./docs/api.md)
- [Strežnik MCP](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [Predloga jezikov datoteke README](./docs/readme-languages-template.md)
- [Podprti jeziki](./docs/supported-languages.md)
- [Odpravljanje težav](./docs/troubleshooting.md)

### Vodnik za Microsoftove repozitorije

> [!NOTE]
> Samo za vzdrževalce Microsoftovih repozitorijev »For Beginners«.

- [Posodabljanje seznama »other courses«](./docs/microsoft-beginners.md)

## Podprti jeziki in kloniranje

Co-op Translator podpira več kot 50 jezikovnih kod in kod področnih različic. Razširite ta razdelek, da si ogledate prevedene datoteke README in izveste, kako klonirati repozitorij brez prevodnih sredstev.

<details>
<summary>Ogled podprtih jezikov in navodil za sparse-checkout</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[arabščina](../ar/README.md) | [bengalščina](../bn/README.md) | [bolgarščina](../bg/README.md) | [burmanščina (Mjanmar)](../my/README.md) | [kitajščina (poenostavljena)](../zh-CN/README.md) | [kitajščina (tradicionalna, Hongkong)](../zh-HK/README.md) | [kitajščina (tradicionalna, Macao)](../zh-MO/README.md) | [kitajščina (tradicionalna, Tajvan)](../zh-TW/README.md) | [hrvaščina](../hr/README.md) | [češčina](../cs/README.md) | [danščina](../da/README.md) | [nizozemščina](../nl/README.md) | [estonščina](../et/README.md) | [finščina](../fi/README.md) | [francoščina](../fr/README.md) | [nemščina](../de/README.md) | [grščina](../el/README.md) | [hebrejščina](../he/README.md) | [hindijščina](../hi/README.md) | [madžarščina](../hu/README.md) | [indonezijščina](../id/README.md) | [italijanščina](../it/README.md) | [japonščina](../ja/README.md) | [kanada](../kn/README.md) | [kmerščina](../km/README.md) | [korejščina](../ko/README.md) | [litovščina](../lt/README.md) | [malajščina](../ms/README.md) | [malajalamščina](../ml/README.md) | [maratščina](../mr/README.md) | [nepalščina](../ne/README.md) | [nigerijska pidžinščina](../pcm/README.md) | [norveščina](../no/README.md) | [perzijščina (farsi)](../fa/README.md) | [poljščina](../pl/README.md) | [portugalščina (Brazilija)](../pt-BR/README.md) | [portugalščina (Portugalska)](../pt-PT/README.md) | [pandžabščina (gurmukhi)](../pa/README.md) | [romunščina](../ro/README.md) | [ruščina](../ru/README.md) | [srbščina (cirilica)](../sr/README.md) | [slovaščina](../sk/README.md) | [slovenščina](./README.md) | [španščina](../es/README.md) | [svahilščina](../sw/README.md) | [švedščina](../sv/README.md) | [tagalogščina (filipinščina)](../tl/README.md) | [tamilščina](../ta/README.md) | [telugu](../te/README.md) | [tajščina](../th/README.md) | [turščina](../tr/README.md) | [ukrajinščina](../uk/README.md) | [urdujščina](../ur/README.md) | [vietnamščina](../vi/README.md)

> **Raje klonirajte lokalno?**
>
> To skladišče vključuje prevode v več kot 50 jezikov, kar znatno poveča velikost prenosa. Če želite klonirati brez prevodov, uporabite delni prevzem:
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
> Tako dobite vse, kar potrebujete za dokončanje tečaja, prenos pa je veliko hitrejši.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## Prispevanje

Poznate kak jezik in ste opazili težavo s prevodom? [Prvi prispevek lahko oddate brez programiranja](./CONTRIBUTING.md#your-first-contribution-no-coding-required) tako, da delite primer ali pregledate predlagani popravek.

Za navodila za razvojno okolje, pravila pisanja kode in pomoč pri zahtevah za združitev glejte [CONTRIBUTING.md](./CONTRIBUTING.md) Za navodila za razvojno okolje, pravila pisanja kode in pomoč pri zahtevah za združitev glejte

[![sodelavci projekta co-op-translator](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## Kodeks ravnanja

Ta projekt je sprejel [Microsoftov kodeks ravnanja za odprtokodne projekte](https://opensource.microsoft.com/codeofconduct/).
Za več informacij glejte [pogosta vprašanja o kodeksu ravnanja](https://opensource.microsoft.com/codeofconduct/faq/) ali se obrnite na [opencode@microsoft.com](mailto:opencode@microsoft.com) če imate dodatna vprašanja ali pripombe.

## Odgovorna umetna inteligenca

Microsoft je zavezan temu, da svojim strankam pomaga odgovorno uporabljati izdelke umetne inteligence, deli pridobljena spoznanja in gradi partnerstva, ki temeljijo na zaupanju, z orodji, kot so opombe o preglednosti in ocene vpliva. Številne od teh virov najdete na [https://aka.ms/RAI](https://aka.ms/RAI).
Microsoftov pristop k odgovorni umetni inteligenci temelji na načelih umetne inteligence: pravičnosti, zanesljivosti in varnosti, zasebnosti in varnosti podatkov, vključenosti, preglednosti ter odgovornosti.

Obsežni modeli za obdelavo naravnega jezika, slik in govora – kot so tisti, uporabljeni v tem vzorcu – se lahko vedejo nepravično, nezanesljivo ali žaljivo ter s tem povzročijo škodo. Za informacije o tveganjih in omejitvah glejte [opombo o preglednosti storitve Azure OpenAI](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) da boste seznanjeni s tveganji in omejitvami.

Priporočen pristop za zmanjšanje teh tveganj je vključitev varnostnega sistema v vašo arhitekturo, ki lahko zazna in prepreči škodljivo vedenje. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) zagotavlja neodvisno raven zaščite, ki lahko v aplikacijah in storitvah zazna škodljivo vsebino, ki jo ustvarijo uporabniki ali umetna inteligenca. Azure AI Content Safety vključuje API-je za besedilo in slike, ki omogočajo zaznavanje škodljive vsebine. Na voljo je tudi interaktivni Content Safety Studio, v katerem si lahko ogledate, raziščete in preizkusite vzorčno kodo za zaznavanje škodljive vsebine v različnih modalnostih. Naslednja dokumentacija za [hitri začetek](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) vas vodi skozi pošiljanje zahtevkov storitvi.

Upoštevati je treba tudi splošno zmogljivost aplikacije. Pri aplikacijah z več modalnostmi in modeli zmogljivost pomeni, da sistem deluje tako, kot pričakujete vi in vaši uporabniki, tudi tako, da ne ustvarja škodljivih rezultatov. Pomembno je oceniti zmogljivost celotne aplikacije z uporabo [meritev kakovosti ustvarjenih vsebin ter tveganj in varnosti](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

Aplikacijo umetne inteligence lahko v svojem razvojnem okolju ocenite z uporabo [kompleta SDK prompt flow](https://microsoft.github.io/promptflow/index.html). Ne glede na to, ali imate preskusni nabor podatkov ali ciljno vrednost, se ustvarjeni rezultati vaše aplikacije generativne umetne inteligence kvantitativno ovrednotijo z vgrajenimi ocenjevalniki ali po meri izbranimi ocenjevalniki. Če želite začeti ocenjevati sistem s kompletom prompt flow SDK, sledite [vodniku za hitri začetek](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). Ko izvedete ocenjevanje, lahko [rezultate prikažete v Azure AI Studio](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## Blagovne znamke

Ta projekt lahko vsebuje blagovne znamke ali logotipe projektov, izdelkov ali storitev. Pooblaščena uporaba Microsoftovih
blagovnih znamk ali logotipov je dovoljena samo v skladu z
[Microsoftovimi smernicami za blagovne znamke in identiteto](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
Uporaba Microsoftovih blagovnih znamk ali logotipov v spremenjenih različicah tega projekta ne sme povzročati zmede ali namigovati, da Microsoft projekt sponzorira.
Za vsako uporabo blagovnih znamk ali logotipov tretjih oseb veljajo pravilniki teh tretjih oseb.

## Pomoč

Če imate težave s projektom, odprite [zahtevo v GitHubu](https://github.com/Azure/co-op-translator/issues). Za vprašanja o razvoju aplikacij umetne inteligence uporabite kanale skupnosti Microsoft Foundry:

[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![forum za razvijalce Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)
# Co-op Translator

Hold flersproget GitHub-dokumentation opdateret, efterhånden som kilden udvikler sig.

Co-op Translator registrerer ændringer i kildeindhold, opdaterer forældede oversættelser og bevarer links og struktur i Markdown, Jupyter-notebooks og billeder.

**Brug af en AI-agent?** Installer [Co-op Translator-færdigheden](./docs/agents.md) for at oversætte dokumentation i repositoriet, synkronisere ændrede filer og gennemgå resultaterne. Brug den, når flere sprog, linkede dokumenter eller tilbagevendende opdateringer kræver en gentagelig arbejdsgang.

Oversæt Markdown og notebooks med **Azure OpenAI, OpenAI eller Anthropic**. Billedoversættelse bruger som standard **GPT-6.1 Terra på Azure OpenAI**. Den læser og oversætter tekst i én anmodning, hvorefter den eksisterende renderer placerer teksten på det oprindelige billede. [Konfigurer Terra, eller vælg Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Når legitimationsoplysninger til Document Intelligence er konfigureret, forsøges et ugyldigt Azure OpenAI-billedsvar igen for det pågældende billede og sprog ved hjælp af separat OCR og tekstoversættelse.

> [!WARNING]
> **Opgradering fra 0.24.x** — Når der ikke er valgt nogen billedudbyder, sender billedkørsler nu hele billedet til Azure OpenAI. Konfigurer din Terra-udrulning før opgraderingen, eller angiv `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` for separat OCR. Hvis du midlertidigt vil beholde den tidligere udbyder, skal du angive `azure_computer_vision` udtrykkeligt. Microsoft vil [udfase Image Analysis 4.0 den 25. september 2028](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). Kørsler med kun tekst påvirkes ikke.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Python-pakke](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![Container: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![Licens: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![Downloads pr. måned](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[Kom godt i gang](#get-started)** · **[Se rigtige repositories](#see-co-op-translator-in-real-repositories)** · **[Læs dokumentationen](https://azure.github.io/co-op-translator/)**

## Se resultatet, og prøv det derefter

Se Co-op Translator i brug i **AI Agents for Beginners**: det samme README-afsnit på engelsk og koreansk.

| Engelsk | Koreansk |
| --- | --- |
| [![Engelsk README: Kom godt i gang](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![Koreansk README: Kom godt i gang](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[Engelsk kilde](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [Koreansk oversættelse](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[Prøv det lille oversættelseseksempel](./docs/first-translation.md)**: forhåndsvis to Markdown-filer uden legitimationsoplysninger, oversæt dem, rediger kilden, og undersøg forskellene i oversættelsen samt gennemgangsresultaterne.

CLI'et opdaterer ændrede filer og springer uændrede oversættelser over.

**Manuel redigering af oversættelser?** Når kilden ændres, oversætter standardarbejdsgangene i CLI og Actions hele den berørte fil igen og kan overskrive din formulering. Gennemgå hver opdatering, før den flettes ind. Hvis godkendte menneskelige redigeringer skal bevares på Markdown-blokniveau, kræves en valgfri [udbyder af oversættelsestilstand til Python API](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Python-integrationer kan vælge en separat [Azure-udrulning til gendannelse af Markdown](./docs/api.md#configure-markdown-recovery-models).

## Hvorfor Co-op Translator?

Oversættelsen er ikke færdig, når en model returnerer tekst. Dokumentation på repository-niveau skal forblive komplet, nem at navigere i og synkroniseret efter hver kildeændring.

| Problem | Sådan hjælper Co-op Translator |
| --- | --- |
| Kildeindholdet ændres løbende | Kildehashes og sprogspecifikke metadata identificerer forældede filer og springer uændrede oversættelser over. |
| Lange dokumenter passer ikke ind i ét pålideligt modelsvar | Markdown opdeles i håndterbare dele, og mislykkede afsnit forsøges igen og opdeles på ny. |
| Modeller kan ændre Markdown-struktur eller destinationsadresser | Strukturkontrol og parserbaseret beskyttelse bevarer Markdown-URL'er, kode og Markdown-struktur. |
| Links skal følge det oversatte repository-træ | Relative links til Markdown, notebooks, billeder og README-filer omskrives til `translations/<lang>/...`. |
| Et repository indeholder mere end prosa | Én arbejdsgang kan håndtere Markdown, Jupyter-notebooks, tekst i billeder og gennemgang på repository-niveau. |

## Se Co-op Translator i rigtige repositories

Co-op Translator er blevet brugt i Microsofts open source-læringsrepositories, der kombinerer lektioner, kodeeksempler, links, notebooks og understøttende ressourcer.

| Repository | Oversættelser |
| --- | --- |
| [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | [Gennemse oversættelser](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | [Gennemse oversættelser](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) | [Gennemse oversættelser](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Udforsk flere flersprogede Microsoft-læringsrepositories</summary>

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

## Kom godt i gang

Installer Co-op Translator, og få en forhåndsvisning uden at konfigurere legitimationsoplysninger til udbyderen:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

Konfigurer [legitimationsoplysninger til Azure OpenAI, OpenAI eller Anthropic](./docs/configuration.md), og kør derefter oversættelsen og den deterministiske gennemgang:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Start med [Vælg din arbejdsgang](./docs/workflows.md), hvis det er første gang. Den sammenligner lokal oversættelse, Python-automatisering, GitHub Actions, containere samt agent- eller editorintegration.

Brug
`translate -r docs --translations-dir i18n -l "ko" -md` til at skrive til
`docs/i18n/ko/`. Se [CLI-reference](./docs/cli.md#common-examples) for reglerne for stier.

Brug `translate -l "ko ja" -md --concurrency 4` til at behandle op til fire fil-/oversættelser ad gangen. Standardindstillingen er én. Se [tekstparallelitet](./docs/cli.md#text-concurrency) for omfang og brug.

Vil du først have en pull-anmodning med oversættelsen? Følg [Din første README-oversættelses-PR](./docs/github-actions.md#your-first-readme-translation-pr): Vælg ét sprog, få en forhåndsvisning, og generér og gennemgå derefter en README-oversættelse, før den flettes ind. Det er ikke nødvendigt at konfigurere en billedtjeneste.

## Sådan fungerer det

1. **Planlæg:** gennemgå repositoriet, normalisér sprogkoder, og identificér nyt eller forældet kildeindhold.
2. **Oversæt:** behandl Markdown, notebook-celler og tekst i billeder med konfigurerede udbydere. MCP-værtsagenter kan oversætte Markdown- og notebook-dele.
3. **Bevar strukturen:** beskyt kode og URL-destinationer, og omskriv derefter relative stier, så de passer til det oversatte repository-træ.
4. **Spor og gennemgå:** gem sprogspecifikke metadata, så senere kørsler kan springe uændrede filer over og rapportere manglende, forældede eller strukturelt ufuldstændige oversættelser.

Oversat indhold forbliver i repositoriet, hvor det kan gennemgås, versionsstyres og opdateres sammen med kilden.

SHA-256 bruges nu til kildefiler og notebook-celler. Ved opgradering markeres oversættelser med ældre MD5-metadata som forældede én gang. Få en forhåndsvisning af de berørte filer med `translate -l "ko" -md --dry-run` før du kører en betalt oversættelsesbatch.

Sprogspecifikke metadata sporer, hvor aktuelle oversættelserne er; læs mere om [håndtering af oversættelser som versionsstyrede softwareartefakter](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## Vælg din grænseflade

| Grænseflade | Bedst til | Vejledning |
| --- | --- | --- |
| CLI | Arbejde med lokale repositories og scripts | [CLI-reference](./docs/cli.md) |
| Python API | Applikationer og tilpasset automatisering | [Python API](./docs/api.md) |
| MCP-server | Agent- og editorarbejdsgange, herunder værtsagenters oversættelse af Markdown- og notebook-dele | [MCP-server](./docs/mcp.md) |
| GitHub Actions | Repository-oversættelse i CI | [GitHub Actions](./docs/github-actions.md) |
| Container | Isolerede eller gentagelige CLI-kørsler | [Hurtig start](#container) |

### Container

Hurtig kørsel af container med Bash eller Zsh:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

Hurtig kørsel af container med PowerShell:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Fremhævet af Microsoft

- **Microsofts serie The Future of AI:** [Lås op for globalt samarbejde med Co-op Translator: Automatiser oversættelse af Markdown og billeder med Azure AI Foundry](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Læs hos Microsoft:** [Gør flersproget indhold tilgængeligt med Co-op Translator: Et casestudie af Phi-3 Cookbook](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [Mestre flere sprog: Dyk ned i Co-op Translator med Azure](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Læs hos Microsoft: Co-op Translator og Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## Casestudier og tekniske dybdegående artikler

### Casestudier

- [Automatiser oversættelse af Markdown og billeder med Co-op Translator: Casestudie af Phi-3 Cookbook](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [Oversættelse af AI- og ML-pensum for begyndere på under én dag](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### Tekniske dybdegående artikler

- [Gentænkning af dokumentationsoversættelse: Behandl oversættelser som versionsstyrede softwareaktiver](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [Løsning af ødelagt Markdown i AI-oversættelser: Hærdning af en produktionspipeline](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## Dokumentation

- [Dokumentationswebsted](https://azure.github.io/co-op-translator/)
- [Vælg din arbejdsgang](./docs/workflows.md)
- [Konfiguration](./docs/configuration.md)
- [Konfiguration af Azure AI](./docs/azure-ai-setup.md)
- [CLI-reference](./docs/cli.md)
- [Python API](./docs/api.md)
- [MCP-server](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [Skabelon til README-sprog](./docs/readme-languages-template.md)
- [Understøttede sprog](./docs/supported-languages.md)
- [Fejlfinding](./docs/troubleshooting.md)

### Microsoft-specifik vejledning

> [!NOTE]
> Kun for vedligeholdere af Microsofts repositories i serien “For Beginners”.

- [Opdatering af listen over “andre kurser”](./docs/microsoft-beginners.md)

## Understøttede sprog og kloning

Co-op Translator understøtter over 50 sprog- og landekodekombinationer. Fold dette afsnit ud for at gennemse oversatte README-filer og se, hvordan du kloner repositoriet uden oversættelsesressourcer.

<details>
<summary>Se understøttede sprog og instruktioner til sparse-checkout</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabisk](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarsk](../bg/README.md) | [Burmesisk (Myanmar)](../my/README.md) | [Kinesisk (Forenklet)](../zh-CN/README.md) | [Kinesisk (Traditionelt, Hongkong)](../zh-HK/README.md) | [Kinesisk (Traditionelt, Macao)](../zh-MO/README.md) | [Kinesisk (Traditionelt, Taiwan)](../zh-TW/README.md) | [Kroatisk](../hr/README.md) | [Tjekkisk](../cs/README.md) | [Dansk](./README.md) | [Hollandsk](../nl/README.md) | [Estisk](../et/README.md) | [Finsk](../fi/README.md) | [Fransk](../fr/README.md) | [Tysk](../de/README.md) | [Græsk](../el/README.md) | [Hebraisk](../he/README.md) | [Hindi](../hi/README.md) | [Ungarsk](../hu/README.md) | [Indonesisk](../id/README.md) | [Italiensk](../it/README.md) | [Japansk](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Koreansk](../ko/README.md) | [Litauisk](../lt/README.md) | [Malajisk](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepalesisk](../ne/README.md) | [Nigeriansk pidgin](../pcm/README.md) | [Norsk](../no/README.md) | [Persisk (Farsi)](../fa/README.md) | [Polsk](../pl/README.md) | [Portugisisk (Brasilien)](../pt-BR/README.md) | [Portugisisk (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Rumænsk](../ro/README.md) | [Russisk](../ru/README.md) | [Serbisk (Kyrillisk)](../sr/README.md) | [Slovakisk](../sk/README.md) | [Slovensk](../sl/README.md) | [Spansk](../es/README.md) | [Swahili](../sw/README.md) | [Svensk](../sv/README.md) | [Tagalog (Filippinsk)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Tyrkisk](../tr/README.md) | [Ukrainsk](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamesisk](../vi/README.md)

> **Foretrækker du at klone lokalt??**
>
> Dette lager indeholder oversættelser til mere end 50 sprog, hvilket øger downloadstørrelsen betydeligt. Hvis du vil klone uden oversættelser, skal du bruge sparse checkout:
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
> Så får du alt, hvad du skal bruge for at gennemføre kurset, med en meget hurtigere download.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## Bidrag

Kan du et sprog og har bemærket et problem med en oversættelse? [Giv dit første bidrag uden at programmere](./CONTRIBUTING.md#your-first-contribution-no-coding-required) ved at dele et eksempel eller gennemgå et foreslået rettelsesforslag.

Se [CONTRIBUTING.md](./CONTRIBUTING.md) for oplysninger om udviklingsopsætning, kodningskonventioner og pull requests.

[![Bidragydere til co-op-translator](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## Adfærdskodeks

Dette projekt har tilsluttet sig [Microsofts adfærdskodeks for open source](https://opensource.microsoft.com/codeofconduct/).
Du kan få flere oplysninger i [Ofte stillede spørgsmål om adfærdskodekset](https://opensource.microsoft.com/codeofconduct/faq/) eller kontakte [opencode@microsoft.com](mailto:opencode@microsoft.com) med yderligere spørgsmål eller kommentarer.

## Ansvarlig AI

Microsoft er engageret i at hjælpe vores kunder med at bruge vores AI-produkter ansvarligt, dele vores erfaringer og opbygge tillidsbaserede partnerskaber gennem værktøjer som gennemsigtighedsnotater og konsekvensvurderinger. Mange af disse ressourcer findes [https://aka.ms/RAI](https://aka.ms/RAI).
Microsofts tilgang til ansvarlig AI bygger på vores AI-principper om retfærdighed, pålidelighed og sikkerhed, privatliv og sikkerhed, inklusion, gennemsigtighed og ansvarlighed.

Storskalamodeller til naturligt sprog, billeder og tale – som dem, der bruges i dette eksempel – kan potentielt opføre sig på måder, der er urimelige, upålidelige eller stødende, og dermed forårsage skade. Se venligst [Gennemsigtighedsnotatet for Azure OpenAI-tjenesten](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) for at blive informeret om risici og begrænsninger.

Den anbefalede tilgang til at mindske disse risici er at inkludere et sikkerhedssystem i din arkitektur, som kan registrere og forhindre skadelig adfærd. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) giver et uafhængigt lag af beskyttelse, der kan registrere skadeligt indhold, som er genereret af brugere eller AI, i applikationer og tjenester. Azure AI Content Safety omfatter API'er til tekst og billeder, som gør det muligt at registrere skadeligt materiale. Vi tilbyder også et interaktivt Content Safety Studio, hvor du kan se, udforske og afprøve eksempelkode til registrering af skadeligt indhold på tværs af forskellige modaliteter. Følgende [vejledninger til hurtig start](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) viser dig, hvordan du sender forespørgsler til tjenesten.

Et andet aspekt, der skal tages i betragtning, er applikationens samlede ydeevne. I applikationer med flere modaliteter og modeller betyder ydeevne, at systemet fungerer, som du og dine brugere forventer, herunder at det ikke genererer skadelige output. Det er vigtigt at vurdere den samlede applikations ydeevne ved hjælp af [målinger af genereringskvalitet, risiko og sikkerhed](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

Du kan evaluere din AI-applikation i dit udviklingsmiljø ved hjælp af [prompt flow SDK](https://microsoft.github.io/promptflow/index.html). Uanset om du bruger et testdatasæt eller et mål, måles genereringerne fra din generative AI-applikation kvantitativt med indbyggede evaluatorer eller brugerdefinerede evaluatorer efter eget valg. Følg [vejledningen til hurtig start](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk), hvis du vil komme i gang med at bruge prompt flow SDK til at evaluere dit system. Når du har kørt en evalueringskørsel, kan du [visualisere resultaterne i Azure AI Studio](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## Varemærker

Dette projekt kan indeholde varemærker eller logoer for projekter, produkter eller tjenester. Autoriseret brug af Microsofts
varemærker eller logoer er underlagt og skal følge
[Microsofts retningslinjer for varemærker og branding](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
Brug af Microsofts varemærker eller logoer i ændrede versioner af dette projekt må ikke skabe forvirring eller antyde, at Microsoft står bag projektet.
Enhver brug af tredjepartsvaremærker eller -logoer er underlagt de pågældende tredjeparters politikker.

## Få hjælp

Hvis du oplever problemer med projektet, kan du oprette en [GitHub-issue](https://github.com/Azure/co-op-translator/issues). Hvis du har spørgsmål om udvikling af AI-applikationer, kan du bruge Microsoft Foundry-fællesskabets kanaler:

[![Microsoft Foundry på Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Microsoft Foundry-udviklerforum](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)
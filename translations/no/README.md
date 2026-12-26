# Co-op Translator

Hold GitHub-dokumentasjon på flere språk oppdatert etter hvert som kilden utvikler seg.

Co-op Translator oppdager endringer i kildeinnholdet, oppdaterer utdaterte oversettelser og bevarer lenker og struktur i Markdown, Jupyter-notatbøker og bilder.

**Bruk en AI-agent?** Installer [Co-op Translator-ferdigheten](./docs/agents.md) for å oversette dokumentasjon i repositoriet, synkronisere endrede filer og gjennomgå resultatene. Bruk den når flere språk, lenkede dokumenter eller gjentatte oppdateringer krever en arbeidsflyt som kan gjentas.

Oversett Markdown og notatbøker med **Azure OpenAI, OpenAI eller Anthropic**. Som standard oversettes bilder med **GPT-6.1 Terra på Azure OpenAI**. Den leser og oversetter tekst i én forespørsel, og den eksisterende gjengiveren plasserer den deretter på originalbildet. [Konfigurer Terra eller velg Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Når legitimasjon for Document Intelligence er konfigurert, forsøkes et ugyldig Azure OpenAI-bildesvar på nytt for det aktuelle bildet og språket, ved hjelp av separat OCR og tekstoversettelse.

> [!WARNING]
> **Oppgradering fra 0.24.x** — Når ingen bildeleverandør er valgt, sender bildekjøringer nå hele bildet til Azure OpenAI. Konfigurer Terra-distribusjonen før du oppgraderer, eller angi `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` for separat OCR. Hvis du midlertidig vil beholde den forrige leverandøren, angir du `azure_computer_vision` uttrykkelig. Microsoft vil [avvikle Image Analysis 4.0 25. september 2028](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). Kjøringer som bare behandler tekst, påvirkes ikke.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Python-pakke](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![Container: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![Lisens: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![Nedlastinger per måned](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[Kom i gang](#get-started)** · **[Se ekte repositorier](#see-co-op-translator-in-real-repositories)** · **[Les dokumentasjonen](https://azure.github.io/co-op-translator/)**

## Se resultatet, og prøv det deretter

Se Co-op Translator i bruk i **AI-agenter for nybegynnere**: den samme README-delen på engelsk og koreansk.

| Engelsk | Koreansk |
| --- | --- |
| [![Engelsk README: Kom i gang](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![Koreansk README: Kom i gang](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[Engelsk kilde](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [Koreansk oversettelse](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[Prøv det lille oversettelseseksemplet](./docs/first-translation.md)**: forhåndsvis to Markdown-filer uten legitimasjon, oversett dem, rediger kilden, og undersøk forskjellene i oversettelsen og gjennomgangsresultatene.

CLI-en oppdaterer endrede filer og hopper over uendrede oversettelser.

**Redigere oversettelser manuelt?** Når kilden endres, oversetter standardarbeidsflytene i CLI og Actions hele den berørte filen på nytt, og kan overskrive teksten din. Gjennomgå hver oppdatering før sammenslåing. Hvis du vil bevare godkjente menneskelige endringer på Markdown-blokknivå, kreves en valgfri [leverandør for oversettelsestilstand i Python API](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Python-integrasjoner kan velge en separat [Azure-distribusjon for gjenoppretting av Markdown](./docs/api.md#configure-markdown-recovery-models).

## Hvorfor Co-op Translator?

Oversettelsen er ikke ferdig når en modell returnerer tekst. Dokumentasjon i et repositorium må forbli fullstendig, lett å navigere i og synkronisert etter hver kildeendring.

| Problem | Slik hjelper Co-op Translator |
| --- | --- |
| Kildeinnholdet endres stadig | Kildehashverdier og språkspesifikke metadata identifiserer utdaterte filer og hopper over uendrede oversettelser. |
| Lange dokumenter får ikke plass i ett pålitelig modelsvar | Markdown deles inn i håndterbare deler, med nytt forsøk og ny oppdeling for deler som mislykkes. |
| Modeller kan endre Markdown-struktur eller mål for lenker | Strukturkontroller og parserbasert beskyttelse bevarer Markdown-URL-er, kode og Markdown-struktur. |
| Lenker må følge det oversatte repositorietreet | Relative lenker for Markdown, notatbøker, bilder og README-filer skrives om for `translations/<lang>/...`. |
| Et repositorium inneholder mer enn løpende tekst | Én arbeidsflyt kan håndtere Markdown, Jupyter-notatbøker, tekst i bilder og gjennomgang på repositorienivå. |

## Se Co-op Translator i ekte repositorier

Co-op Translator har blitt brukt i Microsofts læringsrepositorier med åpen kildekode, som kombinerer leksjoner, kodeeksempler, lenker, notatbøker og støttemateriale.

| Repositorium | Oversettelser |
| --- | --- |
| [AI-agenter for nybegynnere](https://github.com/microsoft/ai-agents-for-beginners) | [Bla gjennom oversettelser](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generativ AI for nybegynnere](https://github.com/microsoft/generative-ai-for-beginners) | [Bla gjennom oversettelser](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP for nybegynnere](https://github.com/microsoft/mcp-for-beginners) | [Bla gjennom oversettelser](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Utforsk flere flerspråklige Microsoft-læringsrepositorier</summary>

- [LangChain4j for nybegynnere](https://github.com/microsoft/LangChain4j-for-Beginners)
- [AZD for nybegynnere](https://github.com/microsoft/AZD-for-beginners)
- [Edge AI for nybegynnere](https://github.com/microsoft/edgeai-for-beginners)
- [Bygging av AI-agenter fra grunnen av til produksjon](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [MCP Server and PostgreSQL Sample - Retail Sales Analysis](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [Generativ AI for nybegynnere med .NET](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [Generativ AI for nybegynnere med Java](https://github.com/microsoft/generative-ai-for-beginners-java)
- [Maskinlæring for nybegynnere](https://aka.ms/ml-beginners)
- [Datavitenskap for nybegynnere](https://aka.ms/datascience-beginners)
- [AI for nybegynnere](https://aka.ms/ai-beginners)
- [Cybersikkerhet for nybegynnere](https://github.com/microsoft/Security-101)
- [Webutvikling for nybegynnere](https://aka.ms/webdev-beginners)
- [IoT for nybegynnere](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## Kom i gang

Installer Co-op Translator og forhåndsvis arbeidet uten å konfigurere legitimasjon for leverandører:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

Konfigurer [legitimasjon for Azure OpenAI, OpenAI eller Anthropic](./docs/configuration.md), og kjør deretter oversettelsen og den deterministiske gjennomgangen:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

For første kjøring kan du begynne med [Velg arbeidsflyten din](./docs/workflows.md). Den sammenligner lokal oversettelse, Python-automatisering, GitHub Actions, containere og integrasjon med agenter eller redigeringsprogrammer.

For dokumentasjonsnettsteder med en egendefinert oversettelsesmappe bruker du
`translate -r docs --translations-dir i18n -l "ko" -md` for å skrive til
`docs/i18n/ko/`. Se [CLI-referansen](./docs/cli.md#common-examples) for regler for filbaner.

For større tekstmengder bruker du `translate -l "ko ja" -md --concurrency 4` for å behandle opptil fire oversettelser av filer og/språk samtidig. Standardverdien er én. Se [samtidighet for tekst](./docs/cli.md#text-concurrency) for omfang og bruk.

Vil du ha en pull-forespørsel med oversettelse først? Følg [Din første pull-forespørsel med README-oversettelse](./docs/github-actions.md#your-first-readme-translation-pr): velg ett språk, forhåndsvis arbeidet, og generer og gjennomgå deretter en README-oversettelse før sammenslåing. Det er ikke nødvendig å konfigurere noen bildetjeneste.

## Slik fungerer det

1. **Planlegg:** skann repositoriet, standardiser språkkoder, og identifiser nytt eller utdatert kildeinnhold.
2. **Oversett:** behandle Markdown, celler i notatbøker og bildetekst med konfigurerte leverandører. MCP-vertsagenter kan oversette Markdown- og notatbokdeler.
3. **Bevar strukturen:** beskytt kode og URL-mål, og skriv deretter om relative baner slik at de følger det oversatte repositorietreet.
4. **Spor og gjennomgå:** lagre språkspesifikke metadata slik at senere kjøringer kan hoppe over uendrede filer og rapportere manglende, utdaterte eller strukturelt ufullstendige oversettelser.

Oversatt innhold forblir i repositoriet, der det kan gjennomgås, versjoneres og oppdateres sammen med kilden.

Kildefiler og celler i notatbøker bruker nå SHA-256. Ved oppgradering merker eldre MD5-metadata oversettelser som utdaterte én gang. Forhåndsvis de berørte filene med `translate -l "ko" -md --dry-run` før du kjører en betalt oversettelsesjobb.

Språkspesifikke metadata holder oversikt over hvor oppdaterte oversettelsene er; les mer om [å håndtere oversettelser som versjonerte programvareartefakter](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## Velg grensesnitt

| Grensesnitt | Best egnet for | Veiledning |
| --- | --- | --- |
| CLI | Lokalt arbeid med repositorier og skript | [CLI-referanse](./docs/cli.md) |
| Python API | Applikasjoner og egendefinert automatisering | [Python API](./docs/api.md) |
| MCP-server | Arbeidsflyter for agenter og redigeringsprogrammer, inkludert oversettelse av Markdown- og notatbokdeler med vertsagenter | [MCP-server](./docs/mcp.md) |
| GitHub Actions | Oversettelse av repositorier i CI | [GitHub Actions](./docs/github-actions.md) |
| Container | Isolerte eller repeterbare CLI-kjøringer | [Hurtigstart](#container) |

### Container

Hurtigstart for containere med Bash eller Zsh:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

Hurtigstart for containere med PowerShell:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Omtalt av Microsoft

- **Microsofts serie «The Future of AI»:** [Lås opp globalt samarbeid med Co-op Translator: Automatiser oversettelse av Markdown og bilder med Azure AI Foundry](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Åpne hos Microsoft:** [Gjør flerspråklig tilgjengelighet mulig med Co-op Translator: En casestudie av Phi-3 Cookbook](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [Bli en mester i flerspråklighet: Utforsk Co-op Translator med Azure](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Åpne hos Microsoft: Co-op Translator og Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## Casestudier og grundige tekniske artikler

### Casestudier

- [Automatiser oversettelse av Markdown og bilder med Co-op Translator: Casestudie av Phi-3 Cookbook](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [Oversett læreplanene AI og ML for nybegynnere på mindre enn én dag](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### Grundige tekniske artikler

- [Nytenkning rundt dokumentasjonsoversettelse: Behandle oversettelser som versjonerte programvareverdier](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [Reparer ødelagt Markdown i AI-oversettelser: Styrk en produksjonspipeline](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## Dokumentasjon

- [Dokumentasjonsnettsted](https://azure.github.io/co-op-translator/)
- [Velg arbeidsflyten din](./docs/workflows.md)
- [Konfigurasjon](./docs/configuration.md)
- [Oppsett av Azure AI](./docs/azure-ai-setup.md)
- [CLI-referanse](./docs/cli.md)
- [Python API](./docs/api.md)
- [MCP-server](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [Mal for README-språk](./docs/readme-languages-template.md)
- [Språk som støttes](./docs/supported-languages.md)
- [Feilsøking](./docs/troubleshooting.md)

### Microsoft-spesifikk veiledning

> [!NOTE]
> Kun for vedlikeholdere av Microsoft-repositoriene «For Beginners».

- [Oppdatere listen over «andre kurs»](./docs/microsoft-beginners.md)

## Språk som støttes og kloning

Co-op Translator støtter over 50 språk- og lokalkoder. Utvid denne delen for å bla gjennom oversatte README-filer og se hvordan du kloner repositoriet uten oversettelsesressurser.

<details>
<summary>Vis språk som støttes og instruksjoner for sparse-checkout</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabisk](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarsk](../bg/README.md) | [Burmesisk (Myanmar)](../my/README.md) | [Kinesisk (Forenklet)](../zh-CN/README.md) | [Kinesisk (Tradisjonell, Hongkong)](../zh-HK/README.md) | [Kinesisk (Tradisjonell, Macao)](../zh-MO/README.md) | [Kinesisk (Tradisjonell, Taiwan)](../zh-TW/README.md) | [Kroatisk](../hr/README.md) | [Tsjekkisk](../cs/README.md) | [Dansk](../da/README.md) | [Nederlandsk](../nl/README.md) | [Estisk](../et/README.md) | [Finsk](../fi/README.md) | [Fransk](../fr/README.md) | [Tysk](../de/README.md) | [Gresk](../el/README.md) | [Hebraisk](../he/README.md) | [Hindi](../hi/README.md) | [Ungarsk](../hu/README.md) | [Indonesisk](../id/README.md) | [Italiensk](../it/README.md) | [Japansk](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Koreansk](../ko/README.md) | [Litauisk](../lt/README.md) | [Malayisk](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigeriansk pidgin](../pcm/README.md) | [Norsk](./README.md) | [Persisk (Farsi)](../fa/README.md) | [Polsk](../pl/README.md) | [Portugisisk (Brasil)](../pt-BR/README.md) | [Portugisisk (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Rumensk](../ro/README.md) | [Russisk](../ru/README.md) | [Serbisk (Kyrillisk)](../sr/README.md) | [Slovakisk](../sk/README.md) | [Slovensk](../sl/README.md) | [Spansk](../es/README.md) | [Swahili](../sw/README.md) | [Svensk](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Tyrkisk](../tr/README.md) | [Ukrainsk](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamesisk](../vi/README.md)

> **Foretrekker å klone lokalt?**
>
> Dette repositoriet inneholder oversettelser til mer enn 50 språk, noe som øker nedlastingsstørrelsen betydelig. Hvis du vil klone uten oversettelsene, bruker du sparse checkout:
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
> Da får du alt du trenger for å fullføre kurset, med en mye raskere nedlasting.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## Bidra

Kan du et språk og har oppdaget et oversettelsesproblem? [Gi ditt første bidrag uten å kode](./CONTRIBUTING.md#your-first-contribution-no-coding-required) ved å dele et eksempel eller gjennomgå et foreslått rettingsforslag.

Se [CONTRIBUTING.md](./CONTRIBUTING.md) for informasjon om utviklingsoppsett, kodekonvensjoner og hvordan du sender inn en pull-forespørsel.

[![bidragsyterne til co-op-translator](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## Retningslinjer for god oppførsel

Dette prosjektet har sluttet seg til [Microsofts retningslinjer for god oppførsel for åpen kildekode](https://opensource.microsoft.com/codeofconduct/).
Hvis du vil ha mer informasjon, kan du se [vanlige spørsmål om retningslinjene for god oppførsel](https://opensource.microsoft.com/codeofconduct/faq/) eller kontakte [opencode@microsoft.com](mailto:opencode@microsoft.com) hvis du har flere spørsmål eller kommentarer.

## Ansvarlig KI

Microsoft er opptatt av å hjelpe kundene med å bruke KI-produktene våre på en ansvarlig måte, dele erfaringene våre og bygge tillitsbaserte partnerskap gjennom verktøy som åpenhetsnotater og konsekvensvurderinger. Mange av disse ressursene finnes på [https://aka.ms/RAI](https://aka.ms/RAI).
Microsofts tilnærming til ansvarlig KI bygger på KI-prinsippene våre om rettferdighet, pålitelighet og sikkerhet, personvern og trygghet, inkludering, åpenhet og ansvarlighet.

Storskalamodeller for naturlig språk, bilder og tale – som modellene som brukes i dette eksemplet – kan potensielt oppføre seg på måter som er urettferdige, upålitelige eller støtende, og dermed forårsake skade. Se [åpenhetsnotatet for Azure OpenAI-tjenesten](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) for informasjon om risikoer og begrensninger.

Den anbefalte tilnærmingen for å redusere disse risikoene er å inkludere et sikkerhetssystem i arkitekturen som kan oppdage og forhindre skadelig atferd. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) gir et uavhengig beskyttelseslag som kan oppdage skadelig innhold generert av brukere og KI i applikasjoner og tjenester. Azure AI Content Safety omfatter tekst- og bilde-API-er som gjør det mulig å oppdage skadelig materiale. Vi har også et interaktivt Content Safety Studio der du kan se, utforske og prøve eksempelkode for å oppdage skadelig innhold på tvers av ulike modaliteter. Følgende [hurtigstartdokumentasjon](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) viser deg hvordan du sender forespørsler til tjenesten.

Et annet aspekt det er viktig å ta hensyn til, er den samlede ytelsen til applikasjonen. For applikasjoner med flere modaliteter og modeller betyr ytelse at systemet fungerer slik du og brukerne forventer, også når det gjelder å unngå skadelige resultater. Det er viktig å vurdere ytelsen til hele applikasjonen ved hjelp av [målinger av genereringskvalitet, risiko og sikkerhet](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

Du kan evaluere KI-applikasjonen i utviklingsmiljøet ved hjelp av [prompt flow SDK](https://microsoft.github.io/promptflow/index.html). Med et testdatasett eller et mål måles resultatene fra den generative KI-applikasjonen kvantitativt ved hjelp av innebygde evalueringer eller egendefinerte evalueringer du velger. Hvis du vil komme i gang med prompt flow SDK for å evaluere systemet, kan du følge [hurtigstartveiledningen](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). Når du har kjørt en evaluering, kan du [visualisere resultatene i Azure AI Studio](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## Varemerker

Dette prosjektet kan inneholde varemerker eller logoer for prosjekter, produkter eller tjenester. Autorisert bruk av Microsoft
varemerker eller logoer er underlagt og må følge
[Microsofts retningslinjer for varemerker og merkevarebruk](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
Bruk av Microsofts varemerker eller logoer i endrede versjoner av dette prosjektet må ikke føre til forvirring eller antyde at Microsoft støtter prosjektet.
All bruk av tredjeparts varemerker eller logoer er underlagt retningslinjene til de respektive tredjepartene.

## Få hjelp

Hvis du har problemer med prosjektet, kan du opprette en [GitHub-sak](https://github.com/Azure/co-op-translator/issues). Hvis du har spørsmål om utvikling av KI-applikasjoner, kan du bruke Microsoft Foundry-fellesskapets kanaler:

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Microsoft Foundry-utviklerforum](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)
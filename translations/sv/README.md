# Co-op Translator

Håll flerspråkig GitHub-dokumentation uppdaterad i takt med att källan utvecklas.

Co-op Translator upptäcker ändrat källinnehåll, uppdaterar inaktuella översättningar och bevarar länkarna och strukturen i Markdown, Jupyter-anteckningsböcker och bilder.

**Använda en AI-agent?** Installera [Co-op Translator-färdigheten](./docs/agents.md) för att översätta dokumentation i kodförråd, synkronisera ändrade filer och granska resultaten. Använd den när flera språk, länkade dokument eller återkommande uppdateringar kräver ett repeterbart arbetsflöde.

Översätt Markdown och anteckningsböcker med **Azure OpenAI, OpenAI eller Anthropic**. Bildöversättning använder som standard **GPT-6.1 Terra på Azure OpenAI**. Den läser och översätter text i en enda begäran, och den befintliga renderaren placerar den sedan på originalbilden. [Konfigurera Terra eller välj Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

När autentiseringsuppgifter för Document Intelligence har konfigurerats görs ett nytt försök för bilden och språket med separat OCR och textöversättning om Azure OpenAI returnerar ett ogiltigt bildsvar.

> [!WARNING]
> **Uppgradera från 0.24.x** — Om ingen bildprovider har valts skickar bildkörningar nu hela bilden till Azure OpenAI. Konfigurera din Terra-distribution innan du uppgraderar, eller ange `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` för separat OCR. Om du tillfälligt vill behålla den tidigare providern anger du `azure_computer_vision` uttryckligen. Microsoft kommer att [ta Image Analysis 4.0 ur bruk den 25 september 2028](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). Endast textbaserade körningar påverkas inte.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Python-paket](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![Container: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![Licens: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![Nedladdningar per månad](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[Kom igång](#get-started)** · **[Se verkliga kodförråd](#see-co-op-translator-in-real-repositories)** · **[Läs dokumentationen](https://azure.github.io/co-op-translator/)**

## Se resultatet och prova sedan

Se Co-op Translator i användning i **AI-agenter för nybörjare**: samma README-avsnitt på engelska och koreanska.

| Engelska | Koreanska |
| --- | --- |
| [![Engelsk README: Kom igång](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![Koreansk README: Kom igång](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[Engelsk källtext](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [Koreansk översättning](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[Prova det lilla översättningsexemplet](./docs/first-translation.md)**: förhandsgranska två Markdown-filer utan autentiseringsuppgifter, översätt dem, redigera källan och granska översättningsskillnaderna och granskningsresultaten.

CLI uppdaterar ändrade filer och hoppar över oförändrade översättningar.

**Redigera översättningar manuellt?** När källan ändras översätter standardarbetsflödena för CLI och Actions hela den berörda filen på nytt och kan skriva över din formulering. Granska varje uppdatering innan sammanslagning. Om godkända mänskliga ändringar ska bevaras på Markdown-blocknivå krävs en valfri [provider för översättningstillstånd i Python API](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Python-integreringar kan välja en separat [Azure-distribution för Markdown-återställning](./docs/api.md#configure-markdown-recovery-models).

## Varför Co-op Translator?

Översättningen är inte färdig när en modell returnerar text. Dokumentation i kodförråd måste förbli komplett, lätt att navigera och synkroniserad efter varje källändring.

| Problem | Så hjälper Co-op Translator |
| --- | --- |
| Källinnehållet ändras hela tiden | Källhashar och språkomfattande metadata identifierar inaktuella filer och hoppar över oförändrade översättningar. |
| Långa dokument ryms inte i ett enda tillförlitligt modellsvar | Markdown delas upp i hanterbara delar, med nya försök och omindelning för avsnitt som misslyckas. |
| Modeller kan ändra Markdown-struktur eller länkmål | Strukturkontroller och parserbaserat skydd bevarar Markdown-URL:er, kod och Markdown-struktur. |
| Länkar måste följa det översatta kodförrådets trädstruktur | Relativa länkar för Markdown, anteckningsböcker, bilder och README-filer skrivs om för `translations/<lang>/...`. |
| Ett kodförråd innehåller mer än löptext | Ett arbetsflöde kan hantera Markdown, Jupyter-anteckningsböcker, bildtext och granskning på kodförrådsnivå. |

## Se Co-op Translator i verkliga kodförråd

Co-op Translator har använts i Microsofts inlärningskodförråd med öppen källkod, som kombinerar lektioner, kodexempel, länkar, anteckningsböcker och stödmaterial.

| Kodförråd | Översättningar |
| --- | --- |
| [AI-agenter för nybörjare](https://github.com/microsoft/ai-agents-for-beginners) | [Bläddra bland översättningar](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generativ AI för nybörjare](https://github.com/microsoft/generative-ai-for-beginners) | [Bläddra bland översättningar](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP för nybörjare](https://github.com/microsoft/mcp-for-beginners) | [Bläddra bland översättningar](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Utforska fler flerspråkiga Microsoft-inlärningskodförråd</summary>

- [LangChain4j för nybörjare](https://github.com/microsoft/LangChain4j-for-Beginners)
- [AZD för nybörjare](https://github.com/microsoft/AZD-for-beginners)
- [Edge AI för nybörjare](https://github.com/microsoft/edgeai-for-beginners)
- [Bygga AI-agenter från grunden till produktion](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [MCP-server och PostgreSQL-exempel – analys av detaljhandelns försäljning](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [Generativ AI för nybörjare med .NET](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [Generativ AI för nybörjare med Java](https://github.com/microsoft/generative-ai-for-beginners-java)
- [Maskininlärning för nybörjare](https://aka.ms/ml-beginners)
- [Datavetenskap för nybörjare](https://aka.ms/datascience-beginners)
- [AI för nybörjare](https://aka.ms/ai-beginners)
- [Cybersäkerhet för nybörjare](https://github.com/microsoft/Security-101)
- [Webbutveckling för nybörjare](https://aka.ms/webdev-beginners)
- [Sakernas internet för nybörjare](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## Kom igång

Installera Co-op Translator och förhandsgranska arbetet utan att konfigurera provideruppgifter:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

Konfigurera [autentiseringsuppgifter för Azure OpenAI, OpenAI eller Anthropic](./docs/configuration.md), kör sedan översättningen och den deterministiska granskningen:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Börja med följande vid den första körningen [Välj ditt arbetsflöde](./docs/workflows.md). Här jämförs lokal översättning, Python-automatisering, GitHub Actions, containrar och integrering med agenter eller redigerare.

För dokumentationswebbplatser med en anpassad översättningsmapp använder du
`translate -r docs --translations-dir i18n -l "ko" -md` för att skriva till
`docs/i18n/ko/`. Se [CLI-referensen](./docs/cli.md#common-examples) för regler för sökvägar.

För större textmängder använder du `translate -l "ko ja" -md --concurrency 4` för att bearbeta upp till fyra fil-/språköversättningar samtidigt. Standardvärdet är ett. Se [textparallellitet](./docs/cli.md#text-concurrency) för omfattning och användning.

Vill du först skapa en pull-begäran för översättningen? Följ [Din första pull-begäran för README-översättning](./docs/github-actions.md#your-first-readme-translation-pr): välj ett språk, förhandsgranska arbetet och skapa och granska sedan en README-översättning innan sammanslagning. Ingen konfiguration av bildtjänster krävs.

## Så fungerar det

1. **Planera:** genomsök kodförrådet, standardisera språkkoder och identifiera nytt eller inaktuellt källinnehåll.
2. **Översätt:** bearbeta Markdown, celler i anteckningsböcker och bildtext med konfigurerade providrar. MCP-värdagenter kan översätta Markdown- och anteckningsboksdelar.
3. **Bevara strukturen:** skydda kod och URL-mål och skriv sedan om relativa sökvägar för det översatta kodförrådets trädstruktur.
4. **Spåra och granska:** spara språkomfattande metadata så att senare körningar kan hoppa över oförändrade filer och rapportera saknade, inaktuella eller strukturellt ofullständiga översättningar.

Översatt innehåll finns kvar i kodförrådet, där det kan granskas, versionshanteras och uppdateras tillsammans med källan.

Källfiler och celler i anteckningsböcker använder nu SHA-256. Vid uppgradering markeras översättningar med äldre MD5-metadata som inaktuella en gång. Förhandsgranska berörda filer med `translate -l "ko" -md --dry-run` innan du kör en betald översättningsbatch.

Språkomfattande metadata håller reda på översättningarnas aktualitet; läs mer om [att hantera översättningar som versionshanterade programvaruartefakter](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## Välj gränssnitt

| Gränssnitt | Passar bäst för | Guide |
| --- | --- | --- |
| CLI | Lokalt arbete i kodförråd och skript | [CLI-referens](./docs/cli.md) |
| Python API | Program och anpassad automatisering | [Python API](./docs/api.md) |
| MCP-server | Agent- och redigeringsarbetsflöden, inklusive värdagenters översättning av Markdown- och anteckningsboksdelar | [MCP-server](./docs/mcp.md) |
| GitHub Actions | Översättning av kodförråd i CI | [GitHub Actions](./docs/github-actions.md) |
| Container | Isolerade eller repeterbara CLI-körningar | [Snabbkörning](#container) |

### Container

Snabbkörning av container med Bash eller Zsh:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

Snabbkörning av container med PowerShell:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Uppmärksammad av Microsoft

- **Microsofts serie The Future of AI:** [Möjliggör globalt samarbete med Co-op Translator: automatisera Markdown- och bildöversättningar med Azure AI Foundry](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Läs hos Microsoft:** [Tillgänglighet på flera språk med Co-op Translator: en fallstudie om Phi-3 Cookbook](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [Bemästra flerspråkighet: upptäck Co-op Translator med Azure](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Läs hos Microsoft: Co-op Translator och Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## Fallstudier och tekniska djupdykningar

### Fallstudier

- [Automatisera Markdown- och bildöversättningar med Co-op Translator: fallstudie om Phi-3 Cookbook](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [Översätta läroplaner för AI och maskininlärning för nybörjare på mindre än en dag](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### Tekniska djupdykningar

- [Nytt perspektiv på dokumentationsöversättning: behandla översättningar som versionshanterade programvarutillgångar](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [Åtgärda trasig Markdown i AI-översättningar: stärk en produktionspipeline](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## Dokumentation

- [Dokumentationswebbplats](https://azure.github.io/co-op-translator/)
- [Välj ditt arbetsflöde](./docs/workflows.md)
- [Konfiguration](./docs/configuration.md)
- [Konfigurera Azure AI](./docs/azure-ai-setup.md)
- [CLI-referens](./docs/cli.md)
- [Python API](./docs/api.md)
- [MCP-server](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [Mall för README-språk](./docs/readme-languages-template.md)
- [Språk som stöds](./docs/supported-languages.md)
- [Felsökning](./docs/troubleshooting.md)

### Microsoft-specifik guide

> [!NOTE]
> Endast för underhållare av Microsofts kodförråd “For Beginners”.

- [Uppdatera listan över ”övriga kurser”](./docs/microsoft-beginners.md)

## Språk som stöds och kloning

Co-op Translator stöder över 50 språk- och språkområdeskoder. Expandera det här avsnittet om du vill bläddra bland översatta README-filer och se hur du klonar kodförrådet utan översättningstillgångar.

<details>
<summary>Visa språk som stöds och anvisningar för sparse checkout</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabiska](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgariska](../bg/README.md) | [Burmesiska (Myanmar)](../my/README.md) | [Kinesiska (Förenklad)](../zh-CN/README.md) | [Kinesiska (Traditionell, Hongkong)](../zh-HK/README.md) | [Kinesiska (Traditionell, Macao)](../zh-MO/README.md) | [Kinesiska (Traditionell, Taiwan)](../zh-TW/README.md) | [Kroatiska](../hr/README.md) | [Tjeckiska](../cs/README.md) | [Danska](../da/README.md) | [Nederländska](../nl/README.md) | [Estniska](../et/README.md) | [Finska](../fi/README.md) | [Franska](../fr/README.md) | [Tyska](../de/README.md) | [Grekiska](../el/README.md) | [Hebreiska](../he/README.md) | [Hindi](../hi/README.md) | [Ungerska](../hu/README.md) | [Indonesiska](../id/README.md) | [Italienska](../it/README.md) | [Japanska](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Koreanska](../ko/README.md) | [Litauiska](../lt/README.md) | [Malajiska](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigeriansk pidgin](../pcm/README.md) | [Norska](../no/README.md) | [Persiska (Farsi)](../fa/README.md) | [Polska](../pl/README.md) | [Portugisiska (Brasilien)](../pt-BR/README.md) | [Portugisiska (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Rumänska](../ro/README.md) | [Ryska](../ru/README.md) | [Serbiska (Kyrillisk)](../sr/README.md) | [Slovakiska](../sk/README.md) | [Slovenska](../sl/README.md) | [Spanska](../es/README.md) | [Swahili](../sw/README.md) | [Svenska](./README.md) | [Tagalog (Filippinska)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thailändska](../th/README.md) | [Turkiska](../tr/README.md) | [Ukrainska](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamesiska](../vi/README.md)

> **Föredrar du att klona lokalt??**
>
> Det här kodarkivet innehåller översättningar till över 50 språk, vilket ökar nedladdningens storlek avsevärt. Om du vill klona utan översättningar använder du sparse checkout:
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
> Då får du allt du behöver för att genomföra kursen, med en mycket snabbare nedladdning.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## Bidra

Kan du ett språk och har upptäckt ett översättningsproblem? [Gör ditt första bidrag utan att koda](./CONTRIBUTING.md#your-first-contribution-no-coding-required) genom att dela ett exempel eller granska ett föreslaget rättningsförslag.

Se [CONTRIBUTING.md](./CONTRIBUTING.md) för information om utvecklingsmiljö, kodningskonventioner och pull requests.

[![medverkande till co-op-translator](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## Uppförandekod

Det här projektet har antagit [Microsofts uppförandekod för öppen källkod](https://opensource.microsoft.com/codeofconduct/).
Mer information finns i [vanliga frågor om uppförandekoden](https://opensource.microsoft.com/codeofconduct/faq/) eller kontakta [opencode@microsoft.com](mailto:opencode@microsoft.com) om du har fler frågor eller kommentarer.

## Ansvarsfull AI

Microsoft har åtagit sig att hjälpa våra kunder att använda våra AI-produkter på ett ansvarsfullt sätt, dela med sig av våra lärdomar och bygga förtroendebaserade partnerskap genom verktyg som Transparency Notes och Impact Assessments. Många av dessa resurser finns på [https://aka.ms/RAI](https://aka.ms/RAI).
Microsofts syn på ansvarsfull AI bygger på våra AI-principer om rättvisa, tillförlitlighet och säkerhet, integritet och skydd, inkludering, transparens och ansvarsskyldighet.

Storskaliga modeller för naturligt språk, bilder och tal – som de som används i det här exemplet – kan potentiellt bete sig på orättvisa, opålitliga eller stötande sätt och därmed orsaka skada. Läs [Transparency note för Azure OpenAI-tjänsten](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) för information om risker och begränsningar.

Det rekommenderade sättet att minska dessa risker är att inkludera ett säkerhetssystem i arkitekturen som kan upptäcka och förhindra skadligt beteende. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) erbjuder ett oberoende skyddslager som kan upptäcka skadligt innehåll som skapats av användare eller AI i program och tjänster. Azure AI Content Safety innehåller API:er för text och bilder som gör det möjligt att upptäcka skadligt material. Vi har också en interaktiv Content Safety Studio där du kan visa, utforska och testa exempelkod för att upptäcka skadligt innehåll i olika modaliteter. Följande [snabbstartsdokumentation](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) visar hur du skickar begäranden till tjänsten.

En annan aspekt att ta hänsyn till är programmets övergripande prestanda. I program med flera modaliteter och modeller innebär prestanda att systemet fungerar som du och användarna förväntar er, bland annat genom att inte generera skadliga resultat. Det är viktigt att utvärdera programmets övergripande prestanda med hjälp av [mått för genereringskvalitet samt risk och säkerhet](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

Du kan utvärdera ditt AI-program i utvecklingsmiljön med hjälp av [prompt flow SDK](https://microsoft.github.io/promptflow/index.html). Med en testdatauppsättning eller ett mål mäts genereringarna från ditt generativa AI-program kvantitativt med inbyggda utvärderare eller anpassade utvärderare som du själv väljer. Kom igång med att använda prompt flow SDK för att utvärdera systemet genom att följa [snabbstartsguiden](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). När du har kört en utvärdering kan du [visualisera resultaten i Azure AI Studio](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## Varumärken

Det här projektet kan innehålla varumärken eller logotyper för projekt, produkter eller tjänster. Auktoriserad användning av Microsofts
varumärken eller logotyper omfattas av och måste följa
[Microsofts riktlinjer för varumärken och varumärkesprofil](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
Användning av Microsofts varumärken eller logotyper i ändrade versioner av projektet får inte orsaka förvirring eller antyda att Microsoft står bakom projektet.
All användning av tredje parts varumärken eller logotyper omfattas av den tredje partens policyer.

## Få hjälp

Om du stöter på problem med projektet kan du skapa ett [GitHub-ärende](https://github.com/Azure/co-op-translator/issues). Om du har frågor om att bygga AI-program kan du använda Microsoft Foundrys communitykanaler:

[![Microsoft Foundry på Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Microsoft Foundry Developer Forum](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)
# Co-op Translator

Houd meertalige GitHub-documentatie actueel terwijl uw bron verandert.

Co-op Translator detecteert gewijzigde broninhoud, werkt verouderde vertalingen bij en behoudt de links en structuur van Markdown, Jupyter-notebooks en afbeeldingen.

**Een AI-agent gebruiken?** Installeer de [Co-op Translator-skill](./docs/agents.md) om repositorydocumentatie te vertalen, gewijzigde bestanden te synchroniseren en de resultaten te controleren. Gebruik deze wanneer meerdere talen, gekoppelde documenten of terugkerende updates een herhaalbare workflow vereisen.

Vertaal Markdown en notebooks met **Azure OpenAI, OpenAI of Anthropic**. Voor afbeeldingsvertaling wordt standaard **GPT-6.1 Terra op Azure OpenAI**. gebruikt. Deze leest en vertaalt tekst in één verzoek, waarna de bestaande renderer de tekst op de oorspronkelijke afbeelding plaatst. [Configureer Terra of kies Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Als Document Intelligence-referenties zijn geconfigureerd, wordt een ongeldige Azure OpenAI-afbeeldingsreactie opnieuw geprobeerd voor die afbeelding en taal, met afzonderlijke OCR en tekstvertaling.

> [!WARNING]
> **Upgraden vanaf 0.24.x** — Als er geen afbeeldingsprovider is geselecteerd, sturen afbeeldingsruns nu de volledige afbeelding naar Azure OpenAI. Configureer uw Terra-implementatie voordat u upgradet, of stel `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` in voor afzonderlijke OCR. Stel in om tijdelijk de vorige provider te behouden `azure_computer_vision` expliciet in. Microsoft zal [Image Analysis 4.0 op 25 september 2028 buiten gebruik stellen](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). Runs met alleen tekst worden niet beïnvloed.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Python-pakket](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![Container: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![Licentie: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![Downloads per maand](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[Aan de slag](#get-started)** · **[Bekijk echte repositories](#see-co-op-translator-in-real-repositories)** · **[Lees de documentatie](https://azure.github.io/co-op-translator/)**

## Bekijk het resultaat en probeer het zelf

Bekijk Co-op Translator in actie in **AI Agents for Beginners**: dezelfde README-sectie in het Engels en Koreaans.

| Engels | Koreaans |
| --- | --- |
| [![Engelse README: Aan de slag](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![Koreaanse README: Aan de slag](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[Engelse bron](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [Koreaanse vertaling](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[Probeer het kleine vertaalvoorbeeld](./docs/first-translation.md)**: bekijk een voorbeeld van twee Markdown-bestanden zonder referenties, vertaal ze, bewerk de bron en inspecteer de vertaalverschillen en controleresultaten.

De CLI werkt gewijzigde bestanden bij en slaat ongewijzigde vertalingen over.

**Vertalingen handmatig bewerken?** Wanneer de bron verandert, vertalen de standaard CLI- en Actions-workflows het volledige betreffende bestand opnieuw en kunnen ze uw formuleringen overschrijven. Controleer elke update voordat u deze samenvoegt. Voor het behouden van goedgekeurde menselijke bewerkingen op Markdown-blokniveau is een optionele [provider voor de status van Python API-vertalingen](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Python-integraties kunnen een afzonderlijke [Azure-implementatie voor Markdown-herstel](./docs/api.md#configure-markdown-recovery-models).

## Waarom Co-op Translator?

Een vertaling is niet af wanneer een model tekst retourneert. Documentatie op repositoryschaal moet volledig, navigeerbaar en gesynchroniseerd blijven na elke wijziging van de bron.

| Probleem | Hoe Co-op Translator helpt |
| --- | --- |
| Broninhoud blijft veranderen | Bronhashes en taalgebonden metadata identificeren verouderde bestanden en slaan ongewijzigde vertalingen over. |
| Lange documenten passen niet in één betrouwbare modelreactie | Markdown wordt opgesplitst in hanteerbare stukken, met nieuwe pogingen en een nieuwe indeling van stukken voor mislukte secties. |
| Modellen kunnen de Markdown-structuur of bestemmingen wijzigen | Structuurcontroles en bescherming op basis van een parser behouden Markdown-URL's, code en de Markdown-structuur. |
| Links moeten de vertaalde repositorystructuur volgen | Relatieve links naar Markdown, notebooks, afbeeldingen en README-bestanden worden aangepast voor `translations/<lang>/...`. |
| Een repository bevat meer dan proza | Eén workflow kan Markdown, Jupyter-notebooks, tekst in afbeeldingen en controles op repositoryniveau verwerken. |

## Bekijk Co-op Translator in echte repositories

Co-op Translator is gebruikt in Microsoft-open-sourcerepositories voor leren, met lessen, codevoorbeelden, links, notebooks en ondersteunende assets.

| Repository | Vertalingen |
| --- | --- |
| [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | [Vertalingen bekijken](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | [Vertalingen bekijken](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) | [Vertalingen bekijken](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Ontdek meer meertalige Microsoft-repositories voor leren</summary>

- [LangChain4j for Beginners](https://github.com/microsoft/LangChain4j-for-Beginners)
- [AZD for Beginners](https://github.com/microsoft/AZD-for-beginners)
- [Edge AI for Beginners](https://github.com/microsoft/edgeai-for-beginners)
- [Building AI Agents from Zero to Production](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [MCP Server and PostgreSQL Sample - Retail Sales Analysis](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [Generative AI for Beginners met .NET](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [Generative AI for Beginners met Java](https://github.com/microsoft/generative-ai-for-beginners-java)
- [ML for Beginners](https://aka.ms/ml-beginners)
- [Data Science for Beginners](https://aka.ms/datascience-beginners)
- [AI for Beginners](https://aka.ms/ai-beginners)
- [Cybersecurity for Beginners](https://github.com/microsoft/Security-101)
- [Web Dev for Beginners](https://aka.ms/webdev-beginners)
- [IoT for Beginners](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## Aan de slag

Installeer Co-op Translator en bekijk een voorbeeld zonder providerreferenties te configureren:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

Configureer [Azure OpenAI-, OpenAI- of Anthropic-referenties](./docs/configuration.md)en voer vervolgens de vertaling en deterministische controle uit:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Begin voor een eerste uitvoering met [Kies uw workflow](./docs/workflows.md). Deze vergelijkt lokale vertaling, Python-automatisering, GitHub Actions, containers en integratie met agents of editors.

Gebruik voor documentatiesites met een aangepaste vertaalmap
`translate -r docs --translations-dir i18n -l "ko" -md` om te schrijven naar
`docs/i18n/ko/`. Raadpleeg de [CLI-referentie](./docs/cli.md#common-examples) voor padregels.

Gebruik voor grotere tekstreeksen `translate -l "ko ja" -md --concurrency 4` om maximaal vier bestand-/taalvertalingen tegelijk te verwerken. De standaardwaarde is één. Zie [gelijktijdige tekstverwerking](./docs/cli.md#text-concurrency) voor reikwijdte en gebruik.

Wilt u eerst een pull request met de vertaling? Volg [Uw eerste README-vertaal-PR](./docs/github-actions.md#your-first-readme-translation-pr): kies één taal, bekijk een voorbeeld en genereer en controleer vervolgens een README-vertaling voordat u deze samenvoegt. Er is geen configuratie van een afbeeldingsservice nodig.

## Zo werkt het

1. **Plannen:** scan de repository, normaliseer taalcodes en identificeer nieuwe of verouderde broninhoud.
2. **Vertalen:** verwerk Markdown, notebookcellen en tekst in afbeeldingen met geconfigureerde providers. MCP-hostagents kunnen Markdown- en notebookfragmenten vertalen.
3. **Structuur behouden:** bescherm code en URL-bestemmingen en pas vervolgens relatieve paden aan voor de vertaalde repositorystructuur.
4. **Bijhouden en controleren:** sla taalgebonden metadata op, zodat latere uitvoeringen ongewijzigde bestanden kunnen overslaan en ontbrekende, verouderde of structureel onvolledige vertalingen kunnen melden.

Vertaalde inhoud blijft in de repository, waar deze kan worden gecontroleerd, geversioneerd en samen met de bron bijgewerkt.

Bronbestanden en notebookcellen gebruiken nu SHA-256. Na een upgrade worden vertalingen met oudere MD5-metadata eenmaal als verouderd gemarkeerd. Bekijk een voorbeeld van de betreffende bestanden met `translate -l "ko" -md --dry-run` voordat u een betaalde vertaalbatch uitvoert.

Taalgebonden metadata houdt de actualiteit van vertalingen bij; lees meer over [vertalingen beheren als geversioneerde softwareartefacten](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## Kies uw interface

| Interface | Geschikt voor | Handleiding |
| --- | --- | --- |
| CLI | Lokaal werk in repositories en scripts | [CLI-referentie](./docs/cli.md) |
| Python API | Applicaties en aangepaste automatisering | [Python API](./docs/api.md) |
| MCP-server | Agent- en editorworkflows, inclusief vertaling van Markdown- en notebookfragmenten door hostagents | [MCP-server](./docs/mcp.md) |
| GitHub Actions | Repositoryvertaling in CI | [GitHub Actions](./docs/github-actions.md) |
| Container | Geïsoleerde of herhaalbare CLI-uitvoeringen | [Snel uitvoeren](#container) |

### Container

Snel uitvoeren in een container met Bash of Zsh:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

Snel uitvoeren in een container met PowerShell:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Uitgelicht door Microsoft

- **Microsofts serie The Future of AI:** [Ontgrendel wereldwijde samenwerking met Co-op Translator: automatiseer Markdown- en afbeeldingsvertalingen met Azure AI Foundry](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Openen bij Microsoft:** [Meertalige toegankelijkheid ontsluiten met Co-op Translator: een casestudy over Phi-3 Cookbook](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [Meertalige beheersing ontsluiten: ontdek Co-op Translator met Azure](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Openen bij Microsoft: Co-op Translator en Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## Casestudy's en diepgaande technische artikelen

### Casestudy's

- [Markdown- en afbeeldingsvertalingen automatiseren met Co-op Translator: casestudy over Phi-3 Cookbook](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [AI- en ML-leerprogramma's in minder dan een dag vertalen](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### Diepgaande technische artikelen

- [Documentatievertaling herzien: vertalingen behandelen als geversioneerde softwareassets](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [Kapotte Markdown in AI-vertalingen herstellen: een productiepipeline robuuster maken](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## Documentatie

- [Documentatiesite](https://azure.github.io/co-op-translator/)
- [Kies uw workflow](./docs/workflows.md)
- [Configuratie](./docs/configuration.md)
- [Azure AI instellen](./docs/azure-ai-setup.md)
- [CLI-referentie](./docs/cli.md)
- [Python API](./docs/api.md)
- [MCP-server](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [README-sjabloon voor talen](./docs/readme-languages-template.md)
- [Ondersteunde talen](./docs/supported-languages.md)
- [Probleemoplossing](./docs/troubleshooting.md)

### Microsoft-specifieke handleiding

> [!NOTE]
> Alleen voor beheerders van de Microsoft-repositories 'For Beginners'.

- [De lijst 'other courses' bijwerken](./docs/microsoft-beginners.md)

## Ondersteunde talen en klonen

Co-op Translator ondersteunt meer dan 50 taal- en regiocodes. Vouw deze sectie uit om vertaalde README-bestanden te bekijken en te zien hoe u de repository zonder vertaalassets kunt klonen.

<details>
<summary>Ondersteunde talen en instructies voor sparse-checkout bekijken</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabisch](../ar/README.md) | [Bengaals](../bn/README.md) | [Bulgaars](../bg/README.md) | [Birmees (Myanmar)](../my/README.md) | [Chinees (Vereenvoudigd)](../zh-CN/README.md) | [Chinees (Traditioneel, Hongkong)](../zh-HK/README.md) | [Chinees (Traditioneel, Macau)](../zh-MO/README.md) | [Chinees (Traditioneel, Taiwan)](../zh-TW/README.md) | [Kroatisch](../hr/README.md) | [Tsjechisch](../cs/README.md) | [Deens](../da/README.md) | [Nederlands](./README.md) | [Ests](../et/README.md) | [Fins](../fi/README.md) | [Frans](../fr/README.md) | [Duits](../de/README.md) | [Grieks](../el/README.md) | [Hebreeuws](../he/README.md) | [Hindi](../hi/README.md) | [Hongaars](../hu/README.md) | [Indonesisch](../id/README.md) | [Italiaans](../it/README.md) | [Japans](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Koreaans](../ko/README.md) | [Litouws](../lt/README.md) | [Maleis](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepalees](../ne/README.md) | [Nigeriaans Pidgin](../pcm/README.md) | [Noors](../no/README.md) | [Perzisch (Farsi)](../fa/README.md) | [Pools](../pl/README.md) | [Portugees (Brazilië)](../pt-BR/README.md) | [Portugees (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Roemeens](../ro/README.md) | [Russisch](../ru/README.md) | [Servisch (Cyrillisch)](../sr/README.md) | [Slowaaks](../sk/README.md) | [Sloveens](../sl/README.md) | [Spaans](../es/README.md) | [Swahili](../sw/README.md) | [Zweeds](../sv/README.md) | [Tagalog (Filipijns)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turks](../tr/README.md) | [Oekraïens](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamees](../vi/README.md)

> **Liever lokaal klonen??**
>
> Deze repository bevat vertalingen in meer dan 50 talen, waardoor de download aanzienlijk groter wordt. Gebruik sparse checkout om de repository zonder vertalingen te klonen:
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
> Zo heb je alles wat je nodig hebt om de cursus te voltooien, met een veel snellere download.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## Bijdragen

Ken je een taal en heb je een vertaalprobleem opgemerkt? [Lever je eerste bijdrage zonder te programmeren](./CONTRIBUTING.md#your-first-contribution-no-coding-required) door een voorbeeld te delen of een voorgestelde correctie te beoordelen.

Bekijk [CONTRIBUTING.md](./CONTRIBUTING.md) voor informatie over de ontwikkelomgeving, codeerconventies en pull requests.

[![bijdragers aan co-op-translator](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## Gedragscode

Dit project heeft de [Gedragscode voor opensourceprojecten van Microsoft](https://opensource.microsoft.com/codeofconduct/).
Raadpleeg voor meer informatie de [Veelgestelde vragen over de gedragscode](https://opensource.microsoft.com/codeofconduct/faq/) of neem contact op met [opencode@microsoft.com](mailto:opencode@microsoft.com) als je nog vragen of opmerkingen hebt.

## Verantwoorde AI

Microsoft zet zich ervoor in klanten te helpen onze AI-producten verantwoord te gebruiken, onze ervaringen te delen en partnerschappen op basis van vertrouwen op te bouwen met hulpmiddelen zoals Transparency Notes en Impact Assessments. Veel van deze bronnen zijn te vinden op [https://aka.ms/RAI](https://aka.ms/RAI).
De benadering van Microsoft voor verantwoorde AI is gebaseerd op onze AI-principes: eerlijkheid, betrouwbaarheid en veiligheid, privacy en beveiliging, inclusiviteit, transparantie en verantwoordingsplicht.

Grote taal-, beeld- en spraakmodellen, zoals de modellen die in dit voorbeeld worden gebruikt, kunnen zich mogelijk oneerlijk, onbetrouwbaar of aanstootgevend gedragen en daardoor schade veroorzaken. Raadpleeg de [Transparantienota van de Azure OpenAI-service](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) om op de hoogte te zijn van de risico's en beperkingen.

De aanbevolen aanpak om deze risico's te beperken, is een veiligheidssysteem in je architectuur op te nemen dat schadelijk gedrag kan detecteren en voorkomen. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) biedt een onafhankelijke beschermingslaag die door gebruikers en AI gegenereerde schadelijke content in toepassingen en services kan detecteren. Azure AI Content Safety bevat API's voor tekst en afbeeldingen waarmee je schadelijk materiaal kunt detecteren. We bieden ook een interactieve Content Safety Studio, waarmee je voorbeeldcode voor het detecteren van schadelijke content in verschillende modaliteiten kunt bekijken, verkennen en uitproberen. De volgende [quickstartdocumentatie](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) leidt je door het uitvoeren van aanvragen bij de service.

Een ander aspect om rekening mee te houden, zijn de algehele prestaties van de toepassing. Bij toepassingen met meerdere modaliteiten en modellen betekent goede prestatie dat het systeem werkt zoals jij en je gebruikers verwachten, en geen schadelijke uitvoer genereert. Het is belangrijk om de prestaties van je volledige toepassing te beoordelen met behulp van [statistieken voor generatiekwaliteit, risico en veiligheid](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

Je kunt je AI-toepassing in je ontwikkelomgeving evalueren met de [prompt flow SDK](https://microsoft.github.io/promptflow/index.html). Met een testgegevensset of een doel worden de generaties van je generatieve AI-toepassing kwantitatief beoordeeld met ingebouwde evaluators of aangepaste evaluators naar keuze. Volg de [quickstartgids](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk)om aan de slag te gaan met de prompt flow SDK en je systeem te evalueren. Zodra je een evaluatierun hebt uitgevoerd, kun je de resultaten [visualiseren in Azure AI Studio](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## Handelsmerken

Dit project kan handelsmerken of logo's van projecten, producten of services bevatten. Het toegestane gebruik van de handelsmerken of logo's van Microsoft
is onderworpen aan en moet voldoen aan
[de richtlijnen voor handelsmerken en merkgebruik van Microsoft](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
Het gebruik van handelsmerken of logo's van Microsoft in gewijzigde versies van dit project mag geen verwarring veroorzaken of de indruk wekken dat Microsoft het project sponsort.
Elk gebruik van handelsmerken of logo's van derden is onderworpen aan het beleid van die derden.

## Hulp krijgen

Meld problemen met het project door een [GitHub-issue](https://github.com/Azure/co-op-translator/issues)te openen. Gebruik voor vragen over het bouwen van AI-toepassingen de communitykanalen van Microsoft Foundry:

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Microsoft Foundry Developer Forum](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)
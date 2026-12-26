# Brug Co-op Translator med en AI-agent

Oversæt dokumentation til repositories, og hold den derefter opdateret, når kilden ændres.
Co-op Translator-færdigheden giver en agent trinene til at undersøge omfanget, forhåndsvise
arbejdet, oversætte og kontrollere resultatet.

## Hvornår skal den bruges

| Anmodning | Brug Co-op Translator? |
| --- | --- |
| Oversæt tilknyttede Markdown-lektioner til flere sprog | Ja: Bevar repositoryets struktur, og gennemgå resultatet. |
| Opdater eksisterende oversættelser efter en sammenfletning | Ja: Find manglende eller forældede filer, og spring uændrede oversættelser over. |
| Oversæt en notesbog, mens kodeceller og output bevares | Ja: Brug det agentassisterede indholds-API eller en konfigureret udbyder. |
| Kontrollér, om oversættelserne er opdaterede, uden at foretage modelkald | Ja: Kør en deterministisk gennemgang. |
| Oversæt én kort sætning i chatten | Normalt er der ikke brug for et værktøj. |
| Lokaliser programmets UI-strenge i ressourcepakker | Brug en arbejdsgang til det pågældende ressourceformat. |

Der er ingen fast grænse for dokumentstørrelse. De nyttige tegn er flere
filer eller sprog, links og kode, der skal overleve oversættelsen, samt gentagne
opdateringer. Selv et lille repository kan have gavn af synkronisering.

## Installér færdigheden

Pakken findes i
[`plugins/co-op-translator`](https://github.com/Azure/co-op-translator/tree/main/plugins/co-op-translator).
Den indeholder et flytbart pluginmanifest og én færdighed. Den kræver en agent med
adgang til lokale filer og kommandoer. Den indeholder ikke Python, modeloplysninger eller
en MCP-server.

### Codex-plugin

Registrér dets marketplace, og installér det fra et checkout, der indeholder plugin'et:

```bash
codex plugin marketplace add .
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Når pakken er tilgængelig på upstream-standardgrenen, kan en fjerninstallation
bruge:

```bash
codex plugin marketplace add Azure/co-op-translator --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
```

De sparsomme stier begrænser checkout'et til marketplace- og pluginfilerne. Tilføj
`--ref <branch-or-tag>` ved test af en pakke, før den når standard-
grenen.

Åbn en ny agentsession efter installationen. I en understøttet desktopklient
viser repositoryets marketplace også plugin'et i pluginbrowseren.
Hvis ændringerne ikke vises, skal du genindlæse klienten som beskrevet i plugin-dokumentationen.

### Andre klienter, der understøtter Agent Skills

Kopiér hele `plugins/co-op-translator/skills/co-op-translator` mappen
til en færdighedsplacering, som din klient understøtter. Behold `references/` sammen med
`SKILL.md`.
Brug klientens installationsvejledning; hvis du placerer en færdighed et sted i et repository, er det ikke sikkert, at klienten indlæser den.

For klienter, der bruger MCP, leverer den eksisterende [MCP-server](mcp.md) de samme
oversættelses-API'er. Konfigurér den separat, hvis du vil bruge værktøjskald i stedet for
lokale Python-kommandoer.

## Bed agenten om at oversætte

Til en tydelig første anvendelse med Codex-plugin'et:

```text
Use $co-op-translator:co-op-translator to translate this repository's Markdown
docs into Korean and Japanese. Preview the work, run the translation, and check
the results.
```

Codex angiver plugin-færdigheder som `plugin-name:skill-name`.
Hvis du i stedet kopierede den `co-op-translator`.
Brug det navn, der vises i

din klients færdighedsvælger.

```text
The English docs changed after the merge. Sync the existing Korean and Japanese
translations and show any remaining issues.
```

Færdigheden tillader implicit aktivering. Om den vælges, afhænger af
værtsmiljøet, anmodningen og de andre tilgængelige færdigheder. Installationen gør færdigheden
tilgængelig; det garanterer ikke, at den vælges ved alle oversættelsesanmodninger.

## Vælg, hvem der foretager modelkald

| Tilstand | Hvad sker der | Legitimationsoplysninger |
| --- | --- | --- |
| Batchkørsel på repository | Co-op Translator finder filer, kalder en udbyder og skriver oversættelser og metadata om aktualitet. | [Azure OpenAI, OpenAI eller Anthropic](configuration.md) |
| Agentassisteret indhold | Værtsagenten oversætter forberedte Markdown- eller notesbogsdele; Co-op Translator samler indholdet igen. | Ingen separat Co-op Translator-LLM-nøgle |
| Gennemgang eller prøvekørsel | Co-op Translator kontrollerer lokale filer eller anslår arbejdsomfanget. | Ingen legitimationsoplysninger til udbyder |

Et agentabonnement giver ikke legitimationsoplysninger til udbyderen for batchkørsler på
repositories. Agentassisteret indhold opretter ikke metadata til synkronisering af repositoryet.
Agentassisteret oversættelse bruger stadig værtsagentens modelkvote.
Batchkørsler på repositories bruger den konfigurerede udbyders betaling og kvote. Gennemgange og
prøvekørsler foretager ingen oversættelsesmodelkald, men det bruger stadig agentens
kvote, hvis du beder en agent om at køre dem.
Oversættelse af tekst i billeder bruger den [konfigurerede billedudbyder](configuration.md#azure-ai-vision). Se [API'et](api.md) og [MCP-eksemplerne](mcp.md) for de præcise kontrakter.

Normal synkronisering oversætter forældede filer igen og kan overskrive godkendte
formuleringer fra mennesker. Gennemgå diff'en. Integrationer, der bevarer godkendte ændringer, kan
bruge den valgfrie [udbyder af oversættelsestilstand](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Gør arbejdsgangen synlig i et repository, der bruger værktøjet

Hvis dit repository allerede bruger Co-op Translator, skal du tilføje en kort instruktion til
den agentvejledning, som din klient faktisk læser. For eksempel:

```text
For repository documentation translation or synchronization, use the
co-op-translator skill when available. Keep our existing source root, language
selection, and output layout. Preview the work, run the authorized translation,
then review freshness and run our documentation checks.
```

Dette er et tip til routing for det pågældende repository. Det installerer ikke pakken eller
registrerer færdigheden globalt.

## Opdagelse før installation

Dette er separate trin:

1. **Find projektet.** Søgbare dokumentationssider, pakkemetadata, links fra
   repositories, der bruger værktøjet, samt en offentlig oversigt over mapper giver agenter mulighed
   for at finde Co-op Translator.
2. **Installér eller aktivér integrationen.** En bruger eller agent indlæser færdigheden via
   en understøttet installationsmetode.
3. **Vælg den til en opgave.** Værtsmiljøet ser beskrivelsen og kan vælge færdigheden til
   en passende anmodning.

En ændring i en README-fil kan ikke få alle agenter til at opdage og installere et værktøj.
Repositoryets marketplace er en distributionskanal, ikke en offentlig oversigt over mapper.
Offentlig udgivelse i en oversigt kræver en separat indsendelse og gennemgang. Se
[vedligeholdelse af plugin](agent-plugin-maintenance.md) for oplysninger om pakning og validering.
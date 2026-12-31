# Använd Co-op Translator med en AI-agent

Översätt dokumentationen i ett repository och håll den sedan uppdaterad när källan ändras.
Kompetensen Co-op Translator ger en agent stegen för att undersöka omfattningen, förhandsgranska
arbetet, översätta och kontrollera resultatet.

## När du ska använda den

| Begäran | Använd Co-op Translator? |
| --- | --- |
| Översätt länkade Markdown-lektioner till flera språk | Ja: bevara repository-strukturen och granska resultatet. |
| Uppdatera befintliga översättningar efter en merge | Ja: upptäck saknade eller inaktuella filer och hoppa över oförändrade översättningar. |
| Översätt en notebook samtidigt som kodceller och utdata bevaras | Ja: använd det agentstödda innehålls-API:et eller en konfigurerad leverantör. |
| Kontrollera om översättningarna är aktuella utan att anropa modeller | Ja: kör en deterministisk granskning. |
| Översätt en kort mening i chatten | Vanligtvis behövs inget verktyg. |
| Lokalisera användargränssnittstexter i resursbuntar | Använd ett arbetsflöde för det resursformatet. |

Det finns ingen fast gräns för dokumentstorlek. Användbara tecken är flera
filer eller språk, länkar och kod som måste bevaras i översättningen samt återkommande
uppdateringar. Även ett litet repository kan dra nytta av synkronisering.

## Installera kompetensen

Paketet finns i
[`plugins/co-op-translator`](https://github.com/Azure/co-op-translator/tree/main/plugins/co-op-translator).
Det innehåller ett portabelt pluginmanifest och en kompetens. Det kräver en agent med
lokal fil- och kommandoåtkomst. Det innehåller inte Python, autentiseringsuppgifter för modeller eller
en MCP-server.

### Codex-plugin

Från en checkout som innehåller pluginet registrerar du dess marketplace och installerar det:

```bash
codex plugin marketplace add .
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

När paketet blir tillgängligt på upstream-standardgrenen kan en fjärrinstallation
använda:

```bash
codex plugin marketplace add Azure/co-op-translator --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
```

De sparsamma sökvägarna begränsar checkouten till marketplace- och pluginfilerna. Lägg till
`--ref <branch-or-tag>` när du testar ett paket innan det når standard-
grenen.

Starta en ny agentsession efter installationen. I en klient för datorer som stöds
visar repository-marketplace också pluginet i pluginbläddraren.
Om ändringarna inte visas läser du in klienten igen enligt anvisningarna i dess plugindokumentation.

### Andra klienter som stöder Agent Skills

Kopiera hela `plugins/co-op-translator/skills/co-op-translator` katalogen
till en kompetensplats som stöds av klienten. Behåll `references/` tillsammans med
`SKILL.md`. Använd klientens installationsanvisningar; att placera en kompetens
någonstans i ett repository garanterar inte att klienten läser in den.

För klienter som använder MCP finns den befintliga [MCP-servern](mcp.md) som tillhandahåller samma
översättnings-API:er. Konfigurera den separat om du vill använda verktygsanrop i stället för
lokala Python-kommandon.

## Be agenten översätta

För en uttrycklig första användning med Codex-pluginet:

```text
Use $co-op-translator:co-op-translator to translate this repository's Markdown
docs into Korean and Japanese. Preview the work, run the translation, and check
the results.
```

Codex benämner pluginets kompetenser `plugin-name:skill-name`. Om du kopierade den
fristående kompetensen i stället heter den `co-op-translator`. Använd namnet som visas i
klientens kompetensväljare.

Prova sedan en begäran utan produktnamnet:

```text
The English docs changed after the merge. Sync the existing Korean and Japanese
translations and show any remaining issues.
```

Kompetensen tillåter implicit anrop. Om den väljs beror på
värden, begäran och de andra tillgängliga kompetenserna. Installationen gör kompetensen
tillgänglig, men garanterar inte att den väljs för varje översättningsbegäran.

## Välj vem som gör modell-anropen

| Läge | Vad händer | Autentiseringsuppgifter |
| --- | --- | --- |
| Batchbearbetning av repository | Co-op Translator hittar filer, anropar en leverantör, skriver översättningar och metadata om aktualitet. | [Azure OpenAI, OpenAI eller Anthropic](configuration.md) |
| Agentstödd innehållsbearbetning | Värdagenten översätter förberedda Markdown- eller notebook-fragment; Co-op Translator återskapar innehållet. | Ingen separat LLM-nyckel för Co-op Translator |
| Granskning eller torrkörning | Co-op Translator kontrollerar lokala filer eller uppskattar arbetsinsatsen. | Inga autentiseringsuppgifter för leverantör |

En agentprenumeration tillhandahåller inte autentiseringsuppgifter för leverantörer för repository-
batchbearbetning. Agentstödd innehållsbearbetning skapar inga metadata för repository-synkronisering.
Agentstödd översättning förbrukar fortfarande värdagentens modellkvot.
Repository-batchar debiteras enligt den konfigurerade leverantörens fakturering och kvot. Granskningar och
torrkörningar gör inga anrop till översättningsmodellen, men om du ber en agent utföra dem
förbrukas fortfarande en del av agentens tilldelning.
Översättning av text i bilder använder den [konfigurerade bildleverantören](configuration.md#azure-ai-vision). Se [API:t](api.md) och [MCP-exemplen](mcp.md) för de exakta avtalen.

Vanlig synkronisering översätter inaktuella filer på nytt och kan skriva över godkända
mänskliga formuleringar. Granska diffen. Integreringar som bevarar godkända ändringar kan
använda den valfria [leverantören för översättningstillstånd](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Gör arbetsflödet synligt i ett repository som använder verktyget

Om ditt repository redan använder Co-op Translator lägger du till en kort instruktion i
agentvägledningen som klienten faktiskt läser. Till exempel:

```text
For repository documentation translation or synchronization, use the
co-op-translator skill when available. Keep our existing source root, language
selection, and output layout. Preview the work, run the authorized translation,
then review freshness and run our documentation checks.
```

Det här är en hänvisning för dirigering i det repositoryt. Den installerar inte paketet eller
registrerar kompetensen globalt.

## Upptäckt före installation

Det här är separata steg:

1. **Hitta projektet.** Sökbar dokumentation, paketmetadata, länkar från
   repositoryn som använder verktyget och en publicerad katalogpost ger agenter sätt
   att hitta Co-op Translator.
2. **Installera eller aktivera integreringen.** En användare eller agent läser in kompetensen via
   en installationsväg som stöds.
3. **Välj den för en uppgift.** Värden ser dess beskrivning och kan välja den för
   en matchande begäran.

En README-ändring räcker inte för att alla agenter ska kunna hitta och installera ett verktyg. En
repository-marketplace är en distributionsväg, inte en offentlig katalogpost.
Publicering i en offentlig katalog kräver en separat inskickning och granskning. Se
[underhåll av plugin](agent-plugin-maintenance.md) för paketering och validering.
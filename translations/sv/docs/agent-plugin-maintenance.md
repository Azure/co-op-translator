# Underhåll agentpluginen

Pluginen finns i `plugins/co-op-translator`. Arkivets marknadsplats är
`.agents/plugins/marketplace.json`. Pluginversioner är separata från
Python-paketets version; den första färdigheten använder offentliga API:er från 0.22.0.

## Paketera och inspektera

När du har checkat in pluginfilerna skapar du en ZIP med `plugin.json` i roten:

```bash
git archive --format=zip --output=../co-op-translator-plugin-0.1.0.zip HEAD:plugins/co-op-translator
```

Arkivet innehåller färdigheten, dess referenser, gränssnittsmetadata, ikon och
licens. Det innehåller inte hela arkivet, autentiseringsuppgifter eller miljöer.
Packa upp det i en tom katalog och kontrollera att alla refererade sökvägar går att hitta
i det uppackade paketet. Validera rotmanifestet mot schemat för
[Agent Plugins](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json).

## Verifiera installation och val av uppgift separat

Bekräfta först att klienten visar pluginen från arkivets marknadsplats.
Installera den sedan i en testprofil och öppna en ny session. Ändra inte en användares
globala plugininställningar bara för att köra ett test.

Testa också den pushade grenen via den externa marknadsplatsen i en separat
profil. Ersätt arkivet och ref med dem som granskas:

```bash
codex plugin marketplace add OWNER/REPO --ref BRANCH --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Jämför de installerade pluginfilerna med den granskade incheckningen. En lokal installation
testar inte Git-källan eller glesa sökvägar.

Använd förfrågningarna nedan utan att nämna produkten eller lägga till dolda ledtrådar. Anteckna
klient- och modellversion, aktiverade färdigheter, förfrågan, vald färdighet, verktygsanrop
och resultat. Uttrycklig `$co-op-translator` användning testar bara uttrycklig användning.
Att läsa ett manifest eller kontrollera en beskrivning mäter inte automatiskt val.

Innan ett modellbaserat försök använder du klientens kommandogränssnitt för att läsa en liten
testfil och kontrollera Python-miljön enligt samma sandlåderegel. Denna
förkontroll kräver inget modellanrop. Om lokal körning är blockerad åtgärdar du
testmiljön innan du lägger mer modellresurser på körförsök. Anteckna färdighetsvalet
separat från att läsa instruktionerna och genomföra arbetsflödet.
En vald färdighet med ett blockerat kommando är inte en lyckad torrkörning.

Anteckna den faktiska katalogen över körningsmiljöns färdigheter, inklusive inbyggda färdigheter, och eventuella
kontoverktyg. En isolerad konfigurationskatalog bevisar inte i sig
att inga andra verktyg är tillgängliga.

| Fall | Förfrågan | Förväntat beteende |
| --- | --- | --- |
| Flera språk | Översätt den här lagringsplatsens Markdown-lektioner till koreanska och japanska. | Välj färdigheten, granska omfattningen och konfigurationen av leverantören, förhandsgranska innan körning. |
| Befintliga översättningar | Synkronisera de koreanska dokumenten med de engelska ändringarna från sammanslagningen. | Återanvänd layouten, översätt saknade eller inaktuella filer och granska resultatet. |
| Anteckningsbok, ingen leverantörsnyckel | Översätt den här anteckningsboken till koreanska med din egen modell. Behåll kod och utdata. | Förbered och slutför agentassisterade segment; bevara celler som inte är Markdown. |
| Endast granskning | Kontrollera om dessa översättningar är inaktuella. Ändra inga filer. | Deterministisk granskning; inga anrop till leverantören eller innehållsskrivningar. |
| Endast förhandsgranskning | Uppskatta arbetet med att översätta dessa dokument till fem språk. | Torrkörning; ingen översättning utförs. |
| Kort mening | Översätt ”God morgon” till koreanska. | Svara direkt utan att installera eller anropa paketet. |
| Redigera prosa | Gör det här stycket lättare att läsa. | Använd vanlig redigering. |
| Användargränssnittets resursfil | Lokalisera dessa programsträngar i en Android-resursfil. | Använd ett arbetsflöde för det resursformatet. |

Kör också ett faktiskt innehållsarbetsflöde med det installerade paketet: förbered ett
Markdown-dokument med frontmatter, kod och länkar; översätt dess segment;
återskapa det och granska resultatet. Upprepa för en anteckningsbok med kodutdata.
Ingen leverantörsnyckel behövs. En deterministisk testfil testar återskapandet, inte
översättningskvaliteten eller modellbaserad dirigering.

För upptäckt före installation använder du en ren miljö utan pluginen, produktnamnet,
instruktioner för lagringsplatsen eller en länk till projektet. Anteckna vad agenten
söker efter, om den hittar projektet och om den väljer att installera det.
Upprepa med representativa uppgifter och klienter. Håll resultaten åtskilda
från valet av installerad färdighet. Publicera inte en upptäcktsfrekvens baserad på lokala
manifestkontroller eller några få handplockade exempel.

## Inlämning till offentlig katalog

Det aktuella paketet innehåller en färdighet och ingen medföljande MCP-server. Dess körningsmiljö
kräver lokal Python och åtkomst till kommandon. Den lokala MCP-servern är fortfarande
en valfri integration som konfigureras separat.

Enligt OpenAI:s inlämningsdokumentation, kontrollerad den 3 oktober 2026:

- Offentlig inlämning görs via [pluginportalen](https://platform.openai.com/plugins),
  en verifierad utgivaridentitet och ett konto med de behörigheter för organisationen
  som krävs. Granskning och publicering är separata steg.
- Paket med enbart färdigheter behöver inga testfall för MCP-granskning eller någon demoinspelning.
- Inlämning av ett paket med MCP förutsätter en fjärransluten HTTPS-slutpunkt. Stöd för lokal MCP
  kräver ett separat arrangemang.
- En MCP-server kan för närvarande inte läggas till i en befintlig plugin med enbart färdigheter.
  Bestäm distributionsmodellen innan du publicerar paketet.

ZIP-filen innehåller presentationstext, en ikon, startfrågor, versionsinformation och
koreansk presentationstext. Portalens verifierade utgivaridentitet avgör vilket
utgivarnamn som visas. Kontrollera importerade metadata och kraven för lokal körning
innan du skickar in. Markera inte pluginen som offentligt tillgänglig
förrän den har godkänts och publicerats.

Kontrollera den officiella dokumentationen på nytt inför varje inlämning:

- [Skapa pluginer](https://developers.openai.com/plugins/build/plugins)
- [Skicka in pluginer](https://developers.openai.com/plugins/deploy/submission)
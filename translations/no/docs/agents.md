# Bruk Co-op Translator med en AI-agent

Oversett dokumentasjonen i et repositorium, og hold den oppdatert når kilden endres.
Co-op Translator-ferdigheten gir en agent trinnene for å undersøke omfanget, forhåndsvise
arbeidet, oversette og kontrollere resultatet.

## Når du bør bruke den

| Forespørsel | Bruke Co-op Translator? |
| --- | --- |
| Oversette lenkede Markdown-leksjoner til flere språk | Ja: Bevar strukturen i repositoriet, og gå gjennom resultatet. |
| Oppdatere eksisterende oversettelser etter en sammenslåing | Ja: Finn manglende eller utdaterte filer, og hopp over oversettelser som ikke er endret. |
| Oversette en notatblokk samtidig som kodeceller og resultater bevares | Ja: Bruk det agentassisterte innholds-API-et eller en konfigurert leverandør. |
| Kontrollere hvor oppdaterte oversettelsene er, uten å kalle modeller | Ja: Kjør en deterministisk gjennomgang. |
| Oversette én kort setning i en chat | Vanligvis trengs det ikke noe verktøy. |
| Lokalisere brukergrensesnittstrenger i applikasjonen i ressursfiler | Bruk en arbeidsflyt som passer til dette ressursformatet. |

Det finnes ingen fast terskel for dokumentstørrelse. Nyttige tegn er flere
filer eller språk, lenker og kode som må overleve oversettelsen, og gjentatte
oppdateringer. Selv et lite repositorium kan ha nytte av synkronisering.

## Installer ferdigheten

Pakken finnes i
[`plugins/co-op-translator`](https://github.com/Azure/co-op-translator/tree/main/plugins/co-op-translator).
Den inneholder et portabelt programtilleggsmanifest og én ferdighet. Den krever en agent med
tilgang til lokale filer og kommandoer. Den inkluderer ikke Python, modelllegitimasjon eller
en MCP-server.

### Codex-programtillegg

Registrer markedsplassen og installer fra en utsjekking som inneholder programtillegget:

```bash
codex plugin marketplace add .
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Når pakken er tilgjengelig på oppstrøms standardgren, kan en ekstern installasjon
bruke:

```bash
codex plugin marketplace add Azure/co-op-translator --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
```

De sparsomme banene begrenser utsjekkingen til markedsplassen og programtilleggsfilene. Legg til
`--ref <branch-or-tag>` når du tester en pakke før den når standard
grenen.

Åpne en ny agentøkt etter installasjonen. I en støttet skrivebordsklient
viser repositoriets markedsplass også programtillegget i programtilleggsoversikten.
Hvis endringene ikke vises, last klienten inn på nytt som beskrevet i dokumentasjonen for programtillegg.

### Andre klienter som støtter Agent Skills

Kopier hele `plugins/co-op-translator/skills/co-op-translator` katalogen
til en ferdighetsplassering som klienten støtter. Behold `references/` med
`SKILL.md`. Følg klientens installasjonsinstruksjoner; å plassere en ferdighet
et sted i et repositorium garanterer ikke at klienten laster den inn.

For klienter som bruker MCP, tilbyr den eksisterende [MCP-serveren](mcp.md) de samme
oversettelses-API-ene. Konfigurer den separat hvis du vil bruke verktøykall i stedet for
lokale Python-kommandoer.

## Be agenten om å oversette

For første gangs bruk med Codex-programtillegget, angi uttrykkelig:

```text
Use $co-op-translator:co-op-translator to translate this repository's Markdown
docs into Korean and Japanese. Preview the work, run the translation, and check
the results.
```

Codex omtaler ferdigheter i programtillegg som `plugin-name:skill-name`. Hvis du i stedet kopierte den
frittstående ferdigheten, heter den `co-op-translator`. Bruk navnet som vises i
klientens ferdighetsvelger.

Prøv deretter en forespørsel uten produktnavnet:

```text
The English docs changed after the merge. Sync the existing Korean and Japanese
translations and show any remaining issues.
```

Ferdigheten tillater implisitt aktivering. Om den velges, avhenger av
vertsmiljøet, forespørselen og de andre tilgjengelige ferdighetene. Installasjonen gjør ferdigheten
tilgjengelig; den garanterer ikke at den velges for hver oversettelsesforespørsel.

## Velg hvem som skal utføre modellkallene

| Modus | Hva skjer | Legitimasjon |
| --- | --- | --- |
| Batchbehandling av repositoriet | Co-op Translator finner filer, kaller en leverandør og skriver oversettelser og metadata om hvor oppdaterte de er. | [Azure OpenAI, OpenAI eller Anthropic](configuration.md) |
| Agentassistert innhold | Vertsagenten oversetter klargjorte Markdown- eller notatblokkdeler; Co-op Translator setter sammen innholdet igjen. | Ingen egen LLM-nøkkel for Co-op Translator |
| Gjennomgang eller prøvekjøring | Co-op Translator kontrollerer lokale filer eller anslår arbeidsmengden. | Ingen leverandørlegitimasjon |

Et agentabonnement gir ikke leverandørlegitimasjon for batchbehandling av
repositorier. Agentassistert innhold oppretter ikke synkroniseringsmetadata for repositoriet.
Agentassistert oversettelse bruker fortsatt av modellkvoten til vertsagenten.
Batchbehandling av repositorier bruker faktureringen og kvoten til den konfigurerte leverandøren. Gjennomganger og
prøvekjøringer utfører ingen oversettelseskall til modeller, men hvis du ber en agent om å kjøre dem,
brukes fortsatt agentens kvote.
Oversettelse av tekst i bilder bruker den [konfigurerte bildeleverandøren](configuration.md#azure-ai-vision). Se [API-et](api.md) og [MCP-eksemplene](mcp.md) for de nøyaktige kontraktene.

Vanlig synkronisering oversetter utdaterte filer på nytt og kan overskrive godkjent
menneskelig formulering. Gå gjennom diffen. Integrasjoner som bevarer godkjente redigeringer, kan
bruke den valgfrie [leverandøren for oversettelsestilstand](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Gjør arbeidsflyten synlig i et repositorium som bruker den

Hvis repositoriet allerede bruker Co-op Translator, kan du legge til en kort instruksjon i
agentveiledningen som klienten faktisk leser. For eksempel:

```text
For repository documentation translation or synchronization, use the
co-op-translator skill when available. Keep our existing source root, language
selection, and output layout. Preview the work, run the authorized translation,
then review freshness and run our documentation checks.
```

Dette er et hint om ruting for det aktuelle repositoriet. Det installerer ikke pakken eller
registrerer ferdigheten globalt.

## Oppdagelse før installasjon

Dette er separate trinn:

1. **Finn prosjektet.** Søkbar dokumentasjon, pakkemetadata, lenker fra
   repositorier som bruker det, og en publisert katalogoppføring gir agenter muligheter
   til å finne Co-op Translator.
2. **Installer eller aktiver integrasjonen.** En bruker eller agent laster inn ferdigheten via
   en støttet installasjonsmetode.
3. **Velg den for en oppgave.** Vertsprogrammet ser beskrivelsen og kan velge den for
   en passende forespørsel.

En README-endring alene kan ikke sørge for at alle agenter oppdager og installerer et verktøy. Repositoriets
markedsplass er en distribusjonskanal, ikke en offentlig katalogoppføring.
Publisering i en offentlig katalog krever en separat innsending og gjennomgang. Se
[vedlikehold av programtillegg](agent-plugin-maintenance.md) for pakking og validering.
# Vedlikeholde agentpluginen

Pluginen ligger i `plugins/co-op-translator`. Repository-markedsplassen er
`.agents/plugins/marketplace.json`. Pluginversjoner er uavhengige av
versjonen av Python-pakken; den første skillen bruker offentlige API-er fra 0.22.0.

## Pakke og inspisere

Når du har committet pluginfilene, oppretter du en ZIP-fil med `plugin.json` i roten:

```bash
git archive --format=zip --output=../co-op-translator-plugin-0.1.0.zip HEAD:plugins/co-op-translator
```

Arkivet inneholder skillen, referansene, grensesnittmetadataene, ikonet og
lisensen. Det inneholder ikke hele repositoriet, legitimasjonsopplysninger eller miljøer.
Pakk det ut i en tom katalog, og kontroller at alle refererte baner finnes
i den utpakkede pakken. Valider rotmanifestet mot
[skjemaet for Agent Plugins](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json).

## Kontroller installasjon og oppgavevalg hver for seg

Bekreft først at klienten viser pluginen fra repository-markedsplassen.
Installer den deretter i en testprofil, og åpne en ny økt. Ikke endre en brukers
globale plugininnstillinger bare for å kjøre en test.

Test også den publiserte grenen via den eksterne markedsplassen i en separat
profil. Bytt ut repositoriet og ref-en med dem som er under vurdering:

```bash
codex plugin marketplace add OWNER/REPO --ref BRANCH --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Sammenlign de installerte pluginfilene med den gjennomgåtte commiten. En lokal installasjon
tester ikke Git-kilden eller sparse-baner.

Bruk forespørslene nedenfor uten å nevne produktet eller legge til skjulte hint. Registrer
klienten og modellversjonen, aktiverte skills, forespørselen, valgt skill, verktøykall
og resultat. Eksplisitt `$co-op-translator` påberoping tester bare eksplisitt bruk.
Å lese et manifest eller kontrollere en beskrivelse måler ikke automatisk valg.

Før en modellbasert utprøving bruker du klientens kommandogrensesnitt til å lese en liten
testfil og kontrollere Python-miljøet under de samme sandkassereglene. Denne
forhåndskontrollen krever ikke noe modellkall. Hvis lokal kjøring er blokkert, må du rette testmiljøet
før du bruker mer modellkapasitet på kjøringsforsøk. Registrer skill-valg separat
fra lesing av instruksjonene og gjennomføring av arbeidsflyten.
En valgt skill med en blokkert kommando er ikke en vellykket tørrkjøring.

Registrer den faktiske skill-katalogen ved kjøretid, inkludert innebygde skills, og eventuelle
kontoilkoblede verktøy. En isolert konfigurasjonskatalog alene
beviser ikke at ingen andre verktøy er tilgjengelige.

| Testtilfelle | Forespørsel | Forventet atferd |
| --- | --- | --- |
| Flere språk | Oversett Markdown-leksjonene i dette repositoriet til koreansk og japansk. | Velg skillen, undersøk omfang og oppsett av leverandør, og forhåndsvis før kjøring. |
| Eksisterende oversettelser | Synkroniser koreanske dokumenter med de engelske endringene fra flettingen. | Gjenbruk oppsettet, oversett manglende eller utdaterte filer, og gjennomgå resultatet. |
| Notatbok, ingen leverandørnøkkel | Oversett denne notatboken til koreansk ved hjelp av din egen modell. Behold kode og utdata. | Forbered og fullfør agentassisterte deler; bevar celler som ikke er Markdown. |
| Bare gjennomgang | Sjekk om disse oversettelsene er utdaterte. Ikke endre filer. | Deterministisk gjennomgang; ingen kall til leverandør eller skriving av innhold. |
| Bare forhåndsvisning | Beregn arbeidet med å oversette disse dokumentene til fem språk. | Tørrkjøring; ingen oversettelse utføres. |
| Kort setning | Oversett «God morgen» til koreansk. | Svar direkte uten å installere eller påkalle pakken. |
| Redigering av prosa | Gjør dette avsnittet lettere å lese. | Bruk vanlig redigering. |
| Ressurspakke for brukergrensesnitt | Lokaliser disse applikasjonsstrengene i en Android-ressursfil. | Bruk en arbeidsflyt for dette ressursformatet. |

Kjør også én faktisk innholdsarbeidsflyt med den installerte pakken: klargjør et
Markdown-dokument med frontmatter, kode og lenker; oversett delene;
sett det sammen igjen, og inspiser resultatet. Gjenta for en notatbok med kodeutdata.
Ingen leverandørnøkkel er nødvendig. En deterministisk testfil kontrollerer rekonstruksjon, ikke
oversettelseskvalitet eller modellbasert ruting.

For å teste oppdagelse før installasjon bruker du et rent miljø uten pluginen, produktnavnet,
instruksjoner for repositoriet eller en lenke til prosjektet. Registrer hva agenten
søker etter, om den finner prosjektet, og om den velger å installere det.
Gjenta med representative oppgaver og klienter. Hold disse resultatene atskilt
fra valg av installert skill. Ikke publiser en oppdagelsesrate basert på lokale
manifestkontroller eller noen få håndplukkede eksempler.

## Innsending til offentlig katalog

Den nåværende pakken inneholder en skill og ingen medfølgende MCP-server. Kjøremiljøet
krever lokal Python og tilgang til kommandoer. Den lokale MCP-serveren er fortsatt
en valgfri integrasjon som konfigureres separat.

Ifølge dokumentasjonen for innsending fra OpenAI, kontrollert 3. oktober 2026:

- Offentlig innsending bruker [pluginportalen](https://platform.openai.com/plugins),
  en bekreftet utgiveridentitet og en konto med nødvendige organisasjonstillatelser.
  Gjennomgang og publisering er separate trinn.
- Pakker som bare inneholder skills, trenger ikke testtilfeller for MCP-gjennomgang eller et demopptak.
- Innsending av pakker med medfølgende MCP forventer et eksternt HTTPS-endepunkt. Støtte for lokal MCP
  krever en separat ordning.
- En MCP-server kan for øyeblikket ikke legges til i en eksisterende plugin som bare inneholder skills.
  Bestem deg for denne distribusjonsmodellen før du publiserer pakken.

ZIP-filen inneholder tekst til oppføringen, et ikon, startprompter, versjonsmerknader og
koreansk oppføringstekst. Den bekreftede utgiveridentiteten i portalen avgjør
hvilket utgivernavn som vises. Kontroller de importerte metadataene og kravene til lokal kjøring
før innsending. Ikke merk pluginen som offentlig tilgjengelig
før den er godkjent og publisert.

Kontroller den offisielle dokumentasjonen på nytt før hver innsending:

- [Bygg plugins](https://developers.openai.com/plugins/build/plugins)
- [Send inn plugins](https://developers.openai.com/plugins/deploy/submission)
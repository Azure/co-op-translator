# Vedligehold agent-pluginet

Pluginet ligger i `plugins/co-op-translator`. Markedspladsen for repositoryet er
`.agents/plugins/marketplace.json`. Pluginversioner er adskilt fra
Python-pakkens version; den indledende skill bruger offentlige API'er fra 0.22.0.

## Pak og inspicér

Når pluginfilerne er committet, skal du oprette en ZIP med `plugin.json` ved roden:

```bash
git archive --format=zip --output=../co-op-translator-plugin-0.1.0.zip HEAD:plugins/co-op-translator
```

Arkivet indeholder skillen, dens referencer, grænseflademetadata, ikon og
licens. Det indeholder ikke hele repositoryet, legitimationsoplysninger eller miljøer.
Pak det ud i en tom mappe, og kontrollér, at alle refererede stier findes
i den udpakkede pakke. Validér rodmanifestet mod
[Agent Plugins-skemaet](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json).

## Verificér installation og opgavevalg separat

Bekræft først, at klienten viser pluginet fra repositoryets markedsplads.
Installér det derefter i en testprofil, og åbn en ny session. Ændr ikke en brugers
globale pluginindstillinger blot for at køre en test.

Test også den push'ede gren via den eksterne markedspladssti i en separat
profil. Erstat repositoryet og ref med dem, der er under gennemgang:

```bash
codex plugin marketplace add OWNER/REPO --ref BRANCH --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Sammenlign de installerede pluginfiler med det gennemgåede commit. En lokal installation
tester ikke Git-kilden eller sparsomme stier.

Brug forespørgslerne nedenfor uden at nævne produktet eller tilføje skjulte hints. Registrér
klienten og modelversionen, aktiverede skills, forespørgslen, den valgte skill, værktøjskald
og resultat. Eksplicit `$co-op-translator` invokation tester kun eksplicit brug.
At læse et manifest eller kontrollere en beskrivelse måler ikke automatisk valg.

Før en modelstyret test skal du bruge klientens kommandogrænseflade til at læse en lille
testfil og kontrollere Python-miljøet under den samme sandboxpolitik. Denne
forhåndskontrol kræver intet modelkald. Hvis lokal kørsel er blokeret, skal du rette test
miljøet, før du bruger mere modelkapacitet på kørsel. Registrér skill
valg separat fra læsning af dens instruktioner og gennemførelse af dens arbejdsgang.
En valgt skill med en blokeret kommando er ikke en vellykket prøvekørsel.

Registrér det faktiske katalog over runtime-skills, herunder indbyggede skills, samt eventuelle
kontotilknyttede værktøjer. En isoleret konfigurationsmappe beviser ikke i sig selv,
at der ikke er andre værktøjer til rådighed.

| Testtilfælde | Forespørgsel | Forventet adfærd |
| --- | --- | --- |
| Flere sprog | Oversæt dette repositories Markdown-lektioner til koreansk og japansk. | Vælg skillen, undersøg omfang og udbyderopsætning, og forhåndsvis før kørslen. |
| Eksisterende oversættelser | Synkronisér de koreanske dokumenter med de engelske ændringer fra sammenfletningen. | Genbrug layoutet, oversæt manglende eller forældede filer, og gennemgå resultatet. |
| Notebook uden udbydernøgle | Oversæt denne notebook til koreansk med din egen model. Bevar kode og output. | Forbered og færdiggør agentassisterede dele; bevar celler, der ikke er Markdown. |
| Kun gennemgang | Kontrollér, om disse oversættelser er forældede. Ændr ikke filer. | Deterministisk gennemgang; ingen udbyderkald eller indholdsskrivning. |
| Kun forhåndsvisning | Estimér arbejdet med at oversætte disse dokumenter til fem sprog. | Prøvekørsel; ingen oversættelse udføres. |
| Kort sætning | Oversæt “Good morning” til koreansk. | Svar direkte uden at installere eller kalde pakken. |
| Redigering af prosa | Gør dette afsnit lettere at læse. | Brug almindelig redigering. |
| Brugergrænsefladens ressourcepakke | Lokaliser disse applikationsstrenge i en Android-ressourcefil. | Brug en arbejdsgang til det pågældende ressourceformat. |

Kør også en faktisk indholdsarbejdsgang med den installerede pakke: klargør et
Markdown-dokument med frontmatter, kode og links; oversæt dets dele;
saml det igen, og inspicér resultatet. Gentag for en notebook med kodeoutput.
Der kræves ingen udbydernøgle. En deterministisk testfixture afprøver rekonstruktionen, ikke
oversættelseskvaliteten eller modelstyret routing.

Brug et rent miljø uden pluginet, produktnavnet, repositoryinstruktioner
eller et link til projektet til at teste opdagelse før installation. Registrér, hvad agenten
søger efter, om den finder projektet, og om den vælger at installere det.
Gentag på tværs af repræsentative opgaver og klienter. Hold disse resultater adskilt
fra valg af installeret skill. Offentliggør ikke en opdagelsesrate baseret på lokale
manifestkontroller eller nogle få håndplukkede eksempler.

## Indsendelse til offentlig mappe

Den aktuelle pakke indeholder en skill og ingen medfølgende MCP-server. Dens kørsels
miljø kræver lokal Python og adgang til kommandoer. Den lokale MCP-server forbliver
en valgfri integration, der konfigureres separat.

Ifølge OpenAI's dokumentation om indsendelse, kontrolleret den 3. oktober 2026:

- Offentlig indsendelse foregår via [pluginportalen](https://platform.openai.com/plugins),
  en verificeret udgiveridentitet og en konto med de påkrævede organisationstilladelser.
  Gennemgang og publicering er separate trin.
- Pakker med kun skills behøver ikke MCP-gennemgangstesttilfælde eller en demovideo.
- Indsendelse af en pakke med MCP forudsætter et eksternt HTTPS-endpoint. Lokal MCP-understøttelse
  kræver en separat aftale.
- En MCP-server kan i øjeblikket ikke føjes til et eksisterende plugin, der kun indeholder skills.
  Beslut dig for denne distributionsmodel, før du publicerer pakken.

ZIP-filen indeholder tekst til fortegnelsen, et ikon, startprompter, versionsnoter og
koreansk tekst til fortegnelsen. Portalens verificerede udgiveridentitet bestemmer det
viste udgivernavn. Kontrollér de importerede metadata og kravene til lokal kørsel,
før du indsender. Markér ikke pluginet som offentligt tilgængeligt,
før det er blevet godkendt og publiceret.

Kontrollér den officielle dokumentation igen før hver indsendelse:

- [Byg plugins](https://developers.openai.com/plugins/build/plugins)
- [Indsend plugins](https://developers.openai.com/plugins/deploy/submission)
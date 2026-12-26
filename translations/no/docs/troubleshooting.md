# Feilsøking

Bruk denne siden når en oversettelseskjøring uventet lykkes, mislykkes under konfigurasjon eller gir utdata som må gjennomgås.

## Start her

1. Kjør først en målrettet kommando, for eksempel `translate -l "ko" -md`.
2. Legg til `-d` for konsolllogger med feilsøkingsinformasjon.
3. Legg til `-s` for å lagre feilsøkingslogger under `<root-dir>/logs/`.
4. Kjør `co-op-review` etter oversettelsen for å kontrollere at filene er oppdaterte, strukturen er riktig og lokale lenker fungerer.

```bash
translate -l "ko" -md -d -s
co-op-review -l "ko"
```

## Konfigurasjonsfeil

### Ingen leverandør av språkmodeller

Feil:

```text
No language model configuration found.
```

Løsning:

- Konfigurer Azure OpenAI, OpenAI eller Anthropic.
- Kontroller at variablene finnes i miljøet der kommandoen kjøres.
- For lokal bruk legger du dem i `.env` i prosjektroten.

Se [Konfigurasjon](configuration.md).

### Advarsel om avvikling av bildeanalyse

Advarselen betyr at bildeoversettelsen bruker Azure Vision Image Analysis 4.0. Microsoft avvikler tjenesten 25. september 2028. Eksisterende kall kan fortsette fram til avviklingen. [Velg en erstatning](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) i det lokale miljøet og CI-arbeidsflytene.

### Manglende legitimasjon for bildeleverandør

- For Document Intelligence Read angir du `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`, `AZURE_AI_SERVICE_API_KEY` og `AZURE_AI_SERVICE_ENDPOINT`.
- For standardleverandøren GPT-6.1 Terra kontrollerer du Azure OpenAI-legitimasjonen og distribusjonen. Hvis distribusjonen mangler, kontrollerer du `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` på den konfigurerte ressursen.
- Hvis du bare vil oversette tekst, bruker du `-md`, `-nb` eller begge deler.

### Ugyldig nøkkel eller endepunkt

Symptomene kan omfatte `401`, redigerte tilgangsfeil eller feil ved tilgang til endepunktet.

Løsning:

- Kontroller at nøkkelen tilhører samme Azure-ressurs som endepunktet.
- Kontroller at ressursen støtter den valgte bildeleverandøren når du bruker `-img`.
- Kontroller at Azure OpenAI-distribusjonsnavnet og API-versjonen samsvarer med distribusjonen din.
- Kjør med feilsøkingslogger: `translate -l "ko" -md -d -s`.

## Ingen filer ble oversatt

Vanlige årsaker:

- De valgte flaggene samsvarer ikke med filene dine.
- Oversatte filer finnes allerede.
- Kildefilene ligger i ekskluderte kataloger.
- Kommandoen kjøres fra feil prosjektrot.

Kontroller:

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -nb --dry-run
translate -l "ko" -img --dry-run
```

Bruk `--root-dir` når kommandoen kjøres utenfor prosjektroten.

## Uventet virkemåte for lenker

Omskriving av lenker avhenger av valgte innholdstyper:

- `-nb` inkludert: lenker til notatbøker kan peke til oversatte notatbøker.
- `-nb` ekskludert: lenker til notatbøker kan fortsatt peke til kildenotatbøker.
- `-img` inkludert: bildelenker kan peke til oversatte bilder.
- `-img` ekskludert: bildelenker kan fortsatt peke til kildebilder.

Kjør en fullstendig innholdsoversettelse hvis alle interne lenker skal foretrekke oversatte utdata:

```bash
translate -l "ko" -md -nb -img
```

Kjør en lenkegjennomgang etter oversettelsen:

```bash
co-op-review -l "ko"
```

## Problemer med gjengivelse av Markdown

Hvis oversatt Markdown gjengis feil:

- Kontroller at frontmatter begynner og slutter med `---`.
- Kontroller at antallet kodegjerder er likt i kilde- og oversatte filer.
- Kjør `co-op-review` for å fange opp vanlige strukturproblemer.
- Oversett den aktuelle filen på nytt hvis utdataene ble ødelagt.

```bash
co-op-review -l "ko" --format github
```

## GitHub-handlingen ble kjørt, men ingen pull request ble opprettet

Hvis `peter-evans/create-pull-request` rapporterer at grenen ikke ligger foran basegrenen, fant arbeidsflyten ingen filer å committe.

Sannsynlige årsaker:

- Oversettelseskjøringen ga ingen endringer.
- `.gitignore` utelater `translations/`, `translated_images/`, eller oversatte notatbøker.
- `add-paths` samsvarer ikke med de genererte utdatakatalogene.
- Oversettelsestrinnet ble avsluttet tidlig.

Løsninger:

1. Kontroller at genererte filer finnes i `translations/` eller `translated_images/`.
2. Kontroller at `.gitignore` ikke ignorerer genererte utdata.
3. Bruk samsvarende `add-paths`:

   ```yaml
   with:
     add-paths: |
       translations/
       translated_images/
   ```

4. Legg midlertidig til feilsøkingsflagg i oversettelseskommandoen:

   ```bash
   translate -l "ko" -md -d -s
   ```

5. Kontroller at arbeidsflyttillatelsene omfatter:

   ```yaml
   permissions:
     contents: write
     pull-requests: write
   ```

## Oversettelseskvalitet

Maskinoversettelser kan trenge menneskelig gjennomgang. Bruk `evaluate` bare når du ønsker eksperimentell kvalitetspoenggiving og arbeidsflyter for reparasjon av tekster med lav konfidens.

!!! warning "Eksperimentell"
    `evaluate` kan bruke regelbaserte kontroller og kontroller basert på LLM-er, og poengsettingsmodellen og håndteringen av metadata kan endres. Ikke ta den med i obligatoriske CI-kontroller med mindre arbeidsflyten din er klargjort for endringer.

For deterministiske CI-kontroller bruker du `co-op-review` i stedet.
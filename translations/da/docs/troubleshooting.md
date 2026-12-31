# Fejlfinding

Brug denne side, når en oversættelseskørsel uventet lykkes, mislykkes under konfigurationen eller genererer output, der skal gennemgås.

## Start her

1. Kør først en målrettet kommando, f.eks. `translate -l "ko" -md`.
2. Tilføj `-d` for at få fejlfindingslogfiler i konsollen.
3. Tilføj `-s` for at gemme fejlfindingslogfiler under `<root-dir>/logs/`.
4. Kør `co-op-review` efter oversættelsen for at kontrollere aktualitet, struktur og lokale links.

```bash
translate -l "ko" -md -d -s
co-op-review -l "ko"
```

## Konfigurationsfejl

### Ingen udbyder af sprogmodeller

Fejl:

```text
No language model configuration found.
```

Løsning:

- Konfigurer Azure OpenAI, OpenAI eller Anthropic.
- Kontrollér, at variablerne findes i det miljø, hvor kommandoen køres.
- Til lokal brug skal du placere dem i `.env` i projektets rodmappe.

Se [Konfiguration](configuration.md).

### Advarsel om udfasning af billedanalyse

Advarslen betyder, at billedoversættelsen bruger Azure Vision Image Analysis 4.0. Microsoft udfaser tjenesten den 25. september 2028. Eksisterende kald kan fortsætte indtil udfasningen. [Vælg en erstatning](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) i dit lokale miljø og dine CI-arbejdsgange.

### Manglende legitimationsoplysninger til billedudbyderen

- For Document Intelligence Read skal du angive `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`, `AZURE_AI_SERVICE_API_KEY` og `AZURE_AI_SERVICE_ENDPOINT`.
- For standardudbyderen GPT-6.1 Terra skal du kontrollere Azure OpenAI-legitimationsoplysningerne og udrulningen. Hvis udrulningen mangler, skal du kontrollere `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` på den konfigurerede ressource.
- Hvis du kun vil oversætte tekst, skal du bruge `-md`, `-nb` eller begge dele.

### Ugyldig nøgle eller slutpunkt

Symptomer kan omfatte `401`, anonymiserede tilladelsesfejl eller fejl ved adgang til slutpunktet.

Løsning:

- Kontrollér, at nøglen tilhører den samme Azure-ressource som slutpunktet.
- Kontrollér, at ressourcen understøtter den valgte billedudbyder, når du bruger `-img`.
- Kontrollér, at navnet på Azure OpenAI-udrulningen og API-versionen stemmer overens med din udrulning.
- Kør med fejlfindingslogfiler: `translate -l "ko" -md -d -s`.

## Ingen filer blev oversat

Almindelige årsager:

- De valgte flag passer ikke til dine filer.
- Der findes allerede oversatte filer.
- Kildefilerne ligger i mapper, der er udelukket.
- Kommandoen køres fra den forkerte projektrodmappe.

Kontroller:

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -nb --dry-run
translate -l "ko" -img --dry-run
```

Brug `--root-dir` når kommandoen køres uden for projektets rodmappe.

## Uventet linkadfærd

Omskrivning af links afhænger af de valgte indholdstyper:

- `-nb` inkluderet: links til notesbøger kan føre til oversatte notesbøger.
- `-nb` udelukket: links til notesbøger kan fortsat føre til kilde-notesbøger.
- `-img` inkluderet: billedlinks kan føre til oversatte billeder.
- `-img` udelukket: billedlinks kan fortsat føre til kildebilleder.

Kør en fuld indholdsoversættelse, hvis alle interne links skal foretrække oversatte filer:

```bash
translate -l "ko" -md -nb -img
```

Gennemgå links efter oversættelsen:

```bash
co-op-review -l "ko"
```

## Problemer med Markdown-gengivelse

Hvis oversat Markdown gengives forkert:

- Kontrollér, at frontmatter begynder og slutter med `---`.
- Kontrollér, at antallet af kodehegn er ens i kildefilerne og de oversatte filer.
- Kør `co-op-review` for at fange almindelige strukturproblemer.
- Oversæt den pågældende fil igen, hvis outputtet er beskadiget.

```bash
co-op-review -l "ko" --format github
```

## GitHub-handlingen blev kørt, men der blev ikke oprettet en pull-anmodning

Hvis `peter-evans/create-pull-request` rapporterer, at grenen ikke ligger foran basisgrenen, fandt arbejdsgangen ingen filer, der kunne indsendes.

Sandsynlige årsager:

- Oversættelseskørslen medførte ingen ændringer.
- `.gitignore` udelukker `translations/`, `translated_images/`, eller oversatte notesbøger.
- `add-paths` stemmer ikke overens med de genererede outputmapper.
- Oversættelsestrinnet blev afsluttet før tid.

Løsninger:

1. Kontrollér, at de genererede filer findes i `translations/` eller `translated_images/`.
2. Kontrollér, at `.gitignore` ikke ignorerer genererede filer.
3. Brug matchende `add-paths`:

   ```yaml
   with:
     add-paths: |
       translations/
       translated_images/
   ```

4. Føj midlertidigt fejlfindingsflag til oversættelseskommandoen:

   ```bash
   translate -l "ko" -md -d -s
   ```

5. Kontrollér, at arbejdsgangens tilladelser omfatter:

   ```yaml
   permissions:
     contents: write
     pull-requests: write
   ```

## Oversættelseskvalitet

Maskinoversættelser kan kræve menneskelig gennemgang. Brug `evaluate` kun, når du ønsker eksperimentel kvalitetsvurdering og arbejdsgange til reparation af resultater med lav sikkerhed.

!!! advarsel "Eksperimentel"
    `evaluate` kan bruge regelbaserede og LLM-baserede kontroller, og dens scoringsmodel og håndtering af metadata kan ændre sig. Undlad at gøre den til et obligatorisk CI-krav, medmindre din arbejdsgang er forberedt på ændringer.

Brug `co-op-review` i stedet til deterministiske CI-kontroller.
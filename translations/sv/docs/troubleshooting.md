# Felsökning

Använd den här sidan när en översättningskörning oväntat lyckas, misslyckas under konfigurationen eller ger resultat som behöver granskas.

## Börja här

1. Kör först ett avgränsat kommando, till exempel `translate -l "ko" -md`.
2. Lägg till `-d` för felsökningsloggar i konsolen.
3. Lägg till `-s` för att spara felsökningsloggar under `<root-dir>/logs/`.
4. Kör `co-op-review` efter översättningen för att kontrollera aktualitet, struktur och lokala länkar.

```bash
translate -l "ko" -md -d -s
co-op-review -l "ko"
```

## Konfigurationsfel

### Ingen språkmodellleverantör

Fel:

```text
No language model configuration found.
```

Åtgärd:

- Konfigurera Azure OpenAI, OpenAI eller Anthropic.
- Kontrollera att variablerna finns i den miljö där kommandot körs.
- För lokal användning lägger du dem i `.env` i projektroten.

Se [Konfiguration](configuration.md).

### Varningsmeddelande om att bildanalys avvecklas

Varningen innebär att bildöversättning använder Azure Vision Image Analysis 4.0. Microsoft kommer att avveckla tjänsten den 25 september 2028. Befintliga anrop kan fortsätta fungera fram till avvecklingen. [Välj en ersättning](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) i din lokala miljö och dina CI-arbetsflöden.

### Autentiseringsuppgifter för bildleverantören saknas

- För Document Intelligence Read anger du `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`, `AZURE_AI_SERVICE_API_KEY` och `AZURE_AI_SERVICE_ENDPOINT`.
- För standardleverantören GPT-6.1 Terra kontrollerar du Azure OpenAI-autentiseringsuppgifterna och distributionen. Om distributionen saknas kontrollerar du `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` på den konfigurerade resursen.
- Om du bara vill översätta text använder du `-md`, `-nb` eller båda.

### Ogiltig nyckel eller slutpunkt

Symtomen kan omfatta `401`, maskerade behörighetsfel eller fel vid åtkomst till slutpunkten.

Åtgärd:

- Kontrollera att nyckeln hör till samma Azure-resurs som slutpunkten.
- Kontrollera att resursen stöder den valda bildleverantören när du använder `-img`.
- Kontrollera att Azure OpenAI-distributionens namn och API-version stämmer överens med distributionen.
- Kör med felsökningsloggar: `translate -l "ko" -md -d -s`.

## Inga filer översattes

Vanliga orsaker:

- De valda flaggorna passar inte dina filer.
- Det finns redan översatta filer.
- Källfilerna ligger i exkluderade kataloger.
- Kommandot körs från fel projektrot.

Kontroller:

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -nb --dry-run
translate -l "ko" -img --dry-run
```

Använd `--root-dir` när kommandot körs utanför projektroten.

## Oväntat länkbeteende

Omskrivning av länkar beror på valda innehållstyper:

- `-nb` inkluderade: notebook-länkar kan peka på översatta notebooks.
- `-nb` exkluderade: notebook-länkar kan fortsätta peka på källnotebooks.
- `-img` inkluderade: bildlänkar kan peka på översatta bilder.
- `-img` exkluderade: bildlänkar kan fortsätta peka på källbilder.

Kör en fullständig innehållsöversättning när alla interna länkar ska prioritera översatta resultat:

```bash
translate -l "ko" -md -nb -img
```

Granska länkar efter översättningen:

```bash
co-op-review -l "ko"
```

## Problem med Markdown-rendering

Om översatt Markdown renderas felaktigt:

- Kontrollera att frontmatter börjar och slutar med `---`.
- Kontrollera att antalet kodstängsel är detsamma i källfilerna och de översatta filerna.
- Kör `co-op-review` för att upptäcka vanliga strukturproblem.
- Översätt den specifika filen igen om resultatet har skadats.

```bash
co-op-review -l "ko" --format github
```

## GitHub-åtgärden kördes men ingen pull request skapades

Om `peter-evans/create-pull-request` rapporterar att grenen inte ligger före basgrenen hittade arbetsflödet inga filer att checka in.

Troliga orsaker:

- Översättningskörningen gjorde inga ändringar.
- `.gitignore` exkluderar `translations/`, `translated_images/`, eller översatta notebooks.
- `add-paths` matchar inte de genererade utdatakatalogerna.
- Översättningssteget avslutades i förtid.

Åtgärder:

1. Kontrollera att genererade filer finns i `translations/` eller `translated_images/`.
2. Kontrollera att `.gitignore` inte ignorerar genererade resultat.
3. Använd matchande `add-paths`:

   ```yaml
   with:
     add-paths: |
       translations/
       translated_images/
   ```

4. Lägg tillfälligt till felsökningsflaggor i översättningskommandot:

   ```bash
   translate -l "ko" -md -d -s
   ```

5. Kontrollera att arbetsflödesbehörigheterna omfattar:

   ```yaml
   permissions:
     contents: write
     pull-requests: write
   ```

## Översättningskvalitet

Maskinöversättningar kan behöva granskas av en människa. Använd `evaluate` endast när du vill ha experimentell kvalitetspoängsättning och arbetsflöden för reparation av resultat med låg konfidens.

!!! varning "Experimentellt"
    `evaluate` kan använda regelbaserade och LLM-baserade kontroller, och poängsättningsmodellen samt hanteringen av metadata kan ändras. Ta inte med det i obligatoriska CI-kontroller om inte arbetsflödet är förberett på ändringar.

För deterministiska CI-kontroller använder du `co-op-review` i stället.
# Översätt, redigera och granska ett litet projekt

Börja med två korta Markdown-filer och ett målspråk. Du får se var översättningarna skrivs, vad som händer när källan ändras och hur du kontrollerar resultatet.

## Uppmätta resultat

Exemplet kördes den 19 september 2026 med Co-op Translator 0.21.0 och Azure OpenAI (`gpt-5-mini`). De oförändrade CLI-kommandona anropades via Clicks `CliRunner` med det byggda hjulet och befintliga Python-beroenden.

| Steg | Resultat |
| --- | --- |
| Förhandsgranskning | Avslutningskod 0; ingen modellöversättning begärdes |
| Inledande översättning | Avslutningskod 0; 27,36 sekunder |
| Inledande granskning | Avslutningskod 0 |
| Redigera README och granska | Avslutningskod 1; inaktuell översättning upptäcktes |
| Uppdatera översättningen | Avslutningskod 0; 22,17 sekunder |
| Granskning efter uppdatering | Avslutningskod 0; inga fel eller varningar |
| Oförändrad guide | Identiska byte före och efter README-uppdateringen |
| Kör igen | Identiska kontrollsummor för alla översättningsfiler; avslutningskod 0 |

Det här är enskilda mätningar från körningarna, inte prestandagarantier. Installationstiden ingår inte; kostnaden för leverantören mättes inte. Även en oförändrad körning kan utföra en hälsokontroll av leverantören.

Granska den [inledande översättningen](../../../docs/assets/demo/before.txt), [uppdaterade översättningen](../../../docs/assets/demo/after.txt), [fullständiga översättningsdiffen](../../../docs/assets/demo/update.diff), [inaktuella granskningen](../../../docs/assets/demo/review-stale.txt), [slutliga granskningen](../../../docs/assets/demo/review-after.txt)och [körningsinformationen](../../../docs/assets/demo/results.json). En översättning av hela filen kan ändra annan formulering, vilket den sparade diffen visar. Båda textartefakterna behåller den genererade friskrivningen.

Mänsklig granskning är fortfarande viktig: den sparade uppdateringen använder `[사용 가이드](guide.md)을`; den koreanska partikeln bör vara `[사용 가이드](guide.md)를`. Textartefakterna behåller den här utdata i stället för att presentera en redigerad översättning som modellutdata. Den strukturella granskningen godkänns trots detta språkproblem.

## 1. Förbered en liten mapp

Använd Python 3.11–3.14 och [konfigurationen av den virtuella miljön](configuration.md#local-runtime-setup). Versionen som anges nedan återskapar det dokumenterade exemplet med 0.21.0; den är inte den rekommenderade versionen för ett nytt projekt. Följ konfigurationsguiden när du skapar en ny installation. [Agentarbetsflöden](agents.md) kräver 0.22.0 eller senare.

Installera den dokumenterade versionen för att återskapa det här exemplet:

```bash
python -m pip install co-op-translator==0.21.0
mkdir translation-demo
cd translation-demo
git init
```

Ladda ned [README.txt](../../../docs/assets/demo/README.txt) och [guide.txt](../../../docs/assets/demo/guide.txt) till den här mappen och spara dem som `README.md` och `guide.md`. De är små, fiktiva projektdokument; ingen programinstallation behövs.

README-filen innehåller ett kodblock och en länk till `guide.md`. Dess sista mening är:

```text
Notes are saved locally.
```

Behåll bara de här två källdokumenten i mappen. Kör alla följande kommandon i `translation-demo` och de fungerar i Bash och PowerShell.

## 2. Förhandsgranska utan autentiseringsuppgifter

```bash
translate -l "ko" -md --dry-run
```

Förhandsgranskningen uppskattar översättningsarbetet utan att anropa en modell eller skriva några översättningar. Tokenuppskattningar är inte en kostnadsuppgift. Den första körningen bör identifiera båda Markdown-filerna som nytt arbete.

## 3. Välj en leverantör och översätt

Konfigurera en leverantör med hjälp av [konfigurationsguiden](configuration.md): Azure OpenAI, OpenAI eller Anthropic. Textöversättning med OpenAI och Anthropic kräver inget Azure-konto. Bildtjänster behövs inte för det här exemplet.

Om du använder en lokal `.env` fil lägger du till `.env` i mappens `.gitignore`. Översättningsanrop använder ditt leverantörskonto och kan medföra kostnader.

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Öppna `translations/ko/README.md` och `translations/ko/guide.md`. Kontrollera den koreanska formuleringen, kodblocket och länken från den översatta README-filen till den översatta guiden. Formuleringarna varierar mellan modeller.

`co-op-review` kontrollerar aktualitet, struktur och lokala länkar. Ett godkänt resultat garanterar inte språklig korrekthet. Åtgärda eventuella rapporterade fel innan du fortsätter.

Spara den godkända utgångspunkten med Git ((konfigurera din Git-identitet först om det behövs)):

```bash
git add README.md guide.md translations
git commit -m "Record initial Korean translation"
```

## 4. Ändra källan

I `README.md`ersätter du `Notes are saved locally.` med:

```text
Notes are saved locally as Markdown files.
```

Låt `guide.md` vara oförändrad. Kör sedan:

```bash
co-op-review -l "ko"
translate -l "ko" -md --dry-run
```

Granskningen bör rapportera att README-översättningen är inaktuell och avslutas med fel. Det här är det förväntade mellanläget. Förhandsgranskningen bör identifiera arbete för den ändrade README-filen.

## 5. Uppdatera och granska diffen

```bash
translate -l "ko" -md
git diff -- README.md translations/ko/README.md
git diff -- translations/ko/guide.md
co-op-review -l "ko"
```

Granska den faktiska diffen: standardinställningen för CLI översätter den ändrade filen på nytt, så modellen kan också ändra annan formulering i filen. Den oförändrade guiden bör inte ha någon diff. Granskningen bör inte längre rapportera README-filen som inaktuell. Undersök eventuella andra resultat i stället för att ignorera dem.

Bevarande av mänskliga Markdown-redigeringar på blocknivå kräver en valfri leverantör för översättningstillstånd i [Python API](api.md). Det är inte aktiverat med de här CLI-kommandona.

## 6. Kör igen utan ändringar

Checka in den uppdaterade källan och översättningen:

```bash
git add README.md translations
git commit -m "Update Korean translation after source edit"
translate -l "ko" -md
git diff --exit-code -- translations
```

Med aktuella översättningar och oförändrad konfiguration hoppar översättaren över filerna. Det sista Git-kommandot bör inte ge någon diff och avslutas utan fel.

## Nästa steg

- [Översätt endast en README-fil och öppna en pull request](github-actions.md#your-first-readme-translation-pr).
- [Välj CLI, Python API eller MCP](workflows.md).
- [Rapportera ett översättningsproblem utan att programmera](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml).
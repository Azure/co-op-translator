# Oversæt, rediger og gennemgå et lille projekt

Start med to korte Markdown-filer og ét målsprog. Du kan se, hvor oversættelser skrives, hvad der sker, når kildeteksten ændres, og hvordan du kontrollerer resultatet.

## Registrerede resultater

Eksemplet blev kørt den 19. september 2026 med Co-op Translator 0.21.0 og Azure OpenAI (`gpt-5-mini`). De uændrede CLI-kommandoer blev kaldt via Clicks `CliRunner` med den byggede wheel-fil og eksisterende Python-afhængigheder.

| Trin | Resultat |
| --- | --- |
| Forhåndsvisning | Afslutningskode 0; ingen modeloversættelse anmodet |
| Indledende oversættelse | Afslutningskode 0; 27,36 sekunder |
| Indledende gennemgang | Afslutningskode 0 |
| Rediger README, og gennemgå | Afslutningskode 1; forældet oversættelse registreret |
| Opdater oversættelsen | Afslutningskode 0; 22,17 sekunder |
| Gennemgang efter opdatering | Afslutningskode 0; ingen fejl eller advarsler |
| Uændret vejledning | Identiske bytes før og efter README-opdateringen |
| Kør igen | Afslutningskode 0; identiske hashværdier for alle oversættelsesfiler |

Dette er individuelle målinger fra kørsler, ikke garantier for ydeevnen. Opsætningstid er ikke medregnet; udbyderens fakturering blev ikke målt. En uændret kørsel kan stadig foretage et sundhedstjek af udbyderen.

Undersøg [den indledende oversættelse](../../../docs/assets/demo/before.txt), [den opdaterede oversættelse](../../../docs/assets/demo/after.txt), [den fulde forskel mellem oversættelserne](../../../docs/assets/demo/update.diff), [den forældede gennemgang](../../../docs/assets/demo/review-stale.txt), [den endelige gennemgang](../../../docs/assets/demo/review-after.txt)samt [oplysninger om kørslen](../../../docs/assets/demo/results.json). Oversættelse af hele filen kan ændre anden ordlyd, som den registrerede forskel viser. Begge tekstartefakter bevarer den genererede ansvarsfraskrivelse.

Menneskelig gennemgang er stadig vigtig: Den registrerede opdatering bruger `[사용 가이드](guide.md)을`; den koreanske partikel bør være `[사용 가이드](guide.md)를`. Tekstartefakterne bevarer dette output, i stedet for at præsentere en redigeret oversættelse som modeloutput. Den strukturelle gennemgang består trods dette ordlydsproblem.

## 1. Klargør en lille mappe

Brug Python 3.11–3.14 og [opsætningen af det virtuelle miljø](configuration.md#local-runtime-setup). Fastlåsningen nedenfor genskaber det registrerede eksempel med 0.21.0; det er ikke den anbefalede version til et nyt projekt. Følg konfigurationsvejledningen, når du opretter et nyt miljø. [Agentarbejdsgange](agents.md) kræver 0.22.0 eller nyere.

Installér den registrerede version for at genskabe dette eksempel:

```bash
python -m pip install co-op-translator==0.21.0
mkdir translation-demo
cd translation-demo
git init
```

Download [README.txt](../../../docs/assets/demo/README.txt) og [guide.txt](../../../docs/assets/demo/guide.txt) til denne mappe, og gem dem som `README.md` og `guide.md`. De er små, fiktive projektdokumenter; det er ikke nødvendigt at installere et program.

README-filen indeholder en kodeblok og et link til `guide.md`. Dens sidste sætning er:

```text
Notes are saved locally.
```

Behold kun disse to kildedokumenter i denne mappe. Alle følgende kommandoer køres i `translation-demo` og fungerer i Bash og PowerShell.

## 2. Forhåndsvisning uden legitimationsoplysninger

```bash
translate -l "ko" -md --dry-run
```

Forhåndsvisningen anslår oversættelsesarbejdet uden at kalde en model eller skrive oversættelser. Tokenestimater er ikke et tilbud på fakturering. Den første kørsel bør identificere begge Markdown-filer som nyt arbejde.

## 3. Vælg en udbyder, og oversæt

Konfigurér én udbyder ved hjælp af [konfigurationsvejledningen](configuration.md): Azure OpenAI, OpenAI eller Anthropic. Tekstoversættelse med OpenAI og Anthropic kræver ikke en Azure-konto. Billedtjenester er ikke nødvendige i dette eksempel.

Hvis du bruger en lokal `.env` fil, skal du føje `.env` til denne mappes `.gitignore`. Oversættelseskald bruger din udbyderkonto og kan medføre omkostninger.

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Åbn `translations/ko/README.md` og `translations/ko/guide.md`. Kontrollér den koreanske ordlyd, kodeblokken og linket fra den oversatte README-fil til den oversatte vejledning. Outputordlyden varierer efter model.

`co-op-review` kontrollerer aktualitet, struktur og lokale links. Et bestået resultat garanterer ikke sproglig nøjagtighed. Afhjælp eventuelle rapporterede fejl, før du fortsætter.

Registrér den vellykkede grundtilstand med Git ((konfigurér først din Git-identitet, hvis det er nødvendigt)):

```bash
git add README.md guide.md translations
git commit -m "Record initial Korean translation"
```

## 4. Rediger kilden

I `README.md`skal du erstatte `Notes are saved locally.` med:

```text
Notes are saved locally as Markdown files.
```

Lad `guide.md` være uændret. Kør derefter:

```bash
co-op-review -l "ko"
translate -l "ko" -md --dry-run
```

Gennemgangen bør rapportere, at README-oversættelsen er forældet, og afslutte uden succes. Dette er den forventede mellemliggende tilstand. Forhåndsvisningen bør identificere arbejde for den ændrede README-fil.

## 5. Opdatér, og undersøg forskellen

```bash
translate -l "ko" -md
git diff -- README.md translations/ko/README.md
git diff -- translations/ko/guide.md
co-op-review -l "ko"
```

Undersøg den faktiske forskel: CLI'et oversætter som standard den ændrede fil igen, så modellen kan også ændre anden ordlyd i den fil. Den uændrede vejledning bør ikke have nogen forskel. Gennemgangen bør ikke længere rapportere README-filen som forældet; undersøg eventuelle andre fund i stedet for at ignorere dem.

Bevarelse af menneskelige Markdown-redigeringer på blokniveau kræver en valgfri oversættelsestilstandsudbyder i [Python-API'et](api.md). Den er ikke aktiveret af disse CLI-kommandoer.

## 6. Kør igen uden ændringer

Commit den opdaterede kilde og oversættelse:

```bash
git add README.md translations
git commit -m "Update Korean translation after source edit"
translate -l "ko" -md
git diff --exit-code -- translations
```

Når oversættelserne er aktuelle, og konfigurationen er uændret, springer oversætteren filerne over. Den sidste Git-kommando bør ikke vise nogen forskel og afsluttes med succes.

## Næste trin

- [Oversæt kun en README-fil, og opret en pull request](github-actions.md#your-first-readme-translation-pr).
- [Vælg CLI, Python-API eller MCP](workflows.md).
- [Rapportér et oversættelsesproblem uden at kode](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml).
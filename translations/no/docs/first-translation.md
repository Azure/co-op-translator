# Oversett, rediger og gjennomgå et lite prosjekt

Start med to korte Markdown-filer og ett målspråk. Du får se hvor oversettelsene skrives, hva som skjer når kildeteksten endres, og hvordan du kontrollerer resultatet.

## Registrerte resultater

Eksempelet ble kjørt 19. september 2026 med Co-op Translator 0.21.0 og Azure OpenAI (`gpt-5-mini`). De uendrede CLI-kommandoene ble kjørt gjennom Clicks `CliRunner` med den bygde wheel-pakken og eksisterende Python-avhengigheter.

| Trinn | Resultat |
| --- | --- |
| Forhåndsvisning | Avsluttet med kode 0; ingen modelloversettelse ble forespurt |
| Innledende oversettelse | Avsluttet med kode 0; 27,36 sekunder |
| Innledende gjennomgang | Avsluttet med kode 0 |
| Rediger README og gjennomgå | Avsluttet med kode 1; foreldet oversettelse oppdaget |
| Oppdater oversettelsen | Avsluttet med kode 0; 22,17 sekunder |
| Gjennomgang etter oppdatering | Avsluttet med kode 0; ingen feil eller advarsler |
| Uendret veiledning | Identiske byte før og etter oppdateringen av README |
| Kjør på nytt | Avsluttet med kode 0; identiske hasher for alle oversettelsesfiler |

Dette er målinger fra enkeltkjøringer, ikke ytelsesgarantier. Oppsettstid er ikke medregnet, og leverandørkostnader ble ikke målt. En uendret kjøring kan fortsatt utføre en tilstandskontroll av leverandøren.

Se på [den innledende oversettelsen](../../../docs/assets/demo/before.txt), [den oppdaterte oversettelsen](../../../docs/assets/demo/after.txt), [den fullstendige oversettelsesdiffen](../../../docs/assets/demo/update.diff), [den foreldede gjennomgangen](../../../docs/assets/demo/review-stale.txt), [den endelige gjennomgangen](../../../docs/assets/demo/review-after.txt), og [kjøringsdetaljene](../../../docs/assets/demo/results.json). Oversettelse av hele filer kan endre annen ordlyd, slik den registrerte diffen viser. Begge tekstartefaktene beholder den genererte ansvarsfraskrivelsen.

Menneskelig gjennomgang er fortsatt viktig: Den registrerte oppdateringen bruker `[사용 가이드](guide.md)을`; den koreanske partikkelen bør være `[사용 가이드](guide.md)를`. Tekstartefaktene beholder denne utdataen uendret i stedet for å presentere en redigert oversettelse som modellutdata. Den strukturelle gjennomgangen består til tross for dette ordvalget.

## 1. Klargjør en liten mappe

Bruk Python 3.11–3.14 og [oppsett av virtuelt miljø](configuration.md#local-runtime-setup). Versjonen nedenfor gjenskaper det registrerte eksempelet med 0.21.0; den er ikke anbefalt versjon for et nytt prosjekt. Følg konfigurasjonsveiledningen når du setter opp et nytt prosjekt. [Agentarbeidsflyter](agents.md) krever 0.22.0 eller nyere.

Installer den registrerte versjonen for å gjenskape dette eksempelet:

```bash
python -m pip install co-op-translator==0.21.0
mkdir translation-demo
cd translation-demo
git init
```

Last ned [README.txt](../../../docs/assets/demo/README.txt) og [guide.txt](../../../docs/assets/demo/guide.txt) til denne mappen, og lagre dem som `README.md` og `guide.md`. Dette er små, fiktive prosjektdokumenter; du trenger ikke å installere noe program.

README inneholder en kodeblokk og en lenke til `guide.md`. Den siste setningen er:

```text
Notes are saved locally.
```

Ha bare disse to kildedokumentene i denne mappen. Kjør alle de følgende kommandoene i `translation-demo` og de fungerer i Bash og PowerShell.

## 2. Forhåndsvis uten legitimasjon

```bash
translate -l "ko" -md --dry-run
```

Forhåndsvisningen anslår oversettelsesarbeidet uten å kalle en modell eller skrive oversettelser. Tokenanslag er ikke et kostnadsoverslag. Den første kjøringen skal identifisere begge Markdown-filene som nytt arbeid.

## 3. Velg en leverandør og oversett

Konfigurer én leverandør ved hjelp av [konfigurasjonsveiledningen](configuration.md): Azure OpenAI, OpenAI eller Anthropic. Tekstoversettelse med OpenAI og Anthropic krever ikke en Azure-konto. Du trenger ikke bildetjenester i dette eksempelet.

Hvis du bruker en lokal `.env` fil, legger du den til `.env` i denne mappen. Oversettelseskallene bruker leverandørkontoen din og kan medføre kostnader. `.gitignore`.

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Åpne `translations/ko/README.md` og `translations/ko/guide.md`. Kontroller den koreanske ordlyden, kodeblokken og lenken fra den oversatte README-filen til den oversatte veiledningen. Ordlyden i utdataene varierer fra modell til modell.

`co-op-review` kontrollerer om oversettelsen er oppdatert, strukturen og lokale lenker. Et bestått resultat bekrefter ikke språklig nøyaktighet. Løs eventuelle rapporterte feil før du fortsetter.

Registrer den vellykkede grunnlinjen med Git (konfigurer Git-identiteten din først om nødvendig):

```bash
git add README.md guide.md translations
git commit -m "Record initial Korean translation"
```

## 4. Endre kilden

I `README.md`erstatter du `Notes are saved locally.` med:

```text
Notes are saved locally as Markdown files.
```

La `guide.md` stå uendret. Kjør deretter:

```bash
co-op-review -l "ko"
translate -l "ko" -md --dry-run
```

Gjennomgangen skal rapportere at README-oversettelsen er utdatert og avsluttes uten å lykkes. Dette er den forventede mellomtilstanden. Forhåndsvisningen skal identifisere arbeid for den endrede README-filen.

## 5. Oppdater og undersøk diffen

```bash
translate -l "ko" -md
git diff -- README.md translations/ko/README.md
git diff -- translations/ko/guide.md
co-op-review -l "ko"
```

Undersøk den faktiske diffen: Standard-CLI-en oversetter den endrede filen på nytt, så modellen kan også revidere annen ordlyd i den filen. Den uendrede veiledningen skal ikke ha noen diff. Gjennomgangen skal ikke lenger rapportere README-filen som utdatert. Undersøk eventuelle andre funn i stedet for å ignorere dem.

Bevaring av menneskelige Markdown-redigeringer på blokknivå krever en valgfri leverandør for oversettelsestilstand i [Python API](api.md). Den er ikke aktivert av disse CLI-kommandoene.

## 6. Kjør på nytt uten endringer

Commit de oppdaterte kilde- og oversettelsesfilene:

```bash
git add README.md translations
git commit -m "Update Korean translation after source edit"
translate -l "ko" -md
git diff --exit-code -- translations
```

Når oversettelsene er oppdaterte og konfigurasjonen er uendret, hopper oversetteren over filene. Den siste Git-kommandoen skal ikke produsere noen diff og skal avsluttes uten feil.

## Neste steg

- [Oversett bare en README og åpne en pull-forespørsel](github-actions.md#your-first-readme-translation-pr).
- [Velg CLI, Python API eller MCP](workflows.md).
- [Rapporter et oversettelsesproblem uten å kode](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml).
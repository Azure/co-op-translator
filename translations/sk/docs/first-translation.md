# Preložte, upravte a skontrolujte malý projekt

Začnite s dvoma krátkymi súbormi Markdown a jedným cieľovým jazykom. Uvidíte, kam sa zapisujú preklady, čo sa stane pri zmene zdroja a ako skontrolovať výsledok.

## Zaznamenané výsledky

Príklad bol spustený 19. septembra 2026 s Co-op Translator 0.21.0 a Azure OpenAI (`gpt-5-mini`). Neupravené príkazy CLI boli spustené prostredníctvom Click `CliRunner` s použitím zostaveného wheelu a existujúcich závislostí Pythonu.

| Krok | Výsledok |
| --- | --- |
| Náhľad | Ukončenie s kódom 0; nevyžiadal sa preklad modelom |
| Počiatočný preklad | Ukončenie s kódom 0; 27,36 sekundy |
| Počiatočná kontrola | Ukončenie s kódom 0 |
| Úprava súboru README a kontrola | Ukončenie s kódom 1; zistený zastaraný preklad |
| Aktualizácia prekladu | Ukončenie s kódom 0; 22,17 sekundy |
| Kontrola po aktualizácii | Ukončenie s kódom 0; bez chýb a upozornení |
| Nezmenená príručka | Pred aktualizáciou súboru README aj po nej identické bajty |
| Opätovné spustenie | Ukončenie s kódom 0; identické kontrolné súčty všetkých prekladových súborov |

Ide o merania jednotlivých spustení, nie o záruky výkonu. Čas nastavenia sa nezapočítava; poplatky poskytovateľa sa nemerali. Aj pri nezmenenom spustení sa môže vykonať kontrola stavu poskytovateľa.

Pozrite si [počiatočný preklad](../../../docs/assets/demo/before.txt), [aktualizovaný preklad](../../../docs/assets/demo/after.txt), [úplný rozdiel v preklade](../../../docs/assets/demo/update.diff), [kontrolu zastarania](../../../docs/assets/demo/review-stale.txt), [záverečnú kontrolu](../../../docs/assets/demo/review-after.txt)a [podrobnosti o spustení](../../../docs/assets/demo/results.json). Preklad celého súboru môže zmeniť aj iné formulácie, ako ukazuje zaznamenaný rozdiel. V oboch textových artefaktoch zostáva vygenerované upozornenie.

Ľudská kontrola je stále dôležitá: zaznamenaná aktualizácia používa `[사용 가이드](guide.md)을`; v kórejčine by sa mala použiť častica `[사용 가이드](guide.md)를`. Textové artefakty ponechávajú tento výstup nezmenený, namiesto toho, aby upravený preklad vydávali za výstup modelu. Štrukturálna kontrola napriek tejto formulácii prejde.

## 1. Pripravte malý priečinok

Použite Python 3.11–3.14 a [nastavenie virtuálneho prostredia](configuration.md#local-runtime-setup). Nižšie uvedená verzia reprodukuje zaznamenaný príklad s verziou 0.21.0; nejde o odporúčanú verziu pre nový projekt. Pri novom nastavení postupujte podľa konfiguračnej príručky. [Pracovné postupy agentov](agents.md) vyžadujú verziu 0.22.0 alebo novšiu.

Ak chcete reprodukovať tento príklad, nainštalujte zaznamenanú verziu:

```bash
python -m pip install co-op-translator==0.21.0
mkdir translation-demo
cd translation-demo
git init
```

Stiahnite [README.txt](../../../docs/assets/demo/README.txt) a [guide.txt](../../../docs/assets/demo/guide.txt) do tohto priečinka a uložte ich pod názvami `README.md` a `guide.md`. Ide o malé fiktívne projektové dokumenty; inštalácia aplikácie nie je potrebná.

Súbor README obsahuje blok kódu a odkaz na `guide.md`. Jeho posledná veta znie:

```text
Notes are saved locally.
```

V tomto priečinku ponechajte iba tieto dva zdrojové dokumenty. Všetky nasledujúce príkazy spúšťajte v priečinku `translation-demo` a fungujú v Bash aj PowerShelli.

## 2. Zobrazte náhľad bez prihlasovacích údajov

```bash
translate -l "ko" -md --dry-run
```

Náhľad odhaduje rozsah prekladových prác bez volania modelu a zapisovania prekladov. Odhad počtu tokenov nie je cenovou ponukou. Pri prvom spustení by sa oba súbory Markdown mali označiť ako nové úlohy.

## 3. Vyberte poskytovateľa a preložte

Nakonfigurujte jedného poskytovateľa podľa [konfiguračnej príručky](configuration.md): Azure OpenAI, OpenAI alebo Anthropic. Na preklad textu cez OpenAI a Anthropic nepotrebujete účet Azure. Obrazové služby nie sú v tomto príklade potrebné.

Ak používate lokálny súbor `.env` , pridajte `.env` do priečinka tohto `.gitignore`. Volania prekladových služieb využívajú váš účet u poskytovateľa a môžu byť spoplatnené.

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Otvorte `translations/ko/README.md` a `translations/ko/guide.md`. Skontrolujte kórejské znenie, blok kódu a odkaz z preloženého súboru README na preloženú príručku. Znenie výstupu sa líši podľa modelu.

`co-op-review` kontroluje aktuálnosť, štruktúru a miestne odkazy. Úspešný výsledok nepotvrdzuje jazykovú správnosť. Pred pokračovaním vyriešte všetky nahlásené chyby.

Zaznamenajte úspešný východiskový stav pomocou Gitu (v prípade potreby najprv nakonfigurujte svoju identitu v Gite):

```bash
git add README.md guide.md translations
git commit -m "Record initial Korean translation"
```

## 4. Zmeňte zdroj

V súbore `README.md`nahraďte `Notes are saved locally.` týmto textom:

```text
Notes are saved locally as Markdown files.
```

Ponechajte `guide.md` nezmenený. Potom spustite:

```bash
co-op-review -l "ko"
translate -l "ko" -md --dry-run
```

Kontrola by mala nahlásiť, že preklad súboru README je zastaraný, a skončiť neúspešne. Ide o očakávaný priebežný stav. Náhľad by mal označiť zmenený súbor README ako úlohu, ktorú treba spracovať.

## 5. Aktualizujte a skontrolujte rozdiel

```bash
translate -l "ko" -md
git diff -- README.md translations/ko/README.md
git diff -- translations/ko/guide.md
co-op-review -l "ko"
```

Skontrolujte skutočný rozdiel: predvolené rozhranie CLI znova prekladá zmenený súbor, takže model môže upraviť aj ďalšie formulácie v danom súbore. V nezmenenej príručke by sa nemal objaviť žiadny rozdiel. Kontrola by už nemala označovať súbor README za zastaraný; všetky ostatné zistenia preskúmajte a neignorujte ich.

Zachovanie úprav Markdownu vykonaných človekom na úrovni blokov vyžaduje voliteľného poskytovateľa stavu prekladu v [rozhraní Python API](api.md). Tieto príkazy CLI ho nezapínajú.

## 6. Znova spustite bez zmien

Potvrďte aktualizovaný zdrojový súbor a preklad:

```bash
git add README.md translations
git commit -m "Update Korean translation after source edit"
translate -l "ko" -md
git diff --exit-code -- translations
```

Ak sú preklady aktuálne a konfigurácia sa nezmenila, prekladač súbory preskočí. Posledný príkaz Git by nemal zobraziť žiadne rozdiely a mal by sa úspešne ukončiť.

## Ďalšie kroky

- [Preložte iba súbor README a otvorte požiadavku na zlúčenie](github-actions.md#your-first-readme-translation-pr).
- [Vyberte si CLI, Python API alebo MCP](workflows.md).
- [Nahláste problém s prekladom bez programovania](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml).
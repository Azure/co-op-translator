# Přeložte, upravte a zkontrolujte malý projekt

Začněte dvěma krátkými soubory Markdown a jedním cílovým jazykem. Uvidíte, kam se zapisují překlady, co se stane při změně zdroje a jak zkontrolovat výsledek.

## Zaznamenané výsledky

Příklad byl spuštěn 19. září 2026 s Co-op Translator 0.21.0 a Azure OpenAI (`gpt-5-mini`). Nezměněné příkazy CLI byly vyvolány prostřednictvím Click `CliRunner` s použitím sestaveného wheelu a existujících závislostí Pythonu.

| Krok | Výsledek |
| --- | --- |
| Náhled | Ukončení 0; nebyl vyžádán překlad modelem |
| Počáteční překlad | Ukončení 0; 27,36 sekundy |
| Počáteční kontrola | Ukončení 0 |
| Úprava README a kontrola | Ukončení 1; zjištěn zastaralý překlad |
| Aktualizace překladu | Ukončení 0; 22,17 sekundy |
| Kontrola po aktualizaci | Ukončení 0; žádné chyby ani varování |
| Nezměněná příručka | Před aktualizací README i po ní jsou bajty totožné |
| Opětovné spuštění | Ukončení 0; hashe všech souborů překladu jsou totožné |

Jde o měření jednotlivých běhů, nikoli o záruky výkonu. Čas nastavení není zahrnut; náklady účtované poskytovatelem nebyly měřeny. I při nezměněném běhu může proběhnout kontrola stavu poskytovatele.

Prohlédněte si [počáteční překlad](../../../docs/assets/demo/before.txt), [aktualizovaný překlad](../../../docs/assets/demo/after.txt), [úplný diff překladu](../../../docs/assets/demo/update.diff), [kontrolu zastaralosti](../../../docs/assets/demo/review-stale.txt), [závěrečnou kontrolu](../../../docs/assets/demo/review-after.txt), a také [podrobnosti o běhu](../../../docs/assets/demo/results.json). Překlad celého souboru může změnit i další formulace, jak ukazuje zaznamenaný diff. Oba textové artefakty zachovávají vygenerované upozornění.

Lidská kontrola je stále důležitá: zaznamenaná aktualizace používá `[사용 가이드](guide.md)을`; korejská částice by měla být `[사용 가이드](guide.md)를`. Textové artefakty zachovávají tento výstup beze změny, místo aby upravený překlad vydávaly za výstup modelu. Strukturální kontrola navzdory tomuto problému ve formulaci prochází.

## 1. Připravte malou složku

Použijte Python 3.11–3.14 a [nastavení virtuálního prostředí](configuration.md#local-runtime-setup). Níže uvedené připnutí verze slouží k zopakování zaznamenaného příkladu s verzí 0.21.0; nejde o doporučenou verzi pro nový projekt. Při novém nastavení postupujte podle průvodce konfigurací. [Pracovní postupy agentů](agents.md) vyžadují verzi 0.22.0 nebo novější.

Chcete-li tento příklad zopakovat, nainstalujte zaznamenanou verzi:

```bash
python -m pip install co-op-translator==0.21.0
mkdir translation-demo
cd translation-demo
git init
```

Stáhněte [README.txt](../../../docs/assets/demo/README.txt) a [guide.txt](../../../docs/assets/demo/guide.txt) do této složky a uložte je jako `README.md` a `guide.md`. Jde o malé fiktivní projektové dokumenty; není třeba instalovat žádnou aplikaci.

Soubor README obsahuje blok kódu a odkaz na `guide.md`. Jeho závěrečná věta zní:

```text
Notes are saved locally.
```

V této složce ponechte pouze tyto dva zdrojové dokumenty. Všechny následující příkazy spouštějte uvnitř `translation-demo` a fungují v Bash i PowerShellu.

## 2. Náhled bez přihlašovacích údajů

```bash
translate -l "ko" -md --dry-run
```

Náhled odhaduje objem překladatelské práce, aniž by volal model nebo zapisoval překlady. Odhady tokenů nejsou cenovou nabídkou. První běh by měl oba soubory Markdown označit jako novou práci.

## 3. Vyberte poskytovatele a překládejte

Nakonfigurujte jednoho poskytovatele podle [průvodce konfigurací](configuration.md): Azure OpenAI, OpenAI nebo Anthropic. Překlad textu pomocí OpenAI a Anthropic nevyžaduje účet Azure. Obrazové služby nejsou pro tento příklad potřeba.

Pokud používáte místní `.env` soubor, přidejte `.env` do této složky `.gitignore`. Překlady jsou zpracovávány prostřednictvím vašeho účtu u poskytovatele a mohou být zpoplatněny.

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Otevřete `translations/ko/README.md` a `translations/ko/guide.md`. Zkontrolujte korejské znění, blok kódu a odkaz z přeloženého souboru README na přeloženou příručku. Znění výstupu se liší podle modelu.

`co-op-review` kontroluje aktuálnost, strukturu a místní odkazy. Úspěšný výsledek nepotvrzuje jazykovou správnost. Než budete pokračovat, vyřešte všechny nahlášené chyby.

Zaznamenejte úspěšný výchozí stav pomocí Gitu ((v případě potřeby nejprve nakonfigurujte svou identitu v Gitu)):

```bash
git add README.md guide.md translations
git commit -m "Record initial Korean translation"
```

## 4. Změňte zdroj

V souboru `README.md`, nahraďte `Notes are saved locally.` tímto:

```text
Notes are saved locally as Markdown files.
```

Ponechte `guide.md` beze změny. Poté spusťte:

```bash
co-op-review -l "ko"
translate -l "ko" -md --dry-run
```

Kontrola by měla ohlásit, že překlad README je zastaralý, a skončit neúspěšně. Jde o očekávaný mezistav. Náhled by měl označit změněný soubor README jako soubor vyžadující práci.

## 5. Aktualizujte překlad a prohlédněte si diff

```bash
translate -l "ko" -md
git diff -- README.md translations/ko/README.md
git diff -- translations/ko/guide.md
co-op-review -l "ko"
```

Prohlédněte si skutečný diff: výchozí příkaz CLI znovu přeloží změněný soubor, takže model může upravit i další formulace v tomto souboru. U nezměněné příručky by se neměl objevit žádný diff. Kontrola by již neměla hlásit, že je soubor README zastaralý; případné další nálezy prošetřete, místo abyste je ignorovali.

Zachování lidských úprav Markdownu na úrovni bloků vyžaduje volitelného poskytovatele stavu překladu v [Python API](api.md). Tyto příkazy CLI jej nezapínají.

## 6. Spusťte znovu beze změn

Potvrďte aktualizovaný zdroj a překlad:

```bash
git add README.md translations
git commit -m "Update Korean translation after source edit"
translate -l "ko" -md
git diff --exit-code -- translations
```

Pokud jsou překlady aktuální a konfigurace se nezměnila, překladač soubory přeskočí. Závěrečný příkaz Git by neměl zobrazit žádný diff a měl by skončit úspěšně.

## Další kroky

- [Přeložte pouze soubor README a otevřete žádost o začlenění změn](github-actions.md#your-first-readme-translation-pr).
- [Vyberte CLI, Python API nebo MCP](workflows.md).
- [Nahlaste problém s překladem bez programování](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml).
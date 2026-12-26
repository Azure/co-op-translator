# Riešenie problémov

Túto stránku použite, keď sa preklad neočakávane úspešne dokončí, zlyhá počas konfigurácie alebo vytvorí výstup, ktorý treba skontrolovať.

## Začnite tu

1. Najprv spustite príkaz zameraný na konkrétny problém, napríklad `translate -l "ko" -md`.
2. Pridajte `-d` na zobrazenie ladiacich záznamov v konzole.
3. Pridajte `-s` na uloženie ladiacich záznamov do `<root-dir>/logs/`.
4. Po preklade spustite `co-op-review` a skontrolujte aktuálnosť, štruktúru a lokálne odkazy.

```bash
translate -l "ko" -md -d -s
co-op-review -l "ko"
```

## Chyby konfigurácie

### Chýba poskytovateľ jazykového modelu

Chyba:

```text
No language model configuration found.
```

Riešenie:

- Nakonfigurujte Azure OpenAI, OpenAI alebo Anthropic.
- Overte, či sú premenné dostupné v prostredí, v ktorom sa príkaz spúšťa.
- Pri lokálnom použití ich vložte do súboru `.env` v koreňovom adresári projektu.

Pozrite si [Konfigurácia](configuration.md).

### Upozornenie o ukončení podpory analýzy obrázkov

Upozornenie znamená, že sa pri preklade obrázkov používa Azure Vision Image Analysis 4.0. Microsoft túto službu ukončí 25. septembra 2028. Existujúce volania budú fungovať až do ukončenia podpory. [Vyberte náhradu](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) vo svojom lokálnom prostredí a pracovných postupoch CI.

### Chýbajú prihlasovacie údaje poskytovateľa obrázkov

- V prípade Document Intelligence Read nastavte `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`, `AZURE_AI_SERVICE_API_KEY` a `AZURE_AI_SERVICE_ENDPOINT`.
- V prípade predvoleného poskytovateľa GPT-6.1 Terra skontrolujte prihlasovacie údaje a nasadenie Azure OpenAI. Ak nasadenie chýba, overte `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` v nakonfigurovanom prostriedku.
- Ak chcete prekladať iba text, použite `-md`, `-nb` alebo oboje.

### Neplatný kľúč alebo koncový bod

Medzi príznaky môže patriť `401`, chybové hlásenia o nedostatočných povoleniach so skrytými podrobnosťami alebo chyby prístupu ku koncovému bodu.

Riešenie:

- Overte, či kľúč patrí k tomu istému prostriedku Azure ako koncový bod.
- Ak používate `-img`.
- Overte, či sa názov nasadenia Azure OpenAI a verzia API zhodujú s vaším nasadením.
- Spustite príkaz so zapnutými ladiacimi záznamami: `translate -l "ko" -md -d -s`.

## Nepreložili sa žiadne súbory

Bežné príčiny:

- Zvolené príznaky nezodpovedajú vašim súborom.
- Preložené súbory už existujú.
- Zdrojové súbory sa nachádzajú vo vylúčených adresároch.
- Príkaz sa spúšťa z nesprávneho koreňového adresára projektu.

Kontroly:

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -nb --dry-run
translate -l "ko" -img --dry-run
```

Použite `--root-dir` ak sa príkaz spúšťa mimo koreňového adresára projektu.

## Neočakávané správanie odkazov

Úprava odkazov závisí od vybraných typov obsahu:

- `-nb` zahrnuté: odkazy v notebookoch môžu smerovať na preložené notebooky.
- `-nb` vylúčené: odkazy v notebookoch môžu naďalej smerovať na zdrojové notebooky.
- `-img` zahrnuté: odkazy na obrázky môžu smerovať na preložené obrázky.
- `-img` vylúčené: odkazy na obrázky môžu naďalej smerovať na zdrojové obrázky.

Ak majú všetky interné odkazy prednostne smerovať na preložené výstupy, spustite preklad celého obsahu:

```bash
translate -l "ko" -md -nb -img
```

Po preklade skontrolujte odkazy:

```bash
co-op-review -l "ko"
```

## Problémy so zobrazovaním Markdownu

Ak sa preložený Markdown zobrazuje nesprávne:

- Skontrolujte, či sa úvodné metadáta začínajú a končia značkou `---`.
- Skontrolujte, či sa počet ohraničení blokov kódu zhoduje v zdrojových a preložených súboroch.
- Spustite `co-op-review` na odhalenie bežných problémov so štruktúrou.
- Ak je výstup poškodený, preložte daný súbor znova.

```bash
co-op-review -l "ko" --format github
```

## Akcia GitHubu sa spustila, ale nevytvorila sa žiadosť o zlúčenie

Ak `peter-evans/create-pull-request` oznamuje, že vetva neobsahuje oproti základnej vetve žiadne nové zmeny, pracovný postup nenašiel žiadne súbory na potvrdenie.

Možné príčiny:

- Preklad nevytvoril žiadne zmeny.
- `.gitignore` vylučuje `translations/`, `translated_images/`alebo preložené notebooky.
- `add-paths` nezodpovedá vygenerovaným výstupným adresárom.
- Krok prekladu sa ukončil predčasne.

Riešenia:

1. Overte, či sa vygenerované súbory nachádzajú v `translations/` alebo `translated_images/`.
2. Overte, či `.gitignore` nevylučuje vygenerované výstupy.
3. Použite zodpovedajúce `add-paths`:

   ```yaml
   with:
     add-paths: |
       translations/
       translated_images/
   ```

4. Dočasne pridajte do príkazu na preklad ladiace príznaky:

   ```bash
   translate -l "ko" -md -d -s
   ```

5. Overte, či oprávnenia pracovného postupu zahŕňajú:

   ```yaml
   permissions:
     contents: write
     pull-requests: write
   ```

## Kvalita prekladu

Strojové preklady môžu vyžadovať kontrolu človekom. Použite `evaluate` iba vtedy, keď chcete experimentálne hodnotenie kvality a pracovné postupy na opravu prekladov s nízkou mierou istoty.

!!! upozornenie "Experimentálne"
    `evaluate` môže používať kontroly založené na pravidlách aj na LLM a jeho model hodnotenia aj správanie metadát sa môžu meniť. Nezaraďujte ho medzi povinné kontroly CI, pokiaľ váš pracovný postup nie je pripravený na zmeny.

Na deterministické kontroly CI použite `co-op-review` namiesto toho.
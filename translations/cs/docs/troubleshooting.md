# Řešení problémů

Tuto stránku použijte, když překlad proběhne neočekávaně úspěšně, selže během konfigurace nebo vytvoří výstup, který je třeba zkontrolovat.

## Začněte zde

1. Nejprve spusťte cílený příkaz, například `translate -l "ko" -md`.
2. Přidejte `-d` pro ladicí protokoly v konzoli.
3. Přidejte `-s` pro uložení ladicích protokolů do `<root-dir>/logs/`.
4. Po překladu spusťte `co-op-review` a zkontrolujte aktuálnost, strukturu a místní odkazy.

```bash
translate -l "ko" -md -d -s
co-op-review -l "ko"
```

## Chyby konfigurace

### Žádný poskytovatel jazykového modelu

Chyba:

```text
No language model configuration found.
```

Oprava:

- Nakonfigurujte Azure OpenAI, OpenAI nebo Anthropic.
- Ověřte, že proměnné jsou dostupné v prostředí, ve kterém se příkaz spouští.
- Při místním použití je vložte do souboru `.env` v kořenové složce projektu.

Viz [Konfigurace](configuration.md).

### Upozornění na ukončení podpory analýzy obrázků

Upozornění znamená, že překlad obrázků používá Azure Vision Image Analysis 4.0. Microsoft tuto službu ukončí 25. září 2028. Stávající volání lze používat až do ukončení podpory. [Zvolte náhradu](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) ve svém místním prostředí a pracovních postupech CI.

### Chybějící přihlašovací údaje poskytovatele obrázků

- Pro Document Intelligence Read nastavte `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`, `AZURE_AI_SERVICE_API_KEY` a `AZURE_AI_SERVICE_ENDPOINT`.
- U výchozího poskytovatele GPT-6.1 Terra zkontrolujte přihlašovací údaje Azure OpenAI a nasazení. Pokud nasazení chybí, ověřte `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` u nakonfigurovaného prostředku.
- Chcete-li překládat pouze text, použijte `-md`, `-nb` nebo obojí.

### Neplatný klíč nebo koncový bod

Mezi příznaky může patřit `401`, chybové zprávy o oprávněních s odstraněnými citlivými údaji nebo chyby přístupu ke koncovému bodu.

Oprava:

- Ověřte, že klíč patří ke stejnému prostředku Azure jako koncový bod.
- Při použití ověřte, že prostředek podporuje vybraného poskytovatele obrázků `-img`.
- Ověřte, že název nasazení Azure OpenAI a verze API odpovídají vašemu nasazení.
- Spusťte s ladicími protokoly: `translate -l "ko" -md -d -s`.

## Nebyly přeloženy žádné soubory

Časté příčiny:

- Vybrané příznaky neodpovídají vašim souborům.
- Přeložené soubory již existují.
- Zdrojové soubory jsou vyloučených adresářích.
- Příkaz se spouští z nesprávné kořenové složky projektu.

Kontroly:

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -nb --dry-run
translate -l "ko" -img --dry-run
```

Použijte `--root-dir` pokud se příkaz spouští mimo kořenovou složku projektu.

## Neočekávané chování odkazů

Přepisování odkazů závisí na vybraných typech obsahu:

- `-nb` zahrnuto: odkazy v poznámkových blocích mohou odkazovat na přeložené poznámkové bloky.
- `-nb` vyloučeno: odkazy v poznámkových blocích mohou dál odkazovat na zdrojové poznámkové bloky.
- `-img` zahrnuto: odkazy na obrázky mohou odkazovat na přeložené obrázky.
- `-img` vyloučeno: odkazy na obrázky mohou dál odkazovat na zdrojové obrázky.

Pokud mají všechny interní odkazy přednostně odkazovat na přeložené výstupy, spusťte úplný překlad obsahu:

```bash
translate -l "ko" -md -nb -img
```

Po překladu zkontrolujte odkazy:

```bash
co-op-review -l "ko"
```

## Problémy se zobrazením Markdownu

Pokud se přeložený Markdown zobrazuje nesprávně:

- Zkontrolujte, zda metadata v záhlaví začínají a končí pomocí `---`.
- Zkontrolujte, zda počet ohraničení bloků kódu odpovídá ve zdrojových i přeložených souborech.
- Spusťte `co-op-review` a zachyťte běžné problémy se strukturou.
- Pokud je výstup poškozený, přeložte daný soubor znovu.

```bash
co-op-review -l "ko" --format github
```

## Akce GitHubu proběhla, ale nebyl vytvořen žádný požadavek na začlenění

Pokud `peter-evans/create-pull-request` hlásí, že větev není napřed oproti základní větvi, pracovní postup nenašel žádné soubory k potvrzení.

Pravděpodobné příčiny:

- Překlad neprovedl žádné změny.
- `.gitignore` vylučuje `translations/`, `translated_images/`nebo přeložené poznámkové bloky.
- `add-paths` neodpovídá vygenerovaným výstupním adresářům.
- Krok překladu skončil předčasně.

Opravy:

1. Ověřte, že vygenerované soubory existují v `translations/` nebo `translated_images/`.
2. Ověřte, že `.gitignore` neignoruje vygenerované výstupy.
3. Použijte odpovídající `add-paths`:

   ```yaml
   with:
     add-paths: |
       translations/
       translated_images/
   ```

4. Do příkazu pro překlad dočasně přidejte ladicí příznaky:

   ```bash
   translate -l "ko" -md -d -s
   ```

5. Ověřte, že oprávnění pracovního postupu zahrnují:

   ```yaml
   permissions:
     contents: write
     pull-requests: write
   ```

## Kvalita překladu

Strojové překlady mohou vyžadovat kontrolu člověkem. Použijte `evaluate` pouze tehdy, když chcete experimentální hodnocení kvality a postupy opravy výstupů s nízkou mírou jistoty.

!!! varování „Experimentální“
    `evaluate` může používat kontroly založené na pravidlech i na LLM a jeho model hodnocení i chování metadat se mohou měnit. Nepoužívejte ho v povinných kontrolách CI, pokud váš pracovní postup není připraven na změny.

Pro deterministické kontroly CI použijte `co-op-review` místo toho.
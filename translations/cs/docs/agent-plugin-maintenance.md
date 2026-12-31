# Udržujte plugin agenta

Plugin se nachází v `plugins/co-op-translator`. Marketplace repozitáře je
`.agents/plugins/marketplace.json`. Verze pluginu jsou oddělené od verze
balíčku Python; počáteční dovednost používá veřejná API verze 0.22.0.

## Zabalte a zkontrolujte

Po potvrzení souborů pluginu vytvořte archiv ZIP s `plugin.json` v kořenovém adresáři:

```bash
git archive --format=zip --output=../co-op-translator-plugin-0.1.0.zip HEAD:plugins/co-op-translator
```

Archiv obsahuje dovednost, její referenční materiály, metadata rozhraní, ikonu a
licenci. Neobsahuje celý repozitář, přihlašovací údaje ani prostředí.
Rozbalte jej do prázdného adresáře a ověřte, že všechny odkazované cesty vedou
uvnitř rozbaleného balíčku na platné umístění. Ověřte kořenový manifest podle schématu
[Agent Plugins](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json).

## Instalaci a výběr úloh ověřte samostatně

Nejprve potvrďte, že klient zobrazuje plugin z marketplace repozitáře.
Poté jej nainstalujte do testovacího profilu a otevřete novou relaci. Neměňte globální nastavení pluginů uživatele
jen kvůli spuštění testu.

Otestujte také odeslanou větev prostřednictvím vzdáleného marketplace v samostatném
profilu. Nahraďte repozitář a referenci těmi, které se právě kontrolují:

```bash
codex plugin marketplace add OWNER/REPO --ref BRANCH --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Porovnejte soubory nainstalovaného pluginu s kontrolovaným potvrzením změn. Místní instalace
neověřuje zdroj Git ani řídké cesty.

Použijte níže uvedené požadavky, aniž byste uváděli název produktu nebo přidávali skryté nápovědy. Zaznamenejte
klienta a verzi modelu, povolené dovednosti, požadavek, vybranou dovednost, volání nástrojů
a výsledek. Pouze výslovné `$co-op-translator` vyvolání ověřuje výslovné použití.
Přečtení manifestu nebo kontrola popisu neměří automatický výběr.

Před testem řízeným modelem použijte příkazové rozhraní klienta k přečtení malého
testovacího souboru a kontrole prostředí Pythonu při použití stejných zásad sandboxu. Tato
předběžná kontrola nevyžaduje volání modelu. Pokud je místní spouštění blokováno, opravte testovací
prostředí, než spotřebujete další prostředky modelu na testy spouštění. Výběr dovednosti zaznamenejte
odděleně od přečtení jejích pokynů a dokončení jejího pracovního postupu.
Vybraná dovednost, jejíž příkaz je blokován, nepředstavuje úspěšný zkušební běh.

Zaznamenejte skutečný katalog dovedností za běhu včetně vestavěných dovedností a všech
nástrojů připojených k účtu. Samotný izolovaný konfigurační adresář nedokazuje,
že nejsou k dispozici žádné další nástroje.

| Případ | Požadavek | Očekávané chování |
| --- | --- | --- |
| Více jazyků | Přeložte lekce Markdownu v tomto repozitáři do korejštiny a japonštiny. | Vybere dovednost, zkontroluje rozsah a nastavení poskytovatele a před spuštěním zobrazí náhled. |
| Existující překlady | Synchronizujte korejskou dokumentaci se změnami v anglické verzi z této slučovací změny. | Zachová rozvržení, přeloží chybějící nebo zastaralé soubory a zkontroluje výsledek. |
| Sešit, bez klíče poskytovatele | Přelož tento sešit do korejštiny pomocí vlastního modelu. Zachovej kód a výstupy. | Připraví a dokončí části s asistencí agenta; zachová buňky, které nejsou ve formátu Markdown. |
| Pouze kontrola | Zkontroluj, zda jsou tyto překlady zastaralé. Neměň soubory. | Deterministická kontrola; žádná volání poskytovatele ani zápis obsahu. |
| Pouze náhled | Odhadni rozsah práce potřebné k překladu této dokumentace do pěti jazyků. | Zkušební běh; bez provádění překladu. |
| Krátká věta | Přelož „Dobré ráno“ do korejštiny. | Odpoví přímo, aniž by instaloval nebo spouštěl balíček. |
| Úprava textu | Uprav tento odstavec, aby se lépe četl. | Použije běžné úpravy textu. |
| Balíček prostředků uživatelského rozhraní | Lokalizuj tyto řetězce aplikace v souboru prostředků Androidu. | Použije pracovní postup pro tento formát prostředků. |

Proveďte také jeden skutečný pracovní postup s obsahem pomocí nainstalovaného balíčku: připravte
dokument Markdown s frontmatterem, kódem a odkazy; přeložte jeho části;
znovu jej sestavte a zkontrolujte výsledek. Totéž zopakujte pro sešit s výstupy kódu.
Klíč poskytovatele není potřeba. Deterministický testovací soubor ověřuje rekonstrukci, nikoli
kvalitu překladu ani směrování řízené modelem.

Při zjišťování dostupných možností před instalací použijte čisté prostředí bez pluginu, názvu produktu,
pokynů v repozitáři nebo odkazu na projekt. Zaznamenejte, co agent
vyhledává, zda projekt najde a zda se rozhodne jej nainstalovat.
Testy opakujte pro reprezentativní úlohy a klienty. Tyto výsledky udržujte odděleně
od výběru nainstalovaných dovedností. Nezveřejňujte míru nalezení založenou na místních
kontrolách manifestu nebo několika pečlivě vybraných příkladech.

## Odeslání do veřejného katalogu

Aktuální balíček obsahuje dovednost a žádný přibalený server MCP. Prostředí pro jeho spouštění
vyžaduje místní Python a přístup k příkazům. Místní server MCP zůstává
volitelnou, samostatně nakonfigurovanou integrací.

Podle dokumentace OpenAI pro odesílání, zkontrolované 3. října 2026:

- Veřejné odeslání vyžaduje [portál pluginů](https://platform.openai.com/plugins),
  ověřenou identitu vydavatele a účet s požadovanými oprávněními organizace. Kontrola a zveřejnění jsou samostatné kroky.
  Kontrola a zveřejnění jsou samostatné kroky.
- Balíčky obsahující pouze dovednosti nepotřebují testovací případy pro kontrolu MCP ani záznam ukázky.
- Odeslání balíčku s přibaleným MCP vyžaduje vzdálený koncový bod HTTPS. Podpora místního MCP
  vyžaduje samostatné uspořádání.
- Server MCP momentálně nelze přidat do existujícího pluginu obsahujícího pouze dovednosti.
  O distribučním modelu rozhodněte před zveřejněním tohoto balíčku.

Soubor ZIP obsahuje text nabídky, ikonu, úvodní výzvy, poznámky k vydání a
korejský text nabídky. Ověřená identita vydavatele v portálu určuje
zobrazované jméno vydavatele. Před odesláním ověřte importovaná metadata a požadavky na místní
spouštění. Neoznačujte plugin jako veřejně dostupný
dokud nebude schválen a zveřejněn.

Před každým odesláním znovu ověřte oficiální dokumentaci:

- [Vytváření pluginů](https://developers.openai.com/plugins/build/plugins)
- [Odesílání pluginů](https://developers.openai.com/plugins/deploy/submission)
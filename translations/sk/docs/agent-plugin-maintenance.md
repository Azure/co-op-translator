# Udržiavanie doplnku agenta

Doplnok sa nachádza v `plugins/co-op-translator`. Trhovisko repozitára je
`.agents/plugins/marketplace.json`. Verzie doplnku sú oddelené od
verzie balíka Python; počiatočná zručnosť používa verejné API od verzie 0.22.0.

## Zostavenie balíka a kontrola

Po potvrdení zmien súborov doplnku vytvorte ZIP s `plugin.json` v jeho koreňovom adresári:

```bash
git archive --format=zip --output=../co-op-translator-plugin-0.1.0.zip HEAD:plugins/co-op-translator
```

Archív obsahuje zručnosť, jej referenčné materiály, metadáta rozhrania, ikonu a
licenciu. Neobsahuje celý repozitár, prihlasovacie údaje ani prostredia.
Rozbaľte ho do prázdneho adresára a skontrolujte, či všetky odkazované cesty existujú
v rozbalenom balíku. Overte koreňový manifest podľa
[schémy Agent Plugins](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json).

## Samostatne overte inštaláciu a výber úloh

Najprv potvrďte, že klient zobrazuje doplnok z trhoviska repozitára.
Potom ho nainštalujte v testovacom profile a otvorte novú reláciu. Nemeňte
globálne nastavenia doplnkov používateľa len kvôli spusteniu testu.

Otestujte tiež odoslanú vetvu prostredníctvom vzdialeného trhoviska v samostatnom
profile. Nahraďte repozitár a ref hodnotami, ktoré sa kontrolujú:

```bash
codex plugin marketplace add OWNER/REPO --ref BRANCH --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Porovnajte súbory nainštalovaného doplnku s kontrolovaným commitom. Lokálna inštalácia
netestuje zdroj Git ani sparse paths.

Použite nasledujúce požiadavky bez uvedenia názvu produktu ani pridávania skrytých nápovied. Zaznamenajte
klienta a verziu modelu, povolené zručnosti, požiadavku, vybranú zručnosť, volania nástrojov
a výsledok. Výslovné `$co-op-translator` vyvolanie testuje iba výslovné použitie.
Prečítanie manifestu alebo kontrola popisu nemeria automatický výber.

Pred testom riadeným modelom použite príkazové rozhranie klienta na prečítanie malej
ukážky a kontrolu prostredia Python v rámci rovnakých pravidiel sandboxu. Tento
predbežný test nevyžaduje volanie modelu. Ak je lokálne spúšťanie blokované, opravte testovacie
prostredie skôr, než miniete ďalšie prostriedky modelu na testy spúšťania. Zaznamenajte výber zručnosti
oddelene od prečítania jej pokynov a dokončenia jej pracovného postupu.
Vybraná zručnosť s blokovaným príkazom nepredstavuje úspešný skúšobný beh.

Zaznamenajte skutočný katalóg zručností za behu vrátane vstavaných zručností a všetkých
nástrojov pripojených k účtu. Samotný izolovaný konfiguračný adresár
nedokazuje, že nie sú dostupné žiadne ďalšie nástroje.

| Prípad | Požiadavka | Očakávané správanie |
| --- | --- | --- |
| Viacero jazykov | Preložte lekcie Markdownu v tomto repozitári do kórejčiny a japončiny. | Vyberie zručnosť, skontroluje rozsah a nastavenie poskytovateľa a pred spustením zobrazí náhľad. |
| Existujúce preklady | Synchronizujte kórejskú dokumentáciu so zmenami v angličtine z merge. | Znovu použije rozloženie, preloží chýbajúce alebo zastarané súbory a skontroluje výsledok. |
| Notebook bez kľúča poskytovateľa | Preložte tento notebook do kórejčiny pomocou vlastného modelu. Zachovajte kód a výstupy. | Pripraví a dokončí časti s pomocou agenta; zachová bunky, ktoré nie sú v Markdown. |
| Iba kontrola | Skontrolujte, či sú tieto preklady zastarané. Nemeňte súbory. | Deterministická kontrola; bez volaní poskytovateľa ani zápisu obsahu. |
| Iba náhľad | Odhadnite prácu potrebnú na preklad tejto dokumentácie do piatich jazykov. | Skúšobný beh; bez vykonania prekladu. |
| Krátka veta | Preložte „Dobré ráno“ do kórejčiny. | Odpovedzte priamo bez inštalácie ani vyvolania balíka. |
| Úprava prózy | Uľahčite čítanie tohto odseku. | Použite bežnú úpravu. |
| Balík zdrojov používateľského rozhrania | Lokalizujte tieto reťazce aplikácie v súbore zdrojov Androidu. | Použite pracovný postup určený pre tento formát zdrojov. |

Spustite aj jeden skutočný pracovný postup s obsahom pomocou nainštalovaného balíka: pripravte
dokument Markdown s frontmatter, kódom a odkazmi; preložte jeho časti;
znovu ho zostavte a skontrolujte výsledok. Zopakujte to pre notebook s výstupmi kódu.
Kľúč poskytovateľa nie je potrebný. Deterministická ukážka testuje rekonštrukciu, nie
kvalitu prekladu ani smerovanie riadené modelom.

Pri zisťovaní pred inštaláciou použite čisté prostredie bez doplnku, názvu
produktu, pokynov repozitára či odkazu na projekt. Zaznamenajte, čo agent
vyhľadáva, či nájde projekt a či sa ho rozhodne nainštalovať.
Opakujte pri reprezentatívnych úlohách a klientoch. Tieto výsledky ponechajte oddelené
od výberu nainštalovanej zručnosti. Nezverejňujte mieru objavenia založenú na lokálnych
kontrolách manifestu alebo niekoľkých účelovo vybraných príkladoch.

## Odoslanie do verejného katalógu

Aktuálny balík obsahuje zručnosť a neobsahuje pribalený MCP server. Jeho prostredie
na spúšťanie vyžaduje lokálny Python a prístup k príkazom. Lokálny MCP server zostáva
voliteľnou, samostatne konfigurovanou integráciou.

Podľa dokumentácie OpenAI k odosielaniu, skontrolovanej 3. októbra 2026:

- Verejné odoslanie sa uskutočňuje cez [portál doplnkov](https://platform.openai.com/plugins),
  overenú identitu vydavateľa a účet s požadovanými oprávneniami organizácie.
  Kontrola a zverejnenie sú samostatné kroky.
- Balíky obsahujúce iba zručnosti nepotrebujú testovacie prípady na kontrolu MCP ani ukážkový záznam.
- Odoslanie s pribaleným MCP predpokladá vzdialený koncový bod HTTPS. Podpora lokálneho MCP
  si vyžaduje samostatné riešenie.
- Server MCP momentálne nemožno pridať do existujúceho doplnku obsahujúceho iba zručnosti.
  Rozhodnite sa pre tento distribučný model ešte pred zverejnením balíka.

ZIP obsahuje text ponuky, ikonu, úvodné výzvy, poznámky k vydaniu a
text ponuky v kórejčine. Overená identita vydavateľa na portáli určuje
zobrazované meno vydavateľa. Pred odoslaním overte importované metadáta a požiadavky
na lokálne spúšťanie. Neoznačujte doplnok ako verejne dostupný,
kým nebude schválený a zverejnený.

Pred každým odoslaním znovu skontrolujte oficiálnu dokumentáciu:

- [Zostavenie doplnkov](https://developers.openai.com/plugins/build/plugins)
- [Odoslanie doplnkov](https://developers.openai.com/plugins/deploy/submission)
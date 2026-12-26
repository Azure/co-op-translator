# Používanie Co-op Translator s agentom AI

Preložte dokumentáciu repozitára a potom ju udržiavajte aktuálnu podľa zmien v zdroji.
Zručnosť Co-op Translator poskytuje agentovi kroky na preskúmanie rozsahu, zobrazenie ukážky
práce, preklad a kontrolu výsledku.

## Kedy ho použiť

| Požiadavka | Použiť Co-op Translator? |
| --- | --- |
| Preložiť prepojené lekcie v Markdown do viacerých jazykov | Áno: zachovajte rozloženie repozitára a skontrolujte výstup. |
| Aktualizovať existujúce preklady po zlúčení | Áno: zistiť chýbajúce alebo zastarané súbory a preskočiť nezmenené preklady. |
| Preložiť notebook so zachovaním buniek kódu a výstupov | Áno: použite rozhranie API obsahu s podporou agenta alebo nakonfigurovaného poskytovateľa. |
| Skontrolovať aktuálnosť prekladu bez volaní modelu | Áno: spustite deterministickú kontrolu. |
| Preložiť jednu krátku vetu v chate | Zvyčajne nie je potrebný žiadny nástroj. |
| Lokalizovať texty používateľského rozhrania aplikácie v balíkoch zdrojov | Použite pracovný postup určený pre daný formát zdrojov. |

Neexistuje pevne stanovený limit veľkosti dokumentu. Užitočnými signálmi sú viaceré
súbory alebo jazyky, odkazy a kód, ktoré sa musia pri preklade zachovať, a opakované
aktualizácie. Synchronizácia môže byť užitočná aj v malom repozitári.

## Inštalácia zručnosti

Balík sa nachádza v
[`plugins/co-op-translator`](https://github.com/Azure/co-op-translator/tree/main/plugins/co-op-translator).
Obsahuje prenosný manifest doplnku a jednu zručnosť. Vyžaduje agenta s prístupom k lokálnym súborom a príkazom.
Neobsahuje Python, prihlasovacie údaje modelu ani server MCP.
ani server MCP.

### Doplnok Codex

V pracovnom strome obsahujúcom doplnok zaregistrujte jeho trhovisko a nainštalujte ho:

```bash
codex plugin marketplace add .
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Keď bude balík dostupný vo východiskovej vetve upstreamu, pri vzdialenej inštalácii
možno použiť:

```bash
codex plugin marketplace add Azure/co-op-translator --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
```

Obmedzené cesty zúžia pracovný strom na súbory trhoviska a doplnku. Pridajte
`--ref <branch-or-tag>` pri testovaní balíka pred jeho dostupnosťou vo východiskovej
vetve.

Po inštalácii otvorte novú reláciu agenta. V podporovanom desktopovom klientovi
sa doplnok zobrazuje aj v prehliadači doplnkov v trhovisku repozitára.
Ak sa zmeny nezobrazia, znova načítajte klienta podľa pokynov v dokumentácii k doplnkom.

### Ostatní klienti podporujúci Agent Skills

Skopírujte celý `plugins/co-op-translator/skills/co-op-translator` adresár
do umiestnenia pre zručnosti podporovaného vaším klientom. Súbor `references/` ponechajte spolu s
`SKILL.md`.
Postupujte podľa pokynov na inštaláciu pre daného klienta; umiestnenie zručnosti niekde v repozitári nezaručuje, že ju klient načíta.

Pre klientov používajúcich MCP poskytuje existujúci [server MCP](mcp.md) rovnaké
rozhrania API prekladov. Ak namiesto lokálnych príkazov Pythonu chcete volať nástroje, nakonfigurujte ho samostatne.
lokálnych príkazov Pythonu.

## Požiadajte agenta o preklad

Pri prvom použití s doplnkom Codex zadajte výslovnú požiadavku:

```text
Use $co-op-translator:co-op-translator to translate this repository's Markdown
docs into Korean and Japanese. Preview the work, run the translation, and check
the results.
```

Codex označuje zručnosti doplnku ako `plugin-name:skill-name`. Ak ste namiesto toho skopírovali
samostatnú zručnosť, jej názov je `co-op-translator`. Použite názov zobrazený v
ponuke výberu zručností vášho klienta.

Potom skúste zadať požiadavku bez názvu produktu:

```text
The English docs changed after the merge. Sync the existing Korean and Japanese
translations and show any remaining issues.
```

Zručnosť umožňuje implicitné vyvolanie. To, či sa vyberie, závisí od
hostiteľského prostredia, požiadavky a ostatných dostupných zručností. Inštaláciou sa zručnosť
sprístupní, ale nezaručí sa jej výber pri každej požiadavke na preklad.

## Vyberte, kto bude volať model

| Režim | Čo sa deje | Prihlasovacie údaje |
| --- | --- | --- |
| Dávkové spracovanie repozitára | Co-op Translator vyhľadá súbory, zavolá poskytovateľa a zapíše preklady aj metadáta aktuálnosti. | [Azure OpenAI, OpenAI alebo Anthropic](configuration.md) |
| Obsah s podporou agenta | Hostiteľský agent prekladá pripravené časti Markdown alebo notebookov; Co-op Translator skladá obsah späť. | Samostatný kľúč LLM pre Co-op Translator nie je potrebný |
| Kontrola alebo skúšobné spustenie | Co-op Translator skontroluje lokálne súbory alebo odhadne rozsah práce. | Nie sú potrebné prihlasovacie údaje poskytovateľa |

Predplatné agenta neposkytuje prihlasovacie údaje poskytovateľa pre dávkové spracovanie
repozitára. Preklad obsahu s podporou agenta nevytvára metadáta synchronizácie repozitára.
Preklad s podporou agenta stále čerpá modelový limit hostiteľského agenta.
Dávkové spracovanie repozitára sa účtuje podľa fakturácie a kvóty nakonfigurovaného poskytovateľa. Kontrola a
skúšobné spustenia nevolajú model na preklad, no požiadavka, aby ich agent vykonal,
stále čerpá jeho limit.
Preklad textu v obrázkoch používa [nakonfigurovaného poskytovateľa obrázkov](configuration.md#azure-ai-vision). Presné kontrakty nájdete v príkladoch [API](api.md) a [MCP](mcp.md) .

Bežná synchronizácia znova prekladá zastarané súbory a môže prepísať schválené
ľudské znenie. Skontrolujte rozdiely. Integrácie, ktoré zachovávajú schválené úpravy, môžu
použiť voliteľného [poskytovateľa stavu prekladu](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Zviditeľnite pracovný postup v repozitári, ktorý ho používa

Ak váš repozitár už používa Co-op Translator, pridajte krátky pokyn do
pokynov pre agenta, ktoré váš klient skutočne načítava. Napríklad:

```text
For repository documentation translation or synchronization, use the
co-op-translator skill when available. Keep our existing source root, language
selection, and output layout. Preview the work, run the authorized translation,
then review freshness and run our documentation checks.
```

Toto je pomôcka na smerovanie požiadaviek pre daný repozitár. Nenainštaluje balík ani
nezaregistruje zručnosť globálne.

## Vyhľadanie pred inštaláciou

Ide o samostatné kroky:

1. **Nájdite projekt.** Dokumentácia, v ktorej sa dá vyhľadávať, metadáta balíka, odkazy z
   repozitárov, ktoré ho používajú, a zverejnený zoznam adresárov umožňujú agentom
   nájsť Co-op Translator.
2. **Nainštalujte alebo povoľte integráciu.** Používateľ alebo agent načíta zručnosť prostredníctvom
   podporovaného spôsobu inštalácie.
3. **Vyberte ju pre úlohu.** Hostiteľské prostredie vidí jej opis a môže ju vybrať pre
   zodpovedajúcu požiadavku.

Samotná zmena súboru README nezabezpečí, že každý agent nájde a nainštaluje nástroj. Trhovisko
repozitára je spôsob distribúcie, nie verejný zoznam adresárov.
Zverejnenie vo verejnom zozname adresárov vyžaduje samostatné podanie a kontrolu. Pozrite si
[údržbu doplnku](agent-plugin-maintenance.md) kvôli baleniu a overovaniu.
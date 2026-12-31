# Používejte Co-op Translator s agentem AI

Přeložte dokumentaci repozitáře a udržujte ji aktuální podle změn ve zdroji.
Dovednost Co-op Translator poskytuje agentovi postup, jak zkontrolovat rozsah, zobrazit náhled
práce, přeložit ji a zkontrolovat výsledek.

## Kdy jej použít

| Požadavek | Použít Co-op Translator? |
| --- | --- |
| Přeložit propojené lekce v Markdownu do několika jazyků | Ano: zachovejte strukturu repozitáře a zkontrolujte výstup. |
| Aktualizovat existující překlady po sloučení změn | Ano: najděte chybějící nebo zastaralé soubory a přeskočte nezměněné překlady. |
| Přeložit notebook se zachováním buněk s kódem a výstupů | Ano: použijte API pro obsah s asistencí agenta nebo nakonfigurovaného poskytovatele. |
| Zkontrolovat aktuálnost překladů bez volání modelu | Ano: spusťte deterministickou kontrolu. |
| Přeložit jednu krátkou větu v chatu | Obvykle není potřeba žádný nástroj. |
| Lokalizovat řetězce uživatelského rozhraní aplikace v souborech prostředků | Použijte pracovní postup určený pro tento formát prostředků. |

Neexistuje žádná pevně stanovená hranice velikosti dokumentu. Užitečnými ukazateli jsou více
souborů nebo jazyků, odkazy a kód, které musí překlad zachovat, a opakované
aktualizace. Synchronizace může být přínosná i pro malý repozitář.

## Nainstalujte dovednost

Balíček je v
[`plugins/co-op-translator`](https://github.com/Azure/co-op-translator/tree/main/plugins/co-op-translator).
Obsahuje přenositelný manifest pluginu a jednu dovednost. Vyžaduje agenta s přístupem k
místním souborům a příkazům. Neobsahuje Python, přihlašovací údaje k modelům ani
server MCP.

### Plugin Codex

V pokladně obsahující plugin zaregistrujte jeho tržiště a nainstalujte jej:

```bash
codex plugin marketplace add .
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Jakmile bude balíček dostupný ve výchozí větvi upstreamu, lze při vzdálené instalaci
použít:

```bash
codex plugin marketplace add Azure/co-op-translator --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
```

Řídké cesty omezí pokladnu na soubory tržiště a pluginu. Přidejte
`--ref <branch-or-tag>` při testování balíčku před jeho zařazením do výchozí
větve.

Po instalaci otevřete novou relaci agenta. V podporovaném desktopovém klientovi
je plugin dostupný také v prohlížeči pluginů tržiště repozitáře.
Pokud se změny neprojeví, znovu načtěte klienta podle pokynů v dokumentaci k jeho pluginům.

### Jiní klienti s podporou Agent Skills

Zkopírujte celý `plugins/co-op-translator/skills/co-op-translator` adresář
do umístění pro dovednosti podporovaného vaším klientem. Ponechte `references/` v
`SKILL.md`. Řiďte se pokyny klienta k instalaci; umístění dovednosti
někam do repozitáře nezaručuje, že ji klient načte.

Pro klienty, kteří používají MCP, stávající [server MCP](mcp.md) poskytuje stejné
API pro překlad. Pokud místo místních příkazů Pythonu chcete volat nástroje,
nakonfigurujte jej samostatně.

## Požádejte agenta o překlad

Při prvním použití pluginu Codex zadejte výslovný požadavek:

```text
Use $co-op-translator:co-op-translator to translate this repository's Markdown
docs into Korean and Japanese. Preview the work, run the translation, and check
the results.
```

Codex označuje dovednosti pluginu jako `plugin-name:skill-name`. Pokud jste místo toho zkopírovali
samostatnou dovednost, její název je `co-op-translator`. Použijte název zobrazený v
nabídce dovedností vašeho klienta.

Pak zkuste požádat o překlad bez uvedení názvu produktu:

```text
The English docs changed after the merge. Sync the existing Korean and Japanese
translations and show any remaining issues.
```

Dovednost lze vyvolat i implicitně. Zda bude vybrána, závisí na
hostitelském prostředí, požadavku a dalších dostupných dovednostech. Instalace zpřístupní
dovednost, ale nezaručuje, že bude vybrána při každém požadavku na překlad.

## Zvolte, kdo bude volat model

| Režim | Co se děje | Přihlašovací údaje |
| --- | --- | --- |
| Dávkové zpracování repozitáře | Co-op Translator vyhledá soubory, zavolá poskytovatele, zapíše překlady a metadata aktuálnosti. | [Azure OpenAI, OpenAI nebo Anthropic](configuration.md) |
| Obsah s asistencí agenta | Hostitelský agent přeloží připravené části Markdownu nebo notebooku; Co-op Translator obsah znovu sestaví. | Není potřeba samostatný klíč LLM pro Co-op Translator |
| Kontrola nebo zkušební běh | Co-op Translator zkontroluje místní soubory nebo odhadne rozsah práce. | Nejsou potřeba přihlašovací údaje k poskytovateli |

Předplatné agenta neposkytuje přihlašovací údaje k poskytovateli pro dávkové zpracování
repozitáře. Překlad obsahu s asistencí agenta nevytváří metadata synchronizace repozitáře.
Překlad s asistencí agenta stále čerpá kvótu modelu hostitelského agenta.
Dávkové zpracování repozitáře se účtuje podle nastavení a kvóty nakonfigurovaného poskytovatele. Kontroly a
zkušební běhy nevolají žádný překladový model, ale požádáte-li agenta, aby je provedl,
stále se čerpá jeho kvóta.
Překlad textu v obrázcích používá [nakonfigurovaného poskytovatele pro obrázky](configuration.md#azure-ai-vision). Viz [API](api.md) a [příklady MCP](mcp.md) s přesnými specifikacemi rozhraní.

Běžná synchronizace znovu překládá zastaralé soubory a může přepsat schválené
znění od člověka. Zkontrolujte rozdíly. Integrace, které zachovávají schválené úpravy, mohou
využít volitelného [poskytovatele stavu překladu](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Zviditelněte pracovní postup v repozitáři, který jej využívá

Pokud váš repozitář už používá Co-op Translator, přidejte krátký pokyn do
pokynů pro agenta, které váš klient skutečně načítá. Například:

```text
For repository documentation translation or synchronization, use the
co-op-translator skill when available. Keep our existing source root, language
selection, and output layout. Preview the work, run the authorized translation,
then review freshness and run our documentation checks.
```

Jde o pokyn pro směrování v daném repozitáři. Balíček nenainstaluje ani
nezaregistruje dovednost globálně.

## Objevení dovednosti před instalací

Jde o samostatné kroky:

1. **Najděte projekt.** Prohledávatelná dokumentace, metadata balíčku, odkazy z
   repozitářů, které jej využívají, a zveřejněný seznam adresářů umožňují agentům
   narazit na Co-op Translator.
2. **Nainstalujte nebo povolte integraci.** Uživatel nebo agent načte dovednost prostřednictvím
   podporovaného způsobu instalace.
3. **Vyberte ji pro konkrétní úlohu.** Hostitelský systém uvidí její popis a může ji vybrat pro
   odpovídající požadavek.

Samotná změna souboru README nezajistí, že každý agent nástroj objeví a nainstaluje.
Tržiště repozitáře je způsob distribuce, nikoli veřejný seznam adresářů.
Zveřejnění ve veřejném seznamu adresářů vyžaduje samostatné podání a kontrolu. Viz
[údržba pluginu](agent-plugin-maintenance.md) informace o balení a ověřování.
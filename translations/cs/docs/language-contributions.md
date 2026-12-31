# Přispívání ke zlepšování jazykových překladů

Vaše jazykové znalosti mohou pomoci zlepšit Co-op Translator. Začněte příkladem, navrhovanou opravou a vysvětlením pomocí [formuláře pro zpětnou vazbu k překladu](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml). Nemusíte psát kód ani platit za spuštění modelu.

## Od hlášení ke společnému zlepšení

1. Přispěvatel poskytne úryvek zdrojového textu, jeho překlad a kontext.
2. Jazykový recenzent ověří význam, přirozenost a to, zda návrh závisí na konkrétní lokalitě nebo kurzu.
3. Správce rozhodne, zda oprava patří do zdrojového kurzu, společných jazykových pokynů, konfigurace terminologie, nebo překladového kódu.
4. U společného pravidla správce porovná výstupy před změnou a po ní na nahlášeném příkladu i na nesouvisejících příkladech. Přispěvatelé mohou tyto výstupy zkontrolovat, aniž by nástroj sami spouštěli.
5. Výsledný PR odkazuje na hlášení a uvádí zásluhy lidí, kteří poskytli příklady a provedli kontrolu. Nasazení nebo opětovné generování v navazujících repozitářích je samostatný krok.

Hlášení automaticky nemění pokyny ani znovu negeneruje překlady kurzů. Opravy specifické pro kurz by měly zůstat spojeny s repozitářem daného kurzu. Nepředpokládejte, že ruční úprava přetrvá pozdější překlad; ověřte chování v daném pracovním postupu.

## Existující příklad: japonské odkazy v Markdownu

Soubor s pokyny pro [japonštinu](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/templates/language/ja.md) říká modelu, aby překládal text odkazu a zachoval přitom syntaxi Markdownu i cíl odkazu. Například odkaz zapsaný jako `[text](../../../docs/URL)` se nesmí změnit na `「text」（URL）`.

Jde o cílený příklad jazykového pravidla doplněného ukázkou správného a nesprávného výstupu. Není to důkaz, že samotné pokyny v promptu zaručují správný Markdown.

Sestavovač promptů pro [Markdown](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/utils/markdown/prompts.py) načítá `templates/language/<language_code>.md` pomocí kódu jazyka převedeného na malá písmena a zbaveného okolních mezer. Pokud soubor neexistuje, použijí se společné pokyny. Toto popisuje cestu promptu pro Markdown; nepředpokládejte, že stejné pokyny používá každá cesta překladu obrázků nebo jiného obsahu.

Testy [promptů](https://github.com/Azure/co-op-translator/blob/main/tests/co_op_translator/utils/markdown/test_prompts.py) ověřují, že jsou zahrnuty pokyny pro japonštinu. Ověřují sestavení promptu, nikoli kvalitu překladu.

## Co patří do jazykového pravidla?

Navrhněte úzce vymezenou, opakovatelnou opravu s příkladem zdrojového textu, očekávaným chováním a protipříkladem, na který se pravidlo nesmí vztahovat. Zachovejte význam, zástupné symboly, kód, URL a strukturu dokumentu. Nezobecňujte osobní stylistické preference ani terminologii jednoho kurzu na univerzální pravidlo.

Současná implementace [glosáře](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/glossary.py) chrání termíny před překladem. Nejde o slovník terminologie mezi zdrojovým a cílovým jazykem. Než přispěvatelům něco slíbíte, nejprve prodiskutujte nové chování týkající se terminologie.

## Příklad z komunity: hlášení názvu produktu v japonštině

V [hlášení #527](https://github.com/Azure/co-op-translator/issues/527)identifikoval @hyoshioka0128 japonský překlad, v němž byl změněn název produktu `Co-op Translator` na `Co-op 翻訳`. Hlášení obsahovalo odkaz na dotčený dokument a snímek obrazovky, takže bylo snadné problém najít.

Přispěvatel také připojil odkaz na [související PR kurzu](https://github.com/microsoft/AZD-for-beginners/pull/109). V diskusi k issue správce hlášení potvrdil a navrhl prošetřit, proč se název změnil, včetně ochrany terminologie, chování glosáře a cesty překladu.

Ukazuje to, jak může i malé hlášení podpořit širší šetření, které přesahuje opravu jednotlivého výrazu. Nejde o ověřený výsledek před změnou a po ní/ani o důkaz, že výše uvedené pokyny pro japonské odkazy v Markdownu tento problém s názvem produktu vyřešily.

Přispět můžete stejně: sdílejte původní text, současný překlad, navrhovanou opravu a důvod, proč na ní záleží. Pokud se to hodí, přidejte odkaz na dokument nebo snímek obrazovky. Nemusíte diagnostikovat příčinu ani před nahlášením psát prompt.

## Ověření před přijetím pravidla

Pro výchozí i kandidátní běhy použijte stejné zdrojové ukázky, revizi překladače, poskytovatele/modelu a nastavení generování; změňte pouze navrhovaný pokyn. Zaznamenejte skutečnou změnu promptu a výstupy; podle potřeby opakujte ukázky, abyste odlišili konzistentní účinek od proměnlivosti výstupů. Zahrňte nahlášené selhání, kontrastní kontexty i příklady, které se již překládají správně.

| Ukázka | Zdrojový/kontext | Výchozí výstup | Kandidátní výstup | Posouzení recenzenta |
| --- | --- | --- | --- | --- |
| Nahlášené selhání | Je třeba shromáždit | Nespouštěno | Nespouštěno | Čeká na posouzení |
| Protipříklad | Je třeba shromáždit | Nespouštěno | Nespouštěno | Čeká na posouzení |
| Neovlivněný příklad | Je třeba shromáždit | Nespouštěno | Nespouštěno | Čeká na posouzení |

Strukturální invarianty ověřujte odděleně od jazykových úsudků. Úspěšný test načtení promptu není hodnocením kvality a jediná přesně očekávaná věta není jediným správným překladem. Pokud chybí kontext, běhy modelu nebo jazyková kontrola, ponechte návrh ve stavu čekajícím na posouzení, místo abyste tvrdili, že je problém vyřešen.
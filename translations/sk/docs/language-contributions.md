# Prispievanie k zlepšovaniu jazykov

Vaše jazykové znalosti môžu pomôcť zlepšiť Co-op Translator. Začnite príkladom, navrhovanou opravou a vysvetlením pomocou [formulára spätnej väzby k prekladu](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml). Na to nemusíte písať kód ani platiť za spustenie modelu.

## Od hlásenia k spoločnému zlepšeniu

1. Prispievateľ poskytne úryvok zdrojového textu, jeho preklad a kontext.
2. Jazykový recenzent skontroluje význam, prirodzenosť a to, či návrh závisí od konkrétneho regiónu alebo kurzu.
3. Správca rozhodne, či oprava patrí do zdrojového kurzu, spoločných jazykových pokynov, konfigurácie terminológie alebo prekladového kódu.
4. V prípade spoločného pravidla správca porovná výstupy pred zmenou a po nej na nahlásenom príklade aj na nesúvisiacich príkladoch. Prispievatelia môžu tieto výstupy skontrolovať bez toho, aby sami spúšťali nástroj.
5. Výsledný PR odkazuje na hlásenie a uvádza poďakovanie ľuďom, ktorí poskytli príklady a vykonali kontrolu. Nasadenie alebo opätovné generovanie v nadväzujúcich repozitároch je samostatný krok.

Hlásenie automaticky nemení výzvy ani znovu negeneruje preklady kurzov. Opravy špecifické pre kurz by mali zostať prepojené s repozitárom kurzu. Nepredpokladajte, že manuálna úprava zostane zachovaná aj po neskoršom preklade; overte, ako to funguje v danom postupe.

## Existujúci príklad: odkazy Markdown v japončine

Súbor [s pokynmi pre japončinu](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/templates/language/ja.md) modelu prikazuje prekladať text odkazov a zároveň zachovávať syntax Markdownu aj cieľ odkazu. Napríklad odkaz zapísaný ako `[text](../../../docs/URL)` sa nesmie zmeniť na `「text」（URL）`.

Ide o konkrétny príklad jazykového pravidla doplneného ukážkou správneho a nesprávneho výstupu. Nie je to dôkaz, že samotné pokyny vo výzve zaručia správne formátovanie Markdownu.

Nástroj na zostavovanie výzvy [Markdownu](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/utils/markdown/prompts.py) načítava `templates/language/<language_code>.md` pomocou kódu jazyka prevedeného na malé písmená a zbaveného okolitých medzier. Ak súbor neexistuje, použijú sa všeobecné pokyny. Toto opisuje postup pri výzve pre Markdown; nepredpokladajte, že rovnaké pokyny sa používajú pri každom preklade obrázkov alebo iného obsahu.

Testy [výzvy](https://github.com/Azure/co-op-translator/blob/main/tests/co_op_translator/utils/markdown/test_prompts.py) overujú, či sú pokyny pre japončinu zahrnuté. Tým sa overuje zostavenie výzvy, nie kvalita prekladu.

## Čo patrí do jazykového pravidla?

Navrhnite úzku, opakovateľnú opravu so zdrojovým príkladom, očakávaným správaním a protipríkladom, pri ktorom sa pravidlo nesmie uplatniť. Zachovajte význam, zástupné symboly, kód, URL adresy a štruktúru dokumentu. Nepovyšujte osobné štýlové preferencie ani terminológiu jedného kurzu na všeobecné pravidlo.

Súčasná [implementácia glosára](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/glossary.py) chráni termíny pred prekladom. Nejde o slovník terminológie zo zdrojového do cieľového jazyka. O novom správaní terminológie sa porozprávajte ešte predtým, než ho prispievateľom prisľúbite.

## Príklad z komunity: hlásenie o názve japonského produktu

V [hlásení #527 #527](https://github.com/Azure/co-op-translator/issues/527), @hyoshioka0128 upozornil na japonský preklad, v ktorom sa zmenil názov produktu `Co-op Translator` na `Co-op 翻訳`. Hlásenie obsahovalo odkaz na dotknutý dokument a snímku obrazovky, vďaka čomu sa problém dal ľahko nájsť.

Prispievateľ tiež pripojil odkaz na [súvisiaci PR ku kurzu](https://github.com/microsoft/AZD-for-beginners/pull/109). V diskusii k problému správca vzal hlásenie na vedomie a navrhol preskúmať, prečo sa názov zmenil, vrátane ochrany terminológie, správania glosára a postupu prekladu.

pred/po zmene ani dôkaz, že pokyny pre odkazy Markdown v japončine uvedené vyššie vyriešili tento problém s názvom produktu.

Prispievať môžete rovnakým spôsobom: uveďte pôvodný text, aktuálny preklad, navrhovanú opravu a dôvod, prečo je dôležitá. Ak sa to hodí, pridajte odkaz na dokument alebo snímku obrazovky. Pred nahlásením nemusíte zisťovať príčinu ani písať pokyny pre výzvu.

## Overenie pred prijatím pravidla

Pri základnom aj kandidátskom spustení použite rovnaké zdrojové ukážky, revíziu prekladača, poskytovateľa/modelu a nastavenia generovania; zmeňte iba navrhovaný pokyn. Zaznamenajte skutočnú zmenu výzvy a výstupy; podľa potreby zopakujte príklady, aby ste odlíšili konzistentný účinok od variability výstupu. Zahrňte nahlásené zlyhanie, kontrastné kontexty aj príklady, ktoré sa už prekladajú správne.

| Ukážka | Zdrojový/kontext | Základný výstup | Kandidátsky výstup | Posúdenie recenzenta |
| --- | --- | --- | --- | --- |
| Nahlásené zlyhanie | Treba zhromaždiť | Nespustené | Nespustené | Čaká na posúdenie |
| Protipríklad | Treba zhromaždiť | Nespustené | Nespustené | Čaká na posúdenie |
| Príklad bez vplyvu | Treba zhromaždiť | Nespustené | Nespustené | Čaká na posúdenie |

Štrukturálne invarianty kontrolujte oddelene od jazykových úsudkov. Úspešný test načítania výzvy nie je hodnotením kvality a jediná presne očakávaná veta nie je jediným platným prekladom. Ak chýba kontext, spustenia modelu alebo jazyková kontrola, ponechajte návrh v stave čakania namiesto tvrdenia, že problém je vyriešený.
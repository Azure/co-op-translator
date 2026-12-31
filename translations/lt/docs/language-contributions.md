# Kalbos tobulinimas prisidedant

Jūsų kalbos žinios gali padėti tobulinti „Co-op Translator“. Pradėkite nuo pavyzdžio, siūlomo pataisymo ir paaiškinimo, pateikdami juos naudodami [vertimo atsiliepimų formą](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml). Jums nereikia rašyti kodo ar mokėti už modelio paleidimą.

## Nuo pranešimo iki bendro patobulinimo

1. Prisidedantis asmuo pateikia šaltinio teksto ištrauką, jos vertimą ir kontekstą.
2. Kalbos recenzentas patikrina prasmę, natūralumą ir tai, ar pasiūlymas priklauso nuo konkretaus regiono ar kurso.
3. Prižiūrėtojas nusprendžia, ar pataisa turėtų būti įtraukta į šaltinio kursą, bendrąją kalbos instrukciją, terminijos konfigūraciją ar vertimo kodą.
4. Jei siūloma bendra taisyklė, prižiūrėtojas palygina rezultatus prieš pakeitimą ir po jo, naudodamas pranešime pateiktą pavyzdį ir nesusijusius pavyzdžius. Prisidedantys asmenys gali peržiūrėti šiuos rezultatus patys nepaleisdami įrankio.
5. Gautame PR pateikiama nuoroda į pranešimą ir nurodomi pavyzdžius pateikę bei peržiūrą atlikę žmonės. Diegimas arba vertimų iš naujo generavimas susijusiose saugyklose yra atskiras žingsnis.

Pranešimas automatiškai nepakeičia raginimų ir iš naujo negeneruoja kursų vertimų. Konkretaus kurso pataisos turėtų likti susietos su kurso saugykla. Nemanykite, kad rankinis pakeitimas išliks verčiant iš naujo vėliau; patikrinkite, kaip tai veikia konkrečioje darbo eigoje.

## Esamas pavyzdys: japoniškos Markdown nuorodos

Faile [japonų kalbos instrukcijos](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/templates/language/ja.md) modeliui nurodoma versti nuorodos tekstą, išsaugant Markdown sintaksę ir nuorodos paskirties adresą. Pavyzdžiui, taip užrašyta nuoroda `[text](../../../docs/URL)` neturi tapti `「text」（URL）`.

Tai konkretus kalbos taisyklės, paremtos teisingos ir neteisingos išvesties pavyzdžiu, atvejis. Tai neįrodo, kad vien raginimo instrukcijos užtikrina teisingą Markdown formatavimą.

Failas [Markdown raginimų kūrimo priemonė](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/utils/markdown/prompts.py) įkelia `templates/language/<language_code>.md` pagal mažosiomis raidėmis paverstą ir tarpų pradžioje bei pabaigoje neturinčią kalbos kodo reikšmę. Jei failo nėra, naudojamos bendrosios instrukcijos. Tai aprašo Markdown raginimo kelią; nemanykite, kad visiems vaizdų ar kitiems vertimo keliams taikomos tos pačios instrukcijos.

Testai [raginimų](https://github.com/Azure/co-op-translator/blob/main/tests/co_op_translator/utils/markdown/test_prompts.py) patikrina, ar įtrauktos japonų kalbos instrukcijos. Taip patvirtinama raginimo surinkimo eiga, o ne vertimo kokybė.

## Kas turėtų būti įtraukta į kalbos taisyklę?

Siūlykite siauro taikymo, pakartojamą pataisą, pateikdami šaltinio pavyzdį, laukiamą elgseną ir kontrpavyzdį, kuriam taisyklė neturėtų būti taikoma. Išsaugokite prasmę, vietaženklius, kodą, URL adresus ir dokumento struktūrą. Vieno žmogaus stiliaus pageidavimo ar vieno kurso terminijos nepaverskite universalia taisykle.

Dabartinė [žodyno realizacija](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/glossary.py) apsaugo terminus nuo vertimo. Tai nėra šaltinio ir tikslinės kalbos terminų žodynas. Prieš žadėdami prisidedantiems asmenims naują terminijos veikseną, aptarkite ją.

## Bendruomenės pavyzdys: pranešimas apie japonišką produkto pavadinimą

Pranešime [apie problemą #527](https://github.com/Azure/co-op-translator/issues/527)@hyoshioka0128 nurodė japonišką vertimą, kuriame buvo pakeistas produkto pavadinimas `Co-op Translator` ir pakeistas `Co-op 翻訳`. Pranešime buvo pateikta nuoroda į paveiktą dokumentą ir ekrano kopija, todėl problemą buvo lengva rasti.

Prisidedantis asmuo taip pat pateikė nuorodą į [susijusį kurso PR](https://github.com/microsoft/AZD-for-beginners/pull/109). Aptardamas problemą, prižiūrėtojas pripažino pranešimą ir pasiūlė ištirti, kodėl pavadinimas pasikeitė, įskaitant terminų apsaugą, žodyno veikimą ir vertimo kelią.

Tai parodo, kaip nedidelis pranešimas gali padėti atlikti platesnį tyrimą, neapsiribojant vienos formuluotės pataisa. Tai nėra patvirtintas rezultatas prieš/ir po pakeitimo ar įrodymas, kad pirmiau pateiktos japonų kalbos Markdown nuorodų instrukcijos išsprendė šią produkto pavadinimo problemą.

Prisidėti galite taip pat: pateikite originalų tekstą, dabartinį vertimą, siūlomą pataisą ir paaiškinkite, kodėl ji svarbi. Jei naudinga, pridėkite nuorodą į dokumentą arba ekrano kopiją. Prieš pranešdami apie problemą neprivalote nustatyti jos priežasties ar parašyti raginimo.

## Taisyklės patikra prieš ją taikant

Pradiniam ir bandomajam paleidimams naudokite tuos pačius šaltinio pavyzdžius, vertėjo versiją, paslaugos teikėjo/modelį ir generavimo nustatymus; keiskite tik siūlomą instrukciją. Užfiksuokite tikslų raginimo pakeitimą ir rezultatus; prireikus pakartokite pavyzdžius, kad atskirtumėte nuoseklų poveikį nuo rezultatų kintamumo. Įtraukite praneštą nesėkmės atvejį, skirtingo konteksto pavyzdžius ir pavyzdžius, kurie jau išversti teisingai.

| Pavyzdys | Šaltinio/kontekstas | Pradinis rezultatas | Bandomasis rezultatas | Recenzento vertinimas |
| --- | --- | --- | --- | --- |
| Praneštas nesėkmės atvejis | Reikia surinkti | Nepaleista | Nepaleista | Laukiama |
| Kontrpavyzdys | Reikia surinkti | Nepaleista | Nepaleista | Laukiama |
| Nepaveiktas pavyzdys | Reikia surinkti | Nepaleista | Nepaleista | Laukiama |

Struktūros nekintamumo sąlygas tikrinkite atskirai nuo kalbinių vertinimų. Sėkmingas raginimo įkėlimo testas nėra kokybės vertinimas, o vienintelis tikslus laukiamas sakinys nėra vienintelis tinkamas vertimas. Jei trūksta konteksto, modelio paleidimų ar kalbos peržiūros, palikite pasiūlymą laukiantį, užuot teigę, kad problema išspręsta.
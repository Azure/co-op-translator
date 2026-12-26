# Contribuiți la îmbunătățirea limbilor

Cunoștințele tale lingvistice pot contribui la îmbunătățirea Co-op Translator. Începe cu un exemplu, o corectură sugerată și o explicație folosind [formularul de feedback pentru traduceri](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml). Nu trebuie să scrii cod sau să plătești pentru o rulare a modelului.

## De la o sesizare la o îmbunătățire comună

1. Un colaborator furnizează un fragment din sursă, traducerea acestuia și contextul.
2. Un revizor lingvistic verifică sensul, naturalețea și dacă sugestia depinde de o anumită variantă regională sau de un anumit curs.
3. Un responsabil de mentenanță decide dacă remedierea aparține cursului sursă, unei instrucțiuni lingvistice comune, configurației terminologice sau codului de traducere.
4. Pentru o regulă comună, un responsabil de mentenanță compară rezultatele obținute înainte și după modificare, atât pentru exemplul semnalat, cât și pentru exemple fără legătură. Colaboratorii pot revizui aceste rezultate fără să ruleze ei înșiși instrumentul.
5. PR-ul rezultat face trimitere la sesizare și îi menționează pe cei care au furnizat exemple și au făcut revizuirea. Implementarea sau regenerarea în depozitele care folosesc traducerea reprezintă un pas separat.

O sesizare nu modifică automat instrucțiunile și nu regenerează traducerile cursului. Corecturile specifice unui curs ar trebui să rămână legate de depozitul cursului. Nu presupune că o modificare manuală se va păstra la o retraducere ulterioară; verifică ce se întâmplă în fluxul de lucru respectiv.

## Exemplu existent: linkuri Markdown în japoneză

Fișierul de instrucțiuni în limba [japoneză](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/templates/language/ja.md) îi cere modelului să traducă textul linkului, păstrând sintaxa Markdown și destinația linkului. De exemplu, un link scris astfel `[text](../../../docs/URL)` nu trebuie să devină `「text」（URL）`.

Acesta este un exemplu clar al unei reguli lingvistice susținute de o ilustrare a unui rezultat corect și a unuia incorect. Nu demonstrează că instrucțiunile din prompt garantează, de unele singure, un rezultat Markdown corect.

Generatorul de prompturi Markdown [încarcă](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/utils/markdown/prompts.py) fișierul `templates/language/<language_code>.md` folosind un cod de limbă transformat în litere mici și fără spații la început sau la sfârșit. Dacă nu există niciun fișier, folosește instrucțiunile comune. Aceasta descrie fluxul prompturilor Markdown; nu presupune că toate fluxurile pentru imagini sau alte tipuri de traducere folosesc aceleași instrucțiuni.

Testele pentru [prompturi](https://github.com/Azure/co-op-translator/blob/main/tests/co_op_translator/utils/markdown/test_prompts.py) verifică dacă sunt incluse instrucțiunile în japoneză. Acest lucru verifică asamblarea promptului, nu calitatea traducerii.

## Ce ar trebui să conțină o regulă lingvistică?

Propune o corectură restrânsă și repetabilă, cu un exemplu din sursă, comportamentul așteptat și un contraexemplu în care regula nu trebuie aplicată. Păstrează sensul, substituenții, codul, URL-urile și structura documentului. Evită să transformi preferința stilistică a unei persoane sau terminologia unui singur curs într-o regulă universală.

Implementarea actuală a [glosarului](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/glossary.py) protejează termenii împotriva traducerii. Nu este un dicționar terminologic sursă-țintă. Discută despre comportamentul terminologic nou înainte de a le face promisiuni colaboratorilor.

## Exemplu din comunitate: o sesizare privind numele unui produs în japoneză

În [sesizare #527](https://github.com/Azure/co-op-translator/issues/527), @hyoshioka0128 a identificat o traducere în japoneză care a modificat numele produsului `Co-op Translator` în `Co-op 翻訳`. Sesizarea includea un link către documentul afectat și o captură de ecran, ceea ce a făcut ca problema să fie ușor de localizat.

Colaboratorul a adăugat și un link către un [PR asociat pentru un curs](https://github.com/microsoft/AZD-for-beginners/pull/109). În discuția din problemă, responsabilul de mentenanță a luat act de sesizare și a propus să investigheze de ce s-a modificat numele, inclusiv protecția terminologică, comportamentul glosarului și fluxul de traducere.

Acest exemplu arată cum o sesizare simplă poate sprijini o investigație care depășește corectarea unei formulări individuale. Nu reprezintă un rezultat verificat înainte/și după și nici o dovadă că instrucțiunile de mai sus pentru linkurile Markdown în japoneză au rezolvat această problemă legată de numele produsului.

Poți contribui în același mod: oferă textul original, traducerea actuală, corectura sugerată și motivul pentru care contează. Adaugă un link către document sau o captură de ecran, dacă este util. Nu trebuie să identifici cauza sau să scrii un prompt înainte de a semnala problema.

## Validarea înainte de adoptarea unei reguli

Folosește aceleași exemple-sursă, aceeași versiune a traducătorului, același furnizor/și același model, precum și aceleași setări de generare, pentru rulările de referință și cele candidate, modificând doar instrucțiunea propusă. Înregistrează modificarea efectivă a promptului și rezultatele; repetă exemplele când este necesar pentru a distinge un efect consecvent de variabilitatea rezultatelor. Include problema semnalată, contexte contrastante și exemple care se traduc deja corect.

| Exemplu | Sursă/context | Rezultatul de referință | Rezultatul candidat | Evaluarea revizorului |
| --- | --- | --- | --- | --- |
| Problema semnalată | De colectat | Nerulat | Nerulat | În așteptare |
| Contraexemplu | De colectat | Nerulat | Nerulat | În așteptare |
| Exemplu neafectat | De colectat | Nerulat | Nerulat | În așteptare |

Verifică separat invariantele structurale și evaluările lingvistice. Un test reușit de încărcare a promptului nu reprezintă o evaluare a calității, iar o singură formulare exactă așteptată nu este singura traducere validă. Dacă lipsesc contextul, rulările modelului sau evaluarea lingvistică, lasă propunerea în așteptare în loc să afirmi că problema a fost rezolvată.
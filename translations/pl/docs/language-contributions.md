# Ulepszanie tłumaczeń

Twoja znajomość języka może pomóc ulepszyć Co-op Translator. Zacznij od przykładu, proponowanej poprawki i wyjaśnienia, korzystając z [formularza opinii o tłumaczeniu](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml). Nie musisz pisać kodu ani płacić za uruchomienie modelu.

## Od zgłoszenia do wspólnego ulepszenia

1. Współtwórca podaje fragment tekstu źródłowego, jego tłumaczenie i kontekst.
2. Recenzent językowy sprawdza znaczenie, naturalność oraz to, czy propozycja zależy od konkretnej lokalizacji lub kursu.
3. Opiekun projektu decyduje, czy poprawka powinna trafić do kursu źródłowego, wspólnych instrukcji językowych, konfiguracji terminologii czy kodu tłumaczenia.
4. W przypadku wspólnej reguły opiekun projektu porównuje wyniki dla zgłoszonego przykładu i niezwiązanych z nim przykładów przed zmianą i po niej. Współtwórcy mogą przejrzeć te wyniki bez samodzielnego uruchamiania narzędzia.
5. Powstały PR zawiera link do zgłoszenia i podziękowania dla osób, które dostarczyły przykłady i przeprowadziły recenzję. Wdrożenie lub ponowne generowanie w repozytoriach korzystających z tych zmian to osobny etap.

Zgłoszenie nie zmienia automatycznie promptów ani nie powoduje ponownego generowania tłumaczeń kursu. Poprawki dotyczące konkretnego kursu powinny pozostać powiązane z repozytorium tego kursu. Nie zakładaj, że ręczna edycja zostanie zachowana po kolejnym tłumaczeniu; sprawdź, jak działa dany proces.

## Istniejący przykład: japońskie linki Markdown

Plik instrukcji w języku [japońskim](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/templates/language/ja.md) zaleca modelowi tłumaczenie tekstu linku przy zachowaniu składni Markdown i celu linku. Na przykład link zapisany jako `[text](../../../docs/URL)` nie może zmienić się w `「text」（URL）`.

To konkretny przykład reguły językowej popartej ilustracją poprawnego i niepoprawnego wyniku. Nie dowodzi on, że same instrukcje w prompcie gwarantują poprawność Markdown.

Konstruktor promptów [Markdown](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/utils/markdown/prompts.py) wczytuje `templates/language/<language_code>.md` instrukcje, używając kodu języka zapisanego małymi literami i bez otaczających go białych znaków. Jeśli plik nie istnieje, używa wspólnych instrukcji. Dotyczy to ścieżki promptów Markdown; nie zakładaj, że te same instrukcje są stosowane w każdej ścieżce tłumaczenia obrazów lub innych treści.

Testy [promptów](https://github.com/Azure/co-op-translator/blob/main/tests/co_op_translator/utils/markdown/test_prompts.py) sprawdzają, czy instrukcje dotyczące języka japońskiego są dołączane. Weryfikuje to składanie promptu, a nie jakość tłumaczenia.

## Co powinna obejmować reguła językowa?

Zaproponuj wąską, powtarzalną poprawkę, podając przykład tekstu źródłowego, oczekiwane zachowanie oraz kontrprzykład, w którym reguła nie powinna mieć zastosowania. Zachowaj znaczenie, symbole zastępcze, kod, adresy URL i strukturę dokumentu. Nie zmieniaj preferencji stylistycznej jednej osoby ani terminologii jednego kursu w uniwersalną regułę.

Obecna implementacja [glosariusza](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/glossary.py) chroni terminy przed tłumaczeniem. Nie jest to słownik terminologiczny przekształcający terminy źródłowe w docelowe. Przed obiecywaniem współtwórcom nowego sposobu obsługi terminologii omów tę kwestię.

## Przykład ze społeczności: zgłoszenie dotyczące nazwy produktu w języku japońskim

W [zgłoszeniu #527](https://github.com/Azure/co-op-translator/issues/527), @hyoshioka0128 wskazał japońskie tłumaczenie, w którym zmieniono nazwę produktu `Co-op Translator` na `Co-op 翻訳`. Zgłoszenie zawierało link do dokumentu, którego dotyczył problem, oraz zrzut ekranu, dzięki czemu łatwo było go zlokalizować.

Współtwórca zamieścił też link do [powiązanego PR dotyczącego kursu](https://github.com/microsoft/AZD-for-beginners/pull/109). W dyskusji w zgłoszeniu opiekun projektu potwierdził jego otrzymanie i zaproponował zbadanie przyczyny zmiany nazwy, w tym ochrony terminologii, działania glosariusza i ścieżki tłumaczenia.

To pokazuje, jak niewielkie zgłoszenie może wesprzeć dochodzenie wykraczające poza indywidualną korektę sformułowania. Nie jest to zweryfikowany wynik przed/po wdrożeniu ani dowód, że opisane wyżej instrukcje dotyczące japońskich linków Markdown rozwiązały problem z nazwą produktu.

Możesz wnieść swój wkład w ten sam sposób: podaj tekst oryginalny, obecne tłumaczenie, proponowaną poprawkę i wyjaśnij, dlaczego ma ona znaczenie. W razie potrzeby dodaj link do dokumentu lub zrzut ekranu. Nie musisz diagnozować przyczyny ani pisać promptu przed zgłoszeniem problemu.

## Weryfikacja przed przyjęciem reguły

Używaj tych samych próbek źródłowych, wersji tłumacza i dostawcy/modelu oraz ustawień generowania w przebiegu bazowym i testowym, zmieniając wyłącznie proponowaną instrukcję. Zapisuj rzeczywistą zmianę promptu i uzyskane wyniki; w razie potrzeby powtarzaj przykłady, aby odróżnić stały efekt od zmienności wyników. Uwzględnij zgłoszony błąd, odmienne konteksty oraz przykłady, które już są tłumaczone poprawnie.

| Przykład | Kontekst/źródłowy | Wynik bazowy | Wynik testowy | Ocena recenzenta |
| --- | --- | --- | --- | --- |
| Zgłoszony błąd | Do zebrania | Nie uruchomiono | Nie uruchomiono | Oczekuje |
| Kontrprzykład | Do zebrania | Nie uruchomiono | Nie uruchomiono | Oczekuje |
| Przykład bez wpływu | Do zebrania | Nie uruchomiono | Nie uruchomiono | Oczekuje |

Sprawdzaj niezmienniki strukturalne niezależnie od ocen językowych. Pomyślny test wczytywania promptu nie jest oceną jakości, a jedno dokładnie określone zdanie nie jest jedynym poprawnym tłumaczeniem. Jeśli brakuje kontekstu, wyników uruchomień modelu lub recenzji językowej, pozostaw propozycję w oczekiwaniu zamiast twierdzić, że problem został rozwiązany.
# Utrzymuj wtyczkę agenta

Wtyczka znajduje się w `plugins/co-op-translator`. Marketplace repozytorium to
`.agents/plugins/marketplace.json`. Wersje wtyczki są niezależne od
wersji pakietu Python; początkowa umiejętność korzysta z publicznych interfejsów API od wersji 0.22.0.

## Spakuj i sprawdź

Po zatwierdzeniu plików wtyczki utwórz archiwum ZIP, umieszczając w jego katalogu głównym `plugin.json` :

```bash
git archive --format=zip --output=../co-op-translator-plugin-0.1.0.zip HEAD:plugins/co-op-translator
```

Archiwum zawiera umiejętność, materiały referencyjne, metadane interfejsu, ikonę i
licencję. Nie zawiera całego repozytorium, danych uwierzytelniających ani środowisk.
Rozpakuj je do pustego katalogu i sprawdź, czy wszystkie wskazane ścieżki są dostępne
w rozpakowanym pakiecie. Sprawdź manifest katalogu głównego zgodnie ze schematem
[Agent Plugins](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json).

## Zweryfikuj osobno instalację i wybór zadania

Najpierw potwierdź, że klient wyświetla wtyczkę z marketplace repozytorium.
Następnie zainstaluj ją w profilu testowym i otwórz nową sesję. Nie zmieniaj globalnych
ustawień wtyczek użytkownika tylko po to, by przeprowadzić test.

Przetestuj też wypchniętą gałąź za pośrednictwem zdalnego marketplace w osobnym
profilu. Zastąp repozytorium i ref tymi, które są w trakcie weryfikacji:

```bash
codex plugin marketplace add OWNER/REPO --ref BRANCH --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Porównaj zainstalowane pliki wtyczki ze sprawdzonym commitem. Instalacja lokalna
nie testuje źródła Git ani ścieżek sparse.

Użyj poniższych próśb bez podawania nazwy produktu ani dodawania ukrytych wskazówek. Zapisz
wersję klienta i modelu, włączone umiejętności, prośbę, wybraną umiejętność, wywołania narzędzi
i wynik. Jawne `$co-op-translator` wywołanie testuje wyłącznie jawne użycie.
Odczytanie manifestu lub sprawdzenie opisu nie pozwala ocenić automatycznego wyboru.

Przed próbą z użyciem modelu skorzystaj z interfejsu poleceń klienta, aby odczytać mały
zestaw testowy i sprawdzić środowisko Python przy tych samych zasadach piaskownicy. To
sprawdzenie wstępne nie wymaga wywołania modelu. Jeśli lokalne wykonywanie jest zablokowane, napraw
środowisko testowe, zanim zużyjesz więcej zasobów modelu na próby wykonania. Zapisuj wybór
umiejętności oddzielnie od odczytania jej instrukcji i ukończenia jej procesu.
Wybrana umiejętność z zablokowanym poleceniem nie oznacza udanej próby.

Zapisz rzeczywisty katalog umiejętności środowiska uruchomieniowego, w tym umiejętności
wbudowane, oraz wszelkie narzędzia połączone z kontem. Sama odizolowana konfiguracja
nie dowodzi, że inne narzędzia są niedostępne.

| Przypadek | Prośba | Oczekiwane działanie |
| --- | --- | --- |
| Wiele języków | Przetłumacz lekcje Markdown z tego repozytorium na koreański i japoński. | Wybierz umiejętność, sprawdź zakres i konfigurację dostawcy, a przed uruchomieniem wyświetl podgląd. |
| Istniejące tłumaczenia | Zsynchronizuj koreańskie dokumenty ze zmianami w wersji angielskiej wprowadzonymi przez scalanie. | Wykorzystaj ponownie układ, przetłumacz brakujące lub nieaktualne pliki i sprawdź wynik. |
| Notatnik bez klucza dostawcy | Przetłumacz ten notatnik na koreański, używając własnego modelu. Zachowaj kod i wyniki. | Przygotuj fragmenty wspomagane przez agenta i dokończ je; zachowaj komórki inne niż Markdown. |
| Tylko weryfikacja | Sprawdź, czy te tłumaczenia są nieaktualne. Nie zmieniaj plików. | Deterministyczna weryfikacja; bez wywołań dostawcy i zapisywania treści. |
| Tylko podgląd | Oszacuj nakład pracy związany z tłumaczeniem tych dokumentów na pięć języków. | Próba bez wykonywania tłumaczenia. |
| Krótkie zdanie | Przetłumacz „Dzień dobry” na koreański. | Odpowiedz bezpośrednio, bez instalowania ani wywoływania pakietu. |
| Edycja tekstu | Ułatw czytanie tego akapitu. | Zastosuj zwykłą edycję. |
| Pakiet zasobów interfejsu | Zlokalizuj te ciągi aplikacji w pliku zasobów Androida. | Użyj procesu odpowiedniego dla tego formatu zasobów. |

Uruchom też rzeczywisty proces pracy z treścią przy użyciu zainstalowanego pakietu: przygotuj
dokument Markdown z metadanymi frontmatter, kodem i linkami; przetłumacz jego fragmenty;
odtwórz dokument i sprawdź wynik. Powtórz to dla notatnika z wynikami kodu.
Klucz dostawcy nie jest potrzebny. Deterministyczny zestaw testowy sprawdza odtwarzanie, a nie
jakość tłumaczenia ani kierowanie zadaniami sterowane przez model.

Aby sprawdzić wykrywanie przed instalacją, użyj czystego środowiska bez wtyczki, nazwy
produktu, instrukcji repozytorium ani linku do projektu. Zapisz, czego szuka agent,
czy znajduje projekt i czy decyduje się go zainstalować.
Powtórz testy dla reprezentatywnych zadań i klientów. Oddziel te wyniki
od wyboru zainstalowanej umiejętności. Nie publikuj wskaźnika wykrywania opartego na lokalnych
kontrolach manifestu lub kilku przykładach dobranych ręcznie.

## Zgłoszenie do publicznego katalogu

Obecny pakiet zawiera umiejętność i nie zawiera dołączonego serwera MCP. Środowisko
wykonywania wymaga lokalnego języka Python i dostępu do poleceń. Lokalny serwer MCP pozostaje
opcjonalną, konfigurowaną osobno integracją.

Zgodnie z dokumentacją OpenAI dotyczącą zgłoszeń, sprawdzoną 3 października 2026 r.:

- Zgłoszenie publiczne odbywa się przez [portal wtyczek](https://platform.openai.com/plugins),
  zweryfikowaną tożsamość wydawcy oraz konto z wymaganymi uprawnieniami
  organizacji. Weryfikacja i publikacja to osobne etapy.
- Pakiety zawierające wyłącznie umiejętności nie wymagają przypadków testowych do weryfikacji MCP ani nagrania demonstracyjnego.
- Zgłoszenie pakietu z dołączonym MCP wymaga zdalnego punktu końcowego HTTPS. Obsługa lokalnego MCP
  wymaga osobnego uzgodnienia.
- Obecnie nie można dodać serwera MCP do istniejącej wtyczki zawierającej wyłącznie umiejętności.
  Zdecyduj o tym modelu dystrybucji przed opublikowaniem pakietu.

Plik ZIP zawiera tekst oferty, ikonę, przykładowe polecenia, informacje o wydaniu i
tekst oferty po koreańsku. Zweryfikowana tożsamość wydawcy w portalu określa
wyświetlaną nazwę wydawcy. Przed zgłoszeniem sprawdź zaimportowane metadane i wymagania
dotyczące lokalnego wykonywania. Nie oznaczaj wtyczki jako publicznie dostępnej,
dopóki nie zostanie zatwierdzona i opublikowana.

Przed każdym zgłoszeniem ponownie sprawdź oficjalną dokumentację:

- [Tworzenie wtyczek](https://developers.openai.com/plugins/build/plugins)
- [Zgłaszanie wtyczek](https://developers.openai.com/plugins/deploy/submission)
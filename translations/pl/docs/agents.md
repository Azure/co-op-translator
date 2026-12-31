# Używaj Co-op Translator z agentem AI

Tłumacz dokumentację repozytorium, a następnie aktualizuj ją wraz ze zmianami w źródle.
Umiejętność Co-op Translator podaje agentowi instrukcje, jak sprawdzić zakres, wyświetlić podgląd
pracy, wykonać tłumaczenie i sprawdzić jego wynik.

## Kiedy używać

| Prośba | Użyć Co-op Translator? |
| --- | --- |
| Przetłumaczyć powiązane lekcje w formacie Markdown na kilka języków | Tak: zachowaj układ repozytorium i sprawdź wynik. |
| Odświeżyć istniejące tłumaczenia po scaleniu | Tak: wykryj brakujące lub nieaktualne pliki i pomijaj niezmienione tłumaczenia. |
| Przetłumaczyć notatnik, zachowując komórki kodu i wyniki | Tak: użyj interfejsu API treści wspomaganego przez agenta lub skonfigurowanego dostawcy. |
| Sprawdzić aktualność tłumaczeń bez wywoływania modelu | Tak: przeprowadź deterministyczny przegląd. |
| Przetłumaczyć jedno krótkie zdanie na czacie | Zwykle nie potrzeba żadnego narzędzia. |
| Zlokalizować ciągi interfejsu użytkownika aplikacji w pakietach zasobów | Użyj przepływu pracy przeznaczonego dla tego formatu zasobów. |

Nie ma ustalonego progu rozmiaru dokumentu. Przydatnymi wskazówkami są wiele
plików lub języków, odnośniki i kod, które należy zachować podczas tłumaczenia, oraz powtarzające się
aktualizacje. Nawet małe repozytorium może skorzystać z synchronizacji.

## Zainstaluj umiejętność

Pakiet znajduje się w
[`plugins/co-op-translator`](https://github.com/Azure/co-op-translator/tree/main/plugins/co-op-translator).
Zawiera przenośny manifest wtyczki i jedną umiejętność. Wymaga agenta z dostępem do
lokalnych plików i poleceń. Nie zawiera Pythona, danych uwierzytelniających modelu ani
serwera MCP.

### Wtyczka Codex

W repozytorium zawierającym wtyczkę zarejestruj jej marketplace i zainstaluj ją:

```bash
codex plugin marketplace add .
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Gdy pakiet będzie dostępny w domyślnej gałęzi repozytorium upstream, instalacja zdalna
może wyglądać tak:

```bash
codex plugin marketplace add Azure/co-op-translator --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
```

Ścieżki sparse ograniczają checkout do plików marketplace i wtyczki. Dodaj
`--ref <branch-or-tag>` podczas testowania pakietu, zanim trafi on do domyślnej
gałęzi.

Po instalacji otwórz nową sesję agenta. W obsługiwanym kliencie desktopowym
marketplace repozytorium udostępnia też wtyczkę w przeglądarce wtyczek.
Jeśli zmiany nie są widoczne, przeładuj klienta zgodnie z opisem w dokumentacji wtyczek.

### Inne klienty obsługujące Agent Skills

Skopiuj cały `plugins/co-op-translator/skills/co-op-translator` katalog
do lokalizacji umiejętności obsługiwanej przez klienta. Zachowaj `references/` wraz z
`SKILL.md`. Postępuj zgodnie z instrukcjami instalacji klienta; umieszczenie umiejętności
gdzieś w repozytorium nie gwarantuje, że klient ją załaduje.

W przypadku klientów korzystających z MCP istniejący [serwer MCP](mcp.md) udostępnia te same
interfejsy API tłumaczeń. Skonfiguruj go osobno, jeśli chcesz wywoływać narzędzia zamiast
lokalnych poleceń Pythona.

## Poproś agenta o tłumaczenie

Aby po raz pierwszy jawnie użyć wtyczki Codex:

```text
Use $co-op-translator:co-op-translator to translate this repository's Markdown
docs into Korean and Japanese. Preview the work, run the translation, and check
the results.
```

Codex identyfikuje umiejętności wtyczek jako `plugin-name:skill-name`. Jeśli skopiowano
samodzielną umiejętność, jej nazwa to `co-op-translator`. Użyj nazwy wyświetlanej przez
selektor umiejętności klienta.

Następnie wypróbuj prośbę bez nazwy produktu:

```text
The English docs changed after the merge. Sync the existing Korean and Japanese
translations and show any remaining issues.
```

Umiejętność obsługuje niejawną aktywację. To, czy zostanie wybrana, zależy od
hosta, prośby i innych dostępnych umiejętności. Instalacja udostępnia umiejętność,
ale nie gwarantuje, że zostanie wybrana przy każdym żądaniu tłumaczenia.

## Wybierz, kto wywołuje model

| Tryb | Co się dzieje | Dane uwierzytelniające |
| --- | --- | --- |
| Przetwarzanie wsadowe repozytorium | Co-op Translator wykrywa pliki, wywołuje dostawcę, zapisuje tłumaczenia i metadane aktualności. | [Azure OpenAI, OpenAI lub Anthropic](configuration.md) |
| Treść wspomagana przez agenta | Agent hosta tłumaczy przygotowane fragmenty Markdown lub notatnika; Co-op Translator odtwarza treść. | Bez osobnego klucza LLM dla Co-op Translator |
| Przegląd lub uruchomienie próbne | Co-op Translator sprawdza pliki lokalne lub szacuje zakres pracy. | Bez danych uwierzytelniających dostawcy |

Subskrypcja agenta nie zapewnia danych uwierzytelniających dostawcy na potrzeby
przetwarzania wsadowego repozytorium. Treść tłumaczona z pomocą agenta nie tworzy metadanych synchronizacji repozytorium.
Tłumaczenie wspomagane przez agenta nadal zużywa limit użycia modelu agenta hosta.
Przetwarzanie wsadowe repozytorium korzysta z rozliczeń i limitów skonfigurowanego dostawcy. Przeglądy i
uruchomienia próbne nie wywołują modelu tłumaczeniowego, choć zlecenie ich wykonania agentowi
nadal zużywa jego przydział.
Tłumaczenie tekstu na obrazach korzysta ze [skonfigurowanego dostawcy obrazów](configuration.md#azure-ai-vision). Zobacz [przykłady API](api.md) i [MCP](mcp.md) z dokładnymi kontraktami.

Zwykła synchronizacja ponownie tłumaczy nieaktualne pliki i może nadpisać zaakceptowane
przez człowieka sformułowania. Sprawdź różnice. Integracje zachowujące zaakceptowane zmiany mogą
korzystać z opcjonalnego [dostawcy stanu tłumaczenia](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Udostępnij przepływ pracy w repozytorium korzystającym z narzędzia

Jeśli Twoje repozytorium korzysta już z Co-op Translator, dodaj krótką instrukcję do
wytycznych dla agenta odczytywanych przez używanego klienta. Na przykład:

```text
For repository documentation translation or synchronization, use the
co-op-translator skill when available. Keep our existing source root, language
selection, and output layout. Preview the work, run the authorized translation,
then review freshness and run our documentation checks.
```

To wskazówka dotycząca routingu dla tego repozytorium. Nie instaluje pakietu ani
nie rejestruje umiejętności globalnie.

## Wykrywanie przed instalacją

To osobne kroki:

1. **Znajdź projekt.** Dokumentacja umożliwiająca wyszukiwanie, metadane pakietu, odnośniki z
   repozytoriów korzystających z narzędzia oraz opublikowany katalog dają agentom sposoby
   na znalezienie Co-op Translator.
2. **Zainstaluj lub włącz integrację.** Użytkownik lub agent ładuje umiejętność za pomocą
   obsługiwanej metody instalacji.
3. **Wybierz ją do zadania.** Host widzi jej opis i może wybrać ją dla
   pasującego żądania.

Sama zmiana pliku README nie sprawi, że każdy agent znajdzie i zainstaluje narzędzie. Marketplace
repozytorium jest kanałem dystrybucji, a nie publicznym katalogiem.
Publikacja w publicznym katalogu wymaga osobnego zgłoszenia i weryfikacji. Zobacz
[utrzymanie wtyczki](agent-plugin-maintenance.md) — informacje o pakowaniu i walidacji.
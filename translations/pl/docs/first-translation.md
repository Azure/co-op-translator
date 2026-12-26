# Przetłumacz, edytuj i sprawdź mały projekt

Zacznij od dwóch krótkich plików Markdown i jednego języka docelowego. Zobaczysz, gdzie zapisywane są tłumaczenia, co się dzieje po zmianie tekstu źródłowego i jak sprawdzić wynik.

## Zarejestrowane wyniki

Przykład uruchomiono 19 września 2026 r. za pomocą Co-op Translator 0.21.0 i Azure OpenAI (`gpt-5-mini`). Niezmodyfikowane polecenia CLI wywołano za pośrednictwem Click, korzystając z `CliRunner` z użyciem zbudowanego pakietu wheel i istniejących zależności Pythona.

| Krok | Wynik |
| --- | --- |
| Podgląd | Kod wyjścia 0; nie zażądano tłumaczenia przez model |
| Tłumaczenie początkowe | Kod wyjścia 0; 27,36 sekundy |
| Początkowa weryfikacja | Kod wyjścia 0 |
| Edycja pliku README i weryfikacja | Kod wyjścia 1; wykryto nieaktualne tłumaczenie |
| Aktualizacja tłumaczenia | Kod wyjścia 0; 22,17 sekundy |
| Weryfikacja po aktualizacji | Kod wyjścia 0; brak błędów i ostrzeżeń |
| Niezmieniony przewodnik | Identyczne bajty przed i po aktualizacji pliku README |
| Ponowne uruchomienie | Kod wyjścia 0; identyczne sumy kontrolne wszystkich plików tłumaczeń |

To pomiary poszczególnych uruchomień, a nie gwarancje wydajności. Nie uwzględniono czasu konfiguracji; nie mierzono kosztów dostawcy. Niezmienione uruchomienie może nadal sprawdzać dostępność dostawcy.

Obejrzyj [tłumaczenie początkowe](../../../docs/assets/demo/before.txt), [zaktualizowane tłumaczenie](../../../docs/assets/demo/after.txt), [pełny diff tłumaczenia](../../../docs/assets/demo/update.diff), [weryfikację nieaktualnego tłumaczenia](../../../docs/assets/demo/review-stale.txt), [końcową weryfikację](../../../docs/assets/demo/review-after.txt), a także [szczegóły uruchomienia](../../../docs/assets/demo/results.json). Tłumaczenie całego pliku może zmienić inne sformułowania, co widać na zarejestrowanym diffie. Oba artefakty tekstowe zachowują wygenerowane zastrzeżenie.

Weryfikacja przez człowieka nadal ma znaczenie: zarejestrowana aktualizacja zawiera `[사용 가이드](guide.md)을`; partykuła koreańska powinna brzmieć `[사용 가이드](guide.md)를`. Artefakty tekstowe zachowują ten wynik, zamiast przedstawiać edytowane tłumaczenie jako wynik modelu. Weryfikacja strukturalna kończy się powodzeniem pomimo tego problemu językowego.

## 1. Przygotuj mały folder

Użyj Pythona 3.11–3.14 i [konfiguracji środowiska wirtualnego](configuration.md#local-runtime-setup). Poniższa przypięta wersja odtwarza zarejestrowany przykład 0.21.0; nie jest to zalecana wersja dla nowego projektu. Przy nowej konfiguracji postępuj zgodnie z przewodnikiem konfiguracji. [Przepływy pracy agentów](agents.md) wymagają wersji 0.22.0 lub nowszej.

Aby odtworzyć ten przykład, zainstaluj zarejestrowaną wersję:

```bash
python -m pip install co-op-translator==0.21.0
mkdir translation-demo
cd translation-demo
git init
```

Pobierz [README.txt](../../../docs/assets/demo/README.txt) i [guide.txt](../../../docs/assets/demo/guide.txt) do tego folderu, zapisując je jako `README.md` i `guide.md`. To niewielkie, fikcyjne dokumenty projektu; instalowanie aplikacji nie jest potrzebne.

Plik README zawiera blok kodu i odsyłacz do `guide.md`. Jego ostatnie zdanie brzmi:

```text
Notes are saved locally.
```

W tym folderze pozostaw tylko te dwa dokumenty źródłowe. Wszystkie poniższe polecenia uruchamiaj w `translation-demo` i działają one w Bash oraz PowerShell.

## 2. Wyświetl podgląd bez danych uwierzytelniających

```bash
translate -l "ko" -md --dry-run
```

Podgląd szacuje nakład pracy związany z tłumaczeniem bez wywoływania modelu i zapisywania tłumaczeń. Szacunki tokenów nie są wyceną. Pierwsze uruchomienie powinno rozpoznać oba pliki Markdown jako nowe zadania.

## 3. Wybierz dostawcę i przetłumacz

Skonfiguruj jednego dostawcę, korzystając z [przewodnika konfiguracji](configuration.md): Azure OpenAI, OpenAI lub Anthropic. Tłumaczenie tekstu przez OpenAI i Anthropic nie wymaga konta Azure. W tym przykładzie usługi obrazów nie są potrzebne.

Jeśli używasz lokalnego pliku `.env` , dodaj `.env` do tego folderu `.gitignore`. Wywołania tłumaczenia korzystają z konta u dostawcy i mogą wiązać się z opłatami.

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Otwórz `translations/ko/README.md` i `translations/ko/guide.md`. Sprawdź koreańskie sformułowania, blok kodu oraz odsyłacz z przetłumaczonego pliku README do przetłumaczonego przewodnika. Sformułowania w wynikach zależą od modelu.

`co-op-review` sprawdza aktualność, strukturę i lokalne odsyłacze. Pozytywny wynik nie poświadcza poprawności językowej. Przed kontynuowaniem usuń zgłoszone błędy.

Zapisz pomyślny stan bazowy w Git (w razie potrzeby najpierw skonfiguruj tożsamość Git):

```bash
git add README.md guide.md translations
git commit -m "Record initial Korean translation"
```

## 4. Zmień tekst źródłowy

W pliku `README.md`zastąp `Notes are saved locally.` następującym tekstem:

```text
Notes are saved locally as Markdown files.
```

Pozostaw plik `guide.md` bez zmian. Następnie uruchom:

```bash
co-op-review -l "ko"
translate -l "ko" -md --dry-run
```

Weryfikacja powinna zgłosić, że tłumaczenie pliku README jest nieaktualne, i zakończyć się niepowodzeniem. To oczekiwany stan pośredni. Podgląd powinien wskazać zadanie do wykonania dla zmienionego pliku README.

## 5. Zaktualizuj i sprawdź diff

```bash
translate -l "ko" -md
git diff -- README.md translations/ko/README.md
git diff -- translations/ko/guide.md
co-op-review -l "ko"
```

Sprawdź rzeczywisty diff: domyślnie CLI ponownie tłumaczy zmieniony plik, więc model może też poprawić inne sformułowania w tym pliku. Niezmieniony przewodnik nie powinien mieć żadnych zmian w diffie. Weryfikacja nie powinna już zgłaszać nieaktualności pliku README; inne wykryte problemy sprawdź, zamiast je ignorować.

Zachowanie edycji człowieka na poziomie bloków Markdown wymaga opcjonalnego dostawcy stanu tłumaczenia w [API Pythona](api.md). Nie jest on włączony w tych poleceniach CLI.

## 6. Uruchom ponownie bez zmian

Zatwierdź zaktualizowane źródło i tłumaczenie:

```bash
git add README.md translations
git commit -m "Update Korean translation after source edit"
translate -l "ko" -md
git diff --exit-code -- translations
```

Jeśli tłumaczenia są aktualne, a konfiguracja nie uległa zmianie, translator pomija pliki. Ostatnie polecenie Git powinno nie wykazać żadnych zmian i zakończyć się powodzeniem.

## Następne kroki

- [Przetłumacz tylko plik README i otwórz pull request](github-actions.md#your-first-readme-translation-pr).
- [Wybierz CLI, API Pythona lub MCP](workflows.md).
- [Zgłoś problem z tłumaczeniem bez pisania kodu](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml).
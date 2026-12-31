# Dokumentacja CLI

Co-op Translator instaluje następujące punkty wejścia wiersza poleceń:

- `translate`
- `evaluate`
- `migrate-links`
- `co-op-review`
- `co-op-translator-mcp`

Polecenia `translate`, `evaluate`, `migrate-links`oraz `co-op-review` są kierowane przez `co_op_translator.__main__`, który wybiera implementację polecenia na podstawie nazwy wywołanego skryptu. Serwer MCP używa `co_op_translator.mcp.server` bezpośrednio.

Jeśli zastanawiasz się nad wyborem między CLI, Python API i MCP, zacznij od [Wybór przepływu pracy](workflows.md).

## Wyjście konsoli

W terminalach interaktywnych formatowanie nagłówka polecenia, postępu i podsumowań obsługuje Rich. W CI i w trybie nieinteraktywnym automatycznie używany jest zwykły tekst.

Ustaw `CO_OP_TRANSLATOR_OUTPUT_STYLE=plain` , aby wymusić zwykły tekst, lub `CO_OP_TRANSLATOR_OUTPUT_STYLE=rich` , aby wymusić formatowanie Rich. Ustaw `CO_OP_TRANSLATOR_NO_PROGRESS=1` , aby zachować podsumowania, ale ukryć dynamiczne paski postępu.

Użyj `translate --json-events progress.ndjson` , gdy inny system potrzebuje
postępu w formacie przeznaczonym do odczytu maszynowego. CLI nadal wyświetla informacje dla użytkownika, a
plik NDJSON otrzymuje wersjonowane `co-op.translation.event.v1` zdarzenia zawierające
stabilne pola, takie jak `type`, `stage_key`, `completed`, `total`oraz
`current_path`.

## Pierwsze użycie CLI

Zacznij tutaj, jeśli używasz Co-op Translatora z terminala:

1. Skonfiguruj dostawcę LLM zgodnie z opisem w sekcji [Konfiguracja](configuration.md).
2. Wybierz typ treści do przetłumaczenia.
3. Najpierw uruchom polecenie o ograniczonym zakresie, na przykład tłumaczenie tylko plików Markdown.
4. Użyj `--dry-run` przed wprowadzeniem dużych zmian w repozytorium.
5. Użyj `co-op-review` po tłumaczeniu, aby sprawdzić strukturę i aktualność.

| Cel | Polecenie, od którego warto zacząć |
| --- | --- |
| Przetłumacz dokumenty Markdown | `translate -l "ko" -md` |
| Przetłumacz notatniki | `translate -l "ko" -nb` |
| Przetłumacz tekst na obrazach | `translate -l "ko" -img` |
| Wyświetl podgląd zmian bez zapisywania plików | `translate -l "ko" -md --dry-run` |
| Sprawdź istniejące tłumaczenia | `co-op-review -l "ko"` |
| Zaktualizuj odnośniki w notatnikach i plikach Markdown | `migrate-links -l "ko" --dry-run` |
| Udostępnij narzędzia klientowi MCP | Skonfiguruj [Serwer MCP](mcp.md) zamiast bezpośrednio uruchamiać polecenia CLI. |

## translate

Tłumacz pliki Markdown, notatniki i tekst na obrazach na jeden lub więcej języków docelowych.

```bash
translate -l "ko ja fr"
```

### Typowe przykłady

Przetłumacz tylko pliki Markdown:

```bash
translate -l "de" -md
```

Przetłumacz tylko notatniki:

```bash
translate -l "zh-CN" -nb
```

Zapisuj tłumaczenia dokumentacji w `docs/i18n/<lang>/`:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md
```

`--source` to alias dla `--root-dir`, a `--output` to alias dla
`--translations-dir`. Ścieżka wyjściowa znajdująca się już w katalogu źródłowym, taka jak
`--source docs --output docs/i18n`, jest prawidłowo rozpoznawana i automatycznie
wykluczana z wyszukiwania plików źródłowych. Ten sam model ścieżek jest używany podczas tłumaczenia,
przeglądu i migracji odnośników. Wyniki tłumaczenia obrazów pozostają w
`<source>/translated_images/`. Jeśli nie podano `--output`, wyniki tekstowe są domyślnie zapisywane w
`<source>/translations/`.

Ogranicz wyszukiwanie plików i podaj terminologię projektu z pliku kontekstowego UTF-8:

```bash
translate --source docs --output docs/i18n -l "ko" -md \
  --include "guides/**/*.md" --exclude "archive/**" \
  --context-file translation-context.md --non-interactive
```

Kontekst jest dodawany po obowiązkowych regułach ochrony Markdown w Co-op Translatorze,
dlatego nie może wyłączyć zachowywania kodu ani miejsc docelowych odnośników.

Przetłumacz pliki Markdown i obrazy:

```bash
translate -l "pt-BR" -md -img
```

Zaktualizuj istniejące tłumaczenia, usuwając je i tworząc ponownie:

```bash
translate -l "ko" -u
```

Uruchom bez interaktywnych monitów:

```bash
translate -l "ko ja" -md -y
```

Zapisz logi:

```bash
translate -l "ko" -s
```

Zapisuj strukturalne zdarzenia postępu:

```bash
translate -l "ko ja" -md --json-events progress.ndjson
```

Przed dużym przebiegiem utwórz plan:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md \
  --include "**/*.md" --dry-run --plan-json plan.json
```

Podczas `--dry-run`, `--plan-json` jedynym żądanym plikiem wyjściowym, który jest
zapisywany. Dane uwierzytelniające dostawcy nie są wymagane.

### Równoległość przetwarzania tekstu

Użyj `--concurrency` , aby przetwarzać wiele par plik tekstowy–język/jednocześnie:

```bash
translate -l "ko ja fr" -md -nb --concurrency 4
```

Wartość domyślna to `1`, co oznacza zachowanie przetwarzania sekwencyjnego. Wartość musi być dodatnią
liczbą całkowitą. Limit dotyczy nowych i nieaktualnych tłumaczeń plików Markdown
i notatników w każdym etapie tekstowym, ponowień formatowania, `--fix`oraz języków obejmujących tylko plik README.
Fragmenty i komórki notatnika w obrębie pliku zachowują dotychczasową kolejność przetwarzania.
Równoległość tłumaczenia obrazów pozostaje bez zmian.

Wybierz wartość odpowiednią do limitów żądań i tokenów dostawcy; zmniejsz ją, jeśli
dostawca ogranicza liczbę żądań. To ustawienie ogranicza liczbę aktywnych zadań/plik–język,
a nie liczbę żądań na minutę. `--dry-run` pozostaje lokalnym oszacowaniem i nie uruchamia żadnych
procesów tłumaczących.

### Opcje

| Opcja | Wymagane | Opis |
| --- | --- | --- |
| `-l`, `--language-codes` | Tak | Rozdzielone spacjami kody języków, na przykład `"es fr de"`lub `"all"`. |
| `-r`, `--root-dir`, `--source` | Nie | Katalog główny źródeł. Domyślnie bieżący katalog. |
| `--translations-dir`, `--output` | Nie | Katalog wyjściowy plików Markdown i notatników. Ścieżki względne są rozwiązywane względem katalogu źródłowego, chyba że zawierają już jego prefiks; domyślnie `translations`. |
| `--include` | Nie | Uwzględnij ścieżki źródłowe pasujące do tego wzorca glob. Powtórz dla wielu wzorców. |
| `--exclude` | Nie | Wyklucz ścieżki źródłowe pasujące do tego wzorca glob. Powtórz dla wielu wzorców. |
| `--context-file` | Nie | Instrukcje dotyczące terminologii i stylu w UTF-8, stosowane po obowiązkowych regułach zachowywania składni. |
| `--concurrency` | Nie | Maksymalna liczba równocześnie przetwarzanych tłumaczeń plików tekstowych/na język. Dodatnia liczba całkowita; domyślnie `1`. |
| `-u`, `--update` | Nie | Usuń istniejące tłumaczenia wybranych języków i utwórz je ponownie. |
| `-img`, `--images` | Nie | Tłumacz tylko pliki obrazów. |
| `-md`, `--markdown` | Nie | Tłumacz tylko pliki Markdown. |
| `-nb`, `--notebook` | Nie | Tłumacz tylko pliki notatników Jupyter. |
| `-d`, `--debug` | Nie | Włącz rejestrowanie debugowania w konsoli. |
| `-s`, `--save-logs` | Nie | Zapisuj logi na poziomie DEBUG w `<root-dir>/logs/`. |
| `--json-events` | Nie | Zapisuj zdarzenia postępu tłumaczenia w formacie NDJSON przeznaczonym do odczytu maszynowego. |
| `--plan-json` | Nie | Zapisz wersjonowany plan tłumaczenia w formacie JSON. Ta opcja pozostaje włączona podczas `--dry-run`. |
| `-x`, `--fix` | Nie | Ponownie przetłumacz pliki Markdown o niskim poziomie pewności na podstawie wcześniejszych wyników oceny. |
| `-c`, `--min-confidence` | Nie | Próg pewności dla `--fix`. Domyślnie `0.7`. |
| `--add-disclaimer`, `--no-disclaimer` | Nie | Dodaj lub pomiń zastrzeżenia dotyczące tłumaczenia maszynowego. Domyślnie włączone w CLI. |
| `-f`, `--fast` | Nie | Przestarzały szybki tryb tłumaczenia obrazów. |
| `-y`, `--yes`, `--non-interactive` | Nie | Automatycznie zatwierdzaj monity; przydatne w CI i podczas uruchomień agentów. |
| `--repo-url` | Nie | Adres URL repozytorium używany w informacji o sparse-checkout tabeli języków README. |
| `--migrate-language-folders` | Nie | Zmień nazwy folderów starszych aliasów, takich jak `cn` lub `tw`, na kanoniczne foldery BCP 47. |
| `--dry-run` | Nie | Wyświetl podgląd migracji folderów językowych i szacunków tłumaczenia bez zapisywania plików. |

Jeśli nie podano flagi typu, `translate` przetwarza pliki Markdown, notatniki i obrazy. Domyślnie obrazy są obsługiwane przez GPT-6.1 Terra w Azure OpenAI. [Skonfiguruj Terra lub wybierz osobny OCR](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

## evaluate

Oceń jakość przetłumaczonego pliku Markdown dla jednego języka.

!!! ostrzeżenie "Eksperymentalne"
    `evaluate` jest funkcją eksperymentalną. Może korzystać z kontroli jakości opartych na regułach i LLM, zapisuje wyniki oceny w metadanych tłumaczenia, a jej model punktacji i sposób obsługi metadanych mogą ulec zmianie.

```bash
evaluate -l "ko"
```

### Typowe przykłady

Użyj bardziej rygorystycznego progu niskiego poziomu pewności:

```bash
evaluate -l "es" -c 0.8
```

Uruchom tylko kontrole oparte na regułach:

```bash
evaluate -l "fr" -f
```

Uruchom tylko kontrole oparte na LLM:

```bash
evaluate -l "ja" -D
```

### Opcje

| Opcja | Wymagane | Opis |
| --- | --- | --- |
| `-l`, `--language-code` | Tak | Pojedynczy kod języka do oceny. Kody aliasów są normalizowane. |
| `-r`, `--root-dir` | Nie | Katalog główny projektu. Domyślnie bieżący katalog. |
| `-c`, `--min-confidence` | Nie | Próg używany przy wyświetlaniu tłumaczeń o niskim poziomie pewności. Domyślnie `0.7`. |
| `-d`, `--debug` | Nie | Włącz rejestrowanie debugowania. |
| `-s`, `--save-logs` | Nie | Zapisuj logi na poziomie DEBUG w `<root-dir>/logs/`. |
| `-f`, `--fast` | Nie | Ocena wyłącznie na podstawie reguł. |
| `-D`, `--deep` | Nie | Ocena wyłącznie z użyciem LLM. |

Domyślnie `evaluate` korzysta zarówno z oceny opartej na regułach, jak i na LLM. Wyniki są zapisywane w metadanych tłumaczenia i podsumowywane w konsoli.

## co-op-review

Uruchom deterministyczne kontrole konserwacyjne tłumaczeń bez danych uwierzytelniających API.

!!! uwaga "Beta"
    `co-op-review` to polecenie przeglądu w wersji beta, działające deterministycznie. Nie wywołuje dostawców modeli ani nie zapisuje plików, ale jego kontrole i schemat wyników problemów mogą ewoluować.

```bash
co-op-review -l "ko"
```

### Typowe przykłady

Sprawdź tłumaczenia koreańskie i japońskie z bieżącego katalogu:

```bash
co-op-review -l "ko ja"
```

Sprawdź określony katalog główny projektu:

```bash
co-op-review -l "fr" -r ./my-course
```

Sprawdź tylko plik README po tłumaczeniu obejmującym wyłącznie README:

```bash
translate -l "ko" --readme-only -y
co-op-review -l "ko" --readme-only --format github
```

`--readme-only` pomija pozostałe dokumenty i zagnieżdżone pliki README. Kończy się błędem, jeśli w katalogu głównym brakuje
`README.md` . W połączeniu z `--changed-from`, sprawdza tylko plik README
wtedy, gdy zmienił się ten plik źródłowy. Tłumaczenie obejmujące wyłącznie README pozostawia źródłowy plik README
bez zmian, w tym wszelkie znaczniki sekcji współdzielonych.

Sprawdź tylko pliki źródłowe zmienione względem bazowej referencji:

```bash
co-op-review -l "ko" --changed-from origin/main
```

Wygeneruj dane wyjściowe w formacie Markdown zgodnym z GitHub, do podsumowań CI:

```bash
co-op-review -l "ko ja" --changed-from origin/main --format github
```

Wygeneruj wersjonowany raport weryfikacyjny w formacie JSON:

```bash
co-op-review --source docs --output docs/i18n -l "ko" --format json
```

### Opcje

| Opcja | Wymagane | Opis |
| --- | --- | --- |
| `-l`, `--language-code` | Nie | Kod języka do sprawdzenia. Można podać go wielokrotnie lub jako wartość rozdzieloną spacjami. Domyślnie sprawdzane są wszystkie wykryte języki tłumaczeń. |
| `-r`, `--root-dir`, `--source` | Nie | Katalog główny źródeł. Domyślnie bieżący katalog. |
| `--translations-dir`, `--output` | Nie | Katalog wyjściowy tłumaczeń. Domyślnie `translations` w katalogu źródłowym. |
| `--include` | Nie | Uwzględnij ścieżki źródłowe pasujące do tego wzorca glob. Powtórz dla wielu wzorców. |
| `--exclude` | Nie | Wyklucz ścieżki źródłowe pasujące do tego wzorca glob. Powtórz dla wielu wzorców. |
| `--changed-from` | Nie | Referencja Git używana do ograniczenia przeglądu do zmienionych plików źródłowych. |
| `--readme-only` | Nie | Sprawdź tylko główny plik `README.md` z tłumaczeniem. |
| `--format` | Nie | Format wyjściowy: `text`, `github`, lub `json`. Domyślnie `text`. |

`co-op-review` sprawdza brakujące i nieaktualne tłumaczenia, strukturę plików Markdown i notatników,
chronione literały kodu, lokalne odnośniki, brakujące lub zduplikowane bloki tekstu
oraz podejrzane, niezmienione fragmenty tekstu angielskiego. Kontrole kompletności i
nieprzetłumaczonego tekstu są deterministycznymi heurystykami; wskazują podejrzane wyniki, ale
nie dowodzą jakości językowej. Brakujące odnośniki i podejrzany tekst domyślnie generują ostrzeżenia; problemy ze strukturą, aktualnością, brakującymi blokami i chronionymi literałami
powodują niepowodzenie polecenia.
powodują niepowodzenie polecenia.

## co-op-translator-mcp

Uruchom serwer MCP Co-op Translatora dla agentów, edytorów i klientów zgodnych z MCP.

```bash
co-op-translator-mcp
```

Domyślnym transportem jest `stdio`. Zobacz [Serwer MCP](mcp.md) przewodnik konfiguracji klienta, narzędzi, zasobów i uwag dotyczących bezpieczeństwa.

### Opcje

| Opcja | Wymagane | Opis |
| --- | --- | --- |
| `--transport` | Nie | Transport MCP: `stdio`, `streamable-http`, lub `sse`. Domyślnie `stdio`. |

## migrate-links

Ponownie przetwórz przetłumaczone pliki Markdown i zaktualizuj linki w notebookach, aby wskazywały na przetłumaczone notebooki, jeśli są dostępne.

```bash
migrate-links -l "ko ja"
```

### Typowe przykłady

Podgląd aktualizacji linków:

```bash
migrate-links -l "ko" --dry-run
```

Przetwórz wszystkie obsługiwane języki bez potwierdzenia:

```bash
migrate-links -l "all" -y
```

Przepisuj linki tylko wtedy, gdy istnieją przetłumaczone notebooki:

```bash
migrate-links -l "ko" --no-fallback-to-original
```

### Opcje

| Opcja | Wymagane | Opis |
| --- | --- | --- |
| `-l`, `--language-codes` | Tak | Rozdzielone spacjami kody języków lub `"all"`. |
| `-r`, `--root-dir`, `--source` | Nie | Katalog źródłowy. Domyślnie bieżący katalog. |
| `--translations-dir`, `--output` | Nie | Katalog wyjściowy tłumaczeń. Domyślnie `translations` w katalogu źródłowym. |
| `--include` | Nie | Uwzględnij ścieżki źródłowe pasujące do tego wzorca glob. Powtórz dla wielu wzorców. |
| `--exclude` | Nie | Wyklucz ścieżki źródłowe pasujące do tego wzorca glob. Powtórz dla wielu wzorców. |
| `--image-dir` | Nie | Katalog przetłumaczonych obrazów względem katalogu głównego. Domyślnie `translated_images`. |
| `--dry-run` | Nie | Pokaż pliki, które uległyby zmianie, bez zapisywania aktualizacji. |
| `--fallback-to-original`, `--no-fallback-to-original` | Nie | Używaj oryginalnych linków do notebooków, gdy brakuje przetłumaczonych notebooków. Domyślnie włączone. |
| `-d`, `--debug` | Nie | Włącz rejestrowanie debugowania. |
| `-s`, `--save-logs` | Nie | Zapisuj dzienniki na poziomie DEBUG w `<root-dir>/logs/`. |
| `-y`, `--yes`, `--non-interactive` | Nie | Automatycznie potwierdzaj monity podczas przetwarzania wszystkich języków. |

## Schematy przeznaczone do odczytu maszynowego

Wszystkie nazwy schematów są wersjonowane. W ramach
wersji mogą pojawić się dodatkowe pola; odbiorcy powinni ignorować nierozpoznane pola.

- `co-op.translation.plan.v1` zawiera `source`, `output`, `include`,
  `exclude`, `languages`, `new_files`, `outdated_files`, `current_files`,
  `estimated_words`, `estimated_tokens`, oraz `api_required`. Każdy element pliku
  zawiera `file` oraz `language`. Plany API dla wielu katalogów głównych obejmują poszczególne plany w
  `plans`.
- `co-op.translation.event.v1` to jeden obiekt JSON na każdą linię NDJSON. Każde zdarzenie
  zawiera `schema`, `type`, `run_id`, oraz `timestamp`. W zależności od `type`, może
  zawierać `file`, `language`, `block`, `attempt`, postęp etapu, szacunkową liczbę tokenów
  i słów lub końcowe wartości `translated` oraz `failed` liczby. Zdarzenia nigdy nie
  zawierają danych logowania, sekretów dostawcy, promptów ani treści przetłumaczonych
  dokumentów.
- `co-op.translation.verification.v1` zawiera rozpoznany katalog główny, pliki źródłowe,
  języki, stan, liczbę problemów, wartości logiczne weryfikacji i opisy problemów.
  Wartości logiczne weryfikacji obejmują aktualność źródła, strukturę Markdown,
  heurystyki kompletności, chronione literały i linki.

## Kody zakończenia

Polecenia przeznaczone do automatyzacji używają następujących kodów zakończenia procesu:

| Kod | Znaczenie |
| ---: | --- |
| `0` | Powodzenie. |
| `1` | Wyniki walidacji, w tym niepowodzenie raportu weryfikacji. |
| `2` | Częściowe niepowodzenie tłumaczenia po zakończeniu przetwarzania innych plików. |
| `3` | Nieprawidłowa konfiguracja lub ścieżki albo brak wymaganej konfiguracji dostawcy. |
| `4` | Krytyczne niepowodzenie wykonania. |

Pomyślnie przetworzone, niezmienione pliki są pomijane na podstawie skrótów źródłowych, więc
przerwane działanie można wznowić dla poszczególnych plików. Nieudane pliki są ponownie przetwarzane podczas
następnego uruchomienia. Obecnie nie jest dostępny zapisany stan wznowienia na poziomie bloków.

Tłumaczenie Markdown chroni ogrodzone i wcięte bloki kodu oraz kod w wierszu przed
wywołaniami modelu. Chroni również adresy(URL-i) , cele fragmentów GitHub, składnię Markdown
oraz cele linków i obrazów, a także `href`/`src` atrybuty HTML. Czytelne dla człowieka
etykiety i tekst pozostają dostępne do tłumaczenia. Nazwy zmiennych środowiskowych
umieszczaj w znacznikach kodu lub
dodaj jawne reguły zachowywania za pomocą `--context-file`.

## Środowisko

Gdy polecenie wymaga danych logowania dostawcy, skonfiguruj jeden z poniższych zestawów ustawień dostawcy. `translate --dry-run` i `co-op-review` nie wymagają danych logowania dostawcy:

```bash
# Azure OpenAI
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# Or OpenAI
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"

# Or Anthropic
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

Domyślnie obrazy są przetwarzane przez [GPT-6.1 Terra on Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Aby zamiast tego użyć osobnego OCR, skonfiguruj usługę Document Intelligence Read w następujący sposób.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

## Układ danych wyjściowych

Tłumaczenia tekstu są zapisywane w:

```text
translations/<language-code>/<original-path>
```

Przetłumaczone obrazy są zapisywane w:

```text
translated_images/<language-code>/<original-path>
```

Na przykład przetłumaczenie `README.md` i `docs/setup.md` na koreański daje:

```text
translations/ko/README.md
translations/ko/docs/setup.md
```

## Przykłady poleceń CLI do skopiowania i wklejenia

Przetłumacz pliki Markdown na trzy języki:

```bash
translate -l "ko ja fr" -md
```

Przetłumacz tylko notebooki:

```bash
translate -l "zh-CN" -nb
```

Przetłumacz tylko obrazy:

```bash
translate -l "pt-BR" -img
```

Wyświetl podgląd tłumaczenia Markdown bez zapisywania plików:

```bash
translate -l "de es" -md --dry-run
```

Napraw tłumaczenia Markdown o niskim poziomie pewności:

```bash
evaluate -l "ko" -c 0.8
translate -l "ko" --fix -c 0.8 -md
```

Uruchom tłumaczenie Markdown w trybie odpowiednim dla CI:

```bash
translate -l "ko ja" -md -y -s
```

Przejrzyj przetłumaczone dane wyjściowe:

```bash
co-op-review -l "ko ja"
```

Wyświetl podgląd migracji linków:

```bash
migrate-links -l "ko" --dry-run
```
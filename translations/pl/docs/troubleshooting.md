# Rozwiązywanie problemów

Użyj tej strony, gdy przebieg tłumaczenia nieoczekiwanie kończy się powodzeniem, kończy się błędem podczas konfiguracji lub generuje wynik wymagający weryfikacji.

## Zacznij tutaj

1. Najpierw uruchom ukierunkowane polecenie, na przykład `translate -l "ko" -md`.
2. Dodaj `-d` aby uzyskać dzienniki debugowania w konsoli.
3. Dodaj `-s` aby zapisywać dzienniki debugowania w `<root-dir>/logs/`.
4. Uruchom `co-op-review` po tłumaczeniu, aby sprawdzić aktualność, strukturę i lokalne linki.

```bash
translate -l "ko" -md -d -s
co-op-review -l "ko"
```

## Błędy konfiguracji

### Brak dostawcy modelu językowego

Błąd:

```text
No language model configuration found.
```

Naprawa:

- Skonfiguruj Azure OpenAI, OpenAI lub Anthropic.
- Sprawdź, czy zmienne są dostępne w środowisku, w którym uruchamiane jest polecenie.
- Do użytku lokalnego umieść je w `.env` w katalogu głównym projektu.

Zobacz [Konfiguracja](configuration.md).

### Ostrzeżenie o wycofaniu analizy obrazów

Ostrzeżenie oznacza, że tłumaczenie obrazów korzysta z Azure Vision Image Analysis 4.0. Firma Microsoft wycofa tę usługę 25 września 2028 r. Istniejące wywołania będą działać do momentu wycofania. [Wybierz zamiennik](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) w lokalnym środowisku i przepływach pracy CI.

### Brak danych uwierzytelniających dostawcy obrazów

- W przypadku Document Intelligence Read ustaw `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`, `AZURE_AI_SERVICE_API_KEY` i `AZURE_AI_SERVICE_ENDPOINT`.
- W przypadku domyślnego dostawcy GPT-6.1 Terra sprawdź dane uwierzytelniające i wdrożenie Azure OpenAI. Jeśli brakuje wdrożenia, sprawdź `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` w skonfigurowanym zasobie.
- Aby tłumaczyć tylko tekst, użyj `-md`, `-nb` lub obu.

### Nieprawidłowy klucz lub punkt końcowy

Objawy mogą obejmować `401`, zredagowane błędy uprawnień lub błędy dostępu do punktu końcowego.

Naprawa:

- Upewnij się, że klucz należy do tego samego zasobu Azure co punkt końcowy.
- Upewnij się, że zasób obsługuje wybranego dostawcę obrazów, gdy używasz `-img`.
- Upewnij się, że nazwa wdrożenia Azure OpenAI i wersja API są zgodne z wdrożeniem.
- Uruchom z dziennikami debugowania: `translate -l "ko" -md -d -s`.

## Nie przetłumaczono żadnych plików

Typowe przyczyny:

- Wybrane flagi nie pasują do plików.
- Istniejące przetłumaczone pliki są już obecne.
- Pliki źródłowe znajdują się w wykluczonych katalogach.
- Polecenie jest uruchamiane z niewłaściwego katalogu głównego projektu.

Kontrole:

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -nb --dry-run
translate -l "ko" -img --dry-run
```

Użyj `--root-dir` gdy polecenie jest uruchamiane poza katalogiem głównym projektu.

## Nieoczekiwane działanie linków

Przepisywanie linków zależy od wybranych typów treści:

- `-nb` uwzględnione: linki do notesów mogą prowadzić do przetłumaczonych notesów.
- `-nb` wykluczone: linki do notesów mogą nadal prowadzić do źródłowych notesów.
- `-img` uwzględnione: linki do obrazów mogą prowadzić do przetłumaczonych obrazów.
- `-img` wykluczone: linki do obrazów mogą nadal prowadzić do źródłowych obrazów.

Wykonaj pełne tłumaczenie treści, jeśli wszystkie wewnętrzne linki mają preferować przetłumaczone wyniki:

```bash
translate -l "ko" -md -nb -img
```

Uruchom przegląd linków po tłumaczeniu:

```bash
co-op-review -l "ko"
```

## Problemy z renderowaniem Markdown

Jeśli przetłumaczony Markdown jest renderowany nieprawidłowo:

- Sprawdź, czy frontmatter zaczyna się i kończy na `---`.
- Sprawdź, czy liczba znaczników bloków kodu jest zgodna w plikach źródłowym i przetłumaczonym.
- Uruchom `co-op-review` aby wykryć typowe problemy ze strukturą.
- Przetłumacz ponownie konkretny plik, jeśli wynik jest uszkodzony.

```bash
co-op-review -l "ko" --format github
```

## Akcja GitHub została uruchomiona, ale nie utworzono pull requesta

Jeśli `peter-evans/create-pull-request` informuje, że gałąź nie wyprzedza gałęzi bazowej, przepływ pracy nie znalazł żadnych plików do zatwierdzenia.

Prawdopodobne przyczyny:

- Przebieg tłumaczenia nie wprowadził żadnych zmian.
- `.gitignore` wyklucza `translations/`, `translated_images/`, lub przetłumaczone notesy.
- `add-paths` nie pasuje do wygenerowanych katalogów wyjściowych.
- Krok tłumaczenia zakończył się przedwcześnie.

Rozwiązania:

1. Upewnij się, że wygenerowane pliki istnieją w `translations/` lub `translated_images/`.
2. Upewnij się, że `.gitignore` nie ignoruje wygenerowanych wyników.
3. Użyj zgodnych `add-paths`:

   ```yaml
   with:
     add-paths: |
       translations/
       translated_images/
   ```

4. Tymczasowo dodaj flagi debugowania do polecenia tłumaczenia:

   ```bash
   translate -l "ko" -md -d -s
   ```

5. Upewnij się, że uprawnienia przepływu pracy obejmują:

   ```yaml
   permissions:
     contents: write
     pull-requests: write
   ```

## Jakość tłumaczenia

Tłumaczenia maszynowe mogą wymagać weryfikacji przez człowieka. Użyj `evaluate` tylko wtedy, gdy chcesz eksperymentalnej oceny jakości i przepływów pracy naprawy wyników o niskim poziomie pewności.

!!! Eksperymentalne
    `evaluate` może korzystać z kontroli opartych na regułach i LLM, a jego model oceniania i sposób obsługi metadanych mogą się zmieniać. Nie uwzględniaj go w obowiązkowych kontrolach CI, chyba że przepływ pracy jest przygotowany na zmiany.

W przypadku deterministycznych kontroli CI użyj `co-op-review` zamiast tego.
# Przewodnik dla opiekunów

Ta strona podsumowuje, jak współpracują ze sobą API, CLI i witryna z dokumentacją.

## Granica publicznego API

Stabilne API Pythona jest eksportowane z:

```python
co_op_translator.api
```

Publiczne API obejmuje funkcje pomocnicze do tłumaczenia treści, przepisywania ścieżek, orkiestracji projektu i przeglądu:

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

`TranslationStateProvider` stanowi granicę trwałości danych dla integracji hostowanych.
Musi przechowywać wygenerowane propozycje oddzielnie od zaakceptowanych wersji bazowych, aby
niepołączone tłumaczenie nie mogło stać się źródłem prawdy.

Dodając nowe publiczne API, zaktualizuj:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- odpowiednie testy API w `tests/co_op_translator/`, na przykład `test_api.py` lub `test_review_api.py`

Unikaj dokumentowania modułów niższego poziomu `core` jako stabilnego API, chyba że projekt zamierza bezpośrednio je wspierać.

## Punkty wejścia CLI

Pakiet definiuje następujące skrypty Poetry:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` wybiera działanie na podstawie nazwy skryptu:

- `translate` wywołuje `co_op_translator.cli.translate.translate_command`
- `evaluate` wywołuje `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` wywołuje `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` wywołuje `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` pomija `__main__.py` i wywołuje `co_op_translator.mcp.server:main` bezpośrednio.

Dodając lub zmieniając opcje CLI, zaktualizuj:

- odpowiednie `src/co_op_translator/cli/*.py` polecenie
- `docs/cli.md`
- testy związane z CLI, jeśli zmieni się działanie

## Serwer MCP

Serwer MCP jest zaimplementowany w:

```python
co_op_translator.mcp.server
```

Serwer celowo opakowuje publiczne API Pythona zamiast wywoływać moduły niższego poziomu `core` Zachowaj tę granicę, aby klienci MCP, użytkownicy Pythona i CLI działali w ten sam sposób.

Dodając lub zmieniając narzędzia MCP, zaktualizuj:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` jeśli zmieni się powierzchnia publicznego API

Repozytoryjne narzędzia do tłumaczenia mogą być wywoływane przez modele za pośrednictwem MCP i mogą zapisywać wiele plików. Zachowaj `dry_run=True` jako ustawienie domyślne i wymagaj `confirm_write=True` przed tłumaczeniem projektu w trybie innym niż dry-run.

## Przebieg tłumaczenia

Ogólny przebieg tłumaczenia projektu wygląda następująco:

1. Przeanalizuj argumenty CLI lub parametry API.
2. Sprawdź konfigurację LLM za pomocą `LLMConfig`.
3. Sprawdź skonfigurowanego dostawcę obrazów, jeśli wybrano tłumaczenie obrazów.
4. Znormalizuj kody języków.
5. Wykryj aliasy starszych folderów językowych.
6. Oszacuj zakres tłumaczenia.
7. Zaktualizuj sekcje językowe/i kursowe w pliku README, jeśli ma to zastosowanie.
8. Przekaż tłumaczenie projektu do `ProjectTranslator`.
9. `ProjectTranslator` przekazuje przetwarzanie plików do `TranslationManager`.

`TranslationManager` składa się z wyspecjalizowanych mikserów typów plików:

- `ProjectMarkdownTranslationMixin` obsługuje odczyt plików Markdown, tłumaczenie treści, przepisywanie ścieżek, metadane, zastrzeżenia i zapisywanie.
- `ProjectNotebookTranslationMixin` obsługuje odczyt notatników, tłumaczenie komórek Markdown, przepisywanie ścieżek, metadane, zastrzeżenia i zapisywanie.
- `ProjectImageTranslationMixin` obsługuje wyszukiwanie obrazów, ekstrakcję tekstu/i tłumaczenie, zapisywanie przetworzonych obrazów oraz metadane.

Niskopoziomowe API treści pomijają przebieg projektu:

1. `translate_markdown_content` oraz `translate_notebook_content` tłumaczą wyłącznie treść przechowywaną w pamięci.
2. `translate_image_content` tłumaczy tekst na pojedynczym obrazie i zwraca obiekt przetworzonego obrazu.
3. `rewrite_markdown_paths` oraz `rewrite_notebook_paths` to jawne funkcje pomocnicze do przetwarzania końcowego. Nie wykonują tłumaczenia ani nie zapisują danych projektu.

## Przebieg przeglądu

Deterministyczny przebieg przeglądu wygląda następująco:

1. Przeanalizuj argumenty CLI lub parametry API.
2. Znormalizuj żądane kody języków.
3. Utwórz co najmniej jeden cel przeglądu na podstawie `root_dir`, `root_dirs`lub `groups`.
4. Opcjonalnie ogranicz pliki źródłowe za pomocą `--changed-from`.
5. Przeprowadź deterministyczne kontrole struktury, aktualności tłumaczenia, poprawności Markdown oraz lokalnych ścieżek do linków i/obrazów.
6. Wyświetl wynik w postaci tekstu lub Markdown w stylu GitHub.
7. Zakończ niepowodzeniem, jeśli zostaną wykryte błędy przeglądu.

Przebieg przeglądu nie wymaga kluczy API i pozostaje dostępny do lokalnych kontroli lub użycia w CI u odbiorców, którzy zdecydują się na tę opcję. To repozytorium nie uruchamia `co-op-review` automatycznie przy każdym pull requeście.

## Aktualizowanie przypiętych zależności

Po zmianie zależności w `pyproject.toml`, uruchom `poetry lock` i wygeneruj ponownie oba eksporty za pomocą `poetry-plugin-export`. Zachowaj skróty SHA-256.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

Zachowaj `az-ai-healthcheck[vision]` oraz `pyjwt[crypto]` w `requirements.txt` jeśli eksporter pominie dodatkowe nazwy. Uruchom `python -m pytest tests/test_dependency_manifests.py` , aby porównać wersje, skróty i dodatki z plikiem blokady.

Środowiska kompilacji, dokumentacji i bootstrapu Poetry mają osobne pliki `requirements-*.in` . Aby odświeżyć jedno z nich, uruchom polecenie z odpowiedniego nagłówka `.txt` za pomocą `--upgrade`. Zadanie fuzzowania używa koła Linux x86-64 dla Pythona 3.12 w `requirements-fuzz.txt`.

## Witryna z dokumentacją

Konfiguracja witryny z dokumentacją znajduje się w:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

Katalog `docs/` jest kanonicznym źródłem dokumentacji. Nie dodawaj nowych przewodników dla użytkowników końcowych poza tym katalogiem, chyba że projekt celowo wprowadza kolejną opublikowaną powierzchnię dokumentacji.

Kompilacja lokalna:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

Lokalny podgląd:

```bash
python -m mkdocs serve
```

Wygenerowana witryna jest zapisywana w `site/`, który jest ignorowany przez git.

## Przepływ pracy GitHub Pages

`.github/workflows/docs.yml` kompiluje witrynę przy pull requestach i wdraża ją po wypchnięciu zmian do `main`.

Przepływ pracy instaluje:

```bash
pip install --require-hashes -r requirements-docs.txt
```

Przepływ pracy dokumentacji instaluje wyłącznie zestaw narzędzi do dokumentacji. `mkdocs.yml` wskazuje `mkdocstrings` na `src/` , dzięki czemu strony publicznego API można wygenerować z drzewa źródłowego bez instalowania pełnego zestawu zależności środowiska wykonawczego. Jeśli przyszła dokumentacja API będzie wymagać importowania opcjonalnych dostawców środowiska wykonawczego podczas kompilacji, zaktualizuj jednocześnie `.github/workflows/docs.yml` i ten przewodnik.

## Wymagania dotyczące jakości dokumentacji

Przed scaleniem zmian w dokumentacji uruchom:

```bash
python -m mkdocs build --strict
git diff --check
```

Używaj kompilacji w trybie ścisłym, aby błędne linki, nieprawidłowe wpisy nawigacyjne i problemy z renderowaniem API były wykrywane na wczesnym etapie.
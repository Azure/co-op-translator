# API języka Python

Stabilne publiczne API języka Python jest eksportowane z `co_op_translator.api`. Większość integracji korzysta z jednego z tych przepływów pracy:

| Scenariusz | Kiedy użyć | Główne interfejsy API |
| --- | --- | --- |
| Tłumaczenie pojedynczych plików lub dokumentów | Aplikacja odczytuje treść źródłową, wywołuje Co-op Translator w celu przetłumaczenia i decyduje, gdzie zapisać wynik. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Przygotowanie treści do tłumaczenia przez agenta hosta | Host MCP lub model aplikacji przetłumaczy fragmenty, a Co-op Translator zajmie się ich podziałem i ponownym złożeniem. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Tłumaczenie całego repozytorium | Chcesz, aby API języka Python działało tak jak CLI i obsługiwało wykrywanie plików, ścieżki wyjściowe, metadane, czyszczenie oraz zapisywanie. | `run_translation` |

Większość modułów niższego poziomu w `core`, `config`, `review`oraz `utils` to szczegóły implementacyjne wykorzystywane przez te punkty wejścia API.

Klienci MCP korzystają z tego samego publicznego API za pośrednictwem [serwera MCP](mcp.md). Skorzystaj z tej strony, gdy bezpośrednio wywołujesz funkcje z poziomu Pythona, a z przewodnika MCP, gdy udostępniasz Co-op Translator agentowi lub edytorowi. Jeśli zastanawiasz się nad wyborem między CLI, API języka Python i MCP, zacznij od strony [Wybór przepływu pracy](workflows.md).

## Pierwsze kroki z API

Zacznij tutaj, jeśli wywołujesz Co-op Translator z kodu w Pythonie:

1. Skonfiguruj dostawcę LLM zgodnie z instrukcjami w sekcji [Konfiguracja](configuration.md), chyba że chcesz jedynie przygotować fragmenty Markdown lub notatnika do tłumaczenia przez agenta hosta.
2. Zdecyduj, czy Twoja aplikacja obsługuje operacje wejścia/wyjścia na plikach.
3. Korzystaj z interfejsów API treści, gdy aplikacja odczytuje i zapisuje pojedyncze pliki.
4. Użyj `run_translation` , gdy Co-op Translator ma przetworzyć repozytorium tak jak CLI.
5. Użyj `run_review` po tłumaczeniu, jeśli potrzebujesz deterministycznych kontroli w automatyzacji.

| Cel | API, od którego zacząć |
| --- | --- |
| Przetłumaczenie pojedynczego ciągu Markdown lub pliku | `translate_markdown_content` |
| Przetłumaczenie zawartości pojedynczego notatnika | `translate_notebook_content` |
| Przetłumaczenie pojedynczego obrazu | `translate_image_content` |
| Zlecenie agentowi hosta tłumaczenia fragmentów Markdown lub notatnika | `start_markdown_agent_translation` lub `start_notebook_agent_translation` |
| Przepisanie przetłumaczonych łączy po wybraniu ścieżki wyjściowej | `rewrite_markdown_paths` lub `rewrite_notebook_paths` |
| Przetłumaczenie całego repozytorium | `run_translation` |
| Weryfikacja przetłumaczonego wyniku | `run_review` |

## Scenariusz 1: tłumaczenie pojedynczych plików lub dokumentów

Skorzystaj z tego przepływu pracy, gdy masz już plik, bufor edytora, zawartość notatnika, żądanie MCP lub dane wejściowe niestandardowego potoku. Twój kod odpowiada za operacje wejścia/wyjścia na plikach:

1. Odczytaj zawartość źródłową.
2. Wywołaj API tłumaczenia treści.
3. Opcjonalnie wywołaj API przepisywania ścieżek, jeśli przetłumaczona treść zostanie zapisana w folderze tłumaczeń projektu.
4. Zapisz lub zwróć wynik z poziomu aplikacji.

Interfejsy API tłumaczenia treści nie wykrywają plików projektu, nie zapisują metadanych, nie dodają zastrzeżeń ani automatycznie nie przepisują łączy.

### Plik Markdown

```python
import asyncio
from pathlib import Path

from co_op_translator.api import (
    rewrite_markdown_paths,
    translate_markdown_content,
)


async def main() -> None:
    source_path = Path("docs/guide.md")
    target_path = Path("translations/ko/docs/guide.md")

    translated = await translate_markdown_content(
        source_path.read_text(encoding="utf-8"),
        "ko",
        {"source_path": source_path},
    )

    rewritten = rewrite_markdown_paths(
        translated,
        source_path=source_path,
        target_path=target_path,
        policy={
            "language_code": "ko",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["markdown", "images"],
        },
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

Jeśli przetłumaczony plik Markdown nie będzie znajdować się w układzie projektu Co-op Translator, pomiń `rewrite_markdown_paths` i zapisz bezpośrednio przetłumaczony ciąg.

### Plik notatnika

```python
import asyncio
from pathlib import Path

from co_op_translator.api import (
    rewrite_notebook_paths,
    translate_notebook_content,
)


async def main() -> None:
    source_path = Path("docs/tutorial.ipynb")
    target_path = Path("translations/ja/docs/tutorial.ipynb")

    translated_json = await translate_notebook_content(
        source_path.read_text(encoding="utf-8"),
        "ja",
        {"source_path": source_path},
    )

    rewritten_json = rewrite_notebook_paths(
        translated_json,
        source_path=source_path,
        target_path=target_path,
        policy={
            "language_code": "ja",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["notebook", "images"],
        },
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten_json, encoding="utf-8")


asyncio.run(main())
```

`translate_notebook_content` tłumaczy komórki Markdown i zachowuje komórki innego typu. Przepisywanie ścieżek dotyczy wyłącznie komórek Markdown.

### Plik obrazu

```python
from pathlib import Path

from co_op_translator.api import translate_image_content

source_path = Path("docs/images/hero.png")
target_path = Path("translated_images/fr/hero.png")

translated_image = translate_image_content(
    source_path,
    "fr",
    {
        "root_dir": ".",
        "fast_mode": False,
    },
)

target_path.parent.mkdir(parents=True, exist_ok=True)
translated_image.save(target_path)
```

`translate_image_content` odczytuje obraz źródłowy i zwraca wyrenderowany `PIL.Image.Image`. Nie zapisuje metadanych przetłumaczonego obrazu.

## Scenariusz 2: tłumaczenie całego repozytorium

Skorzystaj z tego przepływu pracy, gdy chcesz, aby API języka Python działało tak jak `translate` CLI. `run_translation` Wykrywa obsługiwane pliki, tłumaczy wybrane typy treści, przepisuje ścieżki, zapisuje pliki wyjściowe, aktualizuje metadane i wykonuje zadania związane z utrzymaniem tłumaczeń, takie jak czyszczenie.

`run_translation` jest zalecanym punktem wejścia do orkiestracji projektu. `translate_project` jest eksportowane jako alias zgodności zapewniający takie samo działanie.

Przetłumacz pliki Markdown w bieżącym repozytorium na koreański i japoński:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

Przetłumacz wyłącznie notatniki z określonego katalogu głównego projektu:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

Wyświetl podgląd zakresu tłumaczenia bez zapisywania plików:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

Ustaw jawnie źródło, lokalizację wyjściową, wykrywanie plików i kontekst dla przebiegu agenta:

```python
run_translation(
    language_codes="ko ja",
    source="docs",
    output="docs/i18n",
    include=["guides/**/*.md"],
    exclude=["archive/**"],
    markdown=True,
    context_file="translation-context.md",
    dry_run=True,
    plan_json_path="artifacts/translation-plan.json",
)
```

`source` oraz `output` to aliasy dla `root_dir` i `translations_dir`.
Wspólny mechanizm rozwiązywania ścieżek automatycznie wyklucza katalog wyjściowy zagnieżdżony
w katalogu źródłowym. Ciąg kontekstu lub plik kontekstu zakodowany w UTF-8 jest wstawiany po
obowiązkowych regułach zachowywania składni, a przed zawartością źródłową.

Tłumacz pliki tekstowe równolegle w ramach każdego etapu tłumaczenia:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` musi być dodatnią liczbą całkowitą; wartość domyślna to `1`. Ogranicza liczbę aktywnych zadań
plik–język/, w tym tłumaczeń nieaktualnych oraz języków obejmujących wyłącznie plik README.
Obrazy zachowują dotychczasową współbieżność, a katalogi główne i grupy nadal są przetwarzane
sekwencyjnie. Wybierz limit odpowiedni do limitów swojego dostawcy; nie jest to ogranicznik
liczby żądań na minutę. Wyniki pozostają powiązane z wejściową parą
plik–język/nawet wtedy, gdy zadania kończą się w innej kolejności.

Rejestruj ustrukturyzowane zdarzenia postępu na potrzeby integracji:

```python
from co_op_translator.api import TranslationEvent, run_translation


def on_event(event: TranslationEvent) -> None:
    payload = event.to_dict()
    # Store payload in your job-event table or stream it to your UI.


run_translation(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    progress_callback=on_event,
)
```

Zdarzenia korzystają z wersjonowanego schematu `co-op.translation.event.v1`. Integracje powinny
opierać się na stabilnych polach, takich jak `type` i `stage_key`, a nie na przeznaczonym dla użytkownika
tekście konsoli ani `stage_label`. Każde zdarzenie zawiera `schema`, `type`,
`run_id`oraz `timestamp`; pola zależne od typu obejmują plik i język,
blok ponawiania próby i numer próby, postęp etapu, szacunki oraz końcową liczbę przetłumaczonych i
nieudanych elementów. Zdarzenia nie zawierają danych uwierzytelniających dostawcy, poleceń ani
treści przetłumaczonych dokumentów.

Gdy ustawiono `plan_json_path` , plan korzysta z
`co-op.translation.plan.v1`. Zawiera rozwiązane ścieżki, wzorce uwzględniania i wykluczania,
języki, nowe/i nieaktualne/bieżące pary plik–język, szacunki oraz informację
o tym, czy wymagany jest dostęp do dostawcy. Plan obejmujący wiele katalogów głównych zawiera `plans`
tablicę rekordów dla poszczególnych katalogów głównych.

Przetłumacz wiele katalogów głównych z treścią w jednym wywołaniu:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

Zapisuj tłumaczenia w jawnie określonych grupach wyjściowych:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ja",
    markdown=True,
    groups=[
        ("./course-a", "./localized/course-a"),
        ("./course-b", "./localized/course-b"),
    ],
)
```

Użyj symbolu zastępczego dla każdego języka, gdy ma on zawierać zagnieżdżony podkatalog:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    groups=[
        ("./course", "./translations/<lang>/course"),
    ],
)
```

Jeśli nie ustawiono żadnego z `markdown`, `notebook`, ani `images` , API tłumaczy wszystkie obsługiwane typy: Markdown, notatniki i obrazy.

<a id="configure-markdown-recovery-models"></a>

**Konfigurowanie modeli odzyskiwania dla Markdown**

Przekaż nazwy wdrożeń z pierwszego skonfigurowanego zasobu Azure OpenAI, aby wybrać
model podstawowy i model odzyskiwania dla przebiegu tłumaczenia w Pythonie.

```python
from co_op_translator.api import MarkdownModelOptions, run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    markdown_models=MarkdownModelOptions(
        primary_deployment="markdown-primary",
        recovery_deployment="markdown-recovery",
        max_recovery_calls=20,
    ),
)
```

Gdy wdrożenie modelu podstawowego dwukrotnie nie przejdzie kontroli wyniku fragmentu, Co-op
Translator jednokrotnie użyje dla tego fragmentu wdrożenia modelu odzyskiwania. Jeśli translator
zweryfikował początek fragmentu, wyśle tylko brakującą część. Limit
dotyczy wszystkich plików i grup w tym przebiegu. Jeśli zażądano wielu języków,
limit zostanie równo podzielony, a ewentualne dodatkowe wywołania zostaną przydzielone
zgodnie z kolejnością żądań. Jeśli liczba języków przekracza limit, każdy język
może skorzystać z jednego wywołania, o ile w przebiegu pozostał dostępny limit.

Gdy walidacja położenia łączy lub kodu zakończy się niepowodzeniem, ponowna próba tłumaczy edytowalne
fragmenty tekstu, składa je ponownie w oryginalnym dokumencie Markdown i waliduje
wynik. Przy jawnym kierowaniu modeli Markdown walidacja zachowuje oryginalną
kolejność chronionych znaczników łączy i kodu w każdym wierszu oraz odrzuca nowy
kod Markdown umieszczony poza tymi znacznikami.

### Zachowywanie zaakceptowanych zmian wprowadzonych przez ludzi za pomocą dostawcy stanu tłumaczenia

Domyślnie Co-op Translator wznawia pracę na poziomie plików. Pomija ukończone pliki z
pasującymi skrótami źródła, a nieudane pliki ponownie przetwarza przy następnym
uruchomieniu. Gdy źródłowy plik Markdown jest nieaktualny, cały przetłumaczony plik jest generowany od nowa.
Trwałe wznawianie pracy na poziomie bloków nie jest obecnie dostępne. Integracje hostowane
mogą opcjonalnie przekazać `TranslationStateProvider` w celu zachowania zmian wprowadzonych przez ludzi
w blokach źródłowych, które nie uległy zmianie.

Dostawca udostępnia ostatnią zaakceptowaną parę źródło–/cel i rejestruje każdego nowego
kandydata. Odpowiedzialność za akceptację spoczywa na integracji — na przykład
po scaleniu żądania ściągnięcia tłumaczenia:

```python
from pathlib import Path

from co_op_translator.api import (
    TranslationBaseline,
    TranslationUpdate,
    run_translation,
)


class DatabaseTranslationState:
    def load_baseline(
        self,
        *,
        source_path: Path,
        translation_path: Path,
        language_code: str,
    ) -> TranslationBaseline | None:
        row = load_accepted_translation(
            source_path=source_path,
            translation_path=translation_path,
            language_code=language_code,
        )
        if row is None:
            return None
        return TranslationBaseline(
            source_text=row.source_text,
            target_text=row.target_text,
            revision=row.accepted_revision,
        )

    def record_candidate(
        self,
        *,
        source_path: Path,
        translation_path: Path,
        language_code: str,
        source_text: str,
        target_text: str,
        update: TranslationUpdate,
    ) -> None:
        save_translation_candidate(
            source_path=source_path,
            translation_path=translation_path,
            language_code=language_code,
            source_text=source_text,
            target_text=target_text,
            mode=update.mode,
            fallback_reason=update.fallback_reason,
        )


run_translation(
    language_codes="ko",
    root_dir="./course",
    markdown=True,
    translation_state_provider=DatabaseTranslationState(),
)
```

W przypadku plików Markdown z prawidłową zaakceptowaną wersją bazową Co-op Translator dopasowuje
bloki Markdown najwyższego poziomu. Niezmienione bloki źródłowe ponownie wykorzystują bieżące przetłumaczone
bloki, łącznie ze zmianami wprowadzonymi przez ludzi; zmienione lub dodane bloki źródłowe są wysyłane
do tłumaczenia; usunięte bloki źródłowe są usuwane. Jeśli dopasowanie jest niejednoznaczne,
zmieniła się struktura tekstu docelowego, tłumaczenie bloku jest nieprawidłowe lub brak
wersji bazowej, Co-op Translator bezpiecznie przechodzi z powrotem do dotychczasowej ścieżki
tłumaczenia całego pliku.

To API przechowuje stan tłumaczenia dokumentu, a nie międzydokumentową pamięć
tłumaczeń zwrotów lub segmentów. Obecnie dotyczy tłumaczenia projektów Markdown.
Działanie w przypadku notatników i obrazów pozostaje bez zmian. Przekazanie `update=True`
nadal powoduje ponowne wygenerowanie całego pliku.

Jeśli nie można przetłumaczyć co najmniej jednego pliku, `run_translation` zgłasza wyjątek
`PartialTranslationError` po zakończeniu przepływu pracy projektu, zamiast
zgłaszać pomyślne wykonanie mimo brakujących danych wyjściowych. Pola `translated`, `failed`,
i `errors` opisują częściowy wynik. Integracje powinny zachować
poprzedni zaakceptowany stan tłumaczenia dla nieudanych plików.

## Weryfikacja przetłumaczonego wyniku

`run_review` uruchamia deterministyczne kontrole tłumaczenia bez poświadczeń LLM ani Vision.

!!! uwaga „Beta”
    `run_review` to dostępne w wersji beta deterministyczne API weryfikacji. Nie wywołuje dostawców modeli ani nie zapisuje plików, ale schematy kontroli i zgłoszeń mogą ulec zmianie.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

Po przetłumaczeniu wyłącznie pliku README użyj tego samego zakresu do weryfikacji:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` weryfikuje wyłącznie `README.md` w każdym skonfigurowanym katalogu źródłowym,
w tym niestandardowe pliki `groups` i katalogi wyjściowe. Inne dokumenty i zagnieżdżone pliki
README są wykluczone. Brak źródłowego pliku README powoduje zgłoszenie wyjątku `ValueError`; nieudane
kontrole tłumaczenia powodują zgłoszenie wyjątku `RuntimeError`.

Weryfikuj tylko pliki zmienione względem bazowej referencji i wyświetl wynik w formacie GitHub Flavored Markdown:

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    changed_from="origin/main",
    output_format="github",
)
```

## Przykłady API do skopiowania i wklejenia

Przetłumacz treść Markdown bez zapisywania plików:

```python
import asyncio

from co_op_translator.api import translate_markdown_content


async def main() -> None:
    translated = await translate_markdown_content(
        "# Hello\n\nWelcome to the course.",
        "ko",
    )
    print(translated)


asyncio.run(main())
```

Tłumaczenie Markdown chroni przed wysłaniem tekstu do modelu bloki kodu w potrójnych cudzysłowach, kod z wcięciami i kod w tekście, adresy HTTP(S) ,
fragmenty URL GitHub, miejsca docelowe łączy i obrazów w Markdown oraz atrybuty HTML. Widoczne etykiety łączy, tekst HTML i otaczająca je treść pozostają możliwe do przetłumaczenia. Umieszczaj nazwy zmiennych środowiskowych, polecenia powłoki, ścieżki plików i identyfikatory programistyczne w fragmentach kodu
`href`/`src` lub podaj jawne wskazówki dotyczące zachowywania treści za pomocą
albo
Przetłumacz i przepisz łącza Markdown:
Przetłumacz repozytorium z poziomu Pythona: `context` Przetłumacz wiele katalogów głównych:
`context_file`.

Zachowaj terminy ze słownika:

```python
import asyncio

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


async def main() -> None:
    translated = await translate_markdown_content(
        "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
        "ko",
        {"source_path": "docs/guide.md"},
    )
    rewritten = rewrite_markdown_paths(
        translated,
        source_path="docs/guide.md",
        target_path="translations/ko/docs/guide.md",
        policy={
            "language_code": "ko",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["markdown", "images"],
        },
    )
    print(rewritten)


asyncio.run(main())
```

Publiczne punkty wejścia

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

.api.

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=[
        "./docs",
        "./labs",
    ],
)
```

.api.

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    markdown=True,
    glossaries=[
        "Co-op Translator",
        "Azure AI Foundry",
        "GitHub Actions",
    ],
)
```

## .api.

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    finish_markdown_agent_translation,
    finish_notebook_agent_translation,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    start_markdown_agent_translation,
    start_notebook_agent_translation,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

::: co_op_translator.api.translate_markdown_content

::: co_op_translator.api.translate_notebook_content

::: co_op_translator.api.translate_image_content

::: co_op_translator.api.start_markdown_agent_translation

::: co_op_translator.api.finish_markdown_agent_translation

::: co_op_translator.api.start_notebook_agent_translation

::: co_op_translator.api.finish_notebook_agent_translation

::: co_op_translator.api.rewrite_markdown_paths

::: co_op_translator.api.rewrite_notebook_paths

::: co_op_translator.api.MarkdownTranslationOptions

::: co_op_translator.api.NotebookTranslationOptions

::: co_op_translator.api.ImageTranslationOptions

::: co_op_translator.api.TranslationBaseline

::: co_op_translator.api.TranslationStateProvider

::: co_op_translator.api.TranslationUpdate

::: co_op_translator.api.run_translation

::: co_op_translator.api.translate_project

::: co_op_translator.api.run_review

## Interfejsy API tłumaczenia treści

Interfejsy API tłumaczenia treści są przeznaczone dla integracji, które mają już treść w pamięci, na przykład rozszerzenia edytora, narzędzia MCP, procesora notatników lub niestandardowego potoku.

| Funkcja | Dane wejściowe | Dane wyjściowe | Plikowe wejście/wyjście | Uwagi |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | Nie | Asynchroniczne. Tłumaczy wyłącznie treść Markdown. Nie przepisuje łączy, nie zapisuje metadanych ani nie dodaje zastrzeżeń. |
| `translate_notebook_content` | JSON notatnika `str` lub `dict` | JSON notatnika `str` | Nie | Asynchroniczne. Tłumaczy komórki Markdown i zachowuje komórki innego typu. Nie przepisuje łączy, nie zapisuje metadanych ani nie dodaje zastrzeżeń. |
| `translate_image_content` | Ścieżka obrazu | `PIL.Image.Image` | Odczytuje wyłącznie obraz źródłowy | Synchronicznie wyodrębnia i tłumaczy tekst z obrazu, a następnie zwraca wyrenderowany obraz. Nie zapisuje przetłumaczonych metadanych obrazu. |

`translate_markdown_content` oraz `translate_notebook_content` opcjonalny `source_path` za pośrednictwem ich opcji. Ścieżka jest przekazywana tłumaczowi jako kontekst; wywołujący nadal odpowiadają za wszelkie specyficzne dla projektu zmiany ścieżki po tłumaczeniu.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

Te same opcje można przekazać jako słowniki:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## Interfejsy API tłumaczenia wspomaganego przez agenta

Interfejsy API wspomagane przez agenta nie wywołują skonfigurowanego dostawcy LLM z poziomu Co-op Translator. Przygotowują fragmenty Markdown lub notatników do przetłumaczenia przez agenta hosta, a następnie odtwarzają końcową treść z przetłumaczonych fragmentów.

| Funkcja | Cel |
| --- | --- |
| `start_markdown_agent_translation` | Zwraca samodzielne zadanie Markdown zawierające fragmenty, instrukcje i stan odtwarzania. |
| `finish_markdown_agent_translation` | Odtwarza Markdown z zadania i fragmentów przetłumaczonych przez agenta hosta. |
| `start_notebook_agent_translation` | Zwraca zadanie dotyczące notatnika z fragmentami komórek Markdown do przetłumaczenia przez agenta hosta. |
| `finish_notebook_agent_translation` | Odtwarza JSON notatnika, zachowując komórki kodu, wyniki i metadane. |

Ten przepływ pracy jest przeznaczony głównie dla hostów MCP. Jeśli potrzebujesz tłumaczenia repozytorium produkcyjnego, w którym Co-op Translator zarządza wywołaniami dostawcy, użyj `translate_markdown_content`, `translate_notebook_content`lub `run_translation`.

## Interfejsy API przepisywania ścieżek

Interfejsy API przepisywania ścieżek nie wykonują tłumaczenia. Aktualizują łącza i ścieżki w frontmatter po ustaleniu przez wywołującego ścieżki źródłowej, ścieżki przetłumaczonego celu i układu projektu.

| Funkcja | Zakres | Uwagi |
| --- | --- | --- |
| `rewrite_markdown_paths` | Treść Markdown i frontmatter | Przepisuje łącza Markdown oraz obsługiwane pola ścieżek w frontmatter dla przetłumaczonego celu. |
| `rewrite_notebook_paths` | Komórki Markdown w JSON notatnika | Przepisuje ścieżki Markdown w każdej komórce Markdown i pozostawia komórki innego typu bez zmian. |

Argument `policy` może być słownikiem zawierającym następujące pola:

| Pole | Wymagane | Cel |
| --- | --- | --- |
| `language_code` | Tak | Kod języka docelowego, np. `"ko"` lub `"pt-BR"`. |
| `root_dir` | Nie | Główny katalog projektu. Domyślnie `"."`. |
| `translations_dir` | Nie | Katalog wyjściowy tłumaczeń tekstu. Domyślnie `translations` w `root_dir`. |
| `translated_images_dir` | Nie | Katalog wyjściowy tłumaczonych obrazów. Domyślnie `translated_images` w `root_dir`. |
| `translation_types` | Nie | Włączone typy tłumaczenia. Domyślnie Markdown, notatniki i obrazy. |
| `lang_subdir` | Nie | Opcjonalny podkatalog w każdym folderze języka. |

## Parametry tłumaczenia projektu

| Parametr | Typ | Domyślnie | Cel |
| --- | --- | --- | --- |
| `language_codes` | `str` | Wymagane | Rozdzielane spacjami kody języków docelowych, np. `"ko ja fr"`, lub `"all"`. Kody aliasów są normalizowane do kanonicznych wartości BCP 47. |
| `root_dir` | `str` | `"."` | Główny katalog projektu dla jednego tłumaczenia docelowego. Ignorowany, gdy podano `root_dirs` lub `groups` . |
| `source` | `str \| Path \| None` | `None` | Alias dla `root_dir` dla jednego tłumaczenia docelowego. |
| `update` | `bool` | `False` | Usuwa i ponownie tworzy istniejące tłumaczenia dla wybranych języków. |
| `images` | `bool` | `False` | Uwzględnia tłumaczenie obrazów przy użyciu [skonfigurowanego dostawcy](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Uwzględnia tłumaczenie Markdown. |
| `notebook` | `bool` | `False` | Uwzględnia tłumaczenie notatników Jupyter. |
| `debug` | `bool` | `False` | Włącza rejestrowanie debugowania. |
| `save_logs` | `bool` | `False` | Zapisuje pliki dziennika na poziomie DEBUG w głównym `logs/` katalogu. |
| `yes` | `bool` | `True` | Automatycznie potwierdza monity na potrzeby użycia programowego i CI. |
| `add_disclaimer` | `bool` | `False` | Dodaje zastrzeżenia dotyczące tłumaczenia maszynowego do przetłumaczonych plików Markdown i notatników. |
| `translations_dir` | `str \| None` | `None` | Niestandardowy katalog wyjściowy tłumaczeń tekstu. Ścieżki względne są rozwiązywane względem każdego katalogu głównego. |
| `output` | `str \| Path \| None` | `None` | Alias dla `translations_dir`. |
| `image_dir` | `str \| None` | `None` | Niestandardowy katalog wyjściowy tłumaczonych obrazów. Ścieżki względne są rozwiązywane względem każdego katalogu głównego. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Wiele katalogów głównych korzystających z tych samych ustawień wyjściowych. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Jawne `(root_dir, translations_dir)` pary. Mają pierwszeństwo przed `root_dirs`. |
| `repo_url` | `str \| None` | `None` | Adres URL repozytorium używany podczas renderowania wskazówek dotyczących tabeli języków README. |
| `glossaries` | `Iterable[str] \| None` | `None` | Terminy słownika, które należy zachować podczas tłumaczenia. Duplikaty i puste terminy są normalizowane. |
| `dry_run` | `bool` | `False` | Szacuje wolumen tłumaczeń i podgląda sposób migracji bez zapisywania plików. |
| `concurrency` | `int` | `1` | Maksymalna liczba równoczesnych tłumaczeń plików tekstowych/i językowych na każdym etapie. Musi być dodatnią liczbą całkowitą; nie zmienia współbieżności tłumaczenia obrazów. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Opcjonalne nazwy wdrożeń Azure i budżet obowiązujący podczas całego przebiegu na potrzeby odzyskiwania fragmentów Markdown. |
| `include` | `Iterable[str] \| None` | `None` | Uwzględnia ścieżki źródłowe pasujące do dowolnego podanego wzorca glob. |
| `exclude` | `Iterable[str] \| None` | `None` | Wyklucza ścieżki źródłowe pasujące do dowolnego podanego wzorca glob. Rozwiązane drzewo wyjściowe jest zawsze wykluczane, jeśli znajduje się wewnątrz katalogu źródłowego. |
| `context` | `str \| None` | `None` | Wskazówki dotyczące terminologii i stylu stosowane po obowiązkowych regułach składni. |
| `context_file` | `str \| Path \| None` | `None` | Plik UTF-8 zawierający kontekst tłumaczenia. Gdy `context` jest również ustawione, zawartość pliku jest dołączana po nim. |
| `progress_callback` | `Callable \| None` | `None` | Przyjmuje `co-op.translation.event.v1` obiekty. |
| `json_events_path` | `str \| Path \| None` | `None` | Zapisuje zdarzenia postępu w formacie NDJSON. Wyłączone podczas próbnego przebiegu. |
| `plan_json_path` | `str \| Path \| None` | `None` | Zapisuje `co-op.translation.plan.v1` plan, również podczas próbnego przebiegu. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | Opcjonalny adapter zapisu zaakceptowanej bazy i kandydatów na potrzeby przyrostowych aktualizacji Markdown. Jego pominięcie zachowuje dotychczasowe działanie obejmujące cały plik. |

## Parametry przeglądu

`run_review` celowo odzwierciedla `run_translation` sygnaturę tam, gdzie to możliwe, aby automatyzacja mogła przełączać się między przepływami pracy tłumaczenia i przeglądu przy minimalnym rozgałęzianiu.

| Parametr | Typ | Domyślnie | Cel |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | Foldery języków docelowych do przeglądu. Akceptowane są ciągi rozdzielane spacjami i iterowalne kolekcje. `"all"` przegląda każdy wykryty język tłumaczenia. |
| `root_dir` | `str` | `"."` | Główny katalog projektu dla jednego celu przeglądu. Ignorowany, gdy podano `root_dirs` lub `groups` . |
| `markdown` | `bool` | `False` | Uwzględnia źródłowe pliki Markdown i MDX. |
| `notebook` | `bool` | `False` | Uwzględnia źródłowe notatniki Jupyter. |
| `images` | `bool` | `False` | Zarezerwowane dla zgodności z opcjami tłumaczenia. Odwołania do obrazów w łączach są sprawdzane na podstawie plików Markdown. |
| `translations_dir` | `str \| None` | `None` | Niestandardowy katalog wyjściowy tłumaczeń tekstu. Ścieżki względne są rozwiązywane względem każdego katalogu głównego. |
| `include` | `Iterable[str] \| None` | `None` | Uwzględnia ścieżki źródłowe pasujące do dowolnego podanego wzorca glob. |
| `exclude` | `Iterable[str] \| None` | `None` | Wyklucza ścieżki źródłowe pasujące do dowolnego podanego wzorca glob. Zagnieżdżone drzewo wyjściowe jest wykluczane automatycznie. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Wiele katalogów głównych korzystających z tych samych ustawień wyjściowych. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Jawne `(root_dir, translations_dir)` pary. Mają pierwszeństwo przed `root_dirs`. |
| `changed_from` | `str \| None` | `None` | Referencja Git ograniczająca przegląd do zmienionych plików źródłowych. |
| `readme_only` | `bool` | `False` | Przegląda tylko `README.md` w każdym katalogu głównym źródła. Brak źródłowego pliku README powoduje zgłoszenie `ValueError`. |
| `output_format` | `str` | `"text"` | Format wyjściowy przeglądu. Obsługiwane wartości to `"text"`, `"github"`, oraz `"json"`. |
| `fail_on_warnings` | `bool` | `False` | Traktuje ostrzeżenia jako błędy, oprócz błędów właściwych. |
| `debug` | `bool` | `False` | Włącza rejestrowanie debugowania. |
| `save_logs` | `bool` | `False` | Zapisuje pliki dziennika na poziomie DEBUG w głównym `logs/` katalogu. |

Jeśli nie ustawiono żadnego z `markdown`, `notebook`, lub `images` , interfejs API przegląda pliki Markdown, notatniki i odwołania do obrazów w łączach, jeśli ma to zastosowanie. Przegląd nie wywołuje dostawcy LLM i nie wymaga kluczy API.

Wyjście przeglądu w formacie JSON używa `co-op.translation.verification.v1`. Zawiera
rozwiązane pliki źródłowe i języki, stany i liczbę problemów oraz wartości logiczne dotyczące
aktualności źródła, struktury Markdown, pozornej kompletności, chronionych
literałów i łączy, a następnie ustrukturyzowane rekordy problemów. Wykrywanie brakujących bloków,
zduplikowanych bloków i podejrzanych nieprzetłumaczonych fragmentów prozy opiera się na deterministycznych
heurystykach. Kontrole te wskazują prawdopodobne uszkodzenia lub pominięcia; nie mierzą
poprawności językowej ani jakości stylu.

## Wymagania dotyczące konfiguracji

Interfejsy API tłumaczenia korzystające z dostawcy wymagają skonfigurowania dostawcy przed rozpoczęciem tłumaczenia:

- Tłumaczenie Markdown i notatników wymaga dostawcy LLM. Skonfiguruj Azure OpenAI, OpenAI lub Anthropic.
- Tłumaczenie obrazów korzysta ze [skonfigurowanego dostawcy obrazów](configuration.md#azure-ai-vision).
- `run_translation` przed rozpoczęciem tłumaczenia projektu wykonuje podstawowe testy łączności.
- Interfejsy API wspomagane przez agenta `start_*_agent_translation` oraz `finish_*_agent_translation` nie wywołują dostawców LLM Co-op Translator. Agent aplikacji hosta lub MCP tłumaczy przygotowane fragmenty.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, a także `run_review` są deterministyczne i nie wymagają danych uwierzytelniających dostawcy.

Wymagane zmienne Azure OpenAI:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Wymagane zmienne OpenAI:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

Wymagane zmienne Anthropic:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` i `ANTHROPIC_MAX_TOKENS` są opcjonalne. Od wersji Co-op Translator 0.22.0 domyślnym klientem modelu dla wszystkich dostawców jest Microsoft Agent Framework. Nadal można tymczasowo wybrać Semantic Kernel za pomocą `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, ale powoduje to wyświetlenie ostrzeżenia o wycofaniu; zobacz [konfigurację](configuration.md#model-client-backend) dotyczącą planu etapowego usunięcia.

Domyślnie obrazy używają [GPT-6.1 Terra w Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Aby zamiast tego użyć oddzielnego OCR, skonfiguruj Document Intelligence Read w następujący sposób.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` działa deterministycznie i nie wymaga konfiguracji LLM ani Azure AI Vision.

## Uwagi dotyczące działania

- Interfejsy API tłumaczenia treści oddzielają tłumaczenie od przepisywania ścieżek projektu. Wywołaj `rewrite_markdown_paths` lub `rewrite_notebook_paths` jawnie, gdy przetłumaczona treść wymaga dostosowania linków względnych do projektu do lokalizacji docelowej.
- Interfejsy API orkiestracji projektu dodają do tłumaczenia treści obsługę projektu, w tym wyszukiwanie plików, zapisywanie, przepisywanie ścieżek, metadane, czyszczenie i opcjonalne zastrzeżenia.
- `run_translation` wyświetla informacje o postępach i podsumowania szacunków za pomocą tego samego modułu raportującego opartego na Rich, którego używa CLI. W trybie nieinteraktywnym wyświetla zwykły tekst.
- `dry_run=True` oblicza szacunki, korzystając z wirtualnych aktualizacji README, ale nie zapisuje pliku README ani plików tłumaczeń.
- `groups` są przetwarzane sekwencyjnie. Przed rozpoczęciem pracy wyświetlane jest jedno zbiorcze oszacowanie.
- Jeśli wybrano tłumaczenie obrazów, brak konfiguracji Vision powoduje zgłoszenie błędu przed rozpoczęciem tłumaczenia.
- Wykrywane są istniejące foldery językowe oparte na aliasach; w ramach operacji można je przenieść do kanonicznych nazw folderów językowych.
- `run_review` kończy się niepowodzeniem w przypadku braku przetłumaczonych plików, braku lub nieaktualnych metadanych tłumaczenia, nieprawidłowego front matter w Markdown/bloków kodu oraz nieprawidłowego kodu JSON przetłumaczonego notatnika.
- `run_review` domyślnie zgłasza ostrzeżenia o braku lokalnych elementów docelowych linków do plików Markdown i obrazów.

## Wewnętrzna ścieżka wywołań

API deleguje zadania do tej samej podstawowej implementacji, której używa CLI:

Tłumaczenie:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, lub `translate_image_content` do tłumaczenia w pamięci.
2. `co_op_translator.api.translation.rewrite_markdown_paths` lub `rewrite_notebook_paths` do jawnego przetwarzania ścieżek po tłumaczeniu.
3. `co_op_translator.api.translation.run_translation` do pełnej orkiestracji projektu.
4. `co_op_translator.config.Config`, `LLMConfig`, oraz `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Wyspecjalizowane mixiny do tłumaczenia projektów w zakresie Markdowna, notatników i obrazów.
8. Translatory Markdowna, notatników, tekstu i obrazów w `co_op_translator.core`.

Weryfikacja:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. Deterministyczne kontrole w `co_op_translator.review.checks`

Poniższe klasy są przydatne dla osób utrzymujących projekt, ale nie są eksportowane jako stabilne API na poziomie pakietu.

| Klasa | Moduł | Odpowiedzialność |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | Koordynuje tłumaczenie na poziomie projektu, zarządzanie katalogami, normalizację metadanych dla poszczególnych języków oraz delegowanie zadań do translatorów Markdowna, notatników i obrazów. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Wykonuje asynchroniczne przetwarzanie plików Markdown, notatników i obrazów, wykrywanie nieaktualnych tłumaczeń oraz aktualizowanie metadanych tłumaczenia. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Koordynuje odczyt plików Markdown, tłumaczenie treści, przepisywanie ścieżek, metadane, zastrzeżenia i zapisywanie. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | Koordynuje odczyt plików notatników, tłumaczenie komórek Markdown, przepisywanie ścieżek, metadane, zastrzeżenia i zapisywanie. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | Koordynuje wykrywanie obrazów źródłowych, tłumaczenie obrazów, ścieżki wyjściowe, metadane i zapisywanie. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | Wyszukuje pary przetłumaczonych plików Markdown, ocenia jakość tłumaczenia i odczytuje metadane pewności na potrzeby naprawy tłumaczeń o niskim poziomie pewności. |
| `ReviewRunner` | `co_op_translator.review.runner` | Koordynuje deterministyczne kontrole weryfikacyjne plików źródłowych, języków docelowych i skonfigurowanych katalogów głównych tłumaczeń. |
| `ReviewTarget` | `co_op_translator.review.targets` | Opisuje katalog główny źródeł oraz katalog wyjściowy tłumaczeń poddawany weryfikacji dla tego katalogu głównego. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | Wykrywa foldery językowe ze starszymi aliasami i przygotowuje plany migracji do kanonicznych folderów BCP 47. |
| `Config` | `co_op_translator.config.base_config` | Wczytuje `.env` pliki i sprawdza, czy wymagani dostawcy LLM oraz opcjonalni dostawcy Vision są skonfigurowani. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Automatycznie wykrywa dostawcę Azure OpenAI, OpenAI lub Anthropic, weryfikuje wymagane zmienne środowiskowe i sprawdza łączność z dostawcą. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | Wykrywa wybranego dostawcę obrazów i sprawdza łączność na potrzeby tłumaczenia obrazów. |
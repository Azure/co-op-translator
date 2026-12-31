# Wybierz swój przepływ pracy

Co-op Translator można używać na trzy sposoby: za pomocą CLI, API Pythona i serwera MCP. Wszystkie oferują te same możliwości tłumaczenia, ale każdy sprawdza się w innym przepływie pracy.

Skorzystaj z tej strony, gdy zastanawiasz się, od czego zacząć.

**Jeśli ręcznie edytujesz tłumaczenia:** domyślne przepływy pracy CLI i Actions ponownie tłumaczą w całości zmienione pliki źródłowe, więc Twoje sformułowania w tych plikach mogą zostać nadpisane. Przed zaakceptowaniem aktualizacji sprawdź różnice. Aby zachować zaakceptowane zmiany na poziomie bloków Markdown, użyj opcjonalnego [dostawcy stanu tłumaczenia w API Pythona](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Szybki wybór

| Jeśli chcesz... | Użyj | Zacznij tutaj |
| --- | --- | --- |
| Tłumaczyć repozytorium lub sprawdzać tłumaczenie z terminala | CLI | [Dokumentacja CLI](cli.md) |
| Dodać tłumaczenie do skryptu w Pythonie, usługi, notatnika lub zadania CI | API Pythona | [API Pythona](api.md) |
| Pozwolić agentowi AI tłumaczyć dokumentację repozytorium lub ją synchronizować | umiejętność agenta | [przepływ pracy agenta AI](agents.md) |
| Pozwolić edytorowi lub klientowi zgodnemu z MCP wywoływać narzędzia tłumaczeniowe | Serwer MCP | [Serwer MCP](mcp.md) |
| Tłumaczyć pojedynczy dokument Markdown, notatnik lub obraz, który aplikacja już wczytała | API Pythona lub serwer MCP | [API Pythona](api.md) lub [serwer MCP](mcp.md) |
| Tłumaczyć całe repozytorium ze standardowymi folderami wyjściowymi i metadanymi | CLI lub `run_translation` | [Dokumentacja CLI](cli.md) lub [API Pythona](api.md) |

## Kiedy używać CLI

Wybierz CLI, gdy tłumaczeniem repozytorium z poziomu powłoki steruje osoba lub zadanie CI.

CLI to najprostsza opcja, gdy chcesz, aby Co-op Translator wykrywał pliki projektu, tworzył przetłumaczone wersje, zachowywał układ projektu, aktualizował metadane i uruchamiał polecenia weryfikujące.

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

Ten przykład tłumaczy pliki Markdown i notatniki. Dodaj `-img` dopiero po skonfigurowaniu [dostawcy obrazów](configuration.md#azure-ai-vision). Aby podczas pierwszego uruchomienia tłumaczyć tylko pliki Markdown, postępuj zgodnie z instrukcjami w sekcji [Pierwsze tłumaczenie](first-translation.md).

Sprawdzi się, gdy:

- Tłumaczysz repozytorium z terminala.
- Potrzebujesz powtarzalnego polecenia do przepływów pracy CI lub wydań.
- Chcesz korzystać z wbudowanego wykrywania projektu, ścieżek wyjściowych, metadanych, czyszczenia i weryfikacji.
- Wolisz interfejs wiersza poleceń od pisania kodu w Pythonie.

## Kiedy używać API Pythona

Wybierz API Pythona, gdy przepływem pracy ma sterować Twój własny kod.

API przydaje się w aplikacjach, skryptach automatyzujących, notatnikach, usługach i niestandardowych potokach. Umożliwia wywoływanie niskopoziomowych interfejsów API do tłumaczenia treści w pojedynczych plikach albo uruchamianie tej samej orkiestracji na poziomie repozytorium, z której korzysta CLI.

Przetłumacz pojedynczy dokument Markdown i zdecyduj, gdzie go zapisać:

```python
import asyncio
from pathlib import Path

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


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
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

Uruchom tłumaczenie repozytorium z poziomu Pythona:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    notebook=True,
    images=False,
    dry_run=True,
)
```

Sprawdzi się, gdy:

- Twoja aplikacja już odczytuje pliki, bufory, notatniki lub dane bajtowe obrazów.
- Potrzebujesz niestandardowej walidacji, przechowywania danych, rejestrowania, ponawiania prób lub procesów zatwierdzania.
- Chcesz przetłumaczyć pojedynczy dokument, notatnik lub obraz bez przetwarzania całego repozytorium.
- Chcesz tłumaczyć repozytorium, ale za pomocą automatyzacji w Pythonie, a nie polecenia powłoki.

## Kiedy używać serwera MCP

Wybierz serwer MCP, gdy agent, edytor lub klient zgodny z MCP ma wywoływać narzędzia Co-op Translator.

W typowej konfiguracji lokalnej użytkownik nie musi ręcznie utrzymywać uruchomionego serwera. Klient MCP uruchamia `co-op-translator-mcp` go `stdio` w razie potrzeby, gdy chce skorzystać z narzędzi.

Przykładowe polecenia użytkownika, które może obsłużyć agent:

- „Przetłumacz ten plik Markdown na koreański i zachowaj poprawność linków”.
- „Przetłumacz ten plik Markdown na koreański, korzystając z przepływu pracy MCP wspomaganego przez agenta i własnego modelu do tłumaczenia fragmentów”.
- „Przetłumacz ten notatnik na koreański, zachowaj komórki kodu i użyj Co-op Translator MCP do odtworzenia notatnika”.
- „Przetłumacz tekst na tym obrazie na japoński i zapisz wynik”.
- „Przeprowadź próbne tłumaczenie repozytorium na hiszpański i powiedz mi, co uległoby zmianie”.
- „Sprawdź, czy koreańskie tłumaczenie jest aktualne”.

W przypadku Markdown i notatników MCP może działać w dwóch trybach:

| Tryb | Kiedy używać | Główne narzędzia |
| --- | --- | --- |
| Wspomagany przez agenta | Agent hosta MCP ma tłumaczyć fragmenty za pomocą własnego modelu, bez poświadczeń dostawcy LLM Co-op Translator. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Korzystający z dostawcy | Co-op Translator ma bezpośrednio wywoływać Azure OpenAI, OpenAI lub Anthropic. | `translate_markdown_content`, `translate_notebook_content` |

Schemat wywołania narzędzia Markdown MCP korzystającego z dostawcy:

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Setup\n\nInstall Co-op Translator first.",
    "language_code": "ko",
    "options": {
      "source_path": "docs/setup.md"
    }
  }
}
```

Schemat wywołania narzędzia MCP do obsługi obrazów:

```json
{
  "tool": "translate_image_content",
  "arguments": {
    "image_path": "assets/architecture.png",
    "language_code": "ko",
    "output_path": "translated_images/ko/assets/architecture.png"
  }
}
```

Za pośrednictwem MCP tłumaczenie repozytorium domyślnie działa w trybie próbnym:

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": ["ko"],
    "translate_markdown": true,
    "translate_notebooks": true,
    "translate_images": false,
    "dry_run": true
  }
}
```

Sprawdzi się, gdy:

- Chcesz korzystać z przepływów pracy tłumaczeniowej w języku naturalnym w agencie lub edytorze.
- Chcesz tłumaczyć pliki Markdown lub notatniki, korzystając z modelu agenta hosta do tłumaczenia przygotowanych fragmentów.
- Chcesz, aby agent tłumaczył wybraną treść, a nie całe repozytorium.
- Chcesz zatwierdzać zmiany przed ich zapisaniem w całym repozytorium.
- Chcesz korzystać z jednego interfejsu udostępniającego narzędzia do obsługi Markdown, notatników i obrazów, weryfikacji oraz przepisywania ścieżek.

## Jak współdziałają

CLI to najlepszy domyślny wybór dla osób tłumaczących repozytoria. API Pythona sprawdza się najlepiej, gdy przepływem pracy steruje Twój kod. Serwer MCP jest najlepszym wyborem, gdy przepływem pracy steruje agent lub edytor.

Wszystkie trzy sposoby korzystają z tego samego publicznego API Co-op Translator, więc możesz zacząć od CLI, później zautomatyzować pracę w Pythonie, a gdy potrzebujesz przepływów pracy sterowanych przez agenta, udostępnić te same możliwości klientom MCP.
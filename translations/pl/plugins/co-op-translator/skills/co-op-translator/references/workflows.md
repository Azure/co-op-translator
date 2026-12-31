# Polecenia przepływu pracy

Uruchamiaj polecenia przy użyciu środowiska Python projektu i z katalogu głównego źródeł,
chyba że jawnie podano katalog główny. Zastąp przykładowe języki
wyborem użytkownika.

## Tłumaczenie i synchronizacja repozytorium

W przypadku plików Markdown i notebooków w domyślnym `translations/<lang>/` układzie:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

Używaj wyłącznie `-md` gdy notebooki są poza zakresem. Bez flagi typu zawartości
tłumaczenie obejmuje obrazy i wymaga konfiguracji Vision.
CLI przeglądu sprawdza razem pliki Markdown i notebooki; użyj `run_review` wraz z
jawnymi typami, gdy potrzebny jest węższy zakres przeglądu. Przegląd zwraca niezerowy kod wyjścia
lub zgłasza `RuntimeError` przez Python, gdy wykryje błędy. Sprawdź
zgłoszone problemy, zanim uznasz je za błąd wykonania.

Drugie polecenie wykonuje wywołania dostawcy i zapisuje pliki. Zwykła orkiestracja
może też aktualizować tabele języków README, migrować starsze foldery językowe i
usuwać osierocone tłumaczenia. Sprawdź końcowy diff. `-y` usuwa interaktywne
monity; nie rozszerza uprawnień użytkownika.

Ustrukturyzowany postęp wykorzystuje `co-op.translation.event.v1`. Odczytaj `type`, `stage_key`,
`language`, `current_path`, `completed`, oraz `total` gdy są dostępne. Liczniki są
specyficzne dla etapu. Sprawdź błędy i końcowy przegląd, a nie tylko ostatnie zdarzenie.
`--dry-run` nie zapisuje pliku zdarzeń.

W przypadku niestandardowych układów użyj publicznego API. Działa to bez polegania na nowszych
flagach CLI dotyczących katalogu wyjściowego:

```python
from co_op_translator.api import run_review, run_translation

settings = dict(
    language_codes="ko ja",
    root_dir="./docs",
    translations_dir="i18n",
    markdown=True,
)
run_translation(**settings, dry_run=True)
# After checking the preview, run these in the same environment:
run_translation(**settings, json_events_path="translation-events.ndjson")
run_translation(**settings, dry_run=True)
run_review(**settings)
```

Dokładnie sprawdzaj niestandardowe układy: jeśli diagnostyka traktuje wygenerowane tłumaczenia
jako pliki źródłowe, sprawdź wykrywanie i wykluczenia, zanim zinterpretujesz liczbę.
Nie usuwaj tłumaczeń ani nie wyciszaj całej klasy ostrzeżeń, aby przegląd zakończył się powodzeniem.

W przypadku istniejącego MCP wywołaj `run_translation` z tymi samymi ustawieniami oraz
`dry_run=true`. Aby wykonać już autoryzowaną pracę, ustaw `dry_run=false` i
`confirm_write=true`. Sprawdź `ok`, `error`, oraz `events`. Użyj `run_review`
później. Nazwy narzędzi mogą mieć przestrzeń nazw specyficzną dla hosta.

## Markdown wspomagany przez agenta

Publiczne API Python i MCP używają tego samego kontraktu prepare/finish. W Pythonie
zapisz zadanie i przetłumaczone fragmenty jako JSON w UTF-8 poza skanowanym źródłem, jeśli
osobne polecenia muszą współdzielić stan. Nie przechowuj stanu zadania wyłącznie w pamięci
pomiędzy procesami powłoki.

```python
from co_op_translator.api import (
    start_markdown_agent_translation,
    finish_markdown_agent_translation,
)

job = start_markdown_agent_translation(
    document=source_text,
    language_code="ko",
    source_path="docs/guide.md",
)
# Read job["chunks"]. Translate each chunk["source"] using chunk["prompt"].
# Keep every placeholder exactly as returned. Use chunk["id"] as chunk_id.
translated_chunks = [
    {"chunk_id": chunk_id, "translated_text": translated_text}
    for chunk_id, translated_text in completed_translations
]
result = finish_markdown_agent_translation(job, translated_chunks)
# Inspect result["warnings"], then use result["content"].
```

`source_text` oraz `completed_translations` powyżej to źródło i właściwe
tłumaczenia dostarczone przez agenta hosta. Nie jest to automatyczna pętla
dostawcy. Jeśli miejsce docelowe zmienia ścieżki względne, wywołaj `rewrite_markdown_paths`
przed zapisaniem i sprawdź przepisane przykłady kodu:

```python
from co_op_translator.api import rewrite_markdown_paths

content = rewrite_markdown_paths(
    result["content"],
    source_path="docs/guide.md",
    target_path="translations/ko/docs/guide.md",
    policy={
        "language_code": "ko",
        "root_dir": ".",
        "translations_dir": "translations",
        "translation_types": ["markdown"],
    },
)
```

W MCP wyślij kompletny oryginalny `job` oraz przetłumaczone fragmenty do
`finish_markdown_agent_translation`, a następnie zapisz zwrócone `content`.

## Notebooki wspomagane przez agenta

Użyj `start_notebook_agent_translation(notebook, language_code, source_path)` i
`finish_notebook_agent_translation(job, translated_chunks)` zamiast tego. Przetłumacz
zwrócone fragmenty komórek Markdown. Zachowaj identyfikatory komórek, kod, wyniki, liczbę wykonań i metadane notebooka. Użyj
dla zmienionych ścieżek. `rewrite_notebook_paths` dla zmienionych ścieżek.
Wynik finish przechowuje ciąg JSON w `result["notebook"]`; Markdown
używa `result["content"]`. Sprawdź `result["warnings"]`, przeanalizuj JSON notebooka
i porównaj komórki inne niż Markdown ze źródłem.

## Konfiguracja i aktualna dokumentacja

Użyj istniejącej konfiguracji. Partie repozytorium wymagają poświadczeń Azure OpenAI, OpenAI lub
Anthropic; tekst na obrazach wymaga dodatkowo Azure AI Vision. Tryb agenta hosta
opisany powyżej nie korzysta z tych poświadczeń dostawców.

- [Konfiguracja dostawcy](https://azure.github.io/co-op-translator/configuration/)
- [API Python](https://azure.github.io/co-op-translator/api/)
- [Konfiguracja MCP i narzędzia](https://azure.github.io/co-op-translator/mcp/)
- [Dokumentacja CLI](https://azure.github.io/co-op-translator/cli/)

Jeśli działanie jest inne, zapoznaj się z pomocą zainstalowanej wersji i tymi materiałami.
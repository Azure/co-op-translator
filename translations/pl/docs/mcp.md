# Serwer MCP

Co-op Translator zawiera serwer Model Context Protocol dla agentów, edytorów i klientów zgodnych z MCP.

W domyślnej konfiguracji lokalnej użytkownicy nie muszą ręcznie uruchamiać osobnego serwera. Konfigurują klienta MCP, a klient uruchamia `co-op-translator-mcp` automatycznie za pośrednictwem `stdio` gdy potrzebuje narzędzi Co-op Translator.

Jeśli zastanawiasz się, czy wybrać CLI, Python API czy MCP, zacznij od [Wybierz swój przepływ pracy](workflows.md).

Użyj MCP, gdy agent lub edytor ma bezpośrednio wywoływać Co-op Translator:

| Cel użytkownika | Narzędzia MCP |
| --- | --- |
| Przetłumacz jeden dokument Markdown, notatnik lub obraz | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| Przetłumacz treść Markdown lub notatnika za pomocą modelu agenta hosta | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Przepisz linki w przetłumaczonej treści Markdown lub notatnika po wybraniu ścieżki docelowej | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Przetłumacz całe repozytorium tak jak w przypadku CLI | `run_translation`, `translate_project` |
| Przejrzyj przetłumaczone dane wyjściowe bez danych logowania LLM | `run_review` |
| Sprawdź możliwości i stan środowiska | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

Serwer MCP udostępnia to samo publiczne Python API, które opisano w [Python API](api.md). Narzędzia korzystające z dostawców używają tych samych skonfigurowanych dostawców co CLI i Python API. Narzędzia wspomagane przez agenta przygotowują fragmenty do przetłumaczenia przez agenta hosta MCP, a następnie Co-op Translator odtwarza końcowy dokument Markdown lub notatnik.

## Krok 1: Zainstaluj i skonfiguruj Co-op Translator

Zainstaluj Co-op Translator w środowisku Python, z którego będzie korzystać klient MCP:

```bash
pip install co-op-translator
```

Aby prowadzić lokalne prace programistyczne z tego repozytorium, zainstaluj pakiet w trybie edytowalnym:

```bash
pip install -e .
```

Wybierz tryb tłumaczenia, z którego będzie korzystać klient MCP:

| Tryb | Zastosowanie | Dane logowania |
| --- | --- | --- |
| Oparty na dostawcach | Co-op Translator wywołuje `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`lub `run_translation`. | Tłumaczenie wymaga usługi Azure OpenAI, OpenAI lub Anthropic. Tłumaczenie obrazów wymaga również dostawcy obsługującego obrazy. |
| Wspomagany przez agenta | Agent hosta MCP tłumaczy fragmenty zwrócone przez `start_markdown_agent_translation` lub `start_notebook_agent_translation`. | W przypadku fragmentów Markdown lub notatników dane logowania do dostawcy LLM Co-op Translator nie są wymagane. Tryb wspomagany przez agenta nie obsługuje jeszcze tłumaczenia obrazów. |

Jeśli zaczynasz od tłumaczenia treści Markdown lub notatników w agencie takim jak Codex lub Claude Code, zacznij od trybu wspomaganego przez agenta. Użyj trybu opartego na dostawcach, jeśli chcesz, aby Co-op Translator sam korzystał ze skonfigurowanych dostawców, gdy tłumaczysz obrazy lub gdy wykonujesz tłumaczenie na poziomie repozytorium tak jak w przypadku CLI.

W przypadku przepływów pracy opartych na dostawcach skonfiguruj jednego dostawcę:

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

Domyślnie obrazy używają [GPT-6.1 Terra w usłudze Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Aby zamiast tego używać osobnej funkcji OCR, skonfiguruj usługę Document Intelligence Read w następujący sposób.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! uwaga
    Tryb wspomagany przez agenta obsługuje obecnie dokumenty Markdown i komórki Markdown w notatnikach. Tłumaczenie obrazów nadal korzysta z opartego na dostawcy procesu tłumaczenia obrazów, używając wybranego dostawcy.

## Krok 2: Skonfiguruj klienta MCP

W typowej konfiguracji lokalnej `stdio` dodaj Co-op Translator do konfiguracji klienta MCP. Klient będzie automatycznie uruchamiać i zatrzymywać proces.

Konfiguracja zainstalowanego pakietu:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "co-op-translator-mcp",
      "args": []
    }
  }
}
```

Konfiguracja repozytorium źródłowego w systemie Windows:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "C:\\Users\\you\\dev\\co-op-translator\\.venv\\Scripts\\python.exe",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "C:\\Users\\you\\dev\\co-op-translator"
    }
  }
}
```

Konfiguracja repozytorium źródłowego w systemie macOS lub Linux:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "/Users/you/dev/co-op-translator/.venv/bin/python",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "/Users/you/dev/co-op-translator"
    }
  }
}
```

Po zmianie konfiguracji klienta MCP uruchom go ponownie lub przeładuj, aby mógł wykryć nowy serwer.

## Krok 3: Zweryfikuj serwer w kliencie

Poproś klienta MCP o wyświetlenie dostępnych narzędzi albo najpierw wywołaj jedną z funkcji pomocniczych tylko do odczytu:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

Przydatne kontrole wstępne:

| Narzędzie | Co sprawdzić |
| --- | --- |
| `get_api_overview` | Potwierdza, że serwer jest osiągalny, i pokazuje dostępne przepływy pracy. |
| `list_supported_languages` | Potwierdza, że można załadować spakowane dane językowe. |
| `get_configuration_status` | Potwierdza dostępność dostawców LLM i Vision bez ujawniania poufnych wartości. |

## Krok 4: Wybierz przepływ pracy

### Tłumaczenie pojedynczych plików lub dokumentów

Użyj narzędzi przetwarzających treść i opartych na dostawcach, gdy klient MCP ma już treść dokumentu lub ścieżkę do obrazu, a Co-op Translator ma wywoływać skonfigurowanych dostawców tłumaczeń.

W przypadku Markdown:

1. Wywołaj `translate_markdown_content` z `document`, `language_code`i opcjonalnie `source_path`.
2. Jeśli przetłumaczony wynik ma zostać zapisany w układzie wyjściowym Co-op Translator, wywołaj `rewrite_markdown_paths`.
3. Pozwól klientowi zapisać lub zwrócić końcowy `content`.

W przypadku notatników:

1. Wywołaj `translate_notebook_content` z danymi JSON notatnika i `language_code`.
2. Wywołaj `rewrite_notebook_paths` jeśli linki w przetłumaczonym notatniku wymagają dostosowania do ścieżki docelowej.
3. Zapisz lub zwróć końcowe dane JSON notatnika.

W przypadku obrazów:

1. Wywołaj `translate_image_content` z `image_path`, `language_code`i opcjonalnym `root_dir` lub `fast_mode`.
2. Odczytaj zwrócone `data_base64` oraz `mime_type`.
3. Jeśli `output_path` zostanie podana, przetłumaczony obraz zostanie również zapisany w tej ścieżce.

Narzędzia przetwarzające treść nie wyszukują projektów, nie aktualizują metadanych, nie dodają zastrzeżeń ani nie przepisują automatycznie ścieżek. Jeśli chcesz, aby agent hosta tłumaczył fragmenty Markdown lub notatników bez danych logowania do dostawcy LLM Co-op Translator, skorzystaj z opisanego poniżej przepływu pracy wspomaganego przez agenta.

### Tłumaczenie za pomocą modelu agenta hosta

Użyj narzędzi wspomaganych przez agenta, jeśli chcesz, aby agent hosta MCP, na przykład asystent programistyczny, tworzył przetłumaczony tekst zamiast konfigurowania dostawcy LLM dla Co-op Translator.

W kliencie MCP opartym na czacie zazwyczaj nie trzeba samodzielnie pisać kodu JSON wywołania narzędzia. Poproś agenta o użycie przepływu pracy wspomaganego przez agenta:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

W przypadku notatników zastosuj ten sam wzorzec:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

Jeśli klient MCP obsługuje monity serwera, użyj `agent_assisted_markdown_translation_prompt` aby klient załadował te same instrukcje przepływu pracy.

W przypadku Markdown:

1. Wywołaj `start_markdown_agent_translation` z `document`, `language_code`i opcjonalnie `source_path`.
2. Przetłumacz każdy zwrócony fragment za pomocą agenta hosta, postępując zgodnie z instrukcjami dotyczącymi fragmentu `prompt`.
3. Wywołaj `finish_markdown_agent_translation` z oryginalnym `job` i przetłumaczonymi fragmentami, używając `chunk_id` oraz `translated_text`.
4. Jeśli treść ma zostać zapisana w docelowej ścieżce tłumaczenia, wywołaj `rewrite_markdown_paths`.

W przypadku notatników:

1. Wywołaj `start_notebook_agent_translation` z danymi JSON notatnika i `language_code`.
2. Przetłumacz każdy zwrócony fragment za pomocą agenta hosta.
3. Wywołaj `finish_notebook_agent_translation` z oryginalnym `job` i przetłumaczonymi fragmentami.
4. Wywołaj `rewrite_notebook_paths` jeśli linki w przetłumaczonym notatniku wymagają dostosowania do ścieżki docelowej.

Narzędzia wspomagane przez agenta nie wywołują skonfigurowanego dostawcy LLM z poziomu Co-op Translator. Za tłumaczenie zwróconych fragmentów odpowiada agent hosta. Co-op Translator obsługuje dzielenie dokumentów Markdown na fragmenty, zachowywanie symboli zastępczych, odtwarzanie frontmatter, zastępowanie komórek notatnika i normalizację po tłumaczeniu.

### Tłumaczenie całego repozytorium

Użyj `run_translation` gdy użytkownik chce, aby Co-op Translator działał tak jak `translate` CLI.

Domyślnie tłumaczenie repozytorium działa w trybie `dry_run=true` aby agent mógł sprawdzić zakres przed zmianą plików:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

Wynik `run_translation` zawiera tablicę `events` z wersjonowanymi zdarzeniami
`co-op.translation.event.v1` postępu. Klienci MCP powinni używać pól takich
jak `type`, `stage_key`, `completed`, `total`i `current_path` zamiast
analizować przechwycony tekst konsoli. Przekaż `json_events_path` aby dodatkowo zapisać te zdarzenia
do pliku NDJSON.

Aby zezwolić na zapisy, wywołujący musi ustawić zarówno `dry_run=false` jak i `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` jest udostępniany jako alias zgodności dla `run_translation`.

### Przegląd przetłumaczonych danych wyjściowych

Użyj `run_review` do deterministycznych kontroli, które nie wymagają danych logowania do LLM ani Vision:

!!! uwaga „Beta”
    MCP udostępnia beta `run_review` API. Jest ono bezpieczne w przepływach pracy służących do przeglądu tylko do odczytu, ale kontrole przeglądu i schematy problemów mogą ulec zmianie.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

Wynik zawiera przechwycony tekst oraz, jeśli jest dostępne, ustrukturyzowane podsumowanie przeglądu.

## Ręczne uruchamianie serwera

Ręczne uruchamianie służy głównie do debugowania lub do transportów działających jak serwery długotrwałe.

Debugowanie domyślnego serwera stdio:

```bash
co-op-translator-mcp
```

Uruchomienie z repozytorium źródłowego:

```bash
python -m co_op_translator.mcp.server
```

Uruchomienie długotrwałego serwera HTTP lub SSE:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

W przypadku lokalnych integracji z edytorami i agentami preferuj zarządzaną przez klienta `stdio` konfigurację opisaną w kroku 2.

## Narzędzia

| Narzędzie | Przeznaczenie | Zapisuje pliki |
| --- | --- | --- |
| `translate_markdown_content` | Przetłumacz ciąg Markdown. | Nie |
| `translate_notebook_content` | Przetłumacz komórki Markdown w danych JSON notatnika. | Nie |
| `translate_image_content` | Przetłumacz tekst na jednym obrazie i zwróć dane obrazu w formacie base64. | Opcjonalnie, tylko jeśli `output_path` zostanie podana |
| `start_markdown_agent_translation` | Przygotuj fragmenty Markdown do przetłumaczenia przez agenta hosta bez danych logowania LLM Co-op Translator. | Nie |
| `finish_markdown_agent_translation` | Odtwórz dokument Markdown z fragmentów przetłumaczonych przez agenta hosta. | Nie |
| `start_notebook_agent_translation` | Przygotuj fragmenty komórek Markdown notatnika do przetłumaczenia przez agenta hosta. | Nie |
| `finish_notebook_agent_translation` | Odtwórz dane JSON notatnika z fragmentów przetłumaczonych przez agenta hosta. | Nie |
| `rewrite_markdown_paths` | Przepisz ścieżki w treści Markdown i frontmatter na potrzeby przetłumaczonej ścieżki docelowej. | Nie |
| `rewrite_notebook_paths` | Przepisz ścieżki w komórkach Markdown notatnika. | Nie |
| `run_translation` | Uruchom tłumaczenie na poziomie projektu tak jak w przypadku CLI. | Tak, gdy `dry_run=false` i `confirm_write=true` |
| `translate_project` | Alias zgodności dla `run_translation`. | Tak, gdy `dry_run=false` i `confirm_write=true` |
| `run_review` | Uruchom deterministyczne kontrole przeglądu. | Nie |
| `get_configuration_status` | Zgłoś skonfigurowanych dostawców LLM i Vision bez ujawniania poufnych informacji. | Nie |
| `list_supported_languages` | Wyświetl obsługiwane kody języków docelowych. | Nie |
| `get_api_overview` | Opisz dostępne przepływy pracy i narzędzia MCP. | Nie |

## Zasoby

| Identyfikator URI zasobu | Przeznaczenie |
| --- | --- |
| `co-op://api` | Przegląd przepływów pracy i narzędzi w formacie JSON. |
| `co-op://supported-languages` | Lista obsługiwanych kodów języków w formacie JSON. |
| `co-op://configuration` | Podsumowanie dostępności dostawców w formacie JSON, bez poufnych informacji. |

## Monity

| Monit | Przeznaczenie |
| --- | --- |
| `translate_markdown_document_prompt` | Poprowadź klienta MCP przez tłumaczenie treści i opcjonalne przepisywanie ścieżek. |
| `agent_assisted_markdown_translation_prompt` | Poprowadź klienta MCP przez tłumaczenie Markdown przez agenta hosta bez danych logowania do dostawcy LLM Co-op Translator. |
| `translate_repository_prompt` | Poprowadź klienta MCP przez tłumaczenie repozytorium, zaczynając od trybu próbnego. |

## Przykłady do skopiowania i wklejenia

Przetłumacz treść Markdown:

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Hello\n\nWelcome to the course.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

Przepisz linki w przetłumaczonym dokumencie Markdown:

```json
{
  "tool": "rewrite_markdown_paths",
  "arguments": {
    "content": "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
    "source_path": "docs/guide.md",
    "target_path": "translations/ko/docs/guide.md",
    "policy": {
      "language_code": "ko",
      "root_dir": ".",
      "translations_dir": "translations",
      "translated_images_dir": "translated_images",
      "translation_types": ["markdown", "images"]
    }
  }
}
```

Przetłumacz dokument Markdown za pomocą modelu agenta hosta:

```json
{
  "tool": "start_markdown_agent_translation",
  "arguments": {
    "document": "# Hello\n\nUse `pip install` to get started.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

Gdy agent hosta przetłumaczy każdy zwrócony fragment, dokończ zadanie, przekazując pełny obiekt `job` zwrócony przez `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

Wyświetl podgląd tłumaczenia repozytorium:

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": "ko",
    "root_dir": ".",
    "markdown": true,
    "dry_run": true
  }
}
```

## Rozwiązywanie problemów

| Problem | Co zrobić |
| --- | --- |
| Klient MCP nie może znaleźć `co-op-translator-mcp`. | Użyj bezwzględnej ścieżki do pliku wykonywalnego Python oraz `["-m", "co_op_translator.mcp.server"]` konfiguracji repozytorium źródłowego. |
| Serwer jest widoczny na liście, ale tłumaczenie kończy się niepowodzeniem. | Wywołaj `get_configuration_status` i upewnij się, że dostawca LLM jest dostępny. |
| Chcesz tłumaczyć dokumenty Markdown lub notatniki bez danych logowania dostawcy. | Użyj `start_markdown_agent_translation` / `finish_markdown_agent_translation` lub odpowiedników dla notatników, aby agent hosta przetłumaczył fragmenty. |
| Tłumaczenie obrazu kończy się niepowodzeniem. | Sprawdź dane logowania wybranego dostawcy obrazów i wywołaj `get_configuration_status`. |
| Tłumaczenie repozytorium nie zapisuje plików. | Ustaw `dry_run=false` i `confirm_write=true` dopiero po wyraźnej zgodzie użytkownika. |
| Zmiany konfiguracji klienta nie są widoczne. | Uruchom ponownie klienta MCP lub przeładuj go. |

## Uwagi dotyczące bezpieczeństwa

- Wywołania narzędzi MCP są sterowane przez model aplikacji hosta, dlatego tłumaczenie repozytorium domyślnie działa w trybie próbnym.
- Tłumaczenie całego repozytorium może utworzyć, zaktualizować lub usunąć wiele plików. Przed ustawieniem `confirm_write=true`.
- Narzędzie do sprawdzania stanu konfiguracji nigdy nie zwraca kluczy API, punktów końcowych ani innych poufnych wartości.
- Tłumaczenie obrazów zwraca dane obrazu w formacie base64. Duże obrazy mogą powodować generowanie obszernych odpowiedzi narzędzia.
- Narzędzia wspomagane przez agenta przekazują fragmenty źródła i prompty do hosta MCP. Używaj ich wyłącznie z treściami, które użytkownik może bez obaw wysłać do modelu agenta działającego na tym hoście.
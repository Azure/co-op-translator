# Konfiguracja

Co-op Translator wymaga jednego dostawcy modelu językowego. Tłumaczenie obrazów wymaga również [dostawcy obrazów](#azure-ai-vision).

Konfiguracja jest odczytywana ze zmiennych środowiskowych. W projektach lokalnych umieść je w `.env` pliku w katalogu głównym projektu.

Informacje o konfigurowaniu zasobów platformy Azure znajdziesz w [Konfiguracja Azure AI](azure-ai-setup.md).

## Konfiguracja środowiska lokalnego

Przed lokalnym uruchomieniem interfejsu CLI użyj środowiska wirtualnego. Co-op Translator obsługuje wersje Pythona od 3.11 do 3.14.

Do standardowego korzystania z interfejsu CLI zainstaluj opublikowany pakiet w środowisku wirtualnym:

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install co-op-translator
translate --help
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install co-op-translator
translate --help
```

### Prace nad repozytorium

Na potrzeby prac nad repozytorium zainstaluj zależności z katalogu głównego projektu:

```bash
poetry install
poetry run translate --help
```

Gdy interfejs CLI będzie dostępny, skonfiguruj jednego dostawcę modelu językowego w `.env`.

## Wybór dostawcy

Narzędzie automatycznie wykrywa dostawców w następującej kolejności:

1. Azure OpenAI
2. OpenAI
3. Anthropic

Tłumaczenie wymaga danych uwierzytelniających dostawcy, z wyjątkiem podglądów, takich jak `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`, oraz `run_review` to deterministyczne operacje konserwacyjne, które nie wymagają danych uwierzytelniających dostawcy.

## Backend klienta modelu

Począwszy od Co-op Translator 0.22.0, Azure OpenAI, OpenAI i Anthropic domyślnie korzystają z platformy Microsoft Agent Framework. Do normalnego użytkowania nie trzeba ustawiać backendu.

Semantic Kernel jest tymczasowo nadal dostępny ze względu na zgodność. Aby wybrać go jawnie, ustaw:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Korzystanie z Semantic Kernel powoduje wyświetlenie ostrzeżenia o wycofaniu. Przeniesienie Semantic Kernel do opcjonalnej zależności w wersji 0.23.0 i usunięcie integracji w wersji 0.24.0 są planowane, zależnie od wyników testów zgodności i opinii użytkowników. Anthropic wymaga `agent-framework`; jawne wybranie `semantic-kernel` z Anthropic kończy się błędem konfiguracji. Nieprawidłowe wartości powodują błąd podczas inicjalizacji translatora korzystającego z dostawcy, zamiast cichego przejścia na ustawienia domyślne. Śledź wdrażanie zmian i zgłaszaj problemy w [zgłoszeniu w GitHub #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

Używaj Azure OpenAI, gdy model jest wdrożony w Azure AI Foundry lub Azure OpenAI Service.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Przed rozpoczęciem tłumaczenia sprawdzane jest połączenie przy użyciu punktu końcowego, klucza API, wersji API i nazwy wdrożenia.

## OpenAI

Używaj OpenAI, gdy wywołujesz bezpośrednio API OpenAI.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` jest wymagane, ponieważ translator potrzebuje jawnie wskazanego modelu czatu do wywołań API.

Pozostaw `OPENAI_ORG_ID` i `OPENAI_BASE_URL` nieustawione, aby skorzystać z konfiguracji domyślnej. Dodaj identyfikator organizacji tylko wtedy, gdy wymaga go Twoje konto, a bazowy adres URL tylko w przypadku korzystania z niestandardowego punktu końcowego. Nie kopiuj przykładowych wartości opcjonalnych ustawień.

## Anthropic Claude

Używaj Anthropic, gdy wywołujesz bezpośrednio API Claude. Utwórz [klucz API Anthropic](https://platform.claude.com/docs/en/get-started) i wybierz obsługiwany [identyfikator modelu Claude](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` i `ANTHROPIC_MODEL` są wymagane. Nie musisz ustawiać `CO_OP_TRANSLATOR_MODEL_CLIENT`; Agent Framework jest domyślnym backendem.

Pozostaw `ANTHROPIC_BASE_URL` nieustawione w przypadku API Anthropic. Ustaw je tylko wtedy, gdy korzystasz z niestandardowego punktu końcowego.

`ANTHROPIC_MAX_TOKENS` domyślnie ma wartość `8192`, co pozostawia miejsce na skrypty o dużej gęstości tokenów, takie jak Meitei Mayek. Zmniejsz tę wartość, jeśli limit wyjściowy Twojego modelu lub punktu końcowego zgodnego z Anthropic jest niższy.

## Azure AI Vision

Domyślnie tłumaczenie obrazów korzysta z [GPT-6.1 Terra w Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Używa wdrożenia czatu Terra lub — w przypadku innego modelu tekstowego — wdrożenia o nazwie `gpt-6.1-terra`Ustaw `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` dla niestandardowego wdrożenia. Oddzielne klucze OCR nie zmieniają ustawienia domyślnego.

Aby korzystać z oddzielnego OCR, skonfiguruj usługę Document Intelligence Read wraz z obecnym dostawcą tekstu (Azure OpenAI, OpenAI lub Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

Starszy dostawca wymaga `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`Microsoft wycofa Image Analysis 4.0 z dniem **25 września 2028 r.**. [Zapoznaj się z instrukcjami migracji](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Jeśli wybrano tłumaczenie obrazów z `-img`, `images=True`lub bez filtra typu zawartości, narzędzie sprawdza konfigurację Vision przed rozpoczęciem tłumaczenia.

## Wiele zestawów danych uwierzytelniających

Warstwa konfiguracji obsługuje wiele zestawów danych uwierzytelniających. Wystarczy dodać do zmiennych przyrostek z tym samym indeksem:

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"

AZURE_OPENAI_API_KEY_2="..."
AZURE_OPENAI_ENDPOINT_2="https://<resource-2>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_2="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_2="<deployment-2>"
AZURE_OPENAI_API_VERSION_2="2024-12-01-preview"
```

Każdy zestaw musi być kompletny. Przed kontynuowaniem tłumaczenia kontrola poprawności wybiera działający zestaw.

OpenAI i Anthropic obsługują tę samą konwencję przyrostków. Wszystkie zmienne w zestawie danych uwierzytelniających muszą mieć ten sam przyrostek, w tym wartości opcjonalne, takie jak `OPENAI_BASE_URL_1` lub `ANTHROPIC_BASE_URL_1`.

## Wymagania poleceń

| Polecenie lub API | Wymagany LLM | Wymagane Vision | Uwagi |
| --- | --- | --- | --- |
| `translate -md` | Tak | Nie | Tłumaczy tylko Markdown. |
| `translate -nb` | Tak | Nie | Tłumaczy tylko notesy. |
| `translate -img` | Tak | Tak | Tłumaczy tylko obrazy. |
| `translate` bez flag typu | Tak | Tak | Tryb domyślny obejmuje Markdown, notesy i obrazy. |
| `evaluate` | Tak | Nie | Korzysta z oceny LLM, chyba że `--fast` wybrano. |
| `migrate-links` | Nie | Nie | Przeprowadza lokalną migrację linków bez wywołań dostawcy. |
| `co-op-review` | Nie | Nie | Przeprowadza deterministyczne kontrole struktury tłumaczenia, aktualności, Markdown, notesów i lokalnych linków. |
| `run_translation(markdown=True)` | Tak | Nie | Programowe tłumaczenie Markdown. |
| `run_translation(images=True)` | Tak | Tak | Programowe tłumaczenie obrazów. |
| `run_review(...)` | Nie | Nie | Programowy, deterministyczny przegląd. |

## Katalogi wyjściowe

Domyślny katalog wyjściowy tłumaczenia tekstu:

```text
translations/<language-code>/<source-relative-path>
```

Domyślny katalog wyjściowy przetłumaczonych obrazów:

```text
translated_images/<language-code>/<source-relative-path>
```

Python API może zmienić te katalogi za pomocą `translations_dir` i `image_dir`.
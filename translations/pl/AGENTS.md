# AGENTS.md

## Przegląd projektu

Co‑op Translator to narzędzie wiersza poleceń napisane w Pythonie oraz przepływ pracy GitHub Actions, które tłumaczą pliki Markdown, notatniki Jupyter i tekst na obrazach na wiele języków. Wyniki umieszczane są w folderach przypisanych do poszczególnych języków, a tłumaczenia pozostają zsynchronizowane z treścią źródłową. Projekt ma strukturę biblioteki zarządzanej za pomocą Poetry i udostępnia punkty wejścia CLI.

### Przegląd architektury

- Punkty wejścia CLI (`translate`, `migrate-links`, `evaluate`) wywołują zunifikowany interfejs CLI, który kieruje do procesów tłumaczenia, migracji linków i ewaluacji.
- Moduł wczytujący konfigurację odczytuje `.env` i automatycznie wykrywa dostawcę LLM (Azure OpenAI lub OpenAI) a także, jeśli zażądano, skonfigurowanego dostawcę tłumaczenia obrazów.
- Rdzeń tłumaczenia obsługuje pliki Markdown i notatniki; potok wizyjny wyodrębnia tekst z obrazów, gdy używany jest `-img` .
- Wyniki są uporządkowane w `translations/<lang>/` dla tekstu oraz `translated_images/` dla obrazów, z zachowaniem oryginalnej struktury.

### Kluczowe technologie i frameworki

- Python 3.11–3.14, Poetry do zarządzania pakietami
- CLI: `click`
- LLM/SDK AI: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- Wizja komputerowa: Azure AI Vision, Document Intelligence Read lub Azure OpenAI
- HTTP i dane: `httpx`, `pydantic`
- Obrazowanie: `pillow`, `opencv-python`, `matplotlib`
- Narzędzia: `pytest`, `black`, `ruff`

## Polecenia konfiguracyjne

### Wymagania wstępne

- Python 3.11–3.14
- Subskrypcja Azure (opcjonalna, dla usług Azure AI)
- Dostęp do Internetu dla interfejsów API LLM/i wizji komputerowej (np. Azure OpenAI/OpenAI, Azure AI Vision)

### Opcja A: Poetry (zalecana)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### Opcja B: pip/venv

```bash
# Create & activate virtual environment
python -m venv .venv
# Windows
.venv\\Scripts\\activate
# Linux/macOS
# source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# (Optional) Editable install for local development
pip install -e .
```

## Korzystanie przez użytkownika końcowego

### Docker (opublikowany obraz)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

Uwagi:
- Domyślnym punktem wejścia jest `translate`. Zastąp za pomocą `--entrypoint migrate-links` w przypadku migracji linków.
- Upewnij się, że widoczność pakietu GHCR jest ustawiona na Public, aby umożliwić anonimowe pobieranie.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### Konfiguracja środowiska

Utwórz plik `.env` w katalogu głównym repozytorium i podaj dane uwierzytelniające/punkty końcowe wybranego modelu językowego oraz (opcjonalnie) usługę wizji komputerowej. Informacje o konfiguracji poszczególnych dostawców znajdziesz w `docs/azure-ai-setup.md`.

### Wymagane zmienne środowiskowe

Należy skonfigurować co najmniej jednego dostawcę LLM. Aby tłumaczyć obrazy, skonfiguruj dostawcę wizji komputerowej.

- Azure OpenAI (tłumaczenie tekstu):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (alternatywa do tłumaczenia tekstu):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (opcjonalne)
  - `OPENAI_CHAT_MODEL_ID` (wymagane w przypadku korzystania z dostawcy OpenAI)
  - `OPENAI_BASE_URL` (opcjonalne; domyślnie `https://api.openai.com/v1`)

- Wybierz dostawcę tłumaczenia obrazów podczas korzystania z `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (domyślna) używa GPT-6.1 Terra w Azure OpenAI zarówno do rozpoznawania, jak i tłumaczenia. Wymaga wejściowego obrazu, trybu JSON i niskiego poziomu nakładu rozumowania. W tym trybie pomiń oddzielne dane uwierzytelniające OCR.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` wybiera Document Intelligence Read (`2024-11-30`). Tylko jawne `azure_computer_vision` korzysta z przestarzałej funkcji Image Analysis.
  - `AZURE_AI_SERVICE_API_KEY` (zalecane) lub starsze `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

Przykład `.env` fragmentu:

```bash
# Custom Terra deployment for image translation
AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME="<your-terra-deployment>"

# Azure OpenAI (primary option)
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<your-azure-openai>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# OpenAI (alternative option)
OPENAI_API_KEY="..."
OPENAI_ORG_ID="..."            # optional
OPENAI_CHAT_MODEL_ID="gpt-4o"   # required when using OpenAI
OPENAI_BASE_URL="https://api.openai.com/v1" # optional
```

Uwagi:

- Narzędzie automatycznie wykrywa dostępnego dostawcę LLM; skonfiguruj Azure OpenAI lub OpenAI.
- Oddzielny OCR wymaga obu zmiennych `AZURE_AI_SERVICE_API_KEY` i `AZURE_AI_SERVICE_ENDPOINT`.
- CLI wyświetli czytelny błąd, jeśli brakuje wymaganych zmiennych.

## Przepływ pracy programistycznej

- Kod źródłowy znajduje się w `src/co_op_translator`; testy w `tests/`.
- Główne interfejsy CLI (instalowane za pomocą punktów wejścia):

```bash
# Translate content to one or more languages (space‑separated codes)
translate -l "fr es de"

# Restrict by content type
translate -l "ja" -md            # only Markdown
translate -l "ko" -nb            # only notebooks
translate -l "zh" -md -img       # Markdown + images

# Update links in previously translated notebooks/Markdown
migrate-links -l "all" -y
```

Dodatkową dokumentację dotyczącą użycia znajdziesz w `docs/`.

## Instrukcje testowania

Uruchamiaj testy z katalogu głównego repozytorium. Niektóre testy mogą wymagać danych uwierzytelniających API; w razie potrzeby pomiń je.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

Opcjonalne pokrycie testami (wymaga `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## Wytyczne dotyczące stylu kodu

- Formater: Black (skonfigurowany w `pyproject.toml`, długość wiersza 88)
- Linter: Ruff (skonfigurowany w `pyproject.toml`, długość wiersza 120)
- Kontrola typów: mypy (konfiguracja jest dostępna; włącz ją, jeśli narzędzie jest zainstalowane)

Polecenia:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Umieszczaj kod źródłowy Pythona w `src/`, testy w `tests/`, a w obrębie przestrzeni nazw pakietu preferuj jawne importy (`co_op_translator.*`).

## Kompilacja i wdrażanie

Artefakty kompilacji są publikowane w `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

Obsługiwane jest automatyzowanie za pomocą GitHub Actions; zobacz:

- `docs/github-actions.md`

### Obraz kontenera (GHCR)

- Oficjalny obraz: `ghcr.io/azure/co-op-translator:<tag>`
- Tagi: `latest` (dla gałęzi main), tagi semantyczne, takie jak `vX.Y.Z`, oraz tag `sha` tag
- Wiele architektur: `linux/amd64, linux/arm64` obsługiwane przez Buildx
- Schemat Dockerfile: kompiluj koła zależności w etapie builder (za pomocą `build-essential` i `python3-dev`) instaluj je z lokalnego wheelhouse w środowisku runtime (`pip install --no-index --find-links=/wheels`)
- Przepływ pracy: `.github/workflows/docker-publish.yml` kompiluje i publikuje w GHCR

## Zagadnienia bezpieczeństwa

- Przechowuj klucze API i punkty końcowe w `.env` lub w magazynie sekretów CI; nigdy nie zatwierdzaj sekretów w repozytorium.
- Do tłumaczenia obrazów używaj danych uwierzytelniających wybranego dostawcy wizji komputerowej.
- Sprawdź limity dostawcy/i limity liczby żądań podczas uruchamiania dużych partii tłumaczeń.

## Wytyczne dotyczące pull requestów

### Przed przesłaniem

1. **Przetestuj wprowadzone zmiany:**
   - Uruchom w całości zmodyfikowane notatniki
   - Sprawdź, czy wszystkie komórki wykonują się bez błędów
   - Upewnij się, że wyniki są odpowiednie

2. **Aktualizacje dokumentacji:**
   - Zaktualizuj `README.md` po dodaniu nowych zagadnień
   - Dodaj komentarze do notatników, aby wyjaśnić złożony kod
   - Zadbaj o to, aby komórki Markdown wyjaśniały cel

3. **Zmiany w plikach:**
   - Unikaj zatwierdzania plików `.env` plików (używaj `.env.example`)
   - Nie zatwierdzaj `venv/` ani `__pycache__/` katalogów
   - Zachowaj wyniki notatników, jeśli ilustrują omawiane zagadnienia
   - Usuń pliki tymczasowe i zapasowe notatniki (`*-backup.ipynb`)

4. **Styl i formatowanie:**
   - Przestrzegaj wytycznych dotyczących stylu i formatowania
   - Uruchom `poetry run black .` oraz `poetry run ruff check .` aby sprawdzić problemy ze stylem i formatowaniem

5. **Dodaj/zaktualizuj testy i pomoc CLI:**
   - Dodaj lub zaktualizuj testy w przypadku zmiany zachowania
   - Zadbaj o to, by pomoc CLI była zgodna ze zmianami


### Komunikat zatwierdzenia i strategia scalania

Domyślnie stosujemy strategię Squash and Merge. Końcowy komunikat zatwierdzenia po squasha powinien mieć następujący format:

```bash
<type>: <description> (#<PR number>)
```

Dozwolone typy:
- `Docs` — aktualizacje dokumentacji
- `Build` — system kompilacji, zależności, konfiguracja/CI
- `Core` — podstawowe funkcje i możliwości (np. `src/co_op_translator/core`)

Przykłady:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

Uwagi:
- Tytuły PR często otrzymują automatyczny prefiks na podstawie etykiet; sprawdź, czy wygenerowany prefiks jest poprawny.

### Format tytułu PR

Używaj jasnych i zwięzłych tytułów. Preferuj taką samą strukturę jak w końcowym komunikacie zatwierdzenia po squasha:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## Debugowanie i rozwiązywanie problemów

- Typowe problemy i rozwiązania: `docs/troubleshooting.md`
- Obsługiwane języki i uwagi (w tym czcionki/znane problemy): `docs/supported-languages.md`
- W przypadku problemów z linkami w notatnikach uruchom ponownie: `migrate-links -l "all" -y`

## Uwagi dla agentów

- Preferuj Poetry, aby zapewnić powtarzalność środowisk; w przeciwnym razie użyj `requirements.txt`.
- Podczas wywoływania interfejsów CLI w CI przekazuj wymagane sekrety za pomocą zmiennych środowiskowych lub `.env` wstrzykiwania.
- W przypadku użytkowników monorepo to repozytorium działa jako samodzielny pakiet; nie jest wymagana koordynacja podpakietów.

- Wskazówki dotyczące wielu architektur: zachowaj `linux/arm64` w przypadku użytkowników ARM korzystających z (Apple Silicon/serwerów ARM) jako platform docelowych; w przeciwnym razie `linux/amd64` wystarczy ze względu na prostotę.
- Wskaż użytkownikom Docker Quick Start w `README.md` jeśli wolą korzystać z kontenera; uwzględnij warianty dla Bash i PowerShell ze względu na różnice w zasadach cytowania.
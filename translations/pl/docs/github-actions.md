# GitHub Actions

Użyj GitHub Actions, jeśli chcesz, aby repozytorium automatycznie tłumaczyło zmienioną dokumentację i otwierało pull request z wygenerowanymi plikami.

Zacznij od standardowej `GITHUB_TOKEN` konfiguracji, także w przypadku repozytoriów organizacji, jeśli pozwalają na to zasady. Zobacz [Konfiguracja GitHub App](#github-app-setup) jeśli Twoja organizacja wymaga tożsamości App lub potrzebujesz automatycznego uruchamiania kolejnych przepływów pracy.

**Edycje ręczne:** te przepływy pracy tłumaczą ponownie w całości zmienione pliki źródłowe i mogą nadpisać sformułowania edytowane w ich tłumaczeniach. Przejrzyj każdy PR przed scaleniem. Zachowanie zaakceptowanych edycji na poziomie bloków Markdown wymaga niestandardowej integracji z [dostawcą stanu tłumaczenia Python API](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Pierwszy PR z tłumaczeniem README

Zacznij od jednego głównego pliku `README.md` i jednego języka docelowego. Ten przepływ pracy tłumaczy tylko Markdown, więc Azure AI Vision nie jest wymagane.

1. Skopiuj [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([zobacz szablon na GitHubie](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) do `.github/workflows/translate-readme.yml` repozytorium, które chcesz tłumaczyć, i zatwierdź go w domyślnej gałęzi tego repozytorium. Szablon używa głównej akcji w `Azure/co-op-translator@main`, która instaluje CLI z tego samego źródła. Aby zapewnić powtarzalność uruchomień, przypnij sprawdzony commit.
2. Otwórz **Actions > Translate README > Run workflow**, wybierz język i pozostaw zaznaczoną opcję **Tylko podgląd** . Sprawdź szacunkowe zużycie tokenów w kroku podglądu. Podgląd nie wywołuje dostawców modeli, nie zapisuje tłumaczeń ani nie tworzy PR.
3. Dodaj sekrety jednego [dostawcy tekstowego](#prerequisites)i włącz opcję **Zezwalaj GitHub Actions na tworzenie i zatwierdzanie pull requestów** w sekcji **Settings > Actions > General**. Szablon żąda uprawnień `contents: write` i `pull-requests: write` dla swojego zadania; nie musisz zmieniać domyślnych uprawnień dla każdego przepływu pracy. Jeśli zasady organizacji blokują te uprawnienia lub to ustawienie, poproś administratora o zatwierdzoną [GitHub App](#github-app-setup).
4. Uruchom ponownie przepływ pracy, tym razem z wyłączoną opcją **Tylko podgląd** . Przepływ tworzy podgląd, tłumaczy, uruchamia `co-op-review --readme-only`i tworzy lub aktualizuje PR z tłumaczeniem dopiero po pomyślnym zakończeniu tłumaczenia i weryfikacji. Podsumowanie przepływu pracy zawiera link do PR.
5. Sprawdź treść i zmiany w plikach w PR, a następnie scal go, gdy będzie gotowy. Przepływ pracy nie scala go automatycznie.

PR zawiera tylko `translations/<language>/README.md` oraz plik metadanych języka. Źródłowy plik README pozostaje bez zmian, a odnośniki do innych dokumentów nadal prowadzą do dokumentów źródłowych. Treść PR zawiera listę zmienionych plików i wyniki kontroli strukturalnej. Jeśli tłumaczenie lub weryfikacja się nie powiedzie, sprawdź podsumowanie przepływu pracy i dzienniki nieudanego kroku; PR nie zostanie utworzony. Jeśli nie ma zmian, nie trzeba tworzyć nowego PR.

**Informacja o organizacji i CI:** GitHub App jest opcjonalna, a własność organizacyjna jej nie wymaga. W przypadku `GITHUB_TOKEN`, przepływy pracy związane z pull requestami — ich otwieraniem, aktualizowaniem lub ponownym otwieraniem — wymagają, aby użytkownik z uprawnieniami do zapisu wybrał opcję **Zatwierdzaj uruchamianie przepływów pracy**. Przepływy uruchamiane przy wypchnięciu zmian nie są wyzwalane przez ten token. Informacje o bezobsługowym CI w kolejnych etapach znajdziesz w sekcjach [Konfiguracja GitHub App](#github-app-setup) oraz [zasady wyzwalania przepływów pracy GitHuba](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## Wymagania wstępne

Przed utworzeniem przepływu pracy skonfiguruj sekrety usług AI wymagane podczas tłumaczenia.

Do tłumaczenia tekstu wymagany jest jeden dostawca modelu językowego:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, a opcjonalnie także `OPENAI_ORG_ID` i `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, a opcjonalnie także `ANTHROPIC_BASE_URL`

Domyślnie do tłumaczenia obrazów używany jest GPT-6.1 Terra. [Przed uaktualnieniem przepływów pracy pomijających](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) sprawdź kroki migracji `CO_OP_TRANSLATOR_VISION_PROVIDER`. Aby to zmienić, ustaw dostawcę w kroku tłumaczenia w polu `env` .

- `azure_document_intelligence` używa `AZURE_AI_SERVICE_API_KEY` i `AZURE_AI_SERVICE_ENDPOINT` sekretów razem z dostawcą tekstowym.
- `azure_openai` (domyślnie) korzysta z powyższych sekretów Azure OpenAI. Ustaw `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` dla niestandardowego wdrożenia Terra, oddzielnego od modelu czatu.
- `azure_computer_vision` jest przestarzałe. Usługa Image Analysis 4.0 zostanie wycofana 25 września 2028 r.

Szczegóły lokalnej konfiguracji znajdziesz w sekcjach [Konfiguracja](configuration.md) i [Konfiguracja Azure AI](azure-ai-setup.md) .

## Konfiguracja standardowa

Po wypróbowaniu przepływu pracy dla README użyj tej konfiguracji, aby tłumaczyć pliki Markdown repozytorium na kilka języków. Przed otwarciem PR uruchamia ona kontrolę Markdown i nie wymaga Azure AI Vision.

### Krok 1: Dodaj sekrety repozytorium

W repozytorium docelowym otwórz **Settings** > **Secrets and variables** > **Actions**, a następnie dodaj sekrety dostawców, których będzie używać przepływ pracy.

![Wybierz sekrety Actions](../../../docs/assets/github-actions/select-setting-action.png)

### Krok 2: Włącz uprawnienia przepływu pracy

Otwórz **Settings** > **Actions** > **General**.

W sekcji **Uprawnienia przepływu pracy**:

1. włącz opcję **Zezwalaj GitHub Actions na tworzenie i zatwierdzanie pull requestów**.
2. Zapisz ustawienie.

Poniższe zadanie jawnie żąda uprawnień `contents: write` i `pull-requests: write` . Pozostaw domyślne uprawnienia przepływu pracy repozytorium bez zmian. Jeśli zasady organizacji blokują tworzenie PR, poproś administratora o zatwierdzoną [GitHub App](#github-app-setup).

### Krok 3: Dodaj przepływ pracy

Utwórz plik `.github/workflows/co-op-translator.yml`:

```yaml
name: Co-op Translator

on:
  push:
    branches:
      - main

jobs:
  co-op-translator:
    runs-on: ubuntu-latest
    env:
      TARGET_LANGUAGES: "es fr de"

    permissions:
      contents: write
      pull-requests: write

    steps:
      - name: Checkout repository
        uses: actions/checkout@v4
        with:
          fetch-depth: 0

      - name: Set up Python
        uses: actions/setup-python@v7
        with:
          python-version: "3.11"

      - name: Install Co-op Translator
        run: |
          python -m pip install --upgrade pip
          pip install co-op-translator

      - name: Run Co-op Translator
        env:
          PYTHONIOENCODING: utf-8
          AZURE_OPENAI_API_KEY: ${{ secrets.AZURE_OPENAI_API_KEY }}
          AZURE_OPENAI_ENDPOINT: ${{ secrets.AZURE_OPENAI_ENDPOINT }}
          AZURE_OPENAI_MODEL_NAME: ${{ secrets.AZURE_OPENAI_MODEL_NAME }}
          AZURE_OPENAI_CHAT_DEPLOYMENT_NAME: ${{ secrets.AZURE_OPENAI_CHAT_DEPLOYMENT_NAME }}
          AZURE_OPENAI_API_VERSION: ${{ secrets.AZURE_OPENAI_API_VERSION }}
          OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
          OPENAI_ORG_ID: ${{ secrets.OPENAI_ORG_ID }}
          OPENAI_CHAT_MODEL_ID: ${{ secrets.OPENAI_CHAT_MODEL_ID }}
          OPENAI_BASE_URL: ${{ secrets.OPENAI_BASE_URL }}
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
          ANTHROPIC_MODEL: ${{ secrets.ANTHROPIC_MODEL }}
          ANTHROPIC_BASE_URL: ${{ secrets.ANTHROPIC_BASE_URL }}
        run: |
          translate -l "$TARGET_LANGUAGES" -md -y

      - name: Review Markdown translations
        run: |
          python - <<'PY'
          import os
          from co_op_translator.api import run_review

          run_review(
              language_codes=os.environ["TARGET_LANGUAGES"].split(),
              markdown=True,
              notebook=False,
              output_format="github",
          )
          PY

      - name: Create Pull Request with translations
        uses: peter-evans/create-pull-request@v5
        with:
          token: ${{ secrets.GITHUB_TOKEN }}
          commit-message: "Update translations via Co-op Translator"
          title: "Update translations via Co-op Translator"
          body: |
            This PR updates translations for recent changes to the main branch.
            Markdown structure, freshness, and local links were reviewed.
            Review translation wording before merging.

            Generated by Co-op Translator.
          branch: update-translations
          base: main
          labels: translation, automated-pr
          delete-branch: true
          add-paths: |
            translations/
```

Zmień `TARGET_LANGUAGES` na języki potrzebne w Twoim projekcie. Weryfikacja używa Python API do sprawdzania wyłącznie plików Markdown, tak samo jak krok tłumaczenia. Błąd tłumaczenia lub weryfikacji zatrzymuje zadanie przed utworzeniem PR. Przepływ pracy nie scala PR automatycznie. W przypadku dużych repozytoriów dodaj filtr `paths:` w sekcji `on.push` , aby przepływ pracy uruchamiał się tylko po zmianach w dokumentacji.

### Opcjonalnie: notatniki i obrazy

W przypadku notatników dodaj `-nb` do polecenia tłumaczenia i ustaw `notebook=True` w kroku weryfikacji. W przypadku tekstu na obrazach przekaż [wybór dostawcy i wymagane sekrety](#prerequisites) w kroku tłumaczenia w polu `env`, dodaj `-img` do polecenia, a także dodaj `translated_images/` do kroku PR w polu `add-paths`. Obejrzyj przetłumaczone obrazy; deterministyczna weryfikacja nie potwierdza poprawności tekstu na obrazach ani dokładności językowej.

## Konfiguracja GitHub App

Użyj zatwierdzonej GitHub App, jeśli Twoja organizacja wymaga tożsamości App lub jeśli wygenerowany PR ma wyzwalać kolejne etapy CI bez `GITHUB_TOKEN` kroku zatwierdzania. App nie omija zasad organizacji; administratorzy nadal kontrolują jej instalację i uprawnienia.

### Krok 1: Utwórz lub zainstaluj GitHub App

Jeśli to możliwe, użyj istniejącej aplikacji udostępnionej przez organizację albo utwórz aplikację z dostępem do odczytu i/zapisu do **Contents** oraz **Pull requests**. . Zainstaluj ją w repozytorium docelowym, uzyskując wymagane zatwierdzenie organizacji.

Zapisz:

- ID aplikacji
- Zawartość klucza prywatnego

Zapisz je jako sekrety repozytorium:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### Krok 2: Wygeneruj token App

Dodaj ten krok bezpośrednio przed istniejącym krokiem pull request. W przypadku szablonu README użyj tego samego warunku powodzenia, aby podgląd i nieudane tłumaczenia nie powodowały żądania tokenu App:

```yaml
      - name: Authenticate GitHub App
        id: generate_token
        if: ${{ !inputs.preview && steps.translate.outcome == 'success' && steps.review.outcome == 'success' }}
        uses: actions/create-github-app-token@v2
        with:
          app-id: ${{ secrets.GH_APP_ID }}
          private-key: ${{ secrets.GH_APP_PRIVATE_KEY }}
          permission-contents: write
          permission-pull-requests: write
```

Następnie zmień tylko dane wejściowe istniejącego kroku pull request w polu `token` na `${{ steps.generate_token.outputs.token }}`. Pozostaw bez zmian warunek powodzenia, gałąź, treść PR i `add-paths` . Domyślnie token jest ograniczony do bieżącego repozytorium. Jeśli dostosowujesz konfigurację standardową zamiast szablonu README, pomiń powyższy `if` : ten przepływ pracy używa domyślnego warunku powodzenia, więc tworzenie tokenu i PR następuje tylko po pomyślnym zakończeniu tłumaczenia i weryfikacji.

Zobacz oficjalną akcję [create-github-app-token](https://github.com/actions/create-github-app-token/tree/v2) — informacje o instalacji i uprawnieniach tokenu.

## Ograniczenia runnerów

Czas działania zadania na runnerach hostowanych przez GitHub jest ograniczony. Duże repozytoria lub wiele języków docelowych może przekroczyć ten limit.

W przypadku dużych zadań tłumaczeniowych:

- Tłumacz mniej języków w jednym uruchomieniu.
- Użyj flag treści, takich jak `-md`, `-nb`, lub `-img`.
- Użyj własnego runnera, jeśli rozmiar repozytorium lub opóźnienia modelu sprawiają, że hostowane runnery są zawodne.

## Weryfikacja w CI

Użyj `co-op-review` , gdy pull request ma weryfikować wygenerowane tłumaczenia bez wywoływania dostawców LLM lub Vision.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` to beta polecenie do deterministycznej weryfikacji. Jego kontrole i schemat danych wyjściowych mogą ulegać zmianom, ale zaprojektowano je z myślą o bezpiecznym użyciu w CI, ponieważ nie zapisuje plików ani nie wywołuje dostawców modeli.
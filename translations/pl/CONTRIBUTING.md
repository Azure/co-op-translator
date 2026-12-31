# Współtworzenie Co-op Translator

## Twoja pierwsza kontrybucja: bez programowania

Znasz jakiś język i zauważyłeś problem z tłumaczeniem? Możesz pomóc bez instalowania Pythona, konfigurowania API ani pisania promptu.

Otwórz [zgłoszenie opinii o tłumaczeniu](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml) i podaj:

1. Który język sprawdzasz?
2. Gdzie znalazłeś problem? Podaj link do dokumentu i sekcję.
3. Co zawiera tekst oryginalny, a co obecne tłumaczenie?
4. Co byś zmienił i dlaczego? Jeśli nie masz pewności, opisz, co jest niejasne.

Możesz też przejrzeć czyjąś sugestię: wyjaśnij, czy zachowuje ona znaczenie, podaj kontekst i wspomnij o różnicach regionalnych lub terminologicznych. Na początek wystarczy niewielki przykład. Korzystaj z publicznych fragmentów i nie dołączaj danych uwierzytelniających ani prywatnych dokumentów.

W przypadku poprawki sformułowania dotyczącej konkretnego kursu skorzystaj z procesu współtworzenia właściwego dla tego kursu. Powtarzające się problemy z tłumaczeniem, błędy struktury lub reguły językowe wielokrotnego użytku zgłaszaj tutaj, a zamiast kopiować całą dyskusję, podaj link do powiązanego zgłoszenia dotyczącego kursu. Jeśli nie masz pewności, napisz o tym — opiekunowie projektu pomogą określić zakres.

Zobacz [Współtworzenie ulepszeń językowych](docs/language-contributions.md) aby zapoznać się ze zgłoszeniem społeczności japońskiej i przykładem istniejącej reguły językowej. Zgłaszanie i recenzowanie przykładów to wartościowy wkład, nawet jeśli nie przesyłasz zmian w kodzie. Opiekunowie projektu powinni wspominać o zgłaszających i recenzentach, opisując wprowadzone poprawki.

## Umowa dotycząca pull requestów

Ten projekt zaprasza do współtworzenia i zgłaszania sugestii. W przypadku większości wkładów wymagane jest zaakceptowanie
Umowy licencyjnej współtwórcy (CLA) potwierdzającej, że masz prawo udzielić nam i faktycznie udzielasz nam
praw do wykorzystania Twojego wkładu. Szczegóły znajdziesz na stronie https://cla.opensource.microsoft.com.

Po przesłaniu pull requesta bot CLA automatycznie ustali, czy musisz dostarczyć
umowę CLA, i odpowiednio oznaczy PR (np. kontrola statusu, komentarz). Wystarczy postępować zgodnie z instrukcjami
podanymi przez bota. Wystarczy zrobić to raz w przypadku wszystkich repozytoriów korzystających z naszej umowy CLA.

## Konfiguracja środowiska programistycznego

Do skonfigurowania środowiska programistycznego dla tego projektu zalecamy użycie Poetry do zarządzania zależnościami. Używamy `pyproject.toml` do zarządzania zależnościami projektu, dlatego do ich instalacji należy użyć Poetry.

### Utworzenie środowiska wirtualnego

#### Użycie pip

```bash
python -m venv .venv
```

#### Użycie Poetry

Podczas instalowania zależności Poetry tworzy środowisko wirtualne projektu i zarządza nim:

```bash
poetry install
```

### Aktywowanie środowiska wirtualnego

#### Zarówno w przypadku pip, jak i Poetry

- Windows:

    ```bash
    .venv\Scripts\activate.bat
    ```

- Mac/Linux:

    ```bash
    source .venv/bin/activate
    ```

#### Użycie Poetry

```bash
poetry shell
```

### Instalowanie pakietu i wymaganych pakietów

#### Użycie Poetry (z pliku pyproject.toml)

```bash
poetry install
```

### Testowanie ręczne

Przed przesłaniem PR warto przetestować działanie tłumaczenia na rzeczywistej dokumentacji:

1. Utwórz katalog testowy w katalogu głównym:
    ```bash
    mkdir test_docs
    ```

2. Skopiuj do katalogu testowego dokumentację Markdown i obrazy, które chcesz przetłumaczyć. Na przykład:
    ```bash
    cp /path/to/your/docs/*.md test_docs/
    cp /path/to/your/images/*.png test_docs/
    ```

3. Zainstaluj pakiet lokalnie:
    ```bash
    pip install -e .
    ```

4. Uruchom Co-op Translator na dokumentach testowych:
    ```bash
    python -m co_op_translator --language-codes ko --root-dir test_docs
    ```

5. Sprawdź przetłumaczone pliki w `test_docs/translations` i `test_docs/translated_images` aby zweryfikować:
   - Jakość tłumaczenia
   - Poprawność komentarzy metadanych
   - Zachowanie oryginalnej struktury Markdown
   - Poprawne działanie linków i obrazów

Takie ręczne testowanie pomaga upewnić się, że zmiany dobrze sprawdzają się w rzeczywistych sytuacjach.

### Zmienne środowiskowe

1. Utwórz plik `.env` w katalogu głównym, kopiując dostarczony plik `.env.template` .
1. Uzupełnij zmienne środowiskowe zgodnie z instrukcjami.

> [!TIP]
>
> ### Dodatkowe opcje konfiguracji środowiska programistycznego
>
> Oprócz lokalnego uruchamiania projektu możesz też skorzystać z GitHub Codespaces lub VS Code Dev Containers jako alternatywnych środowisk programistycznych.
>
> #### GitHub Codespaces
>
> Możesz uruchomić te przykłady wirtualnie za pomocą GitHub Codespaces — nie są wymagane żadne dodatkowe ustawienia ani konfiguracja.
>
> Przycisk otworzy w przeglądarce instancję VS Code działającą w sieci:
>
> 1. Otwórz szablon (może to potrwać kilka minut):
>
>     [![Otwórz w GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/azure/co-op-translator)
>
> #### Lokalne uruchamianie za pomocą VS Code Dev Containers
>
> ⚠️ Ta opcja zadziała tylko wtedy, gdy do Docker Desktop przydzielono co najmniej 16 GB pamięci RAM. Jeśli masz mniej niż 16 GB pamięci RAM, możesz spróbować skorzystać z opcji [GitHub Codespaces](#github-codespaces) lub [skonfigurować środowisko lokalnie](#development-environment-setup).
>
> Podobną opcją są VS Code Dev Containers, które otworzą projekt w lokalnym VS Code przy użyciu rozszerzenia [Dev Containers](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers):
>
> 1. Uruchom Docker Desktop (zainstaluj go, jeśli nie jest jeszcze zainstalowany)
> 2. Otwórz projekt:
>
>    [![Otwórz w Dev Containers](https://img.shields.io/static/v1?style=for-the-badge&label=Dev%20Containers&message=Open&color=blue&logo=visualstudiocode)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/azure/co-op-translator)


### Styl kodu

Używamy [Black](https://github.com/psf/black) jako narzędzia do formatowania kodu Python, aby zachować spójny styl kodu w całym projekcie. Black to bezkompromisowy formatter, który automatycznie formatuje kod Python zgodnie ze stylem Black.

W przypadku modułów ponownie eksportujących pakiety, takich jak `__init__.py`, preferuj jawne importy i jawną `__all__` listę zamiast importów wieloznacznych.

#### Konfiguracja

Konfigurację Black określono w naszym pliku `pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
```

#### Instalowanie Black

Black można zainstalować za pomocą Poetry ((zalecane)) lub pip:

##### Użycie Poetry

Black jest instalowany automatycznie podczas konfigurowania środowiska programistycznego:
```bash
poetry install
```

##### Użycie pip

Jeśli używasz pip, możesz zainstalować Black bezpośrednio:
```bash
pip install black
```

#### Używanie Black

##### Z Poetry

1. Sformatuj wszystkie pliki Python w projekcie:
    ```bash
    poetry run black .
    ```

2. Sformatuj określony plik lub katalog:
    ```bash
    poetry run black path/to/file_or_directory
    ```

##### Z pip

1. Sformatuj wszystkie pliki Python w projekcie:
    ```bash
    black .
    ```

2. Sformatuj określony plik lub katalog:
    ```bash
    black path/to/file_or_directory
    ```

> [!TIP]
> Zalecamy skonfigurowanie edytora tak, aby automatycznie formatował kod za pomocą Black przy zapisywaniu pliku. Większość nowoczesnych edytorów obsługuje tę funkcję za pomocą rozszerzeń lub wtyczek.

## Uruchamianie Co-op Translator

Aby uruchomić Co-op Translator w swoim środowisku za pomocą Poetry, wykonaj następujące kroki:

1. Przejdź do katalogu, w którym chcesz przeprowadzić testy tłumaczenia, albo utwórz tymczasowy katalog testowy.

2. Wykonaj następujące polecenie. Zastąp `-l ko` kodem języka, na który chcesz tłumaczyć. Flaga `-d` włącza tryb debugowania.

    ```bash
    poetry run co-op-translator translate -l ko -d
    ```

> [!NOTE]
> Upewnij się, że środowisko Poetry jest aktywne (poetry shell) przed uruchomieniem polecenia.

## Dodawanie nowego języka

Zapraszamy do współtworzenia obsługi nowych języków. Przed otwarciem PR wykonaj poniższe kroki, aby ułatwić jego sprawne zrecenzowanie.

1. Dodaj język do mapowania czcionek
   - Edytuj `src/co_op_translator/fonts/font_language_mappings.yml`
   - Dodaj wpis zawierający:
     - `code`: kod języka w formacie zbliżonym do ISO (np. `vi`)
     - `name`: czytelną dla użytkownika nazwę wyświetlaną
     - `font`: czcionkę dołączoną do `src/co_op_translator/fonts/` obsługującą dany system pisma
     - `rtl`: `true` jeśli tekst jest pisany od prawej do lewej; w przeciwnym razie `false`

2. Dołącz wymagane pliki czcionek (jeśli są potrzebne)
   - Jeśli potrzebna jest nowa czcionka, sprawdź, czy jej licencja pozwala na rozpowszechnianie jako oprogramowania open source
   - Dodaj plik czcionki do `src/co_op_translator/fonts/`

3. Weryfikacja lokalna
   - Uruchom tłumaczenie niewielkiej próbki (odpowiednio dla Markdown, obrazów i notatników)
   - Sprawdź, czy wynik jest poprawnie renderowany, w tym czcionki i układ RTL, jeśli ma zastosowanie

4. Zaktualizuj dokumentację
   - Upewnij się, że język pojawia się w `docs/supported-languages.md`
   - Nie trzeba wprowadzać zmian w `docs/readme-languages-template.md` — jest generowany na podstawie listy obsługiwanych języków

5. Otwórz PR
   - Opisz dodany język i wszelkie kwestie związane z licencją/czcionki
   - Jeśli to możliwe, dołącz zrzuty ekranu wyrenderowanych wyników

Przykładowy wpis YAML:

```yaml
new_lang(code):
  name: "New Language"
  font: "NotoSans-Medium.ttf"
  rtl: false
```

### Przetestuj nowy język

Możesz przetestować nowy język, uruchamiając następujące polecenie:

```bash
# Create and activate a virtual environment
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
# Install the development package
pip install -e .
# Run the translation
translate -l "new_lang"
```

## Opiekunowie projektu

### Format komunikatów commitów i strategia scalania

Aby zapewnić spójność i czytelność historii commitów projektu, stosujemy określony format komunikatów commitów **dla końcowego komunikatu commita** przy użyciu strategii **Squash and Merge** .

Po scaleniu (PR) poszczególne commity zostaną połączone w jeden commit. Końcowy komunikat commita powinien mieć poniższy format, aby historia pozostała przejrzysta i spójna.

#### Format komunikatu commita (przy użyciu Squash and Merge)

W komunikatach commitów stosujemy następujący format:

```bash
<type>: <description> (#<PR number>)
```

- **typ**: Określa kategorię commita. Używamy następujących typów:
  - `Docs`: aktualizacje dokumentacji.
  - `Build`: zmiany związane z systemem kompilacji lub zależnościami, w tym aktualizacje plików konfiguracyjnych, przepływów pracy CI lub pliku Dockerfile.
  - `Core`: zmiany podstawowych funkcji lub możliwości projektu, zwłaszcza dotyczące plików w katalogu `src/co_op_translator/core` .

- **opis**: Zwięzłe podsumowanie zmiany.
- **numer PR**: Numer pull requesta powiązanego z commitem.

**Przykłady**:

- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

> [!NOTE]
> Obecnie prefiksy **`Docs`**, **`Core`**, i **`Build`** są automatycznie dodawane do tytułów PR na podstawie etykiet przypisanych do zmodyfikowanego kodu źródłowego. Jeśli przypisano prawidłową etykietę, zwykle nie trzeba ręcznie aktualizować tytułu PR. Wystarczy sprawdzić, czy wszystko się zgadza i czy prefiks został wygenerowany prawidłowo.

#### Strategia scalania

Stosujemy strategię **Squash and Merge** jako domyślną strategię scalania pull requestów. Dzięki niej komunikaty commitów są zgodne z naszym formatem, nawet jeśli poszczególne commity nie są.

**Powody**:

- Przejrzysta, liniowa historia projektu.
- Spójność komunikatów commitów.
- Mniej szumu wynikającego z drobnych commitów (np. „poprawka literówki”).

Podczas scalania upewnij się, że końcowy komunikat commita jest zgodny z opisanym powyżej formatem.

**Przykład użycia Squash and Merge**
Jeśli PR zawiera następujące commity:

- `fix typo`
- `update README`
- `adjust formatting`

należy połączyć je w jeden commit:
`Docs: Improve documentation clarity and formatting (#65)`

### Proces wydawania wersji

W tej sekcji opisano najprostszy sposób publikowania nowej wersji Co-op Translator przez opiekunów projektu.

#### 1. Zwiększ numer wersji w pliku `pyproject.toml`

1. Wybierz numer kolejnej wersji (stosujemy wersjonowanie semantyczne: `MAJOR.MINOR.PATCH`).
2. Edytuj plik `pyproject.toml` i zaktualizuj pole `version` w sekcji `[tool.poetry]`.
3. Otwórz osobny pull request, który zmienia wyłącznie wersję (oraz wszelkie automatycznie aktualizowane pliki blokad/metadanych, jeśli występują).
4. Po recenzji użyj strategii **Squash and Merge** i upewnij się, że końcowy komunikat commita jest zgodny z opisanym powyżej formatem.

#### 2. Utwórz wydanie GitHub

Przed pierwszą zaufaną publikacją z tego repozytorium skonfiguruj dla projektu PyPI Trusted Publishing, aby przepływ pracy GitHub Actions mógł wymienić tożsamość GitHub OIDC na możliwość przesłania pakietu do PyPI. Rozwiązanie to zastępuje tokeny API przypisane do repozytorium w przepływie pracy publikowania.

1. Przejdź na stronę repozytorium GitHub i otwórz sekcję **Releases** → **Utwórz szkic nowego wydania**.
2. Utwórz nowy tag (na przykład `v0.13.0`) z gałęzi `main` .
3. Ustaw tytuł wydania na tę samą wersję (na przykład `v0.13.0`).
4. Kliknij **Generate release notes** aby automatycznie wypełnić dziennik zmian.
5. Opcjonalnie edytuj tekst (na przykład, aby wyróżnić nowo obsługiwane języki lub ważne zmiany).
6. Opublikuj wydanie.
7. Upewnij się, że przepływ pracy publikowania do PyPI zakończył się powodzeniem, a nowy pakiet pojawił się na stronie projektu.
# Repozytoria Microsoft Beginners

Ta strona jest przeznaczona dla opiekunów repozytoriów Microsoft „For Beginners”, które korzystają ze wspólnej sekcji README „Other Courses”.

Większość użytkowników Co-op Translator nie potrzebuje tej strony.

## Automatyczna synchronizacja sekcji Other Courses

Dodaj te znaczniki wokół sekcji „Other Courses” w pliku README:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

Za każdym razem, gdy Co-op Translator jest uruchamiany za pomocą CLI lub GitHub Actions, zastępuje zawartość między znacznikami szablonem dołączonym do pakietu.

## Aktualizowanie wspólnego szablonu

Źródło szablonu znajduje się pod adresem:

```text
src/co_op_translator/templates/other_courses.md
```

Aby zaktualizować wspólną zawartość:

1. Edytuj szablon.
2. Utwórz pull request do Co-op Translator.
3. Po opublikowaniu zmiany uruchom Co-op Translator w repozytorium docelowym.

## Informacja o płytkim klonowaniu

Klonowanie dużych repozytoriów kursów może być kosztowne, jeśli zawierają wiele przetłumaczonych materiałów. Możesz dodać tę informację do wygenerowanych sekcji językowych:

```markdown
> **Prefer to Clone Locally?**
>
> This repository includes many language translations, which can significantly increase download size. To clone without translations, use sparse checkout:
>
> ```bash
> git clone --filter=blob:none --sparse https://github.com/org/repo.git
> cd repo
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
```
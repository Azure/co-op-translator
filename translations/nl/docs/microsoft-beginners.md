# Microsoft Beginners-repositories

Deze pagina is bedoeld voor beheerders van Microsoft-repositories voor "For Beginners" die de gedeelde README-sectie "Other Courses" gebruiken.

De meeste gebruikers van Co-op Translator hebben deze pagina niet nodig.

## De sectie Other Courses automatisch synchroniseren

Voeg deze markeringen toe rond de sectie "Other Courses" in je README:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

Elke keer dat Co-op Translator via de CLI of GitHub Actions wordt uitgevoerd, vervangt het de inhoud tussen de markeringen door de meegeleverde sjabloon.

## De gedeelde sjabloon bijwerken

De bron van de sjabloon staat hier:

```text
src/co_op_translator/templates/other_courses.md
```

De gedeelde inhoud bijwerken:

1. Bewerk de sjabloon.
2. Dien een pull request in bij Co-op Translator.
3. Voer Co-op Translator uit in de doelrepository nadat de wijziging is uitgebracht.

## Advies over sparse checkout

Grote cursusrepositories kunnen veel schijfruimte kosten om te klonen wanneer ze veel vertaalde uitvoerbestanden bevatten. Je kunt dit advies opnemen in gegenereerde taalsecties:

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
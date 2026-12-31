# Microsoft-repositorier for nybegynnere

Denne siden er for vedlikeholdere av Microsoft-repositorier for «For Beginners» som bruker den delte README-delen «Other Courses».

De fleste brukere av Co-op Translator trenger ikke denne siden.

## Automatisk synkronisering av delen Other Courses

Legg til disse markørene rundt delen «Other Courses» i README-filen:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

Hver gang Co-op Translator kjøres via CLI eller GitHub Actions, erstattes innholdet mellom markørene med den inkluderte malen.

## Oppdater den delte malen

Kilden til malen ligger her:

```text
src/co_op_translator/templates/other_courses.md
```

Slik oppdaterer du det delte innholdet:

1. Rediger malen.
2. Åpne en pull-forespørsel til Co-op Translator.
3. Når endringen er utgitt, kjører du Co-op Translator i mållageret.

## Veiledning om sparsomme utsjekkinger

Store kurslagre kan bli kostbare å klone når de inneholder mange oversatte utdata. Du kan inkludere denne veiledningen i genererte språkseksjoner:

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
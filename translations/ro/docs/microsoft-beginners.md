# Depozitele Microsoft pentru începători

Această pagină este destinată celor care întrețin depozitele Microsoft „For Beginners” care folosesc secțiunea partajată „Other Courses” din README.

Majoritatea utilizatorilor Co-op Translator nu au nevoie de această pagină.

## Sincronizarea automată a secțiunii Other Courses

Adăugați acești marcatori în jurul secțiunii „Other Courses” din README:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

De fiecare dată când Co-op Translator rulează prin CLI sau GitHub Actions, înlocuiește conținutul dintre marcatori cu șablonul inclus în pachet.

## Actualizarea șablonului partajat

Sursa șablonului se află la:

```text
src/co_op_translator/templates/other_courses.md
```

Pentru a actualiza conținutul partajat:

1. Editați șablonul.
2. Deschideți o solicitare de extragere către Co-op Translator.
3. După lansarea modificării, rulați Co-op Translator în depozitul țintă.

## Recomandare privind Sparse Checkout

Clonarea depozitelor mari de cursuri poate deveni costisitoare atunci când acestea includ numeroase rezultate traduse. Puteți include această recomandare în secțiunile generate pentru limbi:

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
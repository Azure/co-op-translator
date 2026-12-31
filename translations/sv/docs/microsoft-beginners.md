# Microsofts nybörjararkiv

Den här sidan är avsedd för underhållsansvariga för Microsofts ”For Beginners”-arkiv som använder det gemensamma README-avsnittet ”Other Courses”.

De flesta användare av Co-op Translator behöver inte den här sidan.

## Synkronisera avsnittet Other Courses automatiskt

Lägg till dessa markörer runt avsnittet ”Other Courses” i din README:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

Varje gång Co-op Translator körs via CLI eller GitHub Actions ersätter det innehållet mellan markörerna med den paketerade mallen.

## Uppdatera den gemensamma mallen

Mallens källfil finns här:

```text
src/co_op_translator/templates/other_courses.md
```

Så här uppdaterar du det gemensamma innehållet:

1. Redigera mallen.
2. Skapa en pull-begäran till Co-op Translator.
3. När ändringen har släppts kör du Co-op Translator i målargivet.

## Information om sparse checkout

Stora kursarkiv kan bli kostsamma att klona när de innehåller många översatta utdata. Du kan inkludera den här informationen i genererade språkavsnitt:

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
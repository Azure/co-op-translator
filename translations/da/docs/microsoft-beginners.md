# Microsofts repositories for begyndere

Denne side er til vedligeholdere af Microsofts repositories for »For Beginners«, som bruger den delte README-sektion »Andre kurser«.

De fleste brugere af Co-op Translator har ikke brug for denne side.

## Synkroniser automatisk sektionen Andre kurser

Tilføj disse markører omkring sektionen »Andre kurser« i din README:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

Hver gang Co-op Translator køres via CLI eller GitHub Actions, erstatter den indholdet mellem markørerne med den pakkede skabelon.

## Opdater den delte skabelon

Skabelonkilden findes her:

```text
src/co_op_translator/templates/other_courses.md
```

Sådan opdaterer du det delte indhold:

1. Rediger skabelonen.
2. Opret en pull request til Co-op Translator.
3. Når ændringen er udgivet, skal du køre Co-op Translator i målrepositoryet.

## Vejledning om sparse checkout

Store kursusrepositories kan være dyre at klone, når de indeholder mange oversatte outputfiler. Du kan inkludere denne vejledning i genererede sprogsektioner:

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
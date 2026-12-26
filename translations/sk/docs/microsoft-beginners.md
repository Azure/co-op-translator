# Úložiská Microsoft Beginners

Táto stránka je určená správcom úložísk Microsoft „For Beginners“, ktoré používajú spoločnú sekciu README „Other Courses“.

Väčšina používateľov Co-op Translator túto stránku nepotrebuje.

## Automatická synchronizácia sekcie Other Courses

Pridajte tieto značky okolo sekcie „Other Courses“ v súbore README:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

Pri každom spustení Co-op Translator cez CLI alebo GitHub Actions nahradí obsah medzi značkami šablónou zahrnutou v balíku.

## Aktualizácia zdieľanej šablóny

Zdroj šablóny sa nachádza na adrese:

```text
src/co_op_translator/templates/other_courses.md
```

Ak chcete aktualizovať zdieľaný obsah:

1. Upravte šablónu.
2. Otvorte pull request do Co-op Translator.
3. Po vydaní zmeny spustite Co-op Translator v cieľovom úložisku.

## Upozornenie týkajúce sa riedkeho checkoutu

Klonovanie veľkých kurzových úložísk môže byť náročné, ak obsahujú veľa preložených výstupov. Toto upozornenie môžete zahrnúť do generovaných jazykových sekcií:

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
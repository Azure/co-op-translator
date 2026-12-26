# „Microsoft Beginners“ saugyklos

Šis puslapis skirtas „Microsoft For Beginners“ saugyklų, kuriose naudojamas bendrinamas README skyrius „Kiti kursai“, prižiūrėtojams.

Daugumai „Co-op Translator“ naudotojų šio puslapio nereikia.

## Automatinis skyriaus „Kiti kursai“ sinchronizavimas

Įtraukite šiuos žymeklius aplink README skyrių „Kiti kursai“:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

Kiekvieną kartą, kai „Co-op Translator“ paleidžiamas per CLI arba „GitHub Actions“, jis pakeičia tarp žymeklių esantį turinį įtrauktu šablonu.

## Bendrinamo šablono atnaujinimas

Šablono šaltinis yra čia:

```text
src/co_op_translator/templates/other_courses.md
```

Norėdami atnaujinti bendrinamą turinį:

1. Redaguokite šabloną.
2. Pateikite „Co-op Translator“ ištraukimo užklausą.
3. Kai pakeitimas bus išleistas, paleiskite „Co-op Translator“ tikslinėje saugykloje.

## Įspėjimas dėl „Sparse Checkout“

Dideles kursų saugyklas gali būti brangu klonuoti, jei jose yra daug išverstų rezultatų. Šį įspėjimą galite įtraukti į sugeneruotų kalbų skyrius.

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
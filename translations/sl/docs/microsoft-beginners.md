# Microsoftovi repozitoriji »For Beginners«

Ta stran je namenjena vzdrževalcem Microsoftovih repozitorijev »For Beginners«, ki uporabljajo skupni razdelek »Other Courses« v README.

Večina uporabnikov Co-op Translatorja te strani ne potrebuje.

## Samodejna sinhronizacija razdelka Other Courses

Okoli razdelka »Other Courses« v README dodajte te označevalnike:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

Ob vsakem zagonu Co-op Translatorja prek CLI-ja ali GitHub Actions se vsebina med označevalniki zamenja s priloženo predlogo.

## Posodobitev skupne predloge

Vir predloge je na voljo na naslovu:

```text
src/co_op_translator/templates/other_courses.md
```

Skupno vsebino posodobite tako:

1. Uredite predlogo.
2. Odprite zahtevo za združitev sprememb v Co-op Translator.
3. Ko je sprememba izdana, zaženite Co-op Translator v ciljnem repozitoriju.

## Opozorilo glede delnega izpisa

Kloniranje obsežnih repozitorijev tečajev je lahko drago, če vsebujejo veliko prevedenih izhodnih datotek. To opozorilo lahko vključite v ustvarjene jezikovne razdelke:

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
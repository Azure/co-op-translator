# Mga Repository ng Microsoft Beginners

Para ang pahinang ito sa mga tagapangasiwa ng mga repository ng Microsoft "For Beginners" na gumagamit ng ibinahaging seksyong "Other Courses" sa README.

Hindi kailangan ng pahinang ito ng karamihan sa mga gumagamit ng Co-op Translator.

## Awtomatikong I-sync ang Seksyong Other Courses

Idagdag ang mga marker na ito sa paligid ng seksyong "Other Courses" sa iyong README:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

Sa tuwing tatakbo ang Co-op Translator gamit ang CLI o GitHub Actions, papalitan nito ang nilalaman sa pagitan ng mga marker ng naka-package na template.

## I-update ang Ibinahaging Template

Matatagpuan ang pinagmulan ng template sa:

```text
src/co_op_translator/templates/other_courses.md
```

Para i-update ang ibinahaging nilalaman:

1. I-edit ang template.
2. Magbukas ng pull request sa Co-op Translator.
3. Pagkatapos ilabas ang pagbabago, patakbuhin ang Co-op Translator sa target na repository.

## Paalala tungkol sa Sparse Checkout

Maaaring magastos ang pag-clone ng malalaking repository ng kurso kapag marami itong kasamang isinaling output. Maaari mong isama ang paalalang ito sa mga nabuong seksyon ng wika:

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
# Hazina za Microsoft Beginners

Ukurasa huu ni wa wasimamizi wa hazina za Microsoft "For Beginners" zinazotumia sehemu ya README ya pamoja ya "Other Courses".

Watumiaji wengi wa Co-op Translator hawahitaji ukurasa huu.

## Sawazisha Sehemu ya Other Courses Kiotomatiki

Ongeza alama hizi kuzunguka sehemu ya "Other Courses" katika README yako:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

Kila mara Co-op Translator inapotekelezwa kupitia CLI au GitHub Actions, hubadilisha maudhui yaliyo kati ya alama hizo kwa kiolezo kilichojumuishwa kwenye kifurushi.

## Sasisha Kiolezo cha Pamoja

Chanzo cha kiolezo kinapatikana hapa:

```text
src/co_op_translator/templates/other_courses.md
```

Ili kusasisha maudhui ya pamoja:

1. Hariri kiolezo.
2. Fungua ombi la kuvuta (pull request) kwa Co-op Translator.
3. Baada ya mabadiliko kutolewa, endesha Co-op Translator katika hazina lengwa.

## Tahadhari kuhusu Sparse Checkout

Hazina kubwa za kozi zinaweza kuwa ghali kuzikloni zinapojumuisha matokeo mengi yaliyotafsiriwa. Unaweza kujumuisha tahadhari hii katika sehemu za lugha zinazozalishwa:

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
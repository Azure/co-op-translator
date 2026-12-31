# Microsofti algajate repositooriumid

See leht on mõeldud Microsofti „For Beginners” repositooriumide hooldajatele, kes kasutavad ühist „Other Courses” README-jaotist.

Enamik Co-op Translatori kasutajaid ei vaja seda lehte.

## Jaotise Other Courses automaatne sünkroonimine

Lisa need markerid oma README-s jaotise „Other Courses” ümber:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

Iga kord, kui Co-op Translator käivitatakse CLI kaudu või GitHub Actionsis, asendab see markerite vahelise sisu kaasasoleva malliga.

## Ühise malli värskendamine

Malli lähtekood asub siin:

```text
src/co_op_translator/templates/other_courses.md
```

Ühise sisu värskendamiseks:

1. Muuda malli.
2. Ava Co-op Translatori jaoks tõmbetaotlus.
3. Pärast muudatuse avaldamist käivita Co-op Translator sihtrepositooriumis.

## Märkus hõreda väljavõtte kohta

Suuri kursusehoidlaid võib olla kulukas kloonida, kui need sisaldavad palju tõlgitud väljundeid. Selle märkuse võid lisada loodavatesse keelejaotistesse:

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
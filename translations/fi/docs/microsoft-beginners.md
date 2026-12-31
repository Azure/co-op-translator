# Microsoftin aloittelijarepositoriot

Tämä sivu on tarkoitettu Microsoftin "For Beginners" -repositorioiden ylläpitäjille, jotka käyttävät jaettua "Other Courses" README-osiota.

Useimmat Co-op Translatorin käyttäjät eivät tarvitse tätä sivua.

## Synkronoi Other Courses -osio automaattisesti

Lisää nämä merkit README-tiedoston "Other Courses" -osion ympärille:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

Aina kun Co-op Translator suoritetaan CLI:n tai GitHub Actionsin kautta, se korvaa merkkien välisen sisällön paketoidulla mallipohjalla.

## Päivitä jaettu mallipohja

Mallipohjan lähdekoodi sijaitsee osoitteessa:

```text
src/co_op_translator/templates/other_courses.md
```

Jaetun sisällön päivittäminen:

1. Muokkaa mallipohjaa.
2. Avaa pull request Co-op Translatoriin.
3. Kun muutos on julkaistu, suorita Co-op Translator kohderepositoriossa.

## Osittaisen uloskuittauksen huomautus

Suurten kurssirepositorioiden kloonaaminen voi tulla kalliiksi, jos ne sisältävät paljon käännettyjä tuotoksia. Voit sisällyttää tämän huomautuksen luotaviin kieliosioihin:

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
# Microsoftova spremišta For Beginners

Ova je stranica namijenjena održavateljima Microsoftovih spremišta „For Beginners” koja upotrebljavaju zajednički odjeljak README-a „Other Courses”.

Većini korisnika Co-op Translatora ova stranica nije potrebna.

## Automatska sinkronizacija odjeljka Other Courses

Dodajte ove oznake oko odjeljka „Other Courses” u README-u:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

Svaki put kada se Co-op Translator pokrene putem CLI-ja ili u sklopu GitHub Actionsa, zamjenjuje sadržaj između oznaka upakiranim predloškom.

## Ažuriranje zajedničkog predloška

Izvorni predložak nalazi se na:

```text
src/co_op_translator/templates/other_courses.md
```

Da biste ažurirali zajednički sadržaj:

1. Uredite predložak.
2. Otvorite zahtjev za povlačenje (pull request) za Co-op Translator.
3. Nakon objave promjene pokrenite Co-op Translator u ciljnom spremištu.

## Napomena o sparse checkoutu

Velika spremišta tečajeva mogu zahtijevati mnogo resursa za kloniranje ako sadrže mnogo prevedenih izlaznih datoteka. Ovu napomenu možete uključiti u generirane jezične odjeljke:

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
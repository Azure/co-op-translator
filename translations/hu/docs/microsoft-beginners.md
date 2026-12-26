# Microsoft kezdőknek szóló tárházai

Ez az oldal azoknak a Microsoft „For Beginners” tárházaknak a karbantartói számára készült, amelyek a megosztott „Other Courses” README-szakaszt használják.

A Co-op Translator legtöbb felhasználójának nincs szüksége erre az oldalra.

## Az „Other Courses” szakasz automatikus szinkronizálása

Helyezze el ezeket a jelölőket a README „Other Courses” szakasza körül:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

A Co-op Translator minden CLI-n vagy GitHub Actionsön keresztüli futtatásakor a jelölők közötti tartalmat a csomagban található sablonra cseréli.

## A megosztott sablon frissítése

A sablon forrása itt található:

```text
src/co_op_translator/templates/other_courses.md
```

A megosztott tartalom frissítéséhez:

1. Szerkessze a sablont.
2. Nyisson pull requestet a Co-op Translatorhoz.
3. A módosítás kiadása után futtassa a Co-op Translator programot a céladattárban.

## Tájékoztató a Sparse Checkout használatáról

A nagy tanfolyami tárházak klónozása költségessé válhat, ha sok lefordított kimenetet tartalmaznak. Ezt a tájékoztatót felveheti a létrehozott nyelvi szakaszokba:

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
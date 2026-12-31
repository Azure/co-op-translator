# Úložiště Microsoft For Beginners

Tato stránka je určena správcům úložišť Microsoft „For Beginners“, která používají sdílenou sekci README „Další kurzy“.

Většina uživatelů Co-op Translator tuto stránku nepotřebuje.

## Automatická synchronizace sekce Další kurzy

Do README přidejte kolem sekce „Další kurzy“ tyto značky:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

Při každém spuštění Co-op Translatoru přes CLI nebo GitHub Actions nahradí obsah mezi značkami přibalenou šablonou.

## Aktualizace sdílené šablony

Zdroj šablony se nachází na adrese:

```text
src/co_op_translator/templates/other_courses.md
```

Sdílený obsah aktualizujete takto:

1. Upravte šablonu.
2. Otevřete pull request do Co-op Translatoru.
3. Po vydání změny spusťte Co-op Translator v cílovém úložišti.

## Upozornění k částečnému checkoutu

Klonování rozsáhlých úložišť kurzů může být nákladné, pokud obsahují mnoho přeložených výstupů. Toto upozornění můžete zahrnout do generovaných jazykových sekcí:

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
# Microsoft-Beginners-Repositories

Diese Seite richtet sich an Maintainer von Microsoft-„For Beginners“-Repositories, die den gemeinsamen README-Abschnitt „Other Courses“ verwenden.

Die meisten Nutzer von Co-op Translator benötigen diese Seite nicht.

## Abschnitt „Other Courses“ automatisch synchronisieren

Füge diese Marker um den Abschnitt „Other Courses“ in deiner README-Datei ein:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

Bei jedem Lauf von Co-op Translator über die CLI oder GitHub Actions wird der Inhalt zwischen den Markern durch die mitgelieferte Vorlage ersetzt.

## Die gemeinsame Vorlage aktualisieren

Der Quelltext der Vorlage befindet sich hier:

```text
src/co_op_translator/templates/other_courses.md
```

So aktualisierst du die gemeinsamen Inhalte:

1. Bearbeite die Vorlage.
2. Erstelle einen Pull Request für Co-op Translator.
3. Führe Co-op Translator nach der Veröffentlichung der Änderung im Ziel-Repository aus.

## Hinweis zu Sparse Checkout

Große Kurs-Repositories können beim Klonen viel Aufwand verursachen, wenn sie zahlreiche übersetzte Ausgaben enthalten. Du kannst diesen Hinweis in generierte Sprachabschnitte aufnehmen:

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
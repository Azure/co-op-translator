# Repository Microsoft per principianti

Questa pagina è destinata ai manutentori dei repository Microsoft «For Beginners» che usano la sezione README condivisa «Other Courses».

La maggior parte degli utenti di Co-op Translator non ha bisogno di questa pagina.

## Sincronizzare automaticamente la sezione Other Courses

Aggiungi questi marcatori intorno alla sezione «Other Courses» nel tuo README:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

Ogni volta che Co-op Translator viene eseguito tramite CLI o GitHub Actions, sostituisce il contenuto compreso tra i marcatori con il modello incluso nel pacchetto.

## Aggiornare il modello condiviso

Il modello si trova in:

```text
src/co_op_translator/templates/other_courses.md
```

Per aggiornare il contenuto condiviso:

1. Modifica il modello.
2. Apri una pull request per Co-op Translator.
3. Dopo il rilascio della modifica, esegui Co-op Translator nel repository di destinazione.

## Avviso sul checkout parziale

I repository di corsi di grandi dimensioni possono richiedere molto tempo per essere clonati quando includono numerosi output tradotti. Puoi includere questo avviso nelle sezioni delle lingue generate:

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
# Хранилища на Microsoft „For Beginners“

Тази страница е предназначена за поддържащите хранилищата на Microsoft „For Beginners“, които използват споделения раздел „Other Courses“ във файла README.

Повечето потребители на Co-op Translator не се нуждаят от тази страница.

## Автоматично синхронизиране на раздела Other Courses

Добавете тези маркери около раздела „Other Courses“ във вашия файл README:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

Всеки път, когато Co-op Translator се изпълнява чрез CLI или GitHub Actions, той заменя съдържанието между маркерите с включения шаблон.

## Актуализиране на споделения шаблон

Изходният код на шаблона се намира тук:

```text
src/co_op_translator/templates/other_courses.md
```

За да актуализирате споделеното съдържание:

1. Редактирайте шаблона.
2. Отворете заявка за сливане към Co-op Translator.
3. След като промяната бъде публикувана, изпълнете Co-op Translator в целевото хранилище.

## Съвет относно частичното извличане

Клонирането на големи хранилища на курсове може да отнеме много ресурси, когато включват множество преведени резултати. Можете да включите този съвет в генерираните езикови раздели:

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
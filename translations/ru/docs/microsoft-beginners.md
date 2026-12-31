# Репозитории Microsoft для начинающих

Эта страница предназначена для сопровождающих репозиториев Microsoft «For Beginners», в которых используется общий раздел README «Other Courses».

Большинству пользователей Co-op Translator эта страница не нужна.

## Автоматическая синхронизация раздела Other Courses

Добавьте эти маркеры вокруг раздела «Other Courses» в README:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

Каждый раз, когда Co-op Translator запускается через CLI или GitHub Actions, он заменяет содержимое между маркерами шаблоном из пакета.

## Обновление общего шаблона

Исходный код шаблона находится по адресу:

```text
src/co_op_translator/templates/other_courses.md
```

Чтобы обновить общий контент:

1. Отредактируйте шаблон.
2. Откройте запрос на включение изменений в Co-op Translator.
3. После выпуска изменения запустите Co-op Translator в целевом репозитории.

## Предупреждение о sparse checkout

Крупные репозитории курсов может быть дорого клонировать, если в них содержится много переведённых файлов. Вы можете добавить это предупреждение в создаваемые языковые разделы:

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
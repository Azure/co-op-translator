# Репозиторії Microsoft для початківців

Ця сторінка призначена для супроводжувачів репозиторіїв Microsoft «Для початківців», у яких використовується спільний розділ README «Інші курси».

Більшості користувачів Co-op Translator ця сторінка не потрібна.

## Автоматична синхронізація розділу «Інші курси»

Додайте ці маркери навколо розділу «Інші курси» у своєму README:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

Щоразу, коли Co-op Translator запускається через CLI або GitHub Actions, він замінює вміст між маркерами шаблоном із пакета.

## Оновлення спільного шаблону

Вихідний файл шаблону розташовано тут:

```text
src/co_op_translator/templates/other_courses.md
```

Щоб оновити спільний вміст:

1. Відредагуйте шаблон.
2. Створіть pull request до Co-op Translator.
3. Після випуску змін запустіть Co-op Translator у цільовому репозиторії.

## Примітка щодо часткового клонування

Клонування великих репозиторіїв курсів може бути затратним, якщо вони містять багато перекладених матеріалів. Ви можете додати цю примітку до згенерованих мовних розділів:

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
# Microsoft репозиторијуми за почетнике

Ова страница је намењена одржаваоцима Microsoft репозиторијума „For Beginners“ који користе заједнички одељак „Other Courses“ у датотеци README.

Већини корисника Co-op Translator-а ова страница није потребна.

## Аутоматска синхронизација одељка „Other Courses“

Додајте ове маркере око одељка „Other Courses“ у датотеци README:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

Сваки пут када се Co-op Translator покрене преко CLI-ја или GitHub Actions-а, замењује садржај између маркера упакованим шаблоном.

## Ажурирање заједничког шаблона

Изворни шаблон се налази на адреси:

```text
src/co_op_translator/templates/other_courses.md
```

Да бисте ажурирали заједнички садржај:

1. Измените шаблон.
2. Отворите захтев за спајање за Co-op Translator.
3. Када измена буде објављена, покрените Co-op Translator у циљном репозиторијуму.

## Напомена о делимичном преузимању

Клонирање великих репозиторијума курсева може бити скупо ако садрже много преведених излаза. Ову напомену можете да укључите у генерисане језичке одељке:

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
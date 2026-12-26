# Repositorios de Microsoft para principiantes

Esta página está dirigida a quienes mantienen repositorios de Microsoft «For Beginners» que usan la sección compartida «Otros cursos» del README.

La mayoría de los usuarios de Co-op Translator no necesitan esta página.

## Sincronizar automáticamente la sección «Otros cursos»

Añade estos marcadores alrededor de la sección «Otros cursos» en tu README:

```markdown
<!-- CO-OP TRANSLATOR OTHER COURSES START -->
<!-- The content between START and END is auto-generated. Do not edit manually. -->
<!-- CO-OP TRANSLATOR OTHER COURSES END -->
```

Cada vez que Co-op Translator se ejecuta desde la CLI o GitHub Actions, reemplaza el contenido entre los marcadores con la plantilla incluida.

## Actualizar la plantilla compartida

El código fuente de la plantilla se encuentra en:

```text
src/co_op_translator/templates/other_courses.md
```

Para actualizar el contenido compartido:

1. Edita la plantilla.
2. Abre una solicitud de incorporación de cambios para Co-op Translator.
3. Cuando se publique el cambio, ejecuta Co-op Translator en el repositorio de destino.

## Aviso sobre la clonación parcial

Clonar repositorios de cursos grandes puede resultar costoso cuando incluyen muchos archivos traducidos. Puedes incluir este aviso en las secciones de idiomas generadas:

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
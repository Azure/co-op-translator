# Guía de mantenimiento

Esta página resume cómo se integran la API, la CLI y el sitio de documentación.

## Límite de la API pública

La API estable de Python se exporta desde:

```python
co_op_translator.api
```

La API pública se organiza en ayudantes de traducción de contenido, ayudantes de reescritura de rutas, orquestación de proyectos y revisión:

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

`TranslationStateProvider` es el límite de persistencia para las integraciones alojadas.
Debe mantener los candidatos generados separados de las líneas base aceptadas para que una
traducción no fusionada no pueda convertirse en la fuente de verdad.

Al añadir nuevas API públicas, actualice:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- las pruebas de API pertinentes en `tests/co_op_translator/`, como `test_api.py` o `test_review_api.py`

Evite documentar módulos de nivel inferior `core` como API estable, a menos que el proyecto pretenda ofrecerles compatibilidad directamente.

## Puntos de entrada de la CLI

El paquete define estos scripts de Poetry:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` distribuye según el nombre del script:

- `translate` llama a `co_op_translator.cli.translate.translate_command`
- `evaluate` llama a `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` llama a `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` llama a `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` omite `__main__.py` y llama a `co_op_translator.mcp.server:main` directamente.

Al añadir o cambiar opciones de la CLI, actualice:

- el `src/co_op_translator/cli/*.py` comando pertinente
- `docs/cli.md`
- las pruebas relacionadas con la CLI, si cambia el comportamiento

## Servidor MCP

El servidor MCP está implementado en:

```python
co_op_translator.mcp.server
```

El servidor envuelve intencionadamente la API pública de Python en lugar de llamar a los módulos `core` de nivel inferior. Mantenga intacto este límite para que los clientes MCP, quienes usan Python y la CLI compartan el mismo comportamiento.

Al añadir o cambiar herramientas MCP, actualice:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` si cambia la superficie de la API pública

Las herramientas de traducción del repositorio se pueden invocar mediante modelos a través de MCP y pueden escribir muchos archivos. Mantenga `dry_run=True` como opción predeterminada y exija `confirm_write=True` antes de traducir proyectos sin ejecución en seco.

## Flujo de traducción

El flujo de traducción de proyectos de alto nivel es:

1. Analizar los argumentos de la CLI o los parámetros de la API.
2. Validar la configuración del LLM con `LLMConfig`.
3. Validar el proveedor de imágenes configurado cuando se selecciona la traducción de imágenes.
4. Normalizar los códigos de idioma.
5. Detectar alias heredados de carpetas de idiomas.
6. Estimar el volumen de traducción.
7. Actualizar las secciones de idiomas del README/y del curso cuando corresponda.
8. Delegar la traducción del proyecto a `ProjectTranslator`.
9. `ProjectTranslator` delega el procesamiento de archivos a `TranslationManager`.

`TranslationManager` se compone de mixins especializados por tipo de archivo:

- `ProjectMarkdownTranslationMixin` gestiona la lectura de archivos Markdown, la traducción del contenido, la reescritura de rutas, los metadatos, los avisos legales y la escritura.
- `ProjectNotebookTranslationMixin` gestiona la lectura de archivos de cuaderno, la traducción de celdas Markdown, la reescritura de rutas, los metadatos, los avisos legales y la escritura.
- `ProjectImageTranslationMixin` gestiona la detección de imágenes y la extracción de texto/la traducción, la escritura de imágenes renderizadas y los metadatos.

Las API de contenido de nivel inferior omiten el flujo de trabajo del proyecto:

1. `translate_markdown_content` y `translate_notebook_content` traducen únicamente contenido en memoria.
2. `translate_image_content` traduce el texto de una sola imagen y devuelve un objeto de imagen renderizada.
3. `rewrite_markdown_paths` y `rewrite_notebook_paths` son ayudantes explícitos de posprocesamiento. No realizan traducciones ni escrituras en proyectos.

## Flujo de revisión

El flujo determinista de revisión es:

1. Analizar los argumentos de la CLI o los parámetros de la API.
2. Normalizar los códigos de idioma solicitados.
3. Crear uno o varios objetivos de revisión a partir de `root_dir`, `root_dirs`, o `groups`.
4. Limitar opcionalmente los archivos de origen con `--changed-from`.
5. Ejecutar comprobaciones deterministas de estructura, vigencia de la traducción, integridad de Markdown y rutas locales de enlaces/e imágenes.
6. Imprimir la salida como texto o como Markdown con formato de GitHub.
7. Salir con un error cuando se detecten errores durante la revisión.

El flujo de revisión no requiere claves de API y sigue disponible para comprobaciones locales o para CI opcional de los consumidores. Este repositorio no ejecuta `co-op-review` automáticamente en cada solicitud de incorporación de cambios.

## Actualización de dependencias fijadas

Después de cambiar una dependencia en `pyproject.toml`, ejecute `poetry lock` y regenere ambas exportaciones con `poetry-plugin-export`. Conserve los hashes SHA-256.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

Mantenga `az-ai-healthcheck[vision]` y `pyjwt[crypto]` en `requirements.txt` si el exportador omite los nombres adicionales. Ejecute `python -m pytest tests/test_dependency_manifests.py` para comprobar las versiones, los hashes y los extras con respecto al archivo de bloqueo.

Los entornos de compilación, documentación y arranque de Poetry tienen archivos `requirements-*.in` separados. Para actualizar uno, ejecute el comando en el encabezado correspondiente `.txt` con `--upgrade`. El trabajo de fuzzing usa la rueda de Linux x86-64 para Python 3.12 en `requirements-fuzz.txt`.

## Sitio de documentación

El sitio de documentación está configurado por:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

El directorio `docs/` es la fuente canónica de documentación. No añada nuevas guías para usuarios finales fuera de este directorio, a menos que el proyecto incorpore intencionadamente otra superficie de documentación publicada.

Compilar localmente:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

Vista previa local:

```bash
python -m mkdocs serve
```

El sitio generado se escribe en `site/`, que git ignora.

## Flujo de trabajo de GitHub Pages

`.github/workflows/docs.yml` compila el sitio en solicitudes de incorporación de cambios y lo despliega en los envíos a `main`.

El flujo de trabajo instala:

```bash
pip install --require-hashes -r requirements-docs.txt
```

El flujo de trabajo de documentación instala únicamente la cadena de herramientas de documentación. `mkdocs.yml` apunta `mkdocstrings` a `src/` para que las páginas de la API pública se puedan renderizar desde el árbol de fuentes sin instalar el conjunto completo de dependencias de ejecución. Si en el futuro la documentación de la API requiere importar proveedores opcionales de ejecución durante la compilación, actualice ambos `.github/workflows/docs.yml` y esta guía conjuntamente.

## Criterios de calidad de la documentación

Antes de fusionar cambios en la documentación, ejecute:

```bash
python -m mkdocs build --strict
git diff --check
```

Utilice compilaciones estrictas para detectar cuanto antes enlaces rotos, entradas de navegación no válidas y problemas de renderizado de la API.